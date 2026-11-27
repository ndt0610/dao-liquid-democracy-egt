"""Phase-5 data integrity, paired sampling and interactive smoke tests."""

import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from dao_egt.snapshot_data import (acquire_sample, clean_votes, fetch_complete_votes,
                                   fit_pareto_tail, verify_saved_sample)
from dao_egt.snapshot_sensitivity import paired_observed_state, sample_observed_weights

ROOT = Path(__file__).resolve().parents[1]


def test_snapshot_pagination_requires_complete_distinct_pages():
    rows = [{"id": str(i)} for i in range(5)]

    def fetch(query, variables):
        skip, first = variables["skip"], variables["first"]
        return {"votes": rows[skip:skip + first]}

    result, counts = fetch_complete_votes("proposal", 5, page_size=2, fetch=fetch)
    assert len(result) == 5 and counts == [2, 2, 1]
    with pytest.raises(ValueError, match="Incomplete"):
        fetch_complete_votes("proposal", 6, page_size=2, fetch=fetch)


def test_snapshot_cleaning_latest_vote_and_invalid_vp():
    rows = [
        {"id": "a", "voter": "0xAA", "vp": 3, "created": 1},
        {"id": "b", "voter": "0xaa", "vp": 5, "created": 2},
        {"id": "c", "voter": "0xbb", "vp": 0, "created": 3},
        {"id": "d", "voter": "0xcc", "vp": "nan", "created": 4},
    ]
    cleaned, counts = clean_votes(rows)
    assert len(cleaned) == 1 and cleaned.vp.iloc[0] == 5
    assert counts["duplicate_voter_rows"] == 1
    assert counts["nonpositive_or_invalid_vp"] == 2


def test_complete_sample_remains_usable_when_pareto_fit_is_not_estimable():
    rows = [{"id": f"vote-{i}", "voter": f"0x{i:040x}", "vp": 1.0,
             "created": i} for i in range(600)]

    def fetch(query, variables):
        if "proposal(id:" in query:
            return {"proposal": {"id": "proposal", "title": "Test", "votes": 600,
                                 "end": 1, "state": "closed", "privacy": "", "type": "basic",
                                 "strategies": [{"name": "erc20-votes"}], "space": {"id": "test.eth"}}}
        skip, first = variables["skip"], variables["first"]
        return {"votes": rows[skip:skip + first]}

    sample, meta = acquire_sample("proposal", fetch=fetch)
    assert len(sample) == 600
    assert meta["tail_fit"]["status"] == "not_estimable"


def test_tail_fit_and_empirical_sampling_are_reproducible():
    rng = np.random.default_rng(17)
    values = rng.pareto(1.5, 850) + 1
    fit = fit_pareto_tail(values, bootstrap=50)
    assert fit["n_tail"] >= 170
    assert fit["alpha_ci95_low"] < fit["alpha_hat"] < fit["alpha_ci95_high"]
    assert 0 <= fit["ks"] <= 1
    weights = sample_observed_weights(values, 500, 4)
    np.testing.assert_array_equal(weights, sample_observed_weights(values, 500, 4))
    assert weights.sum() == pytest.approx(1)
    with pytest.raises(ValueError):
        sample_observed_weights(values, 851, 4)


def test_saved_snapshot_and_paired_graph_state():
    sample = verify_saved_sample(ROOT / "data/snapshot_sample.csv", ROOT / "data/snapshot_meta.json")
    assert len(sample) >= 500
    network, labels, round_seed, digest = paired_observed_state(100, "healthy_start", 7, sample.vp.to_numpy())
    network_again, labels_again, round_again, digest_again = paired_observed_state(
        100, "healthy_start", 7, sample.vp.to_numpy())
    assert network.n == 100 and digest == digest_again and round_seed == round_again
    np.testing.assert_array_equal(network.token_weights, network_again.token_weights)
    np.testing.assert_array_equal(labels, labels_again)


def test_phase5_artifacts_are_separate_from_phase3():
    meta = json.loads((ROOT / "results/raw/phase5_snapshot_run_meta.json").read_text(encoding="utf-8"))
    frame = pd.read_csv(ROOT / "results/raw/phase5_snapshot_seed_summary.csv")
    assert meta["N"] == 500 and meta["rounds"] == 1000
    assert len(frame) == 30 and set(frame.scenario) == {"baseline", "cap_depth", "quadratic"}
    assert (frame.groupby("seed").initial_state_hash.nunique() == 1).all()
    assert (ROOT / "results/tables/table04_snapshot_sensitivity.md").is_file()


def test_app_boots_with_four_lazy_tabs():
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
    assert not app.exception
    assert [tab.label for tab in app.tabs] == ["ODE và tam giác", "Mạng ủy quyền",
                                                "Mô phỏng sống", "Kết quả nghiên cứu"]
    assert len(app.button) == 4  # Three presets and the compute button in the active tab.
    assert len(app.metric) == 1  # The default analytical state is visible immediately.


def test_ode_view_recomputes_and_missing_sample_is_explicit(tmp_path, monkeypatch):
    import app as dashboard

    ode = AppTest.from_string("import app\napp.ode_tab()", default_timeout=60).run()
    ode.button(key="ode_run").click().run()
    assert not ode.exception and len(ode.metric) == 1
    assert int(ode.metric[0].value) >= 1
    monkeypatch.setattr(dashboard, "ROOT", tmp_path)
    sample, meta, error = dashboard.empirical_sample()
    assert sample is None and meta is None and "Chưa có mẫu" in error


def test_delegation_view_one_round_and_node_inspector():
    app = AppTest.from_string("import app\napp.network_tab()", default_timeout=30).run()
    app.button[0].click().run()
    assert not app.exception
    assert len(app.metric) == 5
    assert "Soi đường đi theo ví" in [item.value for item in app.subheader]
    assert "-1" not in app.dataframe[0].value["Đại biểu cuối"].astype(str).values


def test_live_view_small_paired_run_and_research_table():
    live = AppTest.from_string(
        "import app\napp.live_tab(*app.empirical_sample())", default_timeout=60).run()
    # The view's sample/error arguments are passed in the order returned by empirical_sample().
    assert not live.exception
    live.slider[0].set_value(100)
    live.slider[1].set_value(100)
    next(button for button in live.button if button.label == "Chạy mô phỏng ghép cặp").click().run()
    assert not live.exception
    assert len(live.dataframe) >= 1
    research = AppTest.from_string("import app\napp.research_tab(app.empirical_sample()[1])",
                                   default_timeout=30).run()
    assert not research.exception and len(research.dataframe) >= 1
