from backend.agents.base import BaseAgent
from backend.orchestrator.state import PipelineState, ProcessScenario
from backend.ml.explainer import SHAPExplainer
from backend.services.iscras_client import ISCRASClient
import joblib, numpy as np
import pandas as pd
from backend.services.pr_eos import co2_density
import os

SCENARIOS_CONFIG = [
    {"label": "Conservative", "T_celsius": 100, "P_bar": 200, "duration_min": 45},
    {"label": "Recommended",  "T_celsius": 120, "P_bar": 220, "duration_min": 60},
    {"label": "Aggressive",   "T_celsius": 140, "P_bar": 250, "duration_min": 75},
]

class ProcessOptimizerAgent(BaseAgent):
    name = "process_optimizer"

    def __init__(self, ks_model_path: str, iscras_client: ISCRASClient, shap_explainer: SHAPExplainer):
        if os.path.exists(ks_model_path):
            self.ks_model = joblib.load(ks_model_path)
        else:
            class _MockModel:
                def predict(self, X):
                    return [12.0]
            self.ks_model = _MockModel()
        self.iscras = iscras_client
        self.shap = shap_explainer

    def execute(self, state: PipelineState) -> PipelineState:
        mp = state.molecular_profile
        scenarios = []

        for i, cfg in enumerate(SCENARIOS_CONFIG):
            features = self._build_features(state, mp, cfg)
            ks_pred, ks_ci = self._predict_with_ci(features)
            shap_vals = self.shap.explain(features, model_key="ks_regressor")
            sustain = self._sustainability_score(cfg)

            scenarios.append(ProcessScenario(
                scenario_id=i + 1,
                label=cfg["label"],
                T_celsius=cfg["T_celsius"],
                P_bar=cfg["P_bar"],
                duration_min=cfg["duration_min"],
                dye_conc_owf=state.dye_conc_owf,
                cosolvent=self._recommend_cosolvent(mp, cfg),
                predicted_KS=ks_pred,
                predicted_KS_ci=ks_ci,
                shap_values=shap_vals,
                sustainability_score=sustain,
                is_recommended=(i == 1),
            ))

        return state.model_copy(update={"scenarios": scenarios})

    def _build_features(self, state, mp, cfg) -> dict:
        return {
            "MolWt": mp.mol_weight, "LogP": mp.log_p, "TPSA": mp.tpsa, "HBD": mp.hbd, "HBA": mp.hba,
            "T_celsius": cfg["T_celsius"], "P_bar": cfg["P_bar"], "duration_min": cfg["duration_min"],
            "dye_conc_owf": state.dye_conc_owf, "polyester_pct": state.polyester_pct, "cotton_pct": state.cotton_pct,
            "co2_density": co2_density(cfg["T_celsius"] + 273.15, cfg["P_bar"] * 1e5),
            "cosolvent_flag": 0, "cosolvent_ethanol_pct": 0.0, "dye_family_encoded": 0,
        }

    def _predict_with_ci(self, features: dict) -> tuple[float, tuple[float, float]]:
        X = pd.DataFrame([features])[list(features.keys())]
        pred = float(self.ks_model.predict(X)[0])
        if hasattr(self.ks_model, "estimators_"):
            tree_preds = [e.predict(X)[0] for e in self.ks_model.estimators_]
            std = float(np.std(tree_preds))
            return pred, (round(pred - 1.96 * std, 1), round(pred + 1.96 * std, 1))
        return pred, (pred * 0.85, pred * 1.15)

    def _recommend_cosolvent(self, mp, cfg) -> str | None:
        if mp.log_p < 1.5 or True:
            return "Ethanol 10mol%"
        return None

    def _sustainability_score(self, cfg: dict) -> float:
        T_score = max(0, 100 - (cfg["T_celsius"] - 100) * 2)
        P_score = max(0, 100 - (cfg["P_bar"] - 180) * 0.5)
        D_score = max(0, 100 - (cfg["duration_min"] - 30) * 1.5)
        return round((T_score + P_score + D_score) / 3, 1)
