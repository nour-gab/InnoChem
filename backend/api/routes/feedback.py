from fastapi import APIRouter

router = APIRouter()

@router.post("/")
async def submit_feedback():
    return {"confidence": 95}
