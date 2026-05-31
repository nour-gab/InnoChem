import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.model_selection import LeaveOneOut, cross_val_score
from sklearn.metrics import mean_absolute_error, accuracy_score
from backend.ml.features import load_and_prepare
import os

def train_and_evaluate(csv_path: str = "backend/data/raw/dyeing_dataset.csv"):
    if not os.path.exists(csv_path):
        print("No dummy data found, skipping training")
        return
    X, y = load_and_prepare(csv_path)

    X_arr = X.values
    y_ks = y["KS"].values
    y_thermal = y["thermal_risk_encoded"].values
    y_fixation = y["fixation_risk_encoded"].values

    ks_model = RandomForestRegressor(n_estimators=200, max_depth=8, min_samples_leaf=2, random_state=42, n_jobs=-1)
    loo = LeaveOneOut()
    ks_preds = cross_val_score(ks_model, X_arr, y_ks, cv=loo, scoring="neg_mean_absolute_error")
    print(f"K/S LOOCV MAE: {-ks_preds.mean():.2f} ± {ks_preds.std():.2f}")
    ks_model.fit(X_arr, y_ks)
    joblib.dump(ks_model, "backend/models/ks_regressor.joblib")

    thermal_model = RandomForestClassifier(n_estimators=200, max_depth=6, class_weight="balanced", random_state=42, n_jobs=-1)
    thermal_acc = cross_val_score(thermal_model, X_arr, y_thermal, cv=loo)
    print(f"Thermal Risk LOOCV Acc: {thermal_acc.mean():.2f}")
    thermal_model.fit(X_arr, y_thermal)
    joblib.dump(thermal_model, "backend/models/thermal_classifier.joblib")

    fixation_model = RandomForestClassifier(n_estimators=200, max_depth=6, class_weight="balanced", random_state=42, n_jobs=-1)
    fixation_acc = cross_val_score(fixation_model, X_arr, y_fixation, cv=loo)
    print(f"Fixation Risk LOOCV Acc: {fixation_acc.mean():.2f}")
    fixation_model.fit(X_arr, y_fixation)
    joblib.dump(fixation_model, "backend/models/fixation_classifier.joblib")

    import shap
    ks_explainer = shap.TreeExplainer(ks_model)
    thermal_explainer = shap.TreeExplainer(thermal_model)
    fixation_explainer = shap.TreeExplainer(fixation_model)
    joblib.dump(ks_explainer, "backend/models/ks_shap.joblib")
    joblib.dump(thermal_explainer, "backend/models/thermal_shap.joblib")
    joblib.dump(fixation_explainer, "backend/models/fixation_shap.joblib")

    feature_names = X.columns.tolist()
    importances = pd.Series(ks_model.feature_importances_, index=feature_names)
    print("\nTop 5 K/S features:")
    print(importances.sort_values(ascending=False).head(5))

if __name__ == "__main__":
    train_and_evaluate()
