"""Run 10 paired-seed Snapshot-voter-VP-informed sensitivity experiments."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT))

from dao_egt.analysis import paired_tests  # noqa: E402
from dao_egt.simulation import SimulationParams, simulate_run  # noqa: E402
from dao_egt.snapshot_data import verify_saved_sample  # noqa: E402
from dao_egt.snapshot_sensitivity import comparison_table, paired_observed_state  # noqa: E402
from scripts.run_phase3 import aggregate_seed_summaries, summarize_seed  # noqa: E402

N, ROUNDS, N_SEEDS, REGIME = 500, 1000, 10, "healthy_start"
SCENARIOS = ("baseline", "cap_depth", "quadratic")


def _markdown(table: pd.DataFrame, sample_meta: dict) -> str:
    lines = ["# Table 04 — Snapshot-voter-VP-informed sensitivity", "",
             f"Source: `{sample_meta['space']}` proposal `{sample_meta['proposal_id']}`; "
             f"{sample_meta['positive_unique_voters']} positive unique voters. "
             "Only the weight vector comes from observed votes; graph, strategies and dynamics remain synthetic.", "",
             "N=500, T=1000, healthy_start, seeds 0–9; each scenario uses the same graph, starting labels, "
             "empirical VP draw and round seed within a seed. Tail is rounds 800–999. "
             "Wilcoxon tests are two-sided; Holm adjusts five tail metrics within each scenario comparison.", "",
             "| Comparison | Metric | Observed left mean | Observed right mean | Phase-3 left, same seeds | "
             "Mean paired Δ | Better/Worse/Tied | p | p Holm |", 
             "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for _, row in table.iterrows():
        lines.append(f"| {row.comparison} | {row.metric} | {row.observed_left_mean:.4f} | "
                     f"{row.observed_right_mean:.4f} | {row.phase3_same_seeds_left_mean:.4f} | "
                     f"{row.mean_paired_diff:+.4f} | {row.n_improved}/{row.n_worsened}/{row.n_tied} | "
                     f"{row.wilcoxon_p:.4g} | {row.holm_p:.4g} |")
    lines += ["", "The Phase-3 column is descriptive, using its first ten healthy-start seeds. "
              "A comparison between synthetic Pareto weights and observed voter VP is not a test of a real DAO's "
              "future voting dynamics. The fitted Pareto tail index is descriptive and is not inserted into the simulation.", ""]
    return "\n".join(lines)


def main() -> None:
    data_dir = ROOT / "data"
    sample = verify_saved_sample(data_dir / "snapshot_sample.csv", data_dir / "snapshot_meta.json")
    meta = json.loads((data_dir / "snapshot_meta.json").read_text(encoding="utf-8"))
    vp = sample.vp.to_numpy()
    configs = {name: json.loads((ROOT / "configs" / f"{name}.json").read_text(encoding="utf-8"))
               for name in SCENARIOS}
    params = {name: SimulationParams(**{k: v for k, v in cfg.items()
                                        if k not in {"scenario", "vote_weight"}})
              for name, cfg in configs.items()}
    raw = ROOT / "results" / "raw"
    tables = ROOT / "results" / "tables"
    raw.mkdir(parents=True, exist_ok=True)
    tables.mkdir(parents=True, exist_ok=True)
    trajectories = {name: [] for name in SCENARIOS}
    summaries = []
    hashes = {}
    started = perf_counter()
    for seed in range(N_SEEDS):
        network, labels, round_seed, state_hash = paired_observed_state(N, REGIME, seed, vp)
        hashes[str(seed)] = state_hash
        for scenario in SCENARIOS:
            records = simulate_run(network, labels, scenario, round_seed, ROUNDS,
                                   params[scenario], experiment="snapshot_vp",
                                   init_regime=REGIME, seed=seed)
            trajectories[scenario].extend(records)
            summaries.append(summarize_seed(records, state_hash))
        print(f"Seed {seed + 1}/{N_SEEDS} complete", flush=True)
    seed_frame = pd.DataFrame(summaries)
    aggregate = pd.DataFrame(aggregate_seed_summaries(summaries))
    phase3 = pd.read_csv(raw / "phase3_seed_summary.csv")
    phase3 = phase3[(phase3.experiment == "main") & (phase3.N == N) &
                    (phase3.init_regime == REGIME) & (phase3.seed < N_SEEDS)]
    if len(phase3) != len(seed_frame):
        raise ValueError("Matched Phase-3 seed summaries are incomplete")
    tests = paired_tests(seed_frame)
    table = comparison_table(seed_frame, phase3, tests)
    for scenario, records in trajectories.items():
        pd.DataFrame(records).to_csv(raw / f"phase5_snapshot_trajectory_{scenario}.csv", index=False)
    seed_frame.to_csv(raw / "phase5_snapshot_seed_summary.csv", index=False)
    aggregate.to_csv(raw / "phase5_snapshot_aggregate_summary.csv", index=False)
    table.to_csv(tables / "table04_snapshot_sensitivity.csv", index=False)
    (tables / "table04_snapshot_sensitivity.md").write_text(_markdown(table, meta), encoding="utf-8")
    run_meta = {
        "source_csv_sha256": meta["csv_sha256"], "proposal_id": meta["proposal_id"],
        "run_at_utc": datetime.now(timezone.utc).isoformat(), "N": N,
        "rounds": ROUNDS, "regime": REGIME, "seeds": list(range(N_SEEDS)),
        "scenarios": SCENARIOS, "initial_state_hash_by_seed": hashes,
        "elapsed_seconds": perf_counter() - started,
        "interpretation": "Observed voter VP weights only; synthetic BA network, labels and evolutionary dynamics",
    }
    (raw / "phase5_snapshot_run_meta.json").write_text(json.dumps(run_meta, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote 30 runs and {len(table)} paired-test rows in {run_meta['elapsed_seconds']:.1f}s")


if __name__ == "__main__":
    main()
