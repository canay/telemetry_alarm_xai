# Independent recomputation supplement: ESA-ADB Mission1 arm E3, equal-event MUC and tail surprisal
- recompute_id: F07-ESA-ADB-RECOMPUTE-E3 (supplements F07-ESA-ADB-RECOMPUTE, RECOMPUTE.json SHA-256 `8ca12c3f474a1ed608d9bf12132efa3ce7a6c4f0707f8f4d35bff97a9334da07`); operation f07-rb4-esa-adb-revision-20260926
- recomputer: claude-fable-5-1 (Claude Code CLI); independent of the editor model claude-opus-5-5
- recomputed_at: 2026-09-28T05:11:56+03:00
- FINAL.json SHA-256 (computed): `bb15984da89c7763f3d0be44a02c5b758330207ecdd26b05ef274312fdcaed52` (matches the prompt: True)
- Inputs: manifest SHA-256 `5f633d7a30b30cc7bf047b3df0b11f62085bc298cb8b53f6e0d07b3756a131b2`; 81 files read and verified against the manifest, 0 mismatched, 1631586595 bytes

## Verdict: **CONFIRMED_WITH_DISCREPANCIES**

Recomputed with independent code the tail surprisal tau of every episode (S1, all detectors, both sets; bit-identical), the equal-event MUC columns of E4_detection.csv and E4_subperiod.csv (S8) and every row of E3_channel_rows.csv and E3_summary.csv (S7). 2330 comparisons, 3 mismatches; all delta_fa, delta_muc, fa_top_frequency and MUC values agree within 4.3e-15. The 3 mismatches are Spearman values of E3_summary (max abs diff 0.0111) whose delta_fa_10 inputs agree to <= 4e-15 but tie or order differently at that level; after rounding both vectors to 12 decimals all 96 Spearman values agree. Verdict: CONFIRMED_WITH_DISCREPANCIES.

Comparisons: 2330. Mismatches: 3.

## Scope and method (own code under recompute/code_e3/, no pipeline source read)
1. S1: tail surprisal of every episode peak score (`tau`) and of every flagged position (`window_weight`) from `mean_test` and `nominal_val_ref` with the G / average-rank F rule; `nominal_val_ref` re-derived from the replicate validation scores (optional).
2. S2-S6: orderings (single stable descending sort when all priorities are distinct, otherwise 100 `lexsort((g.random(n), -v))` draws from one `default_rng(seed)`), load points, false-alarm shares, captured equal-event utility by maximum one-to-one matching (fast path: events with a single-event episode in the prefix are always matched, residual multi-event episodes matched by augmenting paths; self-tested against scipy `maximum_bipartite_matching` per detector), MUC point map with flat extension to 0.40 and trapezoid area / 0.40, attainable bound with min(k_f, D).
3. S7: E3 for every detector, source (native from `native_rows`, occlusion from `subsample`, raw and feature for all episodes; replicate-normalized, averaged and renormalized masses) and variant (all, stale_excluded, pre_drift, drift with the sub-period event universe); score-only and 58 spike-profile priorities with the prescribed seeds; delta_fa at 4 loads, delta_muc, fa_top_frequency, and every summary column.
4. S8: E4 `muc_equal_score_only`, `muc_equal_attainable`, `muc_equal_score_only_stale_excluded` and the sub-period `muc_equal_score_only` for both channel sets.

## Tolerances
- **exact**: counts, channel names and order, flags, capped_subsample, channel_of_max_delta_fa_10, NaN patterns
- **tau (1e-9 abs)**: tau = -ln((G+F+1)/(R+1)) from integer G, average-rank F and R; only the log rounding can differ (observed max abs diff reported per family)
- **share (1e-12 abs)**: fa_top_frequency = integer count / max(1, n_fa)
- **ordering_mean (1e-9 abs)**: delta_fa_f, base_fa_10, delta_muc, muc values, medians/max/min of them: means over at most 100 orderings of integer ratios (k_f <= 38026) and trapezoid areas; identical orderings can differ only by summation rounding (~1e-16), while any change of ordering moves a value by at least 1/(100 k_f) >= 2.6e-7
- **spearman (1e-9 abs)**: scipy.stats.spearmanr over 58 channels; sensitive to the tie pattern of delta_fa_10, so the summary value is also recomputed from the pipeline's own channel rows as a self-consistency check

### Largest absolute difference per quantity family

| family | max abs diff |
|---|---|
| S1 tau | 0 |
| S1 window_weight | 0 |
| E4 MUC | 1.11e-16 |
| E3 fa_top_frequency | 9.97e-17 |
| E3 delta_muc | 9.99e-17 |
| E3 delta_fa_5 | 3.69e-15 |
| E3 delta_fa_10 | 3.67e-15 |
| E3 delta_fa_20 | 4.2e-15 |
| E3 delta_fa_40 | 2.84e-15 |
| E3_summary muc_score_only | 8.33e-17 |
| E3_summary base_fa_10 | 2.11e-15 |
| E3_summary max_delta_fa_10 | 2.12e-15 |
| E3_summary median_delta_fa_10 | 2.2e-15 |
| E3_summary min_delta_muc | 9.89e-17 |
| E3_summary median_delta_muc | 9.97e-17 |
| E3_summary spearman | 0.0111 |

## Tie statistics (share of priority vectors that took the 100-ordering branch of S2)

| set/detector | episodes | unique tau | score-only vectors | tied | share | policy vectors | tied | share |
|---|---|---|---|---|---|---|---|---|
| primary/lr | 39868 | 39858 | 12 | 9 | 0.75 | 928 | 34 | 0.03663793103 |
| primary/dtree | 86 | 12 | 8 | 8 | 1 | 928 | 464 | 0.5 |
| primary/iforest | 95066 | 95066 | 12 | 0 | 0 | 928 | 0 | 0 |
| primary/hgb | 23582 | 23091 | 12 | 12 | 1 | 928 | 232 | 0.25 |
| primary/pca | 30169 | 30169 | 12 | 0 | 0 | 928 | 0 | 0 |
| primary/ae | 38221 | 38221 | 12 | 0 | 0 | 928 | 0 | 0 |
| light/lr | 112878 | 112857 | 4 | 4 | 1 | 0 | 0 |  |
| light/dtree | 78787 | 20 | 4 | 4 | 1 | 0 | 0 |  |
| light/iforest | 57802 | 57800 | 4 | 3 | 0.75 | 0 | 0 |  |
| light/hgb | 47257 | 47255 | 4 | 3 | 0.75 | 0 | 0 |  |
| light/pca | 9007 | 9007 | 4 | 0 | 0 | 0 | 0 |  |
| light/ae | 68273 | 68273 | 4 | 0 | 0 | 0 | 0 |  |

## Recomputed E3 blocks (primary)

| detector | source | variant | n | n_fa | n_events | MUC score-only | base FA@0.10 | Spearman | score-only tied | policy tied channels | capped |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lr | native | all | 39868 | 38925 | 91 | 0.6147093789 | 0.9513296538 | -0.2405426256 | True | 0 | False |
| lr | native | stale_excluded | 39853 | 38925 | 91 | 0.5762507572 | 0.9533249686 | -0.2355167722 | True | 0 | False |
| lr | native | pre_drift | 35423 | 34789 | 70 | 0.7044713685 | 0.9548277809 | -0.04879681466 | True | 0 | False |
| lr | native | drift | 4445 | 4136 | 21 | 0.3125234346 | 0.9324324324 | 0.04130410235 | False | 0 | False |
| lr | occlusion | all | 20000 | 19566 | 91 | 0.3784340659 | 0.9465 | -0.1332296939 | True | 17 | True |
| lr | occlusion | stale_excluded | 19993 | 19566 | 91 | 0.3502933444 | 0.947973987 | -0.1403207077 | True | 0 | True |
| lr | occlusion | pre_drift | 17781 | 17507 | 70 | 0.4214329903 | 0.9533183352 | -0.0381148451 | True | 17 | True |
| lr | occlusion | drift | 2219 | 2059 | 21 | 0.2233417026 | 0.92760181 | -0.1218009908 | False | 0 | True |
| lr | raw | all | 39868 | 38925 | 91 | 0.6147093789 | 0.9513296538 | 0.05214601869 | True | 0 | False |
| lr | raw | stale_excluded | 39853 | 38925 | 91 | 0.5762507572 | 0.9533249686 | 0.01848131068 | True | 0 | False |
| lr | raw | pre_drift | 35423 | 34789 | 70 | 0.7044713685 | 0.9548277809 | 0.1769545769 | True | 0 | False |
| lr | raw | drift | 4445 | 4136 | 21 | 0.3125234346 | 0.9324324324 | 0.2393006197 | False | 0 | False |
| lr | feature | all | 39868 | 38925 | 91 | 0.6147093789 | 0.9513296538 | 0.009033291283 | True | 0 | False |
| lr | feature | stale_excluded | 39853 | 38925 | 91 | 0.5762507572 | 0.9533249686 | 0.03454722408 | True | 0 | False |
| lr | feature | pre_drift | 35423 | 34789 | 70 | 0.7044713685 | 0.9548277809 | -0.1307692168 | True | 0 | False |
| lr | feature | drift | 4445 | 4136 | 21 | 0.3125234346 | 0.9324324324 | 0.3117719471 | False | 0 | False |
| dtree | native | all | 86 | 0 | 91 | 0.06500447227 | 0 | NaN | True | 58 | False |
| dtree | native | stale_excluded | 85 | 0 | 91 | 0.06484970911 | 0 | NaN | True | 58 | False |
| dtree | native | pre_drift | 63 | 0 | 70 | 0.07965589569 | 0 | NaN | True | 58 | False |
| dtree | native | drift | 23 | 0 | 21 | 0.08953416149 | 0 | NaN | True | 58 | False |
| dtree | occlusion | all | 86 | 0 | 91 | 0.06500447227 | 0 | NaN | True | 58 | False |
| dtree | occlusion | stale_excluded | 85 | 0 | 91 | 0.06484970911 | 0 | NaN | True | 58 | False |
| dtree | occlusion | pre_drift | 63 | 0 | 70 | 0.07965589569 | 0 | NaN | True | 58 | False |
| dtree | occlusion | drift | 23 | 0 | 21 | 0.08953416149 | 0 | NaN | True | 58 | False |
| dtree | raw | all | 86 | 0 | 91 | 0.06500447227 | 0 | NaN | True | 0 | False |
| dtree | raw | stale_excluded | 85 | 0 | 91 | 0.06484970911 | 0 | NaN | True | 0 | False |
| dtree | raw | pre_drift | 63 | 0 | 70 | 0.07965589569 | 0 | NaN | True | 0 | False |
| dtree | raw | drift | 23 | 0 | 21 | 0.08953416149 | 0 | NaN | True | 0 | False |
| dtree | feature | all | 86 | 0 | 91 | 0.06500447227 | 0 | NaN | True | 0 | False |
| dtree | feature | stale_excluded | 85 | 0 | 91 | 0.06484970911 | 0 | NaN | True | 0 | False |
| dtree | feature | pre_drift | 63 | 0 | 70 | 0.07965589569 | 0 | NaN | True | 0 | False |
| dtree | feature | drift | 23 | 0 | 21 | 0.08953416149 | 0 | NaN | True | 0 | False |
| iforest | native | all | 20000 | 17772 | 91 | 0.4038461538 | 0.8025 | 0.2639431046 | False | 0 | True |
| iforest | native | stale_excluded | 19945 | 17772 | 91 | 0.3866856383 | 0.8124373119 | 0.1783931968 | False | 0 | True |
| iforest | native | pre_drift | 14248 | 12667 | 70 | 0.3902081495 | 0.8595505618 | -0.04831971248 | False | 0 | True |
| iforest | native | drift | 5752 | 5105 | 21 | 0.4762980992 | 0.7043478261 | 0.1173413916 | False | 0 | True |
| iforest | occlusion | all | 20000 | 17772 | 91 | 0.4038461538 | 0.8025 | 0.4375782367 | False | 0 | True |
| iforest | occlusion | stale_excluded | 19945 | 17772 | 91 | 0.3866856383 | 0.8124373119 | 0.3141970355 | False | 0 | True |
| iforest | occlusion | pre_drift | 14248 | 12667 | 70 | 0.3902081495 | 0.8595505618 | 0.1089554523 | False | 0 | True |
| iforest | occlusion | drift | 5752 | 5105 | 21 | 0.4762980992 | 0.7043478261 | 0.345312221 | False | 0 | True |
| iforest | raw | all | 95066 | 84527 | 91 | 0.677889976 | 0.8000210393 | -0.2341718639 | False | 0 | False |
| iforest | raw | stale_excluded | 94826 | 84527 | 91 | 0.6607197613 | 0.8104830205 | -0.23826061 | False | 0 | False |
| iforest | raw | pre_drift | 67408 | 60056 | 70 | 0.6821526059 | 0.8565281899 | -0.01131611199 | False | 0 | False |
| iforest | raw | drift | 27658 | 24471 | 21 | 0.7024192604 | 0.7009041591 | 0.01006466422 | False | 0 | False |
| iforest | feature | all | 95066 | 84527 | 91 | 0.677889976 | 0.8000210393 | 0.04126407875 | False | 0 | False |
| iforest | feature | stale_excluded | 94826 | 84527 | 91 | 0.6607197613 | 0.8104830205 | -0.04834515755 | False | 0 | False |
| iforest | feature | pre_drift | 67408 | 60056 | 70 | 0.6821526059 | 0.8565281899 | 0.483923189 | False | 0 | False |
| iforest | feature | drift | 27658 | 24471 | 21 | 0.7024192604 | 0.7009041591 | -0.01988177787 | False | 0 | False |
| hgb | native | all | 20000 | 17576 | 91 | 0.3571428571 | 0.8775 | 0.292636635 | True | 1 | True |
| hgb | native | stale_excluded | 19991 | 17576 | 91 | 0.3386128153 | 0.8779389695 | 0.2892649234 | True | 1 | True |
| hgb | native | pre_drift | 14819 | 13700 | 70 | 0.3750397656 | 0.9250506415 | -0.1802056339 | True | 1 | True |
| hgb | native | drift | 5181 | 3876 | 21 | 0.3869311863 | 0.4575289575 | 0.00555195823 | True | 1 | True |
| hgb | occlusion | all | 20000 | 17576 | 91 | 0.3571428571 | 0.8775 | -0.008342434898 | True | 58 | True |
| hgb | occlusion | stale_excluded | 19991 | 17576 | 91 | 0.3386128153 | 0.8779389695 | -0.007516367882 | True | 58 | True |
| hgb | occlusion | pre_drift | 14819 | 13700 | 70 | 0.3750397656 | 0.9250506415 | -0.127095287 | True | 58 | True |
| hgb | occlusion | drift | 5181 | 3876 | 21 | 0.3869311863 | 0.4575289575 | 0.3984036366 | True | 54 | True |
| hgb | raw | all | 23582 | 20710 | 91 | 0.3928648317 | 0.8795589483 | -0.2870949056 | True | 0 | False |
| hgb | raw | stale_excluded | 23571 | 20710 | 91 | 0.3619633411 | 0.8807806534 | -0.2923975635 | True | 0 | False |
| hgb | raw | pre_drift | 17433 | 16099 | 70 | 0.4018085568 | 0.924842226 | 0.2192288797 | True | 0 | False |
| hgb | raw | drift | 6149 | 4611 | 21 | 0.4614126184 | 0.4641693811 | 0.1895775963 | True | 0 | False |
| hgb | feature | all | 23582 | 20710 | 91 | 0.3928648317 | 0.8795589483 | -0.03384066202 | True | 0 | False |
| hgb | feature | stale_excluded | 23571 | 20710 | 91 | 0.3619633411 | 0.8807806534 | -0.04657066373 | True | 0 | False |
| hgb | feature | pre_drift | 17433 | 16099 | 70 | 0.4018085568 | 0.924842226 | 0.5824944428 | True | 0 | False |
| hgb | feature | drift | 6149 | 4611 | 21 | 0.4614126184 | 0.4641693811 | -0.06042976594 | True | 0 | False |
| pca | native | all | 30169 | 27515 | 91 | 0.6717231938 | 0.8710212202 | 0.5571588891 | False | 0 | False |
| pca | native | stale_excluded | 29964 | 27515 | 91 | 0.6085267522 | 0.8875166889 | 0.3183504398 | False | 0 | False |
| pca | native | pre_drift | 16498 | 14410 | 70 | 0.7107748991 | 0.8350515464 | 0.5608677517 | False | 0 | False |
| pca | native | drift | 13671 | 13105 | 21 | 0.5357430222 | 0.9341623994 | 0.4856835994 | False | 0 | False |
| pca | occlusion | all | 20000 | 18249 | 91 | 0.5803571429 | 0.873 | 0.5733573485 | False | 0 | True |
| pca | occlusion | stale_excluded | 19873 | 18249 | 91 | 0.5288727651 | 0.8902868646 | 0.2508157454 | False | 0 | True |
| pca | occlusion | pre_drift | 10923 | 9546 | 70 | 0.6187690457 | 0.8324175824 | 0.6233910302 | False | 0 | True |
| pca | occlusion | drift | 9077 | 8703 | 21 | 0.4405365209 | 0.9360529217 | 0.5584608297 | False | 0 | True |
| pca | raw | all | 30169 | 27515 | 91 | 0.6717231938 | 0.8710212202 | -0.07014366281 | False | 0 | False |
| pca | raw | stale_excluded | 29964 | 27515 | 91 | 0.6085267522 | 0.8875166889 | -0.1688041722 | False | 0 | False |
| pca | raw | pre_drift | 16498 | 14410 | 70 | 0.7107748991 | 0.8350515464 | -0.1611840852 | False | 0 | False |
| pca | raw | drift | 13671 | 13105 | 21 | 0.5357430222 | 0.9341623994 | 0.1688565295 | False | 0 | False |
| pca | feature | all | 30169 | 27515 | 91 | 0.6717231938 | 0.8710212202 | 0.5279298242 | False | 0 | False |
| pca | feature | stale_excluded | 29964 | 27515 | 91 | 0.6085267522 | 0.8875166889 | 0.341412561 | False | 0 | False |
| pca | feature | pre_drift | 16498 | 14410 | 70 | 0.7107748991 | 0.8350515464 | 0.5046969394 | False | 0 | False |
| pca | feature | drift | 13671 | 13105 | 21 | 0.5357430222 | 0.9341623994 | 0.3688152561 | False | 0 | False |
| ae | native | all | 38221 | 34916 | 91 | 0.700551535 | 0.86996337 | 0.5761336243 | False | 0 | False |
| ae | native | stale_excluded | 38003 | 34916 | 91 | 0.6284388913 | 0.8894736842 | 0.3637625127 | False | 0 | False |
| ae | native | pre_drift | 21396 | 18734 | 70 | 0.7062890594 | 0.8466573165 | 0.4876368034 | False | 0 | False |
| ae | native | drift | 16825 | 16182 | 21 | 0.6250123824 | 0.9435196195 | 0.4785795632 | False | 0 | False |
| ae | occlusion | all | 20000 | 18280 | 91 | 0.5206043956 | 0.866 | 0.5857315241 | False | 0 | True |
| ae | occlusion | stale_excluded | 19890 | 18280 | 91 | 0.4897140316 | 0.8868778281 | 0.4271909163 | False | 0 | True |
| ae | occlusion | pre_drift | 11213 | 9827 | 70 | 0.5482628582 | 0.8340767172 | 0.436094176 | False | 0 | True |
| ae | occlusion | drift | 8787 | 8453 | 21 | 0.3571618246 | 0.9533029613 | 0.2960776797 | False | 0 | True |
| ae | raw | all | 38221 | 34916 | 91 | 0.700551535 | 0.86996337 | 0.09743913574 | False | 0 | False |
| ae | raw | stale_excluded | 38003 | 34916 | 91 | 0.6284388913 | 0.8894736842 | -0.02159771297 | False | 0 | False |
| ae | raw | pre_drift | 21396 | 18734 | 70 | 0.7062890594 | 0.8466573165 | -0.1469662871 | False | 0 | False |
| ae | raw | drift | 16825 | 16182 | 21 | 0.6250123824 | 0.9435196195 | 0.2012541664 | False | 0 | False |
| ae | feature | all | 38221 | 34916 | 91 | 0.700551535 | 0.86996337 | 0.5119229412 | False | 0 | False |
| ae | feature | stale_excluded | 38003 | 34916 | 91 | 0.6284388913 | 0.8894736842 | 0.3663880364 | False | 0 | False |
| ae | feature | pre_drift | 21396 | 18734 | 70 | 0.7062890594 | 0.8466573165 | 0.4497693435 | False | 0 | False |
| ae | feature | drift | 16825 | 16182 | 21 | 0.6250123824 | 0.9435196195 | 0.3282253811 | False | 0 | False |

## Recomputed E4 MUC values

| set | detector | MUC score-only | attainable | stale-excluded | pre_drift | drift |
|---|---|---|---|---|---|---|
| primary | lr | 0.6147093789 | 0.7829775071 | 0.5762507572 | 0.7044713685 | 0.3125234346 |
| primary | dtree | 0.06500447227 | 0.1491822131 | 0.06484970911 | 0.07965589569 | 0.08953416149 |
| primary | iforest | 0.677889976 | 0.89629498 | 0.6607197613 | 0.6821526059 | 0.7024192604 |
| primary | hgb | 0.3928648317 | 0.5769263389 | 0.3619633411 | 0.4018085568 | 0.4614126184 |
| primary | pca | 0.6717231938 | 0.8447970207 | 0.6085267522 | 0.7107748991 | 0.5357430222 |
| primary | ae | 0.700551535 | 0.8653861248 | 0.6284388913 | 0.7062890594 | 0.6250123824 |
| light | lr | 0.9144336568 | 0.9375099665 | 0.9144336568 | 0.9203485484 | 0.9062728447 |
| light | dtree | 0.5181504768 | 0.7788507671 | 0.5181504768 | 0.5386932984 | 0.4429150564 |
| light | iforest | 0.8528870441 | 0.8798097218 | 0.8528870441 | 0.8848132171 | 0.7366938535 |
| light | hgb | 0.8509869926 | 0.9086756378 | 0.8509869926 | 0.8235603082 | 0.9062707595 |
| light | pca | 0.8145023956 | 0.8942771007 | 0.8145023956 | 0.7967228327 | 0.861968573 |
| light | ae | 0.8798188607 | 0.8942421207 | 0.8798188607 | 0.882356752 | 0.8706157145 |

## Discrepancies
- E3_summary spearman_fa_top_freq_vs_delta_fa_10 [primary/lr/occlusion/all]: pipeline -0.1220896283, recomputed -0.1332296939, abs diff 0.01114006568 (tol spearman). tie-pattern artifact: the delta_fa_10 vectors agree to <= 2.1e-15, but channel pairs whose values differ by less than that are ordered/tied differently (exact ties only in pipeline: []; near-tie order flips: [('channel_18', 'channel_23'), ('channel_18', 'channel_41'), ('channel_18', 'channel_74'), ('channel_23', 'channel_24'), ('channel_23', 'channel_26'), ('channel_23', 'channel_42'), ('channel_24', 'channel_41'), ('channel_24', 'channel_74'), ('channel_26', 'channel_41'), ('channel_26', 'channel_74'), ('channel_41', 'channel_42'), ('channel_42', 'channel_74')]); after rounding both vectors to 12 decimals the statistics agree (pipeline -0.1427923926, recomputed -0.1427923926)
- E3_summary spearman_fa_top_freq_vs_delta_fa_10 [primary/lr/occlusion/pre_drift]: pipeline -0.04199487217, recomputed -0.0381148451, abs diff 0.00388002707 (tol spearman). tie-pattern artifact: the delta_fa_10 vectors agree to <= 2.2e-15, but channel pairs whose values differ by less than that are ordered/tied differently (exact ties only in pipeline: [('channel_36', 'channel_58'), ('channel_36', 'channel_60')]; near-tie order flips: [('channel_13', 'channel_34'), ('channel_17', 'channel_34'), ('channel_33', 'channel_34'), ('channel_34', 'channel_40'), ('channel_34', 'channel_59'), ('channel_34', 'channel_72')]); after rounding both vectors to 12 decimals the statistics agree (pipeline -0.05000598093, recomputed -0.05000598093)
- E3_summary spearman_fa_top_freq_vs_delta_fa_10 [primary/hgb/native/stale_excluded]: pipeline 0.2892782754, recomputed 0.2892649234, abs diff 1.335202398e-05 (tol spearman). tie-pattern artifact: the delta_fa_10 vectors agree to <= 1.7e-15, but channel pairs whose values differ by less than that are ordered/tied differently (exact ties only in pipeline: [('channel_19', 'channel_64'), ('channel_25', 'channel_64')]; near-tie order flips: []); after rounding both vectors to 12 decimals the statistics agree (pipeline 0.2892782754, recomputed 0.2892782754)

Interpretation: the Spearman statistic ranks 58 delta_fa_10 values that are means over 100 orderings of integer ratios; the two implementations reproduce those values to <= 4.3e-15 (a different summation arrangement of the 100 terms), but where two channels differ by less than that, one implementation ties or orders them one way and the other the other way, and scipy's average-rank treatment then shifts the statistic. The arithmetic of every underlying quantity is confirmed; the reported Spearman value of these blocks is numerically fragile at the reported precision. The E3_summary Spearman values were also recomputed from the pipeline's own channel rows and agree to 1e-9 in all 96 blocks.

### Spearman tie analysis (blocks with any exact-tie or near-tie difference)

| block | pipeline | recomputed | abs diff | rounded-12 pipeline | rounded-12 recomputed | ties only in pipeline | near-tie order flips |
|---|---|---|---|---|---|---|---|
| lr/occlusion/all | -0.1220896283 | -0.1332296939 | 0.01114006568 | -0.1427923926 | -0.1427923926 | [] | [('channel_18', 'channel_23', '-1e-16', '1.7e-15'), ('channel_18', 'channel_41', '-1e-16', '1.7e-15'), ('channel_18', 'channel_74', '-1e-16', '1.7e-15'), ('channel_23', 'channel_24', '1e-16', '-1.7e-15'), ('channel_23', 'channel_26', '1e-16', '-1.7e-15'), ('channel_23', 'channel_42', '1e-16', '-1.7e-15'), ('channel_24', 'channel_41', '-1e-16', '1.7e-15'), ('channel_24', 'channel_74', '-1e-16', '1.7e-15'), ('channel_26', 'channel_41', '-1e-16', '1.7e-15'), ('channel_26', 'channel_74', '-1e-16', '1.7e-15'), ('channel_41', 'channel_42', '1e-16', '-1.7e-15'), ('channel_42', 'channel_74', '-1e-16', '1.7e-15')] |
| lr/occlusion/pre_drift | -0.04199487217 | -0.0381148451 | 0.00388002707 | -0.05000598093 | -0.05000598093 | [('channel_36', 'channel_58'), ('channel_36', 'channel_60')] | [('channel_13', 'channel_34', '-1e-16', '2e-15'), ('channel_17', 'channel_34', '-1e-16', '2e-15'), ('channel_33', 'channel_34', '-1e-16', '2e-15'), ('channel_34', 'channel_40', '1e-16', '-2e-15'), ('channel_34', 'channel_59', '1e-16', '-2e-15'), ('channel_34', 'channel_72', '1e-16', '-2e-15')] |
| hgb/native/stale_excluded | 0.2892782754 | 0.2892649234 | 1.335202398e-05 | 0.2892782754 | 0.2892782754 | [('channel_19', 'channel_64'), ('channel_25', 'channel_64')] | [] |
| hgb/native/pre_drift | -0.1802056339 | -0.1802056339 | 0 | -0.1802472919 | -0.1802472919 | [] | [('channel_17', 'channel_64', '-1.1e-16', '8.9e-16'), ('channel_25', 'channel_64', '-1.1e-16', '8.9e-16'), ('channel_26', 'channel_64', '-1.1e-16', '8.9e-16'), ('channel_42', 'channel_64', '-1.1e-16', '8.9e-16'), ('channel_64', 'channel_65', '1.1e-16', '-8.9e-16')] |

## Checks not run
None. Minimum scope items 1-3 and the optional window_weight / nominal_val_ref checks were all run.

## Verified artifacts
- `<controlled-workspace> sha256 `63963e54b5e7a6307046131d11aa6dc65fb48c24c5a7772a23fade40315a1b20` (E3 tables fully compared)
- `<controlled-workspace> sha256 `8dbc3c2079a9cbec0e9a52dcf2dceb37e9435fcdfd1987224de180fa63da164c` (E3 tables fully compared)
- `<controlled-workspace> sha256 `bb02667cffdd2d61a55932480e8ef1d11bed956b1b0cd50451138af2375d83b3` (MUC columns and queue counts compared)
- `<controlled-workspace> sha256 `5f4102954f631015813e7c43675b28996e0a5abf82b7b4f5644eb78c790626e6` (MUC columns and queue counts compared)
- `<controlled-workspace> sha256 `266782b6a0bfe0d59ad710c49c4b98258962c42ffa67eaa2d063f692e8cd33f3` (MUC columns and queue counts compared)
- `<controlled-workspace> sha256 `b0068498fb37c276f7d6ee1c71336a98492e4d94d03e5518301990b65cbbba57` (MUC columns and queue counts compared)
- `C:/ESA_ADB_RAW/work/arm/primary/episodes/lr.npz#tau,window_weight` sha256 `2d58f40c61927f214c4bf631e548b32bca76de0545714f5b6f7d6239c46f5dde` (arrays tau and window_weight compared (S1))
- `C:/ESA_ADB_RAW/work/arm/primary/episodes/dtree.npz#tau,window_weight` sha256 `bce1c2da6339cd667953454da4549ef6b1e8deddc94462067704b376dadfd9d6` (arrays tau and window_weight compared (S1))
- `C:/ESA_ADB_RAW/work/arm/primary/episodes/iforest.npz#tau,window_weight` sha256 `104ba23429ef7f9a1ef3ed9cbd042ca2f2cd72860bd9eb0253fc53cb8c02ecd7` (arrays tau and window_weight compared (S1))
- `C:/ESA_ADB_RAW/work/arm/primary/episodes/hgb.npz#tau,window_weight` sha256 `e9a2753a397e92325e16611da37b152a290233b690e1c67644297a02a6c6c5b6` (arrays tau and window_weight compared (S1))
- `C:/ESA_ADB_RAW/work/arm/primary/episodes/pca.npz#tau,window_weight` sha256 `04485f8201a824bef1f271ea7370ab683bd903a0f8e91112e908f6161ea2ce06` (arrays tau and window_weight compared (S1))
- `C:/ESA_ADB_RAW/work/arm/primary/episodes/ae.npz#tau,window_weight` sha256 `df13651daa74843e3caa6ed8778c5c799e5267896804f7c7a31ae2c8e1da6ccb` (arrays tau and window_weight compared (S1))
- `C:/ESA_ADB_RAW/work/arm/light/episodes/lr.npz#tau,window_weight` sha256 `588acee8f2d95ab3af066961c9a14306e1f32d787baf12e70da8752970c7fe74` (arrays tau and window_weight compared (S1))
- `C:/ESA_ADB_RAW/work/arm/light/episodes/dtree.npz#tau,window_weight` sha256 `76f408cf43e612c52e3d6b7aa52c4d874ad2b6894dd7f71e93c407aa2aefdb07` (arrays tau and window_weight compared (S1))
- `C:/ESA_ADB_RAW/work/arm/light/episodes/iforest.npz#tau,window_weight` sha256 `d367a137e76287b7829c826cb65499a7ad4b37ee45bf08fa228d6f55bcf53499` (arrays tau and window_weight compared (S1))
- `C:/ESA_ADB_RAW/work/arm/light/episodes/hgb.npz#tau,window_weight` sha256 `414cf6c93a4388b9aa72163515d875cbed872fdda343dcc70ef1ad103be66758` (arrays tau and window_weight compared (S1))
- `C:/ESA_ADB_RAW/work/arm/light/episodes/pca.npz#tau,window_weight` sha256 `9028eb337a1b603f826415c057bb977353cb38899f10ffde5654290194d08f27` (arrays tau and window_weight compared (S1))
- `C:/ESA_ADB_RAW/work/arm/light/episodes/ae.npz#tau,window_weight` sha256 `2280ca6a3a3798c2d0f0e01cf1690ca1eeaed720abed8a7b3c23f29de94f8828` (arrays tau and window_weight compared (S1))

## All comparisons (2330)

| quantity | scope | pipeline | recomputed | abs diff | tolerance | match |
|---|---|---|---|---|---|---|
| S1 tau: episodes compared | primary/lr | 39868 | 39868 | 0 | exact | yes |
| S1 tau recomputed vs stored (max abs diff) (n=1, matched=1) | primary/lr | 1 values | 1 values | 0 | tau | yes |
| S1 window_weight recomputed vs stored (max abs diff) (n=1, matched=1) | primary/lr | 1 values | 1 values | 0 | tau | yes |
| nominal_val_ref equals replicate-mean validation scores of nominal windows (optional) | primary/lr | True | True |  | exact | yes |
| S1 tau: episodes compared | primary/dtree | 86 | 86 | 0 | exact | yes |
| S1 tau recomputed vs stored (max abs diff) (n=1, matched=1) | primary/dtree | 1 values | 1 values | 0 | tau | yes |
| S1 window_weight recomputed vs stored (max abs diff) (n=1, matched=1) | primary/dtree | 1 values | 1 values | 0 | tau | yes |
| nominal_val_ref equals replicate-mean validation scores of nominal windows (optional) | primary/dtree | True | True |  | exact | yes |
| S1 tau: episodes compared | primary/iforest | 95066 | 95066 | 0 | exact | yes |
| S1 tau recomputed vs stored (max abs diff) (n=1, matched=1) | primary/iforest | 1 values | 1 values | 0 | tau | yes |
| S1 window_weight recomputed vs stored (max abs diff) (n=1, matched=1) | primary/iforest | 1 values | 1 values | 0 | tau | yes |
| nominal_val_ref equals replicate-mean validation scores of nominal windows (optional) | primary/iforest | True | True |  | exact | yes |
| S1 tau: episodes compared | primary/hgb | 23582 | 23582 | 0 | exact | yes |
| S1 tau recomputed vs stored (max abs diff) (n=1, matched=1) | primary/hgb | 1 values | 1 values | 0 | tau | yes |
| S1 window_weight recomputed vs stored (max abs diff) (n=1, matched=1) | primary/hgb | 1 values | 1 values | 0 | tau | yes |
| nominal_val_ref equals replicate-mean validation scores of nominal windows (optional) | primary/hgb | True | True |  | exact | yes |
| S1 tau: episodes compared | primary/pca | 30169 | 30169 | 0 | exact | yes |
| S1 tau recomputed vs stored (max abs diff) (n=1, matched=1) | primary/pca | 1 values | 1 values | 0 | tau | yes |
| S1 window_weight recomputed vs stored (max abs diff) (n=1, matched=1) | primary/pca | 1 values | 1 values | 0 | tau | yes |
| nominal_val_ref equals replicate-mean validation scores of nominal windows (optional) | primary/pca | True | True |  | exact | yes |
| S1 tau: episodes compared | primary/ae | 38221 | 38221 | 0 | exact | yes |
| S1 tau recomputed vs stored (max abs diff) (n=1, matched=1) | primary/ae | 1 values | 1 values | 0 | tau | yes |
| S1 window_weight recomputed vs stored (max abs diff) (n=1, matched=1) | primary/ae | 1 values | 1 values | 0 | tau | yes |
| nominal_val_ref equals replicate-mean validation scores of nominal windows (optional) | primary/ae | True | True |  | exact | yes |
| S1 tau: episodes compared | light/lr | 112878 | 112878 | 0 | exact | yes |
| S1 tau recomputed vs stored (max abs diff) (n=1, matched=1) | light/lr | 1 values | 1 values | 0 | tau | yes |
| S1 window_weight recomputed vs stored (max abs diff) (n=1, matched=1) | light/lr | 1 values | 1 values | 0 | tau | yes |
| nominal_val_ref equals replicate-mean validation scores of nominal windows (optional) | light/lr | True | True |  | exact | yes |
| S1 tau: episodes compared | light/dtree | 78787 | 78787 | 0 | exact | yes |
| S1 tau recomputed vs stored (max abs diff) (n=1, matched=1) | light/dtree | 1 values | 1 values | 0 | tau | yes |
| S1 window_weight recomputed vs stored (max abs diff) (n=1, matched=1) | light/dtree | 1 values | 1 values | 0 | tau | yes |
| nominal_val_ref equals replicate-mean validation scores of nominal windows (optional) | light/dtree | True | True |  | exact | yes |
| S1 tau: episodes compared | light/iforest | 57802 | 57802 | 0 | exact | yes |
| S1 tau recomputed vs stored (max abs diff) (n=1, matched=1) | light/iforest | 1 values | 1 values | 0 | tau | yes |
| S1 window_weight recomputed vs stored (max abs diff) (n=1, matched=1) | light/iforest | 1 values | 1 values | 0 | tau | yes |
| nominal_val_ref equals replicate-mean validation scores of nominal windows (optional) | light/iforest | True | True |  | exact | yes |
| S1 tau: episodes compared | light/hgb | 47257 | 47257 | 0 | exact | yes |
| S1 tau recomputed vs stored (max abs diff) (n=1, matched=1) | light/hgb | 1 values | 1 values | 0 | tau | yes |
| S1 window_weight recomputed vs stored (max abs diff) (n=1, matched=1) | light/hgb | 1 values | 1 values | 0 | tau | yes |
| nominal_val_ref equals replicate-mean validation scores of nominal windows (optional) | light/hgb | True | True |  | exact | yes |
| S1 tau: episodes compared | light/pca | 9007 | 9007 | 0 | exact | yes |
| S1 tau recomputed vs stored (max abs diff) (n=1, matched=1) | light/pca | 1 values | 1 values | 0 | tau | yes |
| S1 window_weight recomputed vs stored (max abs diff) (n=1, matched=1) | light/pca | 1 values | 1 values | 0 | tau | yes |
| nominal_val_ref equals replicate-mean validation scores of nominal windows (optional) | light/pca | True | True |  | exact | yes |
| S1 tau: episodes compared | light/ae | 68273 | 68273 | 0 | exact | yes |
| S1 tau recomputed vs stored (max abs diff) (n=1, matched=1) | light/ae | 1 values | 1 values | 0 | tau | yes |
| S1 window_weight recomputed vs stored (max abs diff) (n=1, matched=1) | light/ae | 1 values | 1 values | 0 | tau | yes |
| nominal_val_ref equals replicate-mean validation scores of nominal windows (optional) | light/ae | True | True |  | exact | yes |
| E4_detection muc_equal_score_only | primary/lr | 0.6147093789 | 0.6147093789 | 0 | ordering_mean | yes |
| E4_detection muc_equal_attainable | primary/lr | 0.7829775071 | 0.7829775071 | 0 | ordering_mean | yes |
| E4_detection muc_equal_score_only_stale_excluded | primary/lr | 0.5762507572 | 0.5762507572 | 0 | ordering_mean | yes |
| E4_detection episodes_stale_excluded | primary/lr | 39853 | 39853 | 0 | exact | yes |
| E4_detection fa_episodes_stale_excluded | primary/lr | 38925 | 38925 | 0 | exact | yes |
| E4_detection episodes | primary/lr | 39868 | 39868 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | primary/lr/pre_drift | 0.7044713685 | 0.7044713685 | 0 | ordering_mean | yes |
| E4_subperiod episodes | primary/lr/pre_drift | 35423 | 35423 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/lr/pre_drift | 34789 | 34789 | 0 | exact | yes |
| E4_subperiod events | primary/lr/pre_drift | 70 | 70 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | primary/lr/drift | 0.3125234346 | 0.3125234346 | 0 | ordering_mean | yes |
| E4_subperiod episodes | primary/lr/drift | 4445 | 4445 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/lr/drift | 4136 | 4136 | 0 | exact | yes |
| E4_subperiod events | primary/lr/drift | 21 | 21 | 0 | exact | yes |
| E4_detection muc_equal_score_only | primary/dtree | 0.06500447227 | 0.06500447227 | 4.163336342e-17 | ordering_mean | yes |
| E4_detection muc_equal_attainable | primary/dtree | 0.1491822131 | 0.1491822131 | 0 | ordering_mean | yes |
| E4_detection muc_equal_score_only_stale_excluded | primary/dtree | 0.06484970911 | 0.06484970911 | 8.326672685e-17 | ordering_mean | yes |
| E4_detection episodes_stale_excluded | primary/dtree | 85 | 85 | 0 | exact | yes |
| E4_detection fa_episodes_stale_excluded | primary/dtree | 0 | 0 | 0 | exact | yes |
| E4_detection episodes | primary/dtree | 86 | 86 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | primary/dtree/pre_drift | 0.07965589569 | 0.07965589569 | 6.938893904e-17 | ordering_mean | yes |
| E4_subperiod episodes | primary/dtree/pre_drift | 63 | 63 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/dtree/pre_drift | 0 | 0 | 0 | exact | yes |
| E4_subperiod events | primary/dtree/pre_drift | 70 | 70 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | primary/dtree/drift | 0.08953416149 | 0.08953416149 | 1.387778781e-17 | ordering_mean | yes |
| E4_subperiod episodes | primary/dtree/drift | 23 | 23 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/dtree/drift | 0 | 0 | 0 | exact | yes |
| E4_subperiod events | primary/dtree/drift | 21 | 21 | 0 | exact | yes |
| E4_detection muc_equal_score_only | primary/iforest | 0.677889976 | 0.677889976 | 0 | ordering_mean | yes |
| E4_detection muc_equal_attainable | primary/iforest | 0.89629498 | 0.89629498 | 0 | ordering_mean | yes |
| E4_detection muc_equal_score_only_stale_excluded | primary/iforest | 0.6607197613 | 0.6607197613 | 0 | ordering_mean | yes |
| E4_detection episodes_stale_excluded | primary/iforest | 94826 | 94826 | 0 | exact | yes |
| E4_detection fa_episodes_stale_excluded | primary/iforest | 84527 | 84527 | 0 | exact | yes |
| E4_detection episodes | primary/iforest | 95066 | 95066 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | primary/iforest/pre_drift | 0.6821526059 | 0.6821526059 | 0 | ordering_mean | yes |
| E4_subperiod episodes | primary/iforest/pre_drift | 67408 | 67408 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/iforest/pre_drift | 60056 | 60056 | 0 | exact | yes |
| E4_subperiod events | primary/iforest/pre_drift | 70 | 70 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | primary/iforest/drift | 0.7024192604 | 0.7024192604 | 0 | ordering_mean | yes |
| E4_subperiod episodes | primary/iforest/drift | 27658 | 27658 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/iforest/drift | 24471 | 24471 | 0 | exact | yes |
| E4_subperiod events | primary/iforest/drift | 21 | 21 | 0 | exact | yes |
| E4_detection muc_equal_score_only | primary/hgb | 0.3928648317 | 0.3928648317 | 5.551115123e-17 | ordering_mean | yes |
| E4_detection muc_equal_attainable | primary/hgb | 0.5769263389 | 0.5769263389 | 0 | ordering_mean | yes |
| E4_detection muc_equal_score_only_stale_excluded | primary/hgb | 0.3619633411 | 0.3619633411 | 5.551115123e-17 | ordering_mean | yes |
| E4_detection episodes_stale_excluded | primary/hgb | 23571 | 23571 | 0 | exact | yes |
| E4_detection fa_episodes_stale_excluded | primary/hgb | 20710 | 20710 | 0 | exact | yes |
| E4_detection episodes | primary/hgb | 23582 | 23582 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | primary/hgb/pre_drift | 0.4018085568 | 0.4018085568 | 5.551115123e-17 | ordering_mean | yes |
| E4_subperiod episodes | primary/hgb/pre_drift | 17433 | 17433 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/hgb/pre_drift | 16099 | 16099 | 0 | exact | yes |
| E4_subperiod events | primary/hgb/pre_drift | 70 | 70 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | primary/hgb/drift | 0.4614126184 | 0.4614126184 | 0 | ordering_mean | yes |
| E4_subperiod episodes | primary/hgb/drift | 6149 | 6149 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/hgb/drift | 4611 | 4611 | 0 | exact | yes |
| E4_subperiod events | primary/hgb/drift | 21 | 21 | 0 | exact | yes |
| E4_detection muc_equal_score_only | primary/pca | 0.6717231938 | 0.6717231938 | 0 | ordering_mean | yes |
| E4_detection muc_equal_attainable | primary/pca | 0.8447970207 | 0.8447970207 | 0 | ordering_mean | yes |
| E4_detection muc_equal_score_only_stale_excluded | primary/pca | 0.6085267522 | 0.6085267522 | 0 | ordering_mean | yes |
| E4_detection episodes_stale_excluded | primary/pca | 29964 | 29964 | 0 | exact | yes |
| E4_detection fa_episodes_stale_excluded | primary/pca | 27515 | 27515 | 0 | exact | yes |
| E4_detection episodes | primary/pca | 30169 | 30169 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | primary/pca/pre_drift | 0.7107748991 | 0.7107748991 | 0 | ordering_mean | yes |
| E4_subperiod episodes | primary/pca/pre_drift | 16498 | 16498 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/pca/pre_drift | 14410 | 14410 | 0 | exact | yes |
| E4_subperiod events | primary/pca/pre_drift | 70 | 70 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | primary/pca/drift | 0.5357430222 | 0.5357430222 | 0 | ordering_mean | yes |
| E4_subperiod episodes | primary/pca/drift | 13671 | 13671 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/pca/drift | 13105 | 13105 | 0 | exact | yes |
| E4_subperiod events | primary/pca/drift | 21 | 21 | 0 | exact | yes |
| E4_detection muc_equal_score_only | primary/ae | 0.700551535 | 0.700551535 | 0 | ordering_mean | yes |
| E4_detection muc_equal_attainable | primary/ae | 0.8653861248 | 0.8653861248 | 0 | ordering_mean | yes |
| E4_detection muc_equal_score_only_stale_excluded | primary/ae | 0.6284388913 | 0.6284388913 | 0 | ordering_mean | yes |
| E4_detection episodes_stale_excluded | primary/ae | 38003 | 38003 | 0 | exact | yes |
| E4_detection fa_episodes_stale_excluded | primary/ae | 34916 | 34916 | 0 | exact | yes |
| E4_detection episodes | primary/ae | 38221 | 38221 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | primary/ae/pre_drift | 0.7062890594 | 0.7062890594 | 0 | ordering_mean | yes |
| E4_subperiod episodes | primary/ae/pre_drift | 21396 | 21396 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/ae/pre_drift | 18734 | 18734 | 0 | exact | yes |
| E4_subperiod events | primary/ae/pre_drift | 70 | 70 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | primary/ae/drift | 0.6250123824 | 0.6250123824 | 0 | ordering_mean | yes |
| E4_subperiod episodes | primary/ae/drift | 16825 | 16825 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/ae/drift | 16182 | 16182 | 0 | exact | yes |
| E4_subperiod events | primary/ae/drift | 21 | 21 | 0 | exact | yes |
| E4_detection muc_equal_score_only | light/lr | 0.9144336568 | 0.9144336568 | 1.110223025e-16 | ordering_mean | yes |
| E4_detection muc_equal_attainable | light/lr | 0.9375099665 | 0.9375099665 | 0 | ordering_mean | yes |
| E4_detection muc_equal_score_only_stale_excluded | light/lr | 0.9144336568 | 0.9144336568 | 1.110223025e-16 | ordering_mean | yes |
| E4_detection episodes_stale_excluded | light/lr | 112878 | 112878 | 0 | exact | yes |
| E4_detection fa_episodes_stale_excluded | light/lr | 98461 | 98461 | 0 | exact | yes |
| E4_detection episodes | light/lr | 112878 | 112878 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | light/lr/pre_drift | 0.9203485484 | 0.9203485484 | 1.110223025e-16 | ordering_mean | yes |
| E4_subperiod episodes | light/lr/pre_drift | 79266 | 79266 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/lr/pre_drift | 69032 | 69032 | 0 | exact | yes |
| E4_subperiod events | light/lr/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | light/lr/drift | 0.9062728447 | 0.9062728447 | 1.110223025e-16 | ordering_mean | yes |
| E4_subperiod episodes | light/lr/drift | 33612 | 33612 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/lr/drift | 29429 | 29429 | 0 | exact | yes |
| E4_subperiod events | light/lr/drift | 14 | 14 | 0 | exact | yes |
| E4_detection muc_equal_score_only | light/dtree | 0.5181504768 | 0.5181504768 | 0 | ordering_mean | yes |
| E4_detection muc_equal_attainable | light/dtree | 0.7788507671 | 0.7788507671 | 0 | ordering_mean | yes |
| E4_detection muc_equal_score_only_stale_excluded | light/dtree | 0.5181504768 | 0.5181504768 | 0 | ordering_mean | yes |
| E4_detection episodes_stale_excluded | light/dtree | 78787 | 78787 | 0 | exact | yes |
| E4_detection fa_episodes_stale_excluded | light/dtree | 71318 | 71318 | 0 | exact | yes |
| E4_detection episodes | light/dtree | 78787 | 78787 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | light/dtree/pre_drift | 0.5386932984 | 0.5386932984 | 0 | ordering_mean | yes |
| E4_subperiod episodes | light/dtree/pre_drift | 63262 | 63262 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/dtree/pre_drift | 56894 | 56894 | 0 | exact | yes |
| E4_subperiod events | light/dtree/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | light/dtree/drift | 0.4429150564 | 0.4429150564 | 0 | ordering_mean | yes |
| E4_subperiod episodes | light/dtree/drift | 15525 | 15525 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/dtree/drift | 14424 | 14424 | 0 | exact | yes |
| E4_subperiod events | light/dtree/drift | 14 | 14 | 0 | exact | yes |
| E4_detection muc_equal_score_only | light/iforest | 0.8528870441 | 0.8528870441 | 0 | ordering_mean | yes |
| E4_detection muc_equal_attainable | light/iforest | 0.8798097218 | 0.8798097218 | 0 | ordering_mean | yes |
| E4_detection muc_equal_score_only_stale_excluded | light/iforest | 0.8528870441 | 0.8528870441 | 0 | ordering_mean | yes |
| E4_detection episodes_stale_excluded | light/iforest | 57802 | 57802 | 0 | exact | yes |
| E4_detection fa_episodes_stale_excluded | light/iforest | 49929 | 49929 | 0 | exact | yes |
| E4_detection episodes | light/iforest | 57802 | 57802 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | light/iforest/pre_drift | 0.8848132171 | 0.8848132171 | 0 | ordering_mean | yes |
| E4_subperiod episodes | light/iforest/pre_drift | 49307 | 49307 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/iforest/pre_drift | 42737 | 42737 | 0 | exact | yes |
| E4_subperiod events | light/iforest/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | light/iforest/drift | 0.7366938535 | 0.7366938535 | 0 | ordering_mean | yes |
| E4_subperiod episodes | light/iforest/drift | 8495 | 8495 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/iforest/drift | 7192 | 7192 | 0 | exact | yes |
| E4_subperiod events | light/iforest/drift | 14 | 14 | 0 | exact | yes |
| E4_detection muc_equal_score_only | light/hgb | 0.8509869926 | 0.8509869926 | 0 | ordering_mean | yes |
| E4_detection muc_equal_attainable | light/hgb | 0.9086756378 | 0.9086756378 | 0 | ordering_mean | yes |
| E4_detection muc_equal_score_only_stale_excluded | light/hgb | 0.8509869926 | 0.8509869926 | 0 | ordering_mean | yes |
| E4_detection episodes_stale_excluded | light/hgb | 47257 | 47257 | 0 | exact | yes |
| E4_detection fa_episodes_stale_excluded | light/hgb | 41885 | 41885 | 0 | exact | yes |
| E4_detection episodes | light/hgb | 47257 | 47257 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | light/hgb/pre_drift | 0.8235603082 | 0.8235603082 | 0 | ordering_mean | yes |
| E4_subperiod episodes | light/hgb/pre_drift | 29193 | 29193 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/hgb/pre_drift | 26706 | 26706 | 0 | exact | yes |
| E4_subperiod events | light/hgb/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | light/hgb/drift | 0.9062707595 | 0.9062707595 | 1.110223025e-16 | ordering_mean | yes |
| E4_subperiod episodes | light/hgb/drift | 18064 | 18064 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/hgb/drift | 15179 | 15179 | 0 | exact | yes |
| E4_subperiod events | light/hgb/drift | 14 | 14 | 0 | exact | yes |
| E4_detection muc_equal_score_only | light/pca | 0.8145023956 | 0.8145023956 | 0 | ordering_mean | yes |
| E4_detection muc_equal_attainable | light/pca | 0.8942771007 | 0.8942771007 | 0 | ordering_mean | yes |
| E4_detection muc_equal_score_only_stale_excluded | light/pca | 0.8145023956 | 0.8145023956 | 0 | ordering_mean | yes |
| E4_detection episodes_stale_excluded | light/pca | 9007 | 9007 | 0 | exact | yes |
| E4_detection fa_episodes_stale_excluded | light/pca | 6875 | 6875 | 0 | exact | yes |
| E4_detection episodes | light/pca | 9007 | 9007 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | light/pca/pre_drift | 0.7967228327 | 0.7967228327 | 0 | ordering_mean | yes |
| E4_subperiod episodes | light/pca/pre_drift | 7216 | 7216 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/pca/pre_drift | 5311 | 5311 | 0 | exact | yes |
| E4_subperiod events | light/pca/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | light/pca/drift | 0.861968573 | 0.861968573 | 0 | ordering_mean | yes |
| E4_subperiod episodes | light/pca/drift | 1791 | 1791 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/pca/drift | 1564 | 1564 | 0 | exact | yes |
| E4_subperiod events | light/pca/drift | 14 | 14 | 0 | exact | yes |
| E4_detection muc_equal_score_only | light/ae | 0.8798188607 | 0.8798188607 | 0 | ordering_mean | yes |
| E4_detection muc_equal_attainable | light/ae | 0.8942421207 | 0.8942421207 | 0 | ordering_mean | yes |
| E4_detection muc_equal_score_only_stale_excluded | light/ae | 0.8798188607 | 0.8798188607 | 0 | ordering_mean | yes |
| E4_detection episodes_stale_excluded | light/ae | 68273 | 68273 | 0 | exact | yes |
| E4_detection fa_episodes_stale_excluded | light/ae | 60728 | 60728 | 0 | exact | yes |
| E4_detection episodes | light/ae | 68273 | 68273 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | light/ae/pre_drift | 0.882356752 | 0.882356752 | 0 | ordering_mean | yes |
| E4_subperiod episodes | light/ae/pre_drift | 61744 | 61744 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/ae/pre_drift | 54749 | 54749 | 0 | exact | yes |
| E4_subperiod events | light/ae/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod muc_equal_score_only | light/ae/drift | 0.8706157145 | 0.8706157145 | 0 | ordering_mean | yes |
| E4_subperiod episodes | light/ae/drift | 6529 | 6529 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/ae/drift | 5979 | 5979 | 0 | exact | yes |
| E4_subperiod events | light/ae/drift | 14 | 14 | 0 | exact | yes |
| E3_channel_rows row count | primary | 5568 | 5568 | 0 | exact | yes |
| E3_summary row count | primary | 96 | 96 | 0 | exact | yes |
| E3 channel rows: count | primary/lr/native/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/native/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/native/all | 58 values | 58 values | 8.326672685e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/native/all | 58 values | 58 values | 9.107298249e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/native/all | 58 values | 58 values | 1.98105421e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/native/all | 58 values | 58 values | 1.210078045e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/native/all | 58 values | 58 values | 5.386316393e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/native/all | 58 values | 58 values | 1.65210727e-15 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/native/all | 39868 | 39868 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/native/all | 38925 | 38925 | 0 | exact | yes |
| E3_summary n_events | primary/lr/native/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/native/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/native/all | channel_21 | channel_21 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/native/all | 0.6147093789 | 0.6147093789 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/native/all | 0.9513296538 | 0.9513296538 | 1.110223025e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/native/all | 0.004264927245 | 0.004264927245 | 1.047772979e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/native/all | -0.0005017561465 | -0.0005017561465 | 1.120956626e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/native/all | -0.02334737601 | -0.02334737601 | 6.591949209e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/native/all | 3.44543587e-07 | 3.44543587e-07 | 5.29395592e-23 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/native/all | -0.2405426256 | -0.2405426256 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/native/all | -0.2405426256 | -0.2405426256 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/native/all | -0.2405426256 | -0.2405426256 | 0 | spearman | yes |
| E3 channel rows: count | primary/lr/native/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/native/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/native/stale_excluded | 58 values | 58 values | 8.326672685e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/native/stale_excluded | 58 values | 58 values | 9.204876444e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/native/stale_excluded | 58 values | 58 values | 1.845745778e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/native/stale_excluded | 58 values | 58 values | 1.313836193e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/native/stale_excluded | 58 values | 58 values | 1.412715431e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/native/stale_excluded | 58 values | 58 values | 5.421010862e-16 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/native/stale_excluded | 39853 | 39853 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/native/stale_excluded | 38925 | 38925 | 0 | exact | yes |
| E3_summary n_events | primary/lr/native/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/native/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/native/stale_excluded | channel_21 | channel_21 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/native/stale_excluded | 0.5762507572 | 0.5762507572 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/native/stale_excluded | 0.9533249686 | 0.9533249686 | 1.33226763e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/native/stale_excluded | 0.004265997491 | 0.004265997491 | 1.153591112e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/native/stale_excluded | -0.0005018820577 | -0.0005018820577 | 1.306463618e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/native/stale_excluded | -0.02060256884 | -0.02060256884 | 1.734723476e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/native/stale_excluded | 0.0003434669112 | 0.0003434669112 | 5.15538133e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/native/stale_excluded | -0.2355167722 | -0.2355167722 | 2.775557562e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/native/stale_excluded | -0.2355167722 | -0.2355167722 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/native/stale_excluded | -0.2355167722 | -0.2355167722 | 2.775557562e-17 | spearman | yes |
| E3 channel rows: count | primary/lr/native/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/native/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/native/pre_drift | 58 values | 58 values | 8.326672685e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/native/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/native/pre_drift | 58 values | 58 values | 1.306246777e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/native/pre_drift | 58 values | 58 values | 2.183366335e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/native/pre_drift | 58 values | 58 values | 5.290906602e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/native/pre_drift | 58 values | 58 values | 9.852687242e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/native/pre_drift | 35423 | 35423 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/native/pre_drift | 34789 | 34789 | 0 | exact | yes |
| E3_summary n_events | primary/lr/native/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/native/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/native/pre_drift | channel_23 | channel_23 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/native/pre_drift | 0.7044713685 | 0.7044713685 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/native/pre_drift | 0.9548277809 | 0.9548277809 | 1.998401444e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/native/pre_drift | 0.003105590062 | 0.003105590062 | 2.057815723e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/native/pre_drift | -1.110223025e-16 | -2.220446049e-15 | 2.109423747e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/native/pre_drift | -0.01339172289 | -0.01339172289 | 9.887923813e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/native/pre_drift | 0.00133962599 | 0.00133962599 | 1.409462824e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/native/pre_drift | -0.04879681466 | -0.04879681466 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/native/pre_drift | -0.04879681466 | -0.04879681466 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/native/pre_drift | -0.04879681466 | -0.04879681466 | 0 | spearman | yes |
| E3 channel rows: count | primary/lr/native/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/native/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/native/drift | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/native/drift | 58 values | 58 values | 8.326672685e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/native/drift | 58 values | 58 values | 8.67361738e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/native/drift | 58 values | 58 values | 8.760353554e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/native/drift | 58 values | 58 values | 9.974659987e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/native/drift | 58 values | 58 values | 9.432558901e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/native/drift | 4445 | 4445 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/native/drift | 4136 | 4136 | 0 | exact | yes |
| E3_summary n_events | primary/lr/native/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/native/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/native/drift | channel_14 | channel_14 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/native/drift | 0.3125234346 | 0.3125234346 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/native/drift | 0.9324324324 | 0.9324324324 | 1.110223025e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/native/drift | 0.01351351351 | 0.01351351351 | 8.67361738e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/native/drift | 0.002252252252 | 0.002252252252 | 2.905661822e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/native/drift | -0.02378274144 | -0.02378274144 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/native/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/native/drift | 0.04130410235 | 0.04130410235 | 9.020562075e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/native/drift | 0.04130410235 | 0.04130410235 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/native/drift | 0.04130410235 | 0.04130410235 | 9.020562075e-17 | spearman | yes |
| E3 channel rows: count | primary/lr/occlusion/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/occlusion/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/occlusion/all | 58 values | 58 values | 8.847089727e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/occlusion/all | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/occlusion/all | 58 values | 58 values | 3.694961004e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/occlusion/all | 58 values | 58 values | 2.088390225e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/occlusion/all | 58 values | 58 values | 3.17389344e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/occlusion/all | 58 values | 58 values | 2.839335754e-15 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/occlusion/all | 20000 | 20000 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/occlusion/all | 19566 | 19566 | 0 | exact | yes |
| E3_summary n_events | primary/lr/occlusion/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/occlusion/all | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/occlusion/all | channel_21 | channel_21 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/occlusion/all | 0.3784340659 | 0.3784340659 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/occlusion/all | 0.9465 | 0.9465 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/occlusion/all | 0.0045 | 0.0045 | 2.602085214e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/occlusion/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/occlusion/all | -0.02335164835 | -0.02335164835 | 3.469446952e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/occlusion/all | 0.00206043956 | 0.00206043956 | 5.290906602e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/occlusion/all | -0.1220896283 | -0.1332296939 | 0.01114006568 | spearman | NO |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/occlusion/all | -0.1427923926 | -0.1427923926 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/occlusion/all | -0.1220896283 | -0.1220896283 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/lr/occlusion/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/occlusion/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/occlusion/stale_excluded | 58 values | 58 values | 8.847089727e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/occlusion/stale_excluded | 58 values | 58 values | 9.9312919e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/occlusion/stale_excluded | 58 values | 58 values | 1.316655118e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/occlusion/stale_excluded | 58 values | 58 values | 1.57209315e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/occlusion/stale_excluded | 58 values | 58 values | 4.762900144e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/occlusion/stale_excluded | 58 values | 58 values | 1.204765454e-15 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/occlusion/stale_excluded | 19993 | 19993 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/occlusion/stale_excluded | 19566 | 19566 | 0 | exact | yes |
| E3_summary n_events | primary/lr/occlusion/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/occlusion/stale_excluded | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/occlusion/stale_excluded | channel_21 | channel_21 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/occlusion/stale_excluded | 0.3502933444 | 0.3502933444 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/occlusion/stale_excluded | 0.947973987 | 0.947973987 | 1.665334537e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/occlusion/stale_excluded | 0.004502251126 | 0.004502251126 | 1.470178146e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/occlusion/stale_excluded | -1.110223025e-16 | -1.665334537e-15 | 1.554312234e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/occlusion/stale_excluded | -0.02335171706 | -0.02335171706 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/occlusion/stale_excluded | 0.002060473913 | 0.002060473913 | 6.245004514e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/occlusion/stale_excluded | -0.1403207077 | -0.1403207077 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/occlusion/stale_excluded | -0.1403207077 | -0.1403207077 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/occlusion/stale_excluded | -0.1403207077 | -0.1403207077 | 0 | spearman | yes |
| E3 channel rows: count | primary/lr/occlusion/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/occlusion/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/occlusion/pre_drift | 58 values | 58 values | 9.063930162e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/occlusion/pre_drift | 58 values | 58 values | 9.345822727e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/occlusion/pre_drift | 58 values | 58 values | 2.07603032e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/occlusion/pre_drift | 58 values | 58 values | 2.178595845e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/occlusion/pre_drift | 58 values | 58 values | 4.204319184e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/occlusion/pre_drift | 58 values | 58 values | 1.204548614e-15 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/occlusion/pre_drift | 17781 | 17781 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/occlusion/pre_drift | 17507 | 17507 | 0 | exact | yes |
| E3_summary n_events | primary/lr/occlusion/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/occlusion/pre_drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/occlusion/pre_drift | channel_21 | channel_21 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/occlusion/pre_drift | 0.4214329903 | 0.4214329903 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/occlusion/pre_drift | 0.9533183352 | 0.9533183352 | 2.109423747e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/occlusion/pre_drift | 0.00449943757 | 0.00449943757 | 2.119832088e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/occlusion/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/occlusion/pre_drift | -0.02500020086 | -0.02500020086 | 2.775557562e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/occlusion/pre_drift | 0.003125225964 | 0.003125225964 | 4.33680869e-18 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/occlusion/pre_drift | -0.04199487217 | -0.0381148451 | 0.00388002707 | spearman | NO |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/occlusion/pre_drift | -0.05000598093 | -0.05000598093 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/occlusion/pre_drift | -0.04199487217 | -0.04199487217 | 0 | spearman | yes |
| E3 channel rows: count | primary/lr/occlusion/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/occlusion/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/occlusion/drift | 58 values | 58 values | 5.551115123e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/occlusion/drift | 58 values | 58 values | 9.020562075e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/occlusion/drift | 58 values | 58 values | 8.67361738e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/occlusion/drift | 58 values | 58 values | 8.67361738e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/occlusion/drift | 58 values | 58 values | 9.194034423e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/occlusion/drift | 58 values | 58 values | 9.757819552e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/occlusion/drift | 2219 | 2219 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/occlusion/drift | 2059 | 2059 | 0 | exact | yes |
| E3_summary n_events | primary/lr/occlusion/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/occlusion/drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/occlusion/drift | channel_46 | channel_46 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/occlusion/drift | 0.2233417026 | 0.2233417026 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/occlusion/drift | 0.92760181 | 0.92760181 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/occlusion/drift | 0.004524886878 | 0.004524886878 | 3.816391647e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/occlusion/drift | -0.004524886878 | -0.004524886878 | 3.816391647e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/occlusion/drift | -0.02371295521 | -0.02371295521 | 4.857225733e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/occlusion/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/occlusion/drift | -0.1218009908 | -0.1218009908 | 1.387778781e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/occlusion/drift | -0.1218009908 | -0.1218009908 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/occlusion/drift | -0.1218009908 | -0.1218009908 | 1.387778781e-17 | spearman | yes |
| E3 channel rows: count | primary/lr/raw/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/raw/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/raw/all | 58 values | 58 values | 9.36750677e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/raw/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/raw/all | 58 values | 58 values | 1.985391018e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/raw/all | 58 values | 58 values | 1.210078045e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/raw/all | 58 values | 58 values | 5.290635551e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/raw/all | 58 values | 58 values | 1.65210727e-15 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/raw/all | 39868 | 39868 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/raw/all | 38925 | 38925 | 0 | exact | yes |
| E3_summary n_events | primary/lr/raw/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/raw/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/raw/all | channel_21 | channel_21 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/raw/all | 0.6147093789 | 0.6147093789 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/raw/all | 0.9513296538 | 0.9513296538 | 1.110223025e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/raw/all | 0.001254390366 | 0.001254390366 | 1.055796076e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/raw/all | -0.0005017561465 | -0.0005017561465 | 1.120956626e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/raw/all | -2.220446049e-16 | -2.220446049e-16 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/raw/all | 0.004120741303 | 0.004120741303 | 7.54604712e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/raw/all | 0.05214601869 | 0.05214601869 | 6.938893904e-18 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/raw/all | 0.05214601869 | 0.05214601869 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/raw/all | 0.05214601869 | 0.05214601869 | 6.938893904e-18 | spearman | yes |
| E3 channel rows: count | primary/lr/raw/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/raw/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/raw/stale_excluded | 58 values | 58 values | 9.36750677e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/raw/stale_excluded | 58 values | 58 values | 9.020562075e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/raw/stale_excluded | 58 values | 58 values | 1.837289001e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/raw/stale_excluded | 58 values | 58 values | 1.313836193e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/raw/stale_excluded | 58 values | 58 values | 1.419979585e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/raw/stale_excluded | 58 values | 58 values | 5.373305967e-16 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/raw/stale_excluded | 39853 | 39853 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/raw/stale_excluded | 38925 | 38925 | 0 | exact | yes |
| E3_summary n_events | primary/lr/raw/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/raw/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/raw/stale_excluded | channel_21 | channel_21 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/raw/stale_excluded | 0.5762507572 | 0.5762507572 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/raw/stale_excluded | 0.9533249686 | 0.9533249686 | 1.33226763e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/raw/stale_excluded | 0.001254705144 | 0.001254705144 | 1.15294059e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/raw/stale_excluded | -0.0005018820577 | -0.0005018820577 | 1.306463618e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/raw/stale_excluded | 1.110223025e-16 | 1.110223025e-16 | 2.465190329e-32 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/raw/stale_excluded | 0.004120913588 | 0.004120913588 | 8.760353554e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/raw/stale_excluded | 0.01848131068 | 0.01848131068 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/raw/stale_excluded | 0.01848131068 | 0.01848131068 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/raw/stale_excluded | 0.01848131068 | 0.01848131068 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/lr/raw/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/raw/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/raw/pre_drift | 58 values | 58 values | 9.229270993e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/raw/pre_drift | 58 values | 58 values | 8.847089727e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/raw/pre_drift | 58 values | 58 values | 1.306246777e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/raw/pre_drift | 58 values | 58 values | 2.183366335e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/raw/pre_drift | 58 values | 58 values | 5.160802341e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/raw/pre_drift | 58 values | 58 values | 9.852687242e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/raw/pre_drift | 35423 | 35423 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/raw/pre_drift | 34789 | 34789 | 0 | exact | yes |
| E3_summary n_events | primary/lr/raw/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/raw/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/raw/pre_drift | channel_41 | channel_41 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/raw/pre_drift | 0.7044713685 | 0.7044713685 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/raw/pre_drift | 0.9548277809 | 0.9548277809 | 1.998401444e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/raw/pre_drift | 0.001693958216 | 0.001693958216 | 2.020736009e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/raw/pre_drift | -1.110223025e-16 | -2.220446049e-15 | 2.109423747e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/raw/pre_drift | -0.002678344578 | -0.002678344578 | 6.418476861e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/raw/pre_drift | 0.002678344578 | 0.002678344578 | 9.107298249e-18 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/raw/pre_drift | 0.1769545769 | 0.1769545769 | 2.775557562e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/raw/pre_drift | 0.1769545769 | 0.1769545769 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/raw/pre_drift | 0.1769545769 | 0.1769545769 | 2.775557562e-17 | spearman | yes |
| E3 channel rows: count | primary/lr/raw/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/raw/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/raw/drift | 58 values | 58 values | 9.204876444e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/raw/drift | 58 values | 58 values | 8.326672685e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/raw/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/raw/drift | 58 values | 58 values | 8.760353554e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/raw/drift | 58 values | 58 values | 9.974659987e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/raw/drift | 58 values | 58 values | 9.974659987e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/raw/drift | 4445 | 4445 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/raw/drift | 4136 | 4136 | 0 | exact | yes |
| E3_summary n_events | primary/lr/raw/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/raw/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/raw/drift | channel_25 | channel_25 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/raw/drift | 0.3125234346 | 0.3125234346 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/raw/drift | 0.9324324324 | 0.9324324324 | 1.110223025e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/raw/drift | 0.006756756757 | 0.006756756757 | 8.760353554e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/raw/drift | 0.002252252252 | 0.002252252252 | 2.905661822e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/raw/drift | -0.02378274144 | -0.02378274144 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/raw/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/raw/drift | 0.2393006197 | 0.2393006197 | 8.326672685e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/raw/drift | 0.2393006197 | 0.2393006197 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/raw/drift | 0.2393006197 | 0.2393006197 | 8.326672685e-17 | spearman | yes |
| E3 channel rows: count | primary/lr/feature/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/feature/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/feature/all | 58 values | 58 values | 9.540979118e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/feature/all | 58 values | 58 values | 8.153200337e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/feature/all | 58 values | 58 values | 1.952864953e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/feature/all | 58 values | 58 values | 1.210078045e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/feature/all | 58 values | 58 values | 5.290635551e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/feature/all | 58 values | 58 values | 1.65210727e-15 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/feature/all | 39868 | 39868 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/feature/all | 38925 | 38925 | 0 | exact | yes |
| E3_summary n_events | primary/lr/feature/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/feature/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/feature/all | channel_29 | channel_29 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/feature/all | 0.6147093789 | 0.6147093789 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/feature/all | 0.9513296538 | 0.9513296538 | 1.110223025e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/feature/all | 0.001003512293 | 0.001003512293 | 1.066638097e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/feature/all | -0.0002508780733 | -0.0002508780733 | 1.210078045e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/feature/all | -0.04189140096 | -0.04189140096 | 6.245004514e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/feature/all | 0.004120810212 | 0.004120810212 | 7.459310947e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/feature/all | 0.009033291283 | 0.009033291283 | 3.6429193e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/feature/all | 0.009033291283 | 0.009033291283 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/feature/all | 0.009033291283 | 0.009033291283 | 3.6429193e-17 | spearman | yes |
| E3 channel rows: count | primary/lr/feature/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/feature/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/feature/stale_excluded | 58 values | 58 values | 9.540979118e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/feature/stale_excluded | 58 values | 58 values | 9.020562075e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/feature/stale_excluded | 58 values | 58 values | 1.859623566e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/feature/stale_excluded | 58 values | 58 values | 1.313836193e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/feature/stale_excluded | 58 values | 58 values | 1.419979585e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/feature/stale_excluded | 58 values | 58 values | 5.408000436e-16 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/feature/stale_excluded | 39853 | 39853 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/feature/stale_excluded | 38925 | 38925 | 0 | exact | yes |
| E3_summary n_events | primary/lr/feature/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/feature/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/feature/stale_excluded | channel_29 | channel_29 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/feature/stale_excluded | 0.5762507572 | 0.5762507572 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/feature/stale_excluded | 0.9533249686 | 0.9533249686 | 1.33226763e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/feature/stale_excluded | 0.001003764115 | 0.001003764115 | 1.206717018e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/feature/stale_excluded | -0.0002509410289 | -0.0002509410289 | 1.25284982e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/feature/stale_excluded | -0.04189441527 | -0.04189441527 | 9.020562075e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/feature/stale_excluded | 0.004464449434 | 0.004464449434 | 6.938893904e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/feature/stale_excluded | 0.03454722408 | 0.03454722408 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/feature/stale_excluded | 0.03454722408 | 0.03454722408 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/feature/stale_excluded | 0.03454722408 | 0.03454722408 | 0 | spearman | yes |
| E3 channel rows: count | primary/lr/feature/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/feature/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/feature/pre_drift | 58 values | 58 values | 9.23740251e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/feature/pre_drift | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/feature/pre_drift | 58 values | 58 values | 1.306246777e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/feature/pre_drift | 58 values | 58 values | 2.183366335e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/feature/pre_drift | 58 values | 58 values | 5.160802341e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/feature/pre_drift | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/feature/pre_drift | 35423 | 35423 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/feature/pre_drift | 34789 | 34789 | 0 | exact | yes |
| E3_summary n_events | primary/lr/feature/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/feature/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/feature/pre_drift | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/feature/pre_drift | 0.7044713685 | 0.7044713685 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/feature/pre_drift | 0.9548277809 | 0.9548277809 | 1.998401444e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/feature/pre_drift | 0.003670242801 | 0.003670242801 | 2.095112278e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/feature/pre_drift | -1.110223025e-16 | -2.220446049e-15 | 2.109423747e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/feature/pre_drift | -0.03214205056 | -0.03214205056 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/feature/pre_drift | 0.003571831861 | 0.003571831861 | 3.903127821e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/feature/pre_drift | -0.1307692168 | -0.1307692168 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/feature/pre_drift | -0.1307692168 | -0.1307692168 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/feature/pre_drift | -0.1307692168 | -0.1307692168 | 0 | spearman | yes |
| E3 channel rows: count | primary/lr/feature/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/lr/feature/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/lr/feature/drift | 58 values | 58 values | 9.627715292e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/lr/feature/drift | 58 values | 58 values | 9.020562075e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/lr/feature/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/lr/feature/drift | 58 values | 58 values | 8.760353554e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/lr/feature/drift | 58 values | 58 values | 9.974659987e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/lr/feature/drift | 58 values | 58 values | 9.974659987e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/lr/feature/drift | 4445 | 4445 | 0 | exact | yes |
| E3_summary n_fa | primary/lr/feature/drift | 4136 | 4136 | 0 | exact | yes |
| E3_summary n_events | primary/lr/feature/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/lr/feature/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/lr/feature/drift | channel_34 | channel_34 |  | exact | yes |
| E3_summary muc_score_only | primary/lr/feature/drift | 0.3125234346 | 0.3125234346 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/lr/feature/drift | 0.9324324324 | 0.9324324324 | 1.110223025e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/lr/feature/drift | 0.01351351351 | 0.01351351351 | 8.67361738e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/lr/feature/drift | 0.003378378378 | 0.003378378378 | 4.380176777e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/lr/feature/drift | -0.05652418448 | -0.05652418448 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/lr/feature/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/lr/feature/drift | 0.3117719471 | 0.3117719471 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/lr/feature/drift | 0.3117719471 | 0.3117719471 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/lr/feature/drift | 0.3117719471 | 0.3117719471 | 0 | spearman | yes |
| E3 channel rows: count | primary/dtree/native/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/native/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/native/all | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/native/all | 58 values | 58 values | 9.971949481e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/native/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/native/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/native/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/native/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/native/all | 86 | 86 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/native/all | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/native/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/native/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/native/all | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/native/all | 0.06500447227 | 0.06500447227 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/native/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/native/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/native/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/native/all | -0.04146115512 | -0.04146115512 | 2.775557562e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/native/all | -0.0001868770764 | -0.0001868770764 | 6.204346932e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/native/all | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/native/all | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/native/all | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/native/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/native/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/native/stale_excluded | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/native/stale_excluded | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/native/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/native/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/native/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/native/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/native/stale_excluded | 85 | 85 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/native/stale_excluded | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/native/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/native/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/native/stale_excluded | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/native/stale_excluded | 0.06484970911 | 0.06484970911 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/native/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/native/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/native/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/native/stale_excluded | -0.04141725921 | -0.04141725921 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/native/stale_excluded | -0.000206043956 | -0.000206043956 | 6.226030975e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/native/stale_excluded | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/native/stale_excluded | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/native/stale_excluded | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/native/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/native/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/native/pre_drift | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/native/pre_drift | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/native/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/native/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/native/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/native/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/native/pre_drift | 63 | 63 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/native/pre_drift | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/native/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/native/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/native/pre_drift | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/native/pre_drift | 0.07965589569 | 0.07965589569 | 6.938893904e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/native/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/native/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/native/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/native/pre_drift | -0.04898696145 | -0.04898696145 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/native/pre_drift | -0.0009974489796 | -0.0009974489796 | 4.315124646e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/native/pre_drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/native/pre_drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/native/pre_drift | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/native/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/native/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/native/drift | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/native/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/native/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/native/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/native/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/native/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/native/drift | 23 | 23 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/native/drift | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/native/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/native/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/native/drift | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/native/drift | 0.08953416149 | 0.08953416149 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/native/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/native/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/native/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/native/drift | -0.04450310559 | -0.04450310559 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/native/drift | 0.0258126294 | 0.0258126294 | 2.428612866e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/native/drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/native/drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/native/drift | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/occlusion/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/occlusion/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/occlusion/all | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/occlusion/all | 58 values | 58 values | 9.898765835e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/occlusion/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/occlusion/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/occlusion/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/occlusion/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/occlusion/all | 86 | 86 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/occlusion/all | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/occlusion/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/occlusion/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/occlusion/all | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/occlusion/all | 0.06500447227 | 0.06500447227 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/occlusion/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/occlusion/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/occlusion/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/occlusion/all | -0.04161449016 | -0.04161449016 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/occlusion/all | 0.000726744186 | 0.000726744186 | 5.963111949e-18 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/occlusion/all | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/occlusion/all | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/occlusion/all | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/occlusion/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/occlusion/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/occlusion/stale_excluded | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/occlusion/stale_excluded | 58 values | 58 values | 9.86623977e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/occlusion/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/occlusion/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/occlusion/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/occlusion/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/occlusion/stale_excluded | 85 | 85 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/occlusion/stale_excluded | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/occlusion/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/occlusion/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/occlusion/stale_excluded | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/occlusion/stale_excluded | 0.06484970911 | 0.06484970911 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/occlusion/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/occlusion/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/occlusion/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/occlusion/stale_excluded | -0.04158532644 | -0.04158532644 | 6.938893904e-18 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/occlusion/stale_excluded | 0.0007288299935 | 0.0007288299935 | 6.494371013e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/occlusion/stale_excluded | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/occlusion/stale_excluded | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/occlusion/stale_excluded | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/occlusion/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/occlusion/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/occlusion/pre_drift | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/occlusion/pre_drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/occlusion/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/occlusion/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/occlusion/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/occlusion/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/occlusion/pre_drift | 63 | 63 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/occlusion/pre_drift | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/occlusion/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/occlusion/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/occlusion/pre_drift | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/occlusion/pre_drift | 0.07965589569 | 0.07965589569 | 6.938893904e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/occlusion/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/occlusion/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/occlusion/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/occlusion/pre_drift | -0.04942063492 | -0.04942063492 | 6.938893904e-18 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/occlusion/pre_drift | 0.0001252834467 | 0.0001252834467 | 1.146543797e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/occlusion/pre_drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/occlusion/pre_drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/occlusion/pre_drift | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/occlusion/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/occlusion/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/occlusion/drift | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/occlusion/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/occlusion/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/occlusion/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/occlusion/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/occlusion/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/occlusion/drift | 23 | 23 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/occlusion/drift | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/occlusion/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/occlusion/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/occlusion/drift | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/occlusion/drift | 0.08953416149 | 0.08953416149 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/occlusion/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/occlusion/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/occlusion/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/occlusion/drift | -0.01543478261 | -0.01543478261 | 5.724587471e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/occlusion/drift | -0.0136878882 | -0.0136878882 | 6.938893904e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/occlusion/drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/occlusion/drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/occlusion/drift | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/raw/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/raw/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/raw/all | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/raw/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/raw/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/raw/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/raw/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/raw/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/raw/all | 86 | 86 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/raw/all | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/raw/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/raw/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/raw/all | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/raw/all | 0.06500447227 | 0.06500447227 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/raw/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/raw/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/raw/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/raw/all | -0.04896818298 | -0.04896818298 | 9.020562075e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/raw/all | -0.02539292103 | -0.02539292103 | 1.734723476e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/raw/all | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/raw/all | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/raw/all | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/raw/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/raw/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/raw/stale_excluded | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/raw/stale_excluded | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/raw/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/raw/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/raw/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/raw/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/raw/stale_excluded | 85 | 85 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/raw/stale_excluded | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/raw/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/raw/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/raw/stale_excluded | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/raw/stale_excluded | 0.06484970911 | 0.06484970911 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/raw/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/raw/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/raw/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/raw/stale_excluded | -0.04901260504 | -0.04901260504 | 9.020562075e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/raw/stale_excluded | -0.02541855204 | -0.02541855204 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/raw/stale_excluded | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/raw/stale_excluded | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/raw/stale_excluded | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/raw/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/raw/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/raw/pre_drift | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/raw/pre_drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/raw/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/raw/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/raw/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/raw/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/raw/pre_drift | 63 | 63 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/raw/pre_drift | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/raw/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/raw/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/raw/pre_drift | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/raw/pre_drift | 0.07965589569 | 0.07965589569 | 6.938893904e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/raw/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/raw/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/raw/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/raw/pre_drift | -0.0624223356 | -0.0624223356 | 2.081668171e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/raw/pre_drift | -0.03685544218 | -0.03685544218 | 3.469446952e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/raw/pre_drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/raw/pre_drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/raw/pre_drift | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/raw/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/raw/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/raw/drift | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/raw/drift | 58 values | 58 values | 8.847089727e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/raw/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/raw/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/raw/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/raw/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/raw/drift | 23 | 23 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/raw/drift | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/raw/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/raw/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/raw/drift | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/raw/drift | 0.08953416149 | 0.08953416149 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/raw/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/raw/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/raw/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/raw/drift | -0.04450310559 | -0.04450310559 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/raw/drift | -0.03052795031 | -0.03052795031 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/raw/drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/raw/drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/raw/drift | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/feature/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/feature/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/feature/all | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/feature/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/feature/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/feature/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/feature/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/feature/all | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/feature/all | 86 | 86 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/feature/all | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/feature/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/feature/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/feature/all | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/feature/all | 0.06500447227 | 0.06500447227 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/feature/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/feature/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/feature/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/feature/all | -0.02826795298 | -0.02826795298 | 1.040834086e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/feature/all | -0.009851776131 | -0.009851776131 | 3.469446952e-18 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/feature/all | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/feature/all | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/feature/all | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/feature/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/feature/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/feature/stale_excluded | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/feature/stale_excluded | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/feature/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/feature/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/feature/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/feature/stale_excluded | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/feature/stale_excluded | 85 | 85 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/feature/stale_excluded | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/feature/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/feature/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/feature/stale_excluded | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/feature/stale_excluded | 0.06484970911 | 0.06484970911 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/feature/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/feature/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/feature/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/feature/stale_excluded | -0.02832740789 | -0.02832740789 | 6.938893904e-18 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/feature/stale_excluded | -0.009823852618 | -0.009823852618 | 5.204170428e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/feature/stale_excluded | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/feature/stale_excluded | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/feature/stale_excluded | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/feature/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/feature/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/feature/pre_drift | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/feature/pre_drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/feature/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/feature/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/feature/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/feature/pre_drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/feature/pre_drift | 63 | 63 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/feature/pre_drift | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/feature/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/feature/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/feature/pre_drift | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/feature/pre_drift | 0.07965589569 | 0.07965589569 | 6.938893904e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/feature/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/feature/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/feature/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/feature/pre_drift | -0.04150396825 | -0.04150396825 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/feature/pre_drift | -0.02225793651 | -0.02225793651 | 9.36750677e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/feature/pre_drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/feature/pre_drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/feature/pre_drift | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/dtree/feature/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/dtree/feature/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/dtree/feature/drift | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/dtree/feature/drift | 58 values | 58 values | 8.847089727e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/dtree/feature/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/dtree/feature/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/dtree/feature/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/dtree/feature/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3_summary n_episodes | primary/dtree/feature/drift | 23 | 23 | 0 | exact | yes |
| E3_summary n_fa | primary/dtree/feature/drift | 0 | 0 | 0 | exact | yes |
| E3_summary n_events | primary/dtree/feature/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/dtree/feature/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/dtree/feature/drift | channel_12 | channel_12 |  | exact | yes |
| E3_summary muc_score_only | primary/dtree/feature/drift | 0.08953416149 | 0.08953416149 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/dtree/feature/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/dtree/feature/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/dtree/feature/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/dtree/feature/drift | -0.04450310559 | -0.04450310559 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/dtree/feature/drift | -0.004648033126 | -0.004648033126 | 7.112366252e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/dtree/feature/drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/dtree/feature/drift | NaN | NaN |  | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/dtree/feature/drift | NaN | NaN |  | spearman | yes |
| E3 channel rows: count | primary/iforest/native/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/native/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/native/all | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/native/all | 58 values | 58 values | 9.757819552e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/native/all | 58 values | 58 values | 4.163336342e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/native/all | 58 values | 58 values | 6.245004514e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/native/all | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/native/all | 58 values | 58 values | 8.760353554e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/native/all | 20000 | 20000 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/native/all | 17772 | 17772 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/native/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/native/all | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/native/all | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/native/all | 0.4038461538 | 0.4038461538 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/native/all | 0.8025 | 0.8025 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/native/all | 0.0115 | 0.0115 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/native/all | 0.0015 | 0.0015 | 5.681219384e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/native/all | -0.01923076923 | -0.01923076923 | 6.245004514e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/native/all | 0.001717032967 | 0.001717032967 | 8.868773771e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/native/all | 0.2639431046 | 0.2639431046 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/native/all | 0.2639431046 | 0.2639431046 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/native/all | 0.2639431046 | 0.2639431046 | 0 | spearman | yes |
| E3 channel rows: count | primary/iforest/native/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/native/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/native/stale_excluded | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/native/stale_excluded | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/native/stale_excluded | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/native/stale_excluded | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/native/stale_excluded | 58 values | 58 values | 6.722053469e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/native/stale_excluded | 58 values | 58 values | 9.925870889e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/native/stale_excluded | 19945 | 19945 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/native/stale_excluded | 17772 | 17772 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/native/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/native/stale_excluded | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/native/stale_excluded | channel_65 | channel_65 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/native/stale_excluded | 0.3866856383 | 0.3866856383 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/native/stale_excluded | 0.8124373119 | 0.8124373119 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/native/stale_excluded | 0.009528585757 | 0.009528585757 | 9.020562075e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/native/stale_excluded | 0.001253761284 | 0.001253761284 | 7.329206686e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/native/stale_excluded | -0.02060336254 | -0.02060336254 | 9.020562075e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/native/stale_excluded | 3.443535657e-07 | 3.443535657e-07 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/native/stale_excluded | 0.1783931968 | 0.1783931968 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/native/stale_excluded | 0.1783931968 | 0.1783931968 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/native/stale_excluded | 0.1783931968 | 0.1783931968 | 0 | spearman | yes |
| E3 channel rows: count | primary/iforest/native/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/native/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/native/pre_drift | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/native/pre_drift | 58 values | 58 values | 9.985502009e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/native/pre_drift | 58 values | 58 values | 9.801187639e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/native/pre_drift | 58 values | 58 values | 9.9312919e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/native/pre_drift | 58 values | 58 values | 9.324138683e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/native/pre_drift | 58 values | 58 values | 9.9312919e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/native/pre_drift | 14248 | 14248 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/native/pre_drift | 12667 | 12667 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/native/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/native/pre_drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/native/pre_drift | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/native/pre_drift | 0.3902081495 | 0.3902081495 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/native/pre_drift | 0.8595505618 | 0.8595505618 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/native/pre_drift | 0.006320224719 | 0.006320224719 | 9.714451465e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/native/pre_drift | -0.002457865169 | -0.002457865169 | 9.714451465e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/native/pre_drift | -0.02231616467 | -0.02231616467 | 4.510281038e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/native/pre_drift | -0.002231892195 | -0.002231892195 | 5.160802341e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/native/pre_drift | -0.04831971248 | -0.04831971248 | 6.938893904e-18 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/native/pre_drift | -0.04831971248 | -0.04831971248 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/native/pre_drift | -0.04831971248 | -0.04831971248 | 6.938893904e-18 | spearman | yes |
| E3 channel rows: count | primary/iforest/native/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/native/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/native/drift | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/native/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/native/drift | 58 values | 58 values | 9.194034423e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/native/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/native/drift | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/native/drift | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/native/drift | 5752 | 5752 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/native/drift | 5105 | 5105 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/native/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/native/drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/native/drift | channel_66 | channel_66 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/native/drift | 0.4762980992 | 0.4762980992 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/native/drift | 0.7043478261 | 0.7043478261 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/native/drift | 0.04695652174 | 0.04695652174 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/native/drift | 0.006956521739 | 0.006956521739 | 1.647987302e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/native/drift | -0.01786749122 | -0.01786749122 | 2.081668171e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/native/drift | 0.008930641102 | 0.008930641102 | 6.591949209e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/native/drift | 0.1173413916 | 0.1173413916 | 6.938893904e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/native/drift | 0.1173413916 | 0.1173413916 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/native/drift | 0.1173413916 | 0.1173413916 | 6.938893904e-17 | spearman | yes |
| E3 channel rows: count | primary/iforest/occlusion/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/occlusion/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/occlusion/all | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/occlusion/all | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/occlusion/all | 58 values | 58 values | 8.326672685e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/occlusion/all | 58 values | 58 values | 6.245004514e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/occlusion/all | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/occlusion/all | 58 values | 58 values | 9.194034423e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/occlusion/all | 20000 | 20000 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/occlusion/all | 17772 | 17772 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/occlusion/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/occlusion/all | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/occlusion/all | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/occlusion/all | 0.4038461538 | 0.4038461538 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/occlusion/all | 0.8025 | 0.8025 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/occlusion/all | 0.028 | 0.028 | 2.428612866e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/occlusion/all | 0.0025 | 0.0025 | 5.767955558e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/occlusion/all | -0.0364010989 | -0.0364010989 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/occlusion/all | 0.001373626374 | 0.001373626374 | 2.428612866e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/occlusion/all | 0.4375782367 | 0.4375782367 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/occlusion/all | 0.4375782367 | 0.4375782367 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/occlusion/all | 0.4375782367 | 0.4375782367 | 0 | spearman | yes |
| E3 channel rows: count | primary/iforest/occlusion/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/occlusion/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/occlusion/stale_excluded | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/occlusion/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/occlusion/stale_excluded | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/occlusion/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/occlusion/stale_excluded | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/occlusion/stale_excluded | 58 values | 58 values | 9.801187639e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/occlusion/stale_excluded | 19945 | 19945 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/occlusion/stale_excluded | 17772 | 17772 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/occlusion/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/occlusion/stale_excluded | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/occlusion/stale_excluded | channel_66 | channel_66 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/occlusion/stale_excluded | 0.3866856383 | 0.3866856383 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/occlusion/stale_excluded | 0.8124373119 | 0.8124373119 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/occlusion/stale_excluded | 0.02256770311 | 0.02256770311 | 8.67361738e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/occlusion/stale_excluded | 0.002006018054 | 0.002006018054 | 6.15826834e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/occlusion/stale_excluded | -0.03296634426 | -0.03296634426 | 2.775557562e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/occlusion/stale_excluded | 0.0003443535657 | 0.0003443535657 | 4.65122732e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/occlusion/stale_excluded | 0.3141970355 | 0.3141970355 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/occlusion/stale_excluded | 0.3141970355 | 0.3141970355 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/occlusion/stale_excluded | 0.3141970355 | 0.3141970355 | 0 | spearman | yes |
| E3 channel rows: count | primary/iforest/occlusion/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/occlusion/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/occlusion/pre_drift | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/occlusion/pre_drift | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/occlusion/pre_drift | 58 values | 58 values | 9.801187639e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/occlusion/pre_drift | 58 values | 58 values | 9.9312919e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/occlusion/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/occlusion/pre_drift | 58 values | 58 values | 9.9312919e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/occlusion/pre_drift | 14248 | 14248 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/occlusion/pre_drift | 12667 | 12667 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/occlusion/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/occlusion/pre_drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/occlusion/pre_drift | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/occlusion/pre_drift | 0.3902081495 | 0.3902081495 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/occlusion/pre_drift | 0.8595505618 | 0.8595505618 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/occlusion/pre_drift | 0.01966292135 | 0.01966292135 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/occlusion/pre_drift | -0.004915730337 | -0.004915730337 | 9.454242944e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/occlusion/pre_drift | -0.03660012433 | -0.03660012433 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/occlusion/pre_drift | -0.002673683525 | -0.002673683525 | 9.974659987e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/occlusion/pre_drift | 0.1089554523 | 0.1089554523 | 6.938893904e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/occlusion/pre_drift | 0.1089554523 | 0.1089554523 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/occlusion/pre_drift | 0.1089554523 | 0.1089554523 | 6.938893904e-17 | spearman | yes |
| E3 channel rows: count | primary/iforest/occlusion/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/occlusion/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/occlusion/drift | 58 values | 58 values | 9.020562075e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/occlusion/drift | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/occlusion/drift | 58 values | 58 values | 9.194034423e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/occlusion/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/occlusion/drift | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/occlusion/drift | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/occlusion/drift | 5752 | 5752 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/occlusion/drift | 5105 | 5105 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/occlusion/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/occlusion/drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/occlusion/drift | channel_66 | channel_66 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/occlusion/drift | 0.4762980992 | 0.4762980992 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/occlusion/drift | 0.7043478261 | 0.7043478261 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/occlusion/drift | 0.09391304348 | 0.09391304348 | 0 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/occlusion/drift | 0.01739130435 | 0.01739130435 | 9.714451465e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/occlusion/drift | -0.03871531227 | -0.03871531227 | 7.632783294e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/occlusion/drift | 0.01339596165 | 0.01339596165 | 2.255140519e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/occlusion/drift | 0.345312221 | 0.345312221 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/occlusion/drift | 0.345312221 | 0.345312221 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/occlusion/drift | 0.345312221 | 0.345312221 | 0 | spearman | yes |
| E3 channel rows: count | primary/iforest/raw/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/raw/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/raw/all | 58 values | 58 values | 9.898765835e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/raw/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/raw/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/raw/all | 58 values | 58 values | 9.822871683e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/raw/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/raw/all | 58 values | 58 values | 9.692767422e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/raw/all | 95066 | 95066 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/raw/all | 84527 | 84527 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/raw/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/raw/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/raw/all | channel_60 | channel_60 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/raw/all | 0.677889976 | 0.677889976 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/raw/all | 0.8000210393 | 0.8000210393 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/raw/all | 0.008626130865 | 0.008626130865 | 7.459310947e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/raw/all | 0.0006311803072 | 0.0006311803072 | 5.052382124e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/raw/all | -0.03983429788 | -0.03983429788 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/raw/all | -0.002060742993 | -0.002060742993 | 4.423544864e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/raw/all | -0.2341718639 | -0.2341718639 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/raw/all | -0.2341718639 | -0.2341718639 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/raw/all | -0.2341718639 | -0.2341718639 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/iforest/raw/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/raw/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/raw/stale_excluded | 58 values | 58 values | 9.898765835e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/raw/stale_excluded | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/raw/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/raw/stale_excluded | 58 values | 58 values | 9.909607857e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/raw/stale_excluded | 58 values | 58 values | 9.9312919e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/raw/stale_excluded | 58 values | 58 values | 9.86623977e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/raw/stale_excluded | 94826 | 94826 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/raw/stale_excluded | 84527 | 84527 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/raw/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/raw/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/raw/stale_excluded | channel_58 | channel_58 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/raw/stale_excluded | 0.6607197613 | 0.6607197613 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/raw/stale_excluded | 0.8104830205 | 0.8104830205 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/raw/stale_excluded | 0.00632777895 | 0.00632777895 | 9.194034423e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/raw/stale_excluded | 0.0005800464037 | 0.0005800464037 | 8.651933336e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/raw/stale_excluded | -0.03708721677 | -0.03708721677 | 6.938893904e-18 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/raw/stale_excluded | -0.001373684317 | -0.001373684317 | 7.827939685e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/raw/stale_excluded | -0.23826061 | -0.23826061 | 8.326672685e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/raw/stale_excluded | -0.23826061 | -0.23826061 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/raw/stale_excluded | -0.23826061 | -0.23826061 | 8.326672685e-17 | spearman | yes |
| E3 channel rows: count | primary/iforest/raw/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/raw/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/raw/pre_drift | 58 values | 58 values | 9.952975943e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/raw/pre_drift | 58 values | 58 values | 9.9312919e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/raw/pre_drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/raw/pre_drift | 58 values | 58 values | 9.757819552e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/raw/pre_drift | 58 values | 58 values | 9.757819552e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/raw/pre_drift | 58 values | 58 values | 9.925870889e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/raw/pre_drift | 67408 | 67408 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/raw/pre_drift | 60056 | 60056 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/raw/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/raw/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/raw/pre_drift | channel_19 | channel_19 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/raw/pre_drift | 0.6821526059 | 0.6821526059 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/raw/pre_drift | 0.8565281899 | 0.8565281899 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/raw/pre_drift | 0.007270029674 | 0.007270029674 | 7.199102425e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/raw/pre_drift | -0.0007418397626 | -0.0007418397626 | 2.938187887e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/raw/pre_drift | -0.0124985165 | -0.0124985165 | 8.67361738e-18 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/raw/pre_drift | -0.0008926981961 | -0.0008926981961 | 7.112366252e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/raw/pre_drift | -0.01131611199 | -0.01131611199 | 4.33680869e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/raw/pre_drift | -0.01131611199 | -0.01131611199 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/raw/pre_drift | -0.01131611199 | -0.01131611199 | 4.33680869e-17 | spearman | yes |
| E3 channel rows: count | primary/iforest/raw/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/raw/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/raw/drift | 58 values | 58 values | 8.933825901e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/raw/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/raw/drift | 58 values | 58 values | 9.020562075e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/raw/drift | 58 values | 58 values | 9.194034423e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/raw/drift | 58 values | 58 values | 8.890457814e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/raw/drift | 58 values | 58 values | 9.86623977e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/raw/drift | 27658 | 27658 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/raw/drift | 24471 | 24471 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/raw/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/raw/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/raw/drift | channel_58 | channel_58 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/raw/drift | 0.7024192604 | 0.7024192604 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/raw/drift | 0.7009041591 | 0.7009041591 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/raw/drift | 0.0842676311 | 0.0842676311 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/raw/drift | 0.0164556962 | 0.0164556962 | 7.632783294e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/raw/drift | -0.09821364007 | -0.09821364007 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/raw/drift | -0.00892921707 | -0.00892921707 | 3.122502257e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/raw/drift | 0.01006466422 | 0.01006466422 | 9.020562075e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/raw/drift | 0.01006466422 | 0.01006466422 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/raw/drift | 0.01006466422 | 0.01006466422 | 9.020562075e-17 | spearman | yes |
| E3 channel rows: count | primary/iforest/feature/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/feature/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/feature/all | 58 values | 58 values | 9.887923813e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/feature/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/feature/all | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/feature/all | 58 values | 58 values | 9.410874857e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/feature/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/feature/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/feature/all | 95066 | 95066 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/feature/all | 84527 | 84527 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/feature/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/feature/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/feature/all | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/feature/all | 0.677889976 | 0.677889976 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/feature/all | 0.8000210393 | 0.8000210393 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/feature/all | 0.01556911424 | 0.01556911424 | 6.938893904e-18 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/feature/all | 0.0006837786661 | 0.0006837786661 | 8.337514706e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/feature/all | -0.07348758052 | -0.07348758052 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/feature/all | -0.005837586981 | -0.005837586981 | 1.647987302e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/feature/all | 0.04126407875 | 0.04126407875 | 4.163336342e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/feature/all | 0.04126407875 | 0.04126407875 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/feature/all | 0.04126407875 | 0.04126407875 | 4.163336342e-17 | spearman | yes |
| E3 channel rows: count | primary/iforest/feature/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/feature/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/feature/stale_excluded | 58 values | 58 values | 9.887923813e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/feature/stale_excluded | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/feature/stale_excluded | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/feature/stale_excluded | 58 values | 58 values | 9.909607857e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/feature/stale_excluded | 58 values | 58 values | 9.649399335e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/feature/stale_excluded | 58 values | 58 values | 9.86623977e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/feature/stale_excluded | 94826 | 94826 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/feature/stale_excluded | 84527 | 84527 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/feature/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/feature/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/feature/stale_excluded | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/feature/stale_excluded | 0.6607197613 | 0.6607197613 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/feature/stale_excluded | 0.8104830205 | 0.8104830205 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/feature/stale_excluded | 0.0102299093 | 0.0102299093 | 9.36750677e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/feature/stale_excluded | 0.000210925965 | 0.000210925965 | 8.603144239e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/feature/stale_excluded | -0.07074049798 | -0.07074049798 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/feature/stale_excluded | -0.002403751996 | -0.002403751996 | 6.15826834e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/feature/stale_excluded | -0.04834515755 | -0.04834515755 | 7.632783294e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/feature/stale_excluded | -0.04834515755 | -0.04834515755 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/feature/stale_excluded | -0.04834515755 | -0.04834515755 | 7.632783294e-17 | spearman | yes |
| E3 channel rows: count | primary/iforest/feature/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/feature/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/feature/pre_drift | 58 values | 58 values | 9.887923813e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/feature/pre_drift | 58 values | 58 values | 9.9312919e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/feature/pre_drift | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/feature/pre_drift | 58 values | 58 values | 9.757819552e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/feature/pre_drift | 58 values | 58 values | 9.757819552e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/feature/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/feature/pre_drift | 67408 | 67408 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/feature/pre_drift | 60056 | 60056 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/feature/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/feature/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/feature/pre_drift | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/feature/pre_drift | 0.6821526059 | 0.6821526059 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/feature/pre_drift | 0.8565281899 | 0.8565281899 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/feature/pre_drift | 0.009347181009 | 0.009347181009 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/feature/pre_drift | 0.000296735905 | 0.000296735905 | 3.171291355e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/feature/pre_drift | -0.05713930733 | -0.05713930733 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/feature/pre_drift | 0.002233176011 | 0.002233176011 | 8.847089727e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/feature/pre_drift | 0.483923189 | 0.483923189 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/feature/pre_drift | 0.483923189 | 0.483923189 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/feature/pre_drift | 0.483923189 | 0.483923189 | 0 | spearman | yes |
| E3 channel rows: count | primary/iforest/feature/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/iforest/feature/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/iforest/feature/drift | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/iforest/feature/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/iforest/feature/drift | 58 values | 58 values | 9.020562075e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/iforest/feature/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/iforest/feature/drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/iforest/feature/drift | 58 values | 58 values | 9.86623977e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/iforest/feature/drift | 27658 | 27658 | 0 | exact | yes |
| E3_summary n_fa | primary/iforest/feature/drift | 24471 | 24471 | 0 | exact | yes |
| E3_summary n_events | primary/iforest/feature/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/iforest/feature/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/iforest/feature/drift | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/iforest/feature/drift | 0.7024192604 | 0.7024192604 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/iforest/feature/drift | 0.7009041591 | 0.7009041591 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/iforest/feature/drift | 0.04593128391 | 0.04593128391 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/iforest/feature/drift | 0.01500904159 | 0.01500904159 | 4.857225733e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/iforest/feature/drift | -0.09523508225 | -0.09523508225 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/iforest/feature/drift | -0.01487987631 | -0.01487987631 | 9.714451465e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/iforest/feature/drift | -0.01988177787 | -0.01988177787 | 2.775557562e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/iforest/feature/drift | -0.01988177787 | -0.01988177787 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/iforest/feature/drift | -0.01988177787 | -0.01988177787 | 2.775557562e-17 | spearman | yes |
| E3 channel rows: count | primary/hgb/native/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/native/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/native/all | 58 values | 58 values | 8.500145032e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/native/all | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/native/all | 58 values | 58 values | 5.134781489e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/native/all | 58 values | 58 values | 9.870576578e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/native/all | 58 values | 58 values | 7.632783294e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/native/all | 58 values | 58 values | 9.107298249e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/native/all | 20000 | 20000 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/native/all | 17576 | 17576 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/native/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/native/all | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/native/all | channel_21 | channel_21 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/native/all | 0.3571428571 | 0.3571428571 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/native/all | 0.8775 | 0.8775 | 8.881784197e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/native/all | 0.086 | 0.086 | 9.020562075e-16 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/native/all | -0.0005 | -0.0005 | 4.101536819e-16 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/native/all | -0.1215659341 | -0.1215659341 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/native/all | 5.551115123e-17 | 5.551115123e-17 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/native/all | 0.292636635 | 0.292636635 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/native/all | 0.2926636581 | 0.2926636581 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/native/all | 0.292636635 | 0.292636635 | 0 | spearman | yes |
| E3 channel rows: count | primary/hgb/native/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/native/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/native/stale_excluded | 58 values | 58 values | 8.500145032e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/native/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/native/stale_excluded | 58 values | 58 values | 5.39499001e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/native/stale_excluded | 58 values | 58 values | 1.652757792e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/native/stale_excluded | 58 values | 58 values | 7.528699886e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/native/stale_excluded | 58 values | 58 values | 5.135865691e-16 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/native/stale_excluded | 19991 | 19991 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/native/stale_excluded | 17576 | 17576 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/native/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/native/stale_excluded | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/native/stale_excluded | channel_21 | channel_21 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/native/stale_excluded | 0.3386128153 | 0.3386128153 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/native/stale_excluded | 0.8779389695 | 0.8779389695 | 1.554312234e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/native/stale_excluded | 0.08554277139 | 0.08554277139 | 1.471045508e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/native/stale_excluded | -0.0002501250625 | -0.0002501250625 | 1.60217976e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/native/stale_excluded | -0.1126405234 | -0.1126405234 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/native/stale_excluded | -0.002060680053 | -0.002060680053 | 9.757819552e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/native/stale_excluded | 0.2892782754 | 0.2892649234 | 1.335202398e-05 | spearman | NO |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/native/stale_excluded | 0.2892782754 | 0.2892782754 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/native/stale_excluded | 0.2892782754 | 0.2892782754 | 0 | spearman | yes |
| E3 channel rows: count | primary/hgb/native/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/native/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/native/pre_drift | 58 values | 58 values | 9.36750677e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/native/pre_drift | 58 values | 58 values | 8.348356728e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/native/pre_drift | 58 values | 58 values | 8.630249293e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/native/pre_drift | 58 values | 58 values | 1.096345237e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/native/pre_drift | 58 values | 58 values | 1.319257203e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/native/pre_drift | 58 values | 58 values | 8.734332702e-16 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/native/pre_drift | 14819 | 14819 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/native/pre_drift | 13700 | 13700 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/native/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/native/pre_drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/native/pre_drift | channel_21 | channel_21 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/native/pre_drift | 0.3750397656 | 0.3750397656 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/native/pre_drift | 0.9250506415 | 0.9250506415 | 9.992007222e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/native/pre_drift | 0.04253882512 | 0.04253882512 | 1.006139616e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/native/pre_drift | -0.001350438893 | -0.001350438893 | 9.948639135e-16 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/native/pre_drift | -0.2044539828 | -0.2044539828 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/native/pre_drift | -0.002678752181 | -0.002678752181 | 6.85215773e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/native/pre_drift | -0.1802056339 | -0.1802056339 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/native/pre_drift | -0.1802472919 | -0.1802472919 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/native/pre_drift | -0.1802056339 | -0.1802056339 | 0 | spearman | yes |
| E3 channel rows: count | primary/hgb/native/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/native/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/native/drift | 58 values | 58 values | 0 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/native/drift | 58 values | 58 values | 7.979727989e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/native/drift | 58 values | 58 values | 4.041905699e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/native/drift | 58 values | 58 values | 9.757819552e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/native/drift | 58 values | 58 values | 1.385610376e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/native/drift | 58 values | 58 values | 9.818534874e-16 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/native/drift | 5181 | 5181 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/native/drift | 3876 | 3876 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/native/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/native/drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/native/drift | channel_23 | channel_23 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/native/drift | 0.3869311863 | 0.3869311863 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/native/drift | 0.4575289575 | 0.4575289575 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/native/drift | 0.111969112 | 0.111969112 | 2.775557562e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/native/drift | 0.001930501931 | 0.001930501931 | 3.77302356e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/native/drift | -0.0267805443 | -0.0267805443 | 1.040834086e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/native/drift | 0.002975616033 | 0.002975616033 | 4.206704429e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/native/drift | 0.00555195823 | 0.00555195823 | 2.602085214e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/native/drift | 0.005552471705 | 0.005552471705 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/native/drift | 0.00555195823 | 0.00555195823 | 2.602085214e-17 | spearman | yes |
| E3 channel rows: count | primary/hgb/occlusion/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/occlusion/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/occlusion/all | 58 values | 58 values | 9.275349586e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/occlusion/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/occlusion/all | 58 values | 58 values | 2.636779683e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/occlusion/all | 58 values | 58 values | 2.858824288e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/occlusion/all | 58 values | 58 values | 2.493664997e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/occlusion/all | 58 values | 58 values | 2.092076512e-15 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/occlusion/all | 20000 | 20000 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/occlusion/all | 17576 | 17576 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/occlusion/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/occlusion/all | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/occlusion/all | channel_61 | channel_61 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/occlusion/all | 0.3571428571 | 0.3571428571 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/occlusion/all | 0.8775 | 0.8775 | 8.881784197e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/occlusion/all | 0.0995 | 0.0995 | 8.881784197e-16 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/occlusion/all | -0.0065 | -0.0065 | 1.049507703e-16 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/occlusion/all | -0.1847527473 | -0.1847527473 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/occlusion/all | 0.0003434065934 | 0.0003434065934 | 4.770489559e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/occlusion/all | -0.008342434898 | -0.008342434898 | 9.194034423e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/occlusion/all | -0.008342434898 | -0.008342434898 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/occlusion/all | -0.008342434898 | -0.008342434898 | 9.194034423e-17 | spearman | yes |
| E3 channel rows: count | primary/hgb/occlusion/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/occlusion/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/occlusion/stale_excluded | 58 values | 58 values | 9.275349586e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/occlusion/stale_excluded | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/occlusion/stale_excluded | 58 values | 58 values | 2.636779683e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/occlusion/stale_excluded | 58 values | 58 values | 3.666338066e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/occlusion/stale_excluded | 58 values | 58 values | 2.56034343e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/occlusion/stale_excluded | 58 values | 58 values | 2.456368442e-15 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/occlusion/stale_excluded | 19991 | 19991 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/occlusion/stale_excluded | 17576 | 17576 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/occlusion/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/occlusion/stale_excluded | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/occlusion/stale_excluded | channel_61 | channel_61 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/occlusion/stale_excluded | 0.3386128153 | 0.3386128153 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/occlusion/stale_excluded | 0.8779389695 | 0.8779389695 | 1.554312234e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/occlusion/stale_excluded | 0.09904952476 | 0.09904952476 | 1.498801083e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/occlusion/stale_excluded | -0.005752876438 | -0.005752876438 | 2.199629368e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/occlusion/stale_excluded | -0.1758223893 | -0.1758223893 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/occlusion/stale_excluded | -0.001717118857 | -0.001717118857 | 6.179952383e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/occlusion/stale_excluded | -0.007516367882 | -0.007516367882 | 8.066464163e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/occlusion/stale_excluded | -0.007516367882 | -0.007516367882 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/occlusion/stale_excluded | -0.007516367882 | -0.007516367882 | 8.066464163e-17 | spearman | yes |
| E3 channel rows: count | primary/hgb/occlusion/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/occlusion/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/occlusion/pre_drift | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/occlusion/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/occlusion/pre_drift | 58 values | 58 values | 2.184450537e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/occlusion/pre_drift | 58 values | 58 values | 3.122502257e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/occlusion/pre_drift | 58 values | 58 values | 3.172158716e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/occlusion/pre_drift | 58 values | 58 values | 2.789435349e-15 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/occlusion/pre_drift | 14819 | 14819 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/occlusion/pre_drift | 13700 | 13700 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/occlusion/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/occlusion/pre_drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/occlusion/pre_drift | channel_61 | channel_61 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/occlusion/pre_drift | 0.3750397656 | 0.3750397656 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/occlusion/pre_drift | 0.9250506415 | 0.9250506415 | 9.992007222e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/occlusion/pre_drift | 0.05131667792 | 0.05131667792 | 7.702172233e-16 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/occlusion/pre_drift | -0.002363268062 | -0.002363268062 | 1.604619215e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/occlusion/pre_drift | -0.2249939749 | -0.2249939749 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/occlusion/pre_drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/occlusion/pre_drift | -0.127095287 | -0.127095287 | 2.775557562e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/occlusion/pre_drift | -0.127095287 | -0.127095287 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/occlusion/pre_drift | -0.127095287 | -0.127095287 | 2.775557562e-17 | spearman | yes |
| E3 channel rows: count | primary/hgb/occlusion/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/occlusion/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/occlusion/drift | 58 values | 58 values | 8.326672685e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/occlusion/drift | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/occlusion/drift | 58 values | 58 values | 1.387778781e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/occlusion/drift | 58 values | 58 values | 1.554312234e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/occlusion/drift | 58 values | 58 values | 2.741296773e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/occlusion/drift | 58 values | 58 values | 2.664535259e-15 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/occlusion/drift | 5181 | 5181 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/occlusion/drift | 3876 | 3876 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/occlusion/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/occlusion/drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/occlusion/drift | channel_15 | channel_15 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/occlusion/drift | 0.3869311863 | 0.3869311863 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/occlusion/drift | 0.4575289575 | 0.4575289575 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/occlusion/drift | 0.2741312741 | 0.2741312741 | 1.554312234e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/occlusion/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/occlusion/drift | -0.0267805443 | -0.0267805443 | 1.040834086e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/occlusion/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/occlusion/drift | 0.3984036366 | 0.3984036366 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/occlusion/drift | 0.3984036366 | 0.3984036366 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/occlusion/drift | 0.3984036366 | 0.3984036366 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/hgb/raw/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/raw/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/raw/all | 58 values | 58 values | 9.844555726e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/raw/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/raw/all | 58 values | 58 values | 1.651456749e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/raw/all | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/raw/all | 58 values | 58 values | 2.204345647e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/raw/all | 58 values | 58 values | 5.290906602e-16 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/raw/all | 23582 | 23582 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/raw/all | 20710 | 20710 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/raw/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/raw/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/raw/all | channel_16 | channel_16 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/raw/all | 0.3928648317 | 0.3928648317 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/raw/all | 0.8795589483 | 0.8795589483 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/raw/all | 0.06361323155 | 0.06361323155 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/raw/all | 0.01081424936 | 0.01081424936 | 6.765421556e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/raw/all | -0.04944635553 | -0.04944635553 | 9.714451465e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/raw/all | -0.01098807901 | -0.01098807901 | 7.112366252e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/raw/all | -0.2870949056 | -0.2870949056 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/raw/all | -0.2870949056 | -0.2870949056 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/raw/all | -0.2870949056 | -0.2870949056 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/hgb/raw/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/raw/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/raw/stale_excluded | 58 values | 58 values | 9.844555726e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/raw/stale_excluded | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/raw/stale_excluded | 58 values | 58 values | 4.30211422e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/raw/stale_excluded | 58 values | 58 values | 8.769027171e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/raw/stale_excluded | 58 values | 58 values | 5.377642776e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/raw/stale_excluded | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/raw/stale_excluded | 23571 | 23571 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/raw/stale_excluded | 20710 | 20710 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/raw/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/raw/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/raw/stale_excluded | channel_16 | channel_16 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/raw/stale_excluded | 0.3619633411 | 0.3619633411 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/raw/stale_excluded | 0.8807806534 | 0.8807806534 | 7.771561172e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/raw/stale_excluded | 0.06279168434 | 0.06279168434 | 7.355227538e-16 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/raw/stale_excluded | 0.01081883751 | 0.01081883751 | 7.736866703e-16 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/raw/stale_excluded | -0.04120937397 | -0.04120937397 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/raw/stale_excluded | -0.006181347819 | -0.006181347819 | 6.938893904e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/raw/stale_excluded | -0.2923975635 | -0.2923975635 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/raw/stale_excluded | -0.2923975635 | -0.2923975635 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/raw/stale_excluded | -0.2923975635 | -0.2923975635 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/hgb/raw/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/raw/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/raw/pre_drift | 58 values | 58 values | 9.633136303e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/raw/pre_drift | 58 values | 58 values | 9.194034423e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/raw/pre_drift | 58 values | 58 values | 4.310787838e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/raw/pre_drift | 58 values | 58 values | 1.203030731e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/raw/pre_drift | 58 values | 58 values | 6.479192183e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/raw/pre_drift | 58 values | 58 values | 2.074078756e-16 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/raw/pre_drift | 17433 | 17433 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/raw/pre_drift | 16099 | 16099 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/raw/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/raw/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/raw/pre_drift | channel_15 | channel_15 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/raw/pre_drift | 0.4018085568 | 0.4018085568 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/raw/pre_drift | 0.924842226 | 0.924842226 | 1.110223025e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/raw/pre_drift | 0.02065404475 | 0.02065404475 | 1.020017404e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/raw/pre_drift | -0.006024096386 | -0.006024096386 | 1.120631365e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/raw/pre_drift | -0.06963906712 | -0.06963906712 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/raw/pre_drift | -0.01428428022 | -0.01428428022 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/raw/pre_drift | 0.2192288797 | 0.2192288797 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/raw/pre_drift | 0.2192288797 | 0.2192288797 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/raw/pre_drift | 0.2192288797 | 0.2192288797 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/hgb/raw/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/raw/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/raw/drift | 58 values | 58 values | 3.155028322e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/raw/drift | 58 values | 58 values | 8.716985467e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/raw/drift | 58 values | 58 values | 4.718447855e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/raw/drift | 58 values | 58 values | 7.632783294e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/raw/drift | 58 values | 58 values | 7.282585993e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/raw/drift | 58 values | 58 values | 4.305366827e-16 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/raw/drift | 6149 | 6149 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/raw/drift | 4611 | 4611 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/raw/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/raw/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/raw/drift | channel_30 | channel_30 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/raw/drift | 0.4614126184 | 0.4614126184 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/raw/drift | 0.4641693811 | 0.4641693811 | 6.106226635e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/raw/drift | 0.1107491857 | 0.1107491857 | 7.632783294e-16 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/raw/drift | 0.009771986971 | 0.009771986971 | 7.095019017e-16 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/raw/drift | -0.05055022497 | -0.05055022497 | 4.857225733e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/raw/drift | -0.005943668734 | -0.005943668734 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/raw/drift | 0.1895775963 | 0.1895775963 | 8.326672685e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/raw/drift | 0.1895775963 | 0.1895775963 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/raw/drift | 0.1895775963 | 0.1895775963 | 8.326672685e-17 | spearman | yes |
| E3 channel rows: count | primary/hgb/feature/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/feature/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/feature/all | 58 values | 58 values | 9.801187639e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/feature/all | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/feature/all | 58 values | 58 values | 1.652324111e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/feature/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/feature/all | 58 values | 58 values | 2.207435623e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/feature/all | 58 values | 58 values | 5.412337245e-16 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/feature/all | 23582 | 23582 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/feature/all | 20710 | 20710 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/feature/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/feature/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/feature/all | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/feature/all | 0.3928648317 | 0.3928648317 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/feature/all | 0.8795589483 | 0.8795589483 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/feature/all | 0.03816793893 | 0.03816793893 | 7.632783294e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/feature/all | 0.002120441052 | 0.002120441052 | 8.239936511e-18 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/feature/all | -0.08653205416 | -0.08653205416 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/feature/all | -0.01270589833 | -0.01270589833 | 1.561251128e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/feature/all | -0.03384066202 | -0.03384066202 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/feature/all | -0.03384066202 | -0.03384066202 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/feature/all | -0.03384066202 | -0.03384066202 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/hgb/feature/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/feature/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/feature/stale_excluded | 58 values | 58 values | 9.801187639e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/feature/stale_excluded | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/feature/stale_excluded | 58 values | 58 values | 4.232725281e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/feature/stale_excluded | 58 values | 58 values | 8.743006319e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/feature/stale_excluded | 58 values | 58 values | 5.377642776e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/feature/stale_excluded | 58 values | 58 values | 9.269928575e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/feature/stale_excluded | 23571 | 23571 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/feature/stale_excluded | 20710 | 20710 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/feature/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/feature/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/feature/stale_excluded | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/feature/stale_excluded | 0.3619633411 | 0.3619633411 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/feature/stale_excluded | 0.8807806534 | 0.8807806534 | 7.771561172e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/feature/stale_excluded | 0.03691132796 | 0.03691132796 | 6.869504965e-16 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/feature/stale_excluded | 0.00169707255 | 0.00169707255 | 6.908536243e-16 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/feature/stale_excluded | -0.06387575345 | -0.06387575345 | 6.938893904e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/feature/stale_excluded | -0.009616025653 | -0.009616025653 | 7.112366252e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/feature/stale_excluded | -0.04657066373 | -0.04657066373 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/feature/stale_excluded | -0.04657066373 | -0.04657066373 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/feature/stale_excluded | -0.04657066373 | -0.04657066373 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/hgb/feature/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/feature/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/feature/pre_drift | 58 values | 58 values | 9.633136303e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/feature/pre_drift | 58 values | 58 values | 9.313296662e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/feature/pre_drift | 58 values | 58 values | 4.310787838e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/feature/pre_drift | 58 values | 58 values | 1.209102263e-15 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/feature/pre_drift | 58 values | 58 values | 6.531233887e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/feature/pre_drift | 58 values | 58 values | 2.074078756e-16 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/feature/pre_drift | 17433 | 17433 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/feature/pre_drift | 16099 | 16099 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/feature/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/feature/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/feature/pre_drift | channel_23 | channel_23 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/feature/pre_drift | 0.4018085568 | 0.4018085568 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/feature/pre_drift | 0.924842226 | 0.924842226 | 1.110223025e-15 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/feature/pre_drift | 0.01549053356 | 0.01549053356 | 1.026956298e-15 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/feature/pre_drift | -0.002008032129 | -0.002008032129 | 1.113258791e-15 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/feature/pre_drift | -0.1499977465 | -0.1499977465 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/feature/pre_drift | -0.02365843515 | -0.02365843515 | 3.816391647e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/feature/pre_drift | 0.5824944428 | 0.5824944428 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/feature/pre_drift | 0.5824944428 | 0.5824944428 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/feature/pre_drift | 0.5824944428 | 0.5824944428 | 0 | spearman | yes |
| E3 channel rows: count | primary/hgb/feature/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/hgb/feature/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/hgb/feature/drift | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/hgb/feature/drift | 58 values | 58 values | 9.020562075e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/hgb/feature/drift | 58 values | 58 values | 4.787836794e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/hgb/feature/drift | 58 values | 58 values | 7.598088825e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/hgb/feature/drift | 58 values | 58 values | 7.282585993e-16 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/hgb/feature/drift | 58 values | 58 values | 4.305366827e-16 | ordering_mean | yes |
| E3_summary n_episodes | primary/hgb/feature/drift | 6149 | 6149 | 0 | exact | yes |
| E3_summary n_fa | primary/hgb/feature/drift | 4611 | 4611 | 0 | exact | yes |
| E3_summary n_events | primary/hgb/feature/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/hgb/feature/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/hgb/feature/drift | channel_38 | channel_38 |  | exact | yes |
| E3_summary muc_score_only | primary/hgb/feature/drift | 0.4614126184 | 0.4614126184 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/hgb/feature/drift | 0.4641693811 | 0.4641693811 | 6.106226635e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/hgb/feature/drift | 0.06026058632 | 0.06026058632 | 7.355227538e-16 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/hgb/feature/drift | 0.005700325733 | 0.005700325733 | 6.912873052e-16 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/hgb/feature/drift | -0.03568137289 | -0.03568137289 | 9.020562075e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/hgb/feature/drift | -0.01486885208 | -0.01486885208 | 5.898059818e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/hgb/feature/drift | -0.06042976594 | -0.06042976594 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/hgb/feature/drift | -0.06042976594 | -0.06042976594 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/hgb/feature/drift | -0.06042976594 | -0.06042976594 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/pca/native/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/native/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/native/all | 58 values | 58 values | 9.887923813e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/native/all | 58 values | 58 values | 9.194034423e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/native/all | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/native/all | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/native/all | 58 values | 58 values | 9.454242944e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/native/all | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/native/all | 30169 | 30169 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/native/all | 27515 | 27515 | 0 | exact | yes |
| E3_summary n_events | primary/pca/native/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/native/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/native/all | channel_64 | channel_64 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/native/all | 0.6717231938 | 0.6717231938 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/native/all | 0.8710212202 | 0.8710212202 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/native/all | 0.0324933687 | 0.0324933687 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/native/all | 0.003481432361 | 0.003481432361 | 1.994931997e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/native/all | -0.09545403385 | -0.09545403385 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/native/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/native/all | 0.5571588891 | 0.5571588891 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/native/all | 0.5571588891 | 0.5571588891 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/native/all | 0.5571588891 | 0.5571588891 | 0 | spearman | yes |
| E3 channel rows: count | primary/pca/native/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/native/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/native/stale_excluded | 58 values | 58 values | 9.887923813e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/native/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/native/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/native/stale_excluded | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/native/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/native/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/native/stale_excluded | 29964 | 29964 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/native/stale_excluded | 27515 | 27515 | 0 | exact | yes |
| E3_summary n_events | primary/pca/native/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/native/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/native/stale_excluded | channel_23 | channel_23 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/native/stale_excluded | 0.6085267522 | 0.6085267522 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/native/stale_excluded | 0.8875166889 | 0.8875166889 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/native/stale_excluded | 0.02303070761 | 0.02303070761 | 1.734723476e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/native/stale_excluded | 0.001335113485 | 0.001335113485 | 1.084202172e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/native/stale_excluded | -0.08722830033 | -0.08722830033 | 6.938893904e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/native/stale_excluded | -0.0003431315381 | -0.0003431315381 | 2.206351421e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/native/stale_excluded | 0.3183504398 | 0.3183504398 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/native/stale_excluded | 0.3183504398 | 0.3183504398 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/native/stale_excluded | 0.3183504398 | 0.3183504398 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/pca/native/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/native/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/native/pre_drift | 58 values | 58 values | 9.801187639e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/native/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/native/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/native/pre_drift | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/native/pre_drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/native/pre_drift | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/native/pre_drift | 16498 | 16498 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/native/pre_drift | 14410 | 14410 | 0 | exact | yes |
| E3_summary n_events | primary/pca/native/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/native/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/native/pre_drift | channel_64 | channel_64 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/native/pre_drift | 0.7107748991 | 0.7107748991 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/native/pre_drift | 0.8350515464 | 0.8350515464 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/native/pre_drift | 0.06367495452 | 0.06367495452 | 2.775557562e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/native/pre_drift | 0.002122498484 | 0.002122498484 | 4.683753385e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/native/pre_drift | -0.2098258663 | -0.2098258663 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/native/pre_drift | -0.02008717507 | -0.02008717507 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/native/pre_drift | 0.5608677517 | 0.5608677517 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/native/pre_drift | 0.5608677517 | 0.5608677517 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/native/pre_drift | 0.5608677517 | 0.5608677517 | 0 | spearman | yes |
| E3 channel rows: count | primary/pca/native/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/native/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/native/drift | 58 values | 58 values | 9.974659987e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/native/drift | 58 values | 58 values | 7.632783294e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/native/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/native/drift | 58 values | 58 values | 9.790345618e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/native/drift | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/native/drift | 58 values | 58 values | 9.790345618e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/native/drift | 13671 | 13671 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/native/drift | 13105 | 13105 | 0 | exact | yes |
| E3_summary n_events | primary/pca/native/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/native/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/native/drift | channel_32 | channel_32 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/native/drift | 0.5357430222 | 0.5357430222 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/native/drift | 0.9341623994 | 0.9341623994 | 1.110223025e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/native/drift | 0.03438185808 | 0.03438185808 | 3.469446952e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/native/drift | 0.003657644477 | 0.003657644477 | 2.298508606e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/native/drift | -0.02678593199 | -0.02678593199 | 6.591949209e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/native/drift | -0.00595194555 | -0.00595194555 | 8.67361738e-19 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/native/drift | 0.4856835994 | 0.4856835994 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/native/drift | 0.4856835994 | 0.4856835994 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/native/drift | 0.4856835994 | 0.4856835994 | 0 | spearman | yes |
| E3 channel rows: count | primary/pca/occlusion/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/occlusion/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/occlusion/all | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/occlusion/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/occlusion/all | 58 values | 58 values | 6.938893904e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/occlusion/all | 58 values | 58 values | 7.632783294e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/occlusion/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/occlusion/all | 58 values | 58 values | 8.847089727e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/occlusion/all | 20000 | 20000 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/occlusion/all | 18249 | 18249 | 0 | exact | yes |
| E3_summary n_events | primary/pca/occlusion/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/occlusion/all | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/occlusion/all | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/occlusion/all | 0.5803571429 | 0.5803571429 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/occlusion/all | 0.873 | 0.873 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/occlusion/all | 0.0375 | 0.0375 | 7.632783294e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/occlusion/all | 0.0025 | 0.0025 | 4.683753385e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/occlusion/all | -0.1016483516 | -0.1016483516 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/occlusion/all | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/occlusion/all | 0.5733573485 | 0.5733573485 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/occlusion/all | 0.5733573485 | 0.5733573485 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/occlusion/all | 0.5733573485 | 0.5733573485 | 0 | spearman | yes |
| E3 channel rows: count | primary/pca/occlusion/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/occlusion/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/occlusion/stale_excluded | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/occlusion/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/occlusion/stale_excluded | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/occlusion/stale_excluded | 58 values | 58 values | 9.107298249e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/occlusion/stale_excluded | 58 values | 58 values | 9.454242944e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/occlusion/stale_excluded | 58 values | 58 values | 9.952975943e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/occlusion/stale_excluded | 19873 | 19873 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/occlusion/stale_excluded | 18249 | 18249 | 0 | exact | yes |
| E3_summary n_events | primary/pca/occlusion/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/occlusion/stale_excluded | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/occlusion/stale_excluded | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/occlusion/stale_excluded | 0.5288727651 | 0.5288727651 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/occlusion/stale_excluded | 0.8902868646 | 0.8902868646 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/occlusion/stale_excluded | 0.02214393558 | 0.02214393558 | 6.245004514e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/occlusion/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/occlusion/stale_excluded | -0.08653645705 | -0.08653645705 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/occlusion/stale_excluded | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/occlusion/stale_excluded | 0.2508157454 | 0.2508157454 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/occlusion/stale_excluded | 0.2508157454 | 0.2508157454 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/occlusion/stale_excluded | 0.2508157454 | 0.2508157454 | 0 | spearman | yes |
| E3 channel rows: count | primary/pca/occlusion/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/occlusion/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/occlusion/pre_drift | 58 values | 58 values | 9.909607857e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/occlusion/pre_drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/occlusion/pre_drift | 58 values | 58 values | 8.67361738e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/occlusion/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/occlusion/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/occlusion/pre_drift | 58 values | 58 values | 9.194034423e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/occlusion/pre_drift | 10923 | 10923 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/occlusion/pre_drift | 9546 | 9546 | 0 | exact | yes |
| E3_summary n_events | primary/pca/occlusion/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/occlusion/pre_drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/occlusion/pre_drift | channel_64 | channel_64 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/occlusion/pre_drift | 0.6187690457 | 0.6187690457 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/occlusion/pre_drift | 0.8324175824 | 0.8324175824 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/occlusion/pre_drift | 0.06318681319 | 0.06318681319 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/occlusion/pre_drift | 0.004578754579 | 0.004578754579 | 6.245004514e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/occlusion/pre_drift | -0.1794437687 | -0.1794437687 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/occlusion/pre_drift | -0.009820692902 | -0.009820692902 | 3.816391647e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/occlusion/pre_drift | 0.6233910302 | 0.6233910302 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/occlusion/pre_drift | 0.6233910302 | 0.6233910302 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/occlusion/pre_drift | 0.6233910302 | 0.6233910302 | 0 | spearman | yes |
| E3 channel rows: count | primary/pca/occlusion/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/occlusion/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/occlusion/drift | 58 values | 58 values | 9.887923813e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/occlusion/drift | 58 values | 58 values | 8.239936511e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/occlusion/drift | 58 values | 58 values | 8.67361738e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/occlusion/drift | 58 values | 58 values | 9.736135509e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/occlusion/drift | 58 values | 58 values | 9.280770596e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/occlusion/drift | 58 values | 58 values | 9.194034423e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/occlusion/drift | 9077 | 9077 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/occlusion/drift | 8703 | 8703 | 0 | exact | yes |
| E3_summary n_events | primary/pca/occlusion/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/occlusion/drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/occlusion/drift | channel_32 | channel_32 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/occlusion/drift | 0.4405365209 | 0.4405365209 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/occlusion/drift | 0.9360529217 | 0.9360529217 | 1.110223025e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/occlusion/drift | 0.03638368247 | 0.03638368247 | 6.938893904e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/occlusion/drift | 0.005512679162 | 0.005512679162 | 6.418476861e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/occlusion/drift | -0.04760199772 | -0.04760199772 | 3.469446952e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/occlusion/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/occlusion/drift | 0.5584608297 | 0.5584608297 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/occlusion/drift | 0.5584608297 | 0.5584608297 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/occlusion/drift | 0.5584608297 | 0.5584608297 | 0 | spearman | yes |
| E3 channel rows: count | primary/pca/raw/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/raw/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/raw/all | 58 values | 58 values | 9.812029661e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/raw/all | 58 values | 58 values | 9.61687327e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/raw/all | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/raw/all | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/raw/all | 58 values | 58 values | 9.454242944e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/raw/all | 58 values | 58 values | 9.844555726e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/raw/all | 30169 | 30169 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/raw/all | 27515 | 27515 | 0 | exact | yes |
| E3_summary n_events | primary/pca/raw/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/raw/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/raw/all | channel_60 | channel_60 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/raw/all | 0.6717231938 | 0.6717231938 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/raw/all | 0.8710212202 | 0.8710212202 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/raw/all | 0.02619363395 | 0.02619363395 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/raw/all | -0.0009946949602 | -0.0009946949602 | 5.637851297e-18 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/raw/all | -0.03090902932 | -0.03090902932 | 1.040834086e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/raw/all | 0.002403083509 | 0.002403083509 | 1.95156391e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/raw/all | -0.07014366281 | -0.07014366281 | 6.938893904e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/raw/all | -0.07014366281 | -0.07014366281 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/raw/all | -0.07014366281 | -0.07014366281 | 6.938893904e-17 | spearman | yes |
| E3 channel rows: count | primary/pca/raw/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/raw/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/raw/stale_excluded | 58 values | 58 values | 9.812029661e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/raw/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/raw/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/raw/stale_excluded | 58 values | 58 values | 8.67361738e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/raw/stale_excluded | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/raw/stale_excluded | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/raw/stale_excluded | 29964 | 29964 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/raw/stale_excluded | 27515 | 27515 | 0 | exact | yes |
| E3_summary n_events | primary/pca/raw/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/raw/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/raw/stale_excluded | channel_58 | channel_58 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/raw/stale_excluded | 0.6085267522 | 0.6085267522 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/raw/stale_excluded | 0.8875166889 | 0.8875166889 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/raw/stale_excluded | 0.02069425901 | 0.02069425901 | 4.857225733e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/raw/stale_excluded | -0.0003337783712 | -0.0003337783712 | 5.274643569e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/raw/stale_excluded | -0.03296794982 | -0.03296794982 | 6.938893904e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/raw/stale_excluded | 0.003090751026 | 0.003090751026 | 8.67361738e-18 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/raw/stale_excluded | -0.1688041722 | -0.1688041722 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/raw/stale_excluded | -0.1688041722 | -0.1688041722 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/raw/stale_excluded | -0.1688041722 | -0.1688041722 | 0 | spearman | yes |
| E3 channel rows: count | primary/pca/raw/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/raw/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/raw/pre_drift | 58 values | 58 values | 9.020562075e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/raw/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/raw/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/raw/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/raw/pre_drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/raw/pre_drift | 58 values | 58 values | 9.020562075e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/raw/pre_drift | 16498 | 16498 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/raw/pre_drift | 14410 | 14410 | 0 | exact | yes |
| E3_summary n_events | primary/pca/raw/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/raw/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/raw/pre_drift | channel_64 | channel_64 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/raw/pre_drift | 0.7107748991 | 0.7107748991 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/raw/pre_drift | 0.8350515464 | 0.8350515464 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/raw/pre_drift | 0.03153426319 | 0.03153426319 | 6.938893904e-18 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/raw/pre_drift | 0.001819284415 | 0.001819284415 | 4.011548038e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/raw/pre_drift | -0.03124361394 | -0.03124361394 | 4.510281038e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/raw/pre_drift | -0.005357792287 | -0.005357792287 | 9.887923813e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/raw/pre_drift | -0.1611840852 | -0.1611840852 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/raw/pre_drift | -0.1611840852 | -0.1611840852 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/raw/pre_drift | -0.1611840852 | -0.1611840852 | 0 | spearman | yes |
| E3 channel rows: count | primary/pca/raw/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/raw/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/raw/drift | 58 values | 58 values | 9.36750677e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/raw/drift | 58 values | 58 values | 8.67361738e-19 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/raw/drift | 58 values | 58 values | 8.326672685e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/raw/drift | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/raw/drift | 58 values | 58 values | 8.933825901e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/raw/drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/raw/drift | 13671 | 13671 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/raw/drift | 13105 | 13105 | 0 | exact | yes |
| E3_summary n_events | primary/pca/raw/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/raw/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/raw/drift | channel_58 | channel_58 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/raw/drift | 0.5357430222 | 0.5357430222 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/raw/drift | 0.9341623994 | 0.9341623994 | 1.110223025e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/raw/drift | 0.01682516459 | 0.01682516459 | 1.734723476e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/raw/drift | 0.005120702268 | 0.005120702268 | 4.076600169e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/raw/drift | -0.00595194555 | -0.00595194555 | 8.67361738e-19 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/raw/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/raw/drift | 0.1688565295 | 0.1688565295 | 8.326672685e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/raw/drift | 0.1688565295 | 0.1688565295 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/raw/drift | 0.1688565295 | 0.1688565295 | 8.326672685e-17 | spearman | yes |
| E3 channel rows: count | primary/pca/feature/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/feature/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/feature/all | 58 values | 58 values | 9.627715292e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/feature/all | 58 values | 58 values | 9.844555726e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/feature/all | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/feature/all | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/feature/all | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/feature/all | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/feature/all | 30169 | 30169 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/feature/all | 27515 | 27515 | 0 | exact | yes |
| E3_summary n_events | primary/pca/feature/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/feature/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/feature/all | channel_64 | channel_64 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/feature/all | 0.6717231938 | 0.6717231938 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/feature/all | 0.8710212202 | 0.8710212202 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/feature/all | 0.02088859416 | 0.02088859416 | 1.040834086e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/feature/all | 0.0009946949602 | 0.0009946949602 | 5.637851297e-18 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/feature/all | -0.02060526069 | -0.02060526069 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/feature/all | 0.0006858798002 | 0.0006858798002 | 6.017322057e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/feature/all | 0.5279298242 | 0.5279298242 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/feature/all | 0.5279298242 | 0.5279298242 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/feature/all | 0.5279298242 | 0.5279298242 | 0 | spearman | yes |
| E3 channel rows: count | primary/pca/feature/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/feature/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/feature/stale_excluded | 58 values | 58 values | 9.627715292e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/feature/stale_excluded | 58 values | 58 values | 9.606031248e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/feature/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/feature/stale_excluded | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/feature/stale_excluded | 58 values | 58 values | 9.562663161e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/feature/stale_excluded | 58 values | 58 values | 9.822871683e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/feature/stale_excluded | 29964 | 29964 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/feature/stale_excluded | 27515 | 27515 | 0 | exact | yes |
| E3_summary n_events | primary/pca/feature/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/feature/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/feature/stale_excluded | channel_16 | channel_16 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/feature/stale_excluded | 0.6085267522 | 0.6085267522 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/feature/stale_excluded | 0.8875166889 | 0.8875166889 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/feature/stale_excluded | 0.008010680908 | 0.008010680908 | 5.377642776e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/feature/stale_excluded | 0.0006675567423 | 0.0006675567423 | 5.421010862e-18 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/feature/stale_excluded | -0.02815943234 | -0.02815943234 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/feature/stale_excluded | 0.001372938735 | 0.001372938735 | 5.442694906e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/feature/stale_excluded | 0.341412561 | 0.341412561 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/feature/stale_excluded | 0.341412561 | 0.341412561 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/feature/stale_excluded | 0.341412561 | 0.341412561 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/pca/feature/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/feature/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/feature/pre_drift | 58 values | 58 values | 9.36750677e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/feature/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/feature/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/feature/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/feature/pre_drift | 58 values | 58 values | 9.611452259e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/feature/pre_drift | 58 values | 58 values | 9.454242944e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/feature/pre_drift | 16498 | 16498 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/feature/pre_drift | 14410 | 14410 | 0 | exact | yes |
| E3_summary n_events | primary/pca/feature/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/feature/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/feature/pre_drift | channel_64 | channel_64 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/feature/pre_drift | 0.7107748991 | 0.7107748991 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/feature/pre_drift | 0.8350515464 | 0.8350515464 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/feature/pre_drift | 0.04669496665 | 0.04669496665 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/feature/pre_drift | 0.0006064281383 | 0.0006064281383 | 1.333568672e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/feature/pre_drift | -0.06607251095 | -0.06607251095 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/feature/pre_drift | -0.008036363715 | -0.008036363715 | 2.775557562e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/feature/pre_drift | 0.5046969394 | 0.5046969394 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/feature/pre_drift | 0.5046969394 | 0.5046969394 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/feature/pre_drift | 0.5046969394 | 0.5046969394 | 0 | spearman | yes |
| E3 channel rows: count | primary/pca/feature/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/pca/feature/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/pca/feature/drift | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/pca/feature/drift | 58 values | 58 values | 6.591949209e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/pca/feature/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/pca/feature/drift | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/pca/feature/drift | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/pca/feature/drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/pca/feature/drift | 13671 | 13671 | 0 | exact | yes |
| E3_summary n_fa | primary/pca/feature/drift | 13105 | 13105 | 0 | exact | yes |
| E3_summary n_events | primary/pca/feature/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/pca/feature/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/pca/feature/drift | channel_32 | channel_32 |  | exact | yes |
| E3_summary muc_score_only | primary/pca/feature/drift | 0.5357430222 | 0.5357430222 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/pca/feature/drift | 0.9341623994 | 0.9341623994 | 1.110223025e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/pca/feature/drift | 0.02487198244 | 0.02487198244 | 7.285838599e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/pca/feature/drift | 0.00475493782 | 0.00475493782 | 3.6429193e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/pca/feature/drift | -0.02083398644 | -0.02083398644 | 6.591949209e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/pca/feature/drift | -0.00595194555 | -0.00595194555 | 8.67361738e-19 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/pca/feature/drift | 0.3688152561 | 0.3688152561 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/pca/feature/drift | 0.3688152561 | 0.3688152561 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/pca/feature/drift | 0.3688152561 | 0.3688152561 | 0 | spearman | yes |
| E3 channel rows: count | primary/ae/native/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/native/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/native/all | 58 values | 58 values | 9.887923813e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/native/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/native/all | 58 values | 58 values | 9.194034423e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/native/all | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/native/all | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/native/all | 58 values | 58 values | 9.671083379e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/native/all | 38221 | 38221 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/native/all | 34916 | 34916 | 0 | exact | yes |
| E3_summary n_events | primary/ae/native/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/native/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/native/all | channel_64 | channel_64 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/native/all | 0.700551535 | 0.700551535 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/native/all | 0.86996337 | 0.86996337 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/native/all | 0.03113553114 | 0.03113553114 | 3.469446952e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/native/all | 0.006671899529 | 0.006671899529 | 1.734723476e-18 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/native/all | -0.09546597277 | -0.09546597277 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/native/all | -0.002060385652 | -0.002060385652 | 4.727121472e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/native/all | 0.5761336243 | 0.5761336243 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/native/all | 0.5761336243 | 0.5761336243 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/native/all | 0.5761336243 | 0.5761336243 | 0 | spearman | yes |
| E3 channel rows: count | primary/ae/native/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/native/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/native/stale_excluded | 58 values | 58 values | 9.887923813e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/native/stale_excluded | 58 values | 58 values | 9.757819552e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/native/stale_excluded | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/native/stale_excluded | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/native/stale_excluded | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/native/stale_excluded | 58 values | 58 values | 8.464908462e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/native/stale_excluded | 38003 | 38003 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/native/stale_excluded | 34916 | 34916 | 0 | exact | yes |
| E3_summary n_events | primary/ae/native/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/native/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/native/stale_excluded | channel_23 | channel_23 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/native/stale_excluded | 0.6284388913 | 0.6284388913 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/native/stale_excluded | 0.8894736842 | 0.8894736842 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/native/stale_excluded | 0.02315789474 | 0.02315789474 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/native/stale_excluded | 0.002631578947 | 0.002631578947 | 2.905661822e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/native/stale_excluded | -0.09271679824 | -0.09271679824 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/native/stale_excluded | 6.867589691e-07 | 6.867589691e-07 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/native/stale_excluded | 0.3637625127 | 0.3637625127 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/native/stale_excluded | 0.3637625127 | 0.3637625127 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/native/stale_excluded | 0.3637625127 | 0.3637625127 | 0 | spearman | yes |
| E3 channel rows: count | primary/ae/native/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/native/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/native/pre_drift | 58 values | 58 values | 9.9312919e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/native/pre_drift | 58 values | 58 values | 9.020562075e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/native/pre_drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/native/pre_drift | 58 values | 58 values | 9.280770596e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/native/pre_drift | 58 values | 58 values | 9.915028867e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/native/pre_drift | 58 values | 58 values | 9.974659987e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/native/pre_drift | 21396 | 21396 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/native/pre_drift | 18734 | 18734 | 0 | exact | yes |
| E3_summary n_events | primary/ae/native/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/native/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/native/pre_drift | channel_64 | channel_64 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/native/pre_drift | 0.7062890594 | 0.7062890594 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/native/pre_drift | 0.8466573165 | 0.8466573165 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/native/pre_drift | 0.05002337541 | 0.05002337541 | 4.857225733e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/native/pre_drift | -0.0002337540907 | -0.0002337540907 | 9.180481896e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/native/pre_drift | -0.2062551745 | -0.2062551745 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/native/pre_drift | 0.004911548888 | 0.004911548888 | 5.811323645e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/native/pre_drift | 0.4876368034 | 0.4876368034 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/native/pre_drift | 0.4876368034 | 0.4876368034 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/native/pre_drift | 0.4876368034 | 0.4876368034 | 0 | spearman | yes |
| E3 channel rows: count | primary/ae/native/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/native/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/native/drift | 58 values | 58 values | 9.627715292e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/native/drift | 58 values | 58 values | 4.683753385e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/native/drift | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/native/drift | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/native/drift | 58 values | 58 values | 9.280770596e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/native/drift | 58 values | 58 values | 8.370040772e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/native/drift | 16825 | 16825 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/native/drift | 16182 | 16182 | 0 | exact | yes |
| E3_summary n_events | primary/ae/native/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/native/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/native/drift | channel_32 | channel_32 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/native/drift | 0.6250123824 | 0.6250123824 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/native/drift | 0.9435196195 | 0.9435196195 | 1.110223025e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/native/drift | 0.0225921522 | 0.0225921522 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/native/drift | 0.000594530321 | 0.000594530321 | 9.36750677e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/native/drift | -0.03570367226 | -0.03570367226 | 3.469446952e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/native/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/native/drift | 0.4785795632 | 0.4785795632 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/native/drift | 0.4785795632 | 0.4785795632 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/native/drift | 0.4785795632 | 0.4785795632 | 0 | spearman | yes |
| E3 channel rows: count | primary/ae/occlusion/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/occlusion/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/occlusion/all | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/occlusion/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/occlusion/all | 58 values | 58 values | 5.551115123e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/occlusion/all | 58 values | 58 values | 7.632783294e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/occlusion/all | 58 values | 58 values | 8.326672685e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/occlusion/all | 58 values | 58 values | 9.020562075e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/occlusion/all | 20000 | 20000 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/occlusion/all | 18280 | 18280 | 0 | exact | yes |
| E3_summary n_events | primary/ae/occlusion/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/occlusion/all | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/occlusion/all | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/occlusion/all | 0.5206043956 | 0.5206043956 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/occlusion/all | 0.866 | 0.866 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/occlusion/all | 0.044 | 0.044 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/occlusion/all | 0.00825 | 0.00825 | 3.469446952e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/occlusion/all | -0.1462912088 | -0.1462912088 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/occlusion/all | -0.01098901099 | -0.01098901099 | 5.03069808e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/occlusion/all | 0.5857315241 | 0.5857315241 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/occlusion/all | 0.5857315241 | 0.5857315241 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/occlusion/all | 0.5857315241 | 0.5857315241 | 0 | spearman | yes |
| E3 channel rows: count | primary/ae/occlusion/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/occlusion/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/occlusion/stale_excluded | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/occlusion/stale_excluded | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/occlusion/stale_excluded | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/occlusion/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/occlusion/stale_excluded | 58 values | 58 values | 9.952975943e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/occlusion/stale_excluded | 58 values | 58 values | 9.952975943e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/occlusion/stale_excluded | 19890 | 19890 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/occlusion/stale_excluded | 18280 | 18280 | 0 | exact | yes |
| E3_summary n_events | primary/ae/occlusion/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/occlusion/stale_excluded | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/occlusion/stale_excluded | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/occlusion/stale_excluded | 0.4897140316 | 0.4897140316 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/occlusion/stale_excluded | 0.8868778281 | 0.8868778281 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/occlusion/stale_excluded | 0.02463549522 | 0.02463549522 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/occlusion/stale_excluded | 0.004273504274 | 0.004273504274 | 1.387778781e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/occlusion/stale_excluded | -0.1504200299 | -0.1504200299 | 2.775557562e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/occlusion/stale_excluded | -0.009616420533 | -0.009616420533 | 1.214306433e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/occlusion/stale_excluded | 0.4271909163 | 0.4271909163 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/occlusion/stale_excluded | 0.4271909163 | 0.4271909163 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/occlusion/stale_excluded | 0.4271909163 | 0.4271909163 | 0 | spearman | yes |
| E3 channel rows: count | primary/ae/occlusion/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/occlusion/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/occlusion/pre_drift | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/occlusion/pre_drift | 58 values | 58 values | 8.73866951e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/occlusion/pre_drift | 58 values | 58 values | 8.326672685e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/occlusion/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/occlusion/pre_drift | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/occlusion/pre_drift | 58 values | 58 values | 9.757819552e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/occlusion/pre_drift | 11213 | 11213 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/occlusion/pre_drift | 9827 | 9827 | 0 | exact | yes |
| E3_summary n_events | primary/ae/occlusion/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/occlusion/pre_drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/occlusion/pre_drift | channel_64 | channel_64 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/occlusion/pre_drift | 0.5482628582 | 0.5482628582 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/occlusion/pre_drift | 0.8340767172 | 0.8340767172 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/occlusion/pre_drift | 0.05441570027 | 0.05441570027 | 6.938893904e-18 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/occlusion/pre_drift | -0.0008920606601 | -0.0008920606601 | 2.699663409e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/occlusion/pre_drift | -0.1812529462 | -0.1812529462 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/occlusion/pre_drift | 0.001787466079 | 0.001787466079 | 5.767955558e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/occlusion/pre_drift | 0.436094176 | 0.436094176 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/occlusion/pre_drift | 0.436094176 | 0.436094176 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/occlusion/pre_drift | 0.436094176 | 0.436094176 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/ae/occlusion/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/occlusion/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/occlusion/drift | 58 values | 58 values | 9.887923813e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/occlusion/drift | 58 values | 58 values | 7.632783294e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/occlusion/drift | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/occlusion/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/occlusion/drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/occlusion/drift | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/occlusion/drift | 8787 | 8787 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/occlusion/drift | 8453 | 8453 | 0 | exact | yes |
| E3_summary n_events | primary/ae/occlusion/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/occlusion/drift | True | True |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/occlusion/drift | channel_32 | channel_32 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/occlusion/drift | 0.3571618246 | 0.3571618246 | 5.551115123e-17 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/occlusion/drift | 0.9533029613 | 0.9533029613 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/occlusion/drift | 0.02505694761 | 0.02505694761 | 3.122502257e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/occlusion/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/occlusion/drift | -0.03866642822 | -0.03866642822 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/occlusion/drift | -0.005947639099 | -0.005947639099 | 3.816391647e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/occlusion/drift | 0.2960776797 | 0.2960776797 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/occlusion/drift | 0.2960776797 | 0.2960776797 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/occlusion/drift | 0.2960776797 | 0.2960776797 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/ae/raw/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/raw/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/raw/all | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/raw/all | 58 values | 58 values | 9.194034423e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/raw/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/raw/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/raw/all | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/raw/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/raw/all | 38221 | 38221 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/raw/all | 34916 | 34916 | 0 | exact | yes |
| E3_summary n_events | primary/ae/raw/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/raw/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/raw/all | channel_58 | channel_58 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/raw/all | 0.700551535 | 0.700551535 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/raw/all | 0.86996337 | 0.86996337 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/raw/all | 0.02590266876 | 0.02590266876 | 2.081668171e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/raw/all | -0.0009157509158 | -0.0009157509158 | 6.797947621e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/raw/all | -0.01991792384 | -0.01991792384 | 2.775557562e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/raw/all | 0.002060385652 | 0.002060385652 | 1.431146868e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/raw/all | 0.09743913574 | 0.09743913574 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/raw/all | 0.09743913574 | 0.09743913574 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/raw/all | 0.09743913574 | 0.09743913574 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/ae/raw/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/raw/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/raw/stale_excluded | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/raw/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/raw/stale_excluded | 58 values | 58 values | 8.847089727e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/raw/stale_excluded | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/raw/stale_excluded | 58 values | 58 values | 8.847089727e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/raw/stale_excluded | 58 values | 58 values | 9.974659987e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/raw/stale_excluded | 38003 | 38003 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/raw/stale_excluded | 34916 | 34916 | 0 | exact | yes |
| E3_summary n_events | primary/ae/raw/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/raw/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/raw/stale_excluded | channel_58 | channel_58 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/raw/stale_excluded | 0.6284388913 | 0.6284388913 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/raw/stale_excluded | 0.8894736842 | 0.8894736842 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/raw/stale_excluded | 0.02 | 0.02 | 1.734723476e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/raw/stale_excluded | -0.0006578947368 | -0.0006578947368 | 3.501973017e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/raw/stale_excluded | -0.0199175282 | -0.0199175282 | 9.714451465e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/raw/stale_excluded | 0.003434806911 | 0.003434806911 | 9.801187639e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/raw/stale_excluded | -0.02159771297 | -0.02159771297 | 7.632783294e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/raw/stale_excluded | -0.02159771297 | -0.02159771297 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/raw/stale_excluded | -0.02159771297 | -0.02159771297 | 7.632783294e-17 | spearman | yes |
| E3 channel rows: count | primary/ae/raw/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/raw/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/raw/pre_drift | 58 values | 58 values | 9.627715292e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/raw/pre_drift | 58 values | 58 values | 9.9312919e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/raw/pre_drift | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/raw/pre_drift | 58 values | 58 values | 8.543513119e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/raw/pre_drift | 58 values | 58 values | 9.974659987e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/raw/pre_drift | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/raw/pre_drift | 21396 | 21396 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/raw/pre_drift | 18734 | 18734 | 0 | exact | yes |
| E3_summary n_events | primary/ae/raw/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/raw/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/raw/pre_drift | channel_64 | channel_64 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/raw/pre_drift | 0.7062890594 | 0.7062890594 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/raw/pre_drift | 0.8466573165 | 0.8466573165 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/raw/pre_drift | 0.01215521272 | 0.01215521272 | 5.204170428e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/raw/pre_drift | -0.0009350163628 | -0.0009350163628 | 6.722053469e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/raw/pre_drift | -0.001785213525 | -0.001785213525 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/raw/pre_drift | 0.004464285714 | 0.004464285714 | 9.801187639e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/raw/pre_drift | -0.1469662871 | -0.1469662871 | 8.326672685e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/raw/pre_drift | -0.1469662871 | -0.1469662871 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/raw/pre_drift | -0.1469662871 | -0.1469662871 | 8.326672685e-17 | spearman | yes |
| E3 channel rows: count | primary/ae/raw/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/raw/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/raw/drift | 58 values | 58 values | 9.36750677e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/raw/drift | 58 values | 58 values | 0 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/raw/drift | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/raw/drift | 58 values | 58 values | 9.627715292e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/raw/drift | 58 values | 58 values | 9.280770596e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/raw/drift | 58 values | 58 values | 9.974659987e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/raw/drift | 16825 | 16825 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/raw/drift | 16182 | 16182 | 0 | exact | yes |
| E3_summary n_events | primary/ae/raw/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/raw/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/raw/drift | channel_58 | channel_58 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/raw/drift | 0.6250123824 | 0.6250123824 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/raw/drift | 0.9435196195 | 0.9435196195 | 1.110223025e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/raw/drift | 0.009512485137 | 0.009512485137 | 6.591949209e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/raw/drift | -0.000594530321 | -0.000594530321 | 8.272462576e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/raw/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/raw/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/raw/drift | 0.2012541664 | 0.2012541664 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/raw/drift | 0.2012541664 | 0.2012541664 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/raw/drift | 0.2012541664 | 0.2012541664 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/ae/feature/all | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/feature/all | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/feature/all | 58 values | 58 values | 9.540979118e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/feature/all | 58 values | 58 values | 9.844555726e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/feature/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/feature/all | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/feature/all | 58 values | 58 values | 9.562663161e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/feature/all | 58 values | 58 values | 9.71174096e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/feature/all | 38221 | 38221 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/feature/all | 34916 | 34916 | 0 | exact | yes |
| E3_summary n_events | primary/ae/feature/all | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/feature/all | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/feature/all | channel_76 | channel_76 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/feature/all | 0.700551535 | 0.700551535 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/feature/all | 0.86996337 | 0.86996337 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/feature/all | 0.0138670853 | 0.0138670853 | 2.255140519e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/feature/all | 0.001700680272 | 0.001700680272 | 4.531965081e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/feature/all | -0.03296617043 | -0.03296617043 | 8.326672685e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/feature/all | 0.001030480338 | 0.001030480338 | 3.77302356e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/feature/all | 0.5119229412 | 0.5119229412 | 0 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/feature/all | 0.5119229412 | 0.5119229412 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/feature/all | 0.5119229412 | 0.5119229412 | 0 | spearman | yes |
| E3 channel rows: count | primary/ae/feature/stale_excluded | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/feature/stale_excluded | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/feature/stale_excluded | 58 values | 58 values | 9.540979118e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/feature/stale_excluded | 58 values | 58 values | 9.887923813e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/feature/stale_excluded | 58 values | 58 values | 7.199102425e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/feature/stale_excluded | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/feature/stale_excluded | 58 values | 58 values | 9.562663161e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/feature/stale_excluded | 58 values | 58 values | 9.974659987e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/feature/stale_excluded | 38003 | 38003 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/feature/stale_excluded | 34916 | 34916 | 0 | exact | yes |
| E3_summary n_events | primary/ae/feature/stale_excluded | 91 | 91 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/feature/stale_excluded | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/feature/stale_excluded | channel_16 | channel_16 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/feature/stale_excluded | 0.6284388913 | 0.6284388913 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/feature/stale_excluded | 0.8894736842 | 0.8894736842 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/feature/stale_excluded | 0.008421052632 | 0.008421052632 | 9.540979118e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/feature/stale_excluded | 0.0007894736842 | 0.0007894736842 | 6.212478448e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/feature/stale_excluded | -0.02472259998 | -0.02472259998 | 6.938893904e-18 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/feature/stale_excluded | 0.002404523877 | 0.002404523877 | 7.589415207e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/feature/stale_excluded | 0.3663880364 | 0.3663880364 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/feature/stale_excluded | 0.3663880364 | 0.3663880364 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/feature/stale_excluded | 0.3663880364 | 0.3663880364 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/ae/feature/pre_drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/feature/pre_drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/feature/pre_drift | 58 values | 58 values | 9.757819552e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/feature/pre_drift | 58 values | 58 values | 9.801187639e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/feature/pre_drift | 58 values | 58 values | 9.714451465e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/feature/pre_drift | 58 values | 58 values | 9.194034423e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/feature/pre_drift | 58 values | 58 values | 9.915028867e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/feature/pre_drift | 58 values | 58 values | 9.974659987e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/feature/pre_drift | 21396 | 21396 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/feature/pre_drift | 18734 | 18734 | 0 | exact | yes |
| E3_summary n_events | primary/ae/feature/pre_drift | 70 | 70 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/feature/pre_drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/feature/pre_drift | channel_64 | channel_64 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/feature/pre_drift | 0.7062890594 | 0.7062890594 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/feature/pre_drift | 0.8466573165 | 0.8466573165 | 0 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/feature/pre_drift | 0.02431042543 | 0.02431042543 | 3.469446952e-18 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/feature/pre_drift | -0.001402524544 | -0.001402524544 | 3.989863995e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/feature/pre_drift | -0.02320360281 | -0.02320360281 | 7.285838599e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/feature/pre_drift | 0.004911548888 | 0.004911548888 | 5.811323645e-17 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/feature/pre_drift | 0.4497693435 | 0.4497693435 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/feature/pre_drift | 0.4497693435 | 0.4497693435 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/feature/pre_drift | 0.4497693435 | 0.4497693435 | 5.551115123e-17 | spearman | yes |
| E3 channel rows: count | primary/ae/feature/drift | 58 | 58 | 0 | exact | yes |
| E3 channel rows: channel names and order | primary/ae/feature/drift | True | True |  | exact | yes |
| E3 channel rows: fa_top_frequency (n=58, matched=58) | primary/ae/feature/drift | 58 values | 58 values | 9.714451465e-17 | share | yes |
| E3 channel rows: delta_muc (n=58, matched=58) | primary/ae/feature/drift | 58 values | 58 values | 4.683753385e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_5 (n=58, matched=58) | primary/ae/feature/drift | 58 values | 58 values | 8.73866951e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_10 (n=58, matched=58) | primary/ae/feature/drift | 58 values | 58 values | 9.36750677e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_20 (n=58, matched=58) | primary/ae/feature/drift | 58 values | 58 values | 9.280770596e-17 | ordering_mean | yes |
| E3 channel rows: delta_fa_40 (n=58, matched=58) | primary/ae/feature/drift | 58 values | 58 values | 9.540979118e-17 | ordering_mean | yes |
| E3_summary n_episodes | primary/ae/feature/drift | 16825 | 16825 | 0 | exact | yes |
| E3_summary n_fa | primary/ae/feature/drift | 16182 | 16182 | 0 | exact | yes |
| E3_summary n_events | primary/ae/feature/drift | 21 | 21 | 0 | exact | yes |
| E3_summary capped_subsample | primary/ae/feature/drift | False | False |  | exact | yes |
| E3_summary channel_of_max_delta_fa_10 | primary/ae/feature/drift | channel_32 | channel_32 |  | exact | yes |
| E3_summary muc_score_only | primary/ae/feature/drift | 0.6250123824 | 0.6250123824 | 0 | ordering_mean | yes |
| E3_summary base_fa_10 | primary/ae/feature/drift | 0.9435196195 | 0.9435196195 | 1.110223025e-16 | ordering_mean | yes |
| E3_summary max_delta_fa_10 | primary/ae/feature/drift | 0.01189060642 | 0.01189060642 | 4.163336342e-17 | ordering_mean | yes |
| E3_summary median_delta_fa_10 | primary/ae/feature/drift | -0.000594530321 | -0.000594530321 | 8.272462576e-17 | ordering_mean | yes |
| E3_summary min_delta_muc | primary/ae/feature/drift | -0.005950612043 | -0.005950612043 | 4.683753385e-17 | ordering_mean | yes |
| E3_summary median_delta_muc | primary/ae/feature/drift | 0 | 0 | 0 | ordering_mean | yes |
| E3_summary spearman_fa_top_freq_vs_delta_fa_10 | primary/ae/feature/drift | 0.3282253811 | 0.3282253811 | 5.551115123e-17 | spearman | yes |
| E3_summary spearman after rounding both vectors to 12 decimals (tie-robust) | primary/ae/feature/drift | 0.3282253811 | 0.3282253811 | 0 | spearman | yes |
| E3_summary spearman recomputed from pipeline's own channel rows | primary/ae/feature/drift | 0.3282253811 | 0.3282253811 | 5.551115123e-17 | spearman | yes |
