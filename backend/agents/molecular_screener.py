from backend.agents.base import BaseAgent
from backend.orchestrator.state import PipelineState, MolecularProfile
from backend.services.rdkit_service import compute_descriptors
from backend.rag.retriever import RAGRetriever
import math

class MolecularScreenerAgent(BaseAgent):
    name = "molecular_screener"

    def __init__(self, rag: RAGRetriever):
        self.rag = rag

    def execute(self, state: PipelineState) -> PipelineState:
        self.validate_inputs(state)
        descriptors = compute_descriptors(state.smiles)
        score, breakdown = self._score_compatibility(descriptors)
        query = f"{state.dye_name or state.smiles} supercritical CO2 dyeing compatibility"
        citations = self.rag.query(query, n_results=3)

        profile = MolecularProfile(
            smiles=state.smiles,
            dye_name=state.dye_name,
            mol_weight=descriptors["MolWt"],
            log_p=descriptors["LogP"],
            tpsa=descriptors["TPSA"],
            hbd=descriptors["HBD"],
            hba=descriptors["HBA"],
            compatibility_score=score,
            descriptor_breakdown=breakdown,
            rag_citations=[c["text"] for c in citations],
        )
        return state.model_copy(update={"molecular_profile": profile})

    def _score_compatibility(self, desc: dict) -> tuple[float, dict[str, float]]:
        breakdown = {
            "LogP_score": self._logp_score(desc["LogP"]),
            "TPSA_score": 30 * max(0, 1 - desc["TPSA"] / 120),
            "MolWt_score": 20 * max(0, 1 - desc["MolWt"] / 750),
            "HBD_score": 15 * max(0, 1 - desc["HBD"] / 3),
            "HBA_score": 10 * max(0, 1 - desc["HBA"] / 8),
        }
        total = sum(breakdown.values())
        return round(min(total, 100), 1), breakdown

    def _logp_score(self, logp: float) -> float:
        return 25 * math.exp(-0.5 * ((logp - 3.0) / 1.0) ** 2)

    def validate_inputs(self, state: PipelineState) -> None:
        if not state.smiles:
            raise ValueError("SMILES is required for molecular screening")
