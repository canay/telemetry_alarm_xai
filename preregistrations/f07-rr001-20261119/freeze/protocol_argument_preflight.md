| # | Value | FINAL (line) | FINAL code constant | Planned flag | Other source | Equal |
|---|---|---|---|---|---|---|
| 1 | tolerance delta_S (H1-H2 superiority margin) | 0.03 (385) | 3/100 | - | 3/100 | yes |
| 2 | tolerance delta_NI (H3-H6 non-inferiority margin) | 0.03 (385) | 3/100 | - | 3/100 | yes |
| 3 | H1 threshold (+delta_S) | 0.03 (355) | 3/100 | - | - | yes |
| 4 | H2 threshold (+delta_S) | 0.03 (356) | 3/100 | - | - | yes |
| 5 | H3 threshold (-delta_NI) | -0.03 (357) | -3/100 | - | - | yes |
| 6 | H4 threshold (-delta_NI) | -0.03 (358) | -3/100 | - | - | yes |
| 7 | H5 threshold (-delta_NI) | -0.03 (359) | -3/100 | - | - | yes |
| 8 | H6 threshold (-delta_NI) | -0.03 (360) | -3/100 | - | - | yes |
| 9 | B, whole-seed bootstrap resamples | 24,000 (319) | 24000 | - | 24000 | yes |
| 10 | primary level (1/x), percentile_1_240 | 1/240 (326) | 1/240 | - | 1/240 | yes |
| 11 | primary rank k of 24,000 | 100 (326) | 100 | - | 100 | yes |
| 12 | detector-family level (1/x) | 1/1200 (326) | 1/1200 | - | 1/1200 | yes |
| 13 | detector-family rank k | 20 (326) | 20 | - | 20 | yes |
| 14 | decision procedure (AD-11) | percentile_1_240 (484) | percentile_1_240 | - | percentile_1_240 | yes |
| 15 | two-sided 95% interval, lower rank | 600 (337) | 600 | - | 600 | yes |
| 16 | two-sided 95% interval, upper rank | 23,401 (337) | 23401 | - | 23401 | yes |
| 17 | bootstrap entropy, first element | 20261117 (319) | 20261117 | - | 20261117 | yes |
| 18 | bootstrap entropy, second element | 101 (319) | 101 | - | 101 | yes |
| 19 | multiplicity matrix rows | 24000 (319) | 24000 | - | - | yes |
| 20 | negative-control entropy, first element | 20261117 (552) | 20261117 | - | 20261117 | yes |
| 21 | negative-control entropy, second element | 202 (552) | 202 | - | 202 | yes |
| 22 | first-alert occlusion entropy, first element | 20261117 (714) | 20261117 | - | - | yes |
| 23 | first-alert occlusion entropy, second element | 404 (714) | 404 | - | - | yes |
| 24 | coverage: detected events per primary detector | 30 (416) | 30 | - | 30 | yes |
| 25 | coverage: distinct seeds with events | 10 (416) | 10 | - | 10 | yes |
| 26 | coverage: fixed five-detector family | LR, IF, HGB, PCA, AE (305) | lr,iforest,hgb,pca,ae | - | lr,iforest,hgb,pca,ae | yes |
| 27 | excluded-seed ceiling (fraction) | 1/20 (425) | 1/20 | - | 1/20 | yes |
| 28 | NC-1 band, lower | 0.45 (553) | 9/20 | - | 45/100 | yes |
| 29 | NC-1 band, upper | 0.55 (553) | 11/20 | - | 55/100 | yes |
| 30 | NC-2 band, lower | -0.05 (554) | -1/20 | - | -5/100 | yes |
| 31 | NC-2 band, upper | 0.05 (554) | 1/20 | - | 5/100 | yes |
| 32 | per-event AUROC grid (1/x) | 440 (290) | 440 | - | 440 | yes |
| 33 | S, fresh seeds | 600 (628) | 600 | - | 600 | yes |
| 34 | fresh block, first seed | 22000 (628) | 22000 | 22000 | 22000 | yes |
| 35 | fresh block, last seed | 22599 (628) | 22599 | 22599 | 22599 | yes |
| 36 | fresh block contiguous and exact | 22000-22599 (628) | tuple(range(22000, 22600)) len 600 | --seeds 22000-22599 --allow-seeds 22000-22599; E5 --seeds 22000-22599 | - | yes |
| 37 | first-alert extension required (AD-5) | True (281) | True | --no-extension absent | - | yes |
| 38 | archive RNG constant in EXTRA_RNG_INTEGERS | 20260904 (235) | [20260904] | - | - | yes |
| 39 | timebase: sampling interval (s) | 30 (1037) | 30.0 | - | - | yes |
| 40 | timebase: window W | 20 (1037) | 20 | - | - | yes |
| 41 | timebase: stride | 5 (1037) | 5 | - | - | yes |
| 42 | ceiling: CPU ceiling | 56,283.8 (694) | - | --cpu-ceiling-seconds 56283.8 | measure 56283.8; recomputed 56283.8 | yes |
| 43 | ceiling: Disk ceiling (run-root bytes) | 9,864,604,800 (695) | - | --disk-ceiling-bytes 9864604800 | measure 9864604800; recomputed 9864604800 | yes |
| 44 | ceiling: Free-space reserve | 20,000,000,000 (696) | - | --reserve-bytes 20000000000 | measure 20000000000; recomputed None; supervisor default 20000000000 | yes |
| 45 | ceiling: Whole-run watchdog | 31,711.3 (698) | - | --watchdog-seconds 31711.3 | measure 31711.3; recomputed None | yes |
| 46 | watchdog = 1.5 x ETA (the measurement rounds the ETA to 0.1 s) | 31,711.3 (698) | - | - | 1.5 x 21140.9 = 31711.350 | yes |
| 47 | ceiling: Per-unit timeout | 600 (699) | - | --per-unit-timeout 600 | measure 600; recomputed None; supervisor default 600 | yes |
| 48 | ceiling: Heartbeat interval | 60 (700) | - | --heartbeat-interval 60 | measure None; recomputed None; supervisor default 60 | yes |
| 49 | ceiling: Kill grace | 10 (701) | - | --kill-grace 10 | measure None; recomputed None; supervisor default 10 | yes |
| 50 | ETA (s) | 21,140.9 (697) | - | - | 21140.9 | yes |
| 51 | ETA (h) | 5.87 (697) | - | - | 5.87 | yes |
| 52 | planned units (8 per seed x S) | 4,800 (702) | 4800 | - | - | yes |
| 53 | CPU cap (3 x 40 s x S) not binding | 72,000 (694) | - | - | measure cap 72000, binding False | yes |
