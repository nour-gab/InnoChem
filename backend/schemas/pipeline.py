from pydantic import BaseModel, Field
from typing import Optional

class StartPipelineRequest(BaseModel):
    smiles: str
    dye_name: Optional[str] = None
    polyester_pct: float = Field(100.0, ge=0, le=100)
    cotton_pct: float = Field(0.0, ge=0, le=100)
    dye_conc_owf: float = Field(2.0, gt=0, le=20)
    target_ks: Optional[float] = None

class HITLApprovalRequest(BaseModel):
    engineer_id: str
    comment: Optional[str] = ""
    selected_scenario_id: Optional[int] = None

class PipelineStateResponse(BaseModel):
    session_id: str
    stage: str
    gate_1_status: str
    gate_2_status: str
    gate_3_status: str
    molecular_profile: Optional[dict] = None
    scenarios: Optional[list] = None
    selected_scenario: Optional[dict] = None
    simulation: Optional[dict] = None
    risk_profile: Optional[dict] = None
    errors: list[str] = []

    @classmethod
    def from_state(cls, s) -> "PipelineStateResponse":
        return cls(
            session_id=s.session_id,
            stage=cls._current_stage(s),
            gate_1_status=s.gate_1.status,
            gate_2_status=s.gate_2.status,
            gate_3_status=s.gate_3.status,
            molecular_profile=s.molecular_profile.model_dump() if s.molecular_profile else None,
            scenarios=[sc.model_dump() for sc in s.scenarios] if s.scenarios else None,
            selected_scenario=s.selected_scenario.model_dump() if s.selected_scenario else None,
            simulation=s.simulation.model_dump() if s.simulation else None,
            risk_profile=s.risk_profile.model_dump() if s.risk_profile else None,
            errors=s.errors,
        )

    @staticmethod
    def _current_stage(s) -> str:
        if s.risk_profile and s.gate_3.status == "approved": return "complete"
        if s.risk_profile: return "risk"
        if s.simulation: return "simulation"
        if s.scenarios and s.gate_2.status == "pending": return "optimization"
        if s.molecular_profile and s.gate_1.status == "pending": return "screening"
        return "init"
