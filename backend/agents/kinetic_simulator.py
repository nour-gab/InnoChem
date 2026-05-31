from backend.agents.base import BaseAgent
from backend.orchestrator.state import PipelineState, SimulationResult
from backend.services.ode_solver import solve_dyeing_kinetics
from backend.services.pr_eos import co2_density

class KineticSimulatorAgent(BaseAgent):
    name = "kinetic_simulator"

    def execute(self, state: PipelineState) -> PipelineState:
        scenario = state.selected_scenario
        mp = state.molecular_profile
        T_K = scenario.T_celsius + 273.15
        P_Pa = scenario.P_bar * 1e5

        params = {
            "k_ads": 0.05,
            "k_des": 0.002,
            "q_max": scenario.dye_conc_owf * 1.2,
            "C0": scenario.dye_conc_owf,
        }

        t_eval, qs, cs = solve_dyeing_kinetics(
            params=params,
            duration_min=scenario.duration_min,
            n_points=200,
        )

        KS_SCALE = 40.0
        ks_curve = [q * KS_SCALE for q in qs]
        density_curve = [co2_density(T_K + 0.5 * q, P_Pa) for q in qs]
        eq_time = self._find_equilibrium(t_eval, ks_curve)

        result = SimulationResult(
            time_points=list(t_eval),
            ks_curve=ks_curve,
            dye_conc_curve=list(cs),
            co2_density_curve=density_curve,
            equilibrium_time_min=eq_time,
            pr_eos_used=True,
            solubility_iscras=None,
        )

        return state.model_copy(update={"simulation": result})

    def _find_equilibrium(self, times: list, ks: list, threshold: float = 0.01) -> float:
        for i in range(10, len(ks)):
            if ks[i] > 0:
                delta = abs(ks[i] - ks[i - 10]) / ks[i]
                if delta < threshold:
                    return round(times[i], 1)
        return round(times[-1], 1)
