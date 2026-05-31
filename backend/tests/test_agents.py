import math

from backend.agents.molecular_screener import MolecularScreenerAgent
from backend.agents.process_optimizer import ProcessOptimizerAgent
from backend.agents.kinetic_simulator import KineticSimulatorAgent
from backend.agents.risk_assessor import RiskAssessorAgent
from backend.orchestrator.state import PipelineState, MolecularProfile, ProcessScenario


class _StubRAG:
    def query(self, text: str, n_results: int = 3):
        return [{"text": "Source: Paper A\nContent: CO2 dyeing is viable.", "source": "Paper A", "distance": 0.1}]


class _StubExplainer:
    def explain(self, features: dict, model_key: str):
        return {k: 0.0 for k in features.keys()}


def test_molecular_screener_builds_profile(monkeypatch):
    def _fake_desc(smiles: str):
        return {"MolWt": 350.0, "LogP": 3.2, "TPSA": 70.0, "HBD": 1, "HBA": 4}

    monkeypatch.setattr("backend.agents.molecular_screener.compute_descriptors", _fake_desc)

    agent = MolecularScreenerAgent(_StubRAG())
    state = PipelineState(session_id="s1", smiles="C1=CC=CC=C1")
    new_state = agent.execute(state)

    assert new_state.molecular_profile is not None
    assert new_state.molecular_profile.compatibility_score > 0
    assert len(new_state.molecular_profile.rag_citations) == 1


def test_process_optimizer_outputs_three_scenarios():
    mp = MolecularProfile(
        smiles="C1=CC=CC=C1",
        dye_name="TestDye",
        mol_weight=320.0,
        log_p=3.0,
        tpsa=65.0,
        hbd=1,
        hba=4,
        compatibility_score=82.0,
        descriptor_breakdown={},
        rag_citations=[],
    )
    state = PipelineState(session_id="s2", smiles="C1=CC=CC=C1", molecular_profile=mp)

    agent = ProcessOptimizerAgent("backend/models/missing.joblib", None, _StubExplainer())
    new_state = agent.execute(state)

    assert new_state.scenarios is not None
    assert len(new_state.scenarios) == 3
    assert any(s.is_recommended for s in new_state.scenarios)


def test_kinetic_simulator_outputs_simulation():
    scenario = ProcessScenario(
        scenario_id=1,
        label="Conservative",
        T_celsius=100,
        P_bar=200,
        duration_min=45,
        dye_conc_owf=2.0,
        cosolvent=None,
        predicted_KS=10.0,
        predicted_KS_ci=(8.0, 12.0),
        shap_values={},
        sustainability_score=85.0,
        is_recommended=True,
    )
    mp = MolecularProfile(
        smiles="C1=CC=CC=C1",
        dye_name="TestDye",
        mol_weight=320.0,
        log_p=3.0,
        tpsa=65.0,
        hbd=1,
        hba=4,
        compatibility_score=82.0,
        descriptor_breakdown={},
        rag_citations=[],
    )
    state = PipelineState(session_id="s3", smiles="C1=CC=CC=C1", molecular_profile=mp, selected_scenario=scenario)

    agent = KineticSimulatorAgent()
    new_state = agent.execute(state)

    assert new_state.simulation is not None
    assert len(new_state.simulation.time_points) > 10
    assert math.isfinite(new_state.simulation.equilibrium_time_min)


def test_risk_assessor_outputs_profile():
    scenario = ProcessScenario(
        scenario_id=2,
        label="Recommended",
        T_celsius=120,
        P_bar=220,
        duration_min=60,
        dye_conc_owf=2.0,
        cosolvent=None,
        predicted_KS=12.0,
        predicted_KS_ci=(10.0, 14.0),
        shap_values={},
        sustainability_score=78.0,
        is_recommended=True,
    )
    mp = MolecularProfile(
        smiles="C1=CC=CC=C1",
        dye_name="TestDye",
        mol_weight=320.0,
        log_p=3.0,
        tpsa=65.0,
        hbd=1,
        hba=4,
        compatibility_score=82.0,
        descriptor_breakdown={},
        rag_citations=[],
    )
    state = PipelineState(session_id="s4", smiles="C1=CC=CC=C1", molecular_profile=mp, selected_scenario=scenario)

    agent = RiskAssessorAgent("backend/models/missing_thermal.joblib", "backend/models/missing_fixation.joblib", _StubExplainer())
    new_state = agent.execute(state)

    assert new_state.risk_profile is not None
    assert new_state.risk_profile.thermal_risk is not None
