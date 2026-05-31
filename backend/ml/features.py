import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

FEATURE_COLS = [
    "MolWt", "LogP", "TPSA", "HBD", "HBA", "T_celsius", "P_bar",
    "duration_min", "dye_conc_owf", "polyester_pct", "cotton_pct",
    "co2_density", "cosolvent_flag", "cosolvent_ethanol_pct", "dye_family_encoded",
]

TARGET_KS = "KS"
TARGET_THERMAL = "thermal_risk_encoded"
TARGET_FIXATION = "fixation_risk_encoded"
RISK_MAP = {"FAIBLE": 0, "MODÉRÉ": 1, "ÉLEVÉ": 2}

def load_and_prepare(csv_path: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    # Because the provided data might lack a header, specify the columns explicitly matching your 23 columns
    names = [
        "dye_name", "dye_family", "CAS", "MolWt (g/mol)", "LogP", "TPSA (Å²)", "HBD", "HBA",
        "fiber_type", "polyester_pct", "cotton_pct", "T (°C)", "P (bar)", "duration (min)", 
        "dye_conc (% owf)", "cosolvent", "co2_density (kg/m³)", "solubility (mol/mol)", "KS", 
        "thermal_risk", "fixation_risk", "supercritical", "source"
    ]
    
    # Try reading first implicitly, if it lacks "T (°C)" in columns, read with names
    df = pd.read_csv(csv_path, sep="\\t")
    if "T (°C)" not in df.columns:
        df = pd.read_csv(csv_path, sep="\\t", names=names, header=None)

    df = df.rename(columns={
        "T (°C)": "T_celsius", "P (bar)": "P_bar", "duration (min)": "duration_min",
        "dye_conc (% owf)": "dye_conc_owf", "MolWt (g/mol)": "MolWt",
        "TPSA (Å²)": "TPSA", "co2_density (kg/m³)": "co2_density",
    })
    df["cosolvent_flag"] = (df["cosolvent"].str.lower() != "sans").astype(int)
    df["cosolvent_ethanol_pct"] = df["cosolvent"].str.extract(r"(\d+)mol%").astype(float).fillna(0)
    le_family = LabelEncoder()
    df["dye_family_encoded"] = le_family.fit_transform(df["dye_family"].fillna("unknown"))
    df["thermal_risk_encoded"] = df["thermal_risk"].map(RISK_MAP)
    df["fixation_risk_encoded"] = df["fixation_risk"].map(RISK_MAP)
    X = df[FEATURE_COLS].copy()
    y = df[[TARGET_KS, TARGET_THERMAL, TARGET_FIXATION]].copy()
    return X, y
