"""Measure 1000 independent delegation resolutions plus metrics per setting.

This benchmark has fixed strategies and no Fermi/payoff work; its Phase-3
projections are lower bounds for the full evolving simulation.
"""

import csv
import json
import os
import sys
from pathlib import Path
from time import perf_counter

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dao_egt.delegation_graph import (  # noqa: E402
    A, C, D, BASELINE, CAP_DEPTH, QUADRATIC,
    initialize_network, run_delegation_round,
)
from dao_egt.metrics import voting_metrics  # noqa: E402


SCENARIOS = (BASELINE, CAP_DEPTH, QUADRATIC)
FIELDNAMES = (
    "n", "scenario", "rounds", "elapsed_seconds", "ms_per_round",
    "projected_20_seeds_serial_seconds", "projected_20_seeds_4workers_ideal_seconds",
    "projected_20_seeds_4workers_at_3x_seconds", "strategy_share_A",
    "strategy_share_D", "strategy_share_C", "graph_seed", "token_seed",
    "strategy_seed", "round_seed", "pareto_alpha", "gamma", "alpha", "eta",
    "power_cap_ratio", "max_depth",
)


def main() -> None:
    config = json.loads((ROOT / "configs" / "phase2_benchmark.json").read_text(encoding="utf-8"))
    rounds = int(config["rounds"])
    warmup = int(config["warmup_rounds"])
    offsets = config["seed_offsets"]
    output = ROOT / "results" / "raw" / "phase2_benchmark.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        for n in config["n_values"]:
            graph_seed = offsets["graph"] + n
            token_seed = offsets["token"] + n
            strategy_seed = offsets["strategy"] + n
            network = initialize_network(n, graph_seed, token_seed,
                                         pareto_alpha=config["pareto_alpha"])
            strategies = np.random.default_rng(strategy_seed).choice(
                np.array([A, D, C], dtype=np.int8), size=n,
                p=config["strategy_probabilities"],
            )
            shares = np.bincount(strategies, minlength=3) / n
            for index, scenario in enumerate(SCENARIOS):
                scenario_config = json.loads((ROOT / "configs" / f"{scenario}.json").read_text(encoding="utf-8"))
                round_seed = offsets["round"] + n + index
                rng = np.random.default_rng(round_seed)
                settings = dict(gamma=config["gamma"], alpha=config["alpha"], eta=config["eta"],
                                power_cap_ratio=scenario_config["power_cap_ratio"] or config["power_cap_ratio"],
                                max_depth=scenario_config["max_depth"] or config["max_depth"])
                for _ in range(warmup):
                    voting_metrics(run_delegation_round(network, strategies, scenario, rng, **settings).vp_eff)
                started = perf_counter()
                for _ in range(rounds):
                    voting_metrics(run_delegation_round(network, strategies, scenario, rng, **settings).vp_eff)
                seconds = perf_counter() - started
                row = {
                    "n": n, "scenario": scenario, "rounds": rounds,
                    "elapsed_seconds": seconds, "ms_per_round": 1000 * seconds / rounds,
                    "projected_20_seeds_serial_seconds": 20 * seconds,
                    "projected_20_seeds_4workers_ideal_seconds": 5 * seconds,
                    "projected_20_seeds_4workers_at_3x_seconds": 20 * seconds / 3,
                    "strategy_share_A": shares[A], "strategy_share_D": shares[D],
                    "strategy_share_C": shares[C], "graph_seed": graph_seed,
                    "token_seed": token_seed, "strategy_seed": strategy_seed,
                    "round_seed": round_seed, "pareto_alpha": config["pareto_alpha"],
                    "gamma": config["gamma"], "alpha": config["alpha"], "eta": config["eta"],
                    "power_cap_ratio": settings["power_cap_ratio"], "max_depth": settings["max_depth"],
                }
                writer.writerow(row)
                handle.flush()
                print(f"N={n:4} {scenario:10} {seconds:8.3f} s / {rounds} rounds", flush=True)
    print(output)


if __name__ == "__main__":
    main()
