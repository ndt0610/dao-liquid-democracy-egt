"""Phase-3 network voting, individual payoffs, and partial Fermi evolution."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.special import expit

from .delegation_graph import A, C, D, TrustNetwork, initialize_network, run_delegation_round, vote_weights
from .metrics import voting_metrics


INITIAL_REGIMES = {
    "healthy_start": (0.70, 0.20, 0.10),
    "apathy_high": (0.25, 0.55, 0.20),
}


@dataclass(frozen=True)
class SimulationParams:
    B: float = 2.0
    L: float = 3.0
    R: float = 2.5
    rho: float = 0.25
    c_v: float = 0.40
    c_d: float = 0.05
    c_k: float = 0.60
    l_d: float = 0.60
    pareto_alpha: float = 1.25
    gamma: float = 0.90
    alpha: float = 1.50
    eta: float = 1.00
    q: float = 0.10
    omega: float = 0.10
    beta: float = 2.0
    mu_net: float = 0.005
    power_cap_ratio: float = 0.10
    max_depth: int = 2

    def __post_init__(self) -> None:
        if not all(np.isfinite(v) for v in vars(self).values()):
            raise ValueError("All simulation parameters must be finite")
        if any(getattr(self, name) < 0 for name in
               ("B", "L", "R", "c_v", "c_d", "c_k", "l_d", "beta")):
            raise ValueError("Benefits, costs, and beta must be nonnegative")
        if self.rho <= 0 or self.pareto_alpha <= 0 or self.alpha <= 0 or self.eta <= 0:
            raise ValueError("rho, pareto_alpha, alpha, and eta must be positive")
        if not (0 <= self.gamma <= 1 and 0 < self.q < 1 and
                0 <= self.omega <= 1 and 0 <= self.mu_net <= 1 and
                self.omega + self.mu_net <= 1):
            raise ValueError("Invalid probability parameter")
        if not 0 < self.power_cap_ratio <= 1 or self.max_depth < 1:
            raise ValueError("Invalid delegation cap or depth")


def outcome_from_votes(v_a: float, v_c: float, w_total: float,
                       q: float = 0.10) -> tuple[str, float, float]:
    """Return outcome and indicators (I_A, I_C); ties pass the good proposal."""
    if min(v_a, v_c) < 0 or w_total <= 0 or not 0 < q < 1:
        raise ValueError("Invalid vote totals or quorum")
    v_total = v_a + v_c
    if v_total < q * w_total:
        return "no_quorum", 0.0, 0.0
    if v_c > 0.5 * v_total:
        return "capture", 0.0, 1.0
    return "good", 1.0, 0.0


def individual_payoffs(strategies: np.ndarray, roots: np.ndarray,
                       outcome: str, p: SimulationParams = SimulationParams()) -> np.ndarray:
    """Apply the Phase-3 per-voter payoff formula in analytical utility units."""
    strategies = np.asarray(strategies, dtype=np.int8)
    roots = np.asarray(roots, dtype=np.int32)
    n = len(strategies)
    if n == 0 or roots.shape != (n,) or np.any((roots < -1) | (roots >= n)):
        raise ValueError("Invalid strategy or root vector")
    if not np.all(np.isin(strategies, (A, D, C))):
        raise ValueError("Unknown strategy code")
    if outcome not in {"no_quorum", "good", "capture"}:
        raise ValueError("Unknown outcome")
    i_a = float(outcome == "good")
    i_c = float(outcome == "capture")
    common = i_a * p.B - i_c * p.L
    payoffs = np.empty(n, dtype=float)
    a_mask = strategies == A
    d_mask = strategies == D
    c_mask = strategies == C
    payoffs[a_mask] = common - p.c_v
    safe_roots = np.maximum(roots, 0)
    reached_a = (roots >= 0) & (strategies[safe_roots] == A)
    payoffs[d_mask] = common - p.c_d - p.l_d * (~reached_a[d_mask])
    x_c_count = float(np.count_nonzero(c_mask)) / n
    payoffs[c_mask] = i_a * p.B + i_c * (p.R / (x_c_count + p.rho) - p.L) - p.c_k
    return payoffs


def fermi_probability(payoff_self: np.ndarray | float,
                      payoff_neighbor: np.ndarray | float, beta: float) -> np.ndarray:
    """Stable Fermi imitation probability, including beta=0 -> 0.5."""
    if beta < 0:
        raise ValueError("beta must be nonnegative")
    return expit(beta * (np.asarray(payoff_neighbor) - np.asarray(payoff_self)))


def update_strategies(strategies: np.ndarray, payoffs: np.ndarray,
                      network: TrustNetwork, rng: np.random.Generator,
                      p: SimulationParams = SimulationParams()) -> np.ndarray:
    """Partial synchronous update; all comparisons read the old state/payoffs."""
    strategies = np.asarray(strategies, dtype=np.int8)
    payoffs = np.asarray(payoffs, dtype=float)
    n = len(strategies)
    if n != network.n or payoffs.shape != (n,) or not np.all(np.isfinite(payoffs)):
        raise ValueError("Invalid strategy or payoff vector")
    next_strategies = strategies.copy()
    branch = rng.random(n)
    explore = branch < p.mu_net
    if np.any(explore):
        offsets = rng.integers(1, 3, size=int(np.count_nonzero(explore)), dtype=np.int8)
        next_strategies[explore] = (strategies[explore] + offsets) % 3

    consider = (branch >= p.mu_net) & (branch < p.mu_net + p.omega)
    candidates = np.flatnonzero(consider)
    degrees = np.diff(network.adj_indptr)[candidates]
    candidates = candidates[degrees > 0]
    degrees = degrees[degrees > 0]
    if len(candidates):
        offsets = (rng.random(len(candidates)) * degrees).astype(np.int32)
        neighbors = network.adj_indices[network.adj_indptr[candidates] + offsets]
        chance = fermi_probability(payoffs[candidates], payoffs[neighbors], p.beta)
        adopt = rng.random(len(candidates)) < chance
        next_strategies[candidates[adopt]] = strategies[neighbors[adopt]]
    return next_strategies


def exact_strategy_counts(n: int, shares: tuple[float, float, float]) -> np.ndarray:
    """Largest-remainder allocation; integer counts sum exactly to N."""
    shares_array = np.asarray(shares, dtype=float)
    if n <= 0 or shares_array.shape != (3,) or np.any(shares_array < 0) or not np.isclose(shares_array.sum(), 1):
        raise ValueError("Invalid population size or strategy shares")
    raw = n * shares_array
    counts = np.floor(raw).astype(int)
    missing = n - int(counts.sum())
    if missing:
        priority = np.argsort(-(raw - counts), kind="stable")
        counts[priority[:missing]] += 1
    return counts


def initialize_strategies(n: int, regime: str, seed: int) -> np.ndarray:
    if regime not in INITIAL_REGIMES:
        raise ValueError(f"Unknown initial regime: {regime}")
    counts = exact_strategy_counts(n, INITIAL_REGIMES[regime])
    values = np.repeat(np.array([A, D, C], dtype=np.int8), counts)
    return np.random.default_rng(seed).permutation(values)


def paired_initial_state(n: int, regime: str, seed: int,
                         pareto_alpha: float = 1.25) -> tuple[TrustNetwork, np.ndarray, int]:
    """Return a base state shared exactly across all scenarios of this seed."""
    if regime not in INITIAL_REGIMES:
        raise ValueError(f"Unknown initial regime: {regime}")
    base = np.random.SeedSequence([seed, n])
    graph_child, token_child = base.spawn(2)
    graph_seed = int(graph_child.generate_state(1)[0])
    token_seed = int(token_child.generate_state(1)[0])
    regime_id = list(INITIAL_REGIMES).index(regime)
    init_seed = int(np.random.SeedSequence([seed, n, regime_id, 42]).generate_state(1)[0])
    round_seed = int(np.random.SeedSequence([seed, n, regime_id, 99]).generate_state(1)[0])
    network = initialize_network(n, graph_seed, token_seed, pareto_alpha=pareto_alpha)
    return network, initialize_strategies(n, regime, init_seed), round_seed


def simulate_run(network: TrustNetwork, initial_strategies: np.ndarray, scenario: str,
                 round_seed: int, rounds: int, p: SimulationParams = SimulationParams(),
                 experiment: str = "test", init_regime: str = "test",
                 seed: int = 0, return_telemetry: bool = False) -> list[dict[str, object]]:
    """Run independent voting rounds with evolving strategy labels."""
    if rounds < 1 or len(initial_strategies) != network.n:
        raise ValueError("Invalid round count or initial strategy vector")
    strategies = np.asarray(initial_strategies, dtype=np.int8).copy()
    weights = vote_weights(network.token_weights, scenario)
    w_total = float(weights.sum())
    rng = np.random.default_rng(round_seed)
    records: list[dict[str, object]] = []
    for t in range(rounds):
        result = run_delegation_round(
            network, strategies, scenario, rng, gamma=p.gamma, alpha=p.alpha,
            eta=p.eta, power_cap_ratio=p.power_cap_ratio, max_depth=p.max_depth,
            return_telemetry=return_telemetry,
        )
        m = voting_metrics(result.vp_eff)
        a_mask, c_mask = strategies == A, strategies == C
        counts = np.bincount(strategies, minlength=3) / network.n
        tokens = np.bincount(strategies, weights=network.token_weights, minlength=3)
        v_a = float(result.vp_eff[a_mask].sum())
        v_c = float(result.vp_eff[c_mask].sum())
        outcome, i_a, i_c = outcome_from_votes(v_a, v_c, w_total, p.q)
        records.append({
            "experiment": experiment, "N": network.n, "init_regime": init_regime,
            "scenario": scenario, "seed": seed, "round": t,
            "x_A_count": float(counts[A]), "x_D_count": float(counts[D]),
            "x_C_count": float(counts[C]),
            "x_A_token": float(tokens[A]), "x_D_token": float(tokens[D]),
            "x_C_token": float(tokens[C]),
            "v_A_share": v_a / w_total, "v_C_share": v_c / w_total,
            "stuck_share": result.stuck_power / w_total,
            "quorum_met": int(outcome != "no_quorum"),
            "captured": int(i_c), "good_passed": int(i_a), "outcome": outcome,
            "V_tot": m.V_tot, "active_delegate_count": m.active_delegate_count,
            "gini_active": m.gini_active, "gini_all": m.gini_all,
            "nakamoto": m.nakamoto, "shannon_entropy": m.shannon_entropy,
            "shannon_entropy_norm": m.shannon_entropy_norm,
        })
        if return_telemetry:
            records[-1].update(result.telemetry or {})
        payoffs = individual_payoffs(strategies, result.root, outcome, p)
        strategies = update_strategies(strategies, payoffs, network, rng, p)
    return records
