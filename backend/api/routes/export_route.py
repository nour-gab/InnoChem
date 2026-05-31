from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from backend.api.deps import get_session_repo

router = APIRouter()

@router.get("/{session_id}")
def export_configuration(session_id: str, repo = Depends(get_session_repo)):
    state = repo.get(session_id)
    audit = build_audit_trail(state)
    return JSONResponse(content=audit, media_type="application/json", headers={"Content-Disposition": f"attachment; filename=config_{session_id[:8]}.json"})

def build_audit_trail(state) -> dict:
    sc = state.selected_scenario
    return {
        "innochem_version": "1.0.0", "session_id": state.session_id, "generated_at": state.created_at.isoformat(),
        "input": {"smiles": state.smiles, "dye_name": state.dye_name, "polyester_pct": state.polyester_pct, "cotton_pct": state.cotton_pct, "dye_conc_owf": state.dye_conc_owf},
        "molecular_screening": {"compatibility_score": state.molecular_profile.compatibility_score if state.molecular_profile else None},
        "hitl_audit": { "gate_1": {"status": state.gate_1.status, "engineer": state.gate_1.engineer_id } }
    }
