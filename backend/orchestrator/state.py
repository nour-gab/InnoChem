from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum

class GateStatus(str, Enum):
    PENDING  = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

class RiskLevel(str, Enum):
    LOW    = "FAIBLE"
    MEDIUM = "MODÉRÉ"
    HIGH   = "ÉLEVÉ"

class HITLGate(BaseModel):
    gate_id: int
    status: GateStatus = GateStatus.PENDING
    engineer_id: Optional[str] = None
    timestamp: Optional[datetime] = None
    comment: Optional[str] = None

class MolecularProfile(BaseModel):
    smiles: str
    dye_name: Optional[str]
    mol_weight: float
    log_p: float
    tpsa: float
    hbd: int
    hba: int
    compatibility_score: float
    descriptor_breakdown: dict[str, float]
    rag_citations: List[str]

class ProcessScenario(BaseModel):
    scenario_id: int
    label: str
    T_celsius: float
    P_bar: float
    duration_min: float
    dye_conc_owf: float
    cosolvent: Optional[str]
    predicted_KS: float
    predicted_KS_ci: tuple[float, float]
    shap_values: dict[str, float]
    sustainability_score: float
    is_recommended: bool

class SimulationResult(BaseModel):
    time_points: List[float]
    ks_curve: List[float]
    dye_conc_curve: List[float]
    co2_density_curve: List[float]
    equilibrium_time_min: float
    pr_eos_used: bool
    solubility_iscras: Optional[float]

class RiskProfile(BaseModel):
    thermal_risk: RiskLevel
    thermal_shap: dict[str, float]
    fixation_risk: RiskLevel
    fixation_shap: dict[str, float]
    instability_risk: RiskLevel
    instability_shap: dict[str, float]
    auto_warnings: List[str]

class PipelineState(BaseModel):
    session_id: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    smiles: Optional[str] = None
    dye_name: Optional[str] = None
    fiber_type: Optional[str] = None
    polyester_pct: float = 100.0
    cotton_pct: float = 0.0
    target_ks: Optional[float] = None
    dye_conc_owf: float = 2.0
    molecular_profile: Optional[MolecularProfile] = None
    scenarios: Optional[List[ProcessScenario]] = None
    selected_scenario: Optional[ProcessScenario] = None
    simulation: Optional[SimulationResult] = None
    risk_profile: Optional[RiskProfile] = None
    gate_1: HITLGate = Field(default_factory=lambda: HITLGate(gate_id=1))
    gate_2: HITLGate = Field(default_factory=lambda: HITLGate(gate_id=2))
    gate_3: HITLGate = Field(default_factory=lambda: HITLGate(gate_id=3))
    model_version: str = "1.0.0"
    errors: List[str] = Field(default_factory=list)
