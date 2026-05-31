from fastapi import APIRouter, Depends, HTTPException
from backend.schemas.pipeline import StartPipelineRequest, PipelineStateResponse
from backend.orchestrator.pipeline import InNOChemPipeline
from backend.api.deps import get_pipeline, get_session_repo

router = APIRouter()

@router.post("/start", response_model=PipelineStateResponse)
async def start_pipeline(req: StartPipelineRequest, pipeline: InNOChemPipeline = Depends(get_pipeline), repo = Depends(get_session_repo)):
    if pipeline is None:
        raise HTTPException(status_code=500, detail="Pipeline not initialized - models may be missing")
    state = pipeline.start(smiles=req.smiles, dye_name=req.dye_name, polyester_pct=req.polyester_pct, cotton_pct=req.cotton_pct, dye_conc_owf=req.dye_conc_owf)
    repo.create(state)
    return PipelineStateResponse.from_state(state)
