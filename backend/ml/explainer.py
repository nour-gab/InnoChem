import joblib
import numpy as np
import pandas as pd
from backend.ml.features import FEATURE_COLS

class SHAPExplainer:
    def __init__(self, models_dir: str = "backend/models"):
        self.explainers = {
            "ks_regressor": joblib.load(f"{models_dir}/ks_shap.joblib"),
            "thermal_classifier": joblib.load(f"{models_dir}/thermal_shap.joblib"),
            "fixation_classifier": joblib.load(f"{models_dir}/fixation_shap.joblib"),
        }

    def explain(self, features: dict, model_key: str) -> dict[str, float]:
        explainer = self.explainers[model_key]
        X = pd.DataFrame([features])[FEATURE_COLS]
        shap_vals = explainer.shap_values(X.values)
        if isinstance(shap_vals, list):
            shap_vals = shap_vals[0]
        return {feat: round(float(val), 4) for feat, val in zip(FEATURE_COLS, shap_vals[0])}
