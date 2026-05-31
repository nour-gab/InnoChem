from sqlalchemy.orm import Session as DBSession
from backend.db.models import Session, HITLEvent, FeedbackEntry
from backend.orchestrator.state import PipelineState
import json

class SessionRepository:
    def __init__(self, db: DBSession):
        self.db = db

    def create(self, state: PipelineState) -> Session:
        record = Session(
            id=state.session_id,
            smiles=state.smiles,
            dye_name=state.dye_name,
            state_json=state.model_dump_json(),
        )
        self.db.add(record)
        self.db.commit()
        return record

    def update_state(self, session_id: str, state: PipelineState) -> None:
        self.db.query(Session).filter_by(id=session_id).update(
            {"state_json": state.model_dump_json()}
        )
        self.db.commit()

    def get(self, session_id: str) -> PipelineState:
        record = self.db.query(Session).filter_by(id=session_id).first()
        if not record:
            raise KeyError(f"Session {session_id} not found")
        return PipelineState.model_validate_json(record.state_json)
