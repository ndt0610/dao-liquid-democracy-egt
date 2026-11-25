"""Phase 6: paired mechanism ablation and inequality sensitivity sweep."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import importlib.metadata
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT))

from dao_egt.analysis import holm_adjust, paired_wilcoxon  # noqa: E402
from dao_egt.delegation_graph import run_delegation_round  # noqa: E402
from dao_egt.simulation import SimulationParams, paired_initial_state, simulate_run  # noqa: E402
from dao_egt.snapshot_data import verify_saved_sample  # noqa: E402
from dao_egt.snapshot_sensitivity import paired_observed_state  # noqa: E402

RULES = ("no_delegation", "baseline", "cap_only", "depth_only", "cap_depth", "quadratic")
COMPARISONS = (("no_delegation", "baseline"), ("cap_only", "baseline"),
               ("depth_only", "baseline"), ("cap_depth", "baseline"),
               ("cap_only", "depth_only"), ("quadratic", "baseline"))
TELEMETRY = ("d_total_vote_share", "d_to_a_count", "d_to_c_count",
             "d_to_a_share", "d_to_c_share",
             "d_first_choice_a_share", "d_first_choice_c_share",
             "d_rerouted_to_a_share", "d_rerouted_to_c_share",
             "stuck_nonpart_share", "stuck_cycle_share", "stuck_exhausted_share",
             "reject_cap_attempts", "reject_cap_on_a", "reject_cap_on_c",
             "reject_depth_attempts", "reject_unresolved_fallback_attempts")
METRICS = ("captured", "x_A_count", "v_A_share", "v_C_share", "V_tot_share",
           "stuck_share", "nakamoto", "gini_all", "shannon_entropy_norm") + TELEMETRY
BOUNDARY_METRICS = ("captured", "nakamoto", "gini_all", "shannon_entropy_norm")
LEVELS = ("pareto_2.00", "pareto_1.25", "pareto_0.80", "snapshot_arbitrum")


def _hash_state(network, labels) -> str:
    h = hashlib.sha256()
    for a in (network.adj_indptr, network.adj_indices, network.token_weights, labels):
        h.update(a.tobytes())
    return h.hexdigest()


def _worker(study: str, level: str, regime: str, seed: int, n: int,
            rounds: int, vp: np.ndarray, part_dir: str) -> dict:
    if level == "snapshot_arbitrum":
        network, labels, round_seed, state_hash = paired_observed_state(n, regime, seed, vp)
    else:
        alpha = float(level.split("_")[1])
        network, labels, round_seed = paired_initial_state(n, regime, seed, alpha)
        state_hash = _hash_state(network, labels)
    weights = np.sort(network.token_weights)
    initial_gini = float((2 * np.arange(1, n + 1) - n - 1).dot(weights) / (n * weights.sum()))
    initial_top10 = float(weights[-10:].sum() / weights.sum())
    rules = RULES if study == "6A" else ("no_delegation", "baseline", "quadratic")
    entries = []
    started = perf_counter()
    for rule in rules:
        params = SimulationParams(pareto_alpha=1.25 if level == "snapshot_arbitrum" else float(level.split("_")[1]),
                                  gamma=0.0 if rule == "no_delegation" else 0.90)
        static = run_delegation_round(network, labels, rule, np.random.default_rng(round_seed),
                                      gamma=params.gamma, alpha=params.alpha, eta=params.eta,
                                      power_cap_ratio=params.power_cap_ratio, max_depth=params.max_depth,
                                      return_telemetry=True)
        trajectory = simulate_run(network, labels, rule, round_seed, rounds, params,
                                  experiment=study, init_regime=regime, seed=seed,
                                  return_telemetry=(study == "6A"))
        frame = pd.DataFrame(trajectory)
        frame["V_tot_share"] = frame["v_A_share"] + frame["v_C_share"]
        if study == "6A":
            part = Path(part_dir) / f"phase6_{study}_{regime}_{seed:02d}_{rule}.csv"
            frame.to_csv(part, index=False)
        base = {"study": study, "level": level, "regime": regime, "seed": seed,
                "scenario": rule, "initial_state_hash": state_hash,
                "initial_token_gini": initial_gini, "top10_weight_share": initial_top10}
        for window, subset in (("round0", frame.iloc[:1]), ("early", frame.iloc[:min(50, rounds)]),
                               ("tail", frame.iloc[max(0, rounds - 200):])):
            row = {**base, "window": window}
            for metric in METRICS if study == "6A" else BOUNDARY_METRICS:
                if metric in subset:
                    row[metric] = float(subset[metric].mean())
            entries.append(row)
        # Static state is checked independently of Fermi; the trajectory's t=0 must agree.
        first = next(x for x in entries if x["scenario"] == rule and x["window"] == "round0")
        if study == "6A":
            for metric in TELEMETRY:
                if not np.isclose(first[metric], static.telemetry[metric], atol=1e-12):
                    raise ArithmeticError(f"Static audit mismatch: {rule} {metric}")
    return {"rows": entries, "seconds": perf_counter() - started,
            "study": study, "level": level, "regime": regime, "seed": seed}


def _describe(values: pd.Series) -> dict:
    data = values.to_numpy(dtype=float)
    data = data[np.isfinite(data)]
    return {"n": len(data), "mean": float(np.mean(data)) if len(data) else np.nan,
            "sd": float(np.std(data, ddof=1)) if len(data) > 1 else np.nan,
            "median": float(np.median(data)) if len(data) else np.nan,
            "q25": float(np.quantile(data, .25)) if len(data) else np.nan,
            "q75": float(np.quantile(data, .75)) if len(data) else np.nan}


def _table05(seeds: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for (regime, window, rule), group in seeds.groupby(["regime", "window", "scenario"], sort=True):
        for metric in METRICS:
            if metric in group:
                rows.append({"section": "summary", "regime": regime, "window": window,
                             "scenario": rule, "comparison": "", "metric": metric,
                             **_describe(group[metric])})
    for regime in ("healthy_start", "apathy_high"):
        for window in ("round0", "early", "tail"):
            subset = seeds[(seeds.regime == regime) & (seeds.window == window)]
            for left, right in COMPARISONS:
                a = subset[subset.scenario == left].set_index("seed")
                b = subset[subset.scenario == right].set_index("seed")
                common = a.index.intersection(b.index).sort_values()
                family = []
                for metric in METRICS:
                    if metric not in a or metric not in b:
                        continue
                    test = paired_wilcoxon(a.loc[common, metric], b.loc[common, metric], True)
                    family.append({"section": "paired_test", "regime": regime, "window": window,
                                   "scenario": left, "comparison": f"{left} vs {right}",
                                   "metric": metric, "mean": test["mean_diff"],
                                   "median": test["median_diff"], "n": test["n_pairs"],
                                   "n_nonzero": test["n_nonzero"],
                                   "p": test["p_value"]})
                adjusted = holm_adjust([x["p"] for x in family])
                for item, p in zip(family, adjusted):
                    item["p_holm"] = p
                rows.extend(family)
    return pd.DataFrame(rows)


def _table06(seeds: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for level in LEVELS:
        subset = seeds[(seeds.level == level) & (seeds.window == "tail")]
        a = subset[subset.scenario == "quadratic"].set_index("seed")
        b = subset[subset.scenario == "baseline"].set_index("seed")
        common = a.index.intersection(b.index).sort_values()
        family = []
        for metric in BOUNDARY_METRICS:
            test = paired_wilcoxon(a.loc[common, metric], b.loc[common, metric], True)
            family.append({"level": level, "metric": metric, "n_pairs": test["n_pairs"],
                           "initial_token_gini_mean": float(a.loc[common, "initial_token_gini"].mean()),
                           "top10_weight_share_mean": float(a.loc[common, "top10_weight_share"].mean()),
                           "baseline_mean": float(b.loc[common, metric].mean()),
                           "quadratic_mean": float(a.loc[common, metric].mean()),
                           "mean_paired_delta": test["mean_diff"],
                           "median_paired_delta": test["median_diff"],
                           "n_positive": int((a.loc[common, metric] > b.loc[common, metric]).sum()),
                           "n_negative": int((a.loc[common, metric] < b.loc[common, metric]).sum()),
                           "n_tied": test["n_tied"], "p": test["p_value"]})
        adjusted = holm_adjust([x["p"] for x in family])
        for item, p in zip(family, adjusted):
            item["p_holm"] = p
        rows.extend(family)
    return pd.DataFrame(rows)


def _markdown05(table: pd.DataFrame) -> str:
    lines = ["# Table 05 — Mechanism ablation", "",
             "N=500, T=1000, 20 paired seeds per initial regime. Values are seed means; early=t0–49, tail=t800–999.",
             "Shares use all voter vote weight as denominator. First choice means the accepted direct edge was the sampled first neighbor; its final root may differ.",
             "Baseline/Quadratic cycle category also includes chains ending at a nonparticipating D. Rejection counters count attempts, not distinct wallets.",
             "Paired Wilcoxon is two-sided; Holm family is every reported metric within each regime × window × comparison. All-zero differences have p=1.", ""]
    for regime in ("healthy_start", "apathy_high"):
        lines += [f"## {regime}", "", "### Scenario summaries", "",
                  "| Window | Rule | Metric | Mean ± SD | Median [Q25, Q75] |",
                  "| --- | --- | --- | ---: | ---: |"]
        summary = table[(table.section == "summary") & (table.regime == regime)]
        for _, r in summary.iterrows():
            lines.append(f"| {r.window} | {r.scenario} | {r.metric} | {r['mean']:.4f} ± {r.sd:.4f} | {r['median']:.4f} [{r.q25:.4f}, {r.q75:.4f}] |")
        lines += ["", "### Paired tests (selected decision metrics)", "",
                  "| Window | Comparison | Metric | Mean Δ | p Holm |",
                  "| --- | --- | --- | ---: | ---: |"]
        tests = table[(table.section == "paired_test") & (table.regime == regime) &
                      (table.metric.isin(("captured", "v_C_share", "stuck_share", "d_rerouted_to_c_share", "x_A_count")))]
        for _, r in tests.iterrows():
            lines.append(f"| {r.window} | {r.comparison} | {r.metric} | {r['mean']:+.4f} | {r.p_holm:.4g} |")
        lines.append("")
    return "\n".join(lines)


def _markdown06(table: pd.DataFrame) -> str:
    lines = ["# Table 06 — Inequality sensitivity and metric/capture divergence", "",
             "N=500, T=1000, healthy_start, 10 paired seeds per level. Δ = Quadratic − Baseline; tail=t800–999.",
             "Two-sided paired Wilcoxon; Holm across four tail metrics within each level. The four design points do not identify a continuous threshold.",
             "Snapshot level replaces only token weights with a without-replacement sample of observed voting power among voters of one proposal; graph and strategy dynamics are synthetic.", "",
             "| Level | Initial Gini | Top-10 VP | Metric | Baseline | Quadratic | Mean Δ | p Holm |",
             "| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |"]
    for _, r in table.iterrows():
        lines.append(f"| {r.level} | {r.initial_token_gini_mean:.4f} | {r.top10_weight_share_mean:.4f} | {r.metric} | {r.baseline_mean:.4f} | {r.quadratic_mean:.4f} | {r.mean_paired_delta:+.4f} | {r.p_holm:.4g} |")
    return "\n".join(lines) + "\n"


def _figures(table05: pd.DataFrame, table06: pd.DataFrame, figures: Path) -> None:
    figures.mkdir(parents=True, exist_ok=True)
    t = table05[(table05.section == "summary") & (table05.regime == "apathy_high") &
                (table05.window.isin(("round0", "early")))]
    parts = ("d_first_choice_a_share", "d_rerouted_to_a_share", "d_first_choice_c_share",
             "d_rerouted_to_c_share", "stuck_nonpart_share", "stuck_cycle_share", "stuck_exhausted_share")
    fig, axes = plt.subplots(2, 1, figsize=(12, 9), layout="constrained")
    labels = [f"{w}\n{rule}" for w in ("round0", "early") for rule in RULES]
    x = np.arange(len(labels)); bottom = np.zeros(len(labels))
    for metric in parts:
        vals = np.array([float(t[(t.window == w) & (t.scenario == rule) & (t.metric == metric)]["mean"].iloc[0])
                         for w in ("round0", "early") for rule in RULES])
        axes[0].bar(x, vals, bottom=bottom, label=metric)
        bottom += vals
    axes[0].set_xticks(x, labels, rotation=45, ha="right")
    axes[0].set_ylabel("Share of all vote weight")
    axes[0].set_title("D vote routing, apathy_high")
    axes[0].legend(ncol=2, fontsize=7)
    tail = table05[(table05.section == "summary") & (table05.regime == "apathy_high") &
                   (table05.window == "tail")]
    capture = [float(tail[(tail.scenario == r) & (tail.metric == "captured")]["mean"].iloc[0]) for r in RULES]
    active = [float(tail[(tail.scenario == r) & (tail.metric == "x_A_count")]["mean"].iloc[0]) for r in RULES]
    axes[1].bar(np.arange(6) - .18, capture, .36, label="Tail capture rate")
    axes[1].bar(np.arange(6) + .18, active, .36, label="Tail A strategy share")
    axes[1].set_xticks(np.arange(6), RULES, rotation=20)
    axes[1].set_ylim(0, 1)
    axes[1].legend()
    fig.savefig(figures / "fig08_mechanism_ablation_routing.png", dpi=300)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(11, 5), layout="constrained")
    x = np.arange(4)
    gini_ax = axes[0].twinx()
    for metric, sign, ax in (("nakamoto", 1, axes[0]), ("gini_all", -1, gini_ax),
                             ("captured", -1, axes[1])):
        vals = [float(table06[(table06.level == level) & (table06.metric == metric)]["mean_paired_delta"].iloc[0]) * sign for level in LEVELS]
        color = {"nakamoto": "#1877a6", "gini_all": "#c37b20", "captured": "#9b3140"}[metric]
        ax.plot(x[:3], vals[:3], marker="o", label=f"Improvement: {metric}", color=color)
        ax.scatter(x[3], vals[3], marker="s", color=color, zorder=4)
        if metric == "captured":
            for j, level in enumerate(LEVELS):
                p = float(table06[(table06.level == level) & (table06.metric == metric)]["p_holm"].iloc[0])
                if p < .05:
                    ax.annotate("*", (j, vals[j]), xytext=(0, 8), textcoords="offset points")
    for ax in axes:
        ax.axhline(0, color="black", linewidth=.7)
        ax.axvline(2.5, color="#999999", linestyle="--", linewidth=.8)
        ax.set_xticks(x, ("Pareto 2.00", "Pareto 1.25", "Pareto 0.80", "Snapshot VP"),
                      rotation=25, ha="right")
    axes[0].set_ylabel("Increase in Nakamoto count")
    gini_ax.set_ylabel("Decrease in Gini")
    axes[0].legend(loc="upper left", fontsize=8)
    gini_ax.legend(loc="lower right", fontsize=8)
    axes[1].legend(fontsize=8)
    axes[1].set_ylabel("Reduction in tail capture rate")
    fig.savefig(figures / "fig09_decoupling_boundary.png", dpi=300)
    plt.close(fig)


def main(smoke: bool = False) -> None:
    raw, tables, figures = (ROOT / "results" / kind for kind in ("raw", "tables", "figures"))
    for path in (raw, tables, figures):
        path.mkdir(parents=True, exist_ok=True)
    sample = verify_saved_sample(ROOT / "data/snapshot_sample.csv", ROOT / "data/snapshot_meta.json")
    vp = sample.vp.to_numpy()
    n, rounds, seeds_a, seeds_b = (40, 12, 1, 1) if smoke else (500, 1000, 20, 10)
    part_dir = ROOT.parents[1] / "work" / f"phase6_parts_{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')}"
    part_dir.mkdir(parents=True, exist_ok=False)
    tasks_a = [("6A", "pareto_1.25", regime, seed, n, rounds, vp, str(part_dir))
               for regime in ("healthy_start", "apathy_high") for seed in range(seeds_a)]
    tasks_b = [("6B", level, "healthy_start", seed, n, rounds, vp, str(part_dir))
               for level in LEVELS for seed in range(seeds_b)]
    all_rows = []; timings = {}; started = perf_counter()
    with ProcessPoolExecutor(max_workers=4) as pool:
        for study, tasks in (("6A", tasks_a), ("6B", tasks_b)):
            study_started = perf_counter()
            futures = [pool.submit(_worker, *task) for task in tasks]
            for k, future in enumerate(as_completed(futures), 1):
                result = future.result()
                all_rows.extend(result["rows"])
                print(f"{study}: {k}/{len(tasks)} paired states", flush=True)
            timings[study] = perf_counter() - study_started
    seeds = pd.DataFrame(all_rows)
    if not smoke:
        for part in sorted(part_dir.glob("phase6_6A_*.csv")):
            with part.open("rb") as source, gzip.open(raw / (part.name + ".gz"), "wb") as destination:
                shutil.copyfileobj(source, destination)
    target = part_dir if smoke else raw
    seeds.to_csv(target / "phase6_seed_windows.csv", index=False)
    if smoke:
        print(f"Smoke outputs: {part_dir}")
        return
    t05 = _table05(seeds[seeds.study == "6A"])
    t06 = _table06(seeds[seeds.study == "6B"])
    t05.to_csv(tables / "table05_mechanism_ablation.csv", index=False)
    t06.to_csv(tables / "table06_decoupling_boundary.csv", index=False)
    (tables / "table05_mechanism_ablation.md").write_text(_markdown05(t05), encoding="utf-8")
    (tables / "table06_decoupling_boundary.md").write_text(_markdown06(t06), encoding="utf-8")
    _figures(t05, t06, figures)
    metadata = {"created_utc": datetime.now(timezone.utc).isoformat(), "N": n, "T": rounds,
                "phase6a_seeds": list(range(seeds_a)), "phase6b_seeds": list(range(seeds_b)),
                "phase6a_regimes": ["healthy_start", "apathy_high"], "phase6b_levels": LEVELS,
                "rules": RULES, "workers": 4, "timing_seconds": timings,
                "raw_6A_format": "one compressed round-level CSV per regime/seed/rule, phase6_6A_*.csv.gz",
                "wall_clock_seconds": perf_counter() - started,
                "snapshot_source": json.loads((ROOT / "data/snapshot_meta.json").read_text(encoding="utf-8"))["proposal_id"],
                "pairing": "within study/level/regime/seed: graph, token weights, initial strategies and round RNG seed; random choices diverge after rules differ",
                "static_audit": "round 0 before Fermi, separately recomputed and compared against trajectory t=0",
                "holm_families": "6A all reported metrics per regime/window/comparison; 6B four metrics per inequality level"}
    metadata["simulation_params"] = vars(SimulationParams())
    metadata["library_versions"] = {name: importlib.metadata.version(name)
                                    for name in ("numpy", "scipy", "pandas", "networkx", "matplotlib")}
    metadata["python_version"] = sys.version.split()[0]
    metadata["git_commit_at_run"] = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                                    capture_output=True, text=True, check=False).stdout.strip()
    (raw / "phase6_run_meta.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(timings, indent=2), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke", action="store_true")
    main(parser.parse_args().smoke)
