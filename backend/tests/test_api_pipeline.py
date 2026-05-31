from fastapi.testclient import TestClient

from backend.api.main import create_app
from backend.orchestrator.pipeline import InNOChemPipeline
from backend.orchestrator.state import PipelineState, MolecularProfile
from backend.api.deps import get_pipeline, get_session_repo


class _StubRepo:
    def __init__(self):
        self.records = {}

    def create(self, state: PipelineState):
        self.records[state.session_id] = state
        return state


class _StubAgent:
    def execute(self, state: PipelineState) -> PipelineState:
        return state


class _StubScreener:
    def execute(self, state: PipelineState) -> PipelineState:
        profile = MolecularProfile(
            smiles=state.smiles,
            dye_name=state.dye_name,
            mol_weight=300.0,
            log_p=3.0,
            tpsa=60.0,
            hbd=1,
            hba=3,
            compatibility_score=80.0,
            descriptor_breakdown={"LogP_score": 20.0},
            rag_citations=["Paper A"],
        )
        return state.model_copy(update={"molecular_profile": profile})


def test_start_pipeline_api():
    app = create_app()

    def _override_pipeline():
        return InNOChemPipeline(
            screener=_StubScreener(),
            optimizer=_StubAgent(),
            simulator=_StubAgent(),
            assessor=_StubAgent(),
        )

    def _override_repo():
        return _StubRepo()

    app.dependency_overrides[get_pipeline] = _override_pipeline
    app.dependency_overrides[get_session_repo] = _override_repo

    client = TestClient(app)
    response = client.post("/pipeline/start", json={"smiles": "C1=CC=CC=C1"})

    assert response.status_code == 200
    payload = response.json()
    assert payload["molecular_profile"] is not None
