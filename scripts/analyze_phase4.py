"""Build Phase-4 tables using saved CSV files only; no simulation is run."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dao_egt.analysis import (  # noqa: E402
    EARLY_METRICS, early_mechanism, main_summary, paired_tests,
)


def _fmt(value: object, digits: int = 3) -> str:
    if pd.isna(value):
        return "NA"
    if isinstance(value, (int, float)):
        return f"{value:.{digits}f}"
    return str(value)


def _md_table(headers: list[str], rows: list[list[object]]) -> str:
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for values in rows:
        lines.append("| " + " | ".join(str(value).replace("|", "\\|") for value in values) + " |")
    return "\n".join(lines)


def _main_markdown(table: pd.DataFrame) -> str:
    lines = ["# Table 01 — Full main summary", "",
             "Each cell summarizes seed-level rates or seed-level mean values. SD uses ddof=1. ",
             "NaN observations are omitted; valid seed counts are shown. Tail is rounds 800–999.", ""]
    for key, group in table.groupby(["experiment", "N", "init_regime", "scenario"], sort=True):
        exp, n, regime, scenario = key
        first = group.iloc[0]
        lines.extend([
            f"## {exp} · N={n} · {regime} · {scenario}", "",
            f"Seeds: {first.n_seeds}; tail capture: zero={first.n_seeds_zero_tail_capture}, "
            f"full={first.n_seeds_full_tail_capture}, mixed={first.n_seeds_mixed}.", "",
        ])
        rows = []
        for _, item in group.iterrows():
            rows.append([
                item.metric,
                f"{_fmt(item.all_mean)} ± {_fmt(item.all_sd)}",
                f"{_fmt(item.all_median)} [{_fmt(item.all_q25)}–{_fmt(item.all_q75)}]",
                f"{_fmt(item.tail_mean)} ± {_fmt(item.tail_sd)}",
                f"{_fmt(item.tail_median)} [{_fmt(item.tail_q25)}–{_fmt(item.tail_q75)}]",
                f"{int(item.all_valid_seeds)}/{int(item.tail_valid_seeds)}",
            ])
        lines.extend([_md_table(["Metric", "All Mean ± SD", "All Median [Q25–Q75]",
                                 "Tail Mean ± SD", "Tail Median [Q25–Q75]",
                                 "Valid seeds All/Tail"], rows), ""])
    return "\n".join(lines)


def _paired_markdown(table: pd.DataFrame) -> str:
    lines = ["# Table 02 — Paired Wilcoxon tests", "",
             "Two-sided signed-rank tests compare matched seeds. Difference = left − right. ",
             "Holm correction is applied to the five metrics within each experiment/regime/comparison family.",
             "Improvement follows the direction in the table. Tests with all zero differences have p=1.", ""]
    for key, group in table.groupby(["experiment", "N", "init_regime"], sort=True):
        lines.extend([f"## {key[0]} · N={key[1]} · {key[2]}", ""])
        rows = []
        for _, item in group.iterrows():
            rows.append([
                item.comparison, item.metric, item.better_direction,
                int(item.n_pairs), f"{int(item.n_improved)}/{int(item.n_worsened)}/{int(item.n_tied)}",
                _fmt(item.median_diff), _fmt(item.mean_diff),
                _fmt(item.wilcoxon_stat), _fmt(item.p_value, 4), _fmt(item.p_value_holm, 4),
            ])
        lines.extend([_md_table(["Comparison", "Tail metric", "Better", "Pairs", "Improved/Worse/Tied",
                                 "Median Δ", "Mean Δ", "W", "p", "p Holm"], rows), ""])
    return "\n".join(lines)


def _early_markdown(table: pd.DataFrame) -> str:
    lines = ["# Table 03 — Early mechanism diagnostics", "",
             "For each seed, first-50 values are averaged over rounds 0–49; the table shows the mean and median "
             "of those seed values. Round-0 columns summarize the seed values at t=0. ",
             "First capture uses the complete 1000-round trajectory. These observational columns do not record "
             "which delegate choice failed a cap or depth check.", ""]
    for _, item in table.iterrows():
        lines.extend([
            f"## {item.experiment} · N={item.N} · {item.init_regime} · {item.scenario}", "",
            f"Seeds={item.n_seeds}; captured at least once={item.n_seeds_ever_captured}; "
            f"never captured={item.n_seeds_never_captured}; first capture round "
            f"mean/median={_fmt(item.first_capture_round_mean)}/{_fmt(item.first_capture_round_median)}.", "",
        ])
        metrics = ["capture_rate", *EARLY_METRICS]
        rows = []
        for metric in metrics:
            early_name = f"early_{metric}"
            round0_name = f"round0_{metric}"
            rows.append([
                metric,
                _fmt(item[f"{early_name}_mean"]), _fmt(item[f"{early_name}_median"]),
                _fmt(item[f"{round0_name}_mean"]) if round0_name in item else "—",
                _fmt(item[f"{round0_name}_median"]) if round0_name in item else "—",
            ])
        lines.extend([_md_table(["Metric", "Early mean", "Early median", "Round-0 mean", "Round-0 median"], rows), ""])
    return "\n".join(lines)


def main() -> None:
    raw = ROOT / "results" / "raw"
    tables = ROOT / "results" / "tables"
    tables.mkdir(parents=True, exist_ok=True)
    seeds = pd.read_csv(raw / "phase3_seed_summary.csv")
    aggregate = pd.read_csv(raw / "phase3_aggregate_summary.csv")
    trajectories = {}
    for key in aggregate[["experiment", "N", "init_regime", "scenario"]].itertuples(index=False, name=None):
        experiment, n, regime, scenario = key
        path = raw / f"phase3_{experiment}_{regime}_{scenario}.csv"
        trajectories[(experiment, int(n), regime, scenario)] = pd.read_csv(path)

    outputs = (
        ("table01_main_summary", main_summary(seeds, aggregate), _main_markdown),
        ("table02_paired_tests", paired_tests(seeds), _paired_markdown),
        ("table03_early_mechanism", early_mechanism(trajectories), _early_markdown),
    )
    for stem, table, formatter in outputs:
        table.to_csv(tables / f"{stem}.csv", index=False)
        (tables / f"{stem}.md").write_text(formatter(table), encoding="utf-8")
        print(f"{stem}: {len(table)} rows", flush=True)


if __name__ == "__main__":
    main()
