"""Phase-6 rule semantics and routing conservation."""

import numpy as np

from dao_egt.delegation_graph import D, run_delegation_round, vote_weights
from dao_egt.simulation import SimulationParams, individual_payoffs, paired_initial_state, simulate_run


RULES = ("no_delegation", "baseline", "cap_only", "depth_only", "cap_depth", "quadratic")


def test_routing_partition_and_rule_specific_counters():
    network, labels, seed = paired_initial_state(60, "apathy_high", 7)
    for rule in RULES:
        weights = vote_weights(network.token_weights, rule)
        result = run_delegation_round(network, labels, rule, np.random.default_rng(seed),
                                      return_telemetry=True)
        plain = run_delegation_round(network, labels, rule, np.random.default_rng(seed))
        assert np.array_equal(result.root, plain.root)
        assert np.array_equal(result.delegate, plain.delegate)
        assert np.array_equal(result.vp_eff, plain.vp_eff)
        t = result.telemetry
        assert t is not None
        assert np.isclose(result.vp_eff.sum() + result.stuck_power, weights.sum(), atol=1e-12)
        assert abs(t["d_total_vote_share"] - (
            t["d_to_a_share"] + t["d_to_c_share"] + t["stuck_nonpart_share"] +
            t["stuck_cycle_share"] + t["stuck_exhausted_share"])) < 1e-12
        for side in ("a", "c"):
            assert abs(t[f"d_to_{side}_share"] - t[f"d_first_choice_{side}_share"] -
                       t[f"d_rerouted_to_{side}_share"]) < 1e-12
        assert t["d_to_a_count"] + t["d_to_c_count"] <= int((labels == D).sum())
        if rule in ("baseline", "quadratic", "no_delegation"):
            assert t["d_rerouted_to_a_share"] == t["d_rerouted_to_c_share"] == 0
            assert t["reject_cap_attempts"] == t["reject_depth_attempts"] == 0
        if rule == "depth_only":
            assert t["reject_cap_attempts"] == 0
        if rule == "cap_only":
            assert t["reject_depth_attempts"] == 0
        if rule == "no_delegation":
            assert np.all(result.root[labels == D] == -1)
            assert t["stuck_nonpart_share"] == t["d_total_vote_share"]
            assert t["d_to_a_count"] == t["d_to_c_count"] == 0
            payoff = individual_payoffs(labels, result.root, "good", SimulationParams())
            assert np.allclose(payoff[labels == D], 2 - .05 - .60)


def test_phase6_round0_reproducibility_and_paired_initial_state():
    network, labels, seed = paired_initial_state(50, "healthy_start", 3)
    for rule in RULES:
        params = SimulationParams(gamma=0 if rule == "no_delegation" else .90)
        first = simulate_run(network, labels, rule, seed, 2, params, return_telemetry=True)
        repeat = simulate_run(network, labels, rule, seed, 2, params, return_telemetry=True)
        assert first == repeat
        assert first[0]["round"] == 0
        assert first[0]["d_total_vote_share"] >= 0


def test_phase6_deliverables_exist():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    for name in ("table05_mechanism_ablation.csv", "table05_mechanism_ablation.md",
                 "table06_decoupling_boundary.csv", "table06_decoupling_boundary.md"):
        assert (root / "results" / "tables" / name).stat().st_size > 0
    for name in ("fig08_mechanism_ablation_routing.png", "fig09_decoupling_boundary.png"):
        assert (root / "results" / "figures" / name).stat().st_size > 0
    assert (root / "REPORT.md").stat().st_size > 0


def test_saved_phase6_seed_windows_conserve_d_vote_weight():
    from pathlib import Path
    import pandas as pd
    root = Path(__file__).resolve().parents[1]
    data = pd.read_csv(root / "results" / "raw" / "phase6_seed_windows.csv")
    a = data[data.study == "6A"]
    assert len(a) == 2 * 20 * 6 * 3
    parts = (a.d_to_a_share + a.d_to_c_share + a.stuck_nonpart_share +
             a.stuck_cycle_share + a.stuck_exhausted_share)
    assert np.allclose(parts, a.d_total_vote_share, atol=1e-12, rtol=0)
    assert np.allclose(a.d_to_a_share, a.d_first_choice_a_share + a.d_rerouted_to_a_share,
                       atol=1e-12, rtol=0)
    assert np.allclose(a.d_to_c_share, a.d_first_choice_c_share + a.d_rerouted_to_c_share,
                       atol=1e-12, rtol=0)
