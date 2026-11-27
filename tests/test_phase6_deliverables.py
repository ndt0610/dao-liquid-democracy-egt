"""Read-only checks of the submitted evidence and selected report claims."""

from pathlib import Path
import re
from urllib.parse import unquote

import numpy as np
import pandas as pd
import pytest
from PIL import Image

from dao_egt.analysis import holm_adjust


ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "results" / "tables"
FIGURES = ROOT / "results" / "figures"


def _single(frame: pd.DataFrame, **conditions) -> pd.Series:
    for column, value in conditions.items():
        frame = frame.loc[frame[column].eq(value)]
    assert len(frame) == 1, conditions
    return frame.iloc[0]


def _reported(report: str, pattern: str) -> tuple[float, ...]:
    match = re.search(pattern, report)
    assert match is not None, pattern
    return tuple(float(value.replace(",", ".")) for value in match.groups())


def test_submission_files_and_png_resolution():
    for name in ("REPORT.md", "README.md", "MATH_SPEC.md"):
        assert (ROOT / name).stat().st_size > 0
    for index in range(1, 7):
        for path in TABLES.glob(f"table{index:02d}_*"):
            assert path.stat().st_size > 0
        assert len(list(TABLES.glob(f"table{index:02d}_*.csv"))) == 1
        assert len(list(TABLES.glob(f"table{index:02d}_*.md"))) == 1
    images = sorted(FIGURES.glob("fig*.png"))
    assert len(images) == 9
    assert [path.name[:5] for path in images] == [f"fig{i:02d}" for i in range(1, 10)]
    for path in images:
        assert path.stat().st_size > 0
        with Image.open(path) as image:
            assert image.size[0] > 0 and image.size[1] > 0
            assert all(295 <= dpi <= 305 for dpi in image.info["dpi"])
            image.verify()


@pytest.mark.parametrize("name", ("README.md", "REPORT.md"))
def test_internal_markdown_links_resolve(name: str):
    document = ROOT / name
    text = document.read_text(encoding="utf-8")
    for target in re.findall(r"!?\[[^]]*\]\(([^)]+)\)", text):
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        path = unquote(target.split("#", 1)[0])
        assert (document.parent / path).exists(), f"{name}: {target}"


def test_report_key_numbers_match_saved_tables():
    report = (ROOT / "REPORT.md").read_text(encoding="utf-8")
    t01 = pd.read_csv(TABLES / "table01_main_summary.csv")
    t02 = pd.read_csv(TABLES / "table02_paired_tests.csv")
    t04 = pd.read_csv(TABLES / "table04_snapshot_sensitivity.csv")
    t05 = pd.read_csv(TABLES / "table05_mechanism_ablation.csv")
    t06 = pd.read_csv(TABLES / "table06_decoupling_boundary.csv")

    baseline, quadratic, p_holm = _reported(
        report, r"healthy, Quadratic giảm tỷ lệ thâu tóm hậu kỳ trung bình từ (\d+,\d+) "
                r"xuống (\d+,\d+) với \$p_\{Holm\}=(\d+,\d+)\$")
    assert baseline == pytest.approx(_single(t01, experiment="main", N=500,
                                            init_regime="healthy_start", scenario="baseline",
                                            metric="capture_rate").tail_mean, abs=1e-4)
    assert quadratic == pytest.approx(_single(t01, experiment="main", N=500,
                                             init_regime="healthy_start", scenario="quadratic",
                                             metric="capture_rate").tail_mean, abs=1e-4)
    assert p_holm == pytest.approx(_single(t02, experiment="main", N=500,
                                          init_regime="healthy_start",
                                          comparison="quadratic vs baseline",
                                          metric="tail_capture_rate").p_value_holm, abs=1e-6)

    (snapshot_capture,) = _reported(
        report, r"thâu tóm hậu kỳ của mô hình vẫn là (\d+,\d+) ở cả baseline lẫn quadratic")
    for comparison in ("quadratic vs baseline",):
        row = _single(t04, comparison=comparison, metric="capture_rate")
        assert snapshot_capture == pytest.approx(row.observed_left_mean, abs=1e-4)
        assert snapshot_capture == pytest.approx(row.observed_right_mean, abs=1e-4)

    no_delegation, baseline_round0 = _reported(
        report, r"`no_delegation` đưa (\d+,\d+)% tổng VP vào phiếu hiệu dụng, so với "
                r"(\d+,\d+)% của baseline")
    for rule, reported in (("no_delegation", no_delegation),
                           ("baseline", baseline_round0)):
        row = _single(t05, section="summary", regime="apathy_high", window="round0",
                      scenario=rule, metric="V_tot_share")
        assert reported == pytest.approx(100 * row["mean"], abs=0.01)

    baseline_tail, quadratic_tail, within_level_p = _reported(
        report, r"Tại 0,80, Quadratic \*\*vừa\*\* giảm thâu tóm từ (\d+,\d+) "
                r"xuống (\d+,\d+) \(\$p_\{Holm\}=(\d+,\d+)\$\)")
    capture = _single(t06, level="pareto_0.80", metric="captured")
    assert baseline_tail == pytest.approx(capture.baseline_mean, abs=1e-4)
    assert quadratic_tail == pytest.approx(capture.quadratic_mean, abs=1e-4)
    assert within_level_p == pytest.approx(capture.p_holm, abs=1e-6)

    adjusted_all_levels = holm_adjust(t06.p.to_numpy())
    target_index = t06.index[(t06.level == "pareto_0.80") & (t06.metric == "captured")]
    assert len(target_index) == 1
    assert adjusted_all_levels[target_index[0]] == pytest.approx(0.28125)
    assert "0,28125" in report
