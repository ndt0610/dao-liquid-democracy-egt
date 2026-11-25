# Table 06 — Inequality sensitivity and metric/capture divergence

N=500, T=1000, healthy_start, 10 paired seeds per level. Δ = Quadratic − Baseline; tail=t800–999.
Two-sided paired Wilcoxon; Holm across four tail metrics within each level. The four design points do not identify a continuous threshold.
Snapshot level replaces only token weights with a without-replacement sample of observed voting power among voters of one proposal; graph and strategy dynamics are synthetic.

| Level | Initial Gini | Top-10 VP | Metric | Baseline | Quadratic | Mean Δ | p Holm |
| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| pareto_2.00 | 0.3122 | 0.1196 | captured | 0.8000 | 0.6005 | -0.1995 | 1 |
| pareto_2.00 | 0.3122 | 0.1196 | nakamoto | 107.1980 | 128.4420 | +21.2440 | 1 |
| pareto_2.00 | 0.3122 | 0.1196 | gini_all | 0.4282 | 0.4119 | -0.0163 | 1 |
| pareto_2.00 | 0.3122 | 0.1196 | shannon_entropy_norm | 0.9206 | 0.9098 | -0.0108 | 1 |
| pareto_1.25 | 0.5577 | 0.2891 | captured | 1.0000 | 0.3000 | -0.7000 | 0.0625 |
| pareto_1.25 | 0.5577 | 0.2891 | nakamoto | 46.0740 | 72.8910 | +26.8170 | 1 |
| pareto_1.25 | 0.5577 | 0.2891 | gini_all | 0.5733 | 0.6071 | +0.0339 | 1 |
| pareto_1.25 | 0.5577 | 0.2891 | shannon_entropy_norm | 0.8570 | 0.8526 | -0.0044 | 1 |
| pareto_0.80 | 0.8501 | 0.6364 | captured | 0.9745 | 0.4915 | -0.4830 | 0.03125 |
| pareto_0.80 | 0.8501 | 0.6364 | nakamoto | 6.0455 | 54.2290 | +48.1835 | 0.007812 |
| pareto_0.80 | 0.8501 | 0.6364 | gini_all | 0.8549 | 0.6344 | -0.2205 | 0.007812 |
| pareto_0.80 | 0.8501 | 0.6364 | shannon_entropy_norm | 0.5893 | 0.8387 | +0.2494 | 0.007812 |
| snapshot_arbitrum | 0.9860 | 0.9583 | captured | 1.0000 | 1.0000 | +0.0000 | 1 |
| snapshot_arbitrum | 0.9860 | 0.9583 | nakamoto | 3.1435 | 5.6595 | +2.5160 | 0.007812 |
| snapshot_arbitrum | 0.9860 | 0.9583 | gini_all | 0.9862 | 0.9289 | -0.0572 | 0.007812 |
| snapshot_arbitrum | 0.9860 | 0.9583 | shannon_entropy_norm | 0.3495 | 0.5296 | +0.1801 | 0.007812 |
