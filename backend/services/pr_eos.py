import numpy as np

TC = 304.18
PC = 73.77e5
W = 0.239
R = 8.314
M = 44.01e-3

def co2_density(T_K: float, P_Pa: float) -> float:
    Tr = T_K / TC
    kappa = 0.37464 + 1.54226 * W - 0.26992 * W ** 2
    alpha = (1 + kappa * (1 - np.sqrt(Tr))) ** 2
    a = 0.45724 * R ** 2 * TC ** 2 * alpha / PC
    b = 0.07780 * R * TC / PC
    A = a * P_Pa / (R * T_K) ** 2
    B = b * P_Pa / (R * T_K)

    coeffs = [1, -(1 - B), (A - 3 * B ** 2 - 2 * B), -(A * B - B ** 2 - B ** 3)]
    roots = np.roots(coeffs)
    real_roots = roots[np.isreal(roots)].real
    Z = float(np.min(real_roots[real_roots > B]))
    V_molar = Z * R * T_K / P_Pa
    return M / V_molar
