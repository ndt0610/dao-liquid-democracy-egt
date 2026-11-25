import networkx as nx
import numpy as np
import pytest

from dao_egt.delegation_graph import (
    A, C, D, CAP_DEPTH, BASELINE, QUADRATIC,
    initialize_network, network_from_graph, resolve_cap_depth,
    resolve_unrestricted, run_delegation_round, vote_weights,
)


def _prefs(n, mapping):
    return [np.asarray(mapping.get(i, []), dtype=np.int32) for i in range(n)]


def test_pareto_network_is_reproducible_and_csr():
    first = initialize_network(50, graph_seed=11, token_seed=19)
    second = initialize_network(50, graph_seed=11, token_seed=19)
    assert first.n == 50
    assert first.adj_indptr.dtype == np.int32
    assert first.adj_indices.dtype == np.int32
    assert first.adj_indptr[-1] == len(first.adj_indices)
    assert first.token_weights.sum() == pytest.approx(1.0)
    np.testing.assert_array_equal(first.adj_indices, second.adj_indices)
    np.testing.assert_array_equal(first.token_weights, second.token_weights)
    np.testing.assert_allclose(vote_weights(first.token_weights, QUADRATIC),
                               np.sqrt(first.token_weights))


def test_cycle_and_tail_abstain_without_recursion():
    strategies = np.array([A, D, D, D, D], dtype=np.int8)
    weights = np.array([0.2] * 5)
    delegates = np.array([-1, 2, 3, 1, 1], dtype=np.int32)
    result = resolve_unrestricted(strategies, weights, delegates)
    np.testing.assert_array_equal(result.root, [0, -1, -1, -1, -1])
    assert result.vp_eff[0] == pytest.approx(0.2)
    assert result.stuck_power == pytest.approx(0.8)
    assert result.vp_eff.sum() + result.stuck_power == pytest.approx(1.0)


def test_unrestricted_long_chain_has_correct_root_and_depth():
    n = 1500  # exceeds the usual recursion limit
    strategies = np.full(n, D, dtype=np.int8)
    strategies[-1] = A
    delegate = np.arange(1, n + 1, dtype=np.int32)
    delegate[-1] = -1
    result = resolve_unrestricted(strategies, np.full(n, 1 / n), delegate)
    assert result.root[0] == n - 1
    assert result.depth[0] == n - 1
    assert result.vp_eff[-1] == pytest.approx(1.0)
    assert result.stuck_power == 0


def test_deferred_binding_preserves_two_hop_chain():
    # Order makes node 2 wait for node 1, which binds to A later in pass 0.
    strategies = np.array([A, D, D], dtype=np.int8)
    weights = np.array([0.4, 0.3, 0.3])
    preferences = _prefs(3, {1: [0], 2: [1]})
    result = resolve_cap_depth(strategies, weights, preferences,
                               participating=np.array([False, True, True]),
                               order=np.array([2, 1]), power_cap_ratio=1.0, max_depth=2)
    np.testing.assert_array_equal(result.root, [0, 0, 0])
    np.testing.assert_array_equal(result.depth, [0, 1, 2])
    assert result.vp_eff[0] == pytest.approx(1.0)


def test_depth_three_is_rejected_or_redirected():
    strategies = np.array([A, D, D, D, A], dtype=np.int8)
    weights = np.array([0.2] * 5)
    preferences = _prefs(5, {1: [0], 2: [1], 3: [2, 4]})
    result = resolve_cap_depth(strategies, weights, preferences,
                               participating=np.array([False, True, True, True, False]),
                               order=np.array([1, 2, 3]), power_cap_ratio=1.0, max_depth=2)
    assert result.depth[1] == 1 and result.depth[2] == 2
    assert result.root[3] == 4 and result.depth[3] == 1
    assert result.delegate[3] == 4


def test_fallback_breaks_wait_cycle_and_uses_later_anchor():
    strategies = np.array([A, D, D], dtype=np.int8)
    weights = np.array([0.4, 0.3, 0.3])
    preferences = _prefs(3, {1: [2, 0], 2: [1]})
    result = resolve_cap_depth(strategies, weights, preferences,
                               participating=np.array([False, True, True]),
                               order=np.array([1, 2]), power_cap_ratio=1.0, max_depth=2)
    np.testing.assert_array_equal(result.root, [0, 0, 0])
    np.testing.assert_array_equal(result.depth, [0, 1, 2])


def test_cap_accepts_only_power_that_fits():
    strategies = np.array([A, D, D, C], dtype=np.int8)
    weights = np.array([0.10, 0.07, 0.07, 0.76])
    result = resolve_cap_depth(strategies, weights,
                               _prefs(4, {1: [0], 2: [0]}),
                               participating=np.array([False, True, True, False]),
                               order=np.array([1, 2]), power_cap_ratio=0.20, max_depth=2)
    assert result.vp_eff[0] == pytest.approx(0.17)
    assert result.root[1] == 0 and result.root[2] == -1
    assert result.vp_eff[3] == pytest.approx(0.76)
    assert result.stuck_power == pytest.approx(0.07)


def test_cap_does_not_strip_whales_own_vote():
    strategies = np.array([A, D, D, D, D], dtype=np.int8)
    weights = np.array([0.6, 0.1, 0.1, 0.1, 0.1])
    result = resolve_cap_depth(strategies, weights,
                               _prefs(5, {1: [0], 2: [0], 3: [0], 4: [0]}),
                               participating=np.array([False, True, True, True, True]),
                               order=np.array([1, 2, 3, 4]),
                               power_cap_ratio=0.10, max_depth=2)
    assert result.vp_eff[0] == pytest.approx(0.6)
    assert result.depth[0] == 0
    assert result.stuck_power == pytest.approx(0.4)


def test_all_delegators_have_zero_turnout():
    strategies = np.full(3, D, dtype=np.int8)
    weights = np.array([0.2, 0.3, 0.5])
    unlimited = resolve_unrestricted(strategies, weights, np.array([1, 2, 0]))
    capped = resolve_cap_depth(strategies, weights, _prefs(3, {0: [1], 1: [2], 2: [0]}),
                               participating=np.ones(3, dtype=bool), order=np.array([0, 1, 2]))
    for result in (unlimited, capped):
        assert result.vp_eff.sum() == 0
        assert result.stuck_power == pytest.approx(1.0)


@pytest.mark.parametrize("scenario", [BASELINE, CAP_DEPTH, QUADRATIC])
def test_random_graph_conserves_weight_and_cap(scenario):
    network = initialize_network(80, graph_seed=7, token_seed=13)
    rng = np.random.default_rng(17)
    strategies = rng.choice(np.array([A, D, C], dtype=np.int8), size=network.n,
                            p=[0.3, 0.55, 0.15])
    weights = vote_weights(network.token_weights, scenario)
    cap = 0.10 * weights.sum()
    for _ in range(20):
        result = run_delegation_round(network, strategies, scenario, rng)
        assert abs(result.vp_eff.sum() + result.stuck_power - weights.sum()) < 1e-12
        assert np.all(result.vp_eff[strategies == D] == 0)
        if scenario == CAP_DEPTH:
            assert np.all(result.depth[result.root >= 0] <= 2)
            anchors = strategies != D
            assert np.all(result.vp_eff[anchors] <= np.maximum(weights[anchors], cap) + 1e-12)


def test_isolated_delegator_abstains():
    graph = nx.Graph()
    graph.add_nodes_from(range(2))
    network = network_from_graph(graph, np.array([0.5, 0.5]))
    result = run_delegation_round(network, np.array([A, D], dtype=np.int8),
                                  BASELINE, np.random.default_rng(1), gamma=1)
    assert result.vp_eff[0] == pytest.approx(0.5)
    assert result.stuck_power == pytest.approx(0.5)
