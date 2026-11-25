# Table 05 — Mechanism ablation

N=500, T=1000, 20 paired seeds per initial regime. Values are seed means; early=t0–49, tail=t800–999.
Shares use all voter vote weight as denominator. First choice means the accepted direct edge was the sampled first neighbor; its final root may differ.
Baseline/Quadratic cycle category also includes chains ending at a nonparticipating D. Rejection counters count attempts, not distinct wallets.
Paired Wilcoxon is two-sided; Holm family is every reported metric within each regime × window × comparison. All-zero differences have p=1.

## healthy_start

### Scenario summaries

| Window | Rule | Metric | Mean ± SD | Median [Q25, Q75] |
| --- | --- | --- | ---: | ---: |
| early | baseline | captured | 0.0010 ± 0.0045 | 0.0000 [0.0000, 0.0000] |
| early | baseline | x_A_count | 0.6134 ± 0.0257 | 0.6097 [0.5981, 0.6201] |
| early | baseline | v_A_share | 0.8009 ± 0.0576 | 0.8202 [0.7766, 0.8434] |
| early | baseline | v_C_share | 0.1267 ± 0.0519 | 0.1160 [0.0888, 0.1480] |
| early | baseline | V_tot_share | 0.9275 ± 0.0235 | 0.9312 [0.9214, 0.9410] |
| early | baseline | stuck_share | 0.0725 ± 0.0235 | 0.0688 [0.0590, 0.0786] |
| early | baseline | nakamoto | 24.8320 ± 9.8115 | 26.1800 [17.5600, 32.2250] |
| early | baseline | gini_all | 0.7376 ± 0.0442 | 0.7339 [0.7125, 0.7618] |
| early | baseline | shannon_entropy_norm | 0.7681 ± 0.0696 | 0.7895 [0.7386, 0.8063] |
| early | baseline | d_total_vote_share | 0.2894 ± 0.0505 | 0.2806 [0.2537, 0.3188] |
| early | baseline | d_to_a_count | 94.1130 ± 9.2667 | 93.4900 [87.5150, 102.9450] |
| early | baseline | d_to_c_count | 19.8270 ± 4.7343 | 18.2200 [16.9150, 23.7300] |
| early | baseline | d_to_a_share | 0.1803 ± 0.0336 | 0.1772 [0.1570, 0.2002] |
| early | baseline | d_to_c_share | 0.0366 ± 0.0150 | 0.0329 [0.0264, 0.0412] |
| early | baseline | d_first_choice_a_share | 0.1803 ± 0.0336 | 0.1772 [0.1570, 0.2002] |
| early | baseline | d_first_choice_c_share | 0.0366 ± 0.0150 | 0.0329 [0.0264, 0.0412] |
| early | baseline | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | stuck_nonpart_share | 0.0276 ± 0.0057 | 0.0274 [0.0237, 0.0314] |
| early | baseline | stuck_cycle_share | 0.0449 ± 0.0207 | 0.0422 [0.0345, 0.0490] |
| early | baseline | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | cap_depth | captured | 0.0080 ± 0.0358 | 0.0000 [0.0000, 0.0000] |
| early | cap_depth | x_A_count | 0.6056 ± 0.0308 | 0.6041 [0.5870, 0.6237] |
| early | cap_depth | v_A_share | 0.8170 ± 0.0566 | 0.8329 [0.7907, 0.8499] |
| early | cap_depth | v_C_share | 0.1281 ± 0.0262 | 0.1284 [0.1115, 0.1360] |
| early | cap_depth | V_tot_share | 0.9450 ± 0.0541 | 0.9666 [0.9382, 0.9722] |
| early | cap_depth | stuck_share | 0.0550 ± 0.0541 | 0.0334 [0.0278, 0.0618] |
| early | cap_depth | nakamoto | 26.1390 ± 10.2871 | 28.7300 [19.8750, 31.8800] |
| early | cap_depth | gini_all | 0.7426 ± 0.0474 | 0.7459 [0.7166, 0.7592] |
| early | cap_depth | shannon_entropy_norm | 0.7731 ± 0.0761 | 0.7967 [0.7573, 0.8097] |
| early | cap_depth | d_total_vote_share | 0.3003 ± 0.0706 | 0.2868 [0.2630, 0.3281] |
| early | cap_depth | d_to_a_count | 117.1680 ± 14.3427 | 119.1000 [108.8550, 127.6350] |
| early | cap_depth | d_to_c_count | 20.3480 ± 4.0961 | 21.9600 [16.7050, 23.2150] |
| early | cap_depth | d_to_a_share | 0.2088 ± 0.0412 | 0.2193 [0.1763, 0.2302] |
| early | cap_depth | d_to_c_share | 0.0366 ± 0.0136 | 0.0346 [0.0245, 0.0430] |
| early | cap_depth | d_first_choice_a_share | 0.1675 ± 0.0307 | 0.1695 [0.1478, 0.1863] |
| early | cap_depth | d_first_choice_c_share | 0.0300 ± 0.0117 | 0.0285 [0.0213, 0.0332] |
| early | cap_depth | d_rerouted_to_a_share | 0.0413 ± 0.0194 | 0.0366 [0.0302, 0.0463] |
| early | cap_depth | d_rerouted_to_c_share | 0.0065 ± 0.0035 | 0.0061 [0.0040, 0.0081] |
| early | cap_depth | stuck_nonpart_share | 0.0291 ± 0.0064 | 0.0291 [0.0252, 0.0348] |
| early | cap_depth | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | cap_depth | stuck_exhausted_share | 0.0259 ± 0.0513 | 0.0002 [0.0001, 0.0338] |
| early | cap_depth | reject_cap_attempts | 2.2790 ± 5.1484 | 0.3800 [0.0000, 2.3300] |
| early | cap_depth | reject_cap_on_a | 1.9200 ± 4.5129 | 0.2500 [0.0000, 1.6700] |
| early | cap_depth | reject_cap_on_c | 0.3590 ± 0.6551 | 0.0000 [0.0000, 0.6600] |
| early | cap_depth | reject_depth_attempts | 12.6740 ± 4.8325 | 12.6800 [10.8100, 14.7100] |
| early | cap_depth | reject_unresolved_fallback_attempts | 8.5500 ± 4.0576 | 7.8000 [6.3800, 9.0600] |
| early | cap_only | captured | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | cap_only | x_A_count | 0.6017 ± 0.0284 | 0.6049 [0.5894, 0.6214] |
| early | cap_only | v_A_share | 0.8279 ± 0.0521 | 0.8394 [0.7987, 0.8591] |
| early | cap_only | v_C_share | 0.1172 ± 0.0252 | 0.1245 [0.1097, 0.1362] |
| early | cap_only | V_tot_share | 0.9451 ± 0.0410 | 0.9663 [0.9263, 0.9717] |
| early | cap_only | stuck_share | 0.0549 ± 0.0410 | 0.0337 [0.0283, 0.0737] |
| early | cap_only | nakamoto | 24.6760 ± 9.6234 | 23.6000 [19.3850, 31.3900] |
| early | cap_only | gini_all | 0.7484 ± 0.0437 | 0.7488 [0.7338, 0.7592] |
| early | cap_only | shannon_entropy_norm | 0.7673 ± 0.0739 | 0.7792 [0.7558, 0.8048] |
| early | cap_only | d_total_vote_share | 0.2982 ± 0.0582 | 0.2964 [0.2766, 0.3359] |
| early | cap_only | d_to_a_count | 118.0960 ± 13.3198 | 121.0400 [113.1150, 126.3050] |
| early | cap_only | d_to_c_count | 21.4060 ± 5.1379 | 22.1700 [16.5500, 24.6550] |
| early | cap_only | d_to_a_share | 0.2059 ± 0.0425 | 0.1992 [0.1884, 0.2415] |
| early | cap_only | d_to_c_share | 0.0373 ± 0.0113 | 0.0387 [0.0280, 0.0466] |
| early | cap_only | d_first_choice_a_share | 0.1806 ± 0.0365 | 0.1776 [0.1639, 0.2061] |
| early | cap_only | d_first_choice_c_share | 0.0331 ± 0.0097 | 0.0351 [0.0253, 0.0392] |
| early | cap_only | d_rerouted_to_a_share | 0.0253 ± 0.0151 | 0.0209 [0.0181, 0.0252] |
| early | cap_only | d_rerouted_to_c_share | 0.0042 ± 0.0028 | 0.0037 [0.0024, 0.0050] |
| early | cap_only | stuck_nonpart_share | 0.0295 ± 0.0070 | 0.0288 [0.0261, 0.0321] |
| early | cap_only | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | cap_only | stuck_exhausted_share | 0.0254 ± 0.0371 | 0.0001 [0.0000, 0.0447] |
| early | cap_only | reject_cap_attempts | 2.5120 ± 5.3202 | 0.6500 [0.1950, 2.7750] |
| early | cap_only | reject_cap_on_a | 2.1830 ± 4.5268 | 0.6000 [0.1700, 2.1950] |
| early | cap_only | reject_cap_on_c | 0.3290 ± 0.8334 | 0.0200 [0.0000, 0.1350] |
| early | cap_only | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | cap_only | reject_unresolved_fallback_attempts | 7.2510 ± 3.0050 | 6.4300 [5.1950, 7.8000] |
| early | depth_only | captured | 0.0040 ± 0.0179 | 0.0000 [0.0000, 0.0000] |
| early | depth_only | x_A_count | 0.5987 ± 0.0311 | 0.5967 [0.5717, 0.6225] |
| early | depth_only | v_A_share | 0.8336 ± 0.0311 | 0.8282 [0.8149, 0.8537] |
| early | depth_only | v_C_share | 0.1345 ± 0.0292 | 0.1363 [0.1115, 0.1570] |
| early | depth_only | V_tot_share | 0.9681 ± 0.0074 | 0.9696 [0.9639, 0.9742] |
| early | depth_only | stuck_share | 0.0319 ± 0.0074 | 0.0304 [0.0258, 0.0361] |
| early | depth_only | nakamoto | 24.0370 ± 10.2030 | 23.8200 [15.9550, 30.6450] |
| early | depth_only | gini_all | 0.7514 ± 0.0471 | 0.7486 [0.7273, 0.7774] |
| early | depth_only | shannon_entropy_norm | 0.7607 ± 0.0747 | 0.7752 [0.7375, 0.8010] |
| early | depth_only | d_total_vote_share | 0.3204 ± 0.0709 | 0.2902 [0.2764, 0.3490] |
| early | depth_only | d_to_a_count | 118.1570 ± 13.1444 | 117.9400 [111.0650, 127.5050] |
| early | depth_only | d_to_c_count | 21.4230 ± 4.5849 | 22.5300 [17.0300, 24.7000] |
| early | depth_only | d_to_a_share | 0.2415 ± 0.0508 | 0.2283 [0.2126, 0.2651] |
| early | depth_only | d_to_c_share | 0.0470 ± 0.0206 | 0.0433 [0.0306, 0.0563] |
| early | depth_only | d_first_choice_a_share | 0.1923 ± 0.0316 | 0.1930 [0.1715, 0.2035] |
| early | depth_only | d_first_choice_c_share | 0.0377 ± 0.0159 | 0.0338 [0.0285, 0.0433] |
| early | depth_only | d_rerouted_to_a_share | 0.0492 ± 0.0262 | 0.0416 [0.0314, 0.0630] |
| early | depth_only | d_rerouted_to_c_share | 0.0092 ± 0.0080 | 0.0068 [0.0044, 0.0115] |
| early | depth_only | stuck_nonpart_share | 0.0317 ± 0.0072 | 0.0303 [0.0257, 0.0352] |
| early | depth_only | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | depth_only | stuck_exhausted_share | 0.0002 ± 0.0004 | 0.0001 [0.0000, 0.0003] |
| early | depth_only | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | depth_only | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | depth_only | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | depth_only | reject_depth_attempts | 13.7420 ± 5.1199 | 12.9500 [11.1750, 17.0250] |
| early | depth_only | reject_unresolved_fallback_attempts | 8.2480 ± 3.9330 | 7.5900 [6.2200, 9.3450] |
| early | no_delegation | captured | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | x_A_count | 0.7343 ± 0.0224 | 0.7356 [0.7202, 0.7510] |
| early | no_delegation | v_A_share | 0.7435 ± 0.0429 | 0.7474 [0.7276, 0.7627] |
| early | no_delegation | v_C_share | 0.0986 ± 0.0161 | 0.0949 [0.0900, 0.1056] |
| early | no_delegation | V_tot_share | 0.8421 ± 0.0413 | 0.8487 [0.8169, 0.8672] |
| early | no_delegation | stuck_share | 0.1579 ± 0.0413 | 0.1513 [0.1328, 0.1831] |
| early | no_delegation | nakamoto | 34.8870 ± 15.8683 | 37.1600 [25.1700, 41.8900] |
| early | no_delegation | gini_all | 0.6497 ± 0.0670 | 0.6438 [0.6170, 0.6691] |
| early | no_delegation | shannon_entropy_norm | 0.8028 ± 0.0893 | 0.8235 [0.7935, 0.8509] |
| early | no_delegation | d_total_vote_share | 0.1579 ± 0.0413 | 0.1513 [0.1328, 0.1831] |
| early | no_delegation | d_to_a_count | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_to_c_count | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_first_choice_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_first_choice_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | stuck_nonpart_share | 0.1579 ± 0.0413 | 0.1513 [0.1328, 0.1831] |
| early | no_delegation | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | captured | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | x_A_count | 0.6079 ± 0.0287 | 0.6060 [0.5825, 0.6337] |
| early | quadratic | v_A_share | 0.7975 ± 0.0281 | 0.8006 [0.7770, 0.8139] |
| early | quadratic | v_C_share | 0.1427 ± 0.0275 | 0.1419 [0.1274, 0.1614] |
| early | quadratic | V_tot_share | 0.9402 ± 0.0102 | 0.9415 [0.9321, 0.9468] |
| early | quadratic | stuck_share | 0.0598 ± 0.0102 | 0.0585 [0.0532, 0.0679] |
| early | quadratic | nakamoto | 79.0760 ± 7.1879 | 79.8100 [74.3200, 84.8250] |
| early | quadratic | gini_all | 0.5529 ± 0.0280 | 0.5537 [0.5298, 0.5744] |
| early | quadratic | shannon_entropy_norm | 0.8965 ± 0.0116 | 0.8989 [0.8889, 0.9056] |
| early | quadratic | d_total_vote_share | 0.2927 ± 0.0273 | 0.2923 [0.2725, 0.3109] |
| early | quadratic | d_to_a_count | 96.2580 ± 8.3338 | 96.2400 [88.6000, 101.4150] |
| early | quadratic | d_to_c_count | 22.0900 ± 5.8223 | 19.8400 [18.8850, 25.9700] |
| early | quadratic | d_to_a_share | 0.1892 ± 0.0196 | 0.1883 [0.1756, 0.2015] |
| early | quadratic | d_to_c_share | 0.0437 ± 0.0109 | 0.0411 [0.0354, 0.0535] |
| early | quadratic | d_first_choice_a_share | 0.1892 ± 0.0196 | 0.1883 [0.1756, 0.2015] |
| early | quadratic | d_first_choice_c_share | 0.0437 ± 0.0109 | 0.0411 [0.0354, 0.0535] |
| early | quadratic | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | stuck_nonpart_share | 0.0287 ± 0.0027 | 0.0285 [0.0275, 0.0310] |
| early | quadratic | stuck_cycle_share | 0.0311 ± 0.0078 | 0.0305 [0.0257, 0.0364] |
| early | quadratic | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | captured | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | x_A_count | 0.7000 ± 0.0000 | 0.7000 [0.7000, 0.7000] |
| round0 | baseline | v_A_share | 0.8380 ± 0.0695 | 0.8634 [0.8126, 0.8765] |
| round0 | baseline | v_C_share | 0.1305 ± 0.0642 | 0.1077 [0.0933, 0.1544] |
| round0 | baseline | V_tot_share | 0.9686 ± 0.0345 | 0.9784 [0.9680, 0.9852] |
| round0 | baseline | stuck_share | 0.0314 ± 0.0345 | 0.0216 [0.0148, 0.0320] |
| round0 | baseline | nakamoto | 28.9500 ± 12.7835 | 29.0000 [19.2500, 37.5000] |
| round0 | baseline | gini_all | 0.6956 ± 0.0542 | 0.6921 [0.6630, 0.7232] |
| round0 | baseline | shannon_entropy_norm | 0.7892 ± 0.0802 | 0.8067 [0.7556, 0.8351] |
| round0 | baseline | d_total_vote_share | 0.1987 ± 0.0720 | 0.1774 [0.1678, 0.2222] |
| round0 | baseline | d_to_a_count | 72.7000 ± 6.5943 | 72.0000 [68.7500, 77.2500] |
| round0 | baseline | d_to_c_count | 12.3000 ± 4.6803 | 11.0000 [9.7500, 16.2500] |
| round0 | baseline | d_to_a_share | 0.1263 ± 0.0336 | 0.1261 [0.1119, 0.1382] |
| round0 | baseline | d_to_c_share | 0.0410 ± 0.0608 | 0.0133 [0.0093, 0.0421] |
| round0 | baseline | d_first_choice_a_share | 0.1263 ± 0.0336 | 0.1261 [0.1119, 0.1382] |
| round0 | baseline | d_first_choice_c_share | 0.0410 ± 0.0608 | 0.0133 [0.0093, 0.0421] |
| round0 | baseline | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | stuck_nonpart_share | 0.0200 ± 0.0299 | 0.0131 [0.0096, 0.0169] |
| round0 | baseline | stuck_cycle_share | 0.0115 ± 0.0152 | 0.0060 [0.0019, 0.0133] |
| round0 | baseline | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_depth | captured | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_depth | x_A_count | 0.7000 ± 0.0000 | 0.7000 [0.7000, 0.7000] |
| round0 | cap_depth | v_A_share | 0.8518 ± 0.0610 | 0.8719 [0.8346, 0.8830] |
| round0 | cap_depth | v_C_share | 0.1121 ± 0.0249 | 0.1099 [0.0996, 0.1213] |
| round0 | cap_depth | V_tot_share | 0.9639 ± 0.0578 | 0.9853 [0.9807, 0.9902] |
| round0 | cap_depth | stuck_share | 0.0361 ± 0.0578 | 0.0147 [0.0098, 0.0193] |
| round0 | cap_depth | nakamoto | 30.7000 ± 12.6662 | 34.0000 [23.2500, 37.7500] |
| round0 | cap_depth | gini_all | 0.6909 ± 0.0536 | 0.6767 [0.6609, 0.7125] |
| round0 | cap_depth | shannon_entropy_norm | 0.7982 ± 0.0791 | 0.8187 [0.7870, 0.8407] |
| round0 | cap_depth | d_total_vote_share | 0.1987 ± 0.0720 | 0.1774 [0.1678, 0.2222] |
| round0 | cap_depth | d_to_a_count | 78.2500 ± 5.7936 | 78.5000 [76.0000, 82.0000] |
| round0 | cap_depth | d_to_c_count | 11.5000 ± 3.9537 | 11.5000 [9.0000, 13.0000] |
| round0 | cap_depth | d_to_a_share | 0.1400 ± 0.0416 | 0.1424 [0.1118, 0.1509] |
| round0 | cap_depth | d_to_c_share | 0.0225 ± 0.0200 | 0.0174 [0.0104, 0.0244] |
| round0 | cap_depth | d_first_choice_a_share | 0.1289 ± 0.0434 | 0.1277 [0.1009, 0.1462] |
| round0 | cap_depth | d_first_choice_c_share | 0.0221 ± 0.0196 | 0.0166 [0.0104, 0.0241] |
| round0 | cap_depth | d_rerouted_to_a_share | 0.0111 ± 0.0094 | 0.0093 [0.0033, 0.0154] |
| round0 | cap_depth | d_rerouted_to_c_share | 0.0004 ± 0.0007 | 0.0000 [0.0000, 0.0007] |
| round0 | cap_depth | stuck_nonpart_share | 0.0200 ± 0.0299 | 0.0131 [0.0096, 0.0169] |
| round0 | cap_depth | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_depth | stuck_exhausted_share | 0.0162 ± 0.0523 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_depth | reject_cap_attempts | 1.0000 ± 2.1026 | 0.0000 [0.0000, 0.2500] |
| round0 | cap_depth | reject_cap_on_a | 0.9500 ± 1.9595 | 0.0000 [0.0000, 0.2500] |
| round0 | cap_depth | reject_cap_on_c | 0.0500 ± 0.2236 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_depth | reject_depth_attempts | 1.5000 ± 1.4327 | 1.0000 [0.0000, 2.2500] |
| round0 | cap_depth | reject_unresolved_fallback_attempts | 1.1500 ± 1.0400 | 1.0000 [0.0000, 2.0000] |
| round0 | cap_only | captured | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_only | x_A_count | 0.7000 ± 0.0000 | 0.7000 [0.7000, 0.7000] |
| round0 | cap_only | v_A_share | 0.8504 ± 0.0633 | 0.8719 [0.8346, 0.8817] |
| round0 | cap_only | v_C_share | 0.1135 ± 0.0246 | 0.1137 [0.0996, 0.1236] |
| round0 | cap_only | V_tot_share | 0.9639 ± 0.0578 | 0.9853 [0.9807, 0.9902] |
| round0 | cap_only | stuck_share | 0.0361 ± 0.0578 | 0.0147 [0.0098, 0.0193] |
| round0 | cap_only | nakamoto | 30.4000 ± 12.4452 | 33.5000 [23.2500, 37.5000] |
| round0 | cap_only | gini_all | 0.6914 ± 0.0533 | 0.6771 [0.6613, 0.7126] |
| round0 | cap_only | shannon_entropy_norm | 0.7977 ± 0.0789 | 0.8185 [0.7867, 0.8405] |
| round0 | cap_only | d_total_vote_share | 0.1987 ± 0.0720 | 0.1774 [0.1678, 0.2222] |
| round0 | cap_only | d_to_a_count | 78.0000 ± 6.0000 | 78.5000 [76.0000, 81.2500] |
| round0 | cap_only | d_to_c_count | 11.7500 ± 4.1151 | 12.0000 [9.0000, 13.2500] |
| round0 | cap_only | d_to_a_share | 0.1386 ± 0.0428 | 0.1412 [0.1118, 0.1510] |
| round0 | cap_only | d_to_c_share | 0.0240 ± 0.0197 | 0.0190 [0.0120, 0.0302] |
| round0 | cap_only | d_first_choice_a_share | 0.1310 ± 0.0436 | 0.1291 [0.1034, 0.1467] |
| round0 | cap_only | d_first_choice_c_share | 0.0229 ± 0.0194 | 0.0180 [0.0120, 0.0261] |
| round0 | cap_only | d_rerouted_to_a_share | 0.0076 ± 0.0082 | 0.0044 [0.0022, 0.0097] |
| round0 | cap_only | d_rerouted_to_c_share | 0.0011 ± 0.0033 | 0.0000 [0.0000, 0.0007] |
| round0 | cap_only | stuck_nonpart_share | 0.0200 ± 0.0299 | 0.0131 [0.0096, 0.0169] |
| round0 | cap_only | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_only | stuck_exhausted_share | 0.0162 ± 0.0523 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_only | reject_cap_attempts | 1.0000 ± 2.1026 | 0.0000 [0.0000, 0.2500] |
| round0 | cap_only | reject_cap_on_a | 0.9500 ± 1.9595 | 0.0000 [0.0000, 0.2500] |
| round0 | cap_only | reject_cap_on_c | 0.0500 ± 0.2236 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_only | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_only | reject_unresolved_fallback_attempts | 1.1500 ± 1.0400 | 1.0000 [0.0000, 2.0000] |
| round0 | depth_only | captured | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | depth_only | x_A_count | 0.7000 ± 0.0000 | 0.7000 [0.7000, 0.7000] |
| round0 | depth_only | v_A_share | 0.8680 ± 0.0364 | 0.8736 [0.8637, 0.8844] |
| round0 | depth_only | v_C_share | 0.1120 ± 0.0249 | 0.1099 [0.0996, 0.1213] |
| round0 | depth_only | V_tot_share | 0.9800 ± 0.0299 | 0.9869 [0.9831, 0.9904] |
| round0 | depth_only | stuck_share | 0.0200 ± 0.0299 | 0.0131 [0.0096, 0.0169] |
| round0 | depth_only | nakamoto | 29.1500 ± 13.1480 | 30.0000 [17.7500, 37.7500] |
| round0 | depth_only | gini_all | 0.6962 ± 0.0543 | 0.6897 [0.6619, 0.7262] |
| round0 | depth_only | shannon_entropy_norm | 0.7911 ± 0.0799 | 0.8136 [0.7605, 0.8345] |
| round0 | depth_only | d_total_vote_share | 0.1987 ± 0.0720 | 0.1774 [0.1678, 0.2222] |
| round0 | depth_only | d_to_a_count | 78.4500 ± 5.6520 | 78.5000 [76.0000, 82.0000] |
| round0 | depth_only | d_to_c_count | 11.4000 ± 3.8169 | 11.5000 [9.0000, 13.0000] |
| round0 | depth_only | d_to_a_share | 0.1563 ± 0.0641 | 0.1447 [0.1193, 0.1723] |
| round0 | depth_only | d_to_c_share | 0.0225 ± 0.0198 | 0.0174 [0.0104, 0.0244] |
| round0 | depth_only | d_first_choice_a_share | 0.1453 ± 0.0610 | 0.1339 [0.1088, 0.1651] |
| round0 | depth_only | d_first_choice_c_share | 0.0221 ± 0.0196 | 0.0166 [0.0104, 0.0241] |
| round0 | depth_only | d_rerouted_to_a_share | 0.0110 ± 0.0094 | 0.0093 [0.0027, 0.0150] |
| round0 | depth_only | d_rerouted_to_c_share | 0.0003 ± 0.0006 | 0.0000 [0.0000, 0.0006] |
| round0 | depth_only | stuck_nonpart_share | 0.0200 ± 0.0299 | 0.0131 [0.0096, 0.0169] |
| round0 | depth_only | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | depth_only | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | depth_only | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | depth_only | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | depth_only | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | depth_only | reject_depth_attempts | 1.5000 ± 1.4327 | 1.0000 [0.0000, 2.2500] |
| round0 | depth_only | reject_unresolved_fallback_attempts | 1.1500 ± 1.0400 | 1.0000 [0.0000, 2.0000] |
| round0 | no_delegation | captured | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | x_A_count | 0.7000 ± 0.0000 | 0.7000 [0.7000, 0.7000] |
| round0 | no_delegation | v_A_share | 0.7118 ± 0.0738 | 0.7261 [0.6728, 0.7629] |
| round0 | no_delegation | v_C_share | 0.0895 ± 0.0223 | 0.0888 [0.0756, 0.1064] |
| round0 | no_delegation | V_tot_share | 0.8013 ± 0.0720 | 0.8226 [0.7778, 0.8322] |
| round0 | no_delegation | stuck_share | 0.1987 ± 0.0720 | 0.1774 [0.1678, 0.2222] |
| round0 | no_delegation | nakamoto | 34.1500 ± 14.9992 | 37.0000 [25.5000, 43.0000] |
| round0 | no_delegation | gini_all | 0.6638 ± 0.0630 | 0.6523 [0.6251, 0.6823] |
| round0 | no_delegation | shannon_entropy_norm | 0.8007 ± 0.0883 | 0.8260 [0.7905, 0.8480] |
| round0 | no_delegation | d_total_vote_share | 0.1987 ± 0.0720 | 0.1774 [0.1678, 0.2222] |
| round0 | no_delegation | d_to_a_count | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_to_c_count | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_first_choice_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_first_choice_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | stuck_nonpart_share | 0.1987 ± 0.0720 | 0.1774 [0.1678, 0.2222] |
| round0 | no_delegation | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | captured | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | x_A_count | 0.7000 ± 0.0000 | 0.7000 [0.7000, 0.7000] |
| round0 | quadratic | v_A_share | 0.8450 ± 0.0194 | 0.8453 [0.8313, 0.8611] |
| round0 | quadratic | v_C_share | 0.1254 ± 0.0153 | 0.1198 [0.1136, 0.1373] |
| round0 | quadratic | V_tot_share | 0.9703 ± 0.0126 | 0.9713 [0.9684, 0.9756] |
| round0 | quadratic | stuck_share | 0.0297 ± 0.0126 | 0.0287 [0.0244, 0.0316] |
| round0 | quadratic | nakamoto | 100.5000 ± 5.3459 | 100.5000 [98.0000, 103.5000] |
| round0 | quadratic | gini_all | 0.4619 ± 0.0151 | 0.4613 [0.4536, 0.4672] |
| round0 | quadratic | shannon_entropy_norm | 0.9274 ± 0.0068 | 0.9282 [0.9235, 0.9326] |
| round0 | quadratic | d_total_vote_share | 0.1976 ± 0.0144 | 0.1978 [0.1921, 0.2035] |
| round0 | quadratic | d_to_a_count | 72.5000 ± 6.9396 | 74.0000 [66.7500, 77.0000] |
| round0 | quadratic | d_to_c_count | 12.5500 ± 5.2262 | 11.5000 [7.7500, 16.5000] |
| round0 | quadratic | d_to_a_share | 0.1409 ± 0.0183 | 0.1397 [0.1313, 0.1509] |
| round0 | quadratic | d_to_c_share | 0.0270 ± 0.0140 | 0.0285 [0.0158, 0.0342] |
| round0 | quadratic | d_first_choice_a_share | 0.1409 ± 0.0183 | 0.1397 [0.1313, 0.1509] |
| round0 | quadratic | d_first_choice_c_share | 0.0270 ± 0.0140 | 0.0285 [0.0158, 0.0342] |
| round0 | quadratic | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | stuck_nonpart_share | 0.0194 ± 0.0073 | 0.0194 [0.0142, 0.0210] |
| round0 | quadratic | stuck_cycle_share | 0.0103 ± 0.0077 | 0.0103 [0.0045, 0.0134] |
| round0 | quadratic | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | captured | 0.9477 ± 0.2233 | 1.0000 [1.0000, 1.0000] |
| tail | baseline | x_A_count | 0.0388 ± 0.0649 | 0.0241 [0.0236, 0.0253] |
| tail | baseline | v_A_share | 0.0505 ± 0.1175 | 0.0221 [0.0210, 0.0285] |
| tail | baseline | v_C_share | 0.9320 ± 0.1843 | 0.9744 [0.9691, 0.9768] |
| tail | baseline | V_tot_share | 0.9825 ± 0.0669 | 0.9977 [0.9968, 0.9980] |
| tail | baseline | stuck_share | 0.0175 ± 0.0669 | 0.0023 [0.0020, 0.0032] |
| tail | baseline | nakamoto | 37.2117 ± 18.3331 | 35.3575 [23.3325, 49.9100] |
| tail | baseline | gini_all | 0.6145 ± 0.0902 | 0.5998 [0.5590, 0.6441] |
| tail | baseline | shannon_entropy_norm | 0.8168 ± 0.0868 | 0.8378 [0.7910, 0.8670] |
| tail | baseline | d_total_vote_share | 0.0529 ± 0.1357 | 0.0215 [0.0184, 0.0271] |
| tail | baseline | d_to_a_count | 6.9607 ± 30.1586 | 0.2100 [0.1500, 0.2700] |
| tail | baseline | d_to_c_count | 12.7335 ± 7.6892 | 11.0725 [10.6675, 11.4700] |
| tail | baseline | d_to_a_share | 0.0126 ± 0.0547 | 0.0003 [0.0002, 0.0005] |
| tail | baseline | d_to_c_share | 0.0228 ± 0.0151 | 0.0190 [0.0162, 0.0235] |
| tail | baseline | d_first_choice_a_share | 0.0126 ± 0.0547 | 0.0003 [0.0002, 0.0005] |
| tail | baseline | d_first_choice_c_share | 0.0228 ± 0.0151 | 0.0190 [0.0162, 0.0235] |
| tail | baseline | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | stuck_nonpart_share | 0.0055 ± 0.0142 | 0.0022 [0.0019, 0.0027] |
| tail | baseline | stuck_cycle_share | 0.0120 ± 0.0527 | 0.0001 [0.0001, 0.0002] |
| tail | baseline | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | cap_depth | captured | 0.9985 ± 0.0067 | 1.0000 [1.0000, 1.0000] |
| tail | cap_depth | x_A_count | 0.0264 ± 0.0023 | 0.0265 [0.0249, 0.0276] |
| tail | cap_depth | v_A_share | 0.0286 ± 0.0089 | 0.0285 [0.0229, 0.0334] |
| tail | cap_depth | v_C_share | 0.9674 ± 0.0111 | 0.9681 [0.9644, 0.9748] |
| tail | cap_depth | V_tot_share | 0.9960 ± 0.0058 | 0.9973 [0.9963, 0.9981] |
| tail | cap_depth | stuck_share | 0.0040 ± 0.0058 | 0.0027 [0.0019, 0.0037] |
| tail | cap_depth | nakamoto | 38.9660 ± 17.4949 | 39.3450 [25.2025, 49.6463] |
| tail | cap_depth | gini_all | 0.5989 ± 0.0692 | 0.5898 [0.5604, 0.6317] |
| tail | cap_depth | shannon_entropy_norm | 0.8264 ± 0.0829 | 0.8455 [0.7983, 0.8710] |
| tail | cap_depth | d_total_vote_share | 0.0245 ± 0.0072 | 0.0235 [0.0192, 0.0275] |
| tail | cap_depth | d_to_a_count | 0.2735 ± 0.0692 | 0.2650 [0.2200, 0.3025] |
| tail | cap_depth | d_to_c_count | 10.8372 ± 1.2405 | 10.7600 [9.9025, 11.8850] |
| tail | cap_depth | d_to_a_share | 0.0005 ± 0.0003 | 0.0004 [0.0003, 0.0005] |
| tail | cap_depth | d_to_c_share | 0.0201 ± 0.0051 | 0.0193 [0.0157, 0.0230] |
| tail | cap_depth | d_first_choice_a_share | 0.0005 ± 0.0004 | 0.0003 [0.0003, 0.0005] |
| tail | cap_depth | d_first_choice_c_share | 0.0198 ± 0.0051 | 0.0190 [0.0157, 0.0227] |
| tail | cap_depth | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | cap_depth | d_rerouted_to_c_share | 0.0002 ± 0.0003 | 0.0001 [0.0001, 0.0002] |
| tail | cap_depth | stuck_nonpart_share | 0.0026 ± 0.0008 | 0.0025 [0.0019, 0.0031] |
| tail | cap_depth | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | cap_depth | stuck_exhausted_share | 0.0014 ± 0.0054 | 0.0000 [0.0000, 0.0000] |
| tail | cap_depth | reject_cap_attempts | 0.1417 ± 0.2658 | 0.0250 [0.0000, 0.1263] |
| tail | cap_depth | reject_cap_on_a | 0.0030 ± 0.0085 | 0.0000 [0.0000, 0.0000] |
| tail | cap_depth | reject_cap_on_c | 0.1387 ± 0.2601 | 0.0250 [0.0000, 0.1225] |
| tail | cap_depth | reject_depth_attempts | 0.0033 ± 0.0047 | 0.0000 [0.0000, 0.0050] |
| tail | cap_depth | reject_unresolved_fallback_attempts | 0.0090 ± 0.0095 | 0.0075 [0.0000, 0.0150] |
| tail | cap_only | captured | 0.9778 ± 0.0995 | 1.0000 [1.0000, 1.0000] |
| tail | cap_only | x_A_count | 0.0285 ± 0.0123 | 0.0255 [0.0244, 0.0279] |
| tail | cap_only | v_A_share | 0.0380 ± 0.0527 | 0.0259 [0.0227, 0.0320] |
| tail | cap_only | v_C_share | 0.9584 ± 0.0525 | 0.9718 [0.9655, 0.9749] |
| tail | cap_only | V_tot_share | 0.9964 ± 0.0025 | 0.9972 [0.9961, 0.9979] |
| tail | cap_only | stuck_share | 0.0036 ± 0.0025 | 0.0028 [0.0021, 0.0039] |
| tail | cap_only | nakamoto | 39.1070 ± 17.8286 | 39.6875 [24.4738, 50.3537] |
| tail | cap_only | gini_all | 0.5993 ± 0.0719 | 0.5888 [0.5581, 0.6357] |
| tail | cap_only | shannon_entropy_norm | 0.8261 ± 0.0841 | 0.8462 [0.7992, 0.8713] |
| tail | cap_only | d_total_vote_share | 0.0237 ± 0.0062 | 0.0229 [0.0194, 0.0253] |
| tail | cap_only | d_to_a_count | 0.3768 ± 0.7514 | 0.2050 [0.1737, 0.2612] |
| tail | cap_only | d_to_c_count | 11.6205 ± 3.4651 | 11.2275 [10.3112, 11.8700] |
| tail | cap_only | d_to_a_share | 0.0005 ± 0.0008 | 0.0003 [0.0003, 0.0004] |
| tail | cap_only | d_to_c_share | 0.0195 ± 0.0059 | 0.0192 [0.0157, 0.0228] |
| tail | cap_only | d_first_choice_a_share | 0.0005 ± 0.0008 | 0.0003 [0.0003, 0.0004] |
| tail | cap_only | d_first_choice_c_share | 0.0192 ± 0.0059 | 0.0188 [0.0157, 0.0218] |
| tail | cap_only | d_rerouted_to_a_share | 0.0000 ± 0.0001 | 0.0000 [0.0000, 0.0000] |
| tail | cap_only | d_rerouted_to_c_share | 0.0003 ± 0.0004 | 0.0001 [0.0001, 0.0006] |
| tail | cap_only | stuck_nonpart_share | 0.0025 ± 0.0009 | 0.0024 [0.0020, 0.0028] |
| tail | cap_only | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | cap_only | stuck_exhausted_share | 0.0011 ± 0.0024 | 0.0000 [0.0000, 0.0005] |
| tail | cap_only | reject_cap_attempts | 0.2100 ± 0.4362 | 0.0025 [0.0000, 0.1462] |
| tail | cap_only | reject_cap_on_a | 0.0550 ± 0.2367 | 0.0000 [0.0000, 0.0000] |
| tail | cap_only | reject_cap_on_c | 0.1550 ± 0.3332 | 0.0025 [0.0000, 0.1462] |
| tail | cap_only | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | cap_only | reject_unresolved_fallback_attempts | 0.0328 ± 0.0853 | 0.0100 [0.0050, 0.0200] |
| tail | depth_only | captured | 1.0000 ± 0.0000 | 1.0000 [1.0000, 1.0000] |
| tail | depth_only | x_A_count | 0.0261 ± 0.0028 | 0.0259 [0.0239, 0.0281] |
| tail | depth_only | v_A_share | 0.0277 ± 0.0068 | 0.0277 [0.0225, 0.0316] |
| tail | depth_only | v_C_share | 0.9698 ± 0.0069 | 0.9698 [0.9659, 0.9758] |
| tail | depth_only | V_tot_share | 0.9975 ± 0.0008 | 0.9974 [0.9971, 0.9982] |
| tail | depth_only | stuck_share | 0.0025 ± 0.0008 | 0.0026 [0.0018, 0.0029] |
| tail | depth_only | nakamoto | 38.8250 ± 17.7163 | 39.2750 [24.3150, 50.0275] |
| tail | depth_only | gini_all | 0.5998 ± 0.0699 | 0.5925 [0.5578, 0.6359] |
| tail | depth_only | shannon_entropy_norm | 0.8256 ± 0.0832 | 0.8449 [0.7985, 0.8716] |
| tail | depth_only | d_total_vote_share | 0.0248 ± 0.0063 | 0.0242 [0.0226, 0.0290] |
| tail | depth_only | d_to_a_count | 0.2717 ± 0.0885 | 0.2850 [0.2175, 0.3063] |
| tail | depth_only | d_to_c_count | 11.0272 ± 1.3051 | 11.0500 [10.2387, 12.2050] |
| tail | depth_only | d_to_a_share | 0.0005 ± 0.0003 | 0.0004 [0.0003, 0.0006] |
| tail | depth_only | d_to_c_share | 0.0218 ± 0.0056 | 0.0221 [0.0199, 0.0252] |
| tail | depth_only | d_first_choice_a_share | 0.0005 ± 0.0003 | 0.0004 [0.0003, 0.0006] |
| tail | depth_only | d_first_choice_c_share | 0.0217 ± 0.0056 | 0.0221 [0.0198, 0.0244] |
| tail | depth_only | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | depth_only | d_rerouted_to_c_share | 0.0001 ± 0.0003 | 0.0001 [0.0000, 0.0001] |
| tail | depth_only | stuck_nonpart_share | 0.0025 ± 0.0008 | 0.0026 [0.0018, 0.0029] |
| tail | depth_only | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | depth_only | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | depth_only | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | depth_only | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | depth_only | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | depth_only | reject_depth_attempts | 0.0027 ± 0.0034 | 0.0000 [0.0000, 0.0050] |
| tail | depth_only | reject_unresolved_fallback_attempts | 0.0092 ± 0.0100 | 0.0050 [0.0000, 0.0163] |
| tail | no_delegation | captured | 0.0248 ± 0.1107 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | x_A_count | 0.7475 ± 0.1303 | 0.7737 [0.7599, 0.7913] |
| tail | no_delegation | v_A_share | 0.7490 ± 0.1001 | 0.7832 [0.7488, 0.7913] |
| tail | no_delegation | v_C_share | 0.1491 ± 0.1147 | 0.1170 [0.1031, 0.1484] |
| tail | no_delegation | V_tot_share | 0.8980 ± 0.0372 | 0.9005 [0.8941, 0.9104] |
| tail | no_delegation | stuck_share | 0.1020 ± 0.0372 | 0.0995 [0.0896, 0.1059] |
| tail | no_delegation | nakamoto | 36.9695 ± 16.3929 | 37.5225 [26.1600, 48.0600] |
| tail | no_delegation | gini_all | 0.6249 ± 0.0636 | 0.6148 [0.5866, 0.6490] |
| tail | no_delegation | shannon_entropy_norm | 0.8161 ± 0.0825 | 0.8325 [0.7959, 0.8646] |
| tail | no_delegation | d_total_vote_share | 0.1020 ± 0.0372 | 0.0995 [0.0896, 0.1059] |
| tail | no_delegation | d_to_a_count | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_to_c_count | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_first_choice_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_first_choice_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | stuck_nonpart_share | 0.1020 ± 0.0372 | 0.0995 [0.0896, 0.1059] |
| tail | no_delegation | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | captured | 0.4930 ± 0.5001 | 0.4325 [0.0000, 1.0000] |
| tail | quadratic | x_A_count | 0.1885 ± 0.1579 | 0.1980 [0.0267, 0.3280] |
| tail | quadratic | v_A_share | 0.3182 ± 0.2834 | 0.3449 [0.0289, 0.5873] |
| tail | quadratic | v_C_share | 0.5877 ± 0.3699 | 0.5267 [0.2428, 0.9686] |
| tail | quadratic | V_tot_share | 0.9059 ± 0.0897 | 0.9090 [0.8245, 0.9971] |
| tail | quadratic | stuck_share | 0.0941 ± 0.0897 | 0.0910 [0.0029, 0.1755] |
| tail | quadratic | nakamoto | 91.0823 ± 57.0549 | 80.1150 [37.5287, 149.6750] |
| tail | quadratic | gini_all | 0.5284 ± 0.2414 | 0.5716 [0.2790, 0.7515] |
| tail | quadratic | shannon_entropy_norm | 0.8793 ± 0.0879 | 0.8733 [0.8008, 0.9713] |
| tail | quadratic | d_total_vote_share | 0.2999 ± 0.2614 | 0.3409 [0.0258, 0.5418] |
| tail | quadratic | d_to_a_count | 66.4185 ± 64.8151 | 75.0650 [0.2750, 122.2638] |
| tail | quadratic | d_to_c_count | 37.8242 ± 25.2739 | 37.5525 [11.1062, 60.0425] |
| tail | quadratic | d_to_a_share | 0.1310 ± 0.1277 | 0.1477 [0.0006, 0.2423] |
| tail | quadratic | d_to_c_share | 0.0748 ± 0.0498 | 0.0727 [0.0226, 0.1189] |
| tail | quadratic | d_first_choice_a_share | 0.1310 ± 0.1277 | 0.1477 [0.0006, 0.2423] |
| tail | quadratic | d_first_choice_c_share | 0.0748 ± 0.0498 | 0.0727 [0.0226, 0.1189] |
| tail | quadratic | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | stuck_nonpart_share | 0.0298 ± 0.0260 | 0.0337 [0.0026, 0.0539] |
| tail | quadratic | stuck_cycle_share | 0.0643 ± 0.0639 | 0.0573 [0.0002, 0.1202] |
| tail | quadratic | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |

### Paired tests (selected decision metrics)

| Window | Comparison | Metric | Mean Δ | p Holm |
| --- | --- | --- | ---: | ---: |
| round0 | no_delegation vs baseline | captured | +0.0000 | 1 |
| round0 | no_delegation vs baseline | x_A_count | +0.0000 | 1 |
| round0 | no_delegation vs baseline | v_C_share | -0.0410 | 4.959e-05 |
| round0 | no_delegation vs baseline | stuck_share | +0.1672 | 4.959e-05 |
| round0 | no_delegation vs baseline | d_rerouted_to_c_share | +0.0000 | 1 |
| round0 | cap_only vs baseline | captured | +0.0000 | 1 |
| round0 | cap_only vs baseline | x_A_count | +0.0000 | 1 |
| round0 | cap_only vs baseline | v_C_share | -0.0170 | 1 |
| round0 | cap_only vs baseline | stuck_share | +0.0047 | 0.537 |
| round0 | cap_only vs baseline | d_rerouted_to_c_share | +0.0011 | 0.3438 |
| round0 | depth_only vs baseline | captured | +0.0000 | 1 |
| round0 | depth_only vs baseline | x_A_count | +0.0000 | 1 |
| round0 | depth_only vs baseline | v_C_share | -0.0185 | 1 |
| round0 | depth_only vs baseline | stuck_share | -0.0115 | 0.0001831 |
| round0 | depth_only vs baseline | d_rerouted_to_c_share | +0.0003 | 0.5312 |
| round0 | cap_depth vs baseline | captured | +0.0000 | 1 |
| round0 | cap_depth vs baseline | x_A_count | +0.0000 | 1 |
| round0 | cap_depth vs baseline | v_C_share | -0.0185 | 1 |
| round0 | cap_depth vs baseline | stuck_share | +0.0047 | 0.4833 |
| round0 | cap_depth vs baseline | d_rerouted_to_c_share | +0.0004 | 0.3125 |
| round0 | cap_only vs depth_only | captured | +0.0000 | 1 |
| round0 | cap_only vs depth_only | x_A_count | +0.0000 | 1 |
| round0 | cap_only vs depth_only | v_C_share | +0.0015 | 1 |
| round0 | cap_only vs depth_only | stuck_share | +0.0162 | 1 |
| round0 | cap_only vs depth_only | d_rerouted_to_c_share | +0.0007 | 1 |
| round0 | quadratic vs baseline | captured | +0.0000 | 1 |
| round0 | quadratic vs baseline | x_A_count | +0.0000 | 1 |
| round0 | quadratic vs baseline | v_C_share | -0.0052 | 1 |
| round0 | quadratic vs baseline | stuck_share | -0.0018 | 1 |
| round0 | quadratic vs baseline | d_rerouted_to_c_share | +0.0000 | 1 |
| early | no_delegation vs baseline | captured | -0.0010 | 1 |
| early | no_delegation vs baseline | x_A_count | +0.1208 | 4.959e-05 |
| early | no_delegation vs baseline | v_C_share | -0.0281 | 0.1923 |
| early | no_delegation vs baseline | stuck_share | +0.0855 | 0.0001526 |
| early | no_delegation vs baseline | d_rerouted_to_c_share | +0.0000 | 1 |
| early | cap_only vs baseline | captured | -0.0010 | 1 |
| early | cap_only vs baseline | x_A_count | -0.0117 | 0.9861 |
| early | cap_only vs baseline | v_C_share | -0.0095 | 1 |
| early | cap_only vs baseline | stuck_share | -0.0176 | 0.9558 |
| early | cap_only vs baseline | d_rerouted_to_c_share | +0.0042 | 4.959e-05 |
| early | depth_only vs baseline | captured | +0.0030 | 1 |
| early | depth_only vs baseline | x_A_count | -0.0147 | 1 |
| early | depth_only vs baseline | v_C_share | +0.0078 | 1 |
| early | depth_only vs baseline | stuck_share | -0.0406 | 4.959e-05 |
| early | depth_only vs baseline | d_rerouted_to_c_share | +0.0092 | 4.959e-05 |
| early | cap_depth vs baseline | captured | +0.0070 | 1 |
| early | cap_depth vs baseline | x_A_count | -0.0078 | 1 |
| early | cap_depth vs baseline | v_C_share | +0.0014 | 1 |
| early | cap_depth vs baseline | stuck_share | -0.0175 | 0.3593 |
| early | cap_depth vs baseline | d_rerouted_to_c_share | +0.0065 | 4.959e-05 |
| early | cap_only vs depth_only | captured | -0.0040 | 1 |
| early | cap_only vs depth_only | x_A_count | +0.0030 | 1 |
| early | cap_only vs depth_only | v_C_share | -0.0173 | 0.1459 |
| early | cap_only vs depth_only | stuck_share | +0.0230 | 0.6798 |
| early | cap_only vs depth_only | d_rerouted_to_c_share | -0.0051 | 0.006271 |
| early | quadratic vs baseline | captured | -0.0010 | 1 |
| early | quadratic vs baseline | x_A_count | -0.0055 | 1 |
| early | quadratic vs baseline | v_C_share | +0.0161 | 1 |
| early | quadratic vs baseline | stuck_share | -0.0127 | 1 |
| early | quadratic vs baseline | d_rerouted_to_c_share | +0.0000 | 1 |
| tail | no_delegation vs baseline | captured | -0.9230 | 0.0003213 |
| tail | no_delegation vs baseline | x_A_count | +0.7087 | 4.959e-05 |
| tail | no_delegation vs baseline | v_C_share | -0.7829 | 6.485e-05 |
| tail | no_delegation vs baseline | stuck_share | +0.0845 | 0.008198 |
| tail | no_delegation vs baseline | d_rerouted_to_c_share | +0.0000 | 1 |
| tail | cap_only vs baseline | captured | +0.0300 | 1 |
| tail | cap_only vs baseline | x_A_count | -0.0104 | 1 |
| tail | cap_only vs baseline | v_C_share | +0.0264 | 1 |
| tail | cap_only vs baseline | stuck_share | -0.0139 | 1 |
| tail | cap_only vs baseline | d_rerouted_to_c_share | +0.0003 | 4.959e-05 |
| tail | depth_only vs baseline | captured | +0.0522 | 1 |
| tail | depth_only vs baseline | x_A_count | -0.0127 | 1 |
| tail | depth_only vs baseline | v_C_share | +0.0378 | 1 |
| tail | depth_only vs baseline | stuck_share | -0.0150 | 1 |
| tail | depth_only vs baseline | d_rerouted_to_c_share | +0.0001 | 4.959e-05 |
| tail | cap_depth vs baseline | captured | +0.0508 | 1 |
| tail | cap_depth vs baseline | x_A_count | -0.0124 | 0.6884 |
| tail | cap_depth vs baseline | v_C_share | +0.0354 | 1 |
| tail | cap_depth vs baseline | stuck_share | -0.0135 | 1 |
| tail | cap_depth vs baseline | d_rerouted_to_c_share | +0.0002 | 4.959e-05 |
| tail | cap_only vs depth_only | captured | -0.0222 | 1 |
| tail | cap_only vs depth_only | x_A_count | +0.0023 | 1 |
| tail | cap_only vs depth_only | v_C_share | -0.0114 | 1 |
| tail | cap_only vs depth_only | stuck_share | +0.0012 | 1 |
| tail | cap_only vs depth_only | d_rerouted_to_c_share | +0.0002 | 1 |
| tail | quadratic vs baseline | captured | -0.4548 | 0.0249 |
| tail | quadratic vs baseline | x_A_count | +0.1496 | 0.0003471 |
| tail | quadratic vs baseline | v_C_share | -0.3444 | 0.003338 |
| tail | quadratic vs baseline | stuck_share | +0.0766 | 0.04068 |
| tail | quadratic vs baseline | d_rerouted_to_c_share | +0.0000 | 1 |

## apathy_high

### Scenario summaries

| Window | Rule | Metric | Mean ± SD | Median [Q25, Q75] |
| --- | --- | --- | ---: | ---: |
| early | baseline | captured | 0.6170 ± 0.4250 | 0.8200 [0.1000, 1.0000] |
| early | baseline | x_A_count | 0.1916 ± 0.0676 | 0.1773 [0.1319, 0.2473] |
| early | baseline | v_A_share | 0.2938 ± 0.1526 | 0.2469 [0.1559, 0.4475] |
| early | baseline | v_C_share | 0.5731 ± 0.2258 | 0.6223 [0.3144, 0.7823] |
| early | baseline | V_tot_share | 0.8669 ± 0.0843 | 0.8867 [0.7876, 0.9423] |
| early | baseline | stuck_share | 0.1331 ± 0.0843 | 0.1133 [0.0577, 0.2124] |
| early | baseline | nakamoto | 21.0800 ± 9.9143 | 19.9400 [14.0600, 27.0900] |
| early | baseline | gini_all | 0.7795 ± 0.0706 | 0.7945 [0.7178, 0.8369] |
| early | baseline | shannon_entropy_norm | 0.7339 ± 0.0759 | 0.7384 [0.6966, 0.7917] |
| early | baseline | d_total_vote_share | 0.3896 ± 0.1578 | 0.3676 [0.2412, 0.5426] |
| early | baseline | d_to_a_count | 59.3660 ± 38.5827 | 47.5400 [23.8400, 104.2050] |
| early | baseline | d_to_c_count | 80.3460 ± 7.2130 | 78.1500 [76.2750, 84.6250] |
| early | baseline | d_to_a_share | 0.1084 ± 0.0762 | 0.0720 [0.0401, 0.1951] |
| early | baseline | d_to_c_share | 0.1481 ± 0.0253 | 0.1430 [0.1372, 0.1522] |
| early | baseline | d_first_choice_a_share | 0.1084 ± 0.0762 | 0.0720 [0.0401, 0.1951] |
| early | baseline | d_first_choice_c_share | 0.1481 ± 0.0253 | 0.1430 [0.1372, 0.1522] |
| early | baseline | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | stuck_nonpart_share | 0.0365 ± 0.0151 | 0.0343 [0.0238, 0.0512] |
| early | baseline | stuck_cycle_share | 0.0966 ± 0.0705 | 0.0801 [0.0331, 0.1586] |
| early | baseline | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | baseline | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | cap_depth | captured | 0.7280 ± 0.3949 | 0.9600 [0.5800, 1.0000] |
| early | cap_depth | x_A_count | 0.1690 ± 0.0580 | 0.1367 [0.1266, 0.2057] |
| early | cap_depth | v_A_share | 0.2789 ± 0.1659 | 0.1986 [0.1645, 0.3734] |
| early | cap_depth | v_C_share | 0.6701 ± 0.1987 | 0.7625 [0.5677, 0.8058] |
| early | cap_depth | V_tot_share | 0.9490 ± 0.0422 | 0.9590 [0.9427, 0.9753] |
| early | cap_depth | stuck_share | 0.0510 ± 0.0422 | 0.0410 [0.0247, 0.0573] |
| early | cap_depth | nakamoto | 23.0500 ± 9.6844 | 20.8400 [18.2550, 30.1900] |
| early | cap_depth | gini_all | 0.7670 ± 0.0697 | 0.7472 [0.7101, 0.8351] |
| early | cap_depth | shannon_entropy_norm | 0.7484 ± 0.0742 | 0.7574 [0.7265, 0.7943] |
| early | cap_depth | d_total_vote_share | 0.3362 ± 0.1541 | 0.2670 [0.2199, 0.4604] |
| early | cap_depth | d_to_a_count | 64.4180 ± 54.2768 | 33.7600 [26.5150, 92.5100] |
| early | cap_depth | d_to_c_count | 95.6630 ± 15.9555 | 94.2200 [82.1400, 104.3650] |
| early | cap_depth | d_to_a_share | 0.1157 ± 0.1001 | 0.0605 [0.0427, 0.1684] |
| early | cap_depth | d_to_c_share | 0.1695 ± 0.0464 | 0.1672 [0.1376, 0.1978] |
| early | cap_depth | d_first_choice_a_share | 0.0809 ± 0.0640 | 0.0432 [0.0334, 0.1154] |
| early | cap_depth | d_first_choice_c_share | 0.1334 ± 0.0296 | 0.1377 [0.1180, 0.1495] |
| early | cap_depth | d_rerouted_to_a_share | 0.0348 ± 0.0370 | 0.0167 [0.0093, 0.0484] |
| early | cap_depth | d_rerouted_to_c_share | 0.0361 ± 0.0235 | 0.0254 [0.0187, 0.0494] |
| early | cap_depth | stuck_nonpart_share | 0.0328 ± 0.0146 | 0.0258 [0.0226, 0.0457] |
| early | cap_depth | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | cap_depth | stuck_exhausted_share | 0.0182 ± 0.0333 | 0.0014 [0.0003, 0.0184] |
| early | cap_depth | reject_cap_attempts | 2.2450 ± 4.9145 | 0.8700 [0.1050, 1.9500] |
| early | cap_depth | reject_cap_on_a | 1.2500 ± 3.6947 | 0.0700 [0.0000, 0.9450] |
| early | cap_depth | reject_cap_on_c | 0.9950 ± 1.5110 | 0.4400 [0.0450, 1.0550] |
| early | cap_depth | reject_depth_attempts | 23.9470 ± 20.5263 | 13.9700 [9.9650, 39.8850] |
| early | cap_depth | reject_unresolved_fallback_attempts | 15.7000 ± 16.8619 | 7.5600 [4.7600, 22.4700] |
| early | cap_only | captured | 0.7390 ± 0.3574 | 0.9500 [0.5200, 1.0000] |
| early | cap_only | x_A_count | 0.1684 ± 0.0555 | 0.1426 [0.1311, 0.1957] |
| early | cap_only | v_A_share | 0.2772 ± 0.1519 | 0.1933 [0.1600, 0.3739] |
| early | cap_only | v_C_share | 0.6497 ± 0.1984 | 0.7446 [0.5283, 0.7949] |
| early | cap_only | V_tot_share | 0.9269 ± 0.0910 | 0.9525 [0.9118, 0.9760] |
| early | cap_only | stuck_share | 0.0731 ± 0.0910 | 0.0475 [0.0240, 0.0882] |
| early | cap_only | nakamoto | 23.0100 ± 8.9587 | 23.8500 [16.2600, 28.6600] |
| early | cap_only | gini_all | 0.7662 ± 0.0717 | 0.7357 [0.7077, 0.8341] |
| early | cap_only | shannon_entropy_norm | 0.7522 ± 0.0585 | 0.7710 [0.7229, 0.7982] |
| early | cap_only | d_total_vote_share | 0.3611 ± 0.1558 | 0.2895 [0.2238, 0.5216] |
| early | cap_only | d_to_a_count | 63.9710 ± 50.0318 | 36.6900 [27.0250, 97.0150] |
| early | cap_only | d_to_c_count | 98.0490 ± 19.7217 | 93.8900 [82.8450, 107.5500] |
| early | cap_only | d_to_a_share | 0.1115 ± 0.0862 | 0.0656 [0.0432, 0.1641] |
| early | cap_only | d_to_c_share | 0.1766 ± 0.0552 | 0.1594 [0.1403, 0.2098] |
| early | cap_only | d_first_choice_a_share | 0.0901 ± 0.0652 | 0.0571 [0.0395, 0.1331] |
| early | cap_only | d_first_choice_c_share | 0.1518 ± 0.0437 | 0.1448 [0.1222, 0.1874] |
| early | cap_only | d_rerouted_to_a_share | 0.0214 ± 0.0216 | 0.0102 [0.0050, 0.0354] |
| early | cap_only | d_rerouted_to_c_share | 0.0248 ± 0.0148 | 0.0205 [0.0145, 0.0346] |
| early | cap_only | stuck_nonpart_share | 0.0345 ± 0.0136 | 0.0295 [0.0221, 0.0503] |
| early | cap_only | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | cap_only | stuck_exhausted_share | 0.0386 ± 0.0900 | 0.0005 [0.0000, 0.0393] |
| early | cap_only | reject_cap_attempts | 3.0050 ± 5.8666 | 0.8100 [0.1900, 2.6400] |
| early | cap_only | reject_cap_on_a | 2.0790 ± 4.8615 | 0.2800 [0.0000, 1.7700] |
| early | cap_only | reject_cap_on_c | 0.9260 ± 1.1828 | 0.6000 [0.0900, 0.8900] |
| early | cap_only | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | cap_only | reject_unresolved_fallback_attempts | 12.3020 ± 10.7474 | 6.6200 [3.6950, 21.1050] |
| early | depth_only | captured | 0.7450 ± 0.3691 | 0.9600 [0.5550, 1.0000] |
| early | depth_only | x_A_count | 0.1694 ± 0.0539 | 0.1528 [0.1265, 0.2080] |
| early | depth_only | v_A_share | 0.2874 ± 0.1736 | 0.2089 [0.1635, 0.3757] |
| early | depth_only | v_C_share | 0.6774 ± 0.1886 | 0.7677 [0.5739, 0.8125] |
| early | depth_only | V_tot_share | 0.9648 ± 0.0161 | 0.9720 [0.9520, 0.9767] |
| early | depth_only | stuck_share | 0.0352 ± 0.0161 | 0.0280 [0.0233, 0.0480] |
| early | depth_only | nakamoto | 22.5480 ± 10.1784 | 22.2300 [14.9600, 30.1450] |
| early | depth_only | gini_all | 0.7669 ± 0.0667 | 0.7498 [0.7103, 0.8219] |
| early | depth_only | shannon_entropy_norm | 0.7430 ± 0.0783 | 0.7571 [0.7213, 0.7938] |
| early | depth_only | d_total_vote_share | 0.3399 ± 0.1369 | 0.2994 [0.2327, 0.4600] |
| early | depth_only | d_to_a_count | 60.9490 ± 49.2884 | 36.5800 [26.9850, 77.8550] |
| early | depth_only | d_to_c_count | 95.3280 ± 17.2609 | 90.9000 [81.1200, 108.8550] |
| early | depth_only | d_to_a_share | 0.1206 ± 0.1096 | 0.0677 [0.0468, 0.1726] |
| early | depth_only | d_to_c_share | 0.1840 ± 0.0361 | 0.1922 [0.1625, 0.2030] |
| early | depth_only | d_first_choice_a_share | 0.0855 ± 0.0670 | 0.0519 [0.0382, 0.1286] |
| early | depth_only | d_first_choice_c_share | 0.1476 ± 0.0274 | 0.1496 [0.1323, 0.1692] |
| early | depth_only | d_rerouted_to_a_share | 0.0351 ± 0.0443 | 0.0171 [0.0086, 0.0434] |
| early | depth_only | d_rerouted_to_c_share | 0.0364 ± 0.0170 | 0.0331 [0.0210, 0.0543] |
| early | depth_only | stuck_nonpart_share | 0.0340 ± 0.0147 | 0.0267 [0.0232, 0.0474] |
| early | depth_only | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | depth_only | stuck_exhausted_share | 0.0012 ± 0.0020 | 0.0003 [0.0001, 0.0012] |
| early | depth_only | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | depth_only | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | depth_only | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | depth_only | reject_depth_attempts | 22.6420 ± 18.7460 | 12.0300 [10.2100, 30.6000] |
| early | depth_only | reject_unresolved_fallback_attempts | 14.1410 ± 16.1484 | 6.5300 [4.4150, 17.8700] |
| early | no_delegation | captured | 0.5140 ± 0.4932 | 0.6700 [0.0000, 1.0000] |
| early | no_delegation | x_A_count | 0.2527 ± 0.1112 | 0.2494 [0.1477, 0.3587] |
| early | no_delegation | v_A_share | 0.2560 ± 0.1192 | 0.2573 [0.1352, 0.3545] |
| early | no_delegation | v_C_share | 0.4023 ± 0.2430 | 0.3681 [0.1753, 0.6264] |
| early | no_delegation | V_tot_share | 0.6583 ± 0.1354 | 0.6531 [0.5242, 0.8006] |
| early | no_delegation | stuck_share | 0.3417 ± 0.1354 | 0.3469 [0.1994, 0.4758] |
| early | no_delegation | nakamoto | 28.1270 ± 12.9253 | 27.4900 [18.3600, 37.6200] |
| early | no_delegation | gini_all | 0.7242 ± 0.0634 | 0.7205 [0.6783, 0.7720] |
| early | no_delegation | shannon_entropy_norm | 0.7650 ± 0.0714 | 0.7828 [0.7297, 0.8141] |
| early | no_delegation | d_total_vote_share | 0.3417 ± 0.1354 | 0.3469 [0.1994, 0.4758] |
| early | no_delegation | d_to_a_count | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_to_c_count | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_first_choice_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_first_choice_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | stuck_nonpart_share | 0.3417 ± 0.1354 | 0.3469 [0.1994, 0.4758] |
| early | no_delegation | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | no_delegation | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | captured | 0.6080 ± 0.4557 | 0.9200 [0.0350, 0.9800] |
| early | quadratic | x_A_count | 0.1963 ± 0.0794 | 0.1574 [0.1280, 0.2680] |
| early | quadratic | v_A_share | 0.3156 ± 0.1646 | 0.2195 [0.1750, 0.4836] |
| early | quadratic | v_C_share | 0.5893 ± 0.2164 | 0.7138 [0.3345, 0.7742] |
| early | quadratic | V_tot_share | 0.9050 ± 0.0556 | 0.9360 [0.8632, 0.9497] |
| early | quadratic | stuck_share | 0.0950 ± 0.0556 | 0.0640 [0.0503, 0.1368] |
| early | quadratic | nakamoto | 70.9730 ± 28.9554 | 86.5000 [39.3500, 94.8350] |
| early | quadratic | gini_all | 0.6043 ± 0.1279 | 0.5369 [0.4994, 0.7375] |
| early | quadratic | shannon_entropy_norm | 0.8629 ± 0.0563 | 0.8945 [0.8063, 0.9078] |
| early | quadratic | d_total_vote_share | 0.3659 ± 0.1418 | 0.2879 [0.2510, 0.5015] |
| early | quadratic | d_to_a_count | 59.1940 ± 43.1556 | 33.1500 [22.3550, 109.3150] |
| early | quadratic | d_to_c_count | 79.0110 ± 7.5553 | 78.9700 [74.7900, 84.3550] |
| early | quadratic | d_to_a_share | 0.1162 ± 0.0848 | 0.0635 [0.0446, 0.2152] |
| early | quadratic | d_to_c_share | 0.1546 ± 0.0166 | 0.1553 [0.1433, 0.1605] |
| early | quadratic | d_first_choice_a_share | 0.1162 ± 0.0848 | 0.0635 [0.0446, 0.2152] |
| early | quadratic | d_first_choice_c_share | 0.1546 ± 0.0166 | 0.1553 [0.1433, 0.1605] |
| early | quadratic | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | stuck_nonpart_share | 0.0366 ± 0.0141 | 0.0291 [0.0251, 0.0497] |
| early | quadratic | stuck_cycle_share | 0.0584 ± 0.0418 | 0.0339 [0.0257, 0.0876] |
| early | quadratic | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| early | quadratic | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | captured | 0.5500 ± 0.5104 | 1.0000 [0.0000, 1.0000] |
| round0 | baseline | x_A_count | 0.2500 ± 0.0000 | 0.2500 [0.2500, 0.2500] |
| round0 | baseline | v_A_share | 0.4177 ± 0.1044 | 0.4108 [0.3697, 0.4805] |
| round0 | baseline | v_C_share | 0.3999 ± 0.1252 | 0.4032 [0.2992, 0.4769] |
| round0 | baseline | V_tot_share | 0.8176 ± 0.0682 | 0.8200 [0.8009, 0.8598] |
| round0 | baseline | stuck_share | 0.1824 ± 0.0682 | 0.1800 [0.1402, 0.1991] |
| round0 | baseline | nakamoto | 14.3000 ± 5.4589 | 14.5000 [10.7500, 18.2500] |
| round0 | baseline | gini_all | 0.8548 ± 0.0255 | 0.8497 [0.8389, 0.8667] |
| round0 | baseline | shannon_entropy_norm | 0.6821 ± 0.0749 | 0.7046 [0.6684, 0.7230] |
| round0 | baseline | d_total_vote_share | 0.5436 ± 0.0883 | 0.5332 [0.4999, 0.5810] |
| round0 | baseline | d_to_a_count | 98.1000 ± 27.1873 | 98.0000 [81.7500, 116.7500] |
| round0 | baseline | d_to_c_count | 100.5500 ± 21.5979 | 99.5000 [84.7500, 116.5000] |
| round0 | baseline | d_to_a_share | 0.1730 ± 0.0776 | 0.1561 [0.1278, 0.2075] |
| round0 | baseline | d_to_c_share | 0.1883 ± 0.1098 | 0.1626 [0.1398, 0.1961] |
| round0 | baseline | d_first_choice_a_share | 0.1730 ± 0.0776 | 0.1561 [0.1278, 0.2075] |
| round0 | baseline | d_first_choice_c_share | 0.1883 ± 0.1098 | 0.1626 [0.1398, 0.1961] |
| round0 | baseline | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | stuck_nonpart_share | 0.0490 ± 0.0180 | 0.0449 [0.0360, 0.0584] |
| round0 | baseline | stuck_cycle_share | 0.1334 ± 0.0769 | 0.1194 [0.0863, 0.1504] |
| round0 | baseline | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | baseline | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_depth | captured | 0.4500 ± 0.5104 | 0.0000 [0.0000, 1.0000] |
| round0 | cap_depth | x_A_count | 0.2500 ± 0.0000 | 0.2500 [0.2500, 0.2500] |
| round0 | cap_depth | v_A_share | 0.4612 ± 0.0890 | 0.4368 [0.4070, 0.5379] |
| round0 | cap_depth | v_C_share | 0.4291 ± 0.1098 | 0.4234 [0.3658, 0.5211] |
| round0 | cap_depth | V_tot_share | 0.8903 ± 0.1226 | 0.9442 [0.8585, 0.9559] |
| round0 | cap_depth | stuck_share | 0.1097 ± 0.1226 | 0.0558 [0.0441, 0.1415] |
| round0 | cap_depth | nakamoto | 16.9000 ± 3.9457 | 16.0000 [13.7500, 20.0000] |
| round0 | cap_depth | gini_all | 0.8488 ± 0.0143 | 0.8517 [0.8388, 0.8596] |
| round0 | cap_depth | shannon_entropy_norm | 0.7127 ± 0.0237 | 0.7088 [0.6958, 0.7300] |
| round0 | cap_depth | d_total_vote_share | 0.5436 ± 0.0883 | 0.5332 [0.4999, 0.5810] |
| round0 | cap_depth | d_to_a_count | 123.5000 ± 18.0948 | 123.0000 [113.7500, 136.7500] |
| round0 | cap_depth | d_to_c_count | 123.1500 ± 17.4606 | 125.5000 [113.5000, 133.7500] |
| round0 | cap_depth | d_to_a_share | 0.2164 ± 0.0544 | 0.2205 [0.1736, 0.2535] |
| round0 | cap_depth | d_to_c_share | 0.2175 ± 0.0504 | 0.2276 [0.1847, 0.2523] |
| round0 | cap_depth | d_first_choice_a_share | 0.1530 ± 0.0481 | 0.1629 [0.1061, 0.1848] |
| round0 | cap_depth | d_first_choice_c_share | 0.1641 ± 0.0463 | 0.1668 [0.1298, 0.1921] |
| round0 | cap_depth | d_rerouted_to_a_share | 0.0634 ± 0.0277 | 0.0628 [0.0419, 0.0761] |
| round0 | cap_depth | d_rerouted_to_c_share | 0.0534 ± 0.0238 | 0.0495 [0.0426, 0.0593] |
| round0 | cap_depth | stuck_nonpart_share | 0.0490 ± 0.0180 | 0.0449 [0.0360, 0.0584] |
| round0 | cap_depth | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_depth | stuck_exhausted_share | 0.0607 ± 0.1222 | 0.0003 [0.0000, 0.0997] |
| round0 | cap_depth | reject_cap_attempts | 4.6000 ± 7.8163 | 1.5000 [0.0000, 4.2500] |
| round0 | cap_depth | reject_cap_on_a | 3.0500 ± 6.4111 | 0.0000 [0.0000, 2.2500] |
| round0 | cap_depth | reject_cap_on_c | 1.5500 ± 2.3725 | 0.5000 [0.0000, 2.0000] |
| round0 | cap_depth | reject_depth_attempts | 42.4500 ± 9.5448 | 40.0000 [37.7500, 46.0000] |
| round0 | cap_depth | reject_unresolved_fallback_attempts | 22.2000 ± 7.8512 | 19.0000 [17.5000, 26.0000] |
| round0 | cap_only | captured | 0.4500 ± 0.5104 | 0.0000 [0.0000, 1.0000] |
| round0 | cap_only | x_A_count | 0.2500 ± 0.0000 | 0.2500 [0.2500, 0.2500] |
| round0 | cap_only | v_A_share | 0.4546 ± 0.0932 | 0.4307 [0.3925, 0.5280] |
| round0 | cap_only | v_C_share | 0.4362 ± 0.1136 | 0.4343 [0.3361, 0.5395] |
| round0 | cap_only | V_tot_share | 0.8909 ± 0.1224 | 0.9444 [0.8608, 0.9559] |
| round0 | cap_only | stuck_share | 0.1091 ± 0.1224 | 0.0556 [0.0441, 0.1392] |
| round0 | cap_only | nakamoto | 14.4500 ± 3.5165 | 13.5000 [12.0000, 18.0000] |
| round0 | cap_only | gini_all | 0.8576 ± 0.0143 | 0.8617 [0.8464, 0.8677] |
| round0 | cap_only | shannon_entropy_norm | 0.6990 ± 0.0261 | 0.6947 [0.6829, 0.7189] |
| round0 | cap_only | d_total_vote_share | 0.5436 ± 0.0883 | 0.5332 [0.4999, 0.5810] |
| round0 | cap_only | d_to_a_count | 118.7500 ± 22.4309 | 117.5000 [98.7500, 128.7500] |
| round0 | cap_only | d_to_c_count | 128.4000 ± 21.3625 | 134.0000 [115.7500, 145.5000] |
| round0 | cap_only | d_to_a_share | 0.2099 ± 0.0590 | 0.2047 [0.1732, 0.2369] |
| round0 | cap_only | d_to_c_share | 0.2246 ± 0.0633 | 0.2303 [0.1961, 0.2654] |
| round0 | cap_only | d_first_choice_a_share | 0.1774 ± 0.0612 | 0.1745 [0.1389, 0.2104] |
| round0 | cap_only | d_first_choice_c_share | 0.1931 ± 0.0568 | 0.2004 [0.1522, 0.2222] |
| round0 | cap_only | d_rerouted_to_a_share | 0.0324 ± 0.0185 | 0.0276 [0.0197, 0.0401] |
| round0 | cap_only | d_rerouted_to_c_share | 0.0315 ± 0.0187 | 0.0284 [0.0169, 0.0424] |
| round0 | cap_only | stuck_nonpart_share | 0.0490 ± 0.0180 | 0.0449 [0.0360, 0.0584] |
| round0 | cap_only | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_only | stuck_exhausted_share | 0.0602 ± 0.1220 | 0.0000 [0.0000, 0.0984] |
| round0 | cap_only | reject_cap_attempts | 5.2000 ± 8.7696 | 1.5000 [0.0000, 4.5000] |
| round0 | cap_only | reject_cap_on_a | 3.3500 ± 6.9833 | 0.0000 [0.0000, 2.2500] |
| round0 | cap_only | reject_cap_on_c | 1.8500 ± 2.5603 | 1.0000 [0.0000, 2.0000] |
| round0 | cap_only | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | cap_only | reject_unresolved_fallback_attempts | 16.9500 ± 7.5077 | 17.0000 [10.7500, 22.2500] |
| round0 | depth_only | captured | 0.4500 ± 0.5104 | 0.0000 [0.0000, 1.0000] |
| round0 | depth_only | x_A_count | 0.2500 ± 0.0000 | 0.2500 [0.2500, 0.2500] |
| round0 | depth_only | v_A_share | 0.4956 ± 0.1134 | 0.5113 [0.4093, 0.5789] |
| round0 | depth_only | v_C_share | 0.4551 ± 0.1067 | 0.4434 [0.3790, 0.5324] |
| round0 | depth_only | V_tot_share | 0.9507 ± 0.0179 | 0.9545 [0.9416, 0.9626] |
| round0 | depth_only | stuck_share | 0.0493 ± 0.0179 | 0.0455 [0.0374, 0.0584] |
| round0 | depth_only | nakamoto | 14.4500 ± 5.9866 | 14.0000 [11.2500, 19.2500] |
| round0 | depth_only | gini_all | 0.8585 ± 0.0256 | 0.8570 [0.8423, 0.8693] |
| round0 | depth_only | shannon_entropy_norm | 0.6819 ± 0.0703 | 0.6983 [0.6503, 0.7247] |
| round0 | depth_only | d_total_vote_share | 0.5436 ± 0.0883 | 0.5332 [0.4999, 0.5810] |
| round0 | depth_only | d_to_a_count | 124.1000 ± 19.7322 | 119.5000 [112.7500, 139.5000] |
| round0 | depth_only | d_to_c_count | 123.0000 ± 18.9653 | 128.5000 [110.5000, 136.5000] |
| round0 | depth_only | d_to_a_share | 0.2508 ± 0.0933 | 0.2335 [0.1911, 0.3052] |
| round0 | depth_only | d_to_c_share | 0.2435 ± 0.0890 | 0.2348 [0.1923, 0.2528] |
| round0 | depth_only | d_first_choice_a_share | 0.1715 ± 0.0700 | 0.1679 [0.1247, 0.1931] |
| round0 | depth_only | d_first_choice_c_share | 0.1946 ± 0.0967 | 0.1814 [0.1549, 0.2017] |
| round0 | depth_only | d_rerouted_to_a_share | 0.0793 ± 0.0595 | 0.0666 [0.0443, 0.0866] |
| round0 | depth_only | d_rerouted_to_c_share | 0.0489 ± 0.0190 | 0.0483 [0.0420, 0.0557] |
| round0 | depth_only | stuck_nonpart_share | 0.0490 ± 0.0180 | 0.0449 [0.0360, 0.0584] |
| round0 | depth_only | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | depth_only | stuck_exhausted_share | 0.0004 ± 0.0007 | 0.0000 [0.0000, 0.0006] |
| round0 | depth_only | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | depth_only | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | depth_only | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | depth_only | reject_depth_attempts | 41.6000 ± 7.7758 | 40.0000 [37.0000, 46.5000] |
| round0 | depth_only | reject_unresolved_fallback_attempts | 19.3000 ± 7.2410 | 18.0000 [15.7500, 24.2500] |
| round0 | no_delegation | captured | 0.3500 ± 0.4894 | 0.0000 [0.0000, 1.0000] |
| round0 | no_delegation | x_A_count | 0.2500 ± 0.0000 | 0.2500 [0.2500, 0.2500] |
| round0 | no_delegation | v_A_share | 0.2448 ± 0.0564 | 0.2372 [0.2092, 0.2850] |
| round0 | no_delegation | v_C_share | 0.2116 ± 0.0798 | 0.1897 [0.1570, 0.2671] |
| round0 | no_delegation | V_tot_share | 0.4564 ± 0.0883 | 0.4668 [0.4190, 0.5001] |
| round0 | no_delegation | stuck_share | 0.5436 ± 0.0883 | 0.5332 [0.4999, 0.5810] |
| round0 | no_delegation | nakamoto | 19.0000 ± 8.7238 | 19.0000 [13.0000, 25.0000] |
| round0 | no_delegation | gini_all | 0.8115 ± 0.0293 | 0.8148 [0.7885, 0.8276] |
| round0 | no_delegation | shannon_entropy_norm | 0.7149 ± 0.0519 | 0.7275 [0.6921, 0.7454] |
| round0 | no_delegation | d_total_vote_share | 0.5436 ± 0.0883 | 0.5332 [0.4999, 0.5810] |
| round0 | no_delegation | d_to_a_count | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_to_c_count | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_first_choice_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_first_choice_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | stuck_nonpart_share | 0.5436 ± 0.0883 | 0.5332 [0.4999, 0.5810] |
| round0 | no_delegation | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | no_delegation | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | captured | 0.3000 ± 0.4702 | 0.0000 [0.0000, 1.0000] |
| round0 | quadratic | x_A_count | 0.2500 ± 0.0000 | 0.2500 [0.2500, 0.2500] |
| round0 | quadratic | v_A_share | 0.4449 ± 0.0512 | 0.4448 [0.4139, 0.4722] |
| round0 | quadratic | v_C_share | 0.4029 ± 0.0445 | 0.4049 [0.3623, 0.4290] |
| round0 | quadratic | V_tot_share | 0.8477 ± 0.0370 | 0.8573 [0.8395, 0.8705] |
| round0 | quadratic | stuck_share | 0.1523 ± 0.0370 | 0.1427 [0.1295, 0.1605] |
| round0 | quadratic | nakamoto | 36.7000 ± 4.1052 | 37.0000 [33.5000, 39.0000] |
| round0 | quadratic | gini_all | 0.7615 ± 0.0116 | 0.7603 [0.7552, 0.7705] |
| round0 | quadratic | shannon_entropy_norm | 0.8001 ± 0.0118 | 0.8018 [0.7926, 0.8096] |
| round0 | quadratic | d_total_vote_share | 0.5471 ± 0.0168 | 0.5476 [0.5345, 0.5577] |
| round0 | quadratic | d_to_a_count | 97.0000 ± 21.1262 | 98.0000 [86.0000, 108.5000] |
| round0 | quadratic | d_to_c_count | 102.8000 ± 17.7752 | 101.5000 [90.7500, 113.5000] |
| round0 | quadratic | d_to_a_share | 0.1935 ± 0.0453 | 0.1885 [0.1702, 0.2267] |
| round0 | quadratic | d_to_c_share | 0.2014 ± 0.0360 | 0.1994 [0.1764, 0.2262] |
| round0 | quadratic | d_first_choice_a_share | 0.1935 ± 0.0453 | 0.1885 [0.1702, 0.2267] |
| round0 | quadratic | d_first_choice_c_share | 0.2014 ± 0.0360 | 0.1994 [0.1764, 0.2262] |
| round0 | quadratic | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | stuck_nonpart_share | 0.0542 ± 0.0107 | 0.0559 [0.0481, 0.0608] |
| round0 | quadratic | stuck_cycle_share | 0.0981 ± 0.0345 | 0.0845 [0.0792, 0.1121] |
| round0 | quadratic | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| round0 | quadratic | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | captured | 0.9805 ± 0.0872 | 1.0000 [1.0000, 1.0000] |
| tail | baseline | x_A_count | 0.0287 ± 0.0146 | 0.0258 [0.0240, 0.0267] |
| tail | baseline | v_A_share | 0.0358 ± 0.0499 | 0.0240 [0.0214, 0.0258] |
| tail | baseline | v_C_share | 0.9614 ± 0.0503 | 0.9735 [0.9706, 0.9760] |
| tail | baseline | V_tot_share | 0.9972 ± 0.0010 | 0.9974 [0.9970, 0.9978] |
| tail | baseline | stuck_share | 0.0028 ± 0.0010 | 0.0026 [0.0022, 0.0030] |
| tail | baseline | nakamoto | 38.8973 ± 17.9478 | 39.3425 [24.2550, 50.3263] |
| tail | baseline | gini_all | 0.6000 ± 0.0725 | 0.5907 [0.5596, 0.6357] |
| tail | baseline | shannon_entropy_norm | 0.8254 ± 0.0846 | 0.8456 [0.7979, 0.8724] |
| tail | baseline | d_total_vote_share | 0.0238 ± 0.0058 | 0.0219 [0.0200, 0.0251] |
| tail | baseline | d_to_a_count | 0.4768 ± 1.0138 | 0.2400 [0.1875, 0.3137] |
| tail | baseline | d_to_c_count | 11.6428 ± 3.6407 | 10.7450 [10.0388, 12.0463] |
| tail | baseline | d_to_a_share | 0.0008 ± 0.0013 | 0.0005 [0.0003, 0.0006] |
| tail | baseline | d_to_c_share | 0.0203 ± 0.0047 | 0.0194 [0.0170, 0.0214] |
| tail | baseline | d_first_choice_a_share | 0.0008 ± 0.0013 | 0.0005 [0.0003, 0.0006] |
| tail | baseline | d_first_choice_c_share | 0.0203 ± 0.0047 | 0.0194 [0.0170, 0.0214] |
| tail | baseline | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | stuck_nonpart_share | 0.0025 ± 0.0007 | 0.0024 [0.0021, 0.0028] |
| tail | baseline | stuck_cycle_share | 0.0003 ± 0.0006 | 0.0001 [0.0001, 0.0002] |
| tail | baseline | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | baseline | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | cap_depth | captured | 0.9870 ± 0.0581 | 1.0000 [1.0000, 1.0000] |
| tail | cap_depth | x_A_count | 0.0285 ± 0.0109 | 0.0259 [0.0246, 0.0281] |
| tail | cap_depth | v_A_share | 0.0338 ± 0.0345 | 0.0261 [0.0207, 0.0324] |
| tail | cap_depth | v_C_share | 0.9637 ± 0.0346 | 0.9714 [0.9653, 0.9767] |
| tail | cap_depth | V_tot_share | 0.9975 ± 0.0010 | 0.9977 [0.9974, 0.9981] |
| tail | cap_depth | stuck_share | 0.0025 ± 0.0010 | 0.0023 [0.0019, 0.0026] |
| tail | cap_depth | nakamoto | 38.8563 ± 17.7606 | 39.3100 [24.1725, 50.1337] |
| tail | cap_depth | gini_all | 0.6001 ± 0.0710 | 0.5899 [0.5606, 0.6364] |
| tail | cap_depth | shannon_entropy_norm | 0.8256 ± 0.0839 | 0.8453 [0.7982, 0.8714] |
| tail | cap_depth | d_total_vote_share | 0.0228 ± 0.0049 | 0.0226 [0.0192, 0.0257] |
| tail | cap_depth | d_to_a_count | 0.3945 ± 0.7132 | 0.2400 [0.1737, 0.2987] |
| tail | cap_depth | d_to_c_count | 11.5815 ± 2.2494 | 11.4850 [10.6463, 11.7088] |
| tail | cap_depth | d_to_a_share | 0.0007 ± 0.0013 | 0.0004 [0.0003, 0.0005] |
| tail | cap_depth | d_to_c_share | 0.0196 ± 0.0040 | 0.0191 [0.0166, 0.0225] |
| tail | cap_depth | d_first_choice_a_share | 0.0006 ± 0.0011 | 0.0004 [0.0003, 0.0005] |
| tail | cap_depth | d_first_choice_c_share | 0.0193 ± 0.0039 | 0.0189 [0.0164, 0.0219] |
| tail | cap_depth | d_rerouted_to_a_share | 0.0000 ± 0.0002 | 0.0000 [0.0000, 0.0000] |
| tail | cap_depth | d_rerouted_to_c_share | 0.0003 ± 0.0006 | 0.0001 [0.0001, 0.0004] |
| tail | cap_depth | stuck_nonpart_share | 0.0022 ± 0.0004 | 0.0021 [0.0019, 0.0025] |
| tail | cap_depth | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | cap_depth | stuck_exhausted_share | 0.0003 ± 0.0010 | 0.0000 [0.0000, 0.0000] |
| tail | cap_depth | reject_cap_attempts | 0.1200 ± 0.2509 | 0.0000 [0.0000, 0.0763] |
| tail | cap_depth | reject_cap_on_a | 0.0268 ± 0.1196 | 0.0000 [0.0000, 0.0000] |
| tail | cap_depth | reject_cap_on_c | 0.0933 ± 0.1794 | 0.0000 [0.0000, 0.0763] |
| tail | cap_depth | reject_depth_attempts | 0.0212 ± 0.0798 | 0.0050 [0.0000, 0.0050] |
| tail | cap_depth | reject_unresolved_fallback_attempts | 0.0300 ± 0.0873 | 0.0100 [0.0050, 0.0150] |
| tail | cap_only | captured | 0.9982 ± 0.0078 | 1.0000 [1.0000, 1.0000] |
| tail | cap_only | x_A_count | 0.0262 ± 0.0020 | 0.0262 [0.0246, 0.0272] |
| tail | cap_only | v_A_share | 0.0255 ± 0.0074 | 0.0240 [0.0207, 0.0307] |
| tail | cap_only | v_C_share | 0.9686 ± 0.0104 | 0.9719 [0.9636, 0.9760] |
| tail | cap_only | V_tot_share | 0.9941 ± 0.0095 | 0.9974 [0.9968, 0.9977] |
| tail | cap_only | stuck_share | 0.0059 ± 0.0095 | 0.0026 [0.0023, 0.0032] |
| tail | cap_only | nakamoto | 39.1190 ± 17.4434 | 39.4825 [26.2288, 49.6925] |
| tail | cap_only | gini_all | 0.5988 ± 0.0687 | 0.5904 [0.5593, 0.6323] |
| tail | cap_only | shannon_entropy_norm | 0.8270 ± 0.0815 | 0.8459 [0.8030, 0.8705] |
| tail | cap_only | d_total_vote_share | 0.0278 ± 0.0101 | 0.0240 [0.0220, 0.0296] |
| tail | cap_only | d_to_a_count | 0.2200 ± 0.0519 | 0.2050 [0.1837, 0.2475] |
| tail | cap_only | d_to_c_count | 11.3430 ± 0.9770 | 11.5375 [10.9612, 11.9588] |
| tail | cap_only | d_to_a_share | 0.0004 ± 0.0002 | 0.0004 [0.0002, 0.0005] |
| tail | cap_only | d_to_c_share | 0.0215 ± 0.0054 | 0.0203 [0.0185, 0.0251] |
| tail | cap_only | d_first_choice_a_share | 0.0004 ± 0.0002 | 0.0003 [0.0002, 0.0005] |
| tail | cap_only | d_first_choice_c_share | 0.0209 ± 0.0049 | 0.0200 [0.0183, 0.0250] |
| tail | cap_only | d_rerouted_to_a_share | 0.0000 ± 0.0001 | 0.0000 [0.0000, 0.0000] |
| tail | cap_only | d_rerouted_to_c_share | 0.0005 ± 0.0012 | 0.0002 [0.0001, 0.0003] |
| tail | cap_only | stuck_nonpart_share | 0.0027 ± 0.0011 | 0.0025 [0.0021, 0.0028] |
| tail | cap_only | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | cap_only | stuck_exhausted_share | 0.0032 ± 0.0086 | 0.0000 [0.0000, 0.0000] |
| tail | cap_only | reject_cap_attempts | 0.2088 ± 0.3647 | 0.0025 [0.0000, 0.1850] |
| tail | cap_only | reject_cap_on_a | 0.0185 ± 0.0670 | 0.0000 [0.0000, 0.0000] |
| tail | cap_only | reject_cap_on_c | 0.1903 ± 0.3206 | 0.0025 [0.0000, 0.1850] |
| tail | cap_only | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | cap_only | reject_unresolved_fallback_attempts | 0.0143 ± 0.0094 | 0.0100 [0.0100, 0.0163] |
| tail | depth_only | captured | 0.9825 ± 0.0783 | 1.0000 [1.0000, 1.0000] |
| tail | depth_only | x_A_count | 0.0276 ± 0.0078 | 0.0256 [0.0242, 0.0278] |
| tail | depth_only | v_A_share | 0.0363 ± 0.0418 | 0.0264 [0.0218, 0.0313] |
| tail | depth_only | v_C_share | 0.9608 ± 0.0429 | 0.9702 [0.9662, 0.9752] |
| tail | depth_only | V_tot_share | 0.9970 ± 0.0015 | 0.9975 [0.9968, 0.9978] |
| tail | depth_only | stuck_share | 0.0030 ± 0.0015 | 0.0025 [0.0022, 0.0032] |
| tail | depth_only | nakamoto | 38.7872 ± 17.7352 | 39.6125 [24.2638, 49.9087] |
| tail | depth_only | gini_all | 0.6002 ± 0.0707 | 0.5913 [0.5606, 0.6364] |
| tail | depth_only | shannon_entropy_norm | 0.8254 ± 0.0836 | 0.8455 [0.7985, 0.8717] |
| tail | depth_only | d_total_vote_share | 0.0294 ± 0.0151 | 0.0258 [0.0230, 0.0278] |
| tail | depth_only | d_to_a_count | 0.3553 ± 0.5037 | 0.2500 [0.1800, 0.3213] |
| tail | depth_only | d_to_c_count | 11.5668 ± 2.3761 | 11.4675 [10.1925, 11.7063] |
| tail | depth_only | d_to_a_share | 0.0006 ± 0.0006 | 0.0004 [0.0003, 0.0006] |
| tail | depth_only | d_to_c_share | 0.0258 ± 0.0132 | 0.0224 [0.0201, 0.0252] |
| tail | depth_only | d_first_choice_a_share | 0.0006 ± 0.0006 | 0.0004 [0.0003, 0.0006] |
| tail | depth_only | d_first_choice_c_share | 0.0256 ± 0.0131 | 0.0219 [0.0200, 0.0248] |
| tail | depth_only | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | depth_only | d_rerouted_to_c_share | 0.0002 ± 0.0002 | 0.0001 [0.0001, 0.0004] |
| tail | depth_only | stuck_nonpart_share | 0.0030 ± 0.0015 | 0.0025 [0.0022, 0.0032] |
| tail | depth_only | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | depth_only | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | depth_only | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | depth_only | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | depth_only | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | depth_only | reject_depth_attempts | 0.0133 ± 0.0464 | 0.0025 [0.0000, 0.0050] |
| tail | depth_only | reject_unresolved_fallback_attempts | 0.0198 ± 0.0308 | 0.0100 [0.0088, 0.0175] |
| tail | no_delegation | captured | 0.6000 ± 0.5026 | 1.0000 [0.0000, 1.0000] |
| tail | no_delegation | x_A_count | 0.3283 ± 0.3789 | 0.0301 [0.0256, 0.7688] |
| tail | no_delegation | v_A_share | 0.3313 ± 0.3851 | 0.0278 [0.0237, 0.7852] |
| tail | no_delegation | v_C_share | 0.6177 ± 0.4136 | 0.9380 [0.1365, 0.9499] |
| tail | no_delegation | V_tot_share | 0.9490 ± 0.0299 | 0.9641 [0.9209, 0.9731] |
| tail | no_delegation | stuck_share | 0.0510 ± 0.0299 | 0.0359 [0.0269, 0.0791] |
| tail | no_delegation | nakamoto | 37.7545 ± 17.2940 | 38.1275 [22.2538, 51.1163] |
| tail | no_delegation | gini_all | 0.6094 ± 0.0682 | 0.6004 [0.5580, 0.6419] |
| tail | no_delegation | shannon_entropy_norm | 0.8203 ± 0.0821 | 0.8424 [0.7852, 0.8649] |
| tail | no_delegation | d_total_vote_share | 0.0510 ± 0.0299 | 0.0359 [0.0269, 0.0791] |
| tail | no_delegation | d_to_a_count | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_to_c_count | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_first_choice_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_first_choice_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | stuck_nonpart_share | 0.0510 ± 0.0299 | 0.0359 [0.0269, 0.0791] |
| tail | no_delegation | stuck_cycle_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | no_delegation | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | captured | 0.8300 ± 0.3686 | 1.0000 [1.0000, 1.0000] |
| tail | quadratic | x_A_count | 0.0774 ± 0.1109 | 0.0276 [0.0258, 0.0305] |
| tail | quadratic | v_A_share | 0.1217 ± 0.2059 | 0.0281 [0.0258, 0.0321] |
| tail | quadratic | v_C_share | 0.8417 ± 0.2753 | 0.9691 [0.9653, 0.9717] |
| tail | quadratic | V_tot_share | 0.9635 ± 0.0705 | 0.9974 [0.9971, 0.9976] |
| tail | quadratic | stuck_share | 0.0365 ± 0.0705 | 0.0026 [0.0024, 0.0029] |
| tail | quadratic | nakamoto | 130.9335 ± 45.4009 | 152.3375 [138.9237, 155.9887] |
| tail | quadratic | gini_all | 0.3619 ± 0.1903 | 0.2736 [0.2638, 0.3061] |
| tail | quadratic | shannon_entropy_norm | 0.9384 ± 0.0699 | 0.9712 [0.9618, 0.9751] |
| tail | quadratic | d_total_vote_share | 0.1222 ± 0.2048 | 0.0254 [0.0220, 0.0274] |
| tail | quadratic | d_to_a_count | 22.5312 ± 48.5606 | 0.2125 [0.1700, 0.2850] |
| tail | quadratic | d_to_c_count | 20.8950 ± 20.9085 | 11.0700 [10.4962, 11.8362] |
| tail | quadratic | d_to_a_share | 0.0444 ± 0.0956 | 0.0004 [0.0003, 0.0006] |
| tail | quadratic | d_to_c_share | 0.0412 ± 0.0414 | 0.0225 [0.0192, 0.0241] |
| tail | quadratic | d_first_choice_a_share | 0.0444 ± 0.0956 | 0.0004 [0.0003, 0.0006] |
| tail | quadratic | d_first_choice_c_share | 0.0412 ± 0.0414 | 0.0225 [0.0192, 0.0241] |
| tail | quadratic | d_rerouted_to_a_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | d_rerouted_to_c_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | stuck_nonpart_share | 0.0123 ± 0.0207 | 0.0025 [0.0024, 0.0028] |
| tail | quadratic | stuck_cycle_share | 0.0242 ± 0.0499 | 0.0001 [0.0001, 0.0001] |
| tail | quadratic | stuck_exhausted_share | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | reject_cap_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | reject_cap_on_a | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | reject_cap_on_c | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | reject_depth_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |
| tail | quadratic | reject_unresolved_fallback_attempts | 0.0000 ± 0.0000 | 0.0000 [0.0000, 0.0000] |

### Paired tests (selected decision metrics)

| Window | Comparison | Metric | Mean Δ | p Holm |
| --- | --- | --- | ---: | ---: |
| round0 | no_delegation vs baseline | captured | -0.2000 | 1 |
| round0 | no_delegation vs baseline | x_A_count | +0.0000 | 1 |
| round0 | no_delegation vs baseline | v_C_share | -0.1883 | 4.959e-05 |
| round0 | no_delegation vs baseline | stuck_share | +0.3612 | 4.959e-05 |
| round0 | no_delegation vs baseline | d_rerouted_to_c_share | +0.0000 | 1 |
| round0 | cap_only vs baseline | captured | -0.1000 | 1 |
| round0 | cap_only vs baseline | x_A_count | +0.0000 | 1 |
| round0 | cap_only vs baseline | v_C_share | +0.0363 | 0.04611 |
| round0 | cap_only vs baseline | stuck_share | -0.0732 | 0.03773 |
| round0 | cap_only vs baseline | d_rerouted_to_c_share | +0.0315 | 4.959e-05 |
| round0 | depth_only vs baseline | captured | -0.1000 | 1 |
| round0 | depth_only vs baseline | x_A_count | +0.0000 | 1 |
| round0 | depth_only vs baseline | v_C_share | +0.0552 | 0.0005074 |
| round0 | depth_only vs baseline | stuck_share | -0.1330 | 4.959e-05 |
| round0 | depth_only vs baseline | d_rerouted_to_c_share | +0.0489 | 4.959e-05 |
| round0 | cap_depth vs baseline | captured | -0.1000 | 1 |
| round0 | cap_depth vs baseline | x_A_count | +0.0000 | 1 |
| round0 | cap_depth vs baseline | v_C_share | +0.0292 | 0.0183 |
| round0 | cap_depth vs baseline | stuck_share | -0.0727 | 0.03125 |
| round0 | cap_depth vs baseline | d_rerouted_to_c_share | +0.0534 | 4.959e-05 |
| round0 | cap_only vs depth_only | captured | +0.0000 | 1 |
| round0 | cap_only vs depth_only | x_A_count | +0.0000 | 1 |
| round0 | cap_only vs depth_only | v_C_share | -0.0189 | 1 |
| round0 | cap_only vs depth_only | stuck_share | +0.0598 | 0.8203 |
| round0 | cap_only vs depth_only | d_rerouted_to_c_share | -0.0173 | 0.01957 |
| round0 | quadratic vs baseline | captured | -0.2500 | 1 |
| round0 | quadratic vs baseline | x_A_count | +0.0000 | 1 |
| round0 | quadratic vs baseline | v_C_share | +0.0029 | 1 |
| round0 | quadratic vs baseline | stuck_share | -0.0301 | 1 |
| round0 | quadratic vs baseline | d_rerouted_to_c_share | +0.0000 | 1 |
| early | no_delegation vs baseline | captured | -0.1030 | 0.8613 |
| early | no_delegation vs baseline | x_A_count | +0.0612 | 0.005133 |
| early | no_delegation vs baseline | v_C_share | -0.1708 | 0.002003 |
| early | no_delegation vs baseline | stuck_share | +0.2085 | 4.959e-05 |
| early | no_delegation vs baseline | d_rerouted_to_c_share | +0.0000 | 1 |
| early | cap_only vs baseline | captured | +0.1220 | 1 |
| early | cap_only vs baseline | x_A_count | -0.0232 | 1 |
| early | cap_only vs baseline | v_C_share | +0.0767 | 1 |
| early | cap_only vs baseline | stuck_share | -0.0601 | 0.06213 |
| early | cap_only vs baseline | d_rerouted_to_c_share | +0.0248 | 4.959e-05 |
| early | depth_only vs baseline | captured | +0.1280 | 1 |
| early | depth_only vs baseline | x_A_count | -0.0221 | 1 |
| early | depth_only vs baseline | v_C_share | +0.1043 | 0.06754 |
| early | depth_only vs baseline | stuck_share | -0.0979 | 4.959e-05 |
| early | depth_only vs baseline | d_rerouted_to_c_share | +0.0364 | 4.959e-05 |
| early | cap_depth vs baseline | captured | +0.1110 | 1 |
| early | cap_depth vs baseline | x_A_count | -0.0225 | 1 |
| early | cap_depth vs baseline | v_C_share | +0.0970 | 0.8921 |
| early | cap_depth vs baseline | stuck_share | -0.0821 | 0.0001907 |
| early | cap_depth vs baseline | d_rerouted_to_c_share | +0.0361 | 4.959e-05 |
| early | cap_only vs depth_only | captured | -0.0060 | 1 |
| early | cap_only vs depth_only | x_A_count | -0.0010 | 1 |
| early | cap_only vs depth_only | v_C_share | -0.0276 | 1 |
| early | cap_only vs depth_only | stuck_share | +0.0379 | 0.5915 |
| early | cap_only vs depth_only | d_rerouted_to_c_share | -0.0117 | 9.537e-05 |
| early | quadratic vs baseline | captured | -0.0090 | 1 |
| early | quadratic vs baseline | x_A_count | +0.0048 | 1 |
| early | quadratic vs baseline | v_C_share | +0.0163 | 1 |
| early | quadratic vs baseline | stuck_share | -0.0381 | 0.9692 |
| early | quadratic vs baseline | d_rerouted_to_c_share | +0.0000 | 1 |
| tail | no_delegation vs baseline | captured | -0.3805 | 0.1016 |
| tail | no_delegation vs baseline | x_A_count | +0.2997 | 0.3197 |
| tail | no_delegation vs baseline | v_C_share | -0.3437 | 0.002136 |
| tail | no_delegation vs baseline | stuck_share | +0.0482 | 4.959e-05 |
| tail | no_delegation vs baseline | d_rerouted_to_c_share | +0.0000 | 1 |
| tail | cap_only vs baseline | captured | +0.0177 | 1 |
| tail | cap_only vs baseline | x_A_count | -0.0025 | 1 |
| tail | cap_only vs baseline | v_C_share | +0.0072 | 1 |
| tail | cap_only vs baseline | stuck_share | +0.0031 | 1 |
| tail | cap_only vs baseline | d_rerouted_to_c_share | +0.0005 | 4.959e-05 |
| tail | depth_only vs baseline | captured | +0.0020 | 1 |
| tail | depth_only vs baseline | x_A_count | -0.0011 | 1 |
| tail | depth_only vs baseline | v_C_share | -0.0006 | 1 |
| tail | depth_only vs baseline | stuck_share | +0.0002 | 1 |
| tail | depth_only vs baseline | d_rerouted_to_c_share | +0.0002 | 4.959e-05 |
| tail | cap_depth vs baseline | captured | +0.0065 | 1 |
| tail | cap_depth vs baseline | x_A_count | -0.0001 | 1 |
| tail | cap_depth vs baseline | v_C_share | +0.0024 | 1 |
| tail | cap_depth vs baseline | stuck_share | -0.0003 | 1 |
| tail | cap_depth vs baseline | d_rerouted_to_c_share | +0.0003 | 4.959e-05 |
| tail | cap_only vs depth_only | captured | +0.0157 | 1 |
| tail | cap_only vs depth_only | x_A_count | -0.0014 | 1 |
| tail | cap_only vs depth_only | v_C_share | +0.0079 | 1 |
| tail | cap_only vs depth_only | stuck_share | +0.0029 | 1 |
| tail | cap_only vs depth_only | d_rerouted_to_c_share | +0.0003 | 1 |
| tail | quadratic vs baseline | captured | -0.1505 | 1 |
| tail | quadratic vs baseline | x_A_count | +0.0487 | 1 |
| tail | quadratic vs baseline | v_C_share | -0.1196 | 0.4424 |
| tail | quadratic vs baseline | stuck_share | +0.0337 | 1 |
| tail | quadratic vs baseline | d_rerouted_to_c_share | +0.0000 | 1 |
