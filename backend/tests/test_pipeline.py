from backend.orchestrator.pipeline import InNOChemPipeline
from backend.orchestrator.state import PipelineState, MolecularProfile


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


def test_pipeline_start_runs_screening_only():
    pipeline = InNOChemPipeline(
        screener=_StubScreener(),
        optimizer=_StubAgent(),
        simulator=_StubAgent(),
        assessor=_StubAgent(),
    )

    state = pipeline.start(smiles="C1=CC=CC=C1")
    assert state.molecular_profile is not None
    assert state.gate_1.status.value == "pending"
