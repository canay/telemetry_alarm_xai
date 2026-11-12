# Independent recomputation: ESA-ADB Mission1 bounded arm
- recompute_id: F07-ESA-ADB-RECOMPUTE; operation f07-rb4-esa-adb-revision-20260926
- recomputer: claude-fable-5-1 (Claude Code CLI, guarded); independent of the editor model claude-opus-5-5
- recomputed_at: 2026-09-28T04:44:56+03:00
- FINAL.json SHA-256 (computed): `bb15984da89c7763f3d0be44a02c5b758330207ecdd26b05ef274312fdcaed52` (matches the prompt: True)
- Raw inputs: manifest SHA-256 `5f633d7a30b30cc7bf047b3df0b11f62085bc298cb8b53f6e0d07b3756a131b2`; 163 of 163 files verified, 0 mismatched, 2350133636 bytes

## Verdict: **CONFIRMED**

Recomputed the minimum scope of FINAL.json from the label tables, meta/grid, replicate scores, episode, attribution and event-mass artifacts with independent code. 4059 comparisons, 0 mismatches. Test events, affected sets, thresholds, flags, episodes, detection, per-event AUROC, H-E1 statistics and bounds (k = 5, passes = 5, verdict SUPPORTED), E2 peak-mass concentration and the E4 recall, chance recall and VOR quantities agree with the pipeline for both channel sets. Verdict: CONFIRMED.

Comparisons: 4059. Mismatches: 0.

## What was recomputed (own code under recompute/code/, no pipeline source read)
1. Events and affected sets from labels.csv / anomaly_types.csv / channels.csv: test events by category, m per event, m = C exclusions, sub-periods, overlapping pairs (both channel sets).
2. Threshold (0.99 quantile of the nominal validation ensemble score), flags, episodes and episode peaks from the replicate scores; detection per event from the event windows; detected-event counts; nominal flag rate and chance event recall.
3. Per-event channel-ranking AUROC (Mann-Whitney U with average ranks) of the four mass sources from eval/event_masses_<model>.npz, per-detector means over the four strata; replicate normalization of native and occlusion masses; event peak windows.
4. H-E1: n, native assay statistic and bootstrap bound (seed 20260926+100+model_index), D, primary bootstrap LB (seed 20260926+model_index), Student-t LB, two-sided interval, feature bound (seed +300), class-cluster bound (seed +200), pass flags, k and the verdict.
5. E2 peak-mass concentration (mean normalized entropy, dominant channel and share, top-three share) over false-alarm and true-alarm episodes for native, occlusion, raw and feature masses, honoring the 20,000-episode model-call cap (subsample re-derived from default_rng(20260926+model_index)).
6. E4: event recall, chance event recall at the realized nominal flag rate, and the VOR corrected event-wise TPe/FNe/FPe/FPt/Nt/Pre/Rece/F0.5e for both settings; plus sub-period counts, staleness shares, window AUROC/AP as optional checks.

## Key recomputed values

| detector | n | native mean AUROC | assay LB | D | bootstrap LB | Student-t LB | pass |
|---|---|---|---|---|---|---|---|
| lr | 74 | 0.616358 | 0.580919 | 0.100553 | 0.054037 | 0.054376 | True |
| iforest | 85 | 0.716000 | 0.681992 | 0.040484 | 0.024401 | 0.024113 | True |
| hgb | 54 | 0.652675 | 0.612631 | 0.086270 | 0.019593 | 0.020199 | True |
| pca | 80 | 0.738127 | 0.700850 | -0.008937 | -0.037021 | -0.037222 | True |
| ae | 82 | 0.716051 | 0.679945 | 0.041279 | 0.010315 | 0.008848 | True |

k = 5, passes = 5, required = 4, verdict **SUPPORTED** (Student-t: SUPPORTED).

| set | detector | episodes | FA | TA | detected / scoreable | recall | chance recall | VOR-all Pre | Rece | F0.5e |
|---|---|---|---|---|---|---|---|---|---|---|
| primary | lr | 39868 | 38925 | 943 | 76 / 91 | 0.8352 | 0.9809 | 0.00111988 | 0.8352 | 0.00139938 |
| primary | dtree | 86 | 0 | 86 | 20 / 91 | 0.2198 | 0.0000 | 0.999989 | 0.2198 | 0.584792 |
| primary | iforest | 95066 | 84527 | 10539 | 87 / 91 | 0.9560 | 0.9176 | 0.000732656 | 0.9560 | 0.000915644 |
| primary | hgb | 23582 | 20710 | 2872 | 56 / 91 | 0.6154 | 0.9020 | 0.00227762 | 0.6154 | 0.00284439 |
| primary | pca | 30169 | 27515 | 2654 | 82 / 91 | 0.9011 | 0.8766 | 0.00255023 | 0.9011 | 0.00318553 |
| primary | ae | 38221 | 34916 | 3305 | 84 / 91 | 0.9231 | 0.8848 | 0.00200759 | 0.9231 | 0.00250813 |
| light | lr | 112878 | 98461 | 13098 | 65 / 65 | 1.0000 | 0.9150 | 0.000414902 | 1.0000 | 0.000518574 |
| light | dtree | 78787 | 71318 | 6537 | 54 / 65 | 0.8308 | 0.9741 | 0.000396081 | 0.8308 | 0.000495043 |
| light | iforest | 57802 | 49929 | 7090 | 61 / 65 | 0.9385 | 0.7558 | 0.00104032 | 0.9385 | 0.00130004 |
| light | hgb | 47257 | 41885 | 5012 | 63 / 65 | 0.9692 | 0.9931 | 0.000581712 | 0.9692 | 0.000727031 |
| light | pca | 9007 | 6875 | 2042 | 62 / 65 | 0.9538 | 0.5089 | 0.00875622 | 0.9538 | 0.0109202 |
| light | ae | 68273 | 60728 | 6610 | 62 / 65 | 0.9538 | 0.8261 | 0.000823535 | 0.9538 | 0.0010292 |

## Tolerances
- **exact**: counts, flags, verdicts, seeds, IDs, channel names, event sets, window indices, Hit@k, best rank
- **share (1e-12)**: ratios of integer counts and means of 0/1 indicators (recall, shares, rates), thresholds and quantiles, normalized-mass consistency, VOR Pre/Rece/F0.5e; these are algebraically identical quantities so only floating-point summation order can differ
- **mean (1e-12)**: per-event AUROC (exact rational values from ranks), per-detector mean AUROC, D, bootstrap and Student-t bounds (identical RNG stream and quantile method)
- **entropy (1e-9)**: mean normalized Shannon entropy over up to 1e5 episodes (x log x summation order)
- **auroc_win (1e-9)**: window AUROC / AP over 1.47e6 windows (optional)
- **seconds (1e-3)**: VOR FPt and Nt in seconds; label times carry millisecond precision

## Discrepancies
None. Every comparison matched within its stated tolerance.

## Interpretation notes
- True-alarm episodes: the pipeline counts an episode as true alarm when it overlaps at least one SCOREABLE event of the channel set (m >= 1). In the lightweight set, episodes overlapping only test events that touch none of channels 41-46 are reported as other_labeled_episodes. The recomputation reproduces both counts under this reading; FINAL E2 says 'overlapping at least one event' without the m >= 1 qualifier.
- VOR Nt uses the test period [2007-01-01, grid_end = 2014-01-01T00:00:00] minus the union of all test-event segments (anomalies and rare events, any channel) in both settings, and FPt is the alarm-span union outside that same event union in both settings; FPe is the false-alarm episode count (episodes overlapping no labeled segment) in both settings.
- Event peak window recomputed as the first argmax of the ensemble-mean score over the event's valid test windows; it agrees with eval peak_windows for every detected event.
- Secondary ranking metrics (Hit@1, Hit@3, best rank, R-precision, top channel) use descending stable argsort (ties by lowest channel index); they are optional here and reported as such.

## Checks not run
- E3 (DeltaFA@f, DeltaMUC, Spearman) and E3_channel_rows.csv / E3_summary.csv: outside the minimum scope; the equal-event MUC-AUC definition (eq. muc-area) is referenced but not spelled out in FINAL.json
- equal-event MUC-AUC0.40 (muc_equal_score_only, muc_equal_attainable, stale-excluded and per-sub-period MUC values): outside the minimum scope; definition referenced to the manuscript, not reproducible from FINAL.json alone
- episode_rows.csv column tau (tail surprisal) and the top_aggregated_* columns: tail surprisal and the tau-weighted aggregation are defined by reference to external code, not in FINAL.json; the other episode_rows columns were compared
- E2 aggregated (tau-weighted) masses, stale_excluded and per-sub-period E2 variants: outside the minimum scope (peak masses, variant 'all' were recomputed); tail-surprisal weights are defined by reference to external code
- raw and feature deviation masses at event and episode peak windows from standardized features: Z.f32 and braw/ are excluded by design; the stored normalized masses were used as inputs, with the event-peak vs episode-peak consistency check as the only cross-check
- native and occlusion attributions themselves (model calls): model binaries are excluded by design; only normalization, replicate averaging, the cap subsample and the query windows were verified
- zero-variance guard derivation: stats.json reports no guarded columns or channels; not re-derived from Z.f32 (excluded)

## Verified artifacts (compared and hash-confirmed)
- `results/DECISION_H_E1.json` sha256 `fe04fa7c95eda0487729881cd91ff497ea707b191c4bad0db145627f812e54f3`
- `results/light/E1_event_rows.csv` sha256 `e3fe404136e07aba2c405584a477cdb56da0c52dd4d5ad656e273adf0101059f`
- `results/light/E1_summary.csv` sha256 `0a9e392ec24ca48a5a9fba91b2e39cfdb3fdfc3e2998c054d2048343e52ee3d7`
- `results/light/E2_summary.csv` sha256 `4dc090de3c8a04ff32f437fe306533265a75becaad6854a3e28e8d4d9b22fd08`
- `results/light/E4_detection.csv` sha256 `266782b6a0bfe0d59ad710c49c4b98258962c42ffa67eaa2d063f692e8cd33f3`
- `results/light/E4_subperiod.csv` sha256 `b0068498fb37c276f7d6ee1c71336a98492e4d94d03e5518301990b65cbbba57`
- `results/light/E4_year_context.csv` sha256 `a15af8664e18c5b02da8ea84eabb067d2693468463e44ed37518850742ab39c7`
- `results/light/episode_rows.csv` sha256 `44c2be55e80f0c0dc1ea783b6def6f683828c404757aa6ff72acdfea4cd8056d`
- `results/light/EVAL_SUMMARY.json` sha256 `420cf2a79bda58509647111838e4091d832f81cf5d816cec581373bbe3acea91`
- `results/primary/E1_event_rows.csv` sha256 `417bb2c94210b286c3b427945e7b6d0d9b37782ec2a1e83bd781f805eabdd2d0`
- `results/primary/E1_summary.csv` sha256 `b18f9ebc2e9fc4e230296f54f17028f50261179218e5e2b5f675ea73a9dcf088`
- `results/primary/E2_summary.csv` sha256 `831a08db6df18be541b7ba010b2f3409c3e1eb5c5c7f32bb0ddf9d7d582ffcbb`
- `results/primary/E4_detection.csv` sha256 `bb02667cffdd2d61a55932480e8ef1d11bed956b1b0cd50451138af2375d83b3`
- `results/primary/E4_subperiod.csv` sha256 `5f4102954f631015813e7c43675b28996e0a5abf82b7b4f5644eb78c790626e6`
- `results/primary/E4_year_context.csv` sha256 `3f1af8ea55d728b11b698e3812932a0fb0ccaa9e1e563bda5b1a32094561fcd4`
- `results/primary/episode_rows.csv` sha256 `baedafd2deb7c20146382e6d145c78714634947100b3461932bf29a85aee91ef`
- `results/primary/EVAL_SUMMARY.json` sha256 `6082a47fc1f39d3139b03a6a5566048ef014f47448f8e8ec9556ce2bb1f537a2`

## Result files hashed but not compared
- `results/primary/E3_channel_rows.csv` sha256 `63963e54b5e7a6307046131d11aa6dc65fb48c24c5a7772a23fade40315a1b20`
- `results/primary/E3_summary.csv` sha256 `8dbc3c2079a9cbec0e9a52dcf2dceb37e9435fcdfd1987224de180fa63da164c`

## Comparison table (grouped rows report max abs diff over the rows)

| quantity | scope | pipeline | recomputed | abs diff | tol | match |
|---|---|---|---|---|---|---|
| channels C | primary | 58 | 58 | 0 | exact | yes |
| test_events_total | primary | 91 | 91 | 0 | exact | yes |
| scoreable_events | primary | 91 | 91 | 0 | exact | yes |
| events_with_0_lt_m_lt_C | primary | 89 | 89 | 0 | exact | yes |
| events_with_m_equal_C | primary | 2 | 2 | 0 | exact | yes |
| events_without_valid_window | primary | 0 | 0 | 0 | exact | yes |
| scoreable_by_category[Anomaly] | primary | 55 | 55 | 0 | exact | yes |
| scoreable_by_category[Rare Event] | primary | 36 | 36 | 0 | exact | yes |
| scoreable_by_subperiod[pre_drift] | primary | 70 | 70 | 0 | exact | yes |
| stale_valid_test_window_share[pre_drift] | primary | 0.0155697 | 0.0155697 | 0 | share | yes |
| scoreable_by_subperiod[drift] | primary | 21 | 21 | 0 | exact | yes |
| stale_valid_test_window_share[drift] | primary | 0 | 0 | 0 | share | yes |
| overlapping_test_event_pairs | primary | 10 | 10 | 0 | exact | yes |
| test_gap_label_rows | primary | 0 | 0 | 0 | exact | yes |
| test_label_rows | primary | 1711 | 1711 | 0 | exact | yes |
| guarded_feature_channels (count) | primary | 0 | 0 | 0 | exact | yes |
| channels C | light | 6 | 6 | 0 | exact | yes |
| test_events_total | light | 91 | 91 | 0 | exact | yes |
| scoreable_events | light | 65 | 65 | 0 | exact | yes |
| events_with_0_lt_m_lt_C | light | 3 | 3 | 0 | exact | yes |
| events_with_m_equal_C | light | 62 | 62 | 0 | exact | yes |
| events_without_valid_window | light | 0 | 0 | 0 | exact | yes |
| scoreable_by_category[Anomaly] | light | 29 | 29 | 0 | exact | yes |
| scoreable_by_category[Rare Event] | light | 36 | 36 | 0 | exact | yes |
| scoreable_by_subperiod[pre_drift] | light | 51 | 51 | 0 | exact | yes |
| stale_valid_test_window_share[pre_drift] | light | 0 | 0 | 0 | share | yes |
| scoreable_by_subperiod[drift] | light | 14 | 14 | 0 | exact | yes |
| stale_valid_test_window_share[drift] | light | 0 | 0 | 0 | share | yes |
| overlapping_test_event_pairs | light | 10 | 10 | 0 | exact | yes |
| test_gap_label_rows | light | 0 | 0 | 0 | exact | yes |
| test_label_rows | light | 1711 | 1711 | 0 | exact | yes |
| guarded_feature_channels (count) | light | 0 | 0 | 0 | exact | yes |
| m per event (affected-set size) | primary E1_event_rows | 91 rows | 91 rows match | 0 | exact | yes |
| C per event row | primary E1_event_rows | 91 rows | 91 rows match | 0 | exact | yes |
| detected event set (sorted IDs) == recomputed | primary/lr | id_11,id_116,id_117,id_118,id_119,id_120,id_121,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_131,id_132,id_133,id_134,id_135,id_136,id_137,id_138,id_139,id_140,id_141,id_142,id_143,id_145,id_146,id_147,id_148,id_149,id_15,id_150,id_152,id_153,id_154,id_155,id_156,id_157,id_159,id_160,id_161,id_162,id_164,id_165,id_166,id_169,id_171,id_172,id_176,id_18,id_180,id_183,id_184,id_186,id_187,id_20,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_40,id_43,id_44,id_46,id_47,id_48,id_49,id_50,id_51,id_55 | id_11,id_116,id_117,id_118,id_119,id_120,id_121,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_131,id_132,id_133,id_134,id_135,id_136,id_137,id_138,id_139,id_140,id_141,id_142,id_143,id_145,id_146,id_147,id_148,id_149,id_15,id_150,id_152,id_153,id_154,id_155,id_156,id_157,id_159,id_160,id_161,id_162,id_164,id_165,id_166,id_169,id_171,id_172,id_176,id_18,id_180,id_183,id_184,id_186,id_187,id_20,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_40,id_43,id_44,id_46,id_47,id_48,id_49,id_50,id_51,id_55 |  | exact | yes |
| eval event_ids order == ID-string order of recomputed detected events | primary/lr | True | True |  | exact | yes |
| eval peak_windows == argmax ensemble score over event windows | primary/lr | True | True |  | exact | yes |
| E1 per-event AUROC | primary/lr (4 sources) | 304 rows | 304 rows match | 0 | mean | yes |
| E1 per-event peak_window | primary/lr | 304 rows | 304 rows match | 0 | exact | yes |
| E1 per-event peak_stale | primary/lr | 304 rows | 304 rows match | 0 | exact | yes |
| E1 per-event top_channel | primary/lr | 304 rows | 304 rows match | 0 | exact | yes |
| E1 per-event hit1 (secondary) | primary/lr | 304 rows | 304 rows match | 0 | exact | yes |
| E1 per-event hit3 (secondary) | primary/lr | 304 rows | 304 rows match | 0 | exact | yes |
| E1 per-event best_rank (secondary) | primary/lr | 304 rows | 304 rows match | 0 | exact | yes |
| E1 per-event r_precision (secondary) | primary/lr | 304 rows | 304 rows match | 0 | share | yes |
| E1 per-event subperiod | primary/lr | 304 rows | 304 rows match | 0 | exact | yes |
| E1 per-event category/class | primary/lr | 304 rows | 304 rows match | 0 | exact | yes |
| detected event set (sorted IDs) == recomputed | primary/dtree | id_116,id_117,id_122,id_123,id_124,id_134,id_136,id_138,id_14,id_140,id_145,id_15,id_154,id_166,id_18,id_180,id_186,id_187,id_34,id_44 | id_116,id_117,id_122,id_123,id_124,id_134,id_136,id_138,id_14,id_140,id_145,id_15,id_154,id_166,id_18,id_180,id_186,id_187,id_34,id_44 |  | exact | yes |
| eval event_ids order == ID-string order of recomputed detected events | primary/dtree | True | True |  | exact | yes |
| eval peak_windows == argmax ensemble score over event windows | primary/dtree | True | True |  | exact | yes |
| E1 per-event AUROC | primary/dtree (4 sources) | 80 rows | 80 rows match | 0 | mean | yes |
| E1 per-event peak_window | primary/dtree | 80 rows | 80 rows match | 0 | exact | yes |
| E1 per-event peak_stale | primary/dtree | 80 rows | 80 rows match | 0 | exact | yes |
| E1 per-event top_channel | primary/dtree | 80 rows | 80 rows match | 0 | exact | yes |
| E1 per-event hit1 (secondary) | primary/dtree | 80 rows | 80 rows match | 0 | exact | yes |
| E1 per-event hit3 (secondary) | primary/dtree | 80 rows | 80 rows match | 0 | exact | yes |
| E1 per-event best_rank (secondary) | primary/dtree | 80 rows | 80 rows match | 0 | exact | yes |
| E1 per-event r_precision (secondary) | primary/dtree | 80 rows | 80 rows match | 0 | share | yes |
| E1 per-event subperiod | primary/dtree | 80 rows | 80 rows match | 0 | exact | yes |
| E1 per-event category/class | primary/dtree | 80 rows | 80 rows match | 0 | exact | yes |
| detected event set (sorted IDs) == recomputed | primary/iforest | id_11,id_115,id_116,id_117,id_118,id_119,id_120,id_121,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_131,id_132,id_133,id_134,id_135,id_136,id_137,id_138,id_139,id_14,id_140,id_141,id_142,id_143,id_145,id_146,id_147,id_148,id_149,id_15,id_150,id_152,id_153,id_154,id_155,id_156,id_157,id_159,id_160,id_161,id_162,id_164,id_165,id_166,id_169,id_171,id_172,id_174,id_175,id_176,id_177,id_178,id_179,id_18,id_180,id_181,id_182,id_183,id_184,id_186,id_187,id_188,id_189,id_20,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_43,id_44,id_46,id_47,id_48,id_49,id_50,id_51,id_55 | id_11,id_115,id_116,id_117,id_118,id_119,id_120,id_121,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_131,id_132,id_133,id_134,id_135,id_136,id_137,id_138,id_139,id_14,id_140,id_141,id_142,id_143,id_145,id_146,id_147,id_148,id_149,id_15,id_150,id_152,id_153,id_154,id_155,id_156,id_157,id_159,id_160,id_161,id_162,id_164,id_165,id_166,id_169,id_171,id_172,id_174,id_175,id_176,id_177,id_178,id_179,id_18,id_180,id_181,id_182,id_183,id_184,id_186,id_187,id_188,id_189,id_20,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_43,id_44,id_46,id_47,id_48,id_49,id_50,id_51,id_55 |  | exact | yes |
| eval event_ids order == ID-string order of recomputed detected events | primary/iforest | True | True |  | exact | yes |
| eval peak_windows == argmax ensemble score over event windows | primary/iforest | True | True |  | exact | yes |
| E1 per-event AUROC | primary/iforest (4 sources) | 348 rows | 348 rows match | 0 | mean | yes |
| E1 per-event peak_window | primary/iforest | 348 rows | 348 rows match | 0 | exact | yes |
| E1 per-event peak_stale | primary/iforest | 348 rows | 348 rows match | 0 | exact | yes |
| E1 per-event top_channel | primary/iforest | 348 rows | 348 rows match | 0 | exact | yes |
| E1 per-event hit1 (secondary) | primary/iforest | 348 rows | 348 rows match | 0 | exact | yes |
| E1 per-event hit3 (secondary) | primary/iforest | 348 rows | 348 rows match | 0 | exact | yes |
| E1 per-event best_rank (secondary) | primary/iforest | 348 rows | 348 rows match | 0 | exact | yes |
| E1 per-event r_precision (secondary) | primary/iforest | 348 rows | 348 rows match | 0 | share | yes |
| E1 per-event subperiod | primary/iforest | 348 rows | 348 rows match | 0 | exact | yes |
| E1 per-event category/class | primary/iforest | 348 rows | 348 rows match | 0 | exact | yes |
| detected event set (sorted IDs) == recomputed | primary/hgb | id_115,id_116,id_117,id_123,id_124,id_125,id_128,id_131,id_132,id_133,id_134,id_135,id_136,id_138,id_139,id_14,id_140,id_143,id_145,id_146,id_147,id_15,id_150,id_152,id_153,id_154,id_155,id_159,id_160,id_161,id_162,id_164,id_165,id_166,id_169,id_175,id_18,id_180,id_181,id_182,id_183,id_184,id_186,id_187,id_188,id_189,id_26,id_27,id_33,id_34,id_42,id_44,id_48,id_49,id_51,id_55 | id_115,id_116,id_117,id_123,id_124,id_125,id_128,id_131,id_132,id_133,id_134,id_135,id_136,id_138,id_139,id_14,id_140,id_143,id_145,id_146,id_147,id_15,id_150,id_152,id_153,id_154,id_155,id_159,id_160,id_161,id_162,id_164,id_165,id_166,id_169,id_175,id_18,id_180,id_181,id_182,id_183,id_184,id_186,id_187,id_188,id_189,id_26,id_27,id_33,id_34,id_42,id_44,id_48,id_49,id_51,id_55 |  | exact | yes |
| eval event_ids order == ID-string order of recomputed detected events | primary/hgb | True | True |  | exact | yes |
| eval peak_windows == argmax ensemble score over event windows | primary/hgb | True | True |  | exact | yes |
| E1 per-event AUROC | primary/hgb (4 sources) | 224 rows | 224 rows match | 0 | mean | yes |
| E1 per-event peak_window | primary/hgb | 224 rows | 224 rows match | 0 | exact | yes |
| E1 per-event peak_stale | primary/hgb | 224 rows | 224 rows match | 0 | exact | yes |
| E1 per-event top_channel | primary/hgb | 224 rows | 224 rows match | 0 | exact | yes |
| E1 per-event hit1 (secondary) | primary/hgb | 224 rows | 224 rows match | 0 | exact | yes |
| E1 per-event hit3 (secondary) | primary/hgb | 224 rows | 224 rows match | 0 | exact | yes |
| E1 per-event best_rank (secondary) | primary/hgb | 224 rows | 224 rows match | 0 | exact | yes |
| E1 per-event r_precision (secondary) | primary/hgb | 224 rows | 224 rows match | 0 | share | yes |
| E1 per-event subperiod | primary/hgb | 224 rows | 224 rows match | 0 | exact | yes |
| E1 per-event category/class | primary/hgb | 224 rows | 224 rows match | 0 | exact | yes |
| detected event set (sorted IDs) == recomputed | primary/pca | id_11,id_115,id_116,id_117,id_120,id_121,id_122,id_123,id_124,id_125,id_127,id_128,id_129,id_130,id_131,id_132,id_133,id_134,id_135,id_136,id_138,id_139,id_14,id_140,id_141,id_142,id_143,id_145,id_146,id_147,id_148,id_149,id_15,id_150,id_152,id_153,id_154,id_155,id_156,id_157,id_159,id_160,id_161,id_162,id_164,id_165,id_166,id_169,id_171,id_172,id_174,id_175,id_176,id_177,id_178,id_179,id_18,id_180,id_181,id_182,id_183,id_184,id_186,id_187,id_188,id_189,id_20,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_43,id_44,id_46,id_48,id_49,id_51 | id_11,id_115,id_116,id_117,id_120,id_121,id_122,id_123,id_124,id_125,id_127,id_128,id_129,id_130,id_131,id_132,id_133,id_134,id_135,id_136,id_138,id_139,id_14,id_140,id_141,id_142,id_143,id_145,id_146,id_147,id_148,id_149,id_15,id_150,id_152,id_153,id_154,id_155,id_156,id_157,id_159,id_160,id_161,id_162,id_164,id_165,id_166,id_169,id_171,id_172,id_174,id_175,id_176,id_177,id_178,id_179,id_18,id_180,id_181,id_182,id_183,id_184,id_186,id_187,id_188,id_189,id_20,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_43,id_44,id_46,id_48,id_49,id_51 |  | exact | yes |
| eval event_ids order == ID-string order of recomputed detected events | primary/pca | True | True |  | exact | yes |
| eval peak_windows == argmax ensemble score over event windows | primary/pca | True | True |  | exact | yes |
| E1 per-event AUROC | primary/pca (4 sources) | 328 rows | 328 rows match | 0 | mean | yes |
| E1 per-event peak_window | primary/pca | 328 rows | 328 rows match | 0 | exact | yes |
| E1 per-event peak_stale | primary/pca | 328 rows | 328 rows match | 0 | exact | yes |
| E1 per-event top_channel | primary/pca | 328 rows | 328 rows match | 0 | exact | yes |
| E1 per-event hit1 (secondary) | primary/pca | 328 rows | 328 rows match | 0 | exact | yes |
| E1 per-event hit3 (secondary) | primary/pca | 328 rows | 328 rows match | 0 | exact | yes |
| E1 per-event best_rank (secondary) | primary/pca | 328 rows | 328 rows match | 0 | exact | yes |
| E1 per-event r_precision (secondary) | primary/pca | 328 rows | 328 rows match | 0 | share | yes |
| E1 per-event subperiod | primary/pca | 328 rows | 328 rows match | 0 | exact | yes |
| E1 per-event category/class | primary/pca | 328 rows | 328 rows match | 0 | exact | yes |
| detected event set (sorted IDs) == recomputed | primary/ae | id_11,id_115,id_116,id_117,id_120,id_121,id_122,id_123,id_124,id_125,id_126,id_127,id_128,id_129,id_130,id_131,id_132,id_133,id_134,id_135,id_136,id_138,id_139,id_14,id_140,id_141,id_142,id_143,id_145,id_146,id_147,id_148,id_149,id_15,id_150,id_152,id_153,id_154,id_155,id_156,id_157,id_159,id_160,id_161,id_162,id_164,id_165,id_166,id_169,id_171,id_172,id_174,id_175,id_176,id_177,id_178,id_179,id_18,id_180,id_181,id_182,id_183,id_184,id_186,id_187,id_188,id_189,id_20,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_43,id_44,id_46,id_48,id_49,id_51,id_55 | id_11,id_115,id_116,id_117,id_120,id_121,id_122,id_123,id_124,id_125,id_126,id_127,id_128,id_129,id_130,id_131,id_132,id_133,id_134,id_135,id_136,id_138,id_139,id_14,id_140,id_141,id_142,id_143,id_145,id_146,id_147,id_148,id_149,id_15,id_150,id_152,id_153,id_154,id_155,id_156,id_157,id_159,id_160,id_161,id_162,id_164,id_165,id_166,id_169,id_171,id_172,id_174,id_175,id_176,id_177,id_178,id_179,id_18,id_180,id_181,id_182,id_183,id_184,id_186,id_187,id_188,id_189,id_20,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_43,id_44,id_46,id_48,id_49,id_51,id_55 |  | exact | yes |
| eval event_ids order == ID-string order of recomputed detected events | primary/ae | True | True |  | exact | yes |
| eval peak_windows == argmax ensemble score over event windows | primary/ae | True | True |  | exact | yes |
| E1 per-event AUROC | primary/ae (4 sources) | 336 rows | 336 rows match | 0 | mean | yes |
| E1 per-event peak_window | primary/ae | 336 rows | 336 rows match | 0 | exact | yes |
| E1 per-event peak_stale | primary/ae | 336 rows | 336 rows match | 0 | exact | yes |
| E1 per-event top_channel | primary/ae | 336 rows | 336 rows match | 0 | exact | yes |
| E1 per-event hit1 (secondary) | primary/ae | 336 rows | 336 rows match | 0 | exact | yes |
| E1 per-event hit3 (secondary) | primary/ae | 336 rows | 336 rows match | 0 | exact | yes |
| E1 per-event best_rank (secondary) | primary/ae | 336 rows | 336 rows match | 0 | exact | yes |
| E1 per-event r_precision (secondary) | primary/ae | 336 rows | 336 rows match | 0 | share | yes |
| E1 per-event subperiod | primary/ae | 336 rows | 336 rows match | 0 | exact | yes |
| E1 per-event category/class | primary/ae | 336 rows | 336 rows match | 0 | exact | yes |
| E1_summary n | primary/all/lr/native | 76 | 76 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/lr/native | 74 | 74 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/lr/native | 0.616358 | 0.616358 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/lr/native | 0.592105 | 0.592105 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/lr/native | 0.671053 | 0.671053 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/lr/native | 5.21053 | 5.21053 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/lr/native | 0.389212 | 0.389212 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/all/lr/native | 0.0921053 | 0.0921053 | 2.77556e-17 | share | yes |
| E1_summary n | primary/all/lr/occlusion | 76 | 76 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/lr/occlusion | 74 | 74 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/lr/occlusion | 0.588752 | 0.588752 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/lr/occlusion | 0.513158 | 0.513158 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/lr/occlusion | 0.710526 | 0.710526 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/lr/occlusion | 3.38158 | 3.38158 | 4.44089e-16 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/lr/occlusion | 0.361124 | 0.361124 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/all/lr/occlusion | 0.0921053 | 0.0921053 | 2.77556e-17 | share | yes |
| E1_summary n | primary/all/lr/raw | 76 | 76 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/lr/raw | 74 | 74 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/lr/raw | 0.594583 | 0.594583 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/lr/raw | 0.684211 | 0.684211 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/lr/raw | 0.75 | 0.75 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/lr/raw | 7.05263 | 7.05263 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/lr/raw | 0.449677 | 0.449677 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/all/lr/raw | 0.0921053 | 0.0921053 | 2.77556e-17 | share | yes |
| E1_summary n | primary/all/lr/feature | 76 | 76 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/lr/feature | 74 | 74 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/lr/feature | 0.716911 | 0.716911 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/lr/feature | 0.5 | 0.5 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/lr/feature | 0.736842 | 0.736842 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/lr/feature | 5.03947 | 5.03947 | 8.88178e-16 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/lr/feature | 0.542515 | 0.542515 | 0 | share | yes |
| E1_summary stale_peak_share | primary/all/lr/feature | 0.0921053 | 0.0921053 | 2.77556e-17 | share | yes |
| E1_summary n | primary/all/dtree/native | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/dtree/native | 18 | 18 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/dtree/native | 0.585151 | 0.585151 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/dtree/native | 0.95 | 0.95 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/dtree/native | 1.1 | 1.1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/dtree/native | 0.543742 | 0.543742 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/all/dtree/native | 0.1 | 0.1 | 0 | share | yes |
| E1_summary n | primary/all/dtree/occlusion | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/dtree/occlusion | 18 | 18 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/dtree/occlusion | 0.535879 | 0.535879 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/dtree/occlusion | 0.95 | 0.95 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/dtree/occlusion | 0.95 | 0.95 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/dtree/occlusion | 2.45 | 2.45 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/dtree/occlusion | 0.417017 | 0.417017 | 0 | share | yes |
| E1_summary stale_peak_share | primary/all/dtree/occlusion | 0.1 | 0.1 | 0 | share | yes |
| E1_summary n | primary/all/dtree/raw | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/dtree/raw | 18 | 18 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/dtree/raw | 0.603279 | 0.603279 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/dtree/raw | 0.95 | 0.95 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/dtree/raw | 0.95 | 0.95 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/dtree/raw | 2.3 | 2.3 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/dtree/raw | 0.569046 | 0.569046 | 0 | share | yes |
| E1_summary stale_peak_share | primary/all/dtree/raw | 0.1 | 0.1 | 0 | share | yes |
| E1_summary n | primary/all/dtree/feature | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/dtree/feature | 18 | 18 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/dtree/feature | 0.74754 | 0.74754 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/dtree/feature | 0.75 | 0.75 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/dtree/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/dtree/feature | 1.3 | 1.3 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/dtree/feature | 0.712453 | 0.712453 | 0 | share | yes |
| E1_summary stale_peak_share | primary/all/dtree/feature | 0.1 | 0.1 | 0 | share | yes |
| E1_summary n | primary/all/iforest/native | 87 | 87 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/iforest/native | 85 | 85 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/iforest/native | 0.716 | 0.716 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/iforest/native | 0.37931 | 0.37931 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/iforest/native | 0.689655 | 0.689655 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/iforest/native | 5.02299 | 5.02299 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/iforest/native | 0.424857 | 0.424857 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/all/iforest/native | 0.091954 | 0.091954 | 4.16334e-17 | share | yes |
| E1_summary n | primary/all/iforest/occlusion | 87 | 87 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/iforest/occlusion | 85 | 85 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/iforest/occlusion | 0.704123 | 0.704123 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/iforest/occlusion | 0.37931 | 0.37931 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/iforest/occlusion | 0.689655 | 0.689655 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/iforest/occlusion | 4.42529 | 4.42529 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/iforest/occlusion | 0.41934 | 0.41934 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/all/iforest/occlusion | 0.091954 | 0.091954 | 4.16334e-17 | share | yes |
| E1_summary n | primary/all/iforest/raw | 87 | 87 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/iforest/raw | 85 | 85 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/iforest/raw | 0.616331 | 0.616331 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/iforest/raw | 0.574713 | 0.574713 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/iforest/raw | 0.689655 | 0.689655 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/iforest/raw | 7.37931 | 7.37931 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/iforest/raw | 0.448686 | 0.448686 | 0 | share | yes |
| E1_summary stale_peak_share | primary/all/iforest/raw | 0.091954 | 0.091954 | 4.16334e-17 | share | yes |
| E1_summary n | primary/all/iforest/feature | 87 | 87 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/iforest/feature | 85 | 85 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/iforest/feature | 0.756485 | 0.756485 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/iforest/feature | 0.574713 | 0.574713 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/iforest/feature | 0.724138 | 0.724138 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/iforest/feature | 4.64368 | 4.64368 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/iforest/feature | 0.508082 | 0.508082 | 0 | share | yes |
| E1_summary stale_peak_share | primary/all/iforest/feature | 0.091954 | 0.091954 | 4.16334e-17 | share | yes |
| E1_summary n | primary/all/hgb/native | 56 | 56 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/hgb/native | 54 | 54 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/hgb/native | 0.652675 | 0.652675 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/hgb/native | 0.464286 | 0.464286 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/hgb/native | 0.696429 | 0.696429 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/hgb/native | 3.32143 | 3.32143 | 4.44089e-16 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/hgb/native | 0.398013 | 0.398013 | 0 | share | yes |
| E1_summary stale_peak_share | primary/all/hgb/native | 0.0892857 | 0.0892857 | 8.32667e-17 | share | yes |
| E1_summary n | primary/all/hgb/occlusion | 56 | 56 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/hgb/occlusion | 54 | 54 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/hgb/occlusion | 0.625102 | 0.625102 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/hgb/occlusion | 0.625 | 0.625 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/hgb/occlusion | 0.803571 | 0.803571 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/hgb/occlusion | 2.66071 | 2.66071 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/hgb/occlusion | 0.444523 | 0.444523 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/all/hgb/occlusion | 0.0892857 | 0.0892857 | 8.32667e-17 | share | yes |
| E1_summary n | primary/all/hgb/raw | 56 | 56 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/hgb/raw | 54 | 54 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/hgb/raw | 0.634004 | 0.634004 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/hgb/raw | 0.803571 | 0.803571 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/hgb/raw | 0.839286 | 0.839286 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/hgb/raw | 3.83929 | 3.83929 | 8.88178e-16 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/hgb/raw | 0.476142 | 0.476142 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/all/hgb/raw | 0.0892857 | 0.0892857 | 8.32667e-17 | share | yes |
| E1_summary n | primary/all/hgb/feature | 56 | 56 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/hgb/feature | 54 | 54 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/hgb/feature | 0.738945 | 0.738945 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/hgb/feature | 0.5 | 0.5 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/hgb/feature | 0.696429 | 0.696429 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/hgb/feature | 4.41071 | 4.41071 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/hgb/feature | 0.518892 | 0.518892 | 0 | share | yes |
| E1_summary stale_peak_share | primary/all/hgb/feature | 0.0892857 | 0.0892857 | 8.32667e-17 | share | yes |
| E1_summary n | primary/all/pca/native | 82 | 82 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/pca/native | 80 | 80 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/pca/native | 0.738127 | 0.738127 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/pca/native | 0.585366 | 0.585366 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/pca/native | 0.646341 | 0.646341 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/pca/native | 4.45122 | 4.45122 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/pca/native | 0.489961 | 0.489961 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/all/pca/native | 0.109756 | 0.109756 | 1.38778e-17 | share | yes |
| E1_summary n | primary/all/pca/occlusion | 82 | 82 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/pca/occlusion | 80 | 80 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/pca/occlusion | 0.695295 | 0.695295 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/pca/occlusion | 0.597561 | 0.597561 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/pca/occlusion | 0.719512 | 0.719512 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/pca/occlusion | 3.82927 | 3.82927 | 4.44089e-16 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/pca/occlusion | 0.494508 | 0.494508 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/all/pca/occlusion | 0.109756 | 0.109756 | 1.38778e-17 | share | yes |
| E1_summary n | primary/all/pca/raw | 82 | 82 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/pca/raw | 80 | 80 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/pca/raw | 0.608234 | 0.608234 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/pca/raw | 0.634146 | 0.634146 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/pca/raw | 0.719512 | 0.719512 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/pca/raw | 7.43902 | 7.43902 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/pca/raw | 0.444743 | 0.444743 | 1.66533e-16 | share | yes |
| E1_summary stale_peak_share | primary/all/pca/raw | 0.109756 | 0.109756 | 1.38778e-17 | share | yes |
| E1_summary n | primary/all/pca/feature | 82 | 82 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/pca/feature | 80 | 80 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/pca/feature | 0.72919 | 0.72919 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/pca/feature | 0.585366 | 0.585366 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/pca/feature | 0.646341 | 0.646341 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/pca/feature | 4.89024 | 4.89024 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/pca/feature | 0.517418 | 0.517418 | 0 | share | yes |
| E1_summary stale_peak_share | primary/all/pca/feature | 0.109756 | 0.109756 | 1.38778e-17 | share | yes |
| E1_summary n | primary/all/ae/native | 84 | 84 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/ae/native | 82 | 82 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/ae/native | 0.716051 | 0.716051 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/ae/native | 0.630952 | 0.630952 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/ae/native | 0.738095 | 0.738095 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/ae/native | 3.86905 | 3.86905 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/ae/native | 0.49702 | 0.49702 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/all/ae/native | 0.107143 | 0.107143 | 4.16334e-17 | share | yes |
| E1_summary n | primary/all/ae/occlusion | 84 | 84 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/ae/occlusion | 82 | 82 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/ae/occlusion | 0.705167 | 0.705167 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/ae/occlusion | 0.630952 | 0.630952 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/ae/occlusion | 0.702381 | 0.702381 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/ae/occlusion | 4.63095 | 4.63095 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/ae/occlusion | 0.500732 | 0.500732 | 0 | share | yes |
| E1_summary stale_peak_share | primary/all/ae/occlusion | 0.107143 | 0.107143 | 4.16334e-17 | share | yes |
| E1_summary n | primary/all/ae/raw | 84 | 84 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/ae/raw | 82 | 82 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/ae/raw | 0.609922 | 0.609922 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/ae/raw | 0.571429 | 0.571429 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/ae/raw | 0.690476 | 0.690476 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/ae/raw | 7.58333 | 7.58333 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/ae/raw | 0.438605 | 0.438605 | 1.66533e-16 | share | yes |
| E1_summary stale_peak_share | primary/all/ae/raw | 0.107143 | 0.107143 | 4.16334e-17 | share | yes |
| E1_summary n | primary/all/ae/feature | 84 | 84 | 0 | exact | yes |
| E1_summary n_auroc | primary/all/ae/feature | 82 | 82 | 0 | exact | yes |
| E1_summary mean AUROC | primary/all/ae/feature | 0.75733 | 0.75733 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/all/ae/feature | 0.630952 | 0.630952 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/all/ae/feature | 0.690476 | 0.690476 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/all/ae/feature | 4.29762 | 4.29762 | 8.88178e-16 | share | yes |
| E1_summary mean r_precision (secondary) | primary/all/ae/feature | 0.532997 | 0.532997 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/all/ae/feature | 0.107143 | 0.107143 | 4.16334e-17 | share | yes |
| E1_summary n | primary/pre_drift/lr/native | 67 | 67 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/lr/native | 65 | 65 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/lr/native | 0.615008 | 0.615008 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/lr/native | 0.626866 | 0.626866 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/lr/native | 0.716418 | 0.716418 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/lr/native | 5.10448 | 5.10448 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/lr/native | 0.412224 | 0.412224 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/lr/native | 0.104478 | 0.104478 | 0 | share | yes |
| E1_summary n | primary/pre_drift/lr/occlusion | 67 | 67 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/lr/occlusion | 65 | 65 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/lr/occlusion | 0.573536 | 0.573536 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/lr/occlusion | 0.552239 | 0.552239 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/lr/occlusion | 0.716418 | 0.716418 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/lr/occlusion | 3.38806 | 3.38806 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/lr/occlusion | 0.367572 | 0.367572 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/lr/occlusion | 0.104478 | 0.104478 | 0 | share | yes |
| E1_summary n | primary/pre_drift/lr/raw | 67 | 67 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/lr/raw | 65 | 65 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/lr/raw | 0.603713 | 0.603713 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/lr/raw | 0.671642 | 0.671642 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/lr/raw | 0.746269 | 0.746269 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/lr/raw | 6.70149 | 6.70149 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/lr/raw | 0.469306 | 0.469306 | 0 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/lr/raw | 0.104478 | 0.104478 | 0 | share | yes |
| E1_summary n | primary/pre_drift/lr/feature | 67 | 67 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/lr/feature | 65 | 65 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/lr/feature | 0.725673 | 0.725673 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/lr/feature | 0.477612 | 0.477612 | 5.55112e-17 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/lr/feature | 0.731343 | 0.731343 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/lr/feature | 4.44776 | 4.44776 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/lr/feature | 0.541344 | 0.541344 | 0 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/lr/feature | 0.104478 | 0.104478 | 0 | share | yes |
| E1_summary n | primary/pre_drift/dtree/native | 16 | 16 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/dtree/native | 14 | 14 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/dtree/native | 0.581457 | 0.581457 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/dtree/native | 0.9375 | 0.9375 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/dtree/native | 1.125 | 1.125 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/dtree/native | 0.538184 | 0.538184 | 0 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/dtree/native | 0.125 | 0.125 | 0 | share | yes |
| E1_summary n | primary/pre_drift/dtree/occlusion | 16 | 16 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/dtree/occlusion | 14 | 14 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/dtree/occlusion | 0.538111 | 0.538111 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/dtree/occlusion | 0.9375 | 0.9375 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/dtree/occlusion | 0.9375 | 0.9375 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/dtree/occlusion | 2.8125 | 2.8125 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/dtree/occlusion | 0.418262 | 0.418262 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/dtree/occlusion | 0.125 | 0.125 | 0 | share | yes |
| E1_summary n | primary/pre_drift/dtree/raw | 16 | 16 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/dtree/raw | 14 | 14 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/dtree/raw | 0.642036 | 0.642036 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/dtree/raw | 0.9375 | 0.9375 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/dtree/raw | 0.9375 | 0.9375 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/dtree/raw | 2.625 | 2.625 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/dtree/raw | 0.630289 | 0.630289 | 0 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/dtree/raw | 0.125 | 0.125 | 0 | share | yes |
| E1_summary n | primary/pre_drift/dtree/feature | 16 | 16 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/dtree/feature | 14 | 14 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/dtree/feature | 0.801314 | 0.801314 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/dtree/feature | 0.8125 | 0.8125 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/dtree/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/dtree/feature | 1.25 | 1.25 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/dtree/feature | 0.742996 | 0.742996 | 0 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/dtree/feature | 0.125 | 0.125 | 0 | share | yes |
| E1_summary n | primary/pre_drift/iforest/native | 67 | 67 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/iforest/native | 65 | 65 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/iforest/native | 0.719013 | 0.719013 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/iforest/native | 0.402985 | 0.402985 | 5.55112e-17 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/iforest/native | 0.701493 | 0.701493 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/iforest/native | 5.22388 | 5.22388 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/iforest/native | 0.453843 | 0.453843 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/iforest/native | 0.119403 | 0.119403 | 6.93889e-17 | share | yes |
| E1_summary n | primary/pre_drift/iforest/occlusion | 67 | 67 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/iforest/occlusion | 65 | 65 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/iforest/occlusion | 0.707224 | 0.707224 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/iforest/occlusion | 0.402985 | 0.402985 | 5.55112e-17 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/iforest/occlusion | 0.701493 | 0.701493 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/iforest/occlusion | 4.34328 | 4.34328 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/iforest/occlusion | 0.453209 | 0.453209 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/iforest/occlusion | 0.119403 | 0.119403 | 6.93889e-17 | share | yes |
| E1_summary n | primary/pre_drift/iforest/raw | 67 | 67 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/iforest/raw | 65 | 65 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/iforest/raw | 0.609446 | 0.609446 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/iforest/raw | 0.552239 | 0.552239 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/iforest/raw | 0.686567 | 0.686567 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/iforest/raw | 7.26866 | 7.26866 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/iforest/raw | 0.461554 | 0.461554 | 0 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/iforest/raw | 0.119403 | 0.119403 | 6.93889e-17 | share | yes |
| E1_summary n | primary/pre_drift/iforest/feature | 67 | 67 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/iforest/feature | 65 | 65 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/iforest/feature | 0.752631 | 0.752631 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/iforest/feature | 0.58209 | 0.58209 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/iforest/feature | 0.746269 | 0.746269 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/iforest/feature | 5 | 5 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/iforest/feature | 0.540394 | 0.540394 | 0 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/iforest/feature | 0.119403 | 0.119403 | 6.93889e-17 | share | yes |
| E1_summary n | primary/pre_drift/hgb/native | 44 | 44 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/hgb/native | 42 | 42 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/hgb/native | 0.660784 | 0.660784 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/hgb/native | 0.545455 | 0.545455 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/hgb/native | 0.75 | 0.75 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/hgb/native | 2.43182 | 2.43182 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/hgb/native | 0.436055 | 0.436055 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/hgb/native | 0.113636 | 0.113636 | 2.77556e-17 | share | yes |
| E1_summary n | primary/pre_drift/hgb/occlusion | 44 | 44 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/hgb/occlusion | 42 | 42 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/hgb/occlusion | 0.651596 | 0.651596 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/hgb/occlusion | 0.636364 | 0.636364 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/hgb/occlusion | 0.818182 | 0.818182 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/hgb/occlusion | 1.95455 | 1.95455 | 2.22045e-16 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/hgb/occlusion | 0.472302 | 0.472302 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/hgb/occlusion | 0.113636 | 0.113636 | 2.77556e-17 | share | yes |
| E1_summary n | primary/pre_drift/hgb/raw | 44 | 44 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/hgb/raw | 42 | 42 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/hgb/raw | 0.622497 | 0.622497 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/hgb/raw | 0.818182 | 0.818182 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/hgb/raw | 0.863636 | 0.863636 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/hgb/raw | 3.93182 | 3.93182 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/hgb/raw | 0.482619 | 0.482619 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/hgb/raw | 0.113636 | 0.113636 | 2.77556e-17 | share | yes |
| E1_summary n | primary/pre_drift/hgb/feature | 44 | 44 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/hgb/feature | 42 | 42 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/hgb/feature | 0.736354 | 0.736354 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/hgb/feature | 0.522727 | 0.522727 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/hgb/feature | 0.727273 | 0.727273 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/hgb/feature | 4.34091 | 4.34091 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/hgb/feature | 0.558861 | 0.558861 | 0 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/hgb/feature | 0.113636 | 0.113636 | 2.77556e-17 | share | yes |
| E1_summary n | primary/pre_drift/pca/native | 62 | 62 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/pca/native | 60 | 60 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/pca/native | 0.740107 | 0.740107 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/pca/native | 0.612903 | 0.612903 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/pca/native | 0.66129 | 0.66129 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/pca/native | 3.35484 | 3.35484 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/pca/native | 0.529539 | 0.529539 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/pca/native | 0.145161 | 0.145161 | 5.55112e-17 | share | yes |
| E1_summary n | primary/pre_drift/pca/occlusion | 62 | 62 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/pca/occlusion | 60 | 60 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/pca/occlusion | 0.692205 | 0.692205 | 2.22045e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/pca/occlusion | 0.629032 | 0.629032 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/pca/occlusion | 0.725806 | 0.725806 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/pca/occlusion | 2.96774 | 2.96774 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/pca/occlusion | 0.532081 | 0.532081 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/pca/occlusion | 0.145161 | 0.145161 | 5.55112e-17 | share | yes |
| E1_summary n | primary/pre_drift/pca/raw | 62 | 62 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/pca/raw | 60 | 60 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/pca/raw | 0.601063 | 0.601063 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/pca/raw | 0.612903 | 0.612903 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/pca/raw | 0.709677 | 0.709677 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/pca/raw | 7.58065 | 7.58065 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/pca/raw | 0.458272 | 0.458272 | 0 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/pca/raw | 0.145161 | 0.145161 | 5.55112e-17 | share | yes |
| E1_summary n | primary/pre_drift/pca/feature | 62 | 62 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/pca/feature | 60 | 60 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/pca/feature | 0.73175 | 0.73175 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/pca/feature | 0.612903 | 0.612903 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/pca/feature | 0.677419 | 0.677419 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/pca/feature | 4.25806 | 4.25806 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/pca/feature | 0.554952 | 0.554952 | 0 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/pca/feature | 0.145161 | 0.145161 | 5.55112e-17 | share | yes |
| E1_summary n | primary/pre_drift/ae/native | 64 | 64 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/ae/native | 62 | 62 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/ae/native | 0.714717 | 0.714717 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/ae/native | 0.671875 | 0.671875 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/ae/native | 0.765625 | 0.765625 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/ae/native | 3.45312 | 3.45312 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/ae/native | 0.54198 | 0.54198 | 0 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/ae/native | 0.140625 | 0.140625 | 0 | share | yes |
| E1_summary n | primary/pre_drift/ae/occlusion | 64 | 64 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/ae/occlusion | 62 | 62 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/ae/occlusion | 0.703304 | 0.703304 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/ae/occlusion | 0.65625 | 0.65625 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/ae/occlusion | 0.71875 | 0.71875 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/ae/occlusion | 4.1875 | 4.1875 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/ae/occlusion | 0.546569 | 0.546569 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/ae/occlusion | 0.140625 | 0.140625 | 0 | share | yes |
| E1_summary n | primary/pre_drift/ae/raw | 64 | 64 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/ae/raw | 62 | 62 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/ae/raw | 0.603428 | 0.603428 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/ae/raw | 0.53125 | 0.53125 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/ae/raw | 0.671875 | 0.671875 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/ae/raw | 7.57812 | 7.57812 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/ae/raw | 0.446864 | 0.446864 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/ae/raw | 0.140625 | 0.140625 | 0 | share | yes |
| E1_summary n | primary/pre_drift/ae/feature | 64 | 64 | 0 | exact | yes |
| E1_summary n_auroc | primary/pre_drift/ae/feature | 62 | 62 | 0 | exact | yes |
| E1_summary mean AUROC | primary/pre_drift/ae/feature | 0.759056 | 0.759056 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/pre_drift/ae/feature | 0.671875 | 0.671875 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/pre_drift/ae/feature | 0.734375 | 0.734375 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/pre_drift/ae/feature | 4.14062 | 4.14062 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/pre_drift/ae/feature | 0.572273 | 0.572273 | 0 | share | yes |
| E1_summary stale_peak_share | primary/pre_drift/ae/feature | 0.140625 | 0.140625 | 0 | share | yes |
| E1_summary n | primary/drift/lr/native | 9 | 9 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/lr/native | 9 | 9 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/lr/native | 0.626107 | 0.626107 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/lr/native | 0.333333 | 0.333333 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/lr/native | 0.333333 | 0.333333 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/lr/native | 6 | 6 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/lr/native | 0.217901 | 0.217901 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/lr/native | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/lr/occlusion | 9 | 9 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/lr/occlusion | 9 | 9 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/lr/occlusion | 0.698646 | 0.698646 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/lr/occlusion | 0.222222 | 0.222222 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/lr/occlusion | 0.666667 | 0.666667 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/lr/occlusion | 3.33333 | 3.33333 | 4.44089e-16 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/lr/occlusion | 0.313117 | 0.313117 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/drift/lr/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/lr/raw | 9 | 9 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/lr/raw | 9 | 9 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/lr/raw | 0.528639 | 0.528639 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/lr/raw | 0.777778 | 0.777778 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/lr/raw | 0.777778 | 0.777778 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/lr/raw | 9.66667 | 9.66667 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/lr/raw | 0.303549 | 0.303549 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/drift/lr/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/lr/feature | 9 | 9 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/lr/feature | 9 | 9 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/lr/feature | 0.65363 | 0.65363 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/lr/feature | 0.666667 | 0.666667 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/lr/feature | 0.777778 | 0.777778 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/lr/feature | 9.44444 | 9.44444 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/lr/feature | 0.551235 | 0.551235 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/lr/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/dtree/native | 4 | 4 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/dtree/native | 4 | 4 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/dtree/native | 0.598079 | 0.598079 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/dtree/native | 0.565972 | 0.565972 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/dtree/native | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/dtree/occlusion | 4 | 4 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/dtree/occlusion | 4 | 4 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/dtree/occlusion | 0.528067 | 0.528067 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/dtree/occlusion | 0.412037 | 0.412037 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/dtree/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/dtree/raw | 4 | 4 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/dtree/raw | 4 | 4 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/dtree/raw | 0.46763 | 0.46763 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/dtree/raw | 0.324074 | 0.324074 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/drift/dtree/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/dtree/feature | 4 | 4 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/dtree/feature | 4 | 4 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/dtree/feature | 0.559335 | 0.559335 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/dtree/feature | 0.5 | 0.5 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/dtree/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/dtree/feature | 1.5 | 1.5 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/dtree/feature | 0.590278 | 0.590278 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/dtree/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/iforest/native | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/iforest/native | 20 | 20 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/iforest/native | 0.706209 | 0.706209 | 2.22045e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/iforest/native | 0.3 | 0.3 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/iforest/native | 0.65 | 0.65 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/iforest/native | 4.35 | 4.35 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/iforest/native | 0.327755 | 0.327755 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/iforest/native | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/iforest/occlusion | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/iforest/occlusion | 20 | 20 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/iforest/occlusion | 0.694043 | 0.694043 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/iforest/occlusion | 0.3 | 0.3 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/iforest/occlusion | 0.65 | 0.65 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/iforest/occlusion | 4.7 | 4.7 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/iforest/occlusion | 0.30588 | 0.30588 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/iforest/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/iforest/raw | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/iforest/raw | 20 | 20 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/iforest/raw | 0.638707 | 0.638707 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/iforest/raw | 0.65 | 0.65 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/iforest/raw | 0.7 | 0.7 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/iforest/raw | 7.75 | 7.75 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/iforest/raw | 0.405579 | 0.405579 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/iforest/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/iforest/feature | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/iforest/feature | 20 | 20 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/iforest/feature | 0.76901 | 0.76901 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/iforest/feature | 0.55 | 0.55 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/iforest/feature | 0.65 | 0.65 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/iforest/feature | 3.45 | 3.45 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/iforest/feature | 0.399838 | 0.399838 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/drift/iforest/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/hgb/native | 12 | 12 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/hgb/native | 12 | 12 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/hgb/native | 0.624293 | 0.624293 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/hgb/native | 0.166667 | 0.166667 | 5.55112e-17 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/hgb/native | 0.5 | 0.5 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/hgb/native | 6.58333 | 6.58333 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/hgb/native | 0.258526 | 0.258526 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/hgb/native | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/hgb/occlusion | 12 | 12 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/hgb/occlusion | 12 | 12 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/hgb/occlusion | 0.532375 | 0.532375 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/hgb/occlusion | 0.583333 | 0.583333 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/hgb/occlusion | 0.75 | 0.75 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/hgb/occlusion | 5.25 | 5.25 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/hgb/occlusion | 0.34267 | 0.34267 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/drift/hgb/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/hgb/raw | 12 | 12 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/hgb/raw | 12 | 12 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/hgb/raw | 0.67428 | 0.67428 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/hgb/raw | 0.75 | 0.75 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/hgb/raw | 0.75 | 0.75 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/hgb/raw | 3.5 | 3.5 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/hgb/raw | 0.452392 | 0.452392 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/hgb/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/hgb/feature | 12 | 12 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/hgb/feature | 12 | 12 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/hgb/feature | 0.748014 | 0.748014 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/hgb/feature | 0.416667 | 0.416667 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/hgb/feature | 0.583333 | 0.583333 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/hgb/feature | 4.66667 | 4.66667 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/hgb/feature | 0.372338 | 0.372338 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/drift/hgb/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/pca/native | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/pca/native | 20 | 20 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/pca/native | 0.732188 | 0.732188 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/pca/native | 0.5 | 0.5 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/pca/native | 0.6 | 0.6 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/pca/native | 7.85 | 7.85 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/pca/native | 0.367269 | 0.367269 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/pca/native | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/pca/occlusion | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/pca/occlusion | 20 | 20 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/pca/occlusion | 0.704565 | 0.704565 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/pca/occlusion | 0.5 | 0.5 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/pca/occlusion | 0.7 | 0.7 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/pca/occlusion | 6.5 | 6.5 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/pca/occlusion | 0.378032 | 0.378032 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/pca/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/pca/raw | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/pca/raw | 20 | 20 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/pca/raw | 0.629747 | 0.629747 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/pca/raw | 0.7 | 0.7 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/pca/raw | 0.75 | 0.75 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/pca/raw | 7 | 7 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/pca/raw | 0.402801 | 0.402801 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/pca/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/pca/feature | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/pca/feature | 20 | 20 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/pca/feature | 0.72151 | 0.72151 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/pca/feature | 0.5 | 0.5 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/pca/feature | 0.55 | 0.55 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/pca/feature | 6.85 | 6.85 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/pca/feature | 0.401065 | 0.401065 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/drift/pca/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/ae/native | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/ae/native | 20 | 20 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/ae/native | 0.720184 | 0.720184 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/ae/native | 0.5 | 0.5 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/ae/native | 0.65 | 0.65 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/ae/native | 5.2 | 5.2 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/ae/native | 0.353148 | 0.353148 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/ae/native | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/ae/occlusion | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/ae/occlusion | 20 | 20 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/ae/occlusion | 0.710942 | 0.710942 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/ae/occlusion | 0.55 | 0.55 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/ae/occlusion | 0.65 | 0.65 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/ae/occlusion | 6.05 | 6.05 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/ae/occlusion | 0.354051 | 0.354051 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/ae/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/ae/raw | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/ae/raw | 20 | 20 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/ae/raw | 0.630053 | 0.630053 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/ae/raw | 0.7 | 0.7 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/ae/raw | 0.75 | 0.75 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/ae/raw | 7.6 | 7.6 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/ae/raw | 0.412176 | 0.412176 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/drift/ae/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/drift/ae/feature | 20 | 20 | 0 | exact | yes |
| E1_summary n_auroc | primary/drift/ae/feature | 20 | 20 | 0 | exact | yes |
| E1_summary mean AUROC | primary/drift/ae/feature | 0.751977 | 0.751977 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/drift/ae/feature | 0.5 | 0.5 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/drift/ae/feature | 0.55 | 0.55 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/drift/ae/feature | 4.8 | 4.8 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/drift/ae/feature | 0.407315 | 0.407315 | 0 | share | yes |
| E1_summary stale_peak_share | primary/drift/ae/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | primary/anomalies_only/lr/native | 45 | 45 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/lr/native | 43 | 43 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/lr/native | 0.650331 | 0.650331 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/lr/native | 0.577778 | 0.577778 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/lr/native | 0.622222 | 0.622222 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/lr/native | 6.57778 | 6.57778 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/lr/native | 0.319154 | 0.319154 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/lr/native | 0.0222222 | 0.0222222 | 2.42861e-17 | share | yes |
| E1_summary n | primary/anomalies_only/lr/occlusion | 45 | 45 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/lr/occlusion | 43 | 43 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/lr/occlusion | 0.62862 | 0.62862 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/lr/occlusion | 0.4 | 0.4 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/lr/occlusion | 0.666667 | 0.666667 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/lr/occlusion | 4.08889 | 4.08889 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/lr/occlusion | 0.269654 | 0.269654 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/lr/occlusion | 0.0222222 | 0.0222222 | 2.42861e-17 | share | yes |
| E1_summary n | primary/anomalies_only/lr/raw | 45 | 45 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/lr/raw | 43 | 43 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/lr/raw | 0.61119 | 0.61119 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/lr/raw | 0.6 | 0.6 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/lr/raw | 0.622222 | 0.622222 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/lr/raw | 10.7111 | 10.7111 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/lr/raw | 0.393384 | 0.393384 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/lr/raw | 0.0222222 | 0.0222222 | 2.42861e-17 | share | yes |
| E1_summary n | primary/anomalies_only/lr/feature | 45 | 45 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/lr/feature | 43 | 43 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/lr/feature | 0.720168 | 0.720168 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/lr/feature | 0.533333 | 0.533333 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/lr/feature | 0.711111 | 0.711111 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/lr/feature | 6.86667 | 6.86667 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/lr/feature | 0.500436 | 0.500436 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/lr/feature | 0.0222222 | 0.0222222 | 2.42861e-17 | share | yes |
| E1_summary n | primary/anomalies_only/dtree/native | 11 | 11 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/dtree/native | 9 | 9 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/dtree/native | 0.566517 | 0.566517 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/dtree/native | 0.520177 | 0.520177 | 0 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/dtree/native | 0.0909091 | 0.0909091 | 1.38778e-17 | share | yes |
| E1_summary n | primary/anomalies_only/dtree/occlusion | 11 | 11 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/dtree/occlusion | 9 | 9 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/dtree/occlusion | 0.5487 | 0.5487 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/dtree/occlusion | 0.383813 | 0.383813 | 0 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/dtree/occlusion | 0.0909091 | 0.0909091 | 1.38778e-17 | share | yes |
| E1_summary n | primary/anomalies_only/dtree/raw | 11 | 11 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/dtree/raw | 9 | 9 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/dtree/raw | 0.674276 | 0.674276 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/dtree/raw | 0.651349 | 0.651349 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/dtree/raw | 0.0909091 | 0.0909091 | 1.38778e-17 | share | yes |
| E1_summary n | primary/anomalies_only/dtree/feature | 11 | 11 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/dtree/feature | 9 | 9 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/dtree/feature | 0.864666 | 0.864666 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/dtree/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/dtree/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/dtree/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/dtree/feature | 0.795978 | 0.795978 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/dtree/feature | 0.0909091 | 0.0909091 | 1.38778e-17 | share | yes |
| E1_summary n | primary/anomalies_only/iforest/native | 52 | 52 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/iforest/native | 50 | 50 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/iforest/native | 0.713149 | 0.713149 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/iforest/native | 0.288462 | 0.288462 | 5.55112e-17 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/iforest/native | 0.596154 | 0.596154 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/iforest/native | 6.92308 | 6.92308 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/iforest/native | 0.323624 | 0.323624 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/iforest/native | 0.0384615 | 0.0384615 | 6.245e-17 | share | yes |
| E1_summary n | primary/anomalies_only/iforest/occlusion | 52 | 52 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/iforest/occlusion | 50 | 50 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/iforest/occlusion | 0.729764 | 0.729764 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/iforest/occlusion | 0.269231 | 0.269231 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/iforest/occlusion | 0.596154 | 0.596154 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/iforest/occlusion | 5.84615 | 5.84615 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/iforest/occlusion | 0.322257 | 0.322257 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/iforest/occlusion | 0.0384615 | 0.0384615 | 6.245e-17 | share | yes |
| E1_summary n | primary/anomalies_only/iforest/raw | 52 | 52 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/iforest/raw | 50 | 50 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/iforest/raw | 0.660155 | 0.660155 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/iforest/raw | 0.576923 | 0.576923 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/iforest/raw | 0.634615 | 0.634615 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/iforest/raw | 10.4231 | 10.4231 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/iforest/raw | 0.42772 | 0.42772 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/iforest/raw | 0.0384615 | 0.0384615 | 6.245e-17 | share | yes |
| E1_summary n | primary/anomalies_only/iforest/feature | 52 | 52 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/iforest/feature | 50 | 50 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/iforest/feature | 0.766151 | 0.766151 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/iforest/feature | 0.5 | 0.5 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/iforest/feature | 0.634615 | 0.634615 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/iforest/feature | 6.42308 | 6.42308 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/iforest/feature | 0.440955 | 0.440955 | 0 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/iforest/feature | 0.0384615 | 0.0384615 | 6.245e-17 | share | yes |
| E1_summary n | primary/anomalies_only/hgb/native | 29 | 29 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/hgb/native | 27 | 27 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/hgb/native | 0.667953 | 0.667953 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/hgb/native | 0.275862 | 0.275862 | 5.55112e-17 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/hgb/native | 0.586207 | 0.586207 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/hgb/native | 4.51724 | 4.51724 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/hgb/native | 0.276192 | 0.276192 | 0 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/hgb/native | 0.103448 | 0.103448 | 6.93889e-17 | share | yes |
| E1_summary n | primary/anomalies_only/hgb/occlusion | 29 | 29 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/hgb/occlusion | 27 | 27 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/hgb/occlusion | 0.6775 | 0.6775 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/hgb/occlusion | 0.551724 | 0.551724 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/hgb/occlusion | 0.758621 | 0.758621 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/hgb/occlusion | 3.41379 | 3.41379 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/hgb/occlusion | 0.38188 | 0.38188 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/hgb/occlusion | 0.103448 | 0.103448 | 6.93889e-17 | share | yes |
| E1_summary n | primary/anomalies_only/hgb/raw | 29 | 29 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/hgb/raw | 27 | 27 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/hgb/raw | 0.692648 | 0.692648 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/hgb/raw | 0.689655 | 0.689655 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/hgb/raw | 0.724138 | 0.724138 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/hgb/raw | 6.27586 | 6.27586 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/hgb/raw | 0.444669 | 0.444669 | 0 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/hgb/raw | 0.103448 | 0.103448 | 6.93889e-17 | share | yes |
| E1_summary n | primary/anomalies_only/hgb/feature | 29 | 29 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/hgb/feature | 27 | 27 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/hgb/feature | 0.788085 | 0.788085 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/hgb/feature | 0.517241 | 0.517241 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/hgb/feature | 0.655172 | 0.655172 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/hgb/feature | 6.10345 | 6.10345 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/hgb/feature | 0.474032 | 0.474032 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/hgb/feature | 0.103448 | 0.103448 | 6.93889e-17 | share | yes |
| E1_summary n | primary/anomalies_only/pca/native | 50 | 50 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/pca/native | 48 | 48 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/pca/native | 0.796574 | 0.796574 | 2.22045e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/pca/native | 0.56 | 0.56 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/pca/native | 0.64 | 0.64 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/pca/native | 5 | 5 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/pca/native | 0.447059 | 0.447059 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/pca/native | 0.06 | 0.06 | 0 | share | yes |
| E1_summary n | primary/anomalies_only/pca/occlusion | 50 | 50 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/pca/occlusion | 48 | 48 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/pca/occlusion | 0.763391 | 0.763391 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/pca/occlusion | 0.56 | 0.56 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/pca/occlusion | 0.64 | 0.64 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/pca/occlusion | 4.08 | 4.08 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/pca/occlusion | 0.449814 | 0.449814 | 0 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/pca/occlusion | 0.06 | 0.06 | 0 | share | yes |
| E1_summary n | primary/anomalies_only/pca/raw | 50 | 50 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/pca/raw | 48 | 48 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/pca/raw | 0.645508 | 0.645508 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/pca/raw | 0.58 | 0.58 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/pca/raw | 0.62 | 0.62 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/pca/raw | 10.74 | 10.74 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/pca/raw | 0.392479 | 0.392479 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/pca/raw | 0.06 | 0.06 | 0 | share | yes |
| E1_summary n | primary/anomalies_only/pca/feature | 50 | 50 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/pca/feature | 48 | 48 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/pca/feature | 0.757172 | 0.757172 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/pca/feature | 0.56 | 0.56 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/pca/feature | 0.62 | 0.62 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/pca/feature | 6.26 | 6.26 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/pca/feature | 0.46987 | 0.46987 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/pca/feature | 0.06 | 0.06 | 0 | share | yes |
| E1_summary n | primary/anomalies_only/ae/native | 51 | 51 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/ae/native | 49 | 49 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/ae/native | 0.777267 | 0.777267 | 2.22045e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/ae/native | 0.568627 | 0.568627 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/ae/native | 0.647059 | 0.647059 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/ae/native | 4.29412 | 4.29412 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/ae/native | 0.448924 | 0.448924 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/ae/native | 0.0588235 | 0.0588235 | 6.93889e-18 | share | yes |
| E1_summary n | primary/anomalies_only/ae/occlusion | 51 | 51 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/ae/occlusion | 49 | 49 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/ae/occlusion | 0.767478 | 0.767478 | 2.22045e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/ae/occlusion | 0.54902 | 0.54902 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/ae/occlusion | 0.607843 | 0.607843 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/ae/occlusion | 5.07843 | 5.07843 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/ae/occlusion | 0.453166 | 0.453166 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/ae/occlusion | 0.0588235 | 0.0588235 | 6.93889e-18 | share | yes |
| E1_summary n | primary/anomalies_only/ae/raw | 51 | 51 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/ae/raw | 49 | 49 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/ae/raw | 0.646548 | 0.646548 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/ae/raw | 0.568627 | 0.568627 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/ae/raw | 0.607843 | 0.607843 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/ae/raw | 10.8824 | 10.8824 | 1.77636e-15 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/ae/raw | 0.388051 | 0.388051 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/ae/raw | 0.0588235 | 0.0588235 | 6.93889e-18 | share | yes |
| E1_summary n | primary/anomalies_only/ae/feature | 51 | 51 | 0 | exact | yes |
| E1_summary n_auroc | primary/anomalies_only/ae/feature | 49 | 49 | 0 | exact | yes |
| E1_summary mean AUROC | primary/anomalies_only/ae/feature | 0.778593 | 0.778593 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | primary/anomalies_only/ae/feature | 0.568627 | 0.568627 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | primary/anomalies_only/ae/feature | 0.627451 | 0.627451 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | primary/anomalies_only/ae/feature | 5.60784 | 5.60784 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | primary/anomalies_only/ae/feature | 0.484676 | 0.484676 | 5.55112e-17 | share | yes |
| E1_summary stale_peak_share | primary/anomalies_only/ae/feature | 0.0588235 | 0.0588235 | 6.93889e-18 | share | yes |
| m per event (affected-set size) | light E1_event_rows | 65 rows | 65 rows match | 0 | exact | yes |
| C per event row | light E1_event_rows | 65 rows | 65 rows match | 0 | exact | yes |
| detected event set (sorted IDs) == recomputed | light/lr | id_116,id_117,id_118,id_121,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_132,id_133,id_134,id_136,id_138,id_139,id_14,id_140,id_142,id_145,id_147,id_149,id_15,id_150,id_153,id_154,id_155,id_157,id_159,id_160,id_164,id_165,id_166,id_169,id_172,id_174,id_175,id_176,id_177,id_18,id_180,id_182,id_183,id_184,id_186,id_187,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_40,id_42,id_44,id_47,id_48,id_49,id_50,id_51,id_55 | id_116,id_117,id_118,id_121,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_132,id_133,id_134,id_136,id_138,id_139,id_14,id_140,id_142,id_145,id_147,id_149,id_15,id_150,id_153,id_154,id_155,id_157,id_159,id_160,id_164,id_165,id_166,id_169,id_172,id_174,id_175,id_176,id_177,id_18,id_180,id_182,id_183,id_184,id_186,id_187,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_40,id_42,id_44,id_47,id_48,id_49,id_50,id_51,id_55 |  | exact | yes |
| eval event_ids order == ID-string order of recomputed detected events | light/lr | True | True |  | exact | yes |
| eval peak_windows == argmax ensemble score over event windows | light/lr | True | True |  | exact | yes |
| E1 per-event AUROC | light/lr (4 sources) | 260 rows | 260 rows match | 0 | mean | yes |
| E1 per-event peak_window | light/lr | 260 rows | 260 rows match | 0 | exact | yes |
| E1 per-event peak_stale | light/lr | 260 rows | 260 rows match | 0 | exact | yes |
| E1 per-event top_channel | light/lr | 260 rows | 260 rows match | 0 | exact | yes |
| E1 per-event hit1 (secondary) | light/lr | 260 rows | 260 rows match | 0 | exact | yes |
| E1 per-event hit3 (secondary) | light/lr | 260 rows | 260 rows match | 0 | exact | yes |
| E1 per-event best_rank (secondary) | light/lr | 260 rows | 260 rows match | 0 | exact | yes |
| E1 per-event r_precision (secondary) | light/lr | 260 rows | 260 rows match | 0 | share | yes |
| E1 per-event subperiod | light/lr | 260 rows | 260 rows match | 0 | exact | yes |
| E1 per-event category/class | light/lr | 260 rows | 260 rows match | 0 | exact | yes |
| detected event set (sorted IDs) == recomputed | light/dtree | id_116,id_117,id_122,id_123,id_124,id_125,id_128,id_129,id_132,id_133,id_134,id_136,id_138,id_139,id_14,id_140,id_142,id_145,id_147,id_149,id_15,id_150,id_153,id_154,id_155,id_157,id_159,id_160,id_164,id_165,id_166,id_169,id_174,id_175,id_176,id_18,id_180,id_182,id_183,id_184,id_186,id_187,id_24,id_33,id_34,id_40,id_42,id_44,id_47,id_48,id_49,id_50,id_51,id_55 | id_116,id_117,id_122,id_123,id_124,id_125,id_128,id_129,id_132,id_133,id_134,id_136,id_138,id_139,id_14,id_140,id_142,id_145,id_147,id_149,id_15,id_150,id_153,id_154,id_155,id_157,id_159,id_160,id_164,id_165,id_166,id_169,id_174,id_175,id_176,id_18,id_180,id_182,id_183,id_184,id_186,id_187,id_24,id_33,id_34,id_40,id_42,id_44,id_47,id_48,id_49,id_50,id_51,id_55 |  | exact | yes |
| eval event_ids order == ID-string order of recomputed detected events | light/dtree | True | True |  | exact | yes |
| eval peak_windows == argmax ensemble score over event windows | light/dtree | True | True |  | exact | yes |
| E1 per-event AUROC | light/dtree (4 sources) | 216 rows | 216 rows match | 0 | mean | yes |
| E1 per-event peak_window | light/dtree | 216 rows | 216 rows match | 0 | exact | yes |
| E1 per-event peak_stale | light/dtree | 216 rows | 216 rows match | 0 | exact | yes |
| E1 per-event top_channel | light/dtree | 216 rows | 216 rows match | 0 | exact | yes |
| E1 per-event hit1 (secondary) | light/dtree | 216 rows | 216 rows match | 0 | exact | yes |
| E1 per-event hit3 (secondary) | light/dtree | 216 rows | 216 rows match | 0 | exact | yes |
| E1 per-event best_rank (secondary) | light/dtree | 216 rows | 216 rows match | 0 | exact | yes |
| E1 per-event r_precision (secondary) | light/dtree | 216 rows | 216 rows match | 0 | share | yes |
| E1 per-event subperiod | light/dtree | 216 rows | 216 rows match | 0 | exact | yes |
| E1 per-event category/class | light/dtree | 216 rows | 216 rows match | 0 | exact | yes |
| detected event set (sorted IDs) == recomputed | light/iforest | id_116,id_117,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_132,id_133,id_134,id_136,id_138,id_139,id_14,id_140,id_142,id_145,id_147,id_149,id_15,id_150,id_153,id_154,id_155,id_157,id_159,id_160,id_164,id_165,id_166,id_169,id_172,id_174,id_175,id_176,id_177,id_18,id_180,id_182,id_183,id_184,id_186,id_187,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_40,id_44,id_47,id_48,id_49,id_50,id_51,id_55 | id_116,id_117,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_132,id_133,id_134,id_136,id_138,id_139,id_14,id_140,id_142,id_145,id_147,id_149,id_15,id_150,id_153,id_154,id_155,id_157,id_159,id_160,id_164,id_165,id_166,id_169,id_172,id_174,id_175,id_176,id_177,id_18,id_180,id_182,id_183,id_184,id_186,id_187,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_40,id_44,id_47,id_48,id_49,id_50,id_51,id_55 |  | exact | yes |
| eval event_ids order == ID-string order of recomputed detected events | light/iforest | True | True |  | exact | yes |
| eval peak_windows == argmax ensemble score over event windows | light/iforest | True | True |  | exact | yes |
| E1 per-event AUROC | light/iforest (4 sources) | 244 rows | 244 rows match | 0 | mean | yes |
| E1 per-event peak_window | light/iforest | 244 rows | 244 rows match | 0 | exact | yes |
| E1 per-event peak_stale | light/iforest | 244 rows | 244 rows match | 0 | exact | yes |
| E1 per-event top_channel | light/iforest | 244 rows | 244 rows match | 0 | exact | yes |
| E1 per-event hit1 (secondary) | light/iforest | 244 rows | 244 rows match | 0 | exact | yes |
| E1 per-event hit3 (secondary) | light/iforest | 244 rows | 244 rows match | 0 | exact | yes |
| E1 per-event best_rank (secondary) | light/iforest | 244 rows | 244 rows match | 0 | exact | yes |
| E1 per-event r_precision (secondary) | light/iforest | 244 rows | 244 rows match | 0 | share | yes |
| E1 per-event subperiod | light/iforest | 244 rows | 244 rows match | 0 | exact | yes |
| E1 per-event category/class | light/iforest | 244 rows | 244 rows match | 0 | exact | yes |
| detected event set (sorted IDs) == recomputed | light/hgb | id_116,id_117,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_132,id_133,id_134,id_136,id_138,id_139,id_14,id_140,id_142,id_145,id_147,id_149,id_15,id_150,id_153,id_154,id_155,id_157,id_159,id_160,id_164,id_165,id_166,id_169,id_172,id_174,id_175,id_176,id_177,id_18,id_180,id_182,id_183,id_184,id_186,id_187,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_40,id_42,id_44,id_47,id_48,id_49,id_50,id_51,id_55 | id_116,id_117,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_132,id_133,id_134,id_136,id_138,id_139,id_14,id_140,id_142,id_145,id_147,id_149,id_15,id_150,id_153,id_154,id_155,id_157,id_159,id_160,id_164,id_165,id_166,id_169,id_172,id_174,id_175,id_176,id_177,id_18,id_180,id_182,id_183,id_184,id_186,id_187,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_40,id_42,id_44,id_47,id_48,id_49,id_50,id_51,id_55 |  | exact | yes |
| eval event_ids order == ID-string order of recomputed detected events | light/hgb | True | True |  | exact | yes |
| eval peak_windows == argmax ensemble score over event windows | light/hgb | True | True |  | exact | yes |
| E1 per-event AUROC | light/hgb (4 sources) | 252 rows | 252 rows match | 0 | mean | yes |
| E1 per-event peak_window | light/hgb | 252 rows | 252 rows match | 0 | exact | yes |
| E1 per-event peak_stale | light/hgb | 252 rows | 252 rows match | 0 | exact | yes |
| E1 per-event top_channel | light/hgb | 252 rows | 252 rows match | 0 | exact | yes |
| E1 per-event hit1 (secondary) | light/hgb | 252 rows | 252 rows match | 0 | exact | yes |
| E1 per-event hit3 (secondary) | light/hgb | 252 rows | 252 rows match | 0 | exact | yes |
| E1 per-event best_rank (secondary) | light/hgb | 252 rows | 252 rows match | 0 | exact | yes |
| E1 per-event r_precision (secondary) | light/hgb | 252 rows | 252 rows match | 0 | share | yes |
| E1 per-event subperiod | light/hgb | 252 rows | 252 rows match | 0 | exact | yes |
| E1 per-event category/class | light/hgb | 252 rows | 252 rows match | 0 | exact | yes |
| detected event set (sorted IDs) == recomputed | light/pca | id_116,id_117,id_121,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_132,id_133,id_134,id_136,id_138,id_139,id_14,id_140,id_142,id_145,id_147,id_149,id_15,id_150,id_153,id_154,id_155,id_157,id_159,id_160,id_164,id_165,id_166,id_169,id_172,id_174,id_175,id_176,id_177,id_18,id_180,id_182,id_183,id_184,id_186,id_187,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_40,id_44,id_47,id_48,id_49,id_50,id_51 | id_116,id_117,id_121,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_132,id_133,id_134,id_136,id_138,id_139,id_14,id_140,id_142,id_145,id_147,id_149,id_15,id_150,id_153,id_154,id_155,id_157,id_159,id_160,id_164,id_165,id_166,id_169,id_172,id_174,id_175,id_176,id_177,id_18,id_180,id_182,id_183,id_184,id_186,id_187,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_40,id_44,id_47,id_48,id_49,id_50,id_51 |  | exact | yes |
| eval event_ids order == ID-string order of recomputed detected events | light/pca | True | True |  | exact | yes |
| eval peak_windows == argmax ensemble score over event windows | light/pca | True | True |  | exact | yes |
| E1 per-event AUROC | light/pca (4 sources) | 248 rows | 248 rows match | 0 | mean | yes |
| E1 per-event peak_window | light/pca | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event peak_stale | light/pca | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event top_channel | light/pca | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event hit1 (secondary) | light/pca | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event hit3 (secondary) | light/pca | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event best_rank (secondary) | light/pca | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event r_precision (secondary) | light/pca | 248 rows | 248 rows match | 0 | share | yes |
| E1 per-event subperiod | light/pca | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event category/class | light/pca | 248 rows | 248 rows match | 0 | exact | yes |
| detected event set (sorted IDs) == recomputed | light/ae | id_116,id_117,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_132,id_133,id_134,id_136,id_138,id_139,id_14,id_140,id_142,id_145,id_147,id_149,id_15,id_150,id_153,id_154,id_155,id_157,id_159,id_160,id_164,id_165,id_166,id_169,id_172,id_174,id_175,id_176,id_177,id_18,id_180,id_182,id_183,id_184,id_186,id_187,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_40,id_44,id_47,id_48,id_49,id_50,id_51,id_55 | id_116,id_117,id_122,id_123,id_124,id_125,id_128,id_129,id_130,id_132,id_133,id_134,id_136,id_138,id_139,id_14,id_140,id_142,id_145,id_147,id_149,id_15,id_150,id_153,id_154,id_155,id_157,id_159,id_160,id_164,id_165,id_166,id_169,id_172,id_174,id_175,id_176,id_177,id_18,id_180,id_182,id_183,id_184,id_186,id_187,id_24,id_26,id_27,id_28,id_29,id_31,id_32,id_33,id_34,id_40,id_44,id_47,id_48,id_49,id_50,id_51,id_55 |  | exact | yes |
| eval event_ids order == ID-string order of recomputed detected events | light/ae | True | True |  | exact | yes |
| eval peak_windows == argmax ensemble score over event windows | light/ae | True | True |  | exact | yes |
| E1 per-event AUROC | light/ae (4 sources) | 248 rows | 248 rows match | 0 | mean | yes |
| E1 per-event peak_window | light/ae | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event peak_stale | light/ae | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event top_channel | light/ae | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event hit1 (secondary) | light/ae | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event hit3 (secondary) | light/ae | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event best_rank (secondary) | light/ae | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event r_precision (secondary) | light/ae | 248 rows | 248 rows match | 0 | share | yes |
| E1 per-event subperiod | light/ae | 248 rows | 248 rows match | 0 | exact | yes |
| E1 per-event category/class | light/ae | 248 rows | 248 rows match | 0 | exact | yes |
| E1_summary n | light/all/lr/native | 65 | 65 | 0 | exact | yes |
| E1_summary n_auroc | light/all/lr/native | 3 | 3 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/lr/native | 0.659259 | 0.659259 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/lr/native | 0.984615 | 0.984615 | 1.11022e-16 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/lr/native | 0.984615 | 0.984615 | 1.11022e-16 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/lr/native | 1.04615 | 1.04615 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/lr/native | 0.97641 | 0.97641 | 0 | share | yes |
| E1_summary stale_peak_share | light/all/lr/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/lr/occlusion | 65 | 65 | 0 | exact | yes |
| E1_summary n_auroc | light/all/lr/occlusion | 3 | 3 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/lr/occlusion | 0.459259 | 0.459259 | 5.55112e-17 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/lr/occlusion | 0.984615 | 0.984615 | 1.11022e-16 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/lr/occlusion | 0.984615 | 0.984615 | 1.11022e-16 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/lr/occlusion | 1.04615 | 1.04615 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/lr/occlusion | 0.97641 | 0.97641 | 0 | share | yes |
| E1_summary stale_peak_share | light/all/lr/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/lr/raw | 65 | 65 | 0 | exact | yes |
| E1_summary n_auroc | light/all/lr/raw | 3 | 3 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/lr/raw | 0.822222 | 0.822222 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/lr/raw | 0.991795 | 0.991795 | 0 | share | yes |
| E1_summary stale_peak_share | light/all/lr/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/lr/feature | 65 | 65 | 0 | exact | yes |
| E1_summary n_auroc | light/all/lr/feature | 3 | 3 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/lr/feature | 0.644444 | 0.644444 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/lr/feature | 0.984615 | 0.984615 | 1.11022e-16 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/lr/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/lr/feature | 1.01538 | 1.01538 | 2.22045e-16 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/lr/feature | 0.986667 | 0.986667 | 2.22045e-16 | share | yes |
| E1_summary stale_peak_share | light/all/lr/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/dtree/native | 54 | 54 | 0 | exact | yes |
| E1_summary n_auroc | light/all/dtree/native | 3 | 3 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/dtree/native | 0.925926 | 0.925926 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/dtree/native | 0.993827 | 0.993827 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/all/dtree/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/dtree/occlusion | 54 | 54 | 0 | exact | yes |
| E1_summary n_auroc | light/all/dtree/occlusion | 3 | 3 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/dtree/occlusion | 0.751852 | 0.751852 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/dtree/occlusion | 0.993827 | 0.993827 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/all/dtree/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/dtree/raw | 54 | 54 | 0 | exact | yes |
| E1_summary n_auroc | light/all/dtree/raw | 3 | 3 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/dtree/raw | 0.585185 | 0.585185 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/dtree/raw | 0.990123 | 0.990123 | 2.22045e-16 | share | yes |
| E1_summary stale_peak_share | light/all/dtree/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/dtree/feature | 54 | 54 | 0 | exact | yes |
| E1_summary n_auroc | light/all/dtree/feature | 3 | 3 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/dtree/feature | 0.585185 | 0.585185 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/dtree/feature | 0.981481 | 0.981481 | 1.11022e-16 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/dtree/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/dtree/feature | 1.03704 | 1.03704 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/dtree/feature | 0.965432 | 0.965432 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/all/dtree/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/iforest/native | 61 | 61 | 0 | exact | yes |
| E1_summary n_auroc | light/all/iforest/native | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/iforest/native | 0.322222 | 0.322222 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/iforest/native | 0.985792 | 0.985792 | 0 | share | yes |
| E1_summary stale_peak_share | light/all/iforest/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/iforest/occlusion | 61 | 61 | 0 | exact | yes |
| E1_summary n_auroc | light/all/iforest/occlusion | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/iforest/occlusion | 0.166667 | 0.166667 | 5.55112e-17 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/iforest/occlusion | 0.967213 | 0.967213 | 1.11022e-16 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/iforest/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/iforest/occlusion | 1.03279 | 1.03279 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/iforest/occlusion | 0.985792 | 0.985792 | 0 | share | yes |
| E1_summary stale_peak_share | light/all/iforest/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/iforest/raw | 61 | 61 | 0 | exact | yes |
| E1_summary n_auroc | light/all/iforest/raw | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/iforest/raw | 0.577778 | 0.577778 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/iforest/raw | 0.991257 | 0.991257 | 0 | share | yes |
| E1_summary stale_peak_share | light/all/iforest/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/iforest/feature | 61 | 61 | 0 | exact | yes |
| E1_summary n_auroc | light/all/iforest/feature | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/iforest/feature | 0.377778 | 0.377778 | 5.55112e-17 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/iforest/feature | 0.985792 | 0.985792 | 0 | share | yes |
| E1_summary stale_peak_share | light/all/iforest/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/hgb/native | 63 | 63 | 0 | exact | yes |
| E1_summary n_auroc | light/all/hgb/native | 3 | 3 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/hgb/native | 0.82963 | 0.82963 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/hgb/native | 0.991534 | 0.991534 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/all/hgb/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/hgb/occlusion | 63 | 63 | 0 | exact | yes |
| E1_summary n_auroc | light/all/hgb/occlusion | 3 | 3 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/hgb/occlusion | 0.774074 | 0.774074 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/hgb/occlusion | 0.991534 | 0.991534 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/all/hgb/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/hgb/raw | 63 | 63 | 0 | exact | yes |
| E1_summary n_auroc | light/all/hgb/raw | 3 | 3 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/hgb/raw | 0.755556 | 0.755556 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/hgb/raw | 0.991534 | 0.991534 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/all/hgb/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/hgb/feature | 63 | 63 | 0 | exact | yes |
| E1_summary n_auroc | light/all/hgb/feature | 3 | 3 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/hgb/feature | 0.577778 | 0.577778 | 1.11022e-16 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/hgb/feature | 0.984127 | 0.984127 | 1.11022e-16 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/hgb/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/hgb/feature | 1.01587 | 1.01587 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/hgb/feature | 0.986243 | 0.986243 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/all/hgb/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/pca/native | 62 | 62 | 0 | exact | yes |
| E1_summary n_auroc | light/all/pca/native | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/pca/native | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/pca/native | 0.996774 | 0.996774 | 0 | share | yes |
| E1_summary stale_peak_share | light/all/pca/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/pca/occlusion | 62 | 62 | 0 | exact | yes |
| E1_summary n_auroc | light/all/pca/occlusion | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/pca/occlusion | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/all/pca/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/pca/raw | 62 | 62 | 0 | exact | yes |
| E1_summary n_auroc | light/all/pca/raw | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/pca/raw | 0.4 | 0.4 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/pca/raw | 0.996774 | 0.996774 | 0 | share | yes |
| E1_summary stale_peak_share | light/all/pca/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/pca/feature | 62 | 62 | 0 | exact | yes |
| E1_summary n_auroc | light/all/pca/feature | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/pca/feature | 0.4 | 0.4 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/pca/feature | 0.996774 | 0.996774 | 0 | share | yes |
| E1_summary stale_peak_share | light/all/pca/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/ae/native | 62 | 62 | 0 | exact | yes |
| E1_summary n_auroc | light/all/ae/native | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/ae/native | 0.788889 | 0.788889 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/ae/native | 0.991398 | 0.991398 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/all/ae/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/ae/occlusion | 62 | 62 | 0 | exact | yes |
| E1_summary n_auroc | light/all/ae/occlusion | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/ae/occlusion | 0.65 | 0.65 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/ae/occlusion | 0.994624 | 0.994624 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/all/ae/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/ae/raw | 62 | 62 | 0 | exact | yes |
| E1_summary n_auroc | light/all/ae/raw | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/ae/raw | 0.733333 | 0.733333 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/ae/raw | 0.991398 | 0.991398 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/all/ae/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/all/ae/feature | 62 | 62 | 0 | exact | yes |
| E1_summary n_auroc | light/all/ae/feature | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/all/ae/feature | 0.466667 | 0.466667 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/all/ae/feature | 0.983871 | 0.983871 | 1.11022e-16 | share | yes |
| E1_summary mean hit3 (secondary) | light/all/ae/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/all/ae/feature | 1.01613 | 1.01613 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/all/ae/feature | 0.986022 | 0.986022 | 0 | share | yes |
| E1_summary stale_peak_share | light/all/ae/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/lr/native | 51 | 51 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/lr/native | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/lr/native | 0.788889 | 0.788889 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/lr/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/lr/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/lr/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/lr/native | 0.989542 | 0.989542 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/lr/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/lr/occlusion | 51 | 51 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/lr/occlusion | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/lr/occlusion | 0.588889 | 0.588889 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/lr/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/lr/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/lr/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/lr/occlusion | 0.989542 | 0.989542 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/lr/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/lr/raw | 51 | 51 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/lr/raw | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/lr/raw | 0.733333 | 0.733333 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/lr/raw | 0.989542 | 0.989542 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/lr/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/lr/feature | 51 | 51 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/lr/feature | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/lr/feature | 0.466667 | 0.466667 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/lr/feature | 0.980392 | 0.980392 | 1.11022e-16 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/lr/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/lr/feature | 1.01961 | 1.01961 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/lr/feature | 0.983007 | 0.983007 | 0 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/lr/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/dtree/native | 42 | 42 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/dtree/native | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/dtree/native | 0.888889 | 0.888889 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/dtree/native | 0.992063 | 0.992063 | 0 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/dtree/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/dtree/occlusion | 42 | 42 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/dtree/occlusion | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/dtree/occlusion | 0.627778 | 0.627778 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/dtree/occlusion | 0.992063 | 0.992063 | 0 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/dtree/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/dtree/raw | 42 | 42 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/dtree/raw | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/dtree/raw | 0.377778 | 0.377778 | 5.55112e-17 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/dtree/raw | 0.987302 | 0.987302 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/dtree/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/dtree/feature | 42 | 42 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/dtree/feature | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/dtree/feature | 0.577778 | 0.577778 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/dtree/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/dtree/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/dtree/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/dtree/feature | 0.979365 | 0.979365 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/dtree/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/iforest/native | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/iforest/native | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/iforest/native | 0.322222 | 0.322222 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/iforest/native | 0.982313 | 0.982313 | 0 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/iforest/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/iforest/occlusion | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/iforest/occlusion | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/iforest/occlusion | 0.166667 | 0.166667 | 5.55112e-17 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/iforest/occlusion | 0.959184 | 0.959184 | 1.11022e-16 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/iforest/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/iforest/occlusion | 1.04082 | 1.04082 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/iforest/occlusion | 0.982313 | 0.982313 | 0 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/iforest/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/iforest/raw | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/iforest/raw | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/iforest/raw | 0.577778 | 0.577778 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/iforest/raw | 0.989116 | 0.989116 | 2.22045e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/iforest/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/iforest/feature | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/iforest/feature | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/iforest/feature | 0.377778 | 0.377778 | 5.55112e-17 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/iforest/feature | 0.982313 | 0.982313 | 0 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/iforest/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/hgb/native | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/hgb/native | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/hgb/native | 0.744444 | 0.744444 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/hgb/native | 0.989116 | 0.989116 | 2.22045e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/hgb/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/hgb/occlusion | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/hgb/occlusion | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/hgb/occlusion | 0.661111 | 0.661111 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/hgb/occlusion | 0.989116 | 0.989116 | 2.22045e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/hgb/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/hgb/raw | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/hgb/raw | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/hgb/raw | 0.633333 | 0.633333 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/hgb/raw | 0.989116 | 0.989116 | 2.22045e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/hgb/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/hgb/feature | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/hgb/feature | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/hgb/feature | 0.366667 | 0.366667 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/hgb/feature | 0.979592 | 0.979592 | 1.11022e-16 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/hgb/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/hgb/feature | 1.02041 | 1.02041 | 2.22045e-16 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/hgb/feature | 0.982313 | 0.982313 | 0 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/hgb/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/pca/native | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/pca/native | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/pca/native | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/pca/native | 0.995918 | 0.995918 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/pca/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/pca/occlusion | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/pca/occlusion | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/pca/occlusion | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/pca/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/pca/raw | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/pca/raw | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/pca/raw | 0.4 | 0.4 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/pca/raw | 0.995918 | 0.995918 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/pca/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/pca/feature | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/pca/feature | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/pca/feature | 0.4 | 0.4 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/pca/feature | 0.995918 | 0.995918 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/pca/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/ae/native | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/ae/native | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/ae/native | 0.788889 | 0.788889 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/ae/native | 0.989116 | 0.989116 | 2.22045e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/ae/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/ae/occlusion | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/ae/occlusion | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/ae/occlusion | 0.65 | 0.65 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/ae/occlusion | 0.993197 | 0.993197 | 0 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/ae/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/ae/raw | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/ae/raw | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/ae/raw | 0.733333 | 0.733333 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/ae/raw | 0.989116 | 0.989116 | 2.22045e-16 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/ae/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/pre_drift/ae/feature | 49 | 49 | 0 | exact | yes |
| E1_summary n_auroc | light/pre_drift/ae/feature | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/pre_drift/ae/feature | 0.466667 | 0.466667 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/pre_drift/ae/feature | 0.979592 | 0.979592 | 1.11022e-16 | share | yes |
| E1_summary mean hit3 (secondary) | light/pre_drift/ae/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/pre_drift/ae/feature | 1.02041 | 1.02041 | 2.22045e-16 | share | yes |
| E1_summary mean r_precision (secondary) | light/pre_drift/ae/feature | 0.982313 | 0.982313 | 0 | share | yes |
| E1_summary stale_peak_share | light/pre_drift/ae/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/lr/native | 14 | 14 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/lr/native | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/lr/native | 0.4 | 0.4 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/lr/native | 0.928571 | 0.928571 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/lr/native | 0.928571 | 0.928571 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/lr/native | 1.21429 | 1.21429 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/lr/native | 0.928571 | 0.928571 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/lr/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/lr/occlusion | 14 | 14 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/lr/occlusion | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/lr/occlusion | 0.2 | 0.2 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/lr/occlusion | 0.928571 | 0.928571 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/lr/occlusion | 0.928571 | 0.928571 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/lr/occlusion | 1.21429 | 1.21429 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/lr/occlusion | 0.928571 | 0.928571 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/lr/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/lr/raw | 14 | 14 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/lr/raw | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/lr/raw | 1 | 1 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/lr/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/lr/feature | 14 | 14 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/lr/feature | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/lr/feature | 1 | 1 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/lr/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/lr/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/lr/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/lr/feature | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/lr/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/dtree/native | 12 | 12 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/dtree/native | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/dtree/native | 1 | 1 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/dtree/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/dtree/occlusion | 12 | 12 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/dtree/occlusion | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/dtree/occlusion | 1 | 1 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/dtree/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/dtree/raw | 12 | 12 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/dtree/raw | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/dtree/raw | 1 | 1 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/dtree/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/dtree/feature | 12 | 12 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/dtree/feature | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/dtree/feature | 0.6 | 0.6 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/dtree/feature | 0.916667 | 0.916667 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/dtree/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/dtree/feature | 1.16667 | 1.16667 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/dtree/feature | 0.916667 | 0.916667 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/dtree/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/iforest/native | 12 | 12 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/iforest/native | 0 | 0 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/iforest/native | nan | nan |  | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/iforest/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/iforest/occlusion | 12 | 12 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/iforest/occlusion | 0 | 0 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/iforest/occlusion | nan | nan |  | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/iforest/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/iforest/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/iforest/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/iforest/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/iforest/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/iforest/raw | 12 | 12 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/iforest/raw | 0 | 0 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/iforest/raw | nan | nan |  | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/iforest/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/iforest/feature | 12 | 12 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/iforest/feature | 0 | 0 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/iforest/feature | nan | nan |  | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/iforest/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/hgb/native | 14 | 14 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/hgb/native | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/hgb/native | 1 | 1 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/hgb/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/hgb/occlusion | 14 | 14 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/hgb/occlusion | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/hgb/occlusion | 1 | 1 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/hgb/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/hgb/raw | 14 | 14 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/hgb/raw | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/hgb/raw | 1 | 1 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/hgb/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/hgb/feature | 14 | 14 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/hgb/feature | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/hgb/feature | 1 | 1 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/hgb/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/hgb/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/hgb/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/hgb/feature | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/hgb/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/pca/native | 13 | 13 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/pca/native | 0 | 0 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/pca/native | nan | nan |  | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/pca/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/pca/occlusion | 13 | 13 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/pca/occlusion | 0 | 0 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/pca/occlusion | nan | nan |  | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/pca/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/pca/raw | 13 | 13 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/pca/raw | 0 | 0 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/pca/raw | nan | nan |  | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/pca/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/pca/feature | 13 | 13 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/pca/feature | 0 | 0 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/pca/feature | nan | nan |  | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/pca/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/ae/native | 13 | 13 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/ae/native | 0 | 0 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/ae/native | nan | nan |  | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/ae/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/ae/occlusion | 13 | 13 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/ae/occlusion | 0 | 0 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/ae/occlusion | nan | nan |  | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/ae/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/ae/raw | 13 | 13 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/ae/raw | 0 | 0 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/ae/raw | nan | nan |  | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/ae/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/drift/ae/feature | 13 | 13 | 0 | exact | yes |
| E1_summary n_auroc | light/drift/ae/feature | 0 | 0 | 0 | exact | yes |
| E1_summary mean AUROC | light/drift/ae/feature | nan | nan |  | mean | yes |
| E1_summary mean hit1 (secondary) | light/drift/ae/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/drift/ae/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/drift/ae/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/drift/ae/feature | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/drift/ae/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/lr/native | 29 | 29 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/lr/native | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/lr/native | 0.6 | 0.6 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/lr/native | 0.965517 | 0.965517 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/lr/native | 0.965517 | 0.965517 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/lr/native | 1.10345 | 1.10345 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/lr/native | 0.958621 | 0.958621 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/lr/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/lr/occlusion | 29 | 29 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/lr/occlusion | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/lr/occlusion | 0.3 | 0.3 | 5.55112e-17 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/lr/occlusion | 0.965517 | 0.965517 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/lr/occlusion | 0.965517 | 0.965517 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/lr/occlusion | 1.10345 | 1.10345 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/lr/occlusion | 0.958621 | 0.958621 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/lr/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/lr/raw | 29 | 29 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/lr/raw | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/lr/raw | 0.9 | 0.9 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/lr/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/lr/raw | 0.993103 | 0.993103 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/lr/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/lr/feature | 29 | 29 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/lr/feature | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/lr/feature | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/lr/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/lr/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/lr/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/lr/feature | 0.993103 | 0.993103 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/lr/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/dtree/native | 24 | 24 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/dtree/native | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/dtree/native | 1 | 1 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/dtree/native | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/dtree/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/dtree/occlusion | 24 | 24 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/dtree/occlusion | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/dtree/occlusion | 0.85 | 0.85 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/dtree/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/dtree/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/dtree/raw | 24 | 24 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/dtree/raw | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/dtree/raw | 0.6 | 0.6 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/dtree/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/dtree/raw | 0.991667 | 0.991667 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/dtree/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/dtree/feature | 24 | 24 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/dtree/feature | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/dtree/feature | 0.6 | 0.6 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/dtree/feature | 0.958333 | 0.958333 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/dtree/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/dtree/feature | 1.08333 | 1.08333 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/dtree/feature | 0.95 | 0.95 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/dtree/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/iforest/native | 26 | 26 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/iforest/native | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/iforest/native | 0.2 | 0.2 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/iforest/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/iforest/native | 0.992308 | 0.992308 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/iforest/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/iforest/occlusion | 26 | 26 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/iforest/occlusion | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/iforest/occlusion | 0 | 0 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/iforest/occlusion | 0.961538 | 0.961538 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/iforest/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/iforest/occlusion | 1.03846 | 1.03846 | 2.22045e-16 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/iforest/occlusion | 0.992308 | 0.992308 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/iforest/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/iforest/raw | 26 | 26 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/iforest/raw | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/iforest/raw | 0.6 | 0.6 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/iforest/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/iforest/raw | 0.992308 | 0.992308 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/iforest/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/iforest/feature | 26 | 26 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/iforest/feature | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/iforest/feature | 0.2 | 0.2 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/iforest/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/iforest/feature | 0.992308 | 0.992308 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/iforest/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/hgb/native | 27 | 27 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/hgb/native | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/hgb/native | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/hgb/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/hgb/native | 0.992593 | 0.992593 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/hgb/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/hgb/occlusion | 27 | 27 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/hgb/occlusion | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/hgb/occlusion | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/hgb/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/hgb/occlusion | 0.992593 | 0.992593 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/hgb/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/hgb/raw | 27 | 27 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/hgb/raw | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/hgb/raw | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/hgb/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/hgb/raw | 0.992593 | 0.992593 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/hgb/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/hgb/feature | 27 | 27 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/hgb/feature | 2 | 2 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/hgb/feature | 0.7 | 0.7 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/hgb/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/hgb/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/hgb/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/hgb/feature | 0.992593 | 0.992593 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/hgb/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/pca/native | 27 | 27 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/pca/native | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/pca/native | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/pca/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/pca/native | 0.992593 | 0.992593 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/pca/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/pca/occlusion | 27 | 27 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/pca/occlusion | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/pca/occlusion | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/pca/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/pca/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/pca/raw | 27 | 27 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/pca/raw | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/pca/raw | 0.4 | 0.4 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/pca/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/pca/raw | 0.992593 | 0.992593 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/pca/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/pca/feature | 27 | 27 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/pca/feature | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/pca/feature | 0.4 | 0.4 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/pca/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/pca/feature | 0.992593 | 0.992593 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/pca/feature | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/ae/native | 26 | 26 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/ae/native | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/ae/native | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/ae/native | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/ae/native | 0.992308 | 0.992308 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/ae/native | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/ae/occlusion | 26 | 26 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/ae/occlusion | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/ae/occlusion | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/ae/occlusion | 1 | 1 | 0 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/ae/occlusion | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/ae/raw | 26 | 26 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/ae/raw | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/ae/raw | 0.8 | 0.8 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/ae/raw | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/ae/raw | 0.992308 | 0.992308 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/ae/raw | 0 | 0 | 0 | share | yes |
| E1_summary n | light/anomalies_only/ae/feature | 26 | 26 | 0 | exact | yes |
| E1_summary n_auroc | light/anomalies_only/ae/feature | 1 | 1 | 0 | exact | yes |
| E1_summary mean AUROC | light/anomalies_only/ae/feature | 0.6 | 0.6 | 0 | mean | yes |
| E1_summary mean hit1 (secondary) | light/anomalies_only/ae/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean hit3 (secondary) | light/anomalies_only/ae/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean best_rank (secondary) | light/anomalies_only/ae/feature | 1 | 1 | 0 | share | yes |
| E1_summary mean r_precision (secondary) | light/anomalies_only/ae/feature | 0.992308 | 0.992308 | 1.11022e-16 | share | yes |
| E1_summary stale_peak_share | light/anomalies_only/ae/feature | 0 | 0 | 0 | share | yes |
| H-E1 evaluable_detectors k | primary | 5 | 5 | 0 | exact | yes |
| H-E1 passes | primary | 5 | 5 | 0 | exact | yes |
| H-E1 required_passes | primary | 4 | 4 | 0 | exact | yes |
| H-E1 verdict | primary | SUPPORTED | SUPPORTED |  | exact | yes |
| H-E1 margin_delta | primary | 0.06 | 0.06 | 0 | exact | yes |
| H-E1 Student-t passes | primary | 5 | 5 | 0 | exact | yes |
| H-E1 Student-t verdict | primary | SUPPORTED | SUPPORTED |  | exact | yes |
| H-E1 Student-t agrees_with_primary | primary | True | True |  | exact | yes |
| H-E1 per_detector list | primary | lr,iforest,hgb,pca,ae | lr,iforest,hgb,pca,ae |  | exact | yes |
| H-E1 model_index | primary/lr | 0 | 0 | 0 | exact | yes |
| H-E1 n_events | primary/lr | 74 | 74 | 0 | exact | yes |
| H-E1 status | primary/lr | EVALUABLE | EVALUABLE |  | exact | yes |
| H-E1 native_mean_auroc (assay statistic) | primary/lr | 0.616358 | 0.616358 | 0 | mean | yes |
| H-E1 assay_lower_bound | primary/lr | 0.580919 | 0.580919 | 0 | mean | yes |
| H-E1 assay_passes | primary/lr | True | True |  | exact | yes |
| H-E1 assay_seed | primary/lr | 20261026 | 20261026 | 0 | exact | yes |
| H-E1 bootstrap_seed | primary/lr | 20260926 | 20260926 | 0 | exact | yes |
| H-E1 bootstrap_resamples | primary/lr | 2000 | 2000 | 0 | exact | yes |
| H-E1 D = mean(AUROC_feature - AUROC_native) | primary/lr | 0.100553 | 0.100553 | 0 | mean | yes |
| H-E1 primary bootstrap LB (one-sided 95) | primary/lr | 0.0540367 | 0.0540367 | 6.93889e-18 | mean | yes |
| H-E1 Student-t LB (one-sided 95) | primary/lr | 0.0543759 | 0.0543759 | 1.38778e-17 | mean | yes |
| H-E1 passes | primary/lr | True | True |  | exact | yes |
| H-E1 t_passes | primary/lr | True | True |  | exact | yes |
| H-E1 distance_to_margin (LB + delta) | primary/lr | 0.114037 | 0.114037 | 0 | mean | yes |
| H-E1 two_sided_95 lower | primary/lr | 0.0454615 | 0.0454615 | 6.93889e-18 | mean | yes |
| H-E1 two_sided_95 upper | primary/lr | 0.151428 | 0.151428 | 2.77556e-17 | mean | yes |
| H-E1 feature_mean_auroc | primary/lr | 0.716911 | 0.716911 | 0 | mean | yes |
| H-E1 feature_lower_bound_vs_chance | primary/lr | 0.675657 | 0.675657 | 0 | mean | yes |
| H-E1 class_cluster_seed | primary/lr | 20261126 | 20261126 | 0 | exact | yes |
| H-E1 class_clusters K | primary/lr | 15 | 15 | 0 | exact | yes |
| H-E1 class_cluster_lower_bound | primary/lr | -0.0201153 | -0.0201153 | 0 | mean | yes |
| H-E1 model_index | primary/iforest | 2 | 2 | 0 | exact | yes |
| H-E1 n_events | primary/iforest | 85 | 85 | 0 | exact | yes |
| H-E1 status | primary/iforest | EVALUABLE | EVALUABLE |  | exact | yes |
| H-E1 native_mean_auroc (assay statistic) | primary/iforest | 0.716 | 0.716 | 0 | mean | yes |
| H-E1 assay_lower_bound | primary/iforest | 0.681992 | 0.681992 | 0 | mean | yes |
| H-E1 assay_passes | primary/iforest | True | True |  | exact | yes |
| H-E1 assay_seed | primary/iforest | 20261028 | 20261028 | 0 | exact | yes |
| H-E1 bootstrap_seed | primary/iforest | 20260928 | 20260928 | 0 | exact | yes |
| H-E1 bootstrap_resamples | primary/iforest | 2000 | 2000 | 0 | exact | yes |
| H-E1 D = mean(AUROC_feature - AUROC_native) | primary/iforest | 0.0404841 | 0.0404841 | 1.38778e-17 | mean | yes |
| H-E1 primary bootstrap LB (one-sided 95) | primary/iforest | 0.0244011 | 0.0244011 | 6.93889e-18 | mean | yes |
| H-E1 Student-t LB (one-sided 95) | primary/iforest | 0.0241125 | 0.0241125 | 1.04083e-17 | mean | yes |
| H-E1 passes | primary/iforest | True | True |  | exact | yes |
| H-E1 t_passes | primary/iforest | True | True |  | exact | yes |
| H-E1 distance_to_margin (LB + delta) | primary/iforest | 0.0844011 | 0.0844011 | 1.38778e-17 | mean | yes |
| H-E1 two_sided_95 lower | primary/iforest | 0.0218771 | 0.0218771 | 0 | mean | yes |
| H-E1 two_sided_95 upper | primary/iforest | 0.0594923 | 0.0594923 | 0 | mean | yes |
| H-E1 feature_mean_auroc | primary/iforest | 0.756485 | 0.756485 | 0 | mean | yes |
| H-E1 feature_lower_bound_vs_chance | primary/iforest | 0.71867 | 0.71867 | 0 | mean | yes |
| H-E1 class_cluster_seed | primary/iforest | 20261128 | 20261128 | 0 | exact | yes |
| H-E1 class_clusters K | primary/iforest | 16 | 16 | 0 | exact | yes |
| H-E1 class_cluster_lower_bound | primary/iforest | 0.0204812 | 0.0204812 | 3.46945e-18 | mean | yes |
| H-E1 model_index | primary/hgb | 3 | 3 | 0 | exact | yes |
| H-E1 n_events | primary/hgb | 54 | 54 | 0 | exact | yes |
| H-E1 status | primary/hgb | EVALUABLE | EVALUABLE |  | exact | yes |
| H-E1 native_mean_auroc (assay statistic) | primary/hgb | 0.652675 | 0.652675 | 0 | mean | yes |
| H-E1 assay_lower_bound | primary/hgb | 0.612631 | 0.612631 | 0 | mean | yes |
| H-E1 assay_passes | primary/hgb | True | True |  | exact | yes |
| H-E1 assay_seed | primary/hgb | 20261029 | 20261029 | 0 | exact | yes |
| H-E1 bootstrap_seed | primary/hgb | 20260929 | 20260929 | 0 | exact | yes |
| H-E1 bootstrap_resamples | primary/hgb | 2000 | 2000 | 0 | exact | yes |
| H-E1 D = mean(AUROC_feature - AUROC_native) | primary/hgb | 0.0862704 | 0.0862704 | 1.38778e-17 | mean | yes |
| H-E1 primary bootstrap LB (one-sided 95) | primary/hgb | 0.0195934 | 0.0195934 | 6.93889e-18 | mean | yes |
| H-E1 Student-t LB (one-sided 95) | primary/hgb | 0.0201989 | 0.0201989 | 1.38778e-17 | mean | yes |
| H-E1 passes | primary/hgb | True | True |  | exact | yes |
| H-E1 t_passes | primary/hgb | True | True |  | exact | yes |
| H-E1 distance_to_margin (LB + delta) | primary/hgb | 0.0795934 | 0.0795934 | 1.38778e-17 | mean | yes |
| H-E1 two_sided_95 lower | primary/hgb | 0.00733551 | 0.00733551 | 3.46945e-18 | mean | yes |
| H-E1 two_sided_95 upper | primary/hgb | 0.159058 | 0.159058 | 0 | mean | yes |
| H-E1 feature_mean_auroc | primary/hgb | 0.738945 | 0.738945 | 0 | mean | yes |
| H-E1 feature_lower_bound_vs_chance | primary/hgb | 0.694569 | 0.694569 | 0 | mean | yes |
| H-E1 class_cluster_seed | primary/hgb | 20261129 | 20261129 | 0 | exact | yes |
| H-E1 class_clusters K | primary/hgb | 13 | 13 | 0 | exact | yes |
| H-E1 class_cluster_lower_bound | primary/hgb | -0.0348903 | -0.0348903 | 6.93889e-18 | mean | yes |
| H-E1 model_index | primary/pca | 4 | 4 | 0 | exact | yes |
| H-E1 n_events | primary/pca | 80 | 80 | 0 | exact | yes |
| H-E1 status | primary/pca | EVALUABLE | EVALUABLE |  | exact | yes |
| H-E1 native_mean_auroc (assay statistic) | primary/pca | 0.738127 | 0.738127 | 1.11022e-16 | mean | yes |
| H-E1 assay_lower_bound | primary/pca | 0.70085 | 0.70085 | 1.11022e-16 | mean | yes |
| H-E1 assay_passes | primary/pca | True | True |  | exact | yes |
| H-E1 assay_seed | primary/pca | 20261030 | 20261030 | 0 | exact | yes |
| H-E1 bootstrap_seed | primary/pca | 20260930 | 20260930 | 0 | exact | yes |
| H-E1 bootstrap_resamples | primary/pca | 2000 | 2000 | 0 | exact | yes |
| H-E1 D = mean(AUROC_feature - AUROC_native) | primary/pca | -0.00893703 | -0.00893703 | 5.20417e-18 | mean | yes |
| H-E1 primary bootstrap LB (one-sided 95) | primary/pca | -0.0370214 | -0.0370214 | 1.38778e-17 | mean | yes |
| H-E1 Student-t LB (one-sided 95) | primary/pca | -0.037222 | -0.037222 | 6.93889e-18 | mean | yes |
| H-E1 passes | primary/pca | True | True |  | exact | yes |
| H-E1 t_passes | primary/pca | True | True |  | exact | yes |
| H-E1 distance_to_margin (LB + delta) | primary/pca | 0.0229786 | 0.0229786 | 1.38778e-17 | mean | yes |
| H-E1 two_sided_95 lower | primary/pca | -0.042235 | -0.042235 | 1.38778e-17 | mean | yes |
| H-E1 two_sided_95 upper | primary/pca | 0.0246459 | 0.0246459 | 0 | mean | yes |
| H-E1 feature_mean_auroc | primary/pca | 0.72919 | 0.72919 | 0 | mean | yes |
| H-E1 feature_lower_bound_vs_chance | primary/pca | 0.687369 | 0.687369 | 0 | mean | yes |
| H-E1 class_cluster_seed | primary/pca | 20261130 | 20261130 | 0 | exact | yes |
| H-E1 class_clusters K | primary/pca | 16 | 16 | 0 | exact | yes |
| H-E1 class_cluster_lower_bound | primary/pca | -0.042996 | -0.042996 | 1.38778e-17 | mean | yes |
| H-E1 model_index | primary/ae | 5 | 5 | 0 | exact | yes |
| H-E1 n_events | primary/ae | 82 | 82 | 0 | exact | yes |
| H-E1 status | primary/ae | EVALUABLE | EVALUABLE |  | exact | yes |
| H-E1 native_mean_auroc (assay statistic) | primary/ae | 0.716051 | 0.716051 | 0 | mean | yes |
| H-E1 assay_lower_bound | primary/ae | 0.679945 | 0.679945 | 0 | mean | yes |
| H-E1 assay_passes | primary/ae | True | True |  | exact | yes |
| H-E1 assay_seed | primary/ae | 20261031 | 20261031 | 0 | exact | yes |
| H-E1 bootstrap_seed | primary/ae | 20260931 | 20260931 | 0 | exact | yes |
| H-E1 bootstrap_resamples | primary/ae | 2000 | 2000 | 0 | exact | yes |
| H-E1 D = mean(AUROC_feature - AUROC_native) | primary/ae | 0.0412791 | 0.0412791 | 6.93889e-18 | mean | yes |
| H-E1 primary bootstrap LB (one-sided 95) | primary/ae | 0.010315 | 0.010315 | 3.46945e-18 | mean | yes |
| H-E1 Student-t LB (one-sided 95) | primary/ae | 0.0088483 | 0.0088483 | 6.93889e-18 | mean | yes |
| H-E1 passes | primary/ae | True | True |  | exact | yes |
| H-E1 t_passes | primary/ae | True | True |  | exact | yes |
| H-E1 distance_to_margin (LB + delta) | primary/ae | 0.070315 | 0.070315 | 0 | mean | yes |
| H-E1 two_sided_95 lower | primary/ae | 0.00437359 | 0.00437359 | 5.20417e-18 | mean | yes |
| H-E1 two_sided_95 upper | primary/ae | 0.0784638 | 0.0784638 | 1.38778e-17 | mean | yes |
| H-E1 feature_mean_auroc | primary/ae | 0.75733 | 0.75733 | 0 | mean | yes |
| H-E1 feature_lower_bound_vs_chance | primary/ae | 0.716088 | 0.716088 | 0 | mean | yes |
| H-E1 class_cluster_seed | primary/ae | 20261131 | 20261131 | 0 | exact | yes |
| H-E1 class_clusters K | primary/ae | 16 | 16 | 0 | exact | yes |
| H-E1 class_cluster_lower_bound | primary/ae | -0.01492 | -0.01492 | 0 | mean | yes |
| E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted | primary/lr | True | True |  | exact | yes |
| E2 capped flag (attr, 3 reps) == (n_episodes > 20000) | primary/lr | [True, True, True] | [True, True, True] |  | exact | yes |
| E2 attr query_windows == recomputed episode peak windows | primary/lr | True | True |  | exact | yes |
| E2 occlusion rows computed == cap subsample (or all) | primary/lr | True | True |  | exact | yes |
| E2 native rows computed == expected (closed form all; TreeSHAP capped) | primary/lr | True | True |  | exact | yes |
| E2 capped_subsample | primary/lr/native/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/lr/native/false_alarm | 38925 | 38925 | 0 | exact | yes |
| E2 mean normalized entropy | primary/lr/native/false_alarm | 0.862674 | 0.862674 | 0 | entropy | yes |
| E2 dominant_channel | primary/lr/native/false_alarm | channel_23 | channel_23 |  | exact | yes |
| E2 dominant_share | primary/lr/native/false_alarm | 0.390392 | 0.390392 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/lr/native/false_alarm | 0.846089 | 0.846089 | 0 | share | yes |
| E2 capped_subsample | primary/lr/native/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/lr/native/true_alarm | 943 | 943 | 0 | exact | yes |
| E2 mean normalized entropy | primary/lr/native/true_alarm | 0.855069 | 0.855069 | 0 | entropy | yes |
| E2 dominant_channel | primary/lr/native/true_alarm | channel_23 | channel_23 |  | exact | yes |
| E2 dominant_share | primary/lr/native/true_alarm | 0.420997 | 0.420997 | 0 | share | yes |
| E2 top3_share | primary/lr/native/true_alarm | 0.766702 | 0.766702 | 0 | share | yes |
| E2 capped_subsample | primary/lr/occlusion/false_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/lr/occlusion/false_alarm | 19566 | 19566 | 0 | exact | yes |
| E2 mean normalized entropy | primary/lr/occlusion/false_alarm | 0.797987 | 0.797987 | 0 | entropy | yes |
| E2 dominant_channel | primary/lr/occlusion/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | primary/lr/occlusion/false_alarm | 0.309976 | 0.309976 | 0 | share | yes |
| E2 top3_share | primary/lr/occlusion/false_alarm | 0.717009 | 0.717009 | 0 | share | yes |
| E2 capped_subsample | primary/lr/occlusion/true_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/lr/occlusion/true_alarm | 434 | 434 | 0 | exact | yes |
| E2 mean normalized entropy | primary/lr/occlusion/true_alarm | 0.779537 | 0.779537 | 0 | entropy | yes |
| E2 dominant_channel | primary/lr/occlusion/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | primary/lr/occlusion/true_alarm | 0.290323 | 0.290323 | 0 | share | yes |
| E2 top3_share | primary/lr/occlusion/true_alarm | 0.695853 | 0.695853 | 0 | share | yes |
| E2 capped_subsample | primary/lr/raw/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/lr/raw/false_alarm | 38925 | 38925 | 0 | exact | yes |
| E2 mean normalized entropy | primary/lr/raw/false_alarm | 0.954521 | 0.954521 | 0 | entropy | yes |
| E2 dominant_channel | primary/lr/raw/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | primary/lr/raw/false_alarm | 0.280231 | 0.280231 | 0 | share | yes |
| E2 top3_share | primary/lr/raw/false_alarm | 0.6149 | 0.6149 | 0 | share | yes |
| E2 capped_subsample | primary/lr/raw/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/lr/raw/true_alarm | 943 | 943 | 0 | exact | yes |
| E2 mean normalized entropy | primary/lr/raw/true_alarm | 0.943097 | 0.943097 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | primary/lr/raw/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | primary/lr/raw/true_alarm | 0.230117 | 0.230117 | 0 | share | yes |
| E2 top3_share | primary/lr/raw/true_alarm | 0.52492 | 0.52492 | 0 | share | yes |
| E2 capped_subsample | primary/lr/feature/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/lr/feature/false_alarm | 38925 | 38925 | 0 | exact | yes |
| E2 mean normalized entropy | primary/lr/feature/false_alarm | 0.934402 | 0.934402 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | primary/lr/feature/false_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/lr/feature/false_alarm | 0.430726 | 0.430726 | 0 | share | yes |
| E2 top3_share | primary/lr/feature/false_alarm | 0.477662 | 0.477662 | 0 | share | yes |
| E2 capped_subsample | primary/lr/feature/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/lr/feature/true_alarm | 943 | 943 | 0 | exact | yes |
| E2 mean normalized entropy | primary/lr/feature/true_alarm | 0.919736 | 0.919736 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | primary/lr/feature/true_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/lr/feature/true_alarm | 0.420997 | 0.420997 | 0 | share | yes |
| E2 top3_share | primary/lr/feature/true_alarm | 0.472959 | 0.472959 | 5.55112e-17 | share | yes |
| E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted | primary/dtree | True | True |  | exact | yes |
| E2 capped flag (attr, 3 reps) == (n_episodes > 20000) | primary/dtree | [False, False, False] | [False, False, False] |  | exact | yes |
| E2 attr query_windows == recomputed episode peak windows | primary/dtree | True | True |  | exact | yes |
| E2 occlusion rows computed == cap subsample (or all) | primary/dtree | True | True |  | exact | yes |
| E2 native rows computed == expected (closed form all; TreeSHAP capped) | primary/dtree | True | True |  | exact | yes |
| E2 row absent for an empty episode set (recomputed n = 0) | primary/dtree/native/false_alarm | absent | absent |  | exact | yes |
| E2 capped_subsample | primary/dtree/native/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/dtree/native/true_alarm | 86 | 86 | 0 | exact | yes |
| E2 mean normalized entropy | primary/dtree/native/true_alarm | 0.181696 | 0.181696 | 0 | entropy | yes |
| E2 dominant_channel | primary/dtree/native/true_alarm | channel_31 | channel_31 |  | exact | yes |
| E2 dominant_share | primary/dtree/native/true_alarm | 0.5 | 0.5 | 0 | share | yes |
| E2 top3_share | primary/dtree/native/true_alarm | 0.930233 | 0.930233 | 1.11022e-16 | share | yes |
| E2 row absent for an empty episode set (recomputed n = 0) | primary/dtree/occlusion/false_alarm | absent | absent |  | exact | yes |
| E2 capped_subsample | primary/dtree/occlusion/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/dtree/occlusion/true_alarm | 86 | 86 | 0 | exact | yes |
| E2 mean normalized entropy | primary/dtree/occlusion/true_alarm | 0.324418 | 0.324418 | 5.55112e-17 | entropy | yes |
| E2 dominant_channel | primary/dtree/occlusion/true_alarm | channel_31 | channel_31 |  | exact | yes |
| E2 dominant_share | primary/dtree/occlusion/true_alarm | 0.5 | 0.5 | 0 | share | yes |
| E2 top3_share | primary/dtree/occlusion/true_alarm | 0.930233 | 0.930233 | 1.11022e-16 | share | yes |
| E2 row absent for an empty episode set (recomputed n = 0) | primary/dtree/raw/false_alarm | absent | absent |  | exact | yes |
| E2 capped_subsample | primary/dtree/raw/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/dtree/raw/true_alarm | 86 | 86 | 0 | exact | yes |
| E2 mean normalized entropy | primary/dtree/raw/true_alarm | 0.926178 | 0.926178 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | primary/dtree/raw/true_alarm | channel_22 | channel_22 |  | exact | yes |
| E2 dominant_share | primary/dtree/raw/true_alarm | 0.348837 | 0.348837 | 0 | share | yes |
| E2 top3_share | primary/dtree/raw/true_alarm | 0.651163 | 0.651163 | 0 | share | yes |
| E2 row absent for an empty episode set (recomputed n = 0) | primary/dtree/feature/false_alarm | absent | absent |  | exact | yes |
| E2 capped_subsample | primary/dtree/feature/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/dtree/feature/true_alarm | 86 | 86 | 0 | exact | yes |
| E2 mean normalized entropy | primary/dtree/feature/true_alarm | 0.898801 | 0.898801 | 0 | entropy | yes |
| E2 dominant_channel | primary/dtree/feature/true_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/dtree/feature/true_alarm | 0.197674 | 0.197674 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/dtree/feature/true_alarm | 0.313953 | 0.313953 | 0 | share | yes |
| E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted | primary/iforest | True | True |  | exact | yes |
| E2 capped flag (attr, 3 reps) == (n_episodes > 20000) | primary/iforest | [True, True, True] | [True, True, True] |  | exact | yes |
| E2 attr query_windows == recomputed episode peak windows | primary/iforest | True | True |  | exact | yes |
| E2 occlusion rows computed == cap subsample (or all) | primary/iforest | True | True |  | exact | yes |
| E2 native rows computed == expected (closed form all; TreeSHAP capped) | primary/iforest | True | True |  | exact | yes |
| E2 capped_subsample | primary/iforest/native/false_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/iforest/native/false_alarm | 17772 | 17772 | 0 | exact | yes |
| E2 mean normalized entropy | primary/iforest/native/false_alarm | 0.931659 | 0.931659 | 0 | entropy | yes |
| E2 dominant_channel | primary/iforest/native/false_alarm | channel_65 | channel_65 |  | exact | yes |
| E2 dominant_share | primary/iforest/native/false_alarm | 0.0612199 | 0.0612199 | 6.245e-17 | share | yes |
| E2 top3_share | primary/iforest/native/false_alarm | 0.173194 | 0.173194 | 5.55112e-17 | share | yes |
| E2 capped_subsample | primary/iforest/native/true_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/iforest/native/true_alarm | 2228 | 2228 | 0 | exact | yes |
| E2 mean normalized entropy | primary/iforest/native/true_alarm | 0.934615 | 0.934615 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | primary/iforest/native/true_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/iforest/native/true_alarm | 0.0623878 | 0.0623878 | 7.63278e-17 | share | yes |
| E2 top3_share | primary/iforest/native/true_alarm | 0.180431 | 0.180431 | 5.55112e-17 | share | yes |
| E2 capped_subsample | primary/iforest/occlusion/false_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/iforest/occlusion/false_alarm | 17772 | 17772 | 0 | exact | yes |
| E2 mean normalized entropy | primary/iforest/occlusion/false_alarm | 0.730298 | 0.730298 | 0 | entropy | yes |
| E2 dominant_channel | primary/iforest/occlusion/false_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/iforest/occlusion/false_alarm | 0.0832771 | 0.0832771 | 9.71445e-17 | share | yes |
| E2 top3_share | primary/iforest/occlusion/false_alarm | 0.190806 | 0.190806 | 0 | share | yes |
| E2 capped_subsample | primary/iforest/occlusion/true_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/iforest/occlusion/true_alarm | 2228 | 2228 | 0 | exact | yes |
| E2 mean normalized entropy | primary/iforest/occlusion/true_alarm | 0.746398 | 0.746398 | 0 | entropy | yes |
| E2 dominant_channel | primary/iforest/occlusion/true_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/iforest/occlusion/true_alarm | 0.0830341 | 0.0830341 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/iforest/occlusion/true_alarm | 0.195691 | 0.195691 | 2.77556e-17 | share | yes |
| E2 capped_subsample | primary/iforest/raw/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/iforest/raw/false_alarm | 84527 | 84527 | 0 | exact | yes |
| E2 mean normalized entropy | primary/iforest/raw/false_alarm | 0.944464 | 0.944464 | 0 | entropy | yes |
| E2 dominant_channel | primary/iforest/raw/false_alarm | channel_29 | channel_29 |  | exact | yes |
| E2 dominant_share | primary/iforest/raw/false_alarm | 0.146261 | 0.146261 | 2.77556e-17 | share | yes |
| E2 top3_share | primary/iforest/raw/false_alarm | 0.410969 | 0.410969 | 0 | share | yes |
| E2 capped_subsample | primary/iforest/raw/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/iforest/raw/true_alarm | 10539 | 10539 | 0 | exact | yes |
| E2 mean normalized entropy | primary/iforest/raw/true_alarm | 0.931247 | 0.931247 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | primary/iforest/raw/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | primary/iforest/raw/true_alarm | 0.131512 | 0.131512 | 2.77556e-17 | share | yes |
| E2 top3_share | primary/iforest/raw/true_alarm | 0.335326 | 0.335326 | 5.55112e-17 | share | yes |
| E2 capped_subsample | primary/iforest/feature/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/iforest/feature/false_alarm | 84527 | 84527 | 0 | exact | yes |
| E2 mean normalized entropy | primary/iforest/feature/false_alarm | 0.924246 | 0.924246 | 0 | entropy | yes |
| E2 dominant_channel | primary/iforest/feature/false_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/iforest/feature/false_alarm | 0.380659 | 0.380659 | 0 | share | yes |
| E2 top3_share | primary/iforest/feature/false_alarm | 0.472382 | 0.472382 | 5.55112e-17 | share | yes |
| E2 capped_subsample | primary/iforest/feature/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/iforest/feature/true_alarm | 10539 | 10539 | 0 | exact | yes |
| E2 mean normalized entropy | primary/iforest/feature/true_alarm | 0.922764 | 0.922764 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | primary/iforest/feature/true_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/iforest/feature/true_alarm | 0.327261 | 0.327261 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/iforest/feature/true_alarm | 0.415789 | 0.415789 | 0 | share | yes |
| E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted | primary/hgb | True | True |  | exact | yes |
| E2 capped flag (attr, 3 reps) == (n_episodes > 20000) | primary/hgb | [True, True, True] | [True, True, True] |  | exact | yes |
| E2 attr query_windows == recomputed episode peak windows | primary/hgb | True | True |  | exact | yes |
| E2 occlusion rows computed == cap subsample (or all) | primary/hgb | True | True |  | exact | yes |
| E2 native rows computed == expected (closed form all; TreeSHAP capped) | primary/hgb | True | True |  | exact | yes |
| E2 capped_subsample | primary/hgb/native/false_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/hgb/native/false_alarm | 17576 | 17576 | 0 | exact | yes |
| E2 mean normalized entropy | primary/hgb/native/false_alarm | 0.741074 | 0.741074 | 0 | entropy | yes |
| E2 dominant_channel | primary/hgb/native/false_alarm | channel_31 | channel_31 |  | exact | yes |
| E2 dominant_share | primary/hgb/native/false_alarm | 0.426718 | 0.426718 | 0 | share | yes |
| E2 top3_share | primary/hgb/native/false_alarm | 0.917046 | 0.917046 | 0 | share | yes |
| E2 capped_subsample | primary/hgb/native/true_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/hgb/native/true_alarm | 2424 | 2424 | 0 | exact | yes |
| E2 mean normalized entropy | primary/hgb/native/true_alarm | 0.736785 | 0.736785 | 0 | entropy | yes |
| E2 dominant_channel | primary/hgb/native/true_alarm | channel_61 | channel_61 |  | exact | yes |
| E2 dominant_share | primary/hgb/native/true_alarm | 0.611386 | 0.611386 | 0 | share | yes |
| E2 top3_share | primary/hgb/native/true_alarm | 0.954208 | 0.954208 | 0 | share | yes |
| E2 capped_subsample | primary/hgb/occlusion/false_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/hgb/occlusion/false_alarm | 17576 | 17576 | 0 | exact | yes |
| E2 mean normalized entropy | primary/hgb/occlusion/false_alarm | 0.553032 | 0.553032 | 0 | entropy | yes |
| E2 dominant_channel | primary/hgb/occlusion/false_alarm | channel_21 | channel_21 |  | exact | yes |
| E2 dominant_share | primary/hgb/occlusion/false_alarm | 0.508705 | 0.508705 | 0 | share | yes |
| E2 top3_share | primary/hgb/occlusion/false_alarm | 0.735833 | 0.735833 | 0 | share | yes |
| E2 capped_subsample | primary/hgb/occlusion/true_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/hgb/occlusion/true_alarm | 2424 | 2424 | 0 | exact | yes |
| E2 mean normalized entropy | primary/hgb/occlusion/true_alarm | 0.583284 | 0.583284 | 0 | entropy | yes |
| E2 dominant_channel | primary/hgb/occlusion/true_alarm | channel_21 | channel_21 |  | exact | yes |
| E2 dominant_share | primary/hgb/occlusion/true_alarm | 0.471122 | 0.471122 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/hgb/occlusion/true_alarm | 0.609736 | 0.609736 | 0 | share | yes |
| E2 capped_subsample | primary/hgb/raw/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/hgb/raw/false_alarm | 20710 | 20710 | 0 | exact | yes |
| E2 mean normalized entropy | primary/hgb/raw/false_alarm | 0.946171 | 0.946171 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | primary/hgb/raw/false_alarm | channel_29 | channel_29 |  | exact | yes |
| E2 dominant_share | primary/hgb/raw/false_alarm | 0.262578 | 0.262578 | 0 | share | yes |
| E2 top3_share | primary/hgb/raw/false_alarm | 0.64901 | 0.64901 | 0 | share | yes |
| E2 capped_subsample | primary/hgb/raw/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/hgb/raw/true_alarm | 2872 | 2872 | 0 | exact | yes |
| E2 mean normalized entropy | primary/hgb/raw/true_alarm | 0.90676 | 0.90676 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | primary/hgb/raw/true_alarm | channel_31 | channel_31 |  | exact | yes |
| E2 dominant_share | primary/hgb/raw/true_alarm | 0.280292 | 0.280292 | 0 | share | yes |
| E2 top3_share | primary/hgb/raw/true_alarm | 0.54422 | 0.54422 | 0 | share | yes |
| E2 capped_subsample | primary/hgb/feature/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/hgb/feature/false_alarm | 20710 | 20710 | 0 | exact | yes |
| E2 mean normalized entropy | primary/hgb/feature/false_alarm | 0.937435 | 0.937435 | 0 | entropy | yes |
| E2 dominant_channel | primary/hgb/feature/false_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/hgb/feature/false_alarm | 0.525495 | 0.525495 | 0 | share | yes |
| E2 top3_share | primary/hgb/feature/false_alarm | 0.584887 | 0.584887 | 0 | share | yes |
| E2 capped_subsample | primary/hgb/feature/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/hgb/feature/true_alarm | 2872 | 2872 | 0 | exact | yes |
| E2 mean normalized entropy | primary/hgb/feature/true_alarm | 0.925949 | 0.925949 | 0 | entropy | yes |
| E2 dominant_channel | primary/hgb/feature/true_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/hgb/feature/true_alarm | 0.420961 | 0.420961 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/hgb/feature/true_alarm | 0.544568 | 0.544568 | 0 | share | yes |
| E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted | primary/pca | True | True |  | exact | yes |
| E2 capped flag (attr, 3 reps) == (n_episodes > 20000) | primary/pca | [True, True, True] | [True, True, True] |  | exact | yes |
| E2 attr query_windows == recomputed episode peak windows | primary/pca | True | True |  | exact | yes |
| E2 occlusion rows computed == cap subsample (or all) | primary/pca | True | True |  | exact | yes |
| E2 native rows computed == expected (closed form all; TreeSHAP capped) | primary/pca | True | True |  | exact | yes |
| E2 capped_subsample | primary/pca/native/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/pca/native/false_alarm | 27515 | 27515 | 0 | exact | yes |
| E2 mean normalized entropy | primary/pca/native/false_alarm | 0.54979 | 0.54979 | 0 | entropy | yes |
| E2 dominant_channel | primary/pca/native/false_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/pca/native/false_alarm | 0.408141 | 0.408141 | 0 | share | yes |
| E2 top3_share | primary/pca/native/false_alarm | 0.699219 | 0.699219 | 0 | share | yes |
| E2 capped_subsample | primary/pca/native/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/pca/native/true_alarm | 2654 | 2654 | 0 | exact | yes |
| E2 mean normalized entropy | primary/pca/native/true_alarm | 0.53879 | 0.53879 | 0 | entropy | yes |
| E2 dominant_channel | primary/pca/native/true_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/pca/native/true_alarm | 0.303316 | 0.303316 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/pca/native/true_alarm | 0.625094 | 0.625094 | 0 | share | yes |
| E2 capped_subsample | primary/pca/occlusion/false_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/pca/occlusion/false_alarm | 18249 | 18249 | 0 | exact | yes |
| E2 mean normalized entropy | primary/pca/occlusion/false_alarm | 0.390964 | 0.390964 | 5.55112e-17 | entropy | yes |
| E2 dominant_channel | primary/pca/occlusion/false_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/pca/occlusion/false_alarm | 0.420571 | 0.420571 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/pca/occlusion/false_alarm | 0.712642 | 0.712642 | 0 | share | yes |
| E2 capped_subsample | primary/pca/occlusion/true_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/pca/occlusion/true_alarm | 1751 | 1751 | 0 | exact | yes |
| E2 mean normalized entropy | primary/pca/occlusion/true_alarm | 0.377968 | 0.377968 | 0 | entropy | yes |
| E2 dominant_channel | primary/pca/occlusion/true_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/pca/occlusion/true_alarm | 0.326099 | 0.326099 | 0 | share | yes |
| E2 top3_share | primary/pca/occlusion/true_alarm | 0.646488 | 0.646488 | 0 | share | yes |
| E2 capped_subsample | primary/pca/raw/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/pca/raw/false_alarm | 27515 | 27515 | 0 | exact | yes |
| E2 mean normalized entropy | primary/pca/raw/false_alarm | 0.926404 | 0.926404 | 0 | entropy | yes |
| E2 dominant_channel | primary/pca/raw/false_alarm | channel_58 | channel_58 |  | exact | yes |
| E2 dominant_share | primary/pca/raw/false_alarm | 0.426022 | 0.426022 | 0 | share | yes |
| E2 top3_share | primary/pca/raw/false_alarm | 0.684972 | 0.684972 | 0 | share | yes |
| E2 capped_subsample | primary/pca/raw/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/pca/raw/true_alarm | 2654 | 2654 | 0 | exact | yes |
| E2 mean normalized entropy | primary/pca/raw/true_alarm | 0.929426 | 0.929426 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | primary/pca/raw/true_alarm | channel_64 | channel_64 |  | exact | yes |
| E2 dominant_share | primary/pca/raw/true_alarm | 0.189148 | 0.189148 | 8.32667e-17 | share | yes |
| E2 top3_share | primary/pca/raw/true_alarm | 0.526375 | 0.526375 | 0 | share | yes |
| E2 capped_subsample | primary/pca/feature/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/pca/feature/false_alarm | 27515 | 27515 | 0 | exact | yes |
| E2 mean normalized entropy | primary/pca/feature/false_alarm | 0.890789 | 0.890789 | 0 | entropy | yes |
| E2 dominant_channel | primary/pca/feature/false_alarm | channel_64 | channel_64 |  | exact | yes |
| E2 dominant_share | primary/pca/feature/false_alarm | 0.178521 | 0.178521 | 2.77556e-17 | share | yes |
| E2 top3_share | primary/pca/feature/false_alarm | 0.476504 | 0.476504 | 0 | share | yes |
| E2 capped_subsample | primary/pca/feature/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/pca/feature/true_alarm | 2654 | 2654 | 0 | exact | yes |
| E2 mean normalized entropy | primary/pca/feature/true_alarm | 0.885691 | 0.885691 | 0 | entropy | yes |
| E2 dominant_channel | primary/pca/feature/true_alarm | channel_64 | channel_64 |  | exact | yes |
| E2 dominant_share | primary/pca/feature/true_alarm | 0.20422 | 0.20422 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/pca/feature/true_alarm | 0.467219 | 0.467219 | 5.55112e-17 | share | yes |
| E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted | primary/ae | True | True |  | exact | yes |
| E2 capped flag (attr, 3 reps) == (n_episodes > 20000) | primary/ae | [True, True, True] | [True, True, True] |  | exact | yes |
| E2 attr query_windows == recomputed episode peak windows | primary/ae | True | True |  | exact | yes |
| E2 occlusion rows computed == cap subsample (or all) | primary/ae | True | True |  | exact | yes |
| E2 native rows computed == expected (closed form all; TreeSHAP capped) | primary/ae | True | True |  | exact | yes |
| E2 capped_subsample | primary/ae/native/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/ae/native/false_alarm | 34916 | 34916 | 0 | exact | yes |
| E2 mean normalized entropy | primary/ae/native/false_alarm | 0.55615 | 0.55615 | 0 | entropy | yes |
| E2 dominant_channel | primary/ae/native/false_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/ae/native/false_alarm | 0.446242 | 0.446242 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/ae/native/false_alarm | 0.690171 | 0.690171 | 0 | share | yes |
| E2 capped_subsample | primary/ae/native/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/ae/native/true_alarm | 3305 | 3305 | 0 | exact | yes |
| E2 mean normalized entropy | primary/ae/native/true_alarm | 0.552441 | 0.552441 | 0 | entropy | yes |
| E2 dominant_channel | primary/ae/native/true_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/ae/native/true_alarm | 0.351589 | 0.351589 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/ae/native/true_alarm | 0.622088 | 0.622088 | 0 | share | yes |
| E2 capped_subsample | primary/ae/occlusion/false_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/ae/occlusion/false_alarm | 18280 | 18280 | 0 | exact | yes |
| E2 mean normalized entropy | primary/ae/occlusion/false_alarm | 0.398182 | 0.398182 | 0 | entropy | yes |
| E2 dominant_channel | primary/ae/occlusion/false_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/ae/occlusion/false_alarm | 0.460284 | 0.460284 | 0 | share | yes |
| E2 top3_share | primary/ae/occlusion/false_alarm | 0.708534 | 0.708534 | 0 | share | yes |
| E2 capped_subsample | primary/ae/occlusion/true_alarm | True | True |  | exact | yes |
| E2 n episodes | primary/ae/occlusion/true_alarm | 1720 | 1720 | 0 | exact | yes |
| E2 mean normalized entropy | primary/ae/occlusion/true_alarm | 0.387908 | 0.387908 | 0 | entropy | yes |
| E2 dominant_channel | primary/ae/occlusion/true_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/ae/occlusion/true_alarm | 0.368605 | 0.368605 | 0 | share | yes |
| E2 top3_share | primary/ae/occlusion/true_alarm | 0.646512 | 0.646512 | 0 | share | yes |
| E2 capped_subsample | primary/ae/raw/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/ae/raw/false_alarm | 34916 | 34916 | 0 | exact | yes |
| E2 mean normalized entropy | primary/ae/raw/false_alarm | 0.927394 | 0.927394 | 0 | entropy | yes |
| E2 dominant_channel | primary/ae/raw/false_alarm | channel_58 | channel_58 |  | exact | yes |
| E2 dominant_share | primary/ae/raw/false_alarm | 0.415769 | 0.415769 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/ae/raw/false_alarm | 0.64996 | 0.64996 | 0 | share | yes |
| E2 capped_subsample | primary/ae/raw/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/ae/raw/true_alarm | 3305 | 3305 | 0 | exact | yes |
| E2 mean normalized entropy | primary/ae/raw/true_alarm | 0.930531 | 0.930531 | 0 | entropy | yes |
| E2 dominant_channel | primary/ae/raw/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | primary/ae/raw/true_alarm | 0.179123 | 0.179123 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/ae/raw/true_alarm | 0.484115 | 0.484115 | 5.55112e-17 | share | yes |
| E2 capped_subsample | primary/ae/feature/false_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/ae/feature/false_alarm | 34916 | 34916 | 0 | exact | yes |
| E2 mean normalized entropy | primary/ae/feature/false_alarm | 0.895511 | 0.895511 | 0 | entropy | yes |
| E2 dominant_channel | primary/ae/feature/false_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/ae/feature/false_alarm | 0.203145 | 0.203145 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/ae/feature/false_alarm | 0.457813 | 0.457813 | 0 | share | yes |
| E2 capped_subsample | primary/ae/feature/true_alarm | False | False |  | exact | yes |
| E2 n episodes | primary/ae/feature/true_alarm | 3305 | 3305 | 0 | exact | yes |
| E2 mean normalized entropy | primary/ae/feature/true_alarm | 0.890402 | 0.890402 | 0 | entropy | yes |
| E2 dominant_channel | primary/ae/feature/true_alarm | channel_76 | channel_76 |  | exact | yes |
| E2 dominant_share | primary/ae/feature/true_alarm | 0.159153 | 0.159153 | 5.55112e-17 | share | yes |
| E2 top3_share | primary/ae/feature/true_alarm | 0.442663 | 0.442663 | 0 | share | yes |
| E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted | light/lr | True | True |  | exact | yes |
| E2 capped flag (attr, 3 reps) == (n_episodes > 20000) | light/lr | [True, True, True] | [True, True, True] |  | exact | yes |
| E2 attr query_windows == recomputed episode peak windows | light/lr | True | True |  | exact | yes |
| E2 occlusion rows computed == cap subsample (or all) | light/lr | True | True |  | exact | yes |
| E2 native rows computed == expected (closed form all; TreeSHAP capped) | light/lr | True | True |  | exact | yes |
| E2 capped_subsample | light/lr/native/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/lr/native/false_alarm | 98461 | 98461 | 0 | exact | yes |
| E2 mean normalized entropy | light/lr/native/false_alarm | 0.843276 | 0.843276 | 0 | entropy | yes |
| E2 dominant_channel | light/lr/native/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/lr/native/false_alarm | 0.560608 | 0.560608 | 0 | share | yes |
| E2 top3_share | light/lr/native/false_alarm | 0.971745 | 0.971745 | 0 | share | yes |
| E2 capped_subsample | light/lr/native/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/lr/native/true_alarm | 13098 | 13098 | 0 | exact | yes |
| E2 mean normalized entropy | light/lr/native/true_alarm | 0.851302 | 0.851302 | 0 | entropy | yes |
| E2 dominant_channel | light/lr/native/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/lr/native/true_alarm | 0.540082 | 0.540082 | 0 | share | yes |
| E2 top3_share | light/lr/native/true_alarm | 0.975721 | 0.975721 | 0 | share | yes |
| E2 capped_subsample | light/lr/occlusion/false_alarm | True | True |  | exact | yes |
| E2 n episodes | light/lr/occlusion/false_alarm | 17419 | 17419 | 0 | exact | yes |
| E2 mean normalized entropy | light/lr/occlusion/false_alarm | 0.480724 | 0.480724 | 0 | entropy | yes |
| E2 dominant_channel | light/lr/occlusion/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/lr/occlusion/false_alarm | 0.432229 | 0.432229 | 0 | share | yes |
| E2 top3_share | light/lr/occlusion/false_alarm | 0.905505 | 0.905505 | 0 | share | yes |
| E2 capped_subsample | light/lr/occlusion/true_alarm | True | True |  | exact | yes |
| E2 n episodes | light/lr/occlusion/true_alarm | 2331 | 2331 | 0 | exact | yes |
| E2 mean normalized entropy | light/lr/occlusion/true_alarm | 0.493047 | 0.493047 | 5.55112e-17 | entropy | yes |
| E2 dominant_channel | light/lr/occlusion/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/lr/occlusion/true_alarm | 0.432432 | 0.432432 | 5.55112e-17 | share | yes |
| E2 top3_share | light/lr/occlusion/true_alarm | 0.804805 | 0.804805 | 0 | share | yes |
| E2 capped_subsample | light/lr/raw/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/lr/raw/false_alarm | 98461 | 98461 | 0 | exact | yes |
| E2 mean normalized entropy | light/lr/raw/false_alarm | 0.921543 | 0.921543 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/lr/raw/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/lr/raw/false_alarm | 0.339759 | 0.339759 | 0 | share | yes |
| E2 top3_share | light/lr/raw/false_alarm | 0.944902 | 0.944902 | 1.11022e-16 | share | yes |
| E2 capped_subsample | light/lr/raw/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/lr/raw/true_alarm | 13098 | 13098 | 0 | exact | yes |
| E2 mean normalized entropy | light/lr/raw/true_alarm | 0.928552 | 0.928552 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/lr/raw/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/lr/raw/true_alarm | 0.319743 | 0.319743 | 5.55112e-17 | share | yes |
| E2 top3_share | light/lr/raw/true_alarm | 0.900825 | 0.900825 | 0 | share | yes |
| E2 capped_subsample | light/lr/feature/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/lr/feature/false_alarm | 98461 | 98461 | 0 | exact | yes |
| E2 mean normalized entropy | light/lr/feature/false_alarm | 0.978025 | 0.978025 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/lr/feature/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/lr/feature/false_alarm | 0.283188 | 0.283188 | 0 | share | yes |
| E2 top3_share | light/lr/feature/false_alarm | 0.602645 | 0.602645 | 0 | share | yes |
| E2 capped_subsample | light/lr/feature/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/lr/feature/true_alarm | 13098 | 13098 | 0 | exact | yes |
| E2 mean normalized entropy | light/lr/feature/true_alarm | 0.976513 | 0.976513 | 0 | entropy | yes |
| E2 dominant_channel | light/lr/feature/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/lr/feature/true_alarm | 0.274698 | 0.274698 | 0 | share | yes |
| E2 top3_share | light/lr/feature/true_alarm | 0.609177 | 0.609177 | 0 | share | yes |
| E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted | light/dtree | True | True |  | exact | yes |
| E2 capped flag (attr, 3 reps) == (n_episodes > 20000) | light/dtree | [True, True, True] | [True, True, True] |  | exact | yes |
| E2 attr query_windows == recomputed episode peak windows | light/dtree | True | True |  | exact | yes |
| E2 occlusion rows computed == cap subsample (or all) | light/dtree | True | True |  | exact | yes |
| E2 native rows computed == expected (closed form all; TreeSHAP capped) | light/dtree | True | True |  | exact | yes |
| E2 capped_subsample | light/dtree/native/false_alarm | True | True |  | exact | yes |
| E2 n episodes | light/dtree/native/false_alarm | 18118 | 18118 | 0 | exact | yes |
| E2 mean normalized entropy | light/dtree/native/false_alarm | 0.0889765 | 0.0889765 | 0 | entropy | yes |
| E2 dominant_channel | light/dtree/native/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/dtree/native/false_alarm | 0.526493 | 0.526493 | 0 | share | yes |
| E2 top3_share | light/dtree/native/false_alarm | 1 | 1 | 0 | share | yes |
| E2 capped_subsample | light/dtree/native/true_alarm | True | True |  | exact | yes |
| E2 n episodes | light/dtree/native/true_alarm | 1643 | 1643 | 0 | exact | yes |
| E2 mean normalized entropy | light/dtree/native/true_alarm | 0.0894347 | 0.0894347 | 6.93889e-17 | entropy | yes |
| E2 dominant_channel | light/dtree/native/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/dtree/native/true_alarm | 0.573341 | 0.573341 | 0 | share | yes |
| E2 top3_share | light/dtree/native/true_alarm | 1 | 1 | 0 | share | yes |
| E2 capped_subsample | light/dtree/occlusion/false_alarm | True | True |  | exact | yes |
| E2 n episodes | light/dtree/occlusion/false_alarm | 18118 | 18118 | 0 | exact | yes |
| E2 mean normalized entropy | light/dtree/occlusion/false_alarm | 0.214599 | 0.214599 | 2.77556e-17 | entropy | yes |
| E2 dominant_channel | light/dtree/occlusion/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/dtree/occlusion/false_alarm | 0.527486 | 0.527486 | 0 | share | yes |
| E2 top3_share | light/dtree/occlusion/false_alarm | 1 | 1 | 0 | share | yes |
| E2 capped_subsample | light/dtree/occlusion/true_alarm | True | True |  | exact | yes |
| E2 n episodes | light/dtree/occlusion/true_alarm | 1643 | 1643 | 0 | exact | yes |
| E2 mean normalized entropy | light/dtree/occlusion/true_alarm | 0.213218 | 0.213218 | 5.55112e-17 | entropy | yes |
| E2 dominant_channel | light/dtree/occlusion/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/dtree/occlusion/true_alarm | 0.576385 | 0.576385 | 0 | share | yes |
| E2 top3_share | light/dtree/occlusion/true_alarm | 1 | 1 | 0 | share | yes |
| E2 capped_subsample | light/dtree/raw/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/dtree/raw/false_alarm | 71318 | 71318 | 0 | exact | yes |
| E2 mean normalized entropy | light/dtree/raw/false_alarm | 0.909563 | 0.909563 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/dtree/raw/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/dtree/raw/false_alarm | 0.527833 | 0.527833 | 0 | share | yes |
| E2 top3_share | light/dtree/raw/false_alarm | 0.988825 | 0.988825 | 1.11022e-16 | share | yes |
| E2 capped_subsample | light/dtree/raw/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/dtree/raw/true_alarm | 6537 | 6537 | 0 | exact | yes |
| E2 mean normalized entropy | light/dtree/raw/true_alarm | 0.91331 | 0.91331 | 0 | entropy | yes |
| E2 dominant_channel | light/dtree/raw/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/dtree/raw/true_alarm | 0.5527 | 0.5527 | 0 | share | yes |
| E2 top3_share | light/dtree/raw/true_alarm | 0.984549 | 0.984549 | 1.11022e-16 | share | yes |
| E2 capped_subsample | light/dtree/feature/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/dtree/feature/false_alarm | 71318 | 71318 | 0 | exact | yes |
| E2 mean normalized entropy | light/dtree/feature/false_alarm | 0.977615 | 0.977615 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/dtree/feature/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/dtree/feature/false_alarm | 0.28286 | 0.28286 | 0 | share | yes |
| E2 top3_share | light/dtree/feature/false_alarm | 0.666564 | 0.666564 | 0 | share | yes |
| E2 capped_subsample | light/dtree/feature/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/dtree/feature/true_alarm | 6537 | 6537 | 0 | exact | yes |
| E2 mean normalized entropy | light/dtree/feature/true_alarm | 0.975676 | 0.975676 | 0 | entropy | yes |
| E2 dominant_channel | light/dtree/feature/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/dtree/feature/true_alarm | 0.287747 | 0.287747 | 0 | share | yes |
| E2 top3_share | light/dtree/feature/true_alarm | 0.668349 | 0.668349 | 0 | share | yes |
| E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted | light/iforest | True | True |  | exact | yes |
| E2 capped flag (attr, 3 reps) == (n_episodes > 20000) | light/iforest | [True, True, True] | [True, True, True] |  | exact | yes |
| E2 attr query_windows == recomputed episode peak windows | light/iforest | True | True |  | exact | yes |
| E2 occlusion rows computed == cap subsample (or all) | light/iforest | True | True |  | exact | yes |
| E2 native rows computed == expected (closed form all; TreeSHAP capped) | light/iforest | True | True |  | exact | yes |
| E2 capped_subsample | light/iforest/native/false_alarm | True | True |  | exact | yes |
| E2 n episodes | light/iforest/native/false_alarm | 17207 | 17207 | 0 | exact | yes |
| E2 mean normalized entropy | light/iforest/native/false_alarm | 0.910932 | 0.910932 | 0 | entropy | yes |
| E2 dominant_channel | light/iforest/native/false_alarm | channel_42 | channel_42 |  | exact | yes |
| E2 dominant_share | light/iforest/native/false_alarm | 0.21067 | 0.21067 | 2.77556e-17 | share | yes |
| E2 top3_share | light/iforest/native/false_alarm | 0.605103 | 0.605103 | 0 | share | yes |
| E2 capped_subsample | light/iforest/native/true_alarm | True | True |  | exact | yes |
| E2 n episodes | light/iforest/native/true_alarm | 2524 | 2524 | 0 | exact | yes |
| E2 mean normalized entropy | light/iforest/native/true_alarm | 0.909624 | 0.909624 | 0 | entropy | yes |
| E2 dominant_channel | light/iforest/native/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/iforest/native/true_alarm | 0.202853 | 0.202853 | 2.77556e-17 | share | yes |
| E2 top3_share | light/iforest/native/true_alarm | 0.591918 | 0.591918 | 0 | share | yes |
| E2 capped_subsample | light/iforest/occlusion/false_alarm | True | True |  | exact | yes |
| E2 n episodes | light/iforest/occlusion/false_alarm | 17207 | 17207 | 0 | exact | yes |
| E2 mean normalized entropy | light/iforest/occlusion/false_alarm | 0.419396 | 0.419396 | 0 | entropy | yes |
| E2 dominant_channel | light/iforest/occlusion/false_alarm | channel_42 | channel_42 |  | exact | yes |
| E2 dominant_share | light/iforest/occlusion/false_alarm | 0.234556 | 0.234556 | 0 | share | yes |
| E2 top3_share | light/iforest/occlusion/false_alarm | 0.659034 | 0.659034 | 0 | share | yes |
| E2 capped_subsample | light/iforest/occlusion/true_alarm | True | True |  | exact | yes |
| E2 n episodes | light/iforest/occlusion/true_alarm | 2524 | 2524 | 0 | exact | yes |
| E2 mean normalized entropy | light/iforest/occlusion/true_alarm | 0.430903 | 0.430903 | 0 | entropy | yes |
| E2 dominant_channel | light/iforest/occlusion/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/iforest/occlusion/true_alarm | 0.233756 | 0.233756 | 5.55112e-17 | share | yes |
| E2 top3_share | light/iforest/occlusion/true_alarm | 0.648177 | 0.648177 | 0 | share | yes |
| E2 capped_subsample | light/iforest/raw/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/iforest/raw/false_alarm | 49929 | 49929 | 0 | exact | yes |
| E2 mean normalized entropy | light/iforest/raw/false_alarm | 0.91227 | 0.91227 | 0 | entropy | yes |
| E2 dominant_channel | light/iforest/raw/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/iforest/raw/false_alarm | 0.333794 | 0.333794 | 0 | share | yes |
| E2 top3_share | light/iforest/raw/false_alarm | 0.967694 | 0.967694 | 1.11022e-16 | share | yes |
| E2 capped_subsample | light/iforest/raw/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/iforest/raw/true_alarm | 7090 | 7090 | 0 | exact | yes |
| E2 mean normalized entropy | light/iforest/raw/true_alarm | 0.916353 | 0.916353 | 0 | entropy | yes |
| E2 dominant_channel | light/iforest/raw/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/iforest/raw/true_alarm | 0.31622 | 0.31622 | 5.55112e-17 | share | yes |
| E2 top3_share | light/iforest/raw/true_alarm | 0.928773 | 0.928773 | 0 | share | yes |
| E2 capped_subsample | light/iforest/feature/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/iforest/feature/false_alarm | 49929 | 49929 | 0 | exact | yes |
| E2 mean normalized entropy | light/iforest/feature/false_alarm | 0.96784 | 0.96784 | 0 | entropy | yes |
| E2 dominant_channel | light/iforest/feature/false_alarm | channel_46 | channel_46 |  | exact | yes |
| E2 dominant_share | light/iforest/feature/false_alarm | 0.20411 | 0.20411 | 5.55112e-17 | share | yes |
| E2 top3_share | light/iforest/feature/false_alarm | 0.607162 | 0.607162 | 0 | share | yes |
| E2 capped_subsample | light/iforest/feature/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/iforest/feature/true_alarm | 7090 | 7090 | 0 | exact | yes |
| E2 mean normalized entropy | light/iforest/feature/true_alarm | 0.966435 | 0.966435 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/iforest/feature/true_alarm | channel_46 | channel_46 |  | exact | yes |
| E2 dominant_share | light/iforest/feature/true_alarm | 0.197602 | 0.197602 | 8.32667e-17 | share | yes |
| E2 top3_share | light/iforest/feature/true_alarm | 0.581805 | 0.581805 | 0 | share | yes |
| E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted | light/hgb | True | True |  | exact | yes |
| E2 capped flag (attr, 3 reps) == (n_episodes > 20000) | light/hgb | [True, True, True] | [True, True, True] |  | exact | yes |
| E2 attr query_windows == recomputed episode peak windows | light/hgb | True | True |  | exact | yes |
| E2 occlusion rows computed == cap subsample (or all) | light/hgb | True | True |  | exact | yes |
| E2 native rows computed == expected (closed form all; TreeSHAP capped) | light/hgb | True | True |  | exact | yes |
| E2 capped_subsample | light/hgb/native/false_alarm | True | True |  | exact | yes |
| E2 n episodes | light/hgb/native/false_alarm | 17670 | 17670 | 0 | exact | yes |
| E2 mean normalized entropy | light/hgb/native/false_alarm | 0.747116 | 0.747116 | 0 | entropy | yes |
| E2 dominant_channel | light/hgb/native/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/hgb/native/false_alarm | 0.647029 | 0.647029 | 0 | share | yes |
| E2 top3_share | light/hgb/native/false_alarm | 0.963667 | 0.963667 | 1.11022e-16 | share | yes |
| E2 capped_subsample | light/hgb/native/true_alarm | True | True |  | exact | yes |
| E2 n episodes | light/hgb/native/true_alarm | 2164 | 2164 | 0 | exact | yes |
| E2 mean normalized entropy | light/hgb/native/true_alarm | 0.776206 | 0.776206 | 0 | entropy | yes |
| E2 dominant_channel | light/hgb/native/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/hgb/native/true_alarm | 0.521257 | 0.521257 | 0 | share | yes |
| E2 top3_share | light/hgb/native/true_alarm | 0.928835 | 0.928835 | 0 | share | yes |
| E2 capped_subsample | light/hgb/occlusion/false_alarm | True | True |  | exact | yes |
| E2 n episodes | light/hgb/occlusion/false_alarm | 17670 | 17670 | 0 | exact | yes |
| E2 mean normalized entropy | light/hgb/occlusion/false_alarm | 0.415537 | 0.415537 | 0 | entropy | yes |
| E2 dominant_channel | light/hgb/occlusion/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/hgb/occlusion/false_alarm | 0.572269 | 0.572269 | 0 | share | yes |
| E2 top3_share | light/hgb/occlusion/false_alarm | 0.943463 | 0.943463 | 1.11022e-16 | share | yes |
| E2 capped_subsample | light/hgb/occlusion/true_alarm | True | True |  | exact | yes |
| E2 n episodes | light/hgb/occlusion/true_alarm | 2164 | 2164 | 0 | exact | yes |
| E2 mean normalized entropy | light/hgb/occlusion/true_alarm | 0.442036 | 0.442036 | 0 | entropy | yes |
| E2 dominant_channel | light/hgb/occlusion/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/hgb/occlusion/true_alarm | 0.451941 | 0.451941 | 0 | share | yes |
| E2 top3_share | light/hgb/occlusion/true_alarm | 0.892329 | 0.892329 | 0 | share | yes |
| E2 capped_subsample | light/hgb/raw/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/hgb/raw/false_alarm | 41885 | 41885 | 0 | exact | yes |
| E2 mean normalized entropy | light/hgb/raw/false_alarm | 0.940561 | 0.940561 | 0 | entropy | yes |
| E2 dominant_channel | light/hgb/raw/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/hgb/raw/false_alarm | 0.581354 | 0.581354 | 0 | share | yes |
| E2 top3_share | light/hgb/raw/false_alarm | 0.966265 | 0.966265 | 1.11022e-16 | share | yes |
| E2 capped_subsample | light/hgb/raw/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/hgb/raw/true_alarm | 5012 | 5012 | 0 | exact | yes |
| E2 mean normalized entropy | light/hgb/raw/true_alarm | 0.93479 | 0.93479 | 0 | entropy | yes |
| E2 dominant_channel | light/hgb/raw/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/hgb/raw/true_alarm | 0.462889 | 0.462889 | 5.55112e-17 | share | yes |
| E2 top3_share | light/hgb/raw/true_alarm | 0.864924 | 0.864924 | 0 | share | yes |
| E2 capped_subsample | light/hgb/feature/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/hgb/feature/false_alarm | 41885 | 41885 | 0 | exact | yes |
| E2 mean normalized entropy | light/hgb/feature/false_alarm | 0.982636 | 0.982636 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/hgb/feature/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/hgb/feature/false_alarm | 0.243596 | 0.243596 | 0 | share | yes |
| E2 top3_share | light/hgb/feature/false_alarm | 0.594342 | 0.594342 | 0 | share | yes |
| E2 capped_subsample | light/hgb/feature/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/hgb/feature/true_alarm | 5012 | 5012 | 0 | exact | yes |
| E2 mean normalized entropy | light/hgb/feature/true_alarm | 0.979164 | 0.979164 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/hgb/feature/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/hgb/feature/true_alarm | 0.203711 | 0.203711 | 5.55112e-17 | share | yes |
| E2 top3_share | light/hgb/feature/true_alarm | 0.5832 | 0.5832 | 0 | share | yes |
| E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted | light/pca | True | True |  | exact | yes |
| E2 capped flag (attr, 3 reps) == (n_episodes > 20000) | light/pca | [False, False, False] | [False, False, False] |  | exact | yes |
| E2 attr query_windows == recomputed episode peak windows | light/pca | True | True |  | exact | yes |
| E2 occlusion rows computed == cap subsample (or all) | light/pca | True | True |  | exact | yes |
| E2 native rows computed == expected (closed form all; TreeSHAP capped) | light/pca | True | True |  | exact | yes |
| E2 capped_subsample | light/pca/native/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/pca/native/false_alarm | 6875 | 6875 | 0 | exact | yes |
| E2 mean normalized entropy | light/pca/native/false_alarm | 0.788148 | 0.788148 | 0 | entropy | yes |
| E2 dominant_channel | light/pca/native/false_alarm | channel_44 | channel_44 |  | exact | yes |
| E2 dominant_share | light/pca/native/false_alarm | 0.425891 | 0.425891 | 0 | share | yes |
| E2 top3_share | light/pca/native/false_alarm | 0.847855 | 0.847855 | 0 | share | yes |
| E2 capped_subsample | light/pca/native/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/pca/native/true_alarm | 2042 | 2042 | 0 | exact | yes |
| E2 mean normalized entropy | light/pca/native/true_alarm | 0.877885 | 0.877885 | 0 | entropy | yes |
| E2 dominant_channel | light/pca/native/true_alarm | channel_41 | channel_41 |  | exact | yes |
| E2 dominant_share | light/pca/native/true_alarm | 0.259549 | 0.259549 | 0 | share | yes |
| E2 top3_share | light/pca/native/true_alarm | 0.684623 | 0.684623 | 0 | share | yes |
| E2 capped_subsample | light/pca/occlusion/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/pca/occlusion/false_alarm | 6875 | 6875 | 0 | exact | yes |
| E2 mean normalized entropy | light/pca/occlusion/false_alarm | 0.915825 | 0.915825 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/pca/occlusion/false_alarm | channel_41 | channel_41 |  | exact | yes |
| E2 dominant_share | light/pca/occlusion/false_alarm | 0.731055 | 0.731055 | 0 | share | yes |
| E2 top3_share | light/pca/occlusion/false_alarm | 0.925382 | 0.925382 | 0 | share | yes |
| E2 capped_subsample | light/pca/occlusion/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/pca/occlusion/true_alarm | 2042 | 2042 | 0 | exact | yes |
| E2 mean normalized entropy | light/pca/occlusion/true_alarm | 0.878694 | 0.878694 | 0 | entropy | yes |
| E2 dominant_channel | light/pca/occlusion/true_alarm | channel_41 | channel_41 |  | exact | yes |
| E2 dominant_share | light/pca/occlusion/true_alarm | 0.75906 | 0.75906 | 0 | share | yes |
| E2 top3_share | light/pca/occlusion/true_alarm | 0.874633 | 0.874633 | 0 | share | yes |
| E2 capped_subsample | light/pca/raw/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/pca/raw/false_alarm | 6875 | 6875 | 0 | exact | yes |
| E2 mean normalized entropy | light/pca/raw/false_alarm | 0.939834 | 0.939834 | 0 | entropy | yes |
| E2 dominant_channel | light/pca/raw/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/pca/raw/false_alarm | 0.387927 | 0.387927 | 5.55112e-17 | share | yes |
| E2 top3_share | light/pca/raw/false_alarm | 0.856873 | 0.856873 | 0 | share | yes |
| E2 capped_subsample | light/pca/raw/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/pca/raw/true_alarm | 2042 | 2042 | 0 | exact | yes |
| E2 mean normalized entropy | light/pca/raw/true_alarm | 0.965398 | 0.965398 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/pca/raw/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/pca/raw/true_alarm | 0.335455 | 0.335455 | 0 | share | yes |
| E2 top3_share | light/pca/raw/true_alarm | 0.910872 | 0.910872 | 0 | share | yes |
| E2 capped_subsample | light/pca/feature/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/pca/feature/false_alarm | 6875 | 6875 | 0 | exact | yes |
| E2 mean normalized entropy | light/pca/feature/false_alarm | 0.970414 | 0.970414 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/pca/feature/false_alarm | channel_44 | channel_44 |  | exact | yes |
| E2 dominant_share | light/pca/feature/false_alarm | 0.254109 | 0.254109 | 0 | share | yes |
| E2 top3_share | light/pca/feature/false_alarm | 0.605527 | 0.605527 | 0 | share | yes |
| E2 capped_subsample | light/pca/feature/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/pca/feature/true_alarm | 2042 | 2042 | 0 | exact | yes |
| E2 mean normalized entropy | light/pca/feature/true_alarm | 0.971294 | 0.971294 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/pca/feature/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/pca/feature/true_alarm | 0.274731 | 0.274731 | 5.55112e-17 | share | yes |
| E2 top3_share | light/pca/feature/true_alarm | 0.693438 | 0.693438 | 0 | share | yes |
| E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted | light/ae | True | True |  | exact | yes |
| E2 capped flag (attr, 3 reps) == (n_episodes > 20000) | light/ae | [True, True, True] | [True, True, True] |  | exact | yes |
| E2 attr query_windows == recomputed episode peak windows | light/ae | True | True |  | exact | yes |
| E2 occlusion rows computed == cap subsample (or all) | light/ae | True | True |  | exact | yes |
| E2 native rows computed == expected (closed form all; TreeSHAP capped) | light/ae | True | True |  | exact | yes |
| E2 capped_subsample | light/ae/native/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/ae/native/false_alarm | 60728 | 60728 | 0 | exact | yes |
| E2 mean normalized entropy | light/ae/native/false_alarm | 0.92499 | 0.92499 | 0 | entropy | yes |
| E2 dominant_channel | light/ae/native/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/ae/native/false_alarm | 0.246377 | 0.246377 | 8.32667e-17 | share | yes |
| E2 top3_share | light/ae/native/false_alarm | 0.626235 | 0.626235 | 0 | share | yes |
| E2 capped_subsample | light/ae/native/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/ae/native/true_alarm | 6610 | 6610 | 0 | exact | yes |
| E2 mean normalized entropy | light/ae/native/true_alarm | 0.924928 | 0.924928 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/ae/native/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/ae/native/true_alarm | 0.254463 | 0.254463 | 0 | share | yes |
| E2 top3_share | light/ae/native/true_alarm | 0.618154 | 0.618154 | 0 | share | yes |
| E2 capped_subsample | light/ae/occlusion/false_alarm | True | True |  | exact | yes |
| E2 n episodes | light/ae/occlusion/false_alarm | 17823 | 17823 | 0 | exact | yes |
| E2 mean normalized entropy | light/ae/occlusion/false_alarm | 0.969923 | 0.969923 | 0 | entropy | yes |
| E2 dominant_channel | light/ae/occlusion/false_alarm | channel_41 | channel_41 |  | exact | yes |
| E2 dominant_share | light/ae/occlusion/false_alarm | 0.772878 | 0.772878 | 0 | share | yes |
| E2 top3_share | light/ae/occlusion/false_alarm | 0.919935 | 0.919935 | 1.11022e-16 | share | yes |
| E2 capped_subsample | light/ae/occlusion/true_alarm | True | True |  | exact | yes |
| E2 n episodes | light/ae/occlusion/true_alarm | 1914 | 1914 | 0 | exact | yes |
| E2 mean normalized entropy | light/ae/occlusion/true_alarm | 0.959449 | 0.959449 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/ae/occlusion/true_alarm | channel_41 | channel_41 |  | exact | yes |
| E2 dominant_share | light/ae/occlusion/true_alarm | 0.752351 | 0.752351 | 0 | share | yes |
| E2 top3_share | light/ae/occlusion/true_alarm | 0.910136 | 0.910136 | 0 | share | yes |
| E2 capped_subsample | light/ae/raw/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/ae/raw/false_alarm | 60728 | 60728 | 0 | exact | yes |
| E2 mean normalized entropy | light/ae/raw/false_alarm | 0.908009 | 0.908009 | 0 | entropy | yes |
| E2 dominant_channel | light/ae/raw/false_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/ae/raw/false_alarm | 0.430576 | 0.430576 | 0 | share | yes |
| E2 top3_share | light/ae/raw/false_alarm | 0.9698 | 0.9698 | 0 | share | yes |
| E2 capped_subsample | light/ae/raw/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/ae/raw/true_alarm | 6610 | 6610 | 0 | exact | yes |
| E2 mean normalized entropy | light/ae/raw/true_alarm | 0.909148 | 0.909148 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/ae/raw/true_alarm | channel_43 | channel_43 |  | exact | yes |
| E2 dominant_share | light/ae/raw/true_alarm | 0.422088 | 0.422088 | 5.55112e-17 | share | yes |
| E2 top3_share | light/ae/raw/true_alarm | 0.960968 | 0.960968 | 0 | share | yes |
| E2 capped_subsample | light/ae/feature/false_alarm | False | False |  | exact | yes |
| E2 n episodes | light/ae/feature/false_alarm | 60728 | 60728 | 0 | exact | yes |
| E2 mean normalized entropy | light/ae/feature/false_alarm | 0.969952 | 0.969952 | 1.11022e-16 | entropy | yes |
| E2 dominant_channel | light/ae/feature/false_alarm | channel_44 | channel_44 |  | exact | yes |
| E2 dominant_share | light/ae/feature/false_alarm | 0.211649 | 0.211649 | 0 | share | yes |
| E2 top3_share | light/ae/feature/false_alarm | 0.581132 | 0.581132 | 0 | share | yes |
| E2 capped_subsample | light/ae/feature/true_alarm | False | False |  | exact | yes |
| E2 n episodes | light/ae/feature/true_alarm | 6610 | 6610 | 0 | exact | yes |
| E2 mean normalized entropy | light/ae/feature/true_alarm | 0.967375 | 0.967375 | 0 | entropy | yes |
| E2 dominant_channel | light/ae/feature/true_alarm | channel_44 | channel_44 |  | exact | yes |
| E2 dominant_share | light/ae/feature/true_alarm | 0.202723 | 0.202723 | 0 | share | yes |
| E2 top3_share | light/ae/feature/true_alarm | 0.567625 | 0.567625 | 0 | share | yes |
| threshold (q=0.99 of nominal validation ensemble score) | primary/lr | 0.43872 | 0.43872 | 5.55112e-17 | share | yes |
| threshold == episodes npz threshold | primary/lr | 0.43872 | 0.43872 | 0 | share | yes |
| ensemble mean_test == npz mean_test (max abs diff) | primary/lr | 0 | 0 | 0 | share | yes |
| flags == mean_test > threshold (npz flags) | primary/lr | True | True |  | exact | yes |
| episodes (ep_start/ep_end) == recomputed runs | primary/lr | True | True |  | exact | yes |
| episode peaks (ep_peak/ep_peak_window) == recomputed | primary/lr | True | True |  | exact | yes |
| flag_rate | primary/lr | 0.404391 | 0.404391 | 0 | share | yes |
| nominal_flag_rate p | primary/lr | 0.363275 | 0.363275 | 0 | share | yes |
| episodes | primary/lr | 39868 | 39868 | 0 | exact | yes |
| fa_episodes | primary/lr | 38925 | 38925 | 0 | exact | yes |
| ta_episodes | primary/lr | 943 | 943 | 0 | exact | yes |
| other_labeled_episodes | primary/lr | 0 | 0 | 0 | exact | yes |
| multi_event_episodes | primary/lr | 9 | 9 | 0 | exact | yes |
| scoreable_events | primary/lr | 91 | 91 | 0 | exact | yes |
| detected_events | primary/lr | 76 | 76 | 0 | exact | yes |
| event_recall | primary/lr | 0.835165 | 0.835165 | 0 | share | yes |
| chance_event_recall | primary/lr | 0.980924 | 0.980924 | 0 | share | yes |
| window_auroc (optional) | primary/lr | 0.735788 | 0.735788 | 0 | auroc_win | yes |
| window_ap (optional) | primary/lr | 0.611957 | 0.611957 | 0 | auroc_win | yes |
| VOR all TPe | primary/lr | 76 | 76 | 0 | exact | yes |
| VOR all FNe | primary/lr | 15 | 15 | 0 | exact | yes |
| VOR all FPe | primary/lr | 38925 | 38925 | 0 | exact | yes |
| VOR all FPt_s | primary/lr | 8.35367e+07 | 8.35367e+07 | 0 | seconds | yes |
| VOR all Nt_s | primary/lr | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR all Pre | primary/lr | 0.00111988 | 0.00111988 | 4.51028e-17 | share | yes |
| VOR all Rece | primary/lr | 0.835165 | 0.835165 | 0 | share | yes |
| VOR all F0.5e | primary/lr | 0.00139938 | 0.00139938 | 8.23994e-18 | share | yes |
| VOR anomalies TPe | primary/lr | 45 | 45 | 0 | exact | yes |
| VOR anomalies FNe | primary/lr | 10 | 10 | 0 | exact | yes |
| VOR anomalies FPe | primary/lr | 38925 | 38925 | 0 | exact | yes |
| VOR anomalies FPt_s | primary/lr | 8.35367e+07 | 8.35367e+07 | 0 | seconds | yes |
| VOR anomalies Nt_s | primary/lr | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR anomalies Pre | primary/lr | 0.000663612 | 0.000663612 | 1.31188e-17 | share | yes |
| VOR anomalies Rece | primary/lr | 0.818182 | 0.818182 | 0 | share | yes |
| VOR anomalies F0.5e | primary/lr | 0.000829347 | 0.000829347 | 5.9089e-17 | share | yes |
| stale_flagged_window_share | primary/lr | 0.0296827 | 0.0296827 | 6.59195e-17 | share | yes |
| stale_episode_share | primary/lr | 0.000376242 | 0.000376242 | 9.43256e-17 | share | yes |
| stale_fa_episode_share | primary/lr | 0 | 0 | 0 | share | yes |
| stale_detected_peak_share | primary/lr | 0.0921053 | 0.0921053 | 2.77556e-17 | share | yes |
| attr_capped_by_rep | primary/lr | [True, True, True] | [True, True, True] |  | exact | yes |
| E4_subperiod events | primary/lr/pre_drift | 70 | 70 | 0 | exact | yes |
| E4_subperiod detected_events | primary/lr/pre_drift | 67 | 67 | 0 | exact | yes |
| E4_subperiod valid_test_windows | primary/lr/pre_drift | 1156608 | 1156608 | 0 | exact | yes |
| E4_subperiod flag_rate | primary/lr/pre_drift | 0.478622 | 0.478622 | 0 | share | yes |
| E4_subperiod episodes | primary/lr/pre_drift | 35423 | 35423 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/lr/pre_drift | 34789 | 34789 | 0 | exact | yes |
| E4_subperiod stale_window_share | primary/lr/pre_drift | 0.0155697 | 0.0155697 | 6.76542e-17 | share | yes |
| E4_subperiod events | primary/lr/drift | 21 | 21 | 0 | exact | yes |
| E4_subperiod detected_events | primary/lr/drift | 9 | 9 | 0 | exact | yes |
| E4_subperiod valid_test_windows | primary/lr/drift | 316221 | 316221 | 0 | exact | yes |
| E4_subperiod flag_rate | primary/lr/drift | 0.132885 | 0.132885 | 0 | share | yes |
| E4_subperiod episodes | primary/lr/drift | 4445 | 4445 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/lr/drift | 4136 | 4136 | 0 | exact | yes |
| E4_subperiod stale_window_share | primary/lr/drift | 0 | 0 | 0 | share | yes |
| threshold (q=0.99 of nominal validation ensemble score) | primary/dtree | 0.0804639 | 0.0804639 | 6.93889e-17 | share | yes |
| threshold == episodes npz threshold | primary/dtree | 0.0804639 | 0.0804639 | 0 | share | yes |
| ensemble mean_test == npz mean_test (max abs diff) | primary/dtree | 0 | 0 | 0 | share | yes |
| flags == mean_test > threshold (npz flags) | primary/dtree | True | True |  | exact | yes |
| episodes (ep_start/ep_end) == recomputed runs | primary/dtree | True | True |  | exact | yes |
| episode peaks (ep_peak/ep_peak_window) == recomputed | primary/dtree | True | True |  | exact | yes |
| flag_rate | primary/dtree | 0.0193071 | 0.0193071 | 3.81639e-17 | share | yes |
| nominal_flag_rate p | primary/dtree | 0 | 0 | 0 | share | yes |
| episodes | primary/dtree | 86 | 86 | 0 | exact | yes |
| fa_episodes | primary/dtree | 0 | 0 | 0 | exact | yes |
| ta_episodes | primary/dtree | 86 | 86 | 0 | exact | yes |
| other_labeled_episodes | primary/dtree | 0 | 0 | 0 | exact | yes |
| multi_event_episodes | primary/dtree | 3 | 3 | 0 | exact | yes |
| scoreable_events | primary/dtree | 91 | 91 | 0 | exact | yes |
| detected_events | primary/dtree | 20 | 20 | 0 | exact | yes |
| event_recall | primary/dtree | 0.21978 | 0.21978 | 8.32667e-17 | share | yes |
| chance_event_recall | primary/dtree | 0 | 0 | 0 | share | yes |
| window_auroc (optional) | primary/dtree | 0.586522 | 0.586522 | 0 | auroc_win | yes |
| window_ap (optional) | primary/dtree | 0.265475 | 0.265475 | 5.55112e-17 | auroc_win | yes |
| VOR all TPe | primary/dtree | 20 | 20 | 0 | exact | yes |
| VOR all FNe | primary/dtree | 71 | 71 | 0 | exact | yes |
| VOR all FPe | primary/dtree | 0 | 0 | 0 | exact | yes |
| VOR all FPt_s | primary/dtree | 2182.5 | 2182.5 | 0 | seconds | yes |
| VOR all Nt_s | primary/dtree | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR all Pre | primary/dtree | 0.999989 | 0.999989 | 0 | share | yes |
| VOR all Rece | primary/dtree | 0.21978 | 0.21978 | 8.32667e-17 | share | yes |
| VOR all F0.5e | primary/dtree | 0.584792 | 0.584792 | 0 | share | yes |
| VOR anomalies TPe | primary/dtree | 11 | 11 | 0 | exact | yes |
| VOR anomalies FNe | primary/dtree | 44 | 44 | 0 | exact | yes |
| VOR anomalies FPe | primary/dtree | 0 | 0 | 0 | exact | yes |
| VOR anomalies FPt_s | primary/dtree | 2182.5 | 2182.5 | 0 | seconds | yes |
| VOR anomalies Nt_s | primary/dtree | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR anomalies Pre | primary/dtree | 0.999989 | 0.999989 | 0 | share | yes |
| VOR anomalies Rece | primary/dtree | 0.2 | 0.2 | 0 | share | yes |
| VOR anomalies F0.5e | primary/dtree | 0.555553 | 0.555553 | 0 | share | yes |
| stale_flagged_window_share | primary/dtree | 0.563581 | 0.563581 | 0 | share | yes |
| stale_episode_share | primary/dtree | 0.0116279 | 0.0116279 | 8.67362e-17 | share | yes |
| stale_fa_episode_share | primary/dtree | nan | nan |  | share | yes |
| stale_detected_peak_share | primary/dtree | 0.1 | 0.1 | 0 | share | yes |
| attr_capped_by_rep | primary/dtree | [False, False, False] | [False, False, False] |  | exact | yes |
| E4_subperiod events | primary/dtree/pre_drift | 70 | 70 | 0 | exact | yes |
| E4_subperiod detected_events | primary/dtree/pre_drift | 16 | 16 | 0 | exact | yes |
| E4_subperiod valid_test_windows | primary/dtree/pre_drift | 1156608 | 1156608 | 0 | exact | yes |
| E4_subperiod flag_rate | primary/dtree/pre_drift | 0.0244655 | 0.0244655 | 3.46945e-17 | share | yes |
| E4_subperiod episodes | primary/dtree/pre_drift | 63 | 63 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/dtree/pre_drift | 0 | 0 | 0 | exact | yes |
| E4_subperiod stale_window_share | primary/dtree/pre_drift | 0.0155697 | 0.0155697 | 6.76542e-17 | share | yes |
| E4_subperiod events | primary/dtree/drift | 21 | 21 | 0 | exact | yes |
| E4_subperiod detected_events | primary/dtree/drift | 4 | 4 | 0 | exact | yes |
| E4_subperiod valid_test_windows | primary/dtree/drift | 316221 | 316221 | 0 | exact | yes |
| E4_subperiod flag_rate | primary/dtree/drift | 0.000439566 | 0.000439566 | 3.83265e-17 | share | yes |
| E4_subperiod episodes | primary/dtree/drift | 23 | 23 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/dtree/drift | 0 | 0 | 0 | exact | yes |
| E4_subperiod stale_window_share | primary/dtree/drift | 0 | 0 | 0 | share | yes |
| threshold (q=0.99 of nominal validation ensemble score) | primary/iforest | 0.440239 | 0.440239 | 5.55112e-17 | share | yes |
| threshold == episodes npz threshold | primary/iforest | 0.440239 | 0.440239 | 0 | share | yes |
| ensemble mean_test == npz mean_test (max abs diff) | primary/iforest | 0 | 0 | 0 | share | yes |
| flags == mean_test > threshold (npz flags) | primary/iforest | True | True |  | exact | yes |
| episodes (ep_start/ep_end) == recomputed runs | primary/iforest | True | True |  | exact | yes |
| episode peaks (ep_peak/ep_peak_window) == recomputed | primary/iforest | True | True |  | exact | yes |
| flag_rate | primary/iforest | 0.170946 | 0.170946 | 2.77556e-17 | share | yes |
| nominal_flag_rate p | primary/iforest | 0.144648 | 0.144648 | 5.55112e-17 | share | yes |
| episodes | primary/iforest | 95066 | 95066 | 0 | exact | yes |
| fa_episodes | primary/iforest | 84527 | 84527 | 0 | exact | yes |
| ta_episodes | primary/iforest | 10539 | 10539 | 0 | exact | yes |
| other_labeled_episodes | primary/iforest | 0 | 0 | 0 | exact | yes |
| multi_event_episodes | primary/iforest | 184 | 184 | 0 | exact | yes |
| scoreable_events | primary/iforest | 91 | 91 | 0 | exact | yes |
| detected_events | primary/iforest | 87 | 87 | 0 | exact | yes |
| event_recall | primary/iforest | 0.956044 | 0.956044 | 1.11022e-16 | share | yes |
| chance_event_recall | primary/iforest | 0.917603 | 0.917603 | 0 | share | yes |
| window_auroc (optional) | primary/iforest | 0.648018 | 0.648018 | 0 | auroc_win | yes |
| window_ap (optional) | primary/iforest | 0.317233 | 0.317233 | 5.55112e-17 | auroc_win | yes |
| VOR all TPe | primary/iforest | 87 | 87 | 0 | exact | yes |
| VOR all FNe | primary/iforest | 4 | 4 | 0 | exact | yes |
| VOR all FPe | primary/iforest | 84527 | 84527 | 0 | exact | yes |
| VOR all FPt_s | primary/iforest | 5.64564e+07 | 5.64564e+07 | 0 | seconds | yes |
| VOR all Nt_s | primary/iforest | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR all Pre | primary/iforest | 0.000732656 | 0.000732656 | 7.1991e-17 | share | yes |
| VOR all Rece | primary/iforest | 0.956044 | 0.956044 | 1.11022e-16 | share | yes |
| VOR all F0.5e | primary/iforest | 0.000915644 | 0.000915644 | 5.75711e-17 | share | yes |
| VOR anomalies TPe | primary/iforest | 52 | 52 | 0 | exact | yes |
| VOR anomalies FNe | primary/iforest | 3 | 3 | 0 | exact | yes |
| VOR anomalies FPe | primary/iforest | 84527 | 84527 | 0 | exact | yes |
| VOR anomalies FPt_s | primary/iforest | 5.64564e+07 | 5.64564e+07 | 0 | seconds | yes |
| VOR anomalies Nt_s | primary/iforest | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR anomalies Pre | primary/iforest | 0.00043809 | 0.00043809 | 9.40545e-17 | share | yes |
| VOR anomalies Rece | primary/iforest | 0.945455 | 0.945455 | 0 | share | yes |
| VOR anomalies F0.5e | primary/iforest | 0.00054755 | 0.00054755 | 9.83371e-17 | share | yes |
| stale_flagged_window_share | primary/iforest | 0.0693837 | 0.0693837 | 8.32667e-17 | share | yes |
| stale_episode_share | primary/iforest | 0.00252456 | 0.00252456 | 6.50521e-17 | share | yes |
| stale_fa_episode_share | primary/iforest | 0 | 0 | 0 | share | yes |
| stale_detected_peak_share | primary/iforest | 0.091954 | 0.091954 | 4.16334e-17 | share | yes |
| attr_capped_by_rep | primary/iforest | [True, True, True] | [True, True, True] |  | exact | yes |
| E4_subperiod events | primary/iforest/pre_drift | 70 | 70 | 0 | exact | yes |
| E4_subperiod detected_events | primary/iforest/pre_drift | 67 | 67 | 0 | exact | yes |
| E4_subperiod valid_test_windows | primary/iforest/pre_drift | 1156608 | 1156608 | 0 | exact | yes |
| E4_subperiod flag_rate | primary/iforest/pre_drift | 0.12811 | 0.12811 | 5.55112e-17 | share | yes |
| E4_subperiod episodes | primary/iforest/pre_drift | 67408 | 67408 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/iforest/pre_drift | 60056 | 60056 | 0 | exact | yes |
| E4_subperiod stale_window_share | primary/iforest/pre_drift | 0.0155697 | 0.0155697 | 6.76542e-17 | share | yes |
| E4_subperiod events | primary/iforest/drift | 21 | 21 | 0 | exact | yes |
| E4_subperiod detected_events | primary/iforest/drift | 20 | 20 | 0 | exact | yes |
| E4_subperiod valid_test_windows | primary/iforest/drift | 316221 | 316221 | 0 | exact | yes |
| E4_subperiod flag_rate | primary/iforest/drift | 0.327622 | 0.327622 | 0 | share | yes |
| E4_subperiod episodes | primary/iforest/drift | 27658 | 27658 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/iforest/drift | 24471 | 24471 | 0 | exact | yes |
| E4_subperiod stale_window_share | primary/iforest/drift | 0 | 0 | 0 | share | yes |
| threshold (q=0.99 of nominal validation ensemble score) | primary/hgb | 0.209452 | 0.209452 | 8.32667e-17 | share | yes |
| threshold == episodes npz threshold | primary/hgb | 0.209452 | 0.209452 | 0 | share | yes |
| ensemble mean_test == npz mean_test (max abs diff) | primary/hgb | 0 | 0 | 0 | share | yes |
| flags == mean_test > threshold (npz flags) | primary/hgb | True | True |  | exact | yes |
| episodes (ep_start/ep_end) == recomputed runs | primary/hgb | True | True |  | exact | yes |
| episode peaks (ep_peak/ep_peak_window) == recomputed | primary/hgb | True | True |  | exact | yes |
| flag_rate | primary/hgb | 0.164532 | 0.164532 | 2.77556e-17 | share | yes |
| nominal_flag_rate p | primary/hgb | 0.120571 | 0.120571 | 8.32667e-17 | share | yes |
| episodes | primary/hgb | 23582 | 23582 | 0 | exact | yes |
| fa_episodes | primary/hgb | 20710 | 20710 | 0 | exact | yes |
| ta_episodes | primary/hgb | 2872 | 2872 | 0 | exact | yes |
| other_labeled_episodes | primary/hgb | 0 | 0 | 0 | exact | yes |
| multi_event_episodes | primary/hgb | 33 | 33 | 0 | exact | yes |
| scoreable_events | primary/hgb | 91 | 91 | 0 | exact | yes |
| detected_events | primary/hgb | 56 | 56 | 0 | exact | yes |
| event_recall | primary/hgb | 0.615385 | 0.615385 | 0 | share | yes |
| chance_event_recall | primary/hgb | 0.901997 | 0.901997 | 0 | share | yes |
| window_auroc (optional) | primary/hgb | 0.776502 | 0.776502 | 0 | auroc_win | yes |
| window_ap (optional) | primary/hgb | 0.503397 | 0.503397 | 0 | auroc_win | yes |
| VOR all TPe | primary/hgb | 56 | 56 | 0 | exact | yes |
| VOR all FNe | primary/hgb | 35 | 35 | 0 | exact | yes |
| VOR all FPe | primary/hgb | 20710 | 20710 | 0 | exact | yes |
| VOR all FPt_s | primary/hgb | 3.05247e+07 | 3.05247e+07 | 0 | seconds | yes |
| VOR all Nt_s | primary/hgb | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR all Pre | primary/hgb | 0.00227762 | 0.00227762 | 4.81386e-17 | share | yes |
| VOR all Rece | primary/hgb | 0.615385 | 0.615385 | 0 | share | yes |
| VOR all F0.5e | primary/hgb | 0.00284439 | 0.00284439 | 5.11743e-17 | share | yes |
| VOR anomalies TPe | primary/hgb | 29 | 29 | 0 | exact | yes |
| VOR anomalies FNe | primary/hgb | 26 | 26 | 0 | exact | yes |
| VOR anomalies FPe | primary/hgb | 20710 | 20710 | 0 | exact | yes |
| VOR anomalies FPt_s | primary/hgb | 3.05247e+07 | 3.05247e+07 | 0 | seconds | yes |
| VOR anomalies Nt_s | primary/hgb | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR anomalies Pre | primary/hgb | 0.00118102 | 0.00118102 | 2.97071e-17 | share | yes |
| VOR anomalies Rece | primary/hgb | 0.527273 | 0.527273 | 0 | share | yes |
| VOR anomalies F0.5e | primary/hgb | 0.00147544 | 0.00147544 | 1.19262e-17 | share | yes |
| stale_flagged_window_share | primary/hgb | 0.0731037 | 0.0731037 | 2.77556e-17 | share | yes |
| stale_episode_share | primary/hgb | 0.000466457 | 0.000466457 | 3.41524e-18 | share | yes |
| stale_fa_episode_share | primary/hgb | 0 | 0 | 0 | share | yes |
| stale_detected_peak_share | primary/hgb | 0.0892857 | 0.0892857 | 8.32667e-17 | share | yes |
| attr_capped_by_rep | primary/hgb | [True, True, True] | [True, True, True] |  | exact | yes |
| E4_subperiod events | primary/hgb/pre_drift | 70 | 70 | 0 | exact | yes |
| E4_subperiod detected_events | primary/hgb/pre_drift | 44 | 44 | 0 | exact | yes |
| E4_subperiod valid_test_windows | primary/hgb/pre_drift | 1156608 | 1156608 | 0 | exact | yes |
| E4_subperiod flag_rate | primary/hgb/pre_drift | 0.198008 | 0.198008 | 0 | share | yes |
| E4_subperiod episodes | primary/hgb/pre_drift | 17433 | 17433 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/hgb/pre_drift | 16099 | 16099 | 0 | exact | yes |
| E4_subperiod stale_window_share | primary/hgb/pre_drift | 0.0155697 | 0.0155697 | 6.76542e-17 | share | yes |
| E4_subperiod events | primary/hgb/drift | 21 | 21 | 0 | exact | yes |
| E4_subperiod detected_events | primary/hgb/drift | 12 | 12 | 0 | exact | yes |
| E4_subperiod valid_test_windows | primary/hgb/drift | 316221 | 316221 | 0 | exact | yes |
| E4_subperiod flag_rate | primary/hgb/drift | 0.0420877 | 0.0420877 | 2.08167e-17 | share | yes |
| E4_subperiod episodes | primary/hgb/drift | 6149 | 6149 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/hgb/drift | 4611 | 4611 | 0 | exact | yes |
| E4_subperiod stale_window_share | primary/hgb/drift | 0 | 0 | 0 | share | yes |
| threshold (q=0.99 of nominal validation ensemble score) | primary/pca | 1.87344 | 1.87344 | 0 | share | yes |
| threshold == episodes npz threshold | primary/pca | 1.87344 | 1.87344 | 0 | share | yes |
| ensemble mean_test == npz mean_test (max abs diff) | primary/pca | 0 | 0 | 0 | share | yes |
| flags == mean_test > threshold (npz flags) | primary/pca | True | True |  | exact | yes |
| episodes (ep_start/ep_end) == recomputed runs | primary/pca | True | True |  | exact | yes |
| episode peaks (ep_peak/ep_peak_window) == recomputed | primary/pca | True | True |  | exact | yes |
| flag_rate | primary/pca | 0.115616 | 0.115616 | 8.32667e-17 | share | yes |
| nominal_flag_rate p | primary/pca | 0.0902703 | 0.0902703 | 8.32667e-17 | share | yes |
| episodes | primary/pca | 30169 | 30169 | 0 | exact | yes |
| fa_episodes | primary/pca | 27515 | 27515 | 0 | exact | yes |
| ta_episodes | primary/pca | 2654 | 2654 | 0 | exact | yes |
| other_labeled_episodes | primary/pca | 0 | 0 | 0 | exact | yes |
| multi_event_episodes | primary/pca | 22 | 22 | 0 | exact | yes |
| scoreable_events | primary/pca | 91 | 91 | 0 | exact | yes |
| detected_events | primary/pca | 82 | 82 | 0 | exact | yes |
| event_recall | primary/pca | 0.901099 | 0.901099 | 1.11022e-16 | share | yes |
| chance_event_recall | primary/pca | 0.87659 | 0.87659 | 0 | share | yes |
| window_auroc (optional) | primary/pca | 0.618572 | 0.618572 | 0 | auroc_win | yes |
| window_ap (optional) | primary/pca | 0.336933 | 0.336933 | 0 | auroc_win | yes |
| VOR all TPe | primary/pca | 82 | 82 | 0 | exact | yes |
| VOR all FNe | primary/pca | 9 | 9 | 0 | exact | yes |
| VOR all FPe | primary/pca | 27515 | 27515 | 0 | exact | yes |
| VOR all FPt_s | primary/pca | 2.78362e+07 | 2.78362e+07 | 0 | seconds | yes |
| VOR all Nt_s | primary/pca | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR all Pre | primary/pca | 0.00255023 | 0.00255023 | 3.07913e-17 | share | yes |
| VOR all Rece | primary/pca | 0.901099 | 0.901099 | 1.11022e-16 | share | yes |
| VOR all F0.5e | primary/pca | 0.00318553 | 0.00318553 | 6.46184e-17 | share | yes |
| VOR anomalies TPe | primary/pca | 50 | 50 | 0 | exact | yes |
| VOR anomalies FNe | primary/pca | 5 | 5 | 0 | exact | yes |
| VOR anomalies FPe | primary/pca | 27515 | 27515 | 0 | exact | yes |
| VOR anomalies FPt_s | primary/pca | 2.78362e+07 | 2.78362e+07 | 0 | seconds | yes |
| VOR anomalies Nt_s | primary/pca | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR anomalies Pre | primary/pca | 0.00155682 | 0.00155682 | 8.13152e-17 | share | yes |
| VOR anomalies Rece | primary/pca | 0.909091 | 0.909091 | 1.11022e-16 | share | yes |
| VOR anomalies F0.5e | primary/pca | 0.0019452 | 0.0019452 | 5.87638e-17 | share | yes |
| stale_flagged_window_share | primary/pca | 0.099182 | 0.099182 | 0 | share | yes |
| stale_episode_share | primary/pca | 0.00679505 | 0.00679505 | 4.59702e-17 | share | yes |
| stale_fa_episode_share | primary/pca | 0 | 0 | 0 | share | yes |
| stale_detected_peak_share | primary/pca | 0.109756 | 0.109756 | 1.38778e-17 | share | yes |
| attr_capped_by_rep | primary/pca | [True, True, True] | [True, True, True] |  | exact | yes |
| E4_subperiod events | primary/pca/pre_drift | 70 | 70 | 0 | exact | yes |
| E4_subperiod detected_events | primary/pca/pre_drift | 62 | 62 | 0 | exact | yes |
| E4_subperiod valid_test_windows | primary/pca/pre_drift | 1156608 | 1156608 | 0 | exact | yes |
| E4_subperiod flag_rate | primary/pca/pre_drift | 0.037846 | 0.037846 | 7.63278e-17 | share | yes |
| E4_subperiod episodes | primary/pca/pre_drift | 16498 | 16498 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/pca/pre_drift | 14410 | 14410 | 0 | exact | yes |
| E4_subperiod stale_window_share | primary/pca/pre_drift | 0.0155697 | 0.0155697 | 6.76542e-17 | share | yes |
| E4_subperiod events | primary/pca/drift | 21 | 21 | 0 | exact | yes |
| E4_subperiod detected_events | primary/pca/drift | 20 | 20 | 0 | exact | yes |
| E4_subperiod valid_test_windows | primary/pca/drift | 316221 | 316221 | 0 | exact | yes |
| E4_subperiod flag_rate | primary/pca/drift | 0.400068 | 0.400068 | 5.55112e-17 | share | yes |
| E4_subperiod episodes | primary/pca/drift | 13671 | 13671 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/pca/drift | 13105 | 13105 | 0 | exact | yes |
| E4_subperiod stale_window_share | primary/pca/drift | 0 | 0 | 0 | share | yes |
| threshold (q=0.99 of nominal validation ensemble score) | primary/ae | 1.76991 | 1.76991 | 0 | share | yes |
| threshold == episodes npz threshold | primary/ae | 1.76991 | 1.76991 | 0 | share | yes |
| ensemble mean_test == npz mean_test (max abs diff) | primary/ae | 0 | 0 | 0 | share | yes |
| flags == mean_test > threshold (npz flags) | primary/ae | True | True |  | exact | yes |
| episodes (ep_start/ep_end) == recomputed runs | primary/ae | True | True |  | exact | yes |
| episode peaks (ep_peak/ep_peak_window) == recomputed | primary/ae | True | True |  | exact | yes |
| flag_rate | primary/ae | 0.124405 | 0.124405 | 0 | share | yes |
| nominal_flag_rate p | primary/ae | 0.0990644 | 0.0990644 | 1.38778e-17 | share | yes |
| episodes | primary/ae | 38221 | 38221 | 0 | exact | yes |
| fa_episodes | primary/ae | 34916 | 34916 | 0 | exact | yes |
| ta_episodes | primary/ae | 3305 | 3305 | 0 | exact | yes |
| other_labeled_episodes | primary/ae | 0 | 0 | 0 | exact | yes |
| multi_event_episodes | primary/ae | 32 | 32 | 0 | exact | yes |
| scoreable_events | primary/ae | 91 | 91 | 0 | exact | yes |
| detected_events | primary/ae | 84 | 84 | 0 | exact | yes |
| event_recall | primary/ae | 0.923077 | 0.923077 | 1.11022e-16 | share | yes |
| chance_event_recall | primary/ae | 0.884794 | 0.884794 | 0 | share | yes |
| window_auroc (optional) | primary/ae | 0.619956 | 0.619956 | 0 | auroc_win | yes |
| window_ap (optional) | primary/ae | 0.344692 | 0.344692 | 5.55112e-17 | auroc_win | yes |
| VOR all TPe | primary/ae | 84 | 84 | 0 | exact | yes |
| VOR all FNe | primary/ae | 7 | 7 | 0 | exact | yes |
| VOR all FPe | primary/ae | 34916 | 34916 | 0 | exact | yes |
| VOR all FPt_s | primary/ae | 3.21142e+07 | 3.21142e+07 | 0 | seconds | yes |
| VOR all Nt_s | primary/ae | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR all Pre | primary/ae | 0.00200759 | 0.00200759 | 2.68882e-17 | share | yes |
| VOR all Rece | primary/ae | 0.923077 | 0.923077 | 1.11022e-16 | share | yes |
| VOR all F0.5e | primary/ae | 0.00250813 | 0.00250813 | 4.77049e-17 | share | yes |
| VOR anomalies TPe | primary/ae | 51 | 51 | 0 | exact | yes |
| VOR anomalies FNe | primary/ae | 4 | 4 | 0 | exact | yes |
| VOR anomalies FPe | primary/ae | 34916 | 34916 | 0 | exact | yes |
| VOR anomalies FPt_s | primary/ae | 3.21142e+07 | 3.21142e+07 | 0 | seconds | yes |
| VOR anomalies Nt_s | primary/ae | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR anomalies Pre | primary/ae | 0.00122005 | 0.00122005 | 7.22079e-17 | share | yes |
| VOR anomalies Rece | primary/ae | 0.927273 | 0.927273 | 0 | share | yes |
| VOR anomalies F0.5e | primary/ae | 0.00152456 | 0.00152456 | 8.99888e-17 | share | yes |
| stale_flagged_window_share | primary/ae | 0.0929443 | 0.0929443 | 8.32667e-17 | share | yes |
| stale_episode_share | primary/ae | 0.00570367 | 0.00570367 | 3.81639e-17 | share | yes |
| stale_fa_episode_share | primary/ae | 0 | 0 | 0 | share | yes |
| stale_detected_peak_share | primary/ae | 0.107143 | 0.107143 | 4.16334e-17 | share | yes |
| attr_capped_by_rep | primary/ae | [True, True, True] | [True, True, True] |  | exact | yes |
| E4_subperiod events | primary/ae/pre_drift | 70 | 70 | 0 | exact | yes |
| E4_subperiod detected_events | primary/ae/pre_drift | 64 | 64 | 0 | exact | yes |
| E4_subperiod valid_test_windows | primary/ae/pre_drift | 1156608 | 1156608 | 0 | exact | yes |
| E4_subperiod flag_rate | primary/ae/pre_drift | 0.0439189 | 0.0439189 | 2.08167e-17 | share | yes |
| E4_subperiod episodes | primary/ae/pre_drift | 21396 | 21396 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/ae/pre_drift | 18734 | 18734 | 0 | exact | yes |
| E4_subperiod stale_window_share | primary/ae/pre_drift | 0.0155697 | 0.0155697 | 6.76542e-17 | share | yes |
| E4_subperiod events | primary/ae/drift | 21 | 21 | 0 | exact | yes |
| E4_subperiod detected_events | primary/ae/drift | 20 | 20 | 0 | exact | yes |
| E4_subperiod valid_test_windows | primary/ae/drift | 316221 | 316221 | 0 | exact | yes |
| E4_subperiod flag_rate | primary/ae/drift | 0.418793 | 0.418793 | 5.55112e-17 | share | yes |
| E4_subperiod episodes | primary/ae/drift | 16825 | 16825 | 0 | exact | yes |
| E4_subperiod fa_episodes | primary/ae/drift | 16182 | 16182 | 0 | exact | yes |
| E4_subperiod stale_window_share | primary/ae/drift | 0 | 0 | 0 | share | yes |
| mass_native == per-replicate normalize, mean, renormalize (max abs diff) | primary/lr | 0 | 0 | 0 | share | yes |
| mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff) | primary/lr | 0 | 0 | 0 | share | yes |
| event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff) | primary/lr | 0 | 0 | 0 | share | yes |
| mass_native == per-replicate normalize, mean, renormalize (max abs diff) | primary/dtree | 0 | 0 | 0 | share | yes |
| mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff) | primary/dtree | 0 | 0 | 0 | share | yes |
| event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff) | primary/dtree | 0 | 0 | 0 | share | yes |
| mass_native == per-replicate normalize, mean, renormalize (max abs diff) | primary/iforest | 0 | 0 | 0 | share | yes |
| mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff) | primary/iforest | 0 | 0 | 0 | share | yes |
| event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff) | primary/iforest | 0 | 0 | 0 | share | yes |
| mass_native == per-replicate normalize, mean, renormalize (max abs diff) | primary/hgb | 0 | 0 | 0 | share | yes |
| mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff) | primary/hgb | 0 | 0 | 0 | share | yes |
| event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff) | primary/hgb | 0 | 0 | 0 | share | yes |
| mass_native == per-replicate normalize, mean, renormalize (max abs diff) | primary/pca | 0 | 0 | 0 | share | yes |
| mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff) | primary/pca | 0 | 0 | 0 | share | yes |
| event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff) | primary/pca | 0 | 0 | 0 | share | yes |
| mass_native == per-replicate normalize, mean, renormalize (max abs diff) | primary/ae | 0 | 0 | 0 | share | yes |
| mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff) | primary/ae | 0 | 0 | 0 | share | yes |
| event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff) | primary/ae | 0 | 0 | 0 | share | yes |
| threshold (q=0.99 of nominal validation ensemble score) | light/lr | 0.155075 | 0.155075 | 5.55112e-17 | share | yes |
| threshold == episodes npz threshold | light/lr | 0.155075 | 0.155075 | 0 | share | yes |
| ensemble mean_test == npz mean_test (max abs diff) | light/lr | 0 | 0 | 0 | share | yes |
| flags == mean_test > threshold (npz flags) | light/lr | True | True |  | exact | yes |
| episodes (ep_start/ep_end) == recomputed runs | light/lr | True | True |  | exact | yes |
| episode peaks (ep_peak/ep_peak_window) == recomputed | light/lr | True | True |  | exact | yes |
| flag_rate | light/lr | 0.205609 | 0.205609 | 5.55112e-17 | share | yes |
| nominal_flag_rate p | light/lr | 0.188785 | 0.188785 | 5.55112e-17 | share | yes |
| episodes | light/lr | 112878 | 112878 | 0 | exact | yes |
| fa_episodes | light/lr | 98461 | 98461 | 0 | exact | yes |
| ta_episodes | light/lr | 13098 | 13098 | 0 | exact | yes |
| other_labeled_episodes | light/lr | 1319 | 1319 | 0 | exact | yes |
| multi_event_episodes | light/lr | 69 | 69 | 0 | exact | yes |
| scoreable_events | light/lr | 65 | 65 | 0 | exact | yes |
| detected_events | light/lr | 65 | 65 | 0 | exact | yes |
| event_recall | light/lr | 1 | 1 | 0 | share | yes |
| chance_event_recall | light/lr | 0.915004 | 0.915004 | 0 | share | yes |
| window_auroc (optional) | light/lr | 0.619408 | 0.619408 | 0 | auroc_win | yes |
| window_ap (optional) | light/lr | 0.250284 | 0.250284 | 0 | auroc_win | yes |
| VOR all TPe | light/lr | 65 | 65 | 0 | exact | yes |
| VOR all FNe | light/lr | 0 | 0 | 0 | exact | yes |
| VOR all FPe | light/lr | 98461 | 98461 | 0 | exact | yes |
| VOR all FPt_s | light/lr | 7.28882e+07 | 7.28882e+07 | 0 | seconds | yes |
| VOR all Nt_s | light/lr | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR all Pre | light/lr | 0.000414902 | 0.000414902 | 5.56738e-17 | share | yes |
| VOR all Rece | light/lr | 1 | 1 | 0 | share | yes |
| VOR all F0.5e | light/lr | 0.000518574 | 0.000518574 | 1.53957e-17 | share | yes |
| VOR anomalies TPe | light/lr | 29 | 29 | 0 | exact | yes |
| VOR anomalies FNe | light/lr | 0 | 0 | 0 | exact | yes |
| VOR anomalies FPe | light/lr | 98461 | 98461 | 0 | exact | yes |
| VOR anomalies FPt_s | light/lr | 7.28882e+07 | 7.28882e+07 | 0 | seconds | yes |
| VOR anomalies Nt_s | light/lr | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR anomalies Pre | light/lr | 0.000185178 | 0.000185178 | 5.23399e-17 | share | yes |
| VOR anomalies Rece | light/lr | 1 | 1 | 0 | share | yes |
| VOR anomalies F0.5e | light/lr | 0.000231462 | 0.000231462 | 6.14472e-17 | share | yes |
| stale_flagged_window_share | light/lr | 0 | 0 | 0 | share | yes |
| stale_episode_share | light/lr | 0 | 0 | 0 | share | yes |
| stale_fa_episode_share | light/lr | 0 | 0 | 0 | share | yes |
| stale_detected_peak_share | light/lr | 0 | 0 | 0 | share | yes |
| attr_capped_by_rep | light/lr | [True, True, True] | [True, True, True] |  | exact | yes |
| E4_subperiod events | light/lr/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod detected_events | light/lr/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod valid_test_windows | light/lr/pre_drift | 1156608 | 1156608 | 0 | exact | yes |
| E4_subperiod flag_rate | light/lr/pre_drift | 0.177383 | 0.177383 | 5.55112e-17 | share | yes |
| E4_subperiod episodes | light/lr/pre_drift | 79266 | 79266 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/lr/pre_drift | 69032 | 69032 | 0 | exact | yes |
| E4_subperiod stale_window_share | light/lr/pre_drift | 0 | 0 | 0 | share | yes |
| E4_subperiod events | light/lr/drift | 14 | 14 | 0 | exact | yes |
| E4_subperiod detected_events | light/lr/drift | 14 | 14 | 0 | exact | yes |
| E4_subperiod valid_test_windows | light/lr/drift | 316221 | 316221 | 0 | exact | yes |
| E4_subperiod flag_rate | light/lr/drift | 0.308847 | 0.308847 | 0 | share | yes |
| E4_subperiod episodes | light/lr/drift | 33612 | 33612 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/lr/drift | 29429 | 29429 | 0 | exact | yes |
| E4_subperiod stale_window_share | light/lr/drift | 0 | 0 | 0 | share | yes |
| threshold (q=0.99 of nominal validation ensemble score) | light/dtree | 0.0904284 | 0.0904284 | 6.93889e-17 | share | yes |
| threshold == episodes npz threshold | light/dtree | 0.0904284 | 0.0904284 | 0 | share | yes |
| ensemble mean_test == npz mean_test (max abs diff) | light/dtree | 0 | 0 | 0 | share | yes |
| flags == mean_test > threshold (npz flags) | light/dtree | True | True |  | exact | yes |
| episodes (ep_start/ep_end) == recomputed runs | light/dtree | True | True |  | exact | yes |
| episode peaks (ep_peak/ep_peak_window) == recomputed | light/dtree | True | True |  | exact | yes |
| flag_rate | light/dtree | 0.380777 | 0.380777 | 0 | share | yes |
| nominal_flag_rate p | light/dtree | 0.36753 | 0.36753 | 5.55112e-17 | share | yes |
| episodes | light/dtree | 78787 | 78787 | 0 | exact | yes |
| fa_episodes | light/dtree | 71318 | 71318 | 0 | exact | yes |
| ta_episodes | light/dtree | 6537 | 6537 | 0 | exact | yes |
| other_labeled_episodes | light/dtree | 932 | 932 | 0 | exact | yes |
| multi_event_episodes | light/dtree | 47 | 47 | 0 | exact | yes |
| scoreable_events | light/dtree | 65 | 65 | 0 | exact | yes |
| detected_events | light/dtree | 54 | 54 | 0 | exact | yes |
| event_recall | light/dtree | 0.830769 | 0.830769 | 0 | share | yes |
| chance_event_recall | light/dtree | 0.974053 | 0.974053 | 1.11022e-16 | share | yes |
| window_auroc (optional) | light/dtree | 0.575834 | 0.575834 | 1.11022e-16 | auroc_win | yes |
| window_ap (optional) | light/dtree | 0.126038 | 0.126038 | 2.77556e-17 | auroc_win | yes |
| VOR all TPe | light/dtree | 54 | 54 | 0 | exact | yes |
| VOR all FNe | light/dtree | 11 | 11 | 0 | exact | yes |
| VOR all FPe | light/dtree | 71318 | 71318 | 0 | exact | yes |
| VOR all FPt_s | light/dtree | 9.35902e+07 | 9.35902e+07 | 0 | seconds | yes |
| VOR all Nt_s | light/dtree | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR all Pre | light/dtree | 0.000396081 | 0.000396081 | 1.17094e-17 | share | yes |
| VOR all Rece | light/dtree | 0.830769 | 0.830769 | 0 | share | yes |
| VOR all F0.5e | light/dtree | 0.000495043 | 0.000495043 | 5.49691e-17 | share | yes |
| VOR anomalies TPe | light/dtree | 24 | 24 | 0 | exact | yes |
| VOR anomalies FNe | light/dtree | 5 | 5 | 0 | exact | yes |
| VOR anomalies FPe | light/dtree | 71318 | 71318 | 0 | exact | yes |
| VOR anomalies FPt_s | light/dtree | 9.35902e+07 | 9.35902e+07 | 0 | seconds | yes |
| VOR anomalies Nt_s | light/dtree | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR anomalies Pre | light/dtree | 0.00017611 | 0.00017611 | 9.82829e-17 | share | yes |
| VOR anomalies Rece | light/dtree | 0.827586 | 0.827586 | 0 | share | yes |
| VOR anomalies F0.5e | light/dtree | 0.000220126 | 0.000220126 | 9.61687e-17 | share | yes |
| stale_flagged_window_share | light/dtree | 0 | 0 | 0 | share | yes |
| stale_episode_share | light/dtree | 0 | 0 | 0 | share | yes |
| stale_fa_episode_share | light/dtree | 0 | 0 | 0 | share | yes |
| stale_detected_peak_share | light/dtree | 0 | 0 | 0 | share | yes |
| attr_capped_by_rep | light/dtree | [True, True, True] | [True, True, True] |  | exact | yes |
| E4_subperiod events | light/dtree/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod detected_events | light/dtree/pre_drift | 42 | 42 | 0 | exact | yes |
| E4_subperiod valid_test_windows | light/dtree/pre_drift | 1156608 | 1156608 | 0 | exact | yes |
| E4_subperiod flag_rate | light/dtree/pre_drift | 0.420545 | 0.420545 | 5.55112e-17 | share | yes |
| E4_subperiod episodes | light/dtree/pre_drift | 63262 | 63262 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/dtree/pre_drift | 56894 | 56894 | 0 | exact | yes |
| E4_subperiod stale_window_share | light/dtree/pre_drift | 0 | 0 | 0 | share | yes |
| E4_subperiod events | light/dtree/drift | 14 | 14 | 0 | exact | yes |
| E4_subperiod detected_events | light/dtree/drift | 12 | 12 | 0 | exact | yes |
| E4_subperiod valid_test_windows | light/dtree/drift | 316221 | 316221 | 0 | exact | yes |
| E4_subperiod flag_rate | light/dtree/drift | 0.23532 | 0.23532 | 5.55112e-17 | share | yes |
| E4_subperiod episodes | light/dtree/drift | 15525 | 15525 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/dtree/drift | 14424 | 14424 | 0 | exact | yes |
| E4_subperiod stale_window_share | light/dtree/drift | 0 | 0 | 0 | share | yes |
| threshold (q=0.99 of nominal validation ensemble score) | light/iforest | 0.522987 | 0.522987 | 0 | share | yes |
| threshold == episodes npz threshold | light/iforest | 0.522987 | 0.522987 | 0 | share | yes |
| ensemble mean_test == npz mean_test (max abs diff) | light/iforest | 0 | 0 | 0 | share | yes |
| flags == mean_test > threshold (npz flags) | light/iforest | True | True |  | exact | yes |
| episodes (ep_start/ep_end) == recomputed runs | light/iforest | True | True |  | exact | yes |
| episode peaks (ep_peak/ep_peak_window) == recomputed | light/iforest | True | True |  | exact | yes |
| flag_rate | light/iforest | 0.0657218 | 0.0657218 | 0 | share | yes |
| nominal_flag_rate p | light/iforest | 0.0486285 | 0.0486285 | 2.08167e-17 | share | yes |
| episodes | light/iforest | 57802 | 57802 | 0 | exact | yes |
| fa_episodes | light/iforest | 49929 | 49929 | 0 | exact | yes |
| ta_episodes | light/iforest | 7090 | 7090 | 0 | exact | yes |
| other_labeled_episodes | light/iforest | 783 | 783 | 0 | exact | yes |
| multi_event_episodes | light/iforest | 42 | 42 | 0 | exact | yes |
| scoreable_events | light/iforest | 65 | 65 | 0 | exact | yes |
| detected_events | light/iforest | 61 | 61 | 0 | exact | yes |
| event_recall | light/iforest | 0.938462 | 0.938462 | 1.11022e-16 | share | yes |
| chance_event_recall | light/iforest | 0.755828 | 0.755828 | 0 | share | yes |
| window_auroc (optional) | light/iforest | 0.634763 | 0.634763 | 0 | auroc_win | yes |
| window_ap (optional) | light/iforest | 0.298536 | 0.298536 | 5.55112e-17 | auroc_win | yes |
| VOR all TPe | light/iforest | 61 | 61 | 0 | exact | yes |
| VOR all FNe | light/iforest | 4 | 4 | 0 | exact | yes |
| VOR all FPe | light/iforest | 49929 | 49929 | 0 | exact | yes |
| VOR all FPt_s | light/iforest | 2.89609e+07 | 2.89609e+07 | 0 | seconds | yes |
| VOR all Nt_s | light/iforest | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR all Pre | light/iforest | 0.00104032 | 0.00104032 | 8.10983e-17 | share | yes |
| VOR all Rece | light/iforest | 0.938462 | 0.938462 | 1.11022e-16 | share | yes |
| VOR all F0.5e | light/iforest | 0.00130004 | 0.00130004 | 7.48099e-17 | share | yes |
| VOR anomalies TPe | light/iforest | 26 | 26 | 0 | exact | yes |
| VOR anomalies FNe | light/iforest | 3 | 3 | 0 | exact | yes |
| VOR anomalies FPe | light/iforest | 49929 | 49929 | 0 | exact | yes |
| VOR anomalies FPt_s | light/iforest | 2.89609e+07 | 2.89609e+07 | 0 | seconds | yes |
| VOR anomalies Nt_s | light/iforest | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR anomalies Pre | light/iforest | 0.000443726 | 0.000443726 | 1.73472e-17 | share | yes |
| VOR anomalies Rece | light/iforest | 0.896552 | 0.896552 | 0 | share | yes |
| VOR anomalies F0.5e | light/iforest | 0.000554589 | 0.000554589 | 5.29091e-17 | share | yes |
| stale_flagged_window_share | light/iforest | 0 | 0 | 0 | share | yes |
| stale_episode_share | light/iforest | 0 | 0 | 0 | share | yes |
| stale_fa_episode_share | light/iforest | 0 | 0 | 0 | share | yes |
| stale_detected_peak_share | light/iforest | 0 | 0 | 0 | share | yes |
| attr_capped_by_rep | light/iforest | [True, True, True] | [True, True, True] |  | exact | yes |
| E4_subperiod events | light/iforest/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod detected_events | light/iforest/pre_drift | 49 | 49 | 0 | exact | yes |
| E4_subperiod valid_test_windows | light/iforest/pre_drift | 1156608 | 1156608 | 0 | exact | yes |
| E4_subperiod flag_rate | light/iforest/pre_drift | 0.0743839 | 0.0743839 | 1.38778e-17 | share | yes |
| E4_subperiod episodes | light/iforest/pre_drift | 49307 | 49307 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/iforest/pre_drift | 42737 | 42737 | 0 | exact | yes |
| E4_subperiod stale_window_share | light/iforest/pre_drift | 0 | 0 | 0 | share | yes |
| E4_subperiod events | light/iforest/drift | 14 | 14 | 0 | exact | yes |
| E4_subperiod detected_events | light/iforest/drift | 12 | 12 | 0 | exact | yes |
| E4_subperiod valid_test_windows | light/iforest/drift | 316221 | 316221 | 0 | exact | yes |
| E4_subperiod flag_rate | light/iforest/drift | 0.0340395 | 0.0340395 | 0 | share | yes |
| E4_subperiod episodes | light/iforest/drift | 8495 | 8495 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/iforest/drift | 7192 | 7192 | 0 | exact | yes |
| E4_subperiod stale_window_share | light/iforest/drift | 0 | 0 | 0 | share | yes |
| threshold (q=0.99 of nominal validation ensemble score) | light/hgb | 0.161791 | 0.161791 | 8.32667e-17 | share | yes |
| threshold == episodes npz threshold | light/hgb | 0.161791 | 0.161791 | 0 | share | yes |
| ensemble mean_test == npz mean_test (max abs diff) | light/hgb | 0 | 0 | 0 | share | yes |
| flags == mean_test > threshold (npz flags) | light/hgb | True | True |  | exact | yes |
| episodes (ep_start/ep_end) == recomputed runs | light/hgb | True | True |  | exact | yes |
| episode peaks (ep_peak/ep_peak_window) == recomputed | light/hgb | True | True |  | exact | yes |
| flag_rate | light/hgb | 0.554252 | 0.554252 | 0 | share | yes |
| nominal_flag_rate p | light/hgb | 0.545072 | 0.545072 | 0 | share | yes |
| episodes | light/hgb | 47257 | 47257 | 0 | exact | yes |
| fa_episodes | light/hgb | 41885 | 41885 | 0 | exact | yes |
| ta_episodes | light/hgb | 5012 | 5012 | 0 | exact | yes |
| other_labeled_episodes | light/hgb | 360 | 360 | 0 | exact | yes |
| multi_event_episodes | light/hgb | 27 | 27 | 0 | exact | yes |
| scoreable_events | light/hgb | 65 | 65 | 0 | exact | yes |
| detected_events | light/hgb | 63 | 63 | 0 | exact | yes |
| event_recall | light/hgb | 0.969231 | 0.969231 | 0 | share | yes |
| chance_event_recall | light/hgb | 0.993141 | 0.993141 | 0 | share | yes |
| window_auroc (optional) | light/hgb | 0.601757 | 0.601757 | 0 | auroc_win | yes |
| window_ap (optional) | light/hgb | 0.278098 | 0.278098 | 0 | auroc_win | yes |
| VOR all TPe | light/hgb | 63 | 63 | 0 | exact | yes |
| VOR all FNe | light/hgb | 2 | 2 | 0 | exact | yes |
| VOR all FPe | light/hgb | 41885 | 41885 | 0 | exact | yes |
| VOR all FPt_s | light/hgb | 1.20337e+08 | 1.20337e+08 | 0 | seconds | yes |
| VOR all Nt_s | light/hgb | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR all Pre | light/hgb | 0.000581712 | 0.000581712 | 6.83047e-17 | share | yes |
| VOR all Rece | light/hgb | 0.969231 | 0.969231 | 0 | share | yes |
| VOR all F0.5e | light/hgb | 0.000727031 | 0.000727031 | 7.37257e-18 | share | yes |
| VOR anomalies TPe | light/hgb | 27 | 27 | 0 | exact | yes |
| VOR anomalies FNe | light/hgb | 2 | 2 | 0 | exact | yes |
| VOR anomalies FPe | light/hgb | 41885 | 41885 | 0 | exact | yes |
| VOR anomalies FPt_s | light/hgb | 1.20337e+08 | 1.20337e+08 | 0 | seconds | yes |
| VOR anomalies Nt_s | light/hgb | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR anomalies Pre | light/hgb | 0.000249519 | 0.000249519 | 4.55907e-17 | share | yes |
| VOR anomalies Rece | light/hgb | 0.931034 | 0.931034 | 1.11022e-16 | share | yes |
| VOR anomalies F0.5e | light/hgb | 0.000311878 | 0.000311878 | 3.10082e-17 | share | yes |
| stale_flagged_window_share | light/hgb | 0 | 0 | 0 | share | yes |
| stale_episode_share | light/hgb | 0 | 0 | 0 | share | yes |
| stale_fa_episode_share | light/hgb | 0 | 0 | 0 | share | yes |
| stale_detected_peak_share | light/hgb | 0 | 0 | 0 | share | yes |
| attr_capped_by_rep | light/hgb | [True, True, True] | [True, True, True] |  | exact | yes |
| E4_subperiod events | light/hgb/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod detected_events | light/hgb/pre_drift | 49 | 49 | 0 | exact | yes |
| E4_subperiod valid_test_windows | light/hgb/pre_drift | 1156608 | 1156608 | 0 | exact | yes |
| E4_subperiod flag_rate | light/hgb/pre_drift | 0.587147 | 0.587147 | 0 | share | yes |
| E4_subperiod episodes | light/hgb/pre_drift | 29193 | 29193 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/hgb/pre_drift | 26706 | 26706 | 0 | exact | yes |
| E4_subperiod stale_window_share | light/hgb/pre_drift | 0 | 0 | 0 | share | yes |
| E4_subperiod events | light/hgb/drift | 14 | 14 | 0 | exact | yes |
| E4_subperiod detected_events | light/hgb/drift | 14 | 14 | 0 | exact | yes |
| E4_subperiod valid_test_windows | light/hgb/drift | 316221 | 316221 | 0 | exact | yes |
| E4_subperiod flag_rate | light/hgb/drift | 0.433937 | 0.433937 | 0 | share | yes |
| E4_subperiod episodes | light/hgb/drift | 18064 | 18064 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/hgb/drift | 15179 | 15179 | 0 | exact | yes |
| E4_subperiod stale_window_share | light/hgb/drift | 0 | 0 | 0 | share | yes |
| threshold (q=0.99 of nominal validation ensemble score) | light/pca | 0.132048 | 0.132048 | 2.77556e-17 | share | yes |
| threshold == episodes npz threshold | light/pca | 0.132048 | 0.132048 | 0 | share | yes |
| ensemble mean_test == npz mean_test (max abs diff) | light/pca | 0 | 0 | 0 | share | yes |
| flags == mean_test > threshold (npz flags) | light/pca | True | True |  | exact | yes |
| episodes (ep_start/ep_end) == recomputed runs | light/pca | True | True |  | exact | yes |
| episode peaks (ep_peak/ep_peak_window) == recomputed | light/pca | True | True |  | exact | yes |
| flag_rate | light/pca | 0.0182065 | 0.0182065 | 5.89806e-17 | share | yes |
| nominal_flag_rate p | light/pca | 0.00567274 | 0.00567274 | 2.08167e-17 | share | yes |
| episodes | light/pca | 9007 | 9007 | 0 | exact | yes |
| fa_episodes | light/pca | 6875 | 6875 | 0 | exact | yes |
| ta_episodes | light/pca | 2042 | 2042 | 0 | exact | yes |
| other_labeled_episodes | light/pca | 90 | 90 | 0 | exact | yes |
| multi_event_episodes | light/pca | 37 | 37 | 0 | exact | yes |
| scoreable_events | light/pca | 65 | 65 | 0 | exact | yes |
| detected_events | light/pca | 62 | 62 | 0 | exact | yes |
| event_recall | light/pca | 0.953846 | 0.953846 | 1.11022e-16 | share | yes |
| chance_event_recall | light/pca | 0.508854 | 0.508854 | 0 | share | yes |
| window_auroc (optional) | light/pca | 0.577214 | 0.577214 | 0 | auroc_win | yes |
| window_ap (optional) | light/pca | 0.253934 | 0.253934 | 0 | auroc_win | yes |
| VOR all TPe | light/pca | 62 | 62 | 0 | exact | yes |
| VOR all FNe | light/pca | 3 | 3 | 0 | exact | yes |
| VOR all FPe | light/pca | 6875 | 6875 | 0 | exact | yes |
| VOR all FPt_s | light/pca | 3.98566e+06 | 3.98566e+06 | 0 | seconds | yes |
| VOR all Nt_s | light/pca | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR all Pre | light/pca | 0.00875622 | 0.00875622 | 6.76542e-17 | share | yes |
| VOR all Rece | light/pca | 0.953846 | 0.953846 | 1.11022e-16 | share | yes |
| VOR all F0.5e | light/pca | 0.0109202 | 0.0109202 | 2.25514e-17 | share | yes |
| VOR anomalies TPe | light/pca | 27 | 27 | 0 | exact | yes |
| VOR anomalies FNe | light/pca | 2 | 2 | 0 | exact | yes |
| VOR anomalies FPe | light/pca | 6875 | 6875 | 0 | exact | yes |
| VOR anomalies FPt_s | light/pca | 3.98566e+06 | 3.98566e+06 | 0 | seconds | yes |
| VOR anomalies Nt_s | light/pca | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR anomalies Pre | light/pca | 0.00383253 | 0.00383253 | 3.90313e-17 | share | yes |
| VOR anomalies Rece | light/pca | 0.931034 | 0.931034 | 1.11022e-16 | share | yes |
| VOR anomalies F0.5e | light/pca | 0.00478574 | 0.00478574 | 2.1684e-17 | share | yes |
| stale_flagged_window_share | light/pca | 0 | 0 | 0 | share | yes |
| stale_episode_share | light/pca | 0 | 0 | 0 | share | yes |
| stale_fa_episode_share | light/pca | 0 | 0 | 0 | share | yes |
| stale_detected_peak_share | light/pca | 0 | 0 | 0 | share | yes |
| attr_capped_by_rep | light/pca | [False, False, False] | [False, False, False] |  | exact | yes |
| E4_subperiod events | light/pca/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod detected_events | light/pca/pre_drift | 49 | 49 | 0 | exact | yes |
| E4_subperiod valid_test_windows | light/pca/pre_drift | 1156608 | 1156608 | 0 | exact | yes |
| E4_subperiod flag_rate | light/pca/pre_drift | 0.0214152 | 0.0214152 | 5.89806e-17 | share | yes |
| E4_subperiod episodes | light/pca/pre_drift | 7216 | 7216 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/pca/pre_drift | 5311 | 5311 | 0 | exact | yes |
| E4_subperiod stale_window_share | light/pca/pre_drift | 0 | 0 | 0 | share | yes |
| E4_subperiod events | light/pca/drift | 14 | 14 | 0 | exact | yes |
| E4_subperiod detected_events | light/pca/drift | 13 | 13 | 0 | exact | yes |
| E4_subperiod valid_test_windows | light/pca/drift | 316221 | 316221 | 0 | exact | yes |
| E4_subperiod flag_rate | light/pca/drift | 0.00647016 | 0.00647016 | 8.06646e-17 | share | yes |
| E4_subperiod episodes | light/pca/drift | 1791 | 1791 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/pca/drift | 1564 | 1564 | 0 | exact | yes |
| E4_subperiod stale_window_share | light/pca/drift | 0 | 0 | 0 | share | yes |
| threshold (q=0.99 of nominal validation ensemble score) | light/ae | 0.159532 | 0.159532 | 2.77556e-17 | share | yes |
| threshold == episodes npz threshold | light/ae | 0.159532 | 0.159532 | 0 | share | yes |
| ensemble mean_test == npz mean_test (max abs diff) | light/ae | 0 | 0 | 0 | share | yes |
| flags == mean_test > threshold (npz flags) | light/ae | True | True |  | exact | yes |
| episodes (ep_start/ep_end) == recomputed runs | light/ae | True | True |  | exact | yes |
| episode peaks (ep_peak/ep_peak_window) == recomputed | light/ae | True | True |  | exact | yes |
| flag_rate | light/ae | 0.103661 | 0.103661 | 5.55112e-17 | share | yes |
| nominal_flag_rate p | light/ae | 0.0885546 | 0.0885546 | 2.77556e-17 | share | yes |
| episodes | light/ae | 68273 | 68273 | 0 | exact | yes |
| fa_episodes | light/ae | 60728 | 60728 | 0 | exact | yes |
| ta_episodes | light/ae | 6610 | 6610 | 0 | exact | yes |
| other_labeled_episodes | light/ae | 935 | 935 | 0 | exact | yes |
| multi_event_episodes | light/ae | 50 | 50 | 0 | exact | yes |
| scoreable_events | light/ae | 65 | 65 | 0 | exact | yes |
| detected_events | light/ae | 62 | 62 | 0 | exact | yes |
| event_recall | light/ae | 0.953846 | 0.953846 | 1.11022e-16 | share | yes |
| chance_event_recall | light/ae | 0.82608 | 0.82608 | 0 | share | yes |
| window_auroc (optional) | light/ae | 0.585095 | 0.585095 | 1.11022e-16 | auroc_win | yes |
| window_ap (optional) | light/ae | 0.27719 | 0.27719 | 0 | auroc_win | yes |
| VOR all TPe | light/ae | 62 | 62 | 0 | exact | yes |
| VOR all FNe | light/ae | 3 | 3 | 0 | exact | yes |
| VOR all FPe | light/ae | 60728 | 60728 | 0 | exact | yes |
| VOR all FPt_s | light/ae | 3.78168e+07 | 3.78168e+07 | 0 | seconds | yes |
| VOR all Nt_s | light/ae | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR all Pre | light/ae | 0.000823535 | 0.000823535 | 6.88468e-17 | share | yes |
| VOR all Rece | light/ae | 0.953846 | 0.953846 | 1.11022e-16 | share | yes |
| VOR all F0.5e | light/ae | 0.0010292 | 0.0010292 | 6.59195e-17 | share | yes |
| VOR anomalies TPe | light/ae | 26 | 26 | 0 | exact | yes |
| VOR anomalies FNe | light/ae | 3 | 3 | 0 | exact | yes |
| VOR anomalies FPe | light/ae | 60728 | 60728 | 0 | exact | yes |
| VOR anomalies FPt_s | light/ae | 3.78168e+07 | 3.78168e+07 | 0 | seconds | yes |
| VOR anomalies Nt_s | light/ae | 1.96413e+08 | 1.96413e+08 | 0 | seconds | yes |
| VOR anomalies Pre | light/ae | 0.000345558 | 0.000345558 | 1.4962e-17 | share | yes |
| VOR anomalies Rece | light/ae | 0.896552 | 0.896552 | 0 | share | yes |
| VOR anomalies F0.5e | light/ae | 0.000431906 | 0.000431906 | 6.09322e-17 | share | yes |
| stale_flagged_window_share | light/ae | 0 | 0 | 0 | share | yes |
| stale_episode_share | light/ae | 0 | 0 | 0 | share | yes |
| stale_fa_episode_share | light/ae | 0 | 0 | 0 | share | yes |
| stale_detected_peak_share | light/ae | 0 | 0 | 0 | share | yes |
| attr_capped_by_rep | light/ae | [True, True, True] | [True, True, True] |  | exact | yes |
| E4_subperiod events | light/ae/pre_drift | 51 | 51 | 0 | exact | yes |
| E4_subperiod detected_events | light/ae/pre_drift | 49 | 49 | 0 | exact | yes |
| E4_subperiod valid_test_windows | light/ae/pre_drift | 1156608 | 1156608 | 0 | exact | yes |
| E4_subperiod flag_rate | light/ae/pre_drift | 0.121689 | 0.121689 | 2.77556e-17 | share | yes |
| E4_subperiod episodes | light/ae/pre_drift | 61744 | 61744 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/ae/pre_drift | 54749 | 54749 | 0 | exact | yes |
| E4_subperiod stale_window_share | light/ae/pre_drift | 0 | 0 | 0 | share | yes |
| E4_subperiod events | light/ae/drift | 14 | 14 | 0 | exact | yes |
| E4_subperiod detected_events | light/ae/drift | 13 | 13 | 0 | exact | yes |
| E4_subperiod valid_test_windows | light/ae/drift | 316221 | 316221 | 0 | exact | yes |
| E4_subperiod flag_rate | light/ae/drift | 0.0377205 | 0.0377205 | 0 | share | yes |
| E4_subperiod episodes | light/ae/drift | 6529 | 6529 | 0 | exact | yes |
| E4_subperiod fa_episodes | light/ae/drift | 5979 | 5979 | 0 | exact | yes |
| E4_subperiod stale_window_share | light/ae/drift | 0 | 0 | 0 | share | yes |
| mass_native == per-replicate normalize, mean, renormalize (max abs diff) | light/lr | 0 | 0 | 0 | share | yes |
| mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff) | light/lr | 0 | 0 | 0 | share | yes |
| event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff) | light/lr | 0 | 0 | 0 | share | yes |
| mass_native == per-replicate normalize, mean, renormalize (max abs diff) | light/dtree | 0 | 0 | 0 | share | yes |
| mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff) | light/dtree | 0 | 0 | 0 | share | yes |
| event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff) | light/dtree | 0 | 0 | 0 | share | yes |
| mass_native == per-replicate normalize, mean, renormalize (max abs diff) | light/iforest | 0 | 0 | 0 | share | yes |
| mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff) | light/iforest | 0 | 0 | 0 | share | yes |
| event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff) | light/iforest | 0 | 0 | 0 | share | yes |
| mass_native == per-replicate normalize, mean, renormalize (max abs diff) | light/hgb | 0 | 0 | 0 | share | yes |
| mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff) | light/hgb | 0 | 0 | 0 | share | yes |
| event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff) | light/hgb | 0 | 0 | 0 | share | yes |
| mass_native == per-replicate normalize, mean, renormalize (max abs diff) | light/pca | 0 | 0 | 0 | share | yes |
| mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff) | light/pca | 0 | 0 | 0 | share | yes |
| event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff) | light/pca | 0 | 0 | 0 | share | yes |
| mass_native == per-replicate normalize, mean, renormalize (max abs diff) | light/ae | 0 | 0 | 0 | share | yes |
| mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff) | light/ae | 0 | 0 | 0 | share | yes |
| event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff) | light/ae | 0 | 0 | 0 | share | yes |
| episode_rows: n episodes (optional) | primary/lr | 39868 | 39868 | 0 | exact | yes |
| episode_rows: episode index 0..n-1 (optional) | primary/lr | 39868 rows | 39868 rows match | 0 | exact | yes |
| episode_rows: start_window (optional) | primary/lr | 39868 rows | 39868 rows match | 0 | exact | yes |
| episode_rows: peak_window (optional) | primary/lr | 39868 rows | 39868 rows match | 0 | exact | yes |
| episode_rows: length_windows (optional) | primary/lr | 39868 rows | 39868 rows match | 0 | exact | yes |
| episode_rows: fa (optional) | primary/lr | 39868 rows | 39868 rows match |  | exact | yes |
| episode_rows: ta (optional) | primary/lr | 39868 rows | 39868 rows match |  | exact | yes |
| episode_rows: other_labeled (optional) | primary/lr | 39868 rows | 39868 rows match |  | exact | yes |
| episode_rows: n_events (scoreable events overlapped) (optional) | primary/lr | 39868 rows | 39868 rows match | 0 | exact | yes |
| episode_rows: subperiod (optional) | primary/lr | 39868 rows | 39868 rows match |  | exact | yes |
| episode_rows: year (optional) | primary/lr | 39868 rows | 39868 rows match | 0 | exact | yes |
| episode_rows: peak_stale (optional) | primary/lr | 39868 rows | 39868 rows match |  | exact | yes |
| episode_rows: top_peak_native rows available (cap) (optional) | primary/lr | 39868 | 39868 | 0 | exact | yes |
| episode_rows: top_peak_native channel (optional) | primary/lr | 39868 rows | 39868 rows match |  | exact | yes |
| episode_rows: top_peak_occlusion rows available (cap) (optional) | primary/lr | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_occlusion channel (optional) | primary/lr | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_raw rows available (cap) (optional) | primary/lr | 39868 | 39868 | 0 | exact | yes |
| episode_rows: top_peak_raw channel (optional) | primary/lr | 39868 rows | 39868 rows match |  | exact | yes |
| episode_rows: top_peak_feature rows available (cap) (optional) | primary/lr | 39868 | 39868 | 0 | exact | yes |
| episode_rows: top_peak_feature channel (optional) | primary/lr | 39868 rows | 39868 rows match |  | exact | yes |
| E4_year_context valid_test_windows (optional) | primary/lr/2007 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/lr/2007 | 0.156949 | 0.156949 | 2.77556e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/lr/2007 | 2613 | 2613 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/lr/2007 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/lr/2007 | 8 | 8 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/lr/2007 | 8066 | 8066 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/lr/2007 | 2 | 2 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/lr/2007 | 0.00813356 | 0.00813356 | 1.56125e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/lr/2008 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/lr/2008 | 0.0604176 | 0.0604176 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/lr/2008 | 2601 | 2601 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/lr/2008 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/lr/2008 | 5 | 5 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/lr/2008 | 3565 | 3565 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/lr/2008 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/lr/2008 | 0.000711521 | 0.000711521 | 8.4893e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/lr/2009 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/lr/2009 | 0.575847 | 0.575847 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/lr/2009 | 6470 | 6470 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/lr/2009 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/lr/2009 | 19 | 19 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/lr/2009 | 19495 | 19495 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/lr/2009 | 2 | 2 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/lr/2009 | 0.0768075 | 0.0768075 | 6.93889e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/lr/2010 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/lr/2010 | 0.600675 | 0.600675 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/lr/2010 | 14081 | 14081 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/lr/2010 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/lr/2010 | 16 | 16 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/lr/2010 | 6442 | 6442 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/lr/2010 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/lr/2010 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/lr/2011 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/lr/2011 | 0.876218 | 0.876218 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/lr/2011 | 4276 | 4276 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/lr/2011 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/lr/2011 | 19 | 19 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/lr/2011 | 64885 | 64885 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/lr/2011 | 3 | 3 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/lr/2011 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/lr/2012 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/lr/2012 | 0.558971 | 0.558971 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/lr/2012 | 9813 | 9813 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/lr/2012 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/lr/2012 | 23 | 23 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/lr/2012 | 6169 | 6169 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/lr/2012 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/lr/2012 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/lr/2013 | 210237 | 210237 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/lr/2013 | 0.00217374 | 0.00217374 | 9.36751e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/lr/2013 | 14 | 14 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/lr/2013 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/lr/2013 | 26.2 | 26.2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/lr/2013 | 381 | 381 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/lr/2013 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/lr/2013 | 0 | 0 | 0 | 1e-12 | yes |
| episode_rows: n episodes (optional) | primary/dtree | 86 | 86 | 0 | exact | yes |
| episode_rows: episode index 0..n-1 (optional) | primary/dtree | 86 rows | 86 rows match | 0 | exact | yes |
| episode_rows: start_window (optional) | primary/dtree | 86 rows | 86 rows match | 0 | exact | yes |
| episode_rows: peak_window (optional) | primary/dtree | 86 rows | 86 rows match | 0 | exact | yes |
| episode_rows: length_windows (optional) | primary/dtree | 86 rows | 86 rows match | 0 | exact | yes |
| episode_rows: fa (optional) | primary/dtree | 86 rows | 86 rows match |  | exact | yes |
| episode_rows: ta (optional) | primary/dtree | 86 rows | 86 rows match |  | exact | yes |
| episode_rows: other_labeled (optional) | primary/dtree | 86 rows | 86 rows match |  | exact | yes |
| episode_rows: n_events (scoreable events overlapped) (optional) | primary/dtree | 86 rows | 86 rows match | 0 | exact | yes |
| episode_rows: subperiod (optional) | primary/dtree | 86 rows | 86 rows match |  | exact | yes |
| episode_rows: year (optional) | primary/dtree | 86 rows | 86 rows match | 0 | exact | yes |
| episode_rows: peak_stale (optional) | primary/dtree | 86 rows | 86 rows match |  | exact | yes |
| episode_rows: top_peak_native rows available (cap) (optional) | primary/dtree | 86 | 86 | 0 | exact | yes |
| episode_rows: top_peak_native channel (optional) | primary/dtree | 86 rows | 86 rows match |  | exact | yes |
| episode_rows: top_peak_occlusion rows available (cap) (optional) | primary/dtree | 86 | 86 | 0 | exact | yes |
| episode_rows: top_peak_occlusion channel (optional) | primary/dtree | 86 rows | 86 rows match |  | exact | yes |
| episode_rows: top_peak_raw rows available (cap) (optional) | primary/dtree | 86 | 86 | 0 | exact | yes |
| episode_rows: top_peak_raw channel (optional) | primary/dtree | 86 rows | 86 rows match |  | exact | yes |
| episode_rows: top_peak_feature rows available (cap) (optional) | primary/dtree | 86 | 86 | 0 | exact | yes |
| episode_rows: top_peak_feature channel (optional) | primary/dtree | 86 rows | 86 rows match |  | exact | yes |
| E4_year_context valid_test_windows (optional) | primary/dtree/2007 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/dtree/2007 | 0.0525923 | 0.0525923 | 5.55112e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/dtree/2007 | 47 | 47 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/dtree/2007 | 13 | 13 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/dtree/2007 | 55.8 | 55.8 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/dtree/2007 | 7338 | 7338 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/dtree/2007 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/dtree/2007 | 0.00813356 | 0.00813356 | 1.56125e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/dtree/2008 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/dtree/2008 | 5.21782e-05 | 5.21782e-05 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/dtree/2008 | 1 | 1 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/dtree/2008 | 11 | 11 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/dtree/2008 | 11 | 11 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/dtree/2008 | 11 | 11 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/dtree/2008 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/dtree/2008 | 0.000711521 | 0.000711521 | 8.4893e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/dtree/2009 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/dtree/2009 | 0.0715944 | 0.0715944 | 8.32667e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/dtree/2009 | 3 | 3 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/dtree/2009 | 551 | 551 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/dtree/2009 | 11709.4 | 11709.4 | 1.81899e-12 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/dtree/2009 | 14499 | 14499 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/dtree/2009 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/dtree/2009 | 0.0768075 | 0.0768075 | 6.93889e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/dtree/2010 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/dtree/2010 | 0.0100552 | 0.0100552 | 5.0307e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/dtree/2010 | 6 | 6 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/dtree/2010 | 6 | 6 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/dtree/2010 | 1048.5 | 1048.5 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/dtree/2010 | 2087 | 2087 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/dtree/2010 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/dtree/2010 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/dtree/2011 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/dtree/2011 | 0.000285388 | 0.000285388 | 8.1261e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/dtree/2011 | 5 | 5 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/dtree/2011 | 12 | 12 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/dtree/2011 | 17.2 | 17.2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/dtree/2011 | 18 | 18 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/dtree/2011 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/dtree/2011 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/dtree/2012 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/dtree/2012 | 1.42304e-05 | 1.42304e-05 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/dtree/2012 | 1 | 1 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/dtree/2012 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/dtree/2012 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/dtree/2012 | 3 | 3 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/dtree/2012 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/dtree/2012 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/dtree/2013 | 210237 | 210237 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/dtree/2013 | 0.000661159 | 0.000661159 | 5.09575e-18 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/dtree/2013 | 23 | 23 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/dtree/2013 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/dtree/2013 | 16.6 | 16.6 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/dtree/2013 | 21 | 21 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/dtree/2013 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/dtree/2013 | 0 | 0 | 0 | 1e-12 | yes |
| episode_rows: n episodes (optional) | primary/iforest | 95066 | 95066 | 0 | exact | yes |
| episode_rows: episode index 0..n-1 (optional) | primary/iforest | 95066 rows | 95066 rows match | 0 | exact | yes |
| episode_rows: start_window (optional) | primary/iforest | 95066 rows | 95066 rows match | 0 | exact | yes |
| episode_rows: peak_window (optional) | primary/iforest | 95066 rows | 95066 rows match | 0 | exact | yes |
| episode_rows: length_windows (optional) | primary/iforest | 95066 rows | 95066 rows match | 0 | exact | yes |
| episode_rows: fa (optional) | primary/iforest | 95066 rows | 95066 rows match |  | exact | yes |
| episode_rows: ta (optional) | primary/iforest | 95066 rows | 95066 rows match |  | exact | yes |
| episode_rows: other_labeled (optional) | primary/iforest | 95066 rows | 95066 rows match |  | exact | yes |
| episode_rows: n_events (scoreable events overlapped) (optional) | primary/iforest | 95066 rows | 95066 rows match | 0 | exact | yes |
| episode_rows: subperiod (optional) | primary/iforest | 95066 rows | 95066 rows match |  | exact | yes |
| episode_rows: year (optional) | primary/iforest | 95066 rows | 95066 rows match | 0 | exact | yes |
| episode_rows: peak_stale (optional) | primary/iforest | 95066 rows | 95066 rows match |  | exact | yes |
| episode_rows: top_peak_native rows available (cap) (optional) | primary/iforest | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_native channel (optional) | primary/iforest | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_occlusion rows available (cap) (optional) | primary/iforest | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_occlusion channel (optional) | primary/iforest | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_raw rows available (cap) (optional) | primary/iforest | 95066 | 95066 | 0 | exact | yes |
| episode_rows: top_peak_raw channel (optional) | primary/iforest | 95066 rows | 95066 rows match |  | exact | yes |
| episode_rows: top_peak_feature rows available (cap) (optional) | primary/iforest | 95066 | 95066 | 0 | exact | yes |
| episode_rows: top_peak_feature channel (optional) | primary/iforest | 95066 rows | 95066 rows match |  | exact | yes |
| E4_year_context valid_test_windows (optional) | primary/iforest/2007 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/iforest/2007 | 0.0827578 | 0.0827578 | 1.38778e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/iforest/2007 | 8366 | 8366 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/iforest/2007 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/iforest/2007 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/iforest/2007 | 2926 | 2926 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/iforest/2007 | 19 | 19 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/iforest/2007 | 0.00813356 | 0.00813356 | 1.56125e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/iforest/2008 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/iforest/2008 | 0.0332091 | 0.0332091 | 6.93889e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/iforest/2008 | 4765 | 4765 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/iforest/2008 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/iforest/2008 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/iforest/2008 | 17 | 17 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/iforest/2008 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/iforest/2008 | 0.000711521 | 0.000711521 | 8.4893e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/iforest/2009 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/iforest/2009 | 0.166182 | 0.166182 | 5.55112e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/iforest/2009 | 10651 | 10651 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/iforest/2009 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/iforest/2009 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/iforest/2009 | 10476 | 10476 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/iforest/2009 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/iforest/2009 | 0.0768075 | 0.0768075 | 6.93889e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/iforest/2010 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/iforest/2010 | 0.179471 | 0.179471 | 2.77556e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/iforest/2010 | 18593 | 18593 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/iforest/2010 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/iforest/2010 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/iforest/2010 | 1012 | 1012 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/iforest/2010 | 78 | 78 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/iforest/2010 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/iforest/2011 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/iforest/2011 | 0.0930127 | 0.0930127 | 6.93889e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/iforest/2011 | 11498 | 11498 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/iforest/2011 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/iforest/2011 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/iforest/2011 | 44 | 44 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/iforest/2011 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/iforest/2011 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/iforest/2012 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/iforest/2012 | 0.175162 | 0.175162 | 8.32667e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/iforest/2012 | 17314 | 17314 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/iforest/2012 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/iforest/2012 | 5 | 5 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/iforest/2012 | 27 | 27 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/iforest/2012 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/iforest/2012 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/iforest/2013 | 210237 | 210237 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/iforest/2013 | 0.467197 | 0.467197 | 5.55112e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/iforest/2013 | 23879 | 23879 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/iforest/2013 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/iforest/2013 | 10 | 10 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/iforest/2013 | 665 | 665 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/iforest/2013 | 84 | 84 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/iforest/2013 | 0 | 0 | 0 | 1e-12 | yes |
| episode_rows: n episodes (optional) | primary/hgb | 23582 | 23582 | 0 | exact | yes |
| episode_rows: episode index 0..n-1 (optional) | primary/hgb | 23582 rows | 23582 rows match | 0 | exact | yes |
| episode_rows: start_window (optional) | primary/hgb | 23582 rows | 23582 rows match | 0 | exact | yes |
| episode_rows: peak_window (optional) | primary/hgb | 23582 rows | 23582 rows match | 0 | exact | yes |
| episode_rows: length_windows (optional) | primary/hgb | 23582 rows | 23582 rows match | 0 | exact | yes |
| episode_rows: fa (optional) | primary/hgb | 23582 rows | 23582 rows match |  | exact | yes |
| episode_rows: ta (optional) | primary/hgb | 23582 rows | 23582 rows match |  | exact | yes |
| episode_rows: other_labeled (optional) | primary/hgb | 23582 rows | 23582 rows match |  | exact | yes |
| episode_rows: n_events (scoreable events overlapped) (optional) | primary/hgb | 23582 rows | 23582 rows match | 0 | exact | yes |
| episode_rows: subperiod (optional) | primary/hgb | 23582 rows | 23582 rows match |  | exact | yes |
| episode_rows: year (optional) | primary/hgb | 23582 rows | 23582 rows match | 0 | exact | yes |
| episode_rows: peak_stale (optional) | primary/hgb | 23582 rows | 23582 rows match |  | exact | yes |
| episode_rows: top_peak_native rows available (cap) (optional) | primary/hgb | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_native channel (optional) | primary/hgb | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_occlusion rows available (cap) (optional) | primary/hgb | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_occlusion channel (optional) | primary/hgb | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_raw rows available (cap) (optional) | primary/hgb | 23582 | 23582 | 0 | exact | yes |
| episode_rows: top_peak_raw channel (optional) | primary/hgb | 23582 rows | 23582 rows match |  | exact | yes |
| episode_rows: top_peak_feature rows available (cap) (optional) | primary/hgb | 23582 | 23582 | 0 | exact | yes |
| episode_rows: top_peak_feature channel (optional) | primary/hgb | 23582 rows | 23582 rows match |  | exact | yes |
| E4_year_context valid_test_windows (optional) | primary/hgb/2007 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/hgb/2007 | 0.117061 | 0.117061 | 4.16334e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/hgb/2007 | 948 | 948 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/hgb/2007 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/hgb/2007 | 19.3 | 19.3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/hgb/2007 | 7360 | 7360 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/hgb/2007 | 10 | 10 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/hgb/2007 | 0.00813356 | 0.00813356 | 1.56125e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/hgb/2008 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/hgb/2008 | 0.00783622 | 0.00783622 | 9.02056e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/hgb/2008 | 529 | 529 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/hgb/2008 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/hgb/2008 | 5 | 5 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/hgb/2008 | 59 | 59 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/hgb/2008 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/hgb/2008 | 0.000711521 | 0.000711521 | 8.4893e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/hgb/2009 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/hgb/2009 | 0.282686 | 0.282686 | 5.55112e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/hgb/2009 | 4259 | 4259 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/hgb/2009 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/hgb/2009 | 7 | 7 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/hgb/2009 | 34452 | 34452 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/hgb/2009 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/hgb/2009 | 0.0768075 | 0.0768075 | 6.93889e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/hgb/2010 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/hgb/2010 | 0.116676 | 0.116676 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/hgb/2010 | 2703 | 2703 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/hgb/2010 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/hgb/2010 | 8.8 | 8.8 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/hgb/2010 | 3408 | 3408 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/hgb/2010 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/hgb/2010 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/hgb/2011 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/hgb/2011 | 0.408505 | 0.408505 | 5.55112e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/hgb/2011 | 5369 | 5369 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/hgb/2011 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/hgb/2011 | 11 | 11 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/hgb/2011 | 34564 | 34564 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/hgb/2011 | 3 | 3 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/hgb/2011 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/hgb/2012 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/hgb/2012 | 0.163313 | 0.163313 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/hgb/2012 | 3848 | 3848 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/hgb/2012 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/hgb/2012 | 14 | 14 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/hgb/2012 | 2868 | 2868 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/hgb/2012 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/hgb/2012 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/hgb/2013 | 210237 | 210237 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/hgb/2013 | 0.0560748 | 0.0560748 | 2.77556e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/hgb/2013 | 5926 | 5926 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/hgb/2013 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/hgb/2013 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/hgb/2013 | 111 | 111 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/hgb/2013 | 17 | 17 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/hgb/2013 | 0 | 0 | 0 | 1e-12 | yes |
| episode_rows: n episodes (optional) | primary/pca | 30169 | 30169 | 0 | exact | yes |
| episode_rows: episode index 0..n-1 (optional) | primary/pca | 30169 rows | 30169 rows match | 0 | exact | yes |
| episode_rows: start_window (optional) | primary/pca | 30169 rows | 30169 rows match | 0 | exact | yes |
| episode_rows: peak_window (optional) | primary/pca | 30169 rows | 30169 rows match | 0 | exact | yes |
| episode_rows: length_windows (optional) | primary/pca | 30169 rows | 30169 rows match | 0 | exact | yes |
| episode_rows: fa (optional) | primary/pca | 30169 rows | 30169 rows match |  | exact | yes |
| episode_rows: ta (optional) | primary/pca | 30169 rows | 30169 rows match |  | exact | yes |
| episode_rows: other_labeled (optional) | primary/pca | 30169 rows | 30169 rows match |  | exact | yes |
| episode_rows: n_events (scoreable events overlapped) (optional) | primary/pca | 30169 rows | 30169 rows match | 0 | exact | yes |
| episode_rows: subperiod (optional) | primary/pca | 30169 rows | 30169 rows match |  | exact | yes |
| episode_rows: year (optional) | primary/pca | 30169 rows | 30169 rows match | 0 | exact | yes |
| episode_rows: peak_stale (optional) | primary/pca | 30169 rows | 30169 rows match |  | exact | yes |
| episode_rows: top_peak_native rows available (cap) (optional) | primary/pca | 30169 | 30169 | 0 | exact | yes |
| episode_rows: top_peak_native channel (optional) | primary/pca | 30169 rows | 30169 rows match |  | exact | yes |
| episode_rows: top_peak_occlusion rows available (cap) (optional) | primary/pca | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_occlusion channel (optional) | primary/pca | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_raw rows available (cap) (optional) | primary/pca | 30169 | 30169 | 0 | exact | yes |
| episode_rows: top_peak_raw channel (optional) | primary/pca | 30169 rows | 30169 rows match |  | exact | yes |
| episode_rows: top_peak_feature rows available (cap) (optional) | primary/pca | 30169 | 30169 | 0 | exact | yes |
| episode_rows: top_peak_feature channel (optional) | primary/pca | 30169 rows | 30169 rows match |  | exact | yes |
| E4_year_context valid_test_windows (optional) | primary/pca/2007 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/pca/2007 | 0.0217513 | 0.0217513 | 2.08167e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/pca/2007 | 1327 | 1327 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/pca/2007 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/pca/2007 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/pca/2007 | 2221 | 2221 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/pca/2007 | 3 | 3 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/pca/2007 | 0.00813356 | 0.00813356 | 1.56125e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/pca/2008 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/pca/2008 | 0.0106918 | 0.0106918 | 8.50015e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/pca/2008 | 1451 | 1451 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/pca/2008 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/pca/2008 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/pca/2008 | 77 | 77 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/pca/2008 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/pca/2008 | 0.000711521 | 0.000711521 | 8.4893e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/pca/2009 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/pca/2009 | 0.0815734 | 0.0815734 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/pca/2009 | 1621 | 1621 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/pca/2009 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/pca/2009 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/pca/2009 | 14514 | 14514 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/pca/2009 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/pca/2009 | 0.0768075 | 0.0768075 | 6.93889e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/pca/2010 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/pca/2010 | 0.0327007 | 0.0327007 | 2.77556e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/pca/2010 | 3695 | 3695 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/pca/2010 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/pca/2010 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/pca/2010 | 1265 | 1265 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/pca/2010 | 16 | 16 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/pca/2010 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/pca/2011 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/pca/2011 | 0.0402683 | 0.0402683 | 4.85723e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/pca/2011 | 5444 | 5444 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/pca/2011 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/pca/2011 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/pca/2011 | 44 | 44 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/pca/2011 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/pca/2011 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/pca/2012 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/pca/2012 | 0.0609347 | 0.0609347 | 9.02056e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/pca/2012 | 8324 | 8324 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/pca/2012 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/pca/2012 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/pca/2012 | 19 | 19 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/pca/2012 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/pca/2012 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/pca/2013 | 210237 | 210237 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/pca/2013 | 0.561837 | 0.561837 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/pca/2013 | 8307 | 8307 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/pca/2013 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/pca/2013 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/pca/2013 | 83856 | 83856 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/pca/2013 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/pca/2013 | 0 | 0 | 0 | 1e-12 | yes |
| episode_rows: n episodes (optional) | primary/ae | 38221 | 38221 | 0 | exact | yes |
| episode_rows: episode index 0..n-1 (optional) | primary/ae | 38221 rows | 38221 rows match | 0 | exact | yes |
| episode_rows: start_window (optional) | primary/ae | 38221 rows | 38221 rows match | 0 | exact | yes |
| episode_rows: peak_window (optional) | primary/ae | 38221 rows | 38221 rows match | 0 | exact | yes |
| episode_rows: length_windows (optional) | primary/ae | 38221 rows | 38221 rows match | 0 | exact | yes |
| episode_rows: fa (optional) | primary/ae | 38221 rows | 38221 rows match |  | exact | yes |
| episode_rows: ta (optional) | primary/ae | 38221 rows | 38221 rows match |  | exact | yes |
| episode_rows: other_labeled (optional) | primary/ae | 38221 rows | 38221 rows match |  | exact | yes |
| episode_rows: n_events (scoreable events overlapped) (optional) | primary/ae | 38221 rows | 38221 rows match | 0 | exact | yes |
| episode_rows: subperiod (optional) | primary/ae | 38221 rows | 38221 rows match |  | exact | yes |
| episode_rows: year (optional) | primary/ae | 38221 rows | 38221 rows match | 0 | exact | yes |
| episode_rows: peak_stale (optional) | primary/ae | 38221 rows | 38221 rows match |  | exact | yes |
| episode_rows: top_peak_native rows available (cap) (optional) | primary/ae | 38221 | 38221 | 0 | exact | yes |
| episode_rows: top_peak_native channel (optional) | primary/ae | 38221 rows | 38221 rows match |  | exact | yes |
| episode_rows: top_peak_occlusion rows available (cap) (optional) | primary/ae | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_occlusion channel (optional) | primary/ae | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_raw rows available (cap) (optional) | primary/ae | 38221 | 38221 | 0 | exact | yes |
| episode_rows: top_peak_raw channel (optional) | primary/ae | 38221 rows | 38221 rows match |  | exact | yes |
| episode_rows: top_peak_feature rows available (cap) (optional) | primary/ae | 38221 | 38221 | 0 | exact | yes |
| episode_rows: top_peak_feature channel (optional) | primary/ae | 38221 rows | 38221 rows match |  | exact | yes |
| E4_year_context valid_test_windows (optional) | primary/ae/2007 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/ae/2007 | 0.0234161 | 0.0234161 | 5.89806e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/ae/2007 | 1524 | 1524 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/ae/2007 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/ae/2007 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/ae/2007 | 2328 | 2328 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/ae/2007 | 3 | 3 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/ae/2007 | 0.00813356 | 0.00813356 | 1.56125e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/ae/2008 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/ae/2008 | 0.0119156 | 0.0119156 | 8.32667e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/ae/2008 | 1652 | 1652 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/ae/2008 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/ae/2008 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/ae/2008 | 77 | 77 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/ae/2008 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/ae/2008 | 0.000711521 | 0.000711521 | 8.4893e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/ae/2009 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/ae/2009 | 0.0833714 | 0.0833714 | 4.16334e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/ae/2009 | 1858 | 1858 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/ae/2009 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/ae/2009 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/ae/2009 | 14514 | 14514 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/ae/2009 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/ae/2009 | 0.0768075 | 0.0768075 | 6.93889e-17 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/ae/2010 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/ae/2010 | 0.040839 | 0.040839 | 1.38778e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/ae/2010 | 4841 | 4841 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/ae/2010 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/ae/2010 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/ae/2010 | 1331 | 1331 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/ae/2010 | 24 | 24 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/ae/2010 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/ae/2011 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/ae/2011 | 0.0548659 | 0.0548659 | 7.63278e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/ae/2011 | 7594 | 7594 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/ae/2011 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/ae/2011 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/ae/2011 | 44 | 44 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/ae/2011 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/ae/2011 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/ae/2012 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/ae/2012 | 0.0777313 | 0.0777313 | 2.77556e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/ae/2012 | 10599 | 10599 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/ae/2012 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/ae/2012 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/ae/2012 | 19 | 19 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/ae/2012 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/ae/2012 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | primary/ae/2013 | 210237 | 210237 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | primary/ae/2013 | 0.579142 | 0.579142 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | primary/ae/2013 | 10153 | 10153 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | primary/ae/2013 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | primary/ae/2013 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | primary/ae/2013 | 56610 | 56610 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | primary/ae/2013 | 2 | 2 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | primary/ae/2013 | 0 | 0 | 0 | 1e-12 | yes |
| episode_rows: n episodes (optional) | light/lr | 112878 | 112878 | 0 | exact | yes |
| episode_rows: episode index 0..n-1 (optional) | light/lr | 112878 rows | 112878 rows match | 0 | exact | yes |
| episode_rows: start_window (optional) | light/lr | 112878 rows | 112878 rows match | 0 | exact | yes |
| episode_rows: peak_window (optional) | light/lr | 112878 rows | 112878 rows match | 0 | exact | yes |
| episode_rows: length_windows (optional) | light/lr | 112878 rows | 112878 rows match | 0 | exact | yes |
| episode_rows: fa (optional) | light/lr | 112878 rows | 112878 rows match |  | exact | yes |
| episode_rows: ta (optional) | light/lr | 112878 rows | 112878 rows match |  | exact | yes |
| episode_rows: other_labeled (optional) | light/lr | 112878 rows | 112878 rows match |  | exact | yes |
| episode_rows: n_events (scoreable events overlapped) (optional) | light/lr | 112878 rows | 112878 rows match | 0 | exact | yes |
| episode_rows: subperiod (optional) | light/lr | 112878 rows | 112878 rows match |  | exact | yes |
| episode_rows: year (optional) | light/lr | 112878 rows | 112878 rows match | 0 | exact | yes |
| episode_rows: peak_stale (optional) | light/lr | 112878 rows | 112878 rows match |  | exact | yes |
| episode_rows: top_peak_native rows available (cap) (optional) | light/lr | 112878 | 112878 | 0 | exact | yes |
| episode_rows: top_peak_native channel (optional) | light/lr | 112878 rows | 112878 rows match |  | exact | yes |
| episode_rows: top_peak_occlusion rows available (cap) (optional) | light/lr | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_occlusion channel (optional) | light/lr | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_raw rows available (cap) (optional) | light/lr | 112878 | 112878 | 0 | exact | yes |
| episode_rows: top_peak_raw channel (optional) | light/lr | 112878 rows | 112878 rows match |  | exact | yes |
| episode_rows: top_peak_feature rows available (cap) (optional) | light/lr | 112878 | 112878 | 0 | exact | yes |
| episode_rows: top_peak_feature channel (optional) | light/lr | 112878 rows | 112878 rows match |  | exact | yes |
| E4_year_context valid_test_windows (optional) | light/lr/2007 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/lr/2007 | 0.138623 | 0.138623 | 5.55112e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/lr/2007 | 12380 | 12380 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/lr/2007 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/lr/2007 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/lr/2007 | 1604 | 1604 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/lr/2007 | 11 | 11 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/lr/2007 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/lr/2008 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/lr/2008 | 0.0518319 | 0.0518319 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/lr/2008 | 6629 | 6629 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/lr/2008 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/lr/2008 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/lr/2008 | 47 | 47 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/lr/2008 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/lr/2008 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/lr/2009 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/lr/2009 | 0.185631 | 0.185631 | 8.32667e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/lr/2009 | 12681 | 12681 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/lr/2009 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/lr/2009 | 5 | 5 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/lr/2009 | 1892 | 1892 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/lr/2009 | 5 | 5 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/lr/2009 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/lr/2010 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/lr/2010 | 0.384803 | 0.384803 | 5.55112e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/lr/2010 | 25390 | 25390 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/lr/2010 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/lr/2010 | 6 | 6 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/lr/2010 | 30 | 30 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/lr/2010 | 51 | 51 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/lr/2010 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/lr/2011 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/lr/2011 | 0.161758 | 0.161758 | 2.77556e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/lr/2011 | 16133 | 16133 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/lr/2011 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/lr/2011 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/lr/2011 | 52 | 52 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/lr/2011 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/lr/2011 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/lr/2012 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/lr/2012 | 0.166875 | 0.166875 | 8.32667e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/lr/2012 | 15521 | 15521 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/lr/2012 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/lr/2012 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/lr/2012 | 34 | 34 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/lr/2012 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/lr/2012 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/lr/2013 | 210237 | 210237 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/lr/2013 | 0.350271 | 0.350271 | 5.55112e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/lr/2013 | 24144 | 24144 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/lr/2013 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/lr/2013 | 6 | 6 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/lr/2013 | 74 | 74 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/lr/2013 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/lr/2013 | 0 | 0 | 0 | 1e-12 | yes |
| episode_rows: n episodes (optional) | light/dtree | 78787 | 78787 | 0 | exact | yes |
| episode_rows: episode index 0..n-1 (optional) | light/dtree | 78787 rows | 78787 rows match | 0 | exact | yes |
| episode_rows: start_window (optional) | light/dtree | 78787 rows | 78787 rows match | 0 | exact | yes |
| episode_rows: peak_window (optional) | light/dtree | 78787 rows | 78787 rows match | 0 | exact | yes |
| episode_rows: length_windows (optional) | light/dtree | 78787 rows | 78787 rows match | 0 | exact | yes |
| episode_rows: fa (optional) | light/dtree | 78787 rows | 78787 rows match |  | exact | yes |
| episode_rows: ta (optional) | light/dtree | 78787 rows | 78787 rows match |  | exact | yes |
| episode_rows: other_labeled (optional) | light/dtree | 78787 rows | 78787 rows match |  | exact | yes |
| episode_rows: n_events (scoreable events overlapped) (optional) | light/dtree | 78787 rows | 78787 rows match | 0 | exact | yes |
| episode_rows: subperiod (optional) | light/dtree | 78787 rows | 78787 rows match |  | exact | yes |
| episode_rows: year (optional) | light/dtree | 78787 rows | 78787 rows match | 0 | exact | yes |
| episode_rows: peak_stale (optional) | light/dtree | 78787 rows | 78787 rows match |  | exact | yes |
| episode_rows: top_peak_native rows available (cap) (optional) | light/dtree | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_native channel (optional) | light/dtree | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_occlusion rows available (cap) (optional) | light/dtree | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_occlusion channel (optional) | light/dtree | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_raw rows available (cap) (optional) | light/dtree | 78787 | 78787 | 0 | exact | yes |
| episode_rows: top_peak_raw channel (optional) | light/dtree | 78787 rows | 78787 rows match |  | exact | yes |
| episode_rows: top_peak_feature rows available (cap) (optional) | light/dtree | 78787 | 78787 | 0 | exact | yes |
| episode_rows: top_peak_feature channel (optional) | light/dtree | 78787 rows | 78787 rows match |  | exact | yes |
| E4_year_context valid_test_windows (optional) | light/dtree/2007 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/dtree/2007 | 0.042304 | 0.042304 | 3.46945e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/dtree/2007 | 2566 | 2566 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/dtree/2007 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/dtree/2007 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/dtree/2007 | 1715 | 1715 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/dtree/2007 | 2 | 2 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/dtree/2007 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/dtree/2008 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/dtree/2008 | 0.0359792 | 0.0359792 | 6.245e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/dtree/2008 | 3648 | 3648 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/dtree/2008 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/dtree/2008 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/dtree/2008 | 48 | 48 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/dtree/2008 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/dtree/2008 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/dtree/2009 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/dtree/2009 | 0.476983 | 0.476983 | 5.55112e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/dtree/2009 | 10632 | 10632 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/dtree/2009 | 5 | 5 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/dtree/2009 | 18 | 18 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/dtree/2009 | 14503 | 14503 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/dtree/2009 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/dtree/2009 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/dtree/2010 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/dtree/2010 | 0.683866 | 0.683866 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/dtree/2010 | 17585 | 17585 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/dtree/2010 | 5 | 5 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/dtree/2010 | 18 | 18 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/dtree/2010 | 1254 | 1254 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/dtree/2010 | 42 | 42 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/dtree/2010 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/dtree/2011 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/dtree/2011 | 0.732178 | 0.732178 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/dtree/2011 | 19470 | 19470 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/dtree/2011 | 5 | 5 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/dtree/2011 | 18 | 18 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/dtree/2011 | 136 | 136 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/dtree/2011 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/dtree/2011 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/dtree/2012 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/dtree/2012 | 0.571204 | 0.571204 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/dtree/2012 | 16642 | 16642 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/dtree/2012 | 5 | 5 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/dtree/2012 | 13 | 13 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/dtree/2012 | 156 | 156 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/dtree/2012 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/dtree/2012 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/dtree/2013 | 210237 | 210237 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/dtree/2013 | 0.123342 | 0.123342 | 4.16334e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/dtree/2013 | 8244 | 8244 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/dtree/2013 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/dtree/2013 | 5 | 5 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/dtree/2013 | 99 | 99 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/dtree/2013 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/dtree/2013 | 0 | 0 | 0 | 1e-12 | yes |
| episode_rows: n episodes (optional) | light/iforest | 57802 | 57802 | 0 | exact | yes |
| episode_rows: episode index 0..n-1 (optional) | light/iforest | 57802 rows | 57802 rows match | 0 | exact | yes |
| episode_rows: start_window (optional) | light/iforest | 57802 rows | 57802 rows match | 0 | exact | yes |
| episode_rows: peak_window (optional) | light/iforest | 57802 rows | 57802 rows match | 0 | exact | yes |
| episode_rows: length_windows (optional) | light/iforest | 57802 rows | 57802 rows match | 0 | exact | yes |
| episode_rows: fa (optional) | light/iforest | 57802 rows | 57802 rows match |  | exact | yes |
| episode_rows: ta (optional) | light/iforest | 57802 rows | 57802 rows match |  | exact | yes |
| episode_rows: other_labeled (optional) | light/iforest | 57802 rows | 57802 rows match |  | exact | yes |
| episode_rows: n_events (scoreable events overlapped) (optional) | light/iforest | 57802 rows | 57802 rows match | 0 | exact | yes |
| episode_rows: subperiod (optional) | light/iforest | 57802 rows | 57802 rows match |  | exact | yes |
| episode_rows: year (optional) | light/iforest | 57802 rows | 57802 rows match | 0 | exact | yes |
| episode_rows: peak_stale (optional) | light/iforest | 57802 rows | 57802 rows match |  | exact | yes |
| episode_rows: top_peak_native rows available (cap) (optional) | light/iforest | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_native channel (optional) | light/iforest | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_occlusion rows available (cap) (optional) | light/iforest | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_occlusion channel (optional) | light/iforest | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_raw rows available (cap) (optional) | light/iforest | 57802 | 57802 | 0 | exact | yes |
| episode_rows: top_peak_raw channel (optional) | light/iforest | 57802 rows | 57802 rows match |  | exact | yes |
| episode_rows: top_peak_feature rows available (cap) (optional) | light/iforest | 57802 | 57802 | 0 | exact | yes |
| episode_rows: top_peak_feature channel (optional) | light/iforest | 57802 rows | 57802 rows match |  | exact | yes |
| E4_year_context valid_test_windows (optional) | light/iforest/2007 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/iforest/2007 | 0.0293046 | 0.0293046 | 4.16334e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/iforest/2007 | 2261 | 2261 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/iforest/2007 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/iforest/2007 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/iforest/2007 | 3432 | 3432 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/iforest/2007 | 16 | 16 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/iforest/2007 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/iforest/2008 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/iforest/2008 | 0.0160899 | 0.0160899 | 3.46945e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/iforest/2008 | 2919 | 2919 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/iforest/2008 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/iforest/2008 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/iforest/2008 | 48 | 48 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/iforest/2008 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/iforest/2008 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/iforest/2009 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/iforest/2009 | 0.133148 | 0.133148 | 2.77556e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/iforest/2009 | 8609 | 8609 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/iforest/2009 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/iforest/2009 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/iforest/2009 | 16343 | 16343 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/iforest/2009 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/iforest/2009 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/iforest/2010 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/iforest/2010 | 0.0930889 | 0.0930889 | 1.38778e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/iforest/2010 | 13960 | 13960 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/iforest/2010 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/iforest/2010 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/iforest/2010 | 234 | 234 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/iforest/2010 | 24 | 24 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/iforest/2010 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/iforest/2011 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/iforest/2011 | 0.0939165 | 0.0939165 | 6.93889e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/iforest/2011 | 14624 | 14624 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/iforest/2011 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/iforest/2011 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/iforest/2011 | 67 | 67 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/iforest/2011 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/iforest/2011 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/iforest/2012 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/iforest/2012 | 0.0727269 | 0.0727269 | 5.55112e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/iforest/2012 | 11717 | 11717 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/iforest/2012 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/iforest/2012 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/iforest/2012 | 9 | 9 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/iforest/2012 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/iforest/2012 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/iforest/2013 | 210237 | 210237 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/iforest/2013 | 0.0218943 | 0.0218943 | 7.97973e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/iforest/2013 | 3712 | 3712 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/iforest/2013 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/iforest/2013 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/iforest/2013 | 126 | 126 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/iforest/2013 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/iforest/2013 | 0 | 0 | 0 | 1e-12 | yes |
| episode_rows: n episodes (optional) | light/hgb | 47257 | 47257 | 0 | exact | yes |
| episode_rows: episode index 0..n-1 (optional) | light/hgb | 47257 rows | 47257 rows match | 0 | exact | yes |
| episode_rows: start_window (optional) | light/hgb | 47257 rows | 47257 rows match | 0 | exact | yes |
| episode_rows: peak_window (optional) | light/hgb | 47257 rows | 47257 rows match | 0 | exact | yes |
| episode_rows: length_windows (optional) | light/hgb | 47257 rows | 47257 rows match | 0 | exact | yes |
| episode_rows: fa (optional) | light/hgb | 47257 rows | 47257 rows match |  | exact | yes |
| episode_rows: ta (optional) | light/hgb | 47257 rows | 47257 rows match |  | exact | yes |
| episode_rows: other_labeled (optional) | light/hgb | 47257 rows | 47257 rows match |  | exact | yes |
| episode_rows: n_events (scoreable events overlapped) (optional) | light/hgb | 47257 rows | 47257 rows match | 0 | exact | yes |
| episode_rows: subperiod (optional) | light/hgb | 47257 rows | 47257 rows match |  | exact | yes |
| episode_rows: year (optional) | light/hgb | 47257 rows | 47257 rows match | 0 | exact | yes |
| episode_rows: peak_stale (optional) | light/hgb | 47257 rows | 47257 rows match |  | exact | yes |
| episode_rows: top_peak_native rows available (cap) (optional) | light/hgb | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_native channel (optional) | light/hgb | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_occlusion rows available (cap) (optional) | light/hgb | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_occlusion channel (optional) | light/hgb | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_raw rows available (cap) (optional) | light/hgb | 47257 | 47257 | 0 | exact | yes |
| episode_rows: top_peak_raw channel (optional) | light/hgb | 47257 rows | 47257 rows match |  | exact | yes |
| episode_rows: top_peak_feature rows available (cap) (optional) | light/hgb | 47257 | 47257 | 0 | exact | yes |
| episode_rows: top_peak_feature channel (optional) | light/hgb | 47257 rows | 47257 rows match |  | exact | yes |
| E4_year_context valid_test_windows (optional) | light/hgb/2007 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/hgb/2007 | 0.113447 | 0.113447 | 6.93889e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/hgb/2007 | 7626 | 7626 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/hgb/2007 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/hgb/2007 | 6 | 6 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/hgb/2007 | 3464 | 3464 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/hgb/2007 | 13 | 13 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/hgb/2007 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/hgb/2008 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/hgb/2008 | 0.169702 | 0.169702 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/hgb/2008 | 10568 | 10568 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/hgb/2008 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/hgb/2008 | 7 | 7 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/hgb/2008 | 89 | 89 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/hgb/2008 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/hgb/2008 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/hgb/2009 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/hgb/2009 | 0.629966 | 0.629966 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/hgb/2009 | 4522 | 4522 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/hgb/2009 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/hgb/2009 | 32 | 32 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/hgb/2009 | 16341 | 16341 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/hgb/2009 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/hgb/2009 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/hgb/2010 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/hgb/2010 | 0.902792 | 0.902792 | 1.11022e-16 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/hgb/2010 | 3120 | 3120 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/hgb/2010 | 9 | 9 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/hgb/2010 | 275 | 275 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/hgb/2010 | 1331 | 1331 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/hgb/2010 | 11 | 11 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/hgb/2010 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/hgb/2011 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/hgb/2011 | 0.951788 | 0.951788 | 1.11022e-16 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/hgb/2011 | 1982 | 1982 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/hgb/2011 | 13 | 13 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/hgb/2011 | 301 | 301 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/hgb/2011 | 6796 | 6796 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/hgb/2011 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/hgb/2011 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/hgb/2012 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/hgb/2012 | 0.799645 | 0.799645 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/hgb/2012 | 5303 | 5303 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/hgb/2012 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/hgb/2012 | 92 | 92 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/hgb/2012 | 4676 | 4676 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/hgb/2012 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/hgb/2012 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/hgb/2013 | 210237 | 210237 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/hgb/2013 | 0.312804 | 0.312804 | 5.55112e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/hgb/2013 | 14136 | 14136 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/hgb/2013 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/hgb/2013 | 12 | 12 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/hgb/2013 | 174 | 174 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/hgb/2013 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/hgb/2013 | 0 | 0 | 0 | 1e-12 | yes |
| episode_rows: n episodes (optional) | light/pca | 9007 | 9007 | 0 | exact | yes |
| episode_rows: episode index 0..n-1 (optional) | light/pca | 9007 rows | 9007 rows match | 0 | exact | yes |
| episode_rows: start_window (optional) | light/pca | 9007 rows | 9007 rows match | 0 | exact | yes |
| episode_rows: peak_window (optional) | light/pca | 9007 rows | 9007 rows match | 0 | exact | yes |
| episode_rows: length_windows (optional) | light/pca | 9007 rows | 9007 rows match | 0 | exact | yes |
| episode_rows: fa (optional) | light/pca | 9007 rows | 9007 rows match |  | exact | yes |
| episode_rows: ta (optional) | light/pca | 9007 rows | 9007 rows match |  | exact | yes |
| episode_rows: other_labeled (optional) | light/pca | 9007 rows | 9007 rows match |  | exact | yes |
| episode_rows: n_events (scoreable events overlapped) (optional) | light/pca | 9007 rows | 9007 rows match | 0 | exact | yes |
| episode_rows: subperiod (optional) | light/pca | 9007 rows | 9007 rows match |  | exact | yes |
| episode_rows: year (optional) | light/pca | 9007 rows | 9007 rows match | 0 | exact | yes |
| episode_rows: peak_stale (optional) | light/pca | 9007 rows | 9007 rows match |  | exact | yes |
| episode_rows: top_peak_native rows available (cap) (optional) | light/pca | 9007 | 9007 | 0 | exact | yes |
| episode_rows: top_peak_native channel (optional) | light/pca | 9007 rows | 9007 rows match |  | exact | yes |
| episode_rows: top_peak_occlusion rows available (cap) (optional) | light/pca | 9007 | 9007 | 0 | exact | yes |
| episode_rows: top_peak_occlusion channel (optional) | light/pca | 9007 rows | 9007 rows match |  | exact | yes |
| episode_rows: top_peak_raw rows available (cap) (optional) | light/pca | 9007 | 9007 | 0 | exact | yes |
| episode_rows: top_peak_raw channel (optional) | light/pca | 9007 rows | 9007 rows match |  | exact | yes |
| episode_rows: top_peak_feature rows available (cap) (optional) | light/pca | 9007 | 9007 | 0 | exact | yes |
| episode_rows: top_peak_feature channel (optional) | light/pca | 9007 rows | 9007 rows match |  | exact | yes |
| E4_year_context valid_test_windows (optional) | light/pca/2007 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/pca/2007 | 0.0174895 | 0.0174895 | 5.55112e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/pca/2007 | 1459 | 1459 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/pca/2007 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/pca/2007 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/pca/2007 | 1758 | 1758 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/pca/2007 | 23 | 23 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/pca/2007 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/pca/2008 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/pca/2008 | 0.0057064 | 0.0057064 | 1.30104e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/pca/2008 | 990 | 990 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/pca/2008 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/pca/2008 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/pca/2008 | 19 | 19 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/pca/2008 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/pca/2008 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/pca/2009 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/pca/2009 | 0.0744625 | 0.0744625 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/pca/2009 | 1665 | 1665 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/pca/2009 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/pca/2009 | 12 | 12 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/pca/2009 | 7751 | 7751 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/pca/2009 | 11 | 11 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/pca/2009 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/pca/2010 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/pca/2010 | 0.0118198 | 0.0118198 | 5.0307e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/pca/2010 | 1533 | 1533 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/pca/2010 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/pca/2010 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/pca/2010 | 38 | 38 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/pca/2010 | 3 | 3 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/pca/2010 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/pca/2011 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/pca/2011 | 0.00591705 | 0.00591705 | 7.1991e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/pca/2011 | 1110 | 1110 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/pca/2011 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/pca/2011 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/pca/2011 | 7 | 7 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/pca/2011 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/pca/2011 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/pca/2012 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/pca/2012 | 0.00560679 | 0.00560679 | 7.63278e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/pca/2012 | 1052 | 1052 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/pca/2012 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/pca/2012 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/pca/2012 | 4 | 4 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/pca/2012 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/pca/2012 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/pca/2013 | 210237 | 210237 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/pca/2013 | 0.0065117 | 0.0065117 | 4.33681e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/pca/2013 | 1198 | 1198 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/pca/2013 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/pca/2013 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/pca/2013 | 10 | 10 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/pca/2013 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/pca/2013 | 0 | 0 | 0 | 1e-12 | yes |
| episode_rows: n episodes (optional) | light/ae | 68273 | 68273 | 0 | exact | yes |
| episode_rows: episode index 0..n-1 (optional) | light/ae | 68273 rows | 68273 rows match | 0 | exact | yes |
| episode_rows: start_window (optional) | light/ae | 68273 rows | 68273 rows match | 0 | exact | yes |
| episode_rows: peak_window (optional) | light/ae | 68273 rows | 68273 rows match | 0 | exact | yes |
| episode_rows: length_windows (optional) | light/ae | 68273 rows | 68273 rows match | 0 | exact | yes |
| episode_rows: fa (optional) | light/ae | 68273 rows | 68273 rows match |  | exact | yes |
| episode_rows: ta (optional) | light/ae | 68273 rows | 68273 rows match |  | exact | yes |
| episode_rows: other_labeled (optional) | light/ae | 68273 rows | 68273 rows match |  | exact | yes |
| episode_rows: n_events (scoreable events overlapped) (optional) | light/ae | 68273 rows | 68273 rows match | 0 | exact | yes |
| episode_rows: subperiod (optional) | light/ae | 68273 rows | 68273 rows match |  | exact | yes |
| episode_rows: year (optional) | light/ae | 68273 rows | 68273 rows match | 0 | exact | yes |
| episode_rows: peak_stale (optional) | light/ae | 68273 rows | 68273 rows match |  | exact | yes |
| episode_rows: top_peak_native rows available (cap) (optional) | light/ae | 68273 | 68273 | 0 | exact | yes |
| episode_rows: top_peak_native channel (optional) | light/ae | 68273 rows | 68273 rows match |  | exact | yes |
| episode_rows: top_peak_occlusion rows available (cap) (optional) | light/ae | 20000 | 20000 | 0 | exact | yes |
| episode_rows: top_peak_occlusion channel (optional) | light/ae | 20000 rows | 20000 rows match |  | exact | yes |
| episode_rows: top_peak_raw rows available (cap) (optional) | light/ae | 68273 | 68273 | 0 | exact | yes |
| episode_rows: top_peak_raw channel (optional) | light/ae | 68273 rows | 68273 rows match |  | exact | yes |
| episode_rows: top_peak_feature rows available (cap) (optional) | light/ae | 68273 | 68273 | 0 | exact | yes |
| episode_rows: top_peak_feature channel (optional) | light/ae | 68273 rows | 68273 rows match |  | exact | yes |
| E4_year_context valid_test_windows (optional) | light/ae/2007 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/ae/2007 | 0.0207525 | 0.0207525 | 3.46945e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/ae/2007 | 1154 | 1154 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/ae/2007 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/ae/2007 | 3 | 3 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/ae/2007 | 1937 | 1937 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/ae/2007 | 16 | 16 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/ae/2007 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/ae/2008 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/ae/2008 | 0.00559255 | 0.00559255 | 4.33681e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/ae/2008 | 816 | 816 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/ae/2008 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/ae/2008 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/ae/2008 | 50 | 50 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/ae/2008 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/ae/2008 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/ae/2009 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/ae/2009 | 0.181778 | 0.181778 | 8.32667e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/ae/2009 | 10893 | 10893 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/ae/2009 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/ae/2009 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/ae/2009 | 16342 | 16342 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/ae/2009 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/ae/2009 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/ae/2010 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/ae/2010 | 0.168098 | 0.168098 | 2.77556e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/ae/2010 | 18575 | 18575 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/ae/2010 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/ae/2010 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/ae/2010 | 1255 | 1255 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/ae/2010 | 32 | 32 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/ae/2010 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/ae/2011 | 210240 | 210240 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/ae/2011 | 0.195072 | 0.195072 | 8.32667e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/ae/2011 | 20293 | 20293 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/ae/2011 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/ae/2011 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/ae/2011 | 31 | 31 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/ae/2011 | 1 | 1 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/ae/2011 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/ae/2012 | 210816 | 210816 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/ae/2012 | 0.14803 | 0.14803 | 0 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/ae/2012 | 15468 | 15468 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/ae/2012 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/ae/2012 | 4 | 4 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/ae/2012 | 26 | 26 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/ae/2012 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/ae/2012 | 0 | 0 | 0 | 1e-12 | yes |
| E4_year_context valid_test_windows (optional) | light/ae/2013 | 210237 | 210237 | 0 | exact | yes |
| E4_year_context flag_rate (optional) | light/ae/2013 | 0.00644986 | 0.00644986 | 8.93383e-17 | 1e-12 | yes |
| E4_year_context episodes (optional) | light/ae/2013 | 1074 | 1074 | 0 | exact | yes |
| E4_year_context episode_len_median (optional) | light/ae/2013 | 1 | 1 | 0 | 1e-09 | yes |
| E4_year_context episode_len_p90 (optional) | light/ae/2013 | 2 | 2 | 0 | 1e-09 | yes |
| E4_year_context episode_len_max (optional) | light/ae/2013 | 19 | 19 | 0 | exact | yes |
| E4_year_context multi_event_episodes (optional) | light/ae/2013 | 0 | 0 | 0 | exact | yes |
| E4_year_context stale_window_share (optional) | light/ae/2013 | 0 | 0 | 0 | 1e-12 | yes |
