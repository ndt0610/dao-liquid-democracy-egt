"""Phase-2 trust graph generation and one-round delegation resolution.

Strategy codes: 0=A, 1=D, 2=C. NetworkX is used only to generate the static
trust graph; repeated round operations use compact NumPy CSR adjacency.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import networkx as nx
import numpy as np

A, D, C = 0, 1, 2
BASELINE, CAP_DEPTH, QUADRATIC = "baseline", "cap_depth", "quadratic"
NO_DELEGATION, CAP_ONLY, DEPTH_ONLY = "no_delegation", "cap_only", "depth_only"


@dataclass(frozen=True)
class TrustNetwork:
    adj_indptr: np.ndarray
    adj_indices: np.ndarray
    token_weights: np.ndarray

    @property
    def n(self) -> int:
        return len(self.token_weights)

    def neighbors(self, node: int) -> np.ndarray:
        return self.adj_indices[self.adj_indptr[node]:self.adj_indptr[node + 1]]


@dataclass(frozen=True)
class DelegationResult:
    root: np.ndarray
    depth: np.ndarray
    delegate: np.ndarray
    vp_eff: np.ndarray
    stuck_power: float
    total_vote_weight: float
    telemetry: dict[str, float | int] | None = None


def network_from_graph(graph: nx.Graph, token_weights: np.ndarray) -> TrustNetwork:
    """Convert a graph with nodes 0..N-1 to sorted int32 CSR adjacency."""
    weights = np.asarray(token_weights, dtype=float)
    n = len(weights)
    if set(graph.nodes) != set(range(n)):
        raise ValueError("Graph nodes must be exactly 0..N-1")
    if not np.all(np.isfinite(weights)) or np.any(weights < 0) or weights.sum() <= 0:
        raise ValueError("Token weights must be finite, nonnegative, and nonzero")
    indptr = np.empty(n + 1, dtype=np.int32)
    indptr[0] = 0
    chunks = []
    for node in range(n):
        neighbors = np.fromiter(sorted(graph.neighbors(node)), dtype=np.int32)
        chunks.append(neighbors)
        indptr[node + 1] = indptr[node] + len(neighbors)
    indices = np.concatenate(chunks) if chunks else np.empty(0, dtype=np.int32)
    return TrustNetwork(indptr, indices, weights.copy())


def initialize_network(
    n: int,
    graph_seed: int,
    token_seed: int,
    pareto_alpha: float = 1.25,
    m: int = 4,
    wealth_mode: str = "independent",
) -> TrustNetwork:
    """BA trust graph with independently sampled, normalized Pareto tokens."""
    if n <= m or m < 1 or pareto_alpha <= 0 or wealth_mode != "independent":
        raise ValueError("Require n > m >= 1, positive Pareto alpha, and independent wealth")
    graph = nx.barabasi_albert_graph(n=n, m=m, seed=graph_seed)
    rng = np.random.default_rng(token_seed)
    raw = rng.pareto(a=pareto_alpha, size=n) + 1.0
    if not np.all(np.isfinite(raw)):
        raise ArithmeticError("Pareto draw overflowed")
    weights = raw / raw.sum()
    return network_from_graph(graph, weights)


def vote_weights(token_weights: np.ndarray, scenario: str) -> np.ndarray:
    weights = np.asarray(token_weights, dtype=float)
    if weights.ndim != 1 or not np.all(np.isfinite(weights)) or np.any(weights < 0):
        raise ValueError("Token weights must be a finite nonnegative vector")
    if scenario in (BASELINE, CAP_DEPTH, NO_DELEGATION, CAP_ONLY, DEPTH_ONLY):
        return weights.copy()
    if scenario == QUADRATIC:
        return np.sqrt(weights)
    raise ValueError(f"Unknown scenario: {scenario}")


def _validate_round(strategies: np.ndarray, weights: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    strategies = np.asarray(strategies, dtype=np.int8)
    weights = np.asarray(weights, dtype=float)
    if strategies.ndim != 1 or weights.shape != strategies.shape:
        raise ValueError("Strategies and vote weights must be equal-length vectors")
    if not np.all(np.isin(strategies, (A, D, C))):
        raise ValueError("Unknown strategy code")
    if not np.all(np.isfinite(weights)) or np.any(weights < 0) or weights.sum() <= 0:
        raise ValueError("Vote weights must be finite, nonnegative, and nonzero")
    return strategies, weights


def _make_result(root: np.ndarray, depth: np.ndarray, delegate: np.ndarray,
                 weights: np.ndarray, vp_eff: np.ndarray | None = None) -> DelegationResult:
    if vp_eff is None:
        vp_eff = np.zeros(len(weights), dtype=float)
        valid = root >= 0
        np.add.at(vp_eff, root[valid], weights[valid])
    stuck = float(np.sum(weights[root < 0]))
    total = float(np.sum(weights))
    if not np.isclose(float(np.sum(vp_eff)) + stuck, total, rtol=0, atol=1e-12):
        raise ArithmeticError("Delegation did not conserve vote weight")
    return DelegationResult(root, depth, delegate, vp_eff, stuck, total)


def resolve_unrestricted(strategies: np.ndarray, weights: np.ndarray,
                         delegate: np.ndarray) -> DelegationResult:
    """Resolve a functional delegation graph iteratively in O(N) time."""
    strategies, weights = _validate_round(strategies, weights)
    n = len(strategies)
    delegate = np.asarray(delegate, dtype=np.int32)
    if delegate.shape != (n,) or np.any((delegate < -1) | (delegate >= n)):
        raise ValueError("Invalid delegate index")
    if np.any(delegate[strategies != D] != -1):
        raise ValueError("A/C nodes must vote for themselves, not delegate")
    root = np.full(n, -2, dtype=np.int32)
    depth = np.full(n, -1, dtype=np.int32)
    state = np.zeros(n, dtype=np.int8)  # 0 unseen, 1 visiting, 2 resolved
    for node in np.flatnonzero(strategies != D):
        root[node] = node
        depth[node] = 0
        state[node] = 2

    for start in range(n):
        if state[start] == 2:
            continue
        path: list[int] = []
        current = start
        while True:
            if state[current] == 2:
                terminal_root = int(root[current])
                terminal_depth = int(depth[current])
                break
            if state[current] == 1:
                terminal_root, terminal_depth = -1, -1  # cycle and its tail abstain
                break
            state[current] = 1
            path.append(current)
            next_node = int(delegate[current])
            if next_node == -1:
                terminal_root, terminal_depth = -1, -1
                break
            current = next_node
        for node in reversed(path):
            if terminal_root >= 0:
                terminal_depth += 1
                depth[node] = terminal_depth
            root[node] = terminal_root
            state[node] = 2
    return _make_result(root, depth, delegate.copy(), weights)


def resolve_cap_depth(
    strategies: np.ndarray,
    weights: np.ndarray,
    preferences: list[np.ndarray],
    participating: np.ndarray,
    order: np.ndarray,
    power_cap_ratio: float = 0.10,
    max_depth: int = 2,
    attempts: dict[str, int] | None = None,
) -> DelegationResult:
    """Deferred-pass binding; each accepted edge points to an already resolved node."""
    strategies, weights = _validate_round(strategies, weights)
    n = len(strategies)
    participating = np.asarray(participating, dtype=bool)
    order = np.asarray(order, dtype=np.int32)
    if len(preferences) != n or participating.shape != (n,):
        raise ValueError("Preferences and participation must cover all nodes")
    if np.any(participating & (strategies != D)):
        raise ValueError("Only D nodes may participate in delegation")
    expected = np.flatnonzero(participating)
    if len(order) != len(expected) or set(map(int, order)) != set(map(int, expected)):
        raise ValueError("Order must be a permutation of participating D nodes")
    if not 0 < power_cap_ratio <= 1 or max_depth < 1:
        raise ValueError("Invalid cap or depth")
    for pref in preferences:
        pref = np.asarray(pref)
        if np.any((pref < 0) | (pref >= n)):
            raise ValueError("Preference contains invalid node index")

    cap = power_cap_ratio * float(weights.sum())
    root = np.full(n, -1, dtype=np.int32)
    depth = np.full(n, -1, dtype=np.int32)
    delegate = np.full(n, -1, dtype=np.int32)
    vp_eff = np.zeros(n, dtype=float)
    anchors = strategies != D
    root[anchors] = np.flatnonzero(anchors)
    depth[anchors] = 0
    vp_eff[anchors] = weights[anchors]  # own vote is never capped
    root[participating] = -2
    ptr = np.zeros(n, dtype=np.int32)

    # At most N successful bindings are possible; stop on a pass with no progress.
    for _ in range(n):
        bound_this_pass = 0
        for u in order:
            u = int(u)
            if root[u] != -2:
                continue
            prefs = preferences[u]
            while ptr[u] < len(prefs):
                v = int(prefs[ptr[u]])
                candidate_root = int(root[v])
                if candidate_root == -2:
                    break  # wait for this candidate to resolve in a later pass
                if candidate_root == -1:
                    ptr[u] += 1
                    continue
                if depth[v] + 1 > max_depth:
                    if attempts is not None:
                        attempts["reject_depth_attempts"] += 1
                    ptr[u] += 1
                    continue
                if vp_eff[candidate_root] + weights[u] > cap + 1e-14:
                    if attempts is not None:
                        attempts["reject_cap_attempts"] += 1
                        attempts["reject_cap_on_a" if strategies[candidate_root] == A else "reject_cap_on_c"] += 1
                    ptr[u] += 1
                    continue
                root[u] = candidate_root
                depth[u] = depth[v] + 1
                delegate[u] = v
                vp_eff[candidate_root] += weights[u]
                bound_this_pass += 1
                break
            if root[u] == -2 and ptr[u] == len(prefs):
                root[u] = -1
        if bound_this_pass == 0:
            # No pending candidate can resolve in an identical ordinary pass.
            # The final sweep may skip unresolved choices and use later anchors.
            break

    # If the ordinary passes stopped early, run the required fallback sweep.
    if np.any(root == -2):
        for u in order:
            u = int(u)
            if root[u] != -2:
                continue
            prefs = preferences[u]
            while ptr[u] < len(prefs):
                v = int(prefs[ptr[u]])
                candidate_root = int(root[v])
                if candidate_root < 0:
                    if attempts is not None and candidate_root == -2:
                        attempts["reject_unresolved_fallback_attempts"] += 1
                    ptr[u] += 1
                    continue
                if depth[v] + 1 > max_depth:
                    if attempts is not None:
                        attempts["reject_depth_attempts"] += 1
                    ptr[u] += 1
                    continue
                if vp_eff[candidate_root] + weights[u] > cap + 1e-14:
                    if attempts is not None:
                        attempts["reject_cap_attempts"] += 1
                        attempts["reject_cap_on_a" if strategies[candidate_root] == A else "reject_cap_on_c"] += 1
                    ptr[u] += 1
                    continue
                root[u] = candidate_root
                depth[u] = depth[v] + 1
                delegate[u] = v
                vp_eff[candidate_root] += weights[u]
                break
            if root[u] == -2:
                root[u] = -1
    if np.any(root == -2):
        raise ArithmeticError("Unresolved delegation after fallback")
    return _make_result(root, depth, delegate, weights, vp_eff)


def _attraction(neighbors: np.ndarray, strategies: np.ndarray, weights: np.ndarray,
                alpha: float, eta: float) -> np.ndarray:
    multipliers = np.where(strategies[neighbors] == C, alpha,
                           np.where(strategies[neighbors] == D, eta, 1.0))
    return weights[neighbors] * multipliers


def run_delegation_round(
    network: TrustNetwork,
    strategies: np.ndarray,
    scenario: str,
    rng: np.random.Generator,
    gamma: float = 0.90,
    alpha: float = 1.50,
    eta: float = 1.00,
    power_cap_ratio: float = 0.10,
    max_depth: int = 2,
    return_telemetry: bool = False,
) -> DelegationResult:
    """Sample one round's D choices and resolve their effective vote power."""
    strategies = np.asarray(strategies, dtype=np.int8)
    weights = vote_weights(network.token_weights, scenario)
    strategies, weights = _validate_round(strategies, weights)
    if len(strategies) != network.n or not 0 <= gamma <= 1 or alpha <= 0 or eta <= 0:
        raise ValueError("Invalid network length or delegation parameters")
    participating = (strategies == D) & (rng.random(network.n) < gamma)
    if scenario == NO_DELEGATION:
        participating[:] = False
        result = resolve_unrestricted(strategies, weights, np.full(network.n, -1, dtype=np.int32))
        return _with_telemetry(result, strategies, weights, participating, None, None, return_telemetry)
    if scenario in (BASELINE, QUADRATIC):
        delegate = np.full(network.n, -1, dtype=np.int32)
        for u in np.flatnonzero(participating):
            neighbors = network.neighbors(int(u))
            if len(neighbors) == 0:
                continue
            scores = _attraction(neighbors, strategies, weights, alpha, eta)
            total = float(scores.sum())
            if total <= 0:
                continue
            draw = rng.random() * total
            idx = min(int(np.searchsorted(np.cumsum(scores), draw, side="right")), len(neighbors) - 1)
            delegate[u] = neighbors[idx]
        result = resolve_unrestricted(strategies, weights, delegate)
        return _with_telemetry(result, strategies, weights, participating, None, None, return_telemetry)

    if scenario not in (CAP_DEPTH, CAP_ONLY, DEPTH_ONLY):
        raise ValueError(f"Unknown scenario: {scenario}")
    preferences: list[np.ndarray] = [np.empty(0, dtype=np.int32) for _ in range(network.n)]
    for u in np.flatnonzero(participating):
        neighbors = network.neighbors(int(u))
        if len(neighbors) == 0:
            continue
        scores = _attraction(neighbors, strategies, weights, alpha, eta)
        positive = scores > 0
        neighbors = neighbors[positive]
        scores = scores[positive]
        if len(neighbors):
            keys = -np.log(np.maximum(rng.random(len(neighbors)), np.finfo(float).tiny)) / scores
            preferences[u] = neighbors[np.argsort(keys)]
    order = rng.permutation(np.flatnonzero(participating)).astype(np.int32)
    attempts = {key: 0 for key in ("reject_cap_attempts", "reject_cap_on_a", "reject_cap_on_c",
                                  "reject_depth_attempts", "reject_unresolved_fallback_attempts")}
    result = resolve_cap_depth(strategies, weights, preferences, participating, order,
                               power_cap_ratio=1.0 if scenario == DEPTH_ONLY else power_cap_ratio,
                               max_depth=network.n if scenario == CAP_ONLY else max_depth,
                               attempts=attempts if return_telemetry else None)
    return _with_telemetry(result, strategies, weights, participating, preferences,
                           attempts, return_telemetry)


def _with_telemetry(result: DelegationResult, strategies: np.ndarray, weights: np.ndarray,
                    participating: np.ndarray, preferences: list[np.ndarray] | None,
                    attempts: dict[str, int] | None, enabled: bool) -> DelegationResult:
    if not enabled:
        return result
    d = strategies == D
    total = float(weights.sum())
    first = np.zeros(len(d), dtype=bool)
    if preferences is None:
        first = participating & (result.delegate >= 0)
    else:
        for u in np.flatnonzero(d):
            first[u] = bool(len(preferences[u]) and result.delegate[u] == preferences[u][0])
    resolved = d & (result.root >= 0)
    to_a = resolved & (strategies[np.maximum(result.root, 0)] == A)
    to_c = resolved & ~to_a
    stuck_nonpart = d & ~participating
    stuck_other = d & participating & (result.root < 0)
    values: dict[str, float | int] = {"d_total_vote_share": float(weights[d].sum() / total)}
    for name, mask in (("d_to_a", to_a), ("d_to_c", to_c)):
        values[name + "_count"] = int(mask.sum())
        values[name + "_share"] = float(weights[mask].sum() / total)
        values["d_first_choice_" + name[-1] + "_share"] = float(weights[mask & first].sum() / total)
        values["d_rerouted_to_" + name[-1] + "_share"] = float(weights[mask & ~first].sum() / total)
    values["stuck_nonpart_share"] = float(weights[stuck_nonpart].sum() / total)
    values["stuck_cycle_share"] = float(weights[stuck_other].sum() / total) if preferences is None else 0.0
    values["stuck_exhausted_share"] = float(weights[stuck_other].sum() / total) if preferences is not None else 0.0
    values.update(attempts or {key: 0 for key in ("reject_cap_attempts", "reject_cap_on_a",
                                                "reject_cap_on_c", "reject_depth_attempts",
                                                "reject_unresolved_fallback_attempts")})
    return replace(result, telemetry=values)
