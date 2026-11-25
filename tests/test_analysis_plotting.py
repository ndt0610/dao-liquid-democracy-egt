from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from dao_egt.analysis import (SUMMARY_METRICS, early_mechanism, holm_adjust,
                              main_summary, paired_wilcoxon)
from scripts.analyze_phase4 import _early_markdown


ROOT = Path(__file__).resolve().parents[1]


def test_wilcoxon_all_ties_and_paired_nan_deletion():
    same = paired_wilcoxon([0, 1, 1], [0, 1, 1], higher_is_better=False)
    assert same["n_pairs"] == 3 and same["n_tied"] == 3
    assert same["wilcoxon_stat"] == 0 and same["p_value"] == 1
    mixed = paired_wilcoxon([0, np.nan, 2, 3], [1, 5, 1, np.nan], higher_is_better=True)
    assert mixed["n_pairs"] == 2 and mixed["n_nonzero"] == 2
    assert mixed["n_improved"] == 1 and mixed["n_worsened"] == 1
    assert mixed["median_diff"] == pytest.approx(0)


def test_holm_adjust_handles_nan_and_preserves_step_down_monotonicity():
    values = holm_adjust([0.01, 0.04, 0.03, np.nan])
    np.testing.assert_allclose(values[:3], [0.03, 0.06, 0.06])
    assert np.isnan(values[3])


def test_main_summary_reports_bimodal_seed_counts_and_both_windows():
    rows = []
    for seed, tail in enumerate((0.0, 1.0, 0.5)):
        row = {"experiment": "main", "N": 500, "init_regime": "healthy_start",
               "scenario": "quadratic", "seed": seed}
        for source in SUMMARY_METRICS.values():
            row[f"all_{source}"] = 0.2 + seed * 0.1
            row[f"tail_{source}"] = 0.4 + seed * 0.1
        row["tail_capture_rate"] = tail
        rows.append(row)
    aggregate = pd.DataFrame([{"experiment": "main", "N": 500,
                               "init_regime": "healthy_start", "scenario": "quadratic"}])
    result = main_summary(pd.DataFrame(rows), aggregate)
    assert len(result) == len(SUMMARY_METRICS)
    capture = result[result.metric == "capture_rate"].iloc[0]
    assert (capture.n_seeds_zero_tail_capture, capture.n_seeds_full_tail_capture,
            capture.n_seeds_mixed) == (1, 1, 1)
    assert capture.all_mean == pytest.approx(0.3)
    assert capture.tail_median == pytest.approx(0.5)


def test_early_mechanism_first_capture_and_never_capture():
    rows = []
    for seed in (0, 1):
        for t in range(3):
            item = {"seed": seed, "round": t, "captured": int(seed == 0 and t == 2)}
            item.update({field: 0.1 * (seed + 1) + t * 0.01 for field in
                         ("v_A_share", "v_C_share", "stuck_share", "gini_all",
                          "nakamoto", "active_delegate_count")})
            rows.append(item)
    key = ("main", 500, "healthy_start", "baseline")
    result = early_mechanism({key: pd.DataFrame(rows)}).iloc[0]
    assert result.n_seeds_ever_captured == 1
    assert result.n_seeds_never_captured == 1
    assert result.first_capture_round_median == 2
    assert result.early_capture_rate_mean == pytest.approx(1 / 6)
    assert result.round0_capture_rate_mean == 0
    assert result.round0_v_A_share_mean == pytest.approx(0.15)
    markdown = _early_markdown(pd.DataFrame([result]))
    assert "| capture_rate | 0.167 | 0.167 | 0.000 | 0.000 |" in markdown
    assert "| v_A_share | 0.160 | 0.160 | 0.150 | 0.150 |" in markdown


def test_all_seven_figures_and_three_tables_exist_and_are_nonempty():
    figures = ROOT / "results" / "figures"
    tables = ROOT / "results" / "tables"
    for number in range(1, 8):
        matches = list(figures.glob(f"fig{number:02d}_*.png"))
        assert len(matches) == 1 and matches[0].stat().st_size > 1000
    for stem in ("table01_main_summary", "table02_paired_tests", "table03_early_mechanism"):
        for extension in ("csv", "md"):
            path = tables / f"{stem}.{extension}"
            assert path.is_file() and path.stat().st_size > 100
