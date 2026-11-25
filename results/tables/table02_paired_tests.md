# Table 02 — Paired Wilcoxon tests

Two-sided signed-rank tests compare matched seeds. Difference = left − right. 
Holm correction is applied to the five metrics within each experiment/regime/comparison family.
Improvement follows the direction in the table. Tests with all zero differences have p=1.

## main · N=500 · apathy_high

| Comparison | Tail metric | Better | Pairs | Improved/Worse/Tied | Median Δ | Mean Δ | W | p | p Holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| quadratic vs baseline | tail_capture_rate | lower | 20 | 4/1/15 | 0.000 | -0.150 | 1.000 | 0.1250 | 0.2108 |
| quadratic vs baseline | tail_mean_x_A_count | higher | 20 | 11/9/0 | 0.002 | 0.049 | 61.000 | 0.1054 | 0.2108 |
| quadratic vs baseline | tail_mean_nakamoto | higher | 20 | 19/1/0 | 109.438 | 92.036 | 2.000 | 0.0000 | 0.0000 |
| quadratic vs baseline | tail_mean_gini_all | lower | 20 | 16/4/0 | -0.305 | -0.238 | 10.000 | 0.0001 | 0.0003 |
| quadratic vs baseline | tail_mean_shannon_entropy_norm | higher | 20 | 17/3/0 | 0.118 | 0.113 | 10.000 | 0.0001 | 0.0003 |
| cap_depth vs baseline | tail_capture_rate | lower | 20 | 0/1/19 | 0.000 | 0.019 | 0.000 | 1.0000 | 1.0000 |
| cap_depth vs baseline | tail_mean_x_A_count | higher | 20 | 10/10/0 | -0.001 | -0.003 | 100.000 | 0.8695 | 1.0000 |
| cap_depth vs baseline | tail_mean_nakamoto | higher | 20 | 9/10/1 | -0.027 | -0.007 | 94.000 | 0.9843 | 1.0000 |
| cap_depth vs baseline | tail_mean_gini_all | lower | 20 | 10/10/0 | 0.000 | -0.000 | 102.000 | 0.9273 | 1.0000 |
| cap_depth vs baseline | tail_mean_shannon_entropy_norm | higher | 20 | 10/10/0 | -0.000 | 0.000 | 94.000 | 0.7012 | 1.0000 |
| quadratic vs cap_depth | tail_capture_rate | lower | 20 | 4/0/16 | 0.000 | -0.170 | 0.000 | 0.1250 | 0.1274 |
| quadratic vs cap_depth | tail_mean_x_A_count | higher | 20 | 12/8/0 | 0.001 | 0.051 | 55.000 | 0.0637 | 0.1274 |
| quadratic vs cap_depth | tail_mean_nakamoto | higher | 20 | 19/1/0 | 109.825 | 92.043 | 2.000 | 0.0000 | 0.0000 |
| quadratic vs cap_depth | tail_mean_gini_all | lower | 20 | 16/4/0 | -0.305 | -0.238 | 10.000 | 0.0001 | 0.0003 |
| quadratic vs cap_depth | tail_mean_shannon_entropy_norm | higher | 20 | 17/3/0 | 0.117 | 0.113 | 10.000 | 0.0001 | 0.0003 |

## main · N=500 · healthy_start

| Comparison | Tail metric | Better | Pairs | Improved/Worse/Tied | Median Δ | Mean Δ | W | p | p Holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| quadratic vs baseline | tail_capture_rate | lower | 20 | 11/1/8 | -0.110 | -0.455 | 2.000 | 0.0015 | 0.0059 |
| quadratic vs baseline | tail_mean_x_A_count | higher | 20 | 18/2/0 | 0.089 | 0.150 | 4.000 | 0.0000 | 0.0001 |
| quadratic vs baseline | tail_mean_nakamoto | higher | 20 | 16/4/0 | 46.642 | 53.871 | 29.000 | 0.0032 | 0.0095 |
| quadratic vs baseline | tail_mean_gini_all | lower | 20 | 11/9/0 | -0.127 | -0.086 | 61.000 | 0.1054 | 0.1054 |
| quadratic vs baseline | tail_mean_shannon_entropy_norm | higher | 20 | 11/9/0 | 0.064 | 0.062 | 49.000 | 0.0362 | 0.0725 |
| cap_depth vs baseline | tail_capture_rate | lower | 20 | 0/2/18 | 0.000 | 0.051 | 0.000 | 0.5000 | 1.0000 |
| cap_depth vs baseline | tail_mean_x_A_count | higher | 20 | 14/6/0 | 0.001 | -0.013 | 55.000 | 0.0637 | 0.3186 |
| cap_depth vs baseline | tail_mean_nakamoto | higher | 20 | 10/9/1 | 0.005 | 1.866 | 75.000 | 0.4413 | 1.0000 |
| cap_depth vs baseline | tail_mean_gini_all | lower | 20 | 9/11/0 | 0.000 | -0.016 | 93.000 | 0.6742 | 1.0000 |
| cap_depth vs baseline | tail_mean_shannon_entropy_norm | higher | 20 | 9/11/0 | -0.000 | 0.010 | 100.000 | 0.8695 | 1.0000 |
| quadratic vs cap_depth | tail_capture_rate | lower | 20 | 12/1/7 | -0.568 | -0.506 | 2.000 | 0.0007 | 0.0037 |
| quadratic vs cap_depth | tail_mean_x_A_count | higher | 20 | 15/5/0 | 0.174 | 0.162 | 23.000 | 0.0012 | 0.0048 |
| quadratic vs cap_depth | tail_mean_nakamoto | higher | 20 | 15/5/0 | 39.615 | 52.004 | 36.000 | 0.0083 | 0.0249 |
| quadratic vs cap_depth | tail_mean_gini_all | lower | 20 | 10/10/0 | -0.003 | -0.070 | 63.000 | 0.1231 | 0.2108 |
| quadratic vs cap_depth | tail_mean_shannon_entropy_norm | higher | 20 | 10/10/0 | 0.031 | 0.053 | 61.000 | 0.1054 | 0.2108 |

## robust_n1000 · N=1000 · apathy_high

| Comparison | Tail metric | Better | Pairs | Improved/Worse/Tied | Median Δ | Mean Δ | W | p | p Holm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| quadratic vs baseline | tail_capture_rate | lower | 10 | 4/0/6 | 0.000 | -0.300 | 0.000 | 0.1250 | 0.3164 |
| quadratic vs baseline | tail_mean_x_A_count | higher | 10 | 6/4/0 | 0.002 | 0.090 | 17.000 | 0.3223 | 0.3223 |
| quadratic vs baseline | tail_mean_nakamoto | higher | 10 | 9/1/0 | 122.280 | 122.694 | 4.000 | 0.0137 | 0.0684 |
| quadratic vs baseline | tail_mean_gini_all | lower | 10 | 7/3/0 | -0.196 | -0.143 | 11.000 | 0.1055 | 0.3164 |
| quadratic vs baseline | tail_mean_shannon_entropy_norm | higher | 10 | 9/1/0 | 0.082 | 0.089 | 4.000 | 0.0137 | 0.0684 |
| cap_depth vs baseline | tail_capture_rate | lower | 10 | 0/2/8 | 0.000 | 0.200 | 0.000 | 0.5000 | 0.5000 |
| cap_depth vs baseline | tail_mean_x_A_count | higher | 10 | 2/8/0 | -0.002 | -0.061 | 10.000 | 0.0840 | 0.3359 |
| cap_depth vs baseline | tail_mean_nakamoto | higher | 10 | 8/2/0 | 0.353 | 10.296 | 9.000 | 0.0645 | 0.3223 |
| cap_depth vs baseline | tail_mean_gini_all | lower | 10 | 6/4/0 | -0.001 | -0.052 | 12.000 | 0.1309 | 0.3926 |
| cap_depth vs baseline | tail_mean_shannon_entropy_norm | higher | 10 | 6/4/0 | 0.000 | 0.027 | 14.000 | 0.1934 | 0.3926 |
| quadratic vs cap_depth | tail_capture_rate | lower | 10 | 5/0/5 | -0.500 | -0.500 | 0.000 | 0.0625 | 0.2500 |
| quadratic vs cap_depth | tail_mean_x_A_count | higher | 10 | 7/3/0 | 0.138 | 0.151 | 10.000 | 0.0840 | 0.2520 |
| quadratic vs cap_depth | tail_mean_nakamoto | higher | 10 | 7/3/0 | 104.390 | 112.398 | 8.000 | 0.0488 | 0.2441 |
| quadratic vs cap_depth | tail_mean_gini_all | lower | 10 | 5/5/0 | -0.074 | -0.091 | 15.000 | 0.2324 | 0.2617 |
| quadratic vs cap_depth | tail_mean_shannon_entropy_norm | higher | 10 | 7/3/0 | 0.045 | 0.061 | 12.000 | 0.1309 | 0.2617 |
