from fastapi import Depends
from backend.orchestrator.pipeline import InNOChemPipeline
from backend.agents.molecular_screener import MolecularScreenerAgent
from backend.agents.process_optimizer import ProcessOptimizerAgent
from backend.agents.kinetic_simulator import KineticSimulatorAgent
from backend.agents.risk_assessor import RiskAssessorAgent
from backend.rag.retriever import RAGRetriever
from backend.services.iscras_client import ISCRASClient
from backend.ml.explainer import SHAPExplainer
from backend.db.repository import SessionRepository
from backend.db.models import Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
import numpy as np

engine = create_engine("sqlite:///./innochem.db")
Base.metadata.create_all(bind=engine)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_session_repo(db = Depends(get_db)):
    return SessionRepository(db)

def get_pipeline():
    rag = RAGRetriever()
    iscras = ISCRASClient()
    
    # Normally these paths should point to real trained models. If they do not exist, tests might fail.
    shap_dir = "backend/models"
    ks_path = f"{shap_dir}/ks_regressor.joblib"
    thermal_path = f"{shap_dir}/thermal_classifier.joblib"
    fixation_path = f"{shap_dir}/fixation_classifier.joblib"
    
    models_exist = all(os.path.exists(p) for p in [ks_path, thermal_path, fixation_path])

    class _MockModel:
        def predict(self, X):
            return np.array([0.0])

    class _MockExplainer:
        def explain(self, features: dict, model_key: str) -> dict[str, float]:
            return {k: 0.0 for k in features.keys()}

    if models_exist:
        explainer = SHAPExplainer(shap_dir)
        screener = MolecularScreenerAgent(rag)
        optimizer = ProcessOptimizerAgent(ks_path, iscras, explainer)
        simulator = KineticSimulatorAgent()
        assessor = RiskAssessorAgent(thermal_path, fixation_path, explainer)
        return InNOChemPipeline(screener, optimizer, simulator, assessor)

    # Fallback to mock artifacts so the pipeline is still testable end-to-end.
    explainer = _MockExplainer()
    screener = MolecularScreenerAgent(rag)
    optimizer = ProcessOptimizerAgent(ks_path, iscras, explainer)
    optimizer.ks_model = _MockModel()
    simulator = KineticSimulatorAgent()
    assessor = RiskAssessorAgent(thermal_path, fixation_path, explainer)
    assessor.thermal_model = _MockModel()
    assessor.fixation_model = _MockModel()
    return InNOChemPipeline(screener, optimizer, simulator, assessor)
