# Table 03 — Early mechanism diagnostics

For each seed, first-50 values are averaged over rounds 0–49; the table shows the mean and median of those seed values. Round-0 columns summarize the seed values at t=0. 
First capture uses the complete 1000-round trajectory. These observational columns do not record which delegate choice failed a cap or depth check.

## main · N=500 · apathy_high · baseline

Seeds=20; captured at least once=20; never captured=0; first capture round mean/median=9.200/0.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.617 | 0.820 | 0.550 | 1.000 |
| v_A_share | 0.294 | 0.247 | 0.418 | 0.411 |
| v_C_share | 0.573 | 0.622 | 0.400 | 0.403 |
| stuck_share | 0.133 | 0.113 | 0.182 | 0.180 |
| gini_all | 0.780 | 0.794 | 0.855 | 0.850 |
| nakamoto | 21.080 | 19.940 | 14.300 | 14.500 |
| active_delegate_count | 307.673 | 325.840 | 225.000 | 225.000 |

## main · N=500 · apathy_high · cap_depth

Seeds=20; captured at least once=20; never captured=0; first capture round mean/median=31.100/2.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.728 | 0.960 | 0.450 | 0.000 |
| v_A_share | 0.279 | 0.199 | 0.461 | 0.437 |
| v_C_share | 0.670 | 0.763 | 0.429 | 0.423 |
| stuck_share | 0.051 | 0.041 | 0.110 | 0.056 |
| gini_all | 0.767 | 0.747 | 0.849 | 0.852 |
| nakamoto | 23.059 | 20.850 | 16.900 | 16.000 |
| active_delegate_count | 321.569 | 353.380 | 225.000 | 225.000 |

## main · N=500 · apathy_high · quadratic

Seeds=20; captured at least once=19; never captured=1; first capture round mean/median=13.895/1.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.608 | 0.920 | 0.300 | 0.000 |
| v_A_share | 0.316 | 0.219 | 0.445 | 0.445 |
| v_C_share | 0.589 | 0.714 | 0.403 | 0.405 |
| stuck_share | 0.095 | 0.064 | 0.152 | 0.143 |
| gini_all | 0.604 | 0.537 | 0.762 | 0.760 |
| nakamoto | 70.973 | 86.500 | 36.700 | 37.000 |
| active_delegate_count | 315.542 | 353.070 | 225.000 | 225.000 |

## main · N=500 · healthy_start · baseline

Seeds=20; captured at least once=20; never captured=0; first capture round mean/median=282.300/268.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.001 | 0.000 | 0.000 | 0.000 |
| v_A_share | 0.801 | 0.820 | 0.838 | 0.863 |
| v_C_share | 0.127 | 0.116 | 0.131 | 0.108 |
| stuck_share | 0.072 | 0.069 | 0.031 | 0.022 |
| gini_all | 0.738 | 0.734 | 0.696 | 0.692 |
| nakamoto | 24.832 | 26.180 | 28.950 | 29.000 |
| active_delegate_count | 356.759 | 356.180 | 400.000 | 400.000 |

## main · N=500 · healthy_start · cap_depth

Seeds=20; captured at least once=20; never captured=0; first capture round mean/median=190.550/177.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.008 | 0.000 | 0.000 | 0.000 |
| v_A_share | 0.818 | 0.833 | 0.852 | 0.872 |
| v_C_share | 0.127 | 0.127 | 0.112 | 0.110 |
| stuck_share | 0.055 | 0.033 | 0.036 | 0.015 |
| gini_all | 0.743 | 0.746 | 0.691 | 0.677 |
| nakamoto | 26.166 | 28.730 | 30.700 | 34.000 |
| active_delegate_count | 346.775 | 345.280 | 400.000 | 400.000 |

## main · N=500 · healthy_start · quadratic

Seeds=20; captured at least once=14; never captured=6; first capture round mean/median=455.571/436.500.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.000 | 0.000 | 0.000 | 0.000 |
| v_A_share | 0.797 | 0.801 | 0.845 | 0.845 |
| v_C_share | 0.143 | 0.142 | 0.125 | 0.120 |
| stuck_share | 0.060 | 0.059 | 0.030 | 0.029 |
| gini_all | 0.553 | 0.554 | 0.462 | 0.461 |
| nakamoto | 79.076 | 79.810 | 100.500 | 100.500 |
| active_delegate_count | 352.520 | 352.420 | 400.000 | 400.000 |

## robust_n1000 · N=1000 · apathy_high · baseline

Seeds=10; captured at least once=9; never captured=1; first capture round mean/median=28.444/2.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.652 | 0.890 | 0.400 | 0.000 |
| v_A_share | 0.287 | 0.214 | 0.446 | 0.441 |
| v_C_share | 0.596 | 0.685 | 0.366 | 0.360 |
| stuck_share | 0.117 | 0.094 | 0.189 | 0.163 |
| gini_all | 0.778 | 0.781 | 0.858 | 0.858 |
| nakamoto | 39.284 | 33.590 | 27.500 | 27.000 |
| active_delegate_count | 638.944 | 710.850 | 450.000 | 450.000 |

## robust_n1000 · N=1000 · apathy_high · cap_depth

Seeds=10; captured at least once=10; never captured=0; first capture round mean/median=12.700/2.500.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.770 | 0.940 | 0.500 | 0.500 |
| v_A_share | 0.269 | 0.208 | 0.464 | 0.456 |
| v_C_share | 0.671 | 0.743 | 0.440 | 0.443 |
| stuck_share | 0.060 | 0.030 | 0.096 | 0.059 |
| gini_all | 0.764 | 0.758 | 0.855 | 0.852 |
| nakamoto | 46.568 | 41.120 | 30.900 | 31.000 |
| active_delegate_count | 651.860 | 698.660 | 450.000 | 450.000 |

## robust_n1000 · N=1000 · apathy_high · quadratic

Seeds=10; captured at least once=6; never captured=4; first capture round mean/median=104.167/1.000.

| Metric | Early mean | Early median | Round-0 mean | Round-0 median |
| --- | --- | --- | --- | --- |
| capture_rate | 0.384 | 0.010 | 0.100 | 0.000 |
| v_A_share | 0.382 | 0.495 | 0.458 | 0.463 |
| v_C_share | 0.496 | 0.337 | 0.398 | 0.402 |
| stuck_share | 0.122 | 0.155 | 0.144 | 0.147 |
| gini_all | 0.668 | 0.753 | 0.764 | 0.764 |
| nakamoto | 112.052 | 76.020 | 72.100 | 71.500 |
| active_delegate_count | 563.000 | 464.230 | 450.000 | 450.000 |
