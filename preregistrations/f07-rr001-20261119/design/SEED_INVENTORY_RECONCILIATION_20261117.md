# F07-RR-001: used-seed and derived-RNG inventory reconciled against the Drive-archive registry

Date/time: 2026-11-17 23:40 +03:00 (stamp corrected by the lead on 2026-11-18 from 23:41 to the file time 23:40:32)
Tool: Claude Code (Windows), protocol-writing subagent of the lead session
Model, if known: claude-opus-5-5
Operation ID: f07-rejection-recovery-b-mcc-20261117 (lead operation)
Finding: R1-07 (review1 disposition `q1-audit/rr001_protocol_review_20261117/REVIEW1_DISPOSITION.md`), protocol candidate V2

**Verdict.** The V1 recommendation (fresh block 21000-21599) is **not clean** once the inventory is completed: 18 integer-level
coincidences, all between fresh replicate seeds (100*s + r, used as scikit-learn `random_state` and `torch.manual_seed`) and
a numpy `default_rng` formula of the criticality analysis that V1 had not inventoried. None of them makes two numpy streams
identical, but V1 itself treated cross-purpose coincidences as disqualifying (block 5000-5399 "not chosen"). The
recommended fresh block is therefore **22000, 22001, ..., 22000+S-1 (AD-3)**, which has 0 collisions and 0 internal
coincidences for every S up to 650 (checked at S = 360 and S = 650). One new generator-seed block was found in the archive
(criticality generator seeds 200-209, V5 property pilot and two smoke folders); it does not touch either block.

## 1. Sources and method (read-only)

- Registry: read-only copy `<user-home>/AppData/Local/Temp/claude/f0b55ba19ac7a62d/0e8e880b-75c2-483e-b74e-f61536a7e3c2/scratchpad/EXPERIMENT_REGISTRY.csv`
  (SHA-256 1b2f1f14cce531065af3d88412d05276d482428f0d7b0916b3e96be3905c9448, 12,240 B, re-hashed in this round), the member
  `EXPERIMENT_REGISTRY.csv` of `G:/My Drive/YEDEK/EXPERIMENT_DATA/SCI-f07-telemetry_alarm_xai/experiments.zip`; 23 run rows.
- Archive: opened with Python `zipfile` (central directory, plus selected small text members read into memory). Nothing was
  extracted and nothing was written to G:. The archive lists 25,955 members in 46 top-level entries.
  Three read passes, scripts and outputs in the session scratchpad (ephemeral):
  (a) member names only, seed integers in file and folder names (`zip_names_only.py`, 0.4 s);
  (b) `RUN_MANIFEST.json`, `commands.md`, `STATUS.md`, `README.md` of the legacy, ESA, profile-ablation and pilot folders
  (`zip_read_some.py`); (c) seed statements in every small manifest/config/command/status/script member
  (`zip_seed_scan.py`, `zip_seed_summary.py`).
- Code: every RNG constructor in `code/*.py` and `code/esa_adb_mission1_arm/src/*.py` (grep for `default_rng`,
  `RandomState`, `random_state=`, `manual_seed`, `SeedSequence`), each multi-line call read in full.
- Check: `rr001_analysis.py --mode check-seed-block` (V2), which now tests every derived integer of a candidate block
  against (i) the generator-seed blocks, (ii) the explicit RNG integers and (iii) four affine RNG formulas by exact bounded
  search (`RNG_FORMULAS`, `formula_hits`; `code/rr001/rr001_analysis.py` lines 152-190).

## 2. Every registry run row

"In V2 inventory" refers to `USED_SEED_BLOCKS`, `used_rng_integers()`, `EXTRA_RNG_INTEGERS` and `RNG_FORMULAS` of
`code/rr001/rr001_analysis.py` V2.

| # | Registry run row | Zip folder (members) | Seeds and RNG integers stated in the run's files | In V2 inventory |
|---|---|---|---|---|
| 1 | 2026-06-11 primary_synthetic_openml_legacy | yes (15) | `RUN_MANIFEST.json` lists `results/raw/model_seed0-4_*`, `cross_seed0-4`: core seeds 0-4; OpenML `run_openml.py` `default_rng(100 + r)`, `random_state=r` | yes |
| 2 | 2026-06-15 second_transfer_benchmark_initial_legacy (KDD) | yes (86) | no seed statement in manifest/commands/status; code `run_second_transfer_benchmark.py` line 296 defaults to seeds 0-4 (`default_rng(seed)`, `random_state=seed`); the folder carries `run_openml.py` `100 + r` | yes (0-4 added as `EXTRA_RNG_INTEGERS`) |
| 3 | 2026-06-15 second_transfer_benchmark_audit_rerun_legacy | yes (85) | as row 2 | yes |
| 4 | 2026-06-24 opssat_transfer_benchmark | yes (15) | manifest key `seeds`; code default `0,1,2,3,4` (`run_opssat_transfer_benchmark.py` line 158); `default_rng(seed)`, `seed + 707` | yes |
| 5 | 2026-07-03 q1_fdr_priority_revision | yes (29) | derived outputs; `q1_audit_label_budget.py` `20260627 + seed*1009 + f` | yes |
| 6 | 2026-07-03 adaptive_gated_seed_expansion | yes (26) | core seeds 5-9 (status and interpretation text) | yes |
| 7 | 2026-07-28 cplus_statistics_recompute | yes (49) | manifest `"seeds": [0, 1, 2, 3, 4]`; `q1_audit_revision_stats.py --seeds 0-4` (`default_rng(20260624)`) | yes |
| 8 | 2026-07-28 opssat_signature_repair | yes (14) | manifest `"seeds": [0, 1, 2, 3, 4]`; command `--seeds 0,1,2,3,4` | yes |
| 9 | 2026-07-28 kdd_signature_stability_repair | yes (15) | no refit, no seed statement | yes (nothing new) |
| 10 | 2026-07-30 round_b_derived_evidence | yes (19) | derived from frozen artefacts | yes (nothing new) |
| 11 | 2026-08-26 criticality_uplift_discovery_v3b | yes (181) | member names seeds 0-9 | yes |
| 12 | 2026-08-26 criticality_heterogeneity_confirmation_v1_1 | yes (309) | member names seeds 10-29 | yes |
| 13 | 2026-08-26 criticality_manuscript_revision_v1 | yes (58) | none | yes (nothing new) |
| 14 | 2026-08-28 criticality_v5_discovery_r7_v4 | yes (1,181) | `commands.md` `--seeds 0-9 ... --null-draws 200`; member names 0-9 | yes |
| 15 | 2026-08-30 criticality_v5_confirmation_r7 | yes (2,278) | `commands.md` `--seeds 300-319 ... --null-draws 200`; member names 300-319 | yes |
| 16 | 2026-09-04 matched_information_inventory | yes (6) | derived, none | yes (nothing new) |
| 17 | 2026-09-04 vps matched_information | yes (91) | member names seeds 0-9 | yes |
| 18 | 2026-09-04 mta matched_information_verification | yes (88) | member names seeds 0-9 | yes |
| 19 | 2026-09-04 mta utility_construct_ablation | yes (95) | member names seeds 0-9 | yes |
| 20 | 2026-09-09 mta engineering_smoke | yes (170) | member names seed 0 | yes |
| 21 | 2026-09-20 mta fresh_internal_replication_v1 | yes, nested in `2026-09-19_local_fresh_preflight/` (6,635) | member and folder names seeds 1000-1039 | yes |
| 22 | 2026-09-26 esa_adb_mission1_arm | yes (717) | `RUN_MANIFEST.json`: `rep_seed = r`, r in {0,1,2}; `default_rng(1000*rep_seed + 7)`; code `esa_core.py` line 349 occlusion `default_rng(1000003*offset + 10007*replicate + 29)` with offsets 700001 and 1400009 (lines 48-49) | yes (occlusion formula added in V2) |
| 23 | 2026-09-26 profile_ablation | yes (12) | post hoc on the frozen seeds 1000-1039 inputs; no new seed | yes (nothing new) |

All 23 registry rows have a folder in the archive. No registry row states a generator seed outside the V1 inventory.

## 3. Archive folders that no registry row names

| Folder | Seeds found | In V1 inventory | V2 action |
|---|---|---|---|
| 2026-08-15 round_d_derived_evidence | seeds 0-4 (derived) | yes | none |
| 2026-08-22 visual_portfolio_revision; 2026-08-31 author_style_layout_revision; 2026-09-04 artifact_custody; 2026-09-05 fresh_driver | none | - | none |
| 2026-08-26 criticality_uplift_discovery, _v3 | 0; 0-9 | yes | none |
| 2026-08-28 criticality_v5_discovery_r7, _v2, _v3 | 0-9 | yes | none |
| **2026-08-28 criticality_v5_property_pilot, _property_pilot_r7** | **200-209** (member names, `metrics/property_pilot_v5.json`) | **no** | **added**: criticality block 200-209 |
| **_smoke_v5_seed200, _smoke_v5_seed201** | **200, 201** | **no** | covered by 200-209 |
| 2026-09-04 fresh_validation_candidate | `run_criticality_unit.py` formula; RNG constant `20260904` in `reference_snapshot/run_policies.py` | formula yes; constant no | formula in `RNG_FORMULAS`; the constant is **not** in the V2 code inventory (see section 6) |
| 2026-09-19 fresh_preflight (other subfolders) | 0 (producer tests, replay), 1000 (integration) | yes | none |
| 2026-09-20 mta_fresh_amendment | 1000-1039; plan text cites 10-29 and 300-319 | yes | none |
| 2026-09-09 mta_input.tar.gz, mta_results.tar.gz | nested archives, not opened | - | contents belong to row 20 (seed 0 in the downloaded copy) |

## 4. Derived RNG formulas that V1 did not inventory

| Formula (numpy `default_rng` unless stated) | Source | Parameter ranges used |
|---|---|---|
| 10000019*seed + 100003*model + 1009*scenario + 17*draw + {1, 2} | `criticality_analysis.py` 467-473, `criticality_analysis_v3.py` 955-961, `criticality_analysis_v4.py` 1053-1059 and 1111-1117 | criticality seeds; models 0-5; the three `SCENARIOS`; draws 0-199 (`--null-draws` default 200, archived commands use 200) |
| 70000027*seed + 700001*model + 7001*scenario + draw | `criticality_analysis.py` 488-493, `_v3.py` 979-984, `_v4.py` 1077-1082 | as above |
| 1000003*offset + 10007*replicate + 29 | `esa_adb_mission1_arm/src/esa_core.py` 349 | offsets 700001, 1400009; replicates 0-2 |
| 1000003*seed + 10007*replicate + 29 | `run_criticality_unit.py` 184 (already in V1, now a formula) | criticality seeds incl. 200-209; replicates 0-9 |
| `SeedSequence(seed).spawn(8)` | `criticality_generator.py` 167 | spawned child streams carry a spawn key and cannot equal an integer-seeded stream; no integer check needed |

The RNG streams of this arm itself use list entropies `[20261117, k, ...]` (bootstrap 101, negative controls 202, power 303,
first-alert occlusion 404, recompute subset 505, calibration 606), which cannot coincide with an integer-seeded stream.

## 5. Block check with the V2 inventory (`check-seed-block`, 2026-11-17)

| Candidate block | Collisions | Where the fresh integer feeds numpy `default_rng` | Internal | Verdict |
|---|---|---|---|---|
| 2000-2119 (REJECTION_RECOVERY 8(b)) | 91 | 55 (for example 2007 = `models.py` bootstrap of core seed 0 replicate 2) | 2 | rejected |
| 5000-5399 | 95 | 59 | 7 | rejected |
| 20000-20399 | 1 (20043 = `run_criticality_unit.py` seed 0 replicate 2; as in V1) | 1 | 0 | rejected |
| 21000-21599 (V1 recommendation) | 18 | 0 | 0 | rejected under the V1 practice (see below) |
| 21000-21359 (V1 AD-3 at S = 360) | 18 | 0 | 0 | rejected |
| **22000-22359** | **0** | 0 | **0** | **clean** |
| **22000-22649** | **0** | 0 | **0** | **clean** |

The 18 coincidences of the 21000 block are the replicate seeds 100*s + r (r = 0, 1, 2) of s = 21001, 21002, 21071, 21072,
21141 and 21142, which equal 70000027*0 + 700001*3 + 7001*scenario + draw for criticality seed 0, model index 3 (hgb),
scenarios 0-2. The fresh pipeline passes 100*s + r only to scikit-learn `random_state` and `torch.manual_seed`, the
criticality analysis to numpy `default_rng`; the generator families differ, so no stream is shared. V1 nevertheless
rejected 5000-5399 for internal cross-purpose coincidences of exactly this kind, and a reviewer cannot be expected to
re-derive generator families; a clean block costs nothing.

A step-100 scan of starts 19400-30000 with S = 650 (session scratch script `block_search2.py`, 28 s) found the first clean
start at 21800 and every start from 21800 to 25000 clean (the printed list was truncated after 25000). The internal
condition 97*s_max + 13 < 100*s_min holds for the 22000 block up to S = 680.

Command for the recommended block (rc 0, output "0 collisions ..., 0 internal derived collisions"):
`python -I -B -X utf8 code/rr001/rr001_analysis.py <project> --mode check-seed-block --seeds 22000-22649 --allow-seeds 22000-22649`.
Confirmatory mode runs the same check on the locked block before anything else (selftest: seed 21001 is refused with
"collides").

## 6. Open items for the lock

1. The RNG constant 20260904 of the archived `2026-09-04_local_fresh_validation_candidate/reference_snapshot/run_policies.py`
   is not in the V2 code inventory (found after the V2 code was frozen for the simulations of this round; adding it now would
   change the hash recorded in both result JSONs). It cannot collide with the recommended block: the derived integers of
   22000-22649 lie in [22000, 22649], [2134013, 2196966], [2200000, 2264902] and [2200000007, 2264902007], and 20260904 is
   in none of them. It must be added to `EXTRA_RNG_INTEGERS` in the FINAL copy.
2. The nested tarballs `2026-09-09_mta_input.tar.gz` and `2026-09-09_mta_results.tar.gz` were not opened.
3. The archive is the evidence source; the project-side `experiments/EXPERIMENT_REGISTRY.csv` cited by the ledger is still
   absent on this host (unchanged from V1).

2026-11-17 23:40 +03:00;Claude Code (Windows) protocol-writing subagent;claude-opus-5-5;f07-rejection-recovery-b-mcc-20261117
