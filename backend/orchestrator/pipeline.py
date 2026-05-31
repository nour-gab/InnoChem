import uuid
from typing import Literal
from langgraph.graph import StateGraph, END

from backend.orchestrator.state import PipelineState, GateStatus
from backend.agents.molecular_screener import MolecularScreenerAgent
from backend.agents.process_optimizer import ProcessOptimizerAgent
from backend.agents.kinetic_simulator import KineticSimulatorAgent
from backend.agents.risk_assessor import RiskAssessorAgent
from backend.agents.adaptive_learner import AdaptiveLearnerAgent

class InNOChemPipeline:
    def __init__(self, screener: MolecularScreenerAgent, optimizer: ProcessOptimizerAgent, simulator: KineticSimulatorAgent, assessor: RiskAssessorAgent):
        self.screener = screener
        self.optimizer = optimizer
        self.simulator = simulator
        self.assessor = assessor
        self.graph = self._build_graph()

    def _build_graph(self) -> StateGraph:
        g = StateGraph(PipelineState)
        g.add_node("screen", self.screener.execute)
        g.add_node("optimize", self.optimizer.execute)
        g.add_node("simulate", self.simulator.execute)
        g.add_node("assess", self.assessor.execute)

        g.set_entry_point("screen")

        g.add_conditional_edges("screen", lambda s: "continue" if s.gate_1.status == GateStatus.APPROVED else "wait", {"continue": "optimize", "wait": END})
        g.add_conditional_edges("optimize", lambda s: "continue" if s.gate_2.status == GateStatus.APPROVED else "wait", {"continue": "simulate", "wait": END})
        g.add_edge("simulate", "assess")
        g.add_conditional_edges("assess", lambda s: "continue" if s.gate_3.status == GateStatus.APPROVED else "wait", {"continue": END, "wait": END})
        return g.compile()

    def start(self, smiles: str, **kwargs) -> PipelineState:
        initial_state = PipelineState(session_id=str(uuid.uuid4()), smiles=smiles, **kwargs)
        return self.graph.invoke(initial_state)

    def advance(self, state: PipelineState, gate_id: int, engineer_id: str, comment: str = "", selected_scenario_id: int | None = None) -> PipelineState:
        from datetime import datetime
        gate_key = f"gate_{gate_id}"
        gate = getattr(state, gate_key)
        gate = gate.model_copy(update={"status": GateStatus.APPROVED, "engineer_id": engineer_id, "timestamp": datetime.utcnow(), "comment": comment})
        updates = {gate_key: gate}

        if gate_id == 2 and selected_scenario_id is not None:
            updates["selected_scenario"] = next(s for s in state.scenarios if s.scenario_id == selected_scenario_id)

        new_state = state.model_copy(update=updates)
        return self.graph.invoke(new_state)
