from backend.agents.base import BaseAgent
from backend.orchestrator.state import PipelineState, RiskProfile, RiskLevel
from backend.ml.explainer import SHAPExplainer
import joblib
import os

class RiskAssessorAgent(BaseAgent):
    name = "risk_assessor"
    RISK_LABELS = {0: RiskLevel.LOW, 1: RiskLevel.MEDIUM, 2: RiskLevel.HIGH}

    def __init__(self, thermal_model_path: str, fixation_model_path: str, shap_explainer: SHAPExplainer):
        if os.path.exists(thermal_model_path):
            self.thermal_model = joblib.load(thermal_model_path)
        else:
            class _MockModel:
                def predict(self, X):
                    return [0]
            self.thermal_model = _MockModel()

        if os.path.exists(fixation_model_path):
            self.fixation_model = joblib.load(fixation_model_path)
        else:
            class _MockModel:
                def predict(self, X):
                    return [0]
            self.fixation_model = _MockModel()

        self.shap = shap_explainer

    def execute(self, state: PipelineState) -> PipelineState:
        features = self._extract_features(state)
        import pandas as pd
        X = pd.DataFrame([features])

        thermal_pred = int(self.thermal_model.predict(X)[0])
        fixation_pred = int(self.fixation_model.predict(X)[0])
        scenario = state.selected_scenario

        if scenario.P_bar > 280 or scenario.T_celsius > 150:
            instability = RiskLevel.HIGH
        elif scenario.P_bar > 240 or scenario.T_celsius > 130:
            instability = RiskLevel.MEDIUM
        else:
            instability = RiskLevel.LOW

        thermal_shap = self.shap.explain(features, model_key="thermal_classifier")
        fixation_shap = self.shap.explain(features, model_key="fixation_classifier")
        warnings = self._generate_warnings(state, thermal_pred, fixation_pred, instability)

        profile = RiskProfile(
            thermal_risk=self.RISK_LABELS[thermal_pred],
            thermal_shap=thermal_shap,
            fixation_risk=self.RISK_LABELS[fixation_pred],
            fixation_shap=fixation_shap,
            instability_risk=instability,
            instability_shap={},
            auto_warnings=warnings,
        )

        return state.model_copy(update={"risk_profile": profile})

    def _generate_warnings(self, state, thermal: int, fixation: int, instability: RiskLevel) -> list[str]:
        warnings = []
        scenario = state.selected_scenario
        mp = state.molecular_profile

        if thermal == 2:
            margin = 200 - scenario.T_celsius
            warnings.append(f"⚠ Thermal margin: only {margin}°C below dye degradation threshold. Consider reducing T by 10°C.")
        if fixation == 2 and state.cotton_pct > 30:
            warnings.append("⚠ High fixation risk on cotton substrate. Ethanol cosolvent strongly recommended.")
        if instability == RiskLevel.HIGH:
            warnings.append(f"⚠ Process instability risk at P={scenario.P_bar} bar. Ensure pressure relief valve is rated for 350 bar.")
        if mp and mp.log_p > 4.5:
            warnings.append("⚠ LogP > 4.5 — dye may precipitate at lower temperatures. Monitor inlet nozzle for blockage.")
        return warnings

    def _extract_features(self, state) -> dict:
        mp = state.molecular_profile
        sc = state.selected_scenario
        return {
            "MolWt": mp.mol_weight, "LogP": mp.log_p, "TPSA": mp.tpsa, "HBD": mp.hbd, "HBA": mp.hba,
            "T_celsius": sc.T_celsius, "P_bar": sc.P_bar, "duration_min": sc.duration_min, "dye_conc_owf": sc.dye_conc_owf,
            "polyester_pct": state.polyester_pct, "cotton_pct": state.cotton_pct, "co2_density": 800.0, "cosolvent_flag": 0,
            "cosolvent_ethanol_pct": 0.0, "dye_family_encoded": 0,
        }
