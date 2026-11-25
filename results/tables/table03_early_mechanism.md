# Table 03 — Early mechanism diagnostics

For each seed, first-50 values are averaged over rounds 0–49; the table shows the mean and median of those seed values. Round-0 columns summarize the seed values at t=0. 
First capture uses the complete 1000-round trajectory. These observational columns do not record which delegate choice failed a cap or depth check.

## main · N=500 · apathy_high · baseline

Seeds=20; captured at least once=20; never captured=0; first capture round mean/median=9.200/0.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.617 | 0.820 | — | — |
| v_A_share | 0.294 | 0.247 | — | — |
| v_C_share | 0.573 | 0.622 | — | — |
| stuck_share | 0.133 | 0.113 | — | — |
| gini_all | 0.780 | 0.794 | — | — |
| nakamoto | 21.080 | 19.940 | — | — |
| active_delegate_count | 307.673 | 325.840 | — | — |

## main · N=500 · apathy_high · cap_depth

Seeds=20; captured at least once=20; never captured=0; first capture round mean/median=31.100/2.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.728 | 0.960 | — | — |
| v_A_share | 0.279 | 0.199 | — | — |
| v_C_share | 0.670 | 0.763 | — | — |
| stuck_share | 0.051 | 0.041 | — | — |
| gini_all | 0.767 | 0.747 | — | — |
| nakamoto | 23.059 | 20.850 | — | — |
| active_delegate_count | 321.569 | 353.380 | — | — |

## main · N=500 · apathy_high · quadratic

Seeds=20; captured at least once=19; never captured=1; first capture round mean/median=13.895/1.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.608 | 0.920 | — | — |
| v_A_share | 0.316 | 0.219 | — | — |
| v_C_share | 0.589 | 0.714 | — | — |
| stuck_share | 0.095 | 0.064 | — | — |
| gini_all | 0.604 | 0.537 | — | — |
| nakamoto | 70.973 | 86.500 | — | — |
| active_delegate_count | 315.542 | 353.070 | — | — |

## main · N=500 · healthy_start · baseline

Seeds=20; captured at least once=20; never captured=0; first capture round mean/median=282.300/268.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.001 | 0.000 | — | — |
| v_A_share | 0.801 | 0.820 | — | — |
| v_C_share | 0.127 | 0.116 | — | — |
| stuck_share | 0.072 | 0.069 | — | — |
| gini_all | 0.738 | 0.734 | — | — |
| nakamoto | 24.832 | 26.180 | — | — |
| active_delegate_count | 356.759 | 356.180 | — | — |

## main · N=500 · healthy_start · cap_depth

Seeds=20; captured at least once=20; never captured=0; first capture round mean/median=190.550/177.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.008 | 0.000 | — | — |
| v_A_share | 0.818 | 0.833 | — | — |
| v_C_share | 0.127 | 0.127 | — | — |
| stuck_share | 0.055 | 0.033 | — | — |
| gini_all | 0.743 | 0.746 | — | — |
| nakamoto | 26.166 | 28.730 | — | — |
| active_delegate_count | 346.775 | 345.280 | — | — |

## main · N=500 · healthy_start · quadratic

Seeds=20; captured at least once=14; never captured=6; first capture round mean/median=455.571/436.500.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.000 | 0.000 | — | — |
| v_A_share | 0.797 | 0.801 | — | — |
| v_C_share | 0.143 | 0.142 | — | — |
| stuck_share | 0.060 | 0.059 | — | — |
| gini_all | 0.553 | 0.554 | — | — |
| nakamoto | 79.076 | 79.810 | — | — |
| active_delegate_count | 352.520 | 352.420 | — | — |

## robust_n1000 · N=1000 · apathy_high · baseline

Seeds=10; captured at least once=9; never captured=1; first capture round mean/median=28.444/2.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.652 | 0.890 | — | — |
| v_A_share | 0.287 | 0.214 | — | — |
| v_C_share | 0.596 | 0.685 | — | — |
| stuck_share | 0.117 | 0.094 | — | — |
| gini_all | 0.778 | 0.781 | — | — |
| nakamoto | 39.284 | 33.590 | — | — |
| active_delegate_count | 638.944 | 710.850 | — | — |

## robust_n1000 · N=1000 · apathy_high · cap_depth

Seeds=10; captured at least once=10; never captured=0; first capture round mean/median=12.700/2.500.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.770 | 0.940 | — | — |
| v_A_share | 0.269 | 0.208 | — | — |
| v_C_share | 0.671 | 0.743 | — | — |
| stuck_share | 0.060 | 0.030 | — | — |
| gini_all | 0.764 | 0.758 | — | — |
| nakamoto | 46.568 | 41.120 | — | — |
| active_delegate_count | 651.860 | 698.660 | — | — |

## robust_n1000 · N=1000 · apathy_high · quadratic

Seeds=10; captured at least once=6; never captured=4; first capture round mean/median=104.167/1.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.384 | 0.010 | — | — |
| v_A_share | 0.382 | 0.495 | — | — |
| v_C_share | 0.496 | 0.337 | — | — |
| stuck_share | 0.122 | 0.155 | — | — |
| gini_all | 0.668 | 0.753 | — | — |
| nakamoto | 112.052 | 76.020 | — | — |
| active_delegate_count | 563.000 | 464.230 | — | — |
