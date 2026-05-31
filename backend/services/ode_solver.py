import numpy as np
from scipy.integrate import solve_ivp

def solve_dyeing_kinetics(params: dict, duration_min: float, n_points: int = 200) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    k_ads = params["k_ads"]
    k_des = params["k_des"]
    q_max = params["q_max"]
    C0 = params["C0"]

    def ode(t, y):
        q, C = y
        dq_dt = k_ads * C * (q_max - q) - k_des * q
        dC_dt = -dq_dt
        return [dq_dt, dC_dt]

    t_span = (0, duration_min)
    t_eval = np.linspace(0, duration_min, n_points)
    y0 = [0.0, C0]

    sol = solve_ivp(ode, t_span, y0, t_eval=t_eval, method="RK45", rtol=1e-6, atol=1e-8)
    return sol.t, sol.y[0], sol.y[1]
