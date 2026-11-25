# Table 04 — Snapshot-voter-VP-informed sensitivity

Source: `arbitrumfoundation.eth` proposal `0x83774601c51c3d35a5247d19dcef0651cde49aafa72e5eaf6f3f263411441e17`; 832 positive unique voters. Only the weight vector comes from observed votes; graph, strategies and dynamics remain synthetic.

N=500, T=1000, healthy_start, seeds 0–9; each scenario uses the same graph, starting labels, empirical VP draw and round seed within a seed. Tail is rounds 800–999. Wilcoxon tests are two-sided; Holm adjusts five tail metrics within each scenario comparison.

| Comparison | Metric | Observed left mean | Observed right mean | Phase-3 left, same seeds | Mean paired Δ | Better/Worse/Tied | p | p Holm |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| quadratic vs baseline | capture_rate | 1.0000 | 1.0000 | 0.3000 | +0.0000 | 0/0/10 | 1 | 1 |
| quadratic vs baseline | active_A_share | 0.0265 | 0.0262 | 0.2468 | +0.0003 | 4/6/0 | 0.9219 | 1 |
| quadratic vs baseline | nakamoto | 5.6595 | 3.1435 | 72.8910 | +2.5160 | 10/0/0 | 0.001953 | 0.009766 |
| quadratic vs baseline | gini_all | 0.9289 | 0.9862 | 0.6071 | -0.0572 | 10/0/0 | 0.001953 | 0.009766 |
| quadratic vs baseline | entropy_norm | 0.5296 | 0.3495 | 0.8526 | +0.1801 | 10/0/0 | 0.001953 | 0.009766 |
| cap_depth vs baseline | capture_rate | 0.9975 | 1.0000 | 1.0000 | -0.0025 | 1/0/9 | 1 | 1 |
| cap_depth vs baseline | active_A_share | 0.0269 | 0.0262 | 0.0257 | +0.0008 | 5/5/0 | 0.6953 | 1 |
| cap_depth vs baseline | nakamoto | 3.1650 | 3.1435 | 46.0260 | +0.0215 | 5/3/2 | 0.5859 | 1 |
| cap_depth vs baseline | gini_all | 0.9861 | 0.9862 | 0.5736 | -0.0000 | 6/4/0 | 0.8457 | 1 |
| cap_depth vs baseline | entropy_norm | 0.3493 | 0.3495 | 0.8567 | -0.0002 | 6/4/0 | 0.9219 | 1 |
| quadratic vs cap_depth | capture_rate | 1.0000 | 0.9975 | 0.3000 | +0.0025 | 0/1/9 | 1 | 1 |
| quadratic vs cap_depth | active_A_share | 0.0265 | 0.0269 | 0.2468 | -0.0005 | 7/3/0 | 0.8457 | 1 |
| quadratic vs cap_depth | nakamoto | 5.6595 | 3.1650 | 72.8910 | +2.4945 | 10/0/0 | 0.001953 | 0.009766 |
| quadratic vs cap_depth | gini_all | 0.9289 | 0.9861 | 0.6071 | -0.0572 | 10/0/0 | 0.001953 | 0.009766 |
| quadratic vs cap_depth | entropy_norm | 0.5296 | 0.3493 | 0.8526 | +0.1803 | 10/0/0 | 0.001953 | 0.009766 |

The Phase-3 column is descriptive, using its first ten healthy-start seeds. A comparison between synthetic Pareto weights and observed voter VP is not a test of a real DAO's future voting dynamics. The fitted Pareto tail index is descriptive and is not inserted into the simulation.
