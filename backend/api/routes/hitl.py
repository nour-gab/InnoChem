from fastapi import APIRouter, Depends
from backend.schemas.pipeline import HITLApprovalRequest, PipelineStateResponse
from backend.orchestrator.pipeline import InNOChemPipeline
from backend.api.deps import get_pipeline, get_session_repo

router = APIRouter()

@router.post("/{session_id}/gate/{gate_id}", response_model=PipelineStateResponse)
async def approve_gate(session_id: str, gate_id: int, req: HITLApprovalRequest, pipeline: InNOChemPipeline = Depends(get_pipeline), repo = Depends(get_session_repo)):
    state = repo.get(session_id)
    new_state = pipeline.advance(state=state, gate_id=gate_id, engineer_id=req.engineer_id, comment=req.comment, selected_scenario_id=req.selected_scenario_id)
    repo.update_state(session_id, new_state)
    return PipelineStateResponse.from_state(new_state)
