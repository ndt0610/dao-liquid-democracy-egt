"""Run paired-seed Phase-3 experiments and export per-round/seed summaries."""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.metadata
import json
import os
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from time import perf_counter

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dao_egt.simulation import SimulationParams, paired_initial_state, simulate_run  # noqa: E402


SCENARIOS = ("baseline", "cap_depth", "quadratic")
MEASURE_FIELDS = {
    "capture_rate": "captured",
    "good_rate": "good_passed",
    "no_quorum_rate": "quorum_met",
    "mean_x_A_count": "x_A_count",
    "mean_x_D_count": "x_D_count",
    "mean_x_C_count": "x_C_count",
    "mean_v_C_share": "v_C_share",
    "mean_stuck_share": "stuck_share",
    "mean_gini_active": "gini_active",
    "mean_gini_all": "gini_all",
    "mean_nakamoto": "nakamoto",
    "mean_shannon_entropy_norm": "shannon_entropy_norm",
    "mean_active_delegates": "active_delegate_count",
}
DISPERSION_FIELDS = ("gini_active", "gini_all", "nakamoto", "shannon_entropy_norm")


def _write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    if not rows:
        raise ValueError("Cannot write an empty CSV")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def summarize_seed(records: list[dict[str, object]], state_hash: str) -> dict[str, object]:
    first = records[0]
    row: dict[str, object] = {
        "experiment": first["experiment"], "N": first["N"],
        "init_regime": first["init_regime"], "scenario": first["scenario"],
        "seed": first["seed"], "initial_state_hash": state_hash,
        "rounds": len(records), "tail_start_round": max(0, len(records) - 200),
    }
    for prefix, subset in (("all", records), ("tail", records[-200:])):
        for output_name, input_name in MEASURE_FIELDS.items():
            values = np.array([float(item[input_name]) for item in subset])
            valid = values[np.isfinite(values)]
            if output_name == "no_quorum_rate":
                row[f"{prefix}_{output_name}"] = float(1 - valid.mean())
            else:
                row[f"{prefix}_{output_name}"] = float(valid.mean()) if len(valid) else float("nan")
        for field in DISPERSION_FIELDS:
            row[f"{prefix}_valid_{field}_rounds"] = sum(
                np.isfinite(float(item[field])) for item in subset
            )
    return row


def _initial_hash(network, strategies) -> str:
    digest = hashlib.sha256()
    for array in (network.adj_indptr, network.adj_indices,
                  network.token_weights, strategies):
        digest.update(array.tobytes())
    return digest.hexdigest()


def _worker(experiment: str, n: int, rounds: int, regime: str, seed: int,
            scenario_configs: dict[str, dict], parts_dir: str) -> dict[str, object]:
    pareto_values = {config["pareto_alpha"] for config in scenario_configs.values()}
    if len(pareto_values) != 1:
        raise ValueError("Paired scenarios must use the same Pareto alpha")
    network, initial, round_seed = paired_initial_state(n, regime, seed, pareto_values.pop())
    initial_hash = _initial_hash(network, initial)
    outputs = []
    for scenario in SCENARIOS:
        config = scenario_configs[scenario]
        if config["scenario"] != scenario:
            raise ValueError("Scenario file label mismatch")
        params = SimulationParams(**{k: v for k, v in config.items()
                                     if k not in {"scenario", "vote_weight"}})
        started = perf_counter()
        records = simulate_run(network, initial, scenario, round_seed, rounds, params,
                               experiment=experiment, init_regime=regime, seed=seed)
        elapsed = perf_counter() - started
        path = Path(parts_dir) / f"{experiment}_{regime}_{seed:03d}_{scenario}.csv"
        _write_csv(path, records)
        outputs.append({"scenario": scenario, "part_path": str(path),
                        "summary": summarize_seed(records, initial_hash),
                        "simulation_seconds": elapsed})
    return {"experiment": experiment, "n": n, "regime": regime,
            "seed": seed, "outputs": outputs}


def aggregate_seed_summaries(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for row in rows:
        key = (row["experiment"], row["N"], row["init_regime"], row["scenario"])
        groups[key].append(row)
    aggregate = []
    for key in sorted(groups):
        members = groups[key]
        row: dict[str, object] = dict(zip(("experiment", "N", "init_regime", "scenario"), key))
        row["n_seeds"] = len(members)
        numeric_fields = [field for field in members[0] if field.startswith(("all_", "tail_"))
                          and field not in {"all_initial_state_hash", "tail_initial_state_hash"}]
        for field in numeric_fields:
            values = np.array([float(member[field]) for member in members])
            valid = values[np.isfinite(values)]
            row[f"{field}_valid_seeds"] = len(valid)
            row[f"{field}_mean"] = float(np.mean(valid)) if len(valid) else float("nan")
            row[f"{field}_std"] = float(np.std(valid, ddof=1)) if len(valid) > 1 else float("nan")
            row[f"{field}_median"] = float(np.median(valid)) if len(valid) else float("nan")
            row[f"{field}_q25"] = float(np.quantile(valid, 0.25)) if len(valid) else float("nan")
            row[f"{field}_q75"] = float(np.quantile(valid, 0.75)) if len(valid) else float("nan")
        aggregate.append(row)
    return aggregate


def _combine_parts(parts: list[tuple[int, Path]], destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", newline="", encoding="utf-8") as output:
        writer = None
        for _, path in sorted(parts):
            with path.open("r", newline="", encoding="utf-8") as source:
                reader = csv.DictReader(source)
                if writer is None:
                    writer = csv.DictWriter(output, fieldnames=reader.fieldnames)
                    writer.writeheader()
                for row in reader:
                    writer.writerow(row)


def _git_commit() -> str | None:
    result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                            capture_output=True, text=True, check=False)
    return result.stdout.strip() if result.returncode == 0 else None


def run_all(smoke: bool = False) -> None:
    config = json.loads((ROOT / "configs" / "phase3_experiments.json").read_text(encoding="utf-8"))
    scenario_configs = {
        scenario: json.loads((ROOT / "configs" / f"{scenario}.json").read_text(encoding="utf-8"))
        for scenario in SCENARIOS
    }
    work_root = ROOT.parents[1] / "work"
    run_stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    parts_dir = work_root / f"phase3_parts_{run_stamp}"
    parts_dir.mkdir(parents=True, exist_ok=False)
    output = work_root / f"phase3_smoke_{run_stamp}" if smoke else ROOT / "results" / "raw"
    output.mkdir(parents=True, exist_ok=True)
    seed_summaries: list[dict[str, object]] = []
    group_parts: dict[tuple[str, str, str], list[tuple[int, Path]]] = defaultdict(list)
    timing: dict[str, float] = {}
    run_started = perf_counter()

    for experiment_config in config["experiments"]:
        experiment = experiment_config["experiment"]
        n = experiment_config["n"] if not smoke else 40
        rounds = experiment_config["rounds"] if not smoke else 12
        n_seeds = experiment_config["n_seeds"] if not smoke else 1
        regimes = experiment_config["init_regimes"] if not smoke else experiment_config["init_regimes"][:1]
        tasks = [(experiment, n, rounds, regime, seed, scenario_configs, str(parts_dir))
                 for regime in regimes for seed in range(n_seeds)]
        started = perf_counter()
        with ProcessPoolExecutor(max_workers=config["max_workers"]) as pool:
            futures = [pool.submit(_worker, *task) for task in tasks]
            for completed, future in enumerate(as_completed(futures), start=1):
                result = future.result()
                for item in result["outputs"]:
                    key = (result["experiment"], result["regime"], item["scenario"])
                    group_parts[key].append((result["seed"], Path(item["part_path"])))
                    seed_summaries.append(item["summary"])
                print(f"{experiment}: completed {completed}/{len(tasks)} paired seeds", flush=True)
        timing[f"{experiment}_seconds"] = perf_counter() - started

    for (experiment, regime, scenario), parts in sorted(group_parts.items()):
        destination = output / f"phase3_{experiment}_{regime}_{scenario}.csv"
        _combine_parts(parts, destination)

    seed_summaries.sort(key=lambda row: (row["experiment"], row["N"],
                                         row["init_regime"], row["scenario"], row["seed"]))
    _write_csv(output / "phase3_seed_summary.csv", seed_summaries)
    aggregate = aggregate_seed_summaries(seed_summaries)
    _write_csv(output / "phase3_aggregate_summary.csv", aggregate)
    metadata = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "wall_clock_seconds": perf_counter() - run_started,
        "experiment_wall_clock_seconds": timing,
        "max_workers": config["max_workers"], "smoke": smoke,
        "experiment_config": config, "scenario_configs": scenario_configs,
        "seed_pairing": "same BA graph, raw token weights, and initial strategies across scenarios",
        "std_definition": "sample standard deviation across seeds (ddof=1)",
        "python_version": sys.version.split()[0],
        "library_versions": {name: importlib.metadata.version(name) for name in
                             ("numpy", "scipy", "networkx", "pandas", "matplotlib", "seaborn", "pytest", "egttools")},
        "git_commit": _git_commit(),
        "git_commit_note": "null means the repository has no commit yet",
    }
    (output / "phase3_run_meta.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {len(seed_summaries)} seed summaries and {len(aggregate)} aggregate rows to {output}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke", action="store_true", help="Run a small worker-pool check under work/")
    args = parser.parse_args()
    run_all(smoke=args.smoke)
