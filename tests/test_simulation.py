import json
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pytest

from dao_egt.delegation_graph import A, C, D, BASELINE, CAP_DEPTH, QUADRATIC
from dao_egt.simulation import (
    SimulationParams, exact_strategy_counts, fermi_probability,
    individual_payoffs, outcome_from_votes, paired_initial_state,
    simulate_run, update_strategies,
)


def _small_run_signature(seed):
    network, initial, round_seed = paired_initial_state(30, "apathy_high", seed)
    records = simulate_run(network, initial, BASELINE, round_seed, 8, seed=seed)
    return json.dumps(records, sort_keys=True)


def test_determinism_in_process_and_worker_pool():
    expected = _small_run_signature(7)
    assert expected == _small_run_signature(7)
    with ProcessPoolExecutor(max_workers=2) as pool:
        actual = list(pool.map(_small_run_signature, [7, 7]))
    assert actual == [expected, expected]


def test_paired_seed_reuses_network_tokens_and_initial_labels():
    states = [paired_initial_state(50, "healthy_start", 11) for _ in
              (BASELINE, CAP_DEPTH, QUADRATIC)]
    first_network, first_strategies, first_round_seed = states[0]
    for network, strategies, round_seed in states[1:]:
        np.testing.assert_array_equal(network.adj_indptr, first_network.adj_indptr)
        np.testing.assert_array_equal(network.adj_indices, first_network.adj_indices)
        np.testing.assert_array_equal(network.token_weights, first_network.token_weights)
        np.testing.assert_array_equal(strategies, first_strategies)
        assert round_seed == first_round_seed
    np.testing.assert_array_equal(np.bincount(first_strategies, minlength=3), [35, 10, 5])
    np.testing.assert_array_equal(exact_strategy_counts(500, (0.25, 0.55, 0.20)), [125, 275, 100])


def test_no_quorum_and_exact_tie_outcomes():
    assert outcome_from_votes(0.04, 0.05, 1.0) == ("no_quorum", 0.0, 0.0)
    assert outcome_from_votes(0.5, 0.5, 1.0) == ("good", 1.0, 0.0)
    assert outcome_from_votes(0.49, 0.51, 1.0) == ("capture", 0.0, 1.0)


def test_payoffs_match_hand_calculation_in_good_capture_and_stuck_cases():
    strategies = np.array([A, D, D, D, C], dtype=np.int8)
    roots = np.array([0, 0, 4, -1, 4], dtype=np.int32)
    p = SimulationParams()
    good = individual_payoffs(strategies, roots, "good", p)
    np.testing.assert_allclose(good, [1.6, 1.95, 1.35, 1.35, 1.4])
    capture = individual_payoffs(strategies, roots, "capture", p)
    np.testing.assert_allclose(capture,
                               [-3.4, -3.05, -3.65, -3.65,
                                2.5 / (1 / 5 + 0.25) - 3 - 0.6])
    no_quorum = individual_payoffs(strategies, roots, "no_quorum", p)
    np.testing.assert_allclose(no_quorum, [-0.4, -0.05, -0.65, -0.65, -0.6])


def test_fermi_and_exploration_boundaries():
    assert fermi_probability(-10, 10, beta=0) == pytest.approx(0.5)
    network, strategies, _ = paired_initial_state(30, "healthy_start", 4)
    payoffs = np.linspace(-1, 1, 30)
    unchanged = update_strategies(strategies, payoffs, network, np.random.default_rng(1),
                                  SimulationParams(omega=0, mu_net=0))
    np.testing.assert_array_equal(unchanged, strategies)
    explored = update_strategies(strategies, payoffs, network, np.random.default_rng(1),
                                 SimulationParams(omega=0, mu_net=1))
    assert np.all(explored != strategies)


@pytest.mark.parametrize("scenario", [BASELINE, CAP_DEPTH, QUADRATIC])
def test_every_logged_round_conserves_shares(scenario):
    network, initial, round_seed = paired_initial_state(50, "apathy_high", 5)
    rows = simulate_run(network, initial, scenario, round_seed, 12)
    assert len(rows) == 12
    for t, row in enumerate(rows):
        assert row["round"] == t
        assert row["x_A_count"] + row["x_D_count"] + row["x_C_count"] == pytest.approx(1)
        assert row["x_A_token"] + row["x_D_token"] + row["x_C_token"] == pytest.approx(1)
        assert row["v_A_share"] + row["v_C_share"] + row["stuck_share"] == pytest.approx(1)
        assert row["quorum_met"] == row["captured"] + row["good_passed"]
        assert row["captured"] + row["good_passed"] <= 1
