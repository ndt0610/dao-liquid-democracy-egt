"""Smooth, well-mixed three-strategy evolutionary game (Phase 1).

Coordinates always use the order (A, D, C). Numerical ESS checks are evidence
on a finite set of nearby states, not an analytic proof of the universal test.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import product

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, root
from scipy.special import expit, softmax


@dataclass(frozen=True)
class ModelParams:
    B: float = 2.0
    L: float = 3.0
    R: float = 2.5
    rho: float = 0.25
    c_v: float = 0.40
    c_d: float = 0.05
    c_k: float = 0.60
    l_d: float = 0.60
    gamma: float = 0.90
    alpha: float = 1.50
    eta: float = 1.00
    tau: float = 0.50
    kappa: float = 20.0
    q: float = 0.10
    kappa_q: float = 40.0

    def __post_init__(self) -> None:
        values = vars(self)
        if not all(np.isfinite(v) for v in values.values()):
            raise ValueError("All model parameters must be finite")
        for name in ("B", "L", "R", "c_v", "c_d", "c_k", "l_d"):
            if values[name] < 0:
                raise ValueError(f"{name} must be nonnegative")
        for name in ("rho", "alpha", "eta", "kappa", "kappa_q"):
            if values[name] <= 0:
                raise ValueError(f"{name} must be positive")
        if not 0 < self.gamma <= 1 or not 0 < self.tau < 1 or not 0 < self.q < 1:
            raise ValueError("gamma, tau, or q outside its specified interval")


@dataclass(frozen=True)
class Equilibrium:
    kind: str
    x_A: float
    x_D: float
    x_C: float
    eigenvalues: tuple[complex, complex]
    is_lase: bool
    is_ess: bool  # finite directional probe, not a proof
    stability: str
    residual: float

    @property
    def state(self) -> np.ndarray:
        return np.array([self.x_A, self.x_D, self.x_C], dtype=float)


def _state(x: np.ndarray | tuple[float, float, float]) -> np.ndarray:
    x = np.asarray(x, dtype=float)
    if x.shape != (3,) or not np.all(np.isfinite(x)):
        raise ValueError("State must be a finite 3-vector (A, D, C)")
    if np.any(x < -1e-9) or abs(float(x.sum()) - 1.0) > 1e-9:
        raise ValueError("State must belong to the probability simplex")
    return x


def _shares(x: np.ndarray, p: ModelParams) -> tuple[float, float]:
    a, d, c = x
    denominator = a + p.alpha * c + p.eta * d
    return float(a / denominator), float(p.alpha * c / denominator)


def delegation_shares(x: np.ndarray, p: ModelParams = ModelParams()) -> tuple[float, float]:
    """Return (psi_A, psi_C); the remaining share is stuck in delegation."""
    return _shares(_state(x), p)


def _votes(x: np.ndarray, p: ModelParams) -> tuple[float, float, float]:
    psi_a, psi_c = _shares(x, p)
    a, d, c = x
    v_a = a + p.gamma * d * psi_a
    v_c = c + p.gamma * d * psi_c
    return float(v_a), float(v_c), float(v_a + v_c)


def effective_votes(x: np.ndarray, p: ModelParams = ModelParams()) -> tuple[float, float, float]:
    """Return (V_A, V_C, V_total)."""
    return _votes(_state(x), p)


def _outcomes(x: np.ndarray, p: ModelParams) -> tuple[float, float]:
    v_a, v_c, v_total = _votes(x, p)
    quorum = expit(p.kappa_q * (v_total - p.q))
    capture = expit(p.kappa * (v_c - p.tau / (1 - p.tau) * v_a))
    return float(quorum * (1 - capture)), float(quorum * capture)


def outcome_probabilities(x: np.ndarray, p: ModelParams = ModelParams()) -> tuple[float, float]:
    """Return (probability of good proposal, probability of capture)."""
    return _outcomes(_state(x), p)


def _payoffs(x: np.ndarray, p: ModelParams) -> np.ndarray:
    p_a, p_c = _outcomes(x, p)
    psi_a, _ = _shares(x, p)
    common = p_a * p.B - p_c * p.L
    return np.array([
        common - p.c_v,
        common - p.c_d - p.l_d * (1 - psi_a),
        p_a * p.B + p_c * (p.R / (x[2] + p.rho) - p.L) - p.c_k,
    ])


def payoffs(x: np.ndarray, p: ModelParams = ModelParams()) -> np.ndarray:
    return _payoffs(_state(x), p)


def _rhs(x: np.ndarray, p: ModelParams) -> np.ndarray:
    u = _payoffs(x, p)
    # Off the simplex, this extension still has a zero-sum derivative. On the
    # simplex it is exactly the specified replicator equation.
    return x * (u - float(np.dot(x, u) / np.sum(x)))


def replicator_rhs(t: float, x: np.ndarray, p: ModelParams = ModelParams()) -> np.ndarray:
    """Replicator vector field; t is present for solve_ivp compatibility."""
    return _rhs(_state(x), p)


def integrate_trajectory(
    initial: np.ndarray | tuple[float, float, float],
    p: ModelParams = ModelParams(),
    t_end: float = 80.0,
    num_points: int = 401,
) -> tuple[np.ndarray, np.ndarray]:
    """Integrate a trajectory and reject any numerical simplex violation."""
    x0 = _state(initial)
    if t_end <= 0 or num_points < 2:
        raise ValueError("t_end must be positive and num_points at least two")
    times = np.linspace(0, t_end, num_points)
    solution = solve_ivp(
        lambda t, x: _rhs(x, p),
        (0.0, t_end), x0, t_eval=times, method="DOP853",
        rtol=1e-10, atol=1e-12,
    )
    if not solution.success:
        raise RuntimeError(solution.message)
    states = solution.y.T
    if np.max(np.abs(states.sum(axis=1) - 1)) > 1e-8 or np.min(states) < -1e-9:
        raise ArithmeticError("Trajectory left the probability simplex")
    return solution.t, states


def _reduced_rhs(z: np.ndarray, p: ModelParams) -> np.ndarray:
    a, c = z
    x = np.array([a, 1 - a - c, c])
    return _rhs(x, p)[[0, 2]]


def reduced_jacobian(x: np.ndarray, p: ModelParams = ModelParams(), h: float = 1e-6) -> np.ndarray:
    """Central differences on the smooth extension in (x_A, x_C) coordinates."""
    x = _state(x)
    if h <= 0:
        raise ValueError("h must be positive")
    z = x[[0, 2]]
    columns = []
    for k in range(2):
        step = np.zeros(2)
        step[k] = h
        columns.append((_reduced_rhs(z + step, p) - _reduced_rhs(z - step, p)) / (2 * h))
    return np.column_stack(columns)


def _numeric_ess(x: np.ndarray, p: ModelParams) -> bool:
    """Probe the specified ESS inequality on feasible nearby directions."""
    angles = np.linspace(0, 2 * np.pi, 720, endpoint=False)
    for radius in (1e-4, 1e-3, 1e-2):
        checked = 0
        for theta in angles:
            a, c = np.cos(theta), np.sin(theta)
            direction = np.array([a, -a - c, c])
            direction /= np.linalg.norm(direction)
            y = x + radius * direction
            if np.min(y) < -1e-12:
                continue
            checked += 1
            if float(np.dot(x - y, _payoffs(y, p))) <= 1e-14:
                return False
        if checked == 0:
            raise ArithmeticError("No feasible ESS directions sampled")
    return True


def _classify(x: np.ndarray, p: ModelParams, kind: str) -> Equilibrium:
    eig = np.linalg.eigvals(reduced_jacobian(x, p))
    re = eig.real
    if np.all(re < -1e-7):
        stability = "LASE"
    elif np.any(re > 1e-7):
        stability = "unstable_or_saddle"
    else:
        stability = "nonhyperbolic_or_unresolved"
    return Equilibrium(
        kind, *map(float, x), (complex(eig[0]), complex(eig[1])),
        stability == "LASE", _numeric_ess(x, p), stability,
        float(np.max(np.abs(_rhs(x, p)))),
    )


def find_equilibria_and_stability(p: ModelParams = ModelParams()) -> list[Equilibrium]:
    """Find vertices, edge roots, and interior payoff-equality roots."""
    candidates: list[tuple[np.ndarray, str]] = []
    for i in range(3):
        x = np.zeros(3)
        x[i] = 1
        candidates.append((x, "vertex"))

    for i, j in ((0, 1), (0, 2), (1, 2)):
        def edge_state(s: float) -> np.ndarray:
            x = np.zeros(3)
            x[i], x[j] = s, 1 - s
            return x

        def difference(s: float) -> float:
            u = _payoffs(edge_state(s), p)
            return float(u[i] - u[j])

        grid = np.linspace(0, 1, 201)
        for lo, hi in zip(grid[:-1], grid[1:]):
            f_lo, f_hi = difference(lo), difference(hi)
            if abs(f_lo) < 1e-10:
                s = lo
            elif f_lo * f_hi < 0:
                s = brentq(difference, lo, hi, xtol=1e-13)
            else:
                continue
            if 1e-8 < s < 1 - 1e-8:
                candidates.append((edge_state(s), "edge"))

    for a, c in product(np.linspace(0.1, 0.8, 8), repeat=2):
        if a + c >= 0.95:
            continue
        d = 1 - a - c
        start = np.log([a / d, c / d])

        def equations(z: np.ndarray) -> np.ndarray:
            x = softmax([z[0], 0.0, z[1]])
            u = _payoffs(x, p)
            return np.array([u[0] - u[1], u[2] - u[1]])

        fit = root(equations, start, method="hybr")
        if not fit.success or np.max(np.abs(fit.fun)) > 1e-8:
            continue
        x = softmax([fit.x[0], 0.0, fit.x[1]])
        if np.min(x) > 1e-7:
            candidates.append((x, "interior"))

    unique: list[tuple[np.ndarray, str]] = []
    for x, kind in candidates:
        if not any(np.linalg.norm(x - old) < 1e-6 for old, _ in unique):
            unique.append((x, kind))
    unique.sort(key=lambda item: (0 if item[1] == "vertex" else 1 if item[1] == "edge" else 2,
                                  -item[0][0], -item[0][1]))
    return [_classify(x, p, kind) for x, kind in unique]


def sensitivity_sweep(
    p: ModelParams = ModelParams(),
    grids: dict[str, list[float]] | None = None,
) -> list[dict[str, object]]:
    """One-factor-at-a-time sweeps over all three specified parameter ranges."""
    if grids is None:
        grids = {
            "c_v": list(np.linspace(0.10, 0.70, 5)),
            "alpha": list(np.linspace(0.5, 3.0, 5)),
            "R": list(np.linspace(1.0, 5.0, 5)),
        }
    rows: list[dict[str, object]] = []
    for name, values in grids.items():
        if name not in {"c_v", "alpha", "R"}:
            raise ValueError(f"Unsupported sensitivity parameter: {name}")
        for value in values:
            setting = replace(p, **{name: float(value)})
            for eq in find_equilibria_and_stability(setting):
                rows.append({
                    "sweep_parameter": name, "sweep_value": float(value),
                    "kind": eq.kind, "x_A": eq.x_A, "x_D": eq.x_D, "x_C": eq.x_C,
                    "eig1_real": eq.eigenvalues[0].real, "eig1_imag": eq.eigenvalues[0].imag,
                    "eig2_real": eq.eigenvalues[1].real, "eig2_imag": eq.eigenvalues[1].imag,
                    "is_lase": eq.is_lase, "is_ess": eq.is_ess,
                    "stability": eq.stability, "residual": eq.residual,
                })
    return rows
