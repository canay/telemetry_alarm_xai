# F07-RR-001 - Fault-type-conditional channel-evidence positive control on fresh seeds of the unchanged core generator: protocol FINAL CANDIDATE

Date/time: 2026-11-18 18:40 +03:00 (written; the stamp is read from the clock by `q1-audit/rr001_final_20261118/checks/build_final_protocol.py`)
Tool: Claude Code (Windows), FINAL writer lane of the lead session (`ai run`, session 9a994b96-7133-4d3a-a39a-219664a0aa83)
Model, if known: claude-opus-5-5[1m] / max
Operation ID: f07-rr001-final-20261118
Change ID: `MCC-F07-FAULT-TYPE-CONDITIONAL-20261117` (decision `ACCEPT_PREPARATION_ONLY`; `MD/_state/METHODOLOGY_CHANGE_LEDGER.md` entries 2026-11-17 21:40 and 2026-11-18 00:25, 09:40, 15:23, 17:12, 18:05)
Issue: ESWA-20261117-CONSTRUCTION-02 (P1); evidence item F07-RR-001 (`MD/09_audit_revision/new_evidence_plan.md` lines 180-211)
Supersedes: CANDIDATE V2 (`MD/02_design/rr001/F07_RR001_PROTOCOL_CANDIDATE_V2_20261117.md`, SHA-256 17c0f08ee04e001a3e42f2e1cab5f9552d59f72061d697d79b0269203076221f, unchanged), which superseded CANDIDATE V1 (SHA-256 d314a06299754cb16aa014ca15e8a6d3a205f16dabc0af08f6afb361ca88f8f3, unchanged)
Decisions: D38 (AD-1 to AD-11 as recommended in V2 section 16; author's words "Önerileri onaylıyorum") and D39 (pinned run environment; author's word "onay"), `MD/_state/DECISION_LOG.md` lines 2722-2771
Writer brief and round record: `q1-audit/rr001_final_20261118/FINAL_WRITER_PROMPT.md`; `q1-audit/rr001_final_20261118/FINAL_REPORT.md`

**Status: FINAL CANDIDATE.** The author decisions are recorded (D38, D39) and the pre-lock step E0a passed (section 12.5).
Not reviewed by G04, not approved for the lock, not locked (no `Protocol lock:` line exists for this change ID), not public.
No fresh generator seed was produced, no model was fitted on a fresh seed, and only the exploratory seeds 0-4 were read.
V2's science (hypotheses H1-H6, tolerances, estimand, inference, coverage rules, controls NC-1 to NC-3, kill criteria and
the outcome-to-claim map) is carried over unchanged; every former author-decision mark of V2 carries its D38 value. Every
number below is read from the cited file or produced by the scripts named in V2 (`code/rr001/rr001_analysis.py` V2,
`code/rr001/power_sim.py`, `code/rr001/calib_sim.py`; outputs `MD/02_design/rr001/power_sim_result_v2.json`,
`MD/02_design/rr001/calibration_result_v2.json`, `MD/02_design/rr001/SEED_INVENTORY_RECONCILIATION_20261117.md`), by E0a
(`q1-audit/rr001_e0a_20261118/`) or by the checks of this round (`q1-audit/rr001_final_20261118/`). The run uses the FINAL
copy of the analysis code, `code/rr001/final_candidate/rr001_analysis.py` (SHA-256 9e34d012801cae6ea46b2b8276527accab1daadb79a95a8c48d7ba81b50ed9bb; it differs from
V2's copy only in `DECISION_PROCEDURE`, `FIRST_ALERT_EXTENSION`, `FRESH_BLOCK` and one added `EXTRA_RNG_INTEGERS` entry,
`q1-audit/rr001_final_20261118/final_code.diff`); V2's `code/rr001/rr001_analysis.py` is the development copy only.

## Changes from V2

One line per change. The section-by-section table with short V2 and FINAL texts is
`MD/02_design/rr001/final_candidate/FINAL_CHANGES_FROM_V2.md`; the machine comparison is
`q1-audit/rr001_final_20261118/checks/final_vs_v2_protocol.diff` and `final_vs_v2_sections.json`. Sections and subsections
byte-identical to V2 (measured by the build script): 1, 3, 4, 8, 9.1, 12.4, 13, 14, 18, 19.

| # | Section | Change | Source |
|---|---|---|---|
| F-01 | header, status | FINAL CANDIDATE status; decisions D38 and D39; V2 superseded; FINAL code copy versus development copy | D38, D39, brief |
| F-02 | Changes | this table added; V2's table of changes from V1 kept and retitled | brief |
| F-03 | 0 | gate G-A closed by D38; new order: decisions and E0a, FINAL, G04 on FINAL, lock approval; reading basis of FINAL | D38; ledger entry 2026-11-18 09:40 |
| F-04 | 2 | the prior-art status (L-01) comes from G04 on FINAL and is recorded before the lock; E0a code disclosed | ledger 09:40; ledger 17:12 |
| F-05 | 5 | P0a also passed in E0a A1 with the pinned environment | ledger 18:05 (D39) |
| F-06 | 5.1 | AD-3 decided; archive constant 20260904 in the FINAL copy; central seed_disjointness runs D1-D4 and the FINAL check-seed-block cited | D38; SEED_DISJOINTNESS_TOOL_20261118.md; FINAL check |
| F-07 | 6 | AD-6 decided and executed (pinned environment, section 12.6) | D38, D39 |
| F-08 | 7 | AD-5 approved: extension files required (`FIRST_ALERT_EXTENSION = True`) | D38 (AD-5) |
| F-09 | 9.2 | `DECISION_PROCEDURE = "percentile_1_240"` in the FINAL copy; the recommendation became the decision | D38 (AD-11) |
| F-10 | 9.3 | the primary-family level stated at the decided procedure (1/240, rank 100) | D38 (AD-11) |
| F-11 | 9.4 | AD-1 decided (0.03 and 0.03); D38 carries the provenance note | D38 (AD-1) |
| F-12 | 9.5, 9.6 | AD-5 approved wording | D38 (AD-5) |
| F-13 | 9.7 | AD-11 decided | D38 (AD-11) |
| F-14 | 10 | P0a and P0b status from E0a in the pinned environment; selftest count of the FINAL copy (28/29, OI-3) | ledger 18:05; FINAL check |
| F-15 | 11 | AD-2 and AD-3 decided | D38 (AD-2, AD-3) |
| F-16 | 12 | rewritten for execution: 12.1 step status and run root; 12.2 measured runtime, host and ceilings; 12.3 Q-07; 12.5 E0a result and Q-01, Q-02, Q-04, Q-05, Q-06, Q-08, Q-09; new 12.6 pinned environment, freeze hash and recorded deviations; new 12.7 command lines with explicit ceilings (Q-10); new 12.8 E2; new 12.9 custody | ledger 17:12 and 18:05 (Q-01 to Q-10); D39; brief |
| F-17 | 15 | AD-8 decided (deferred) | D38 (AD-8) |
| F-18 | 16 | the decisions table carries the D38 values and where FINAL implements them | D38 |
| F-19 | 17 | the actual sequence from G04 to E7 | ledger 09:40; D38; D39; brief |
| F-20 | 20 | re-hashed; supervisor, extension, harness, FINAL copy, `pip_freeze.txt`, `platform.json` and the measurement added; V2 analysis copy marked development-only | measured by the build script |
| F-21 | 21 | status of each V2 risk at FINAL | E0a; D38; D39; FINAL checks |
| F-22 | 22 (new) | open items for G04 | this round |

## Changes from V1 to V2 (carried from V2)

| Finding | What V2 changes | Sections |
|---|---|---|
| R1-01 (P0) | REVERSE is a descriptive label only (two-sided 95% interval, outside the confirmatory family). The decision procedure is chosen by a calibration study of the exact final procedure (B = 24,000, the analysis multiplicity matrix) at S = 120, 240, 360 (plus 480, 600 for the main model and JS90) under the main variance model and the stress scenarios, with per-hypothesis and family-wise boundary rejection and binomial 95% Monte Carlo intervals; four candidate procedures implemented with exact decisions | 9.2, 9.3, 9.7, 13, 16 (AD-11) |
| R1-02 (P0) | Margin text rewritten: 0.03 is an explicitly chosen ranking-scale tolerance; no first-channel reading; no equivalence wording; the "0.09" remark corrected; provenance disclosure kept; 1/22 in the simulated margin grid | 8, 9.4, 11 |
| R1-03 (P0) | Objective rephrased to what b1 can test; named list of what it cannot establish; outcome map rewritten (conditional, detector-averaged claims; NOT_SUPPORTED = not demonstrated; no between-type interaction; no fault-mix explanation) | 1, 3, 13 |
| R1-04 (P1) | Fixed five-detector primary target; coverage failure of any of the five gives INCONCLUSIVE_COVERAGE; a resample in which a primary detector has no event is undefined, sits at -inf (lower) or +inf (upper), counted and reported; its frequency simulated | 9.1, 9.2, 9.5, 11; AD-10 |
| R1-05 (P1) | Main variance model J resamples physical events jointly across detectors within seed and fault type; V1 model MA kept as sensitivity; MB80/MB90 replaced by stress scenarios JS80/JS90 without assurance language; power recomputed at 0.06, 0.05, 0.045, 0.04 with Monte Carlo standard errors | 11; AD-2 |
| R1-06 (P1) | The required detector count is the family size (5 primary, 1 detector-specific) in every mode; the detector-specific family executes | 9.3; code |
| R1-07 (P1) | Confirmatory mode enforces the full seed and derived-RNG check, mandatory feature checkpoints, bitwise feature recomputation, a frozen input/code manifest, ledger-backed exclusions, complete replicate arrays and full detection-vector reconstruction; the used-seed inventory is reconciled against every run of the Drive-archive registry; the fresh block moves to 22000 | 5.1, 9.5, 10 (P1), 12, 17; AD-3 |
| R1-08 (P1) | First-alert native AND occlusion contrasts implemented; a missing extension file gives INVALID_COMPLETENESS (no silent drop); the frozen flat `src/` layout imports only from its own folder | 7, 9.6, 12.3; code |
| R1-09 (P2) | The Student-t sensitivity is replaced by a seed-influence (leave-one-seed-out jackknife) t bound for the ratio estimator; the 1/440 conversion is written into the formula | 9.1, 9.2, 9.6 |
| R1-10 (P1) | New pre-lock step E0a: supervisor, failure taxonomy, retry limits, resource ceilings, exclusion evidence, interruption and resume test on seeds 0-4 in a scratch root, acceptance tests; the lock is recorded only after E0a passes | 12.1, 12.4, 12.5, 17; AD-7 |
| L-01 | Prior-art status pending (G04 review), disclosure of the preparation-only code | 2 |
| L-02 | NC-3 coverage failure is UNEVALUABLE, not a pass | 10 |
| L-03 | The 624 positive-control observations are event-detector records across six detectors, not 624 independent physical events | 10 |
| L-04 | AD-1, AD-2 and AD-11 stay author decisions; the recommendations are written beside them | 16 |

## 0. Authority, gates and reading basis

- Authority: author decision D37 ("b ile ilerle", `MD/_state/DECISION_LOG.md`) for this arm, recorded under the change ID
  above as preparation only; D38 (2026-11-18, "Önerileri onaylıyorum") approved AD-1 to AD-11 as recommended in V2 section 16
  and authorised E0a and this FINAL candidate; D39 (2026-11-18, "onay") approved the download of the pinned run environment
  of AD-6 and the E0a re-run of A1 and A8 with it. Fresh-seed generation, the protocol lock, the public preregistration and
  confirmatory execution are not authorised by D37-D39; each keeps its own gate.
- Human gates: (G-A) author decisions AD-1 to AD-11, closed by D38 (section 16); (G-B) the author's lock approval
  (F07-RR001-PROTOCOL-LOCK-20261117) and then the protocol lock record; (G-C) the public preregistration write; (G-D) launch
  of the fresh run.
- Order (ledger entry 2026-11-18 09:40, which replaced V2's order): author decisions and E0a first, then this FINAL
  candidate, then the G04 gate decision on FINAL (claude-fable-5-2 / max, after 2026-11-20 22:59 +03:00) with the prior-art
  status of L-01, then the author's lock approval. If G04 asks for a change to any AD value, the author is asked again before
  the lock (D38).
- Read for V2 (in addition to V1 section 0): the disposition and the Codex report (complete); V1 and its two scripts
  (complete); central `STUDY_DESIGN_AND_EXPERIMENTS.md` sections Design Lock, Kill Criteria, Metrics/Statistics/Inference,
  Multi-Seed And Repeat Protocol, Experiment Execution, Mandatory Durability Preflight; central
  `EXPERIMENT_DURABILITY_AND_RECOVERY.md` sections 1-5, 8, 8.1, 10, 12, 13; `code/common.py`, `run_unit.py`, `models.py`,
  `telemetry_generator.py`, `driver.sh`; the registry copy and the Drive archive (read-only, section 5.1).
- Read for FINAL: the capsule `MD/_state/context_capsule_f07_20261118_final.json` and every file it mandates (list and last
  lines in `q1-audit/rr001_final_20261118/FINAL_PROGRESS.md`), V2 and the V2 analysis code (complete), D38-D39, the
  2026-11-18 entries of this change ID, `q1-audit/rr001_e0a_20261118/E0A_REPORT.md`, the pinned-environment records
  `pip_freeze.txt`, `platform.json` and `measure_pinned.json`, `MD/02_design/rr001/SEED_DISJOINTNESS_TOOL_20261118.md`, and
  of the supervisor only its `--help` output and the bounded lines named in section 12.7.

## 1. Objective, what b1 can and cannot establish, central claim

**Objective.** Test prospectively, on never-used seeds of the unchanged core generator, whether the fixed comparison of the
paper (identical detected events, identical peak windows, channel-ranking AUROC against the injected fault channels,
averaged with equal weights over the five primary detectors) can register an advantage of native channel explanations
over this particular explanation-free feature-deviation mass for the two level-preserving fault types (coupling break,
stuck sensor), and whether the deviation mass is not worse than native explanations by more than a chosen tolerance for
the four marginal-shift types (bias, drift, dropout, thermal runaway). A successful prospective replication would answer
one allegation only: that this evaluation procedure necessarily favours the deviation comparator or cannot distinguish
the two kinds of channel evidence within this generator.

**What b1 cannot establish** (and the protocol, the paper and the response letter must not claim):

1. independence from the author's generator: channel-aligned features, the selected injections and their labels share one
   construction, and fresh seeds test repeatability within that construction only;
2. physical realism of the injected faults;
3. transfer to spacecraft operations or to real telemetry (b2 is a separate arm);
4. explanation faithfulness or causal localization;
5. a relational, temporal or any other mechanism behind a difference (section 4);
6. anything about the construction-level policy and utility contrasts of the other evidence layer (criticality profiles,
   decision layer).

The construction objection is therefore answered only in the narrow sense of the objective; points 1-6 remain open.

**Central claim if H1-H6 are all SUPPORTED** (wording limits in section 13): on S fresh seeds of the unchanged generator,
averaged over the five primary detectors and over each detector's detected events, native explanations ranked the injected
fault channels higher than the feature-deviation mass by more than 0.03 AUROC for coupling breaks and stuck sensors, and the
feature-deviation mass was not worse than native explanations by more than 0.03 AUROC for bias, drift, dropout and thermal
runaway.

**Status of the hypothesis.** The fault-type pattern is a post hoc observation on seeds 0-4
(`MD/09_audit_revision/REJECTION_RECOVERY_ESWA_20261117.md` section 5A, lines 71-92). Here it is a hypothesis only. Seeds
0-4 serve as design data (variance models, calibration, positive control) and never as confirmatory evidence. b1's
expected advantage remains a hypothesis generated from exploratory data; P0 is a computational reproduction control, not
independent evidence that explanations ought to win.

## 2. Closest work, falsifiable difference and prior-art status

Closest records in the project notes (not a systematic review): Garg et al., IEEE TNNLS 2022
(`MD/01_literature/closest_prior_work.md` lines 83-88; `MATCHED_INFORMATION_PRIOR_ART_20260904.md` line 20); Jacob et al.,
Exathlon, PVLDB 2021 (`closest_prior_work.md` lines 92-99; `MATCHED_INFORMATION_PRIOR_ART_20260904.md` line 19); ESA-ADB
(ESA protocol candidate lines 76-79). These are V1's citations, unchanged.

**One-sentence falsifiable difference.** Whereas the closest records evaluate channel rankings or explanations in aggregate
against labels or against simple channel-wise scores, this arm preregisters, before any fresh data exist, fault-type-specific
superiority tolerances (coupling, stuck) and non-inferiority tolerances (bias, drift, dropout, runaway) for a native
explanation against an explanation-free deviation mass scored on the same detected events and peak windows, and a claim is
not demonstrated for a fault type when the calibrated whole-seed bound does not clear that type's tolerance.

Novelty boundary (Codex consult section 6, line 90): fault stratification is not novel by itself; the value lies in a
reproducible, prespecified test of when native explanations add channel evidence beyond a deviation mass in this generator.

**Prior-art status (L-01).** STUDY_DESIGN "Experiment Execution" requires the status `worth_testing`,
`reproduction_target` or an approved negative-result verification before experiment code runs on fresh data. The status
is not yet recorded: the G04 review of this FINAL candidate on claude-fable-5-2 / max returns it and the lead records it in
`MD/01_literature/closest_prior_work.md` before the lock (section 17). Disclosure: the preparation code of V1 and V2 (analysis of the
exploratory seeds 0-4 only) was written under the `ACCEPT_PREPARATION_ONLY` scope before that status line existed; no
experiment code on fresh data was run. The E0a code (`rr001_supervisor.py`, `run_unit_first.py`, `e0a_harness.py`) ran
under D38 on seeds 0-4 in scratch roots only; no fresh seed was touched.

## 3. Research question

**RQ-RR1.** On fresh seeds of the unchanged core generator, averaged over the five primary detectors and over each
detector's detected events, for which of the six injected fault types does a detector's native channel explanation rank
the injected fault channels higher than the explanation-free feature-deviation mass by more than the tolerance, on
identical detected events and peak windows, and for which is the deviation mass not worse than the native explanation by
more than the tolerance?

## 4. Fault classes by mechanism

Unchanged from V1 section 4 (source `code/telemetry_generator.py`, SHA-256 in section 20; Supplementary Table S1).

| Type | Injection | Marginal signature | Other changes | Stratum |
|---|---|---|---|---|
| bias | additive step of +-(3-6) training SD on one channel for 30-100 samples (lines 133-134) | level shift | none | marginal shift |
| drift | linear ramp to +-(3-8) SD at event end over 80-200 samples, channels {0,2,3,4,5,6,7,8,11} (lines 135-137) | growing level shift | slope | marginal shift |
| dropout | about 60% of samples set to the sensor floor for 10-40 samples (lines 130-132; floors line 42) | range violation | window SD rises | marginal shift |
| thermal runaway | exponential rise of (4-8) SD on temperature channel {4,6,11} plus (2-4) SD on its coupled channel {3,1,9} for 60-120 samples (lines 142-148); two-channel fault set | level shift on two channels | slope | marginal shift |
| coupling break | segment of channel {2,3,5,6,8,11} replaced by an AR(1) path (phi 0.97) rescaled to the segment's own mean and SD over 60-150 samples (lines 138-141) | level and spread over the event preserved by construction | co-movement with physical drivers broken AND own orbital dynamics replaced | level-preserving |
| stuck sensor | channel frozen at its onset value for 20-80 samples (lines 128-129) | level typical (onset value) | within-window SD, slope and start-to-end delta collapse to zero | level-preserving |

"Stuck" is not called relational, and "coupling" is not purely relational (section 4 of V1). The strata are fault TYPES
defined by the injection code. This arm does not test which mechanism produces any difference.

Design-data context (seeds 0-4, exploratory; `calibration_result_v2.json` -> `design_run_seeds_0_4`): the detector-balanced mean AUROC of the raw-deviation mass, which sees only marginal level, is 0.522 for coupling and 0.476 for stuck, against 0.835-0.995 for the four marginal-shift types, which is what the construction implies.

## 5. Data generation

- Generator: `code/telemetry_generator.py`, unchanged (SHA-256 in section 20). The decision-experiment generator that rescales
  the fault perturbations (supplement line 112) is **not** used.
- Command for one seed, run inside the run folder's `src/` (byte copies): `python telemetry_generator.py <seed>`, which writes
  `../data/telemetry_seed<seed>.npz` (lines 169-173).
- Per seed: 60 nominal training, 30 nominal validation, 130 labelled training and 130 labelled test orbits; 36 test events, 6
  per type (an event is dropped only if 300 placement attempts fail, lines 119-125); replicate model seeds 100*seed + r.
  Unchanged. On seeds 0-4 every seed has 6 injected events of every type (`power_sim_result_v2.json` ->
  `variance_model.per_stratum.<type>.injected_per_seed`).
- **P0a, generator reproduction (PASSED on this host, 2026-11-17, V1 run; PASSED again in E0a A1 with the pinned run
  environment, 2026-11-18: generator arrays of seeds 0-4 bit-identical, 5/5).** Repeated at E2 in the run environment.

### 5.1 Fresh seed block and its disjointness (AD-3; R1-07)

The used-seed and derived-RNG inventory was reconciled against all 23 run rows of the Drive-archive registry and against
the run files inside the archive (read-only; `SEED_INVENTORY_RECONCILIATION_20261117.md`). Generator seeds in use:

| Block | Use | Source |
|---|---|---|
| 0-4 | core generator, published five-seed experiment | `code/driver.sh`; `data/telemetry_seed0-4.npz`; registry row 1 |
| 5-9 | core generator, exploratory seed expansion | `data/telemetry_seed5-9.npz`; registry row 6 |
| 0-9 | criticality generator, discovery | registry rows 11, 14 |
| 10-21, 10-29 | criticality generator, V3 and V4 confirmation | `code/confirmatory_analysis_v3.py`, `code/run_confirmation_v4.py`; registry row 12 |
| **200-209** | **criticality generator, V5 property pilot (new in V2)** | archive folders `2026-08-28_local_criticality_v5_property_pilot(_r7)`, `_smoke_v5_seed200`, `_smoke_v5_seed201` (no registry row) |
| 300-319 | criticality generator, V5 confirmation (endpoints never opened) | registry row 15 |
| 1000-1039 | criticality generator, fresh internal replication (MTA) | registry rows 21, 23 |

Derived RNG integers are checked both as explicit integers and, new in V2, through four affine RNG formulas by exact bounded
search (`rr001_analysis.py` `RNG_FORMULAS`, `formula_hits`): the criticality-analysis null/control formula
10000019*seed + 100003*model + 1009*scenario + 17*draw + {1,2}, the utility-permutation formula 70000027*seed + 700001*model
+ 7001*scenario + draw, the ESA occlusion formula 1000003*offset + 10007*replicate + 29 and the criticality-unit formula
1000003*seed + 10007*replicate + 29.

Results of `rr001_analysis.py --mode check-seed-block` with the V2 inventory (reconciliation section 5):

| Candidate block | Collisions | Internal | Verdict |
|---|---|---|---|
| 2000-2119 | 91 | 2 | rejected |
| 5000-5399 | 95 | 7 | rejected |
| 20000-20399 | 1 (20043) | 0 | rejected |
| 21000-21599 (V1 recommendation) | 18 (replicate seeds of 21001, 21002, 21071, 21072, 21141, 21142 equal utility-permutation `default_rng` integers of criticality seed 0, model index 3) | 0 | rejected |
| **22000-22359 and 22000-22649** | **0** | **0** | **recommended** |

Decision (**D38, AD-3**): fresh block = 22000, 22001, ..., 22599 (22000+S-1 with S = 600, AD-2); the block was checked clean for every
S up to 650. The 18 coincidences of the V1 block pair a scikit-learn/torch seed with a numpy `default_rng` seed, so no
stream is shared; V1 nevertheless rejected cross-purpose coincidences (5000-5399), and a clean block costs nothing. One
archive-only RNG constant (20260904, `reference_snapshot/run_policies.py`) was not in the V2 code inventory; it cannot
collide with the 22000 block (reconciliation section 6) and is in `EXTRA_RNG_INTEGERS` of the FINAL copy. Every new RNG stream of this arm
uses list entropy `[20261117, k, ...]`.

FINAL checks of the block: the central `seed_disjointness.py check` runs D1-D4 over the variable domains this project used
were clean, each with its own positive control (`MD/02_design/rr001/SEED_DISJOINTNESS_TOOL_20261118.md`, SHA-256
17cce6d53bf21b326c2bb78f9c1ae7666db29dec4f7585f3542667c6f3b56707). With the FINAL copy from a flat `src/` and the pinned interpreter,
`rr001_analysis.py --mode check-seed-block --seeds 22000-22599 --allow-seeds 22000-22599` reported 0 collisions and 0
internal derived collisions (rc 0); in the same series the known block 21000-21599 gave its 18 collisions (positive control)
and the integer 20260904 was reported with the new archive-constant label (`q1-audit/rr001_final_20261118/logs/check_seed_block.log`).

## 6. Detectors and frozen configurations

Unchanged from V1 section 6: unchanged `code/models.py`, `code/run_unit.py`, `code/common.py`; Supplementary Table S2
configurations; three replicates per seed (model seeds 100*seed + r; training-window bootstrap
`default_rng(1000*rep_seed + 7)`); threshold = 0.99 quantile of the ensemble-mean nominal validation scores; detection when at
least one overlapping window has an ensemble-mean test score strictly above the threshold; peak window = argmax of the
ensemble-mean test score among the event's windows (first index on ties) (`run_unit.py` lines 53-66, 83-88). Primary
detectors LR, IF, HGB, PCA, AE; DT a descriptive sensitivity, never decisive. **Models are refitted on each fresh seed**
(`run_unit.py` lines 54-58); the original fitted models are not transferred.

Environment (AD-6): the original five-seed experiment recorded Python 3.12.12, numpy 2.3.5, scipy 1.17.1, scikit-learn
1.8.0, matplotlib 3.10.8, torch 2.10.0, shap 0.50.0 (`results/versions.txt`); this host has Python 3.12.7, numpy 2.3.5, scipy
1.18.0, scikit-learn 1.9.0, torch 2.11.0+cpu, shap 0.52.0 (V1 record). Decision (D38, AD-6) and execution (D39): a dedicated environment
pinned to `results/versions.txt`, gated by P0b. Reference-adequacy rule: unchanged from V1 (the P0b refit of seed 0,
`pilot_only`).

FINAL: the pinned environment exists under D39 and P0b passed in it in E0a (A1); interpreter, versions, freeze hash and the
recorded deviations (torch build label, floating-point differences of score and attribution arrays, platform) are in
section 12.6.

## 7. Channel masses and windows

At the peak window of each detected event, identical for all masses: **native** (replicate mean of `att_nat`, TeX
`eq:channel-attr`), **occlusion** (replicate mean of `att_occ`), **feature** (sum over the four window statistics of the
absolute train-standardized feature value, TeX `eq:observable-deviation`, b^feat), **raw** (window mean of
|(x - mu_train)/sigma_train|, exactly as `make_table8_modelfree_salience.py`, without the 10^-9 of the TeX equation; no
channel has zero training SD). V2 validation (R1-07): the replicate arrays of every detected event must be complete and
finite (all three replicates) and every undetected event all-NaN, otherwise INVALID_COMPLETENESS; the replicate mean is then
the plain mean (the code keeps `nanmean` to stay bit-identical to `run_unit.attr_eval`). The recomputed test features must
equal the stored feature unit bit for bit (`np.array_equal`), otherwise INVALID_FEATURE_RECOMPUTE (seeds 0-4: maximum
absolute difference 0).

**First-alert window** (sensitivity, section 9.6): the first window, by start index, among the event's overlapping windows
whose ensemble-mean score exceeds the threshold. Feature and raw masses are computed from the data; native and occlusion
attributions at that window come from the in-process extension (section 12.3; AD-5). V2 (R1-08): AD-5 is approved (D38;
`FIRST_ALERT_EXTENSION = True` in the FINAL copy), so the
extension file of every model unit is required (missing file: INVALID_COMPLETENESS); a partially present set of extension
files is INVALID_COMPLETENESS in every mode; no event is dropped silently. On seeds 0-4 the first-alert window equals the
peak window in 3-29% of events per type (design run).

## 8. Per-event metric

AUROC_j(v) is TeX eq. `eq:esa-auroc` (lines 323-328) with C = 12 and fault set F_j = primary channel plus the recorded
secondary channel (thermal runaway: the coupled channel; all other types: one channel). A pair with equal stored masses
counts 1/2. Because |F_j| is 1 or 2, every AUROC_j is k/440 for an integer k, so all sums are exact integers. For a
single-channel fault AUROC_j is (number of non-fault channels ranked below the fault channel, ties 1/2)/11, so one rank
position of the fault channel is 1/11 = 0.0909; for a two-channel fault one fault/non-fault pair order is 1/20 = 0.05. Chance
is 0.5 for every |F_j|. Paired per-event difference: d_j(A-B) = AUROC_j(A) - AUROC_j(B), same event, same window. An AUROC
difference can come from a rank change at any position, not only at rank 1.

## 9. Estimands, aggregation and inference

### 9.1 Cells and estimand (R1-04, R1-09)

Cell (s, t, m): the detected test events of type t in seed s for detector m. N(s,t,m) is the sum of d_j in units of 1/440
(integers) and n(s,t,m) the event count.

- Detector-specific estimand mu(t,m) = E[N(s,t,m)] / (440 E[n(s,t,m)]), estimated by
  mu_hat(t,m) = (1/440) * sum_s N(s,t,m) / sum_s n(s,t,m).
- **Primary estimand** theta(t) = (1/5) * sum over the FIVE fixed primary detectors m in {LR, IF, HGB, PCA, AE} of mu(t,m)
  (AD-10). No detector is ever dropped or added: if any of the five fails the coverage rule (section 9.5) the hypothesis
  is INCONCLUSIVE_COVERAGE, never evaluated on fewer detectors.
- What the estimand is: a detector-averaged, conditional ranking quantity. Each detector contributes the mean over its own
  detected events (seeds weighted by their detected-event counts within the detector), and the five detector-conditional
  populations are averaged with equal weights. It is not performance on all injected events, and not performance on one
  common event set across detectors.
- Event-weighted pooling (the layout of REJECTION_RECOVERY section 5A) is descriptive only (dropout changes sign between
  the two aggregations on seeds 0-4: event-weighted feature minus native -0.0076, detector-balanced +0.0122).

### 9.2 Inference unit, bootstrap, undefined resamples and exact arithmetic (R1-01, R1-04, R1-09)

- **The seed is the inference unit.** Detectors and events within a seed share the nominal streams, the event schedule and
  the fits. "Inference unit" does not mean equal point-estimate weight per seed (section 9.1).
- Whole-seed bootstrap: B = 24,000; multiplicity matrix `default_rng([20261117, 101]).integers(0, S, (24000, S))` counted per
  row (`rr001_analysis.seed_multiplicities`), shared by all contrasts. A resample statistic is the fixed-family balanced
  ratio estimator.
- **Undefined resamples (R1-04).** A resample in which ANY of the five primary detectors (for a detector-specific contrast:
  the one detector) has no event of the stratum is undefined. It sits at minus infinity for every lower bound and at plus
  infinity for every upper bound, and the count `resamples_undefined` is reported with every bound. Its simulated frequency
  at the candidate seed counts is in section 11.
- **Decision procedures (R1-01, AD-11).** Four candidates are implemented with exact decisions
  (`rr001_analysis.PROCEDURES`; `DECISION_PROCEDURE` is set only in the FINAL copy, where it is `"percentile_1_240"`, D38 AD-11):
  - `percentile_1_120`: one-sided percentile lower bound, the k-th smallest of the 24,000 resample statistics, k = 200
    (level 0.05/6 = 1/120).
  - `percentile_1_240`: the same at level 1/240, k = 100 (every family's level halved: detector family 1/1200, k = 20).
  - `jackknife_t_1_120`: seed-influence t bound, LB = theta_hat - t_{S-1}(1 - 1/120) * sqrt(V_J), with
    theta_(-s) the fixed-family estimate without seed s and V_J = ((S-1)/S) * sum_s (theta_(-s) - mean)^2; the t quantile
    is a rational rounded up to 1e-9.
  - `studentized_1_120`: whole-seed bootstrap-t, LB = theta_hat - T_(B+1-k) * se_hat with k = 200, T_b = (theta_b -
    theta_hat)/se_b, se from the seed-level linearisation of the balanced ratio estimator.
  The calibration study (section 9.7) selected the procedure; the author approved `percentile_1_240` (D38, AD-11).
- **Descriptive two-sided 95% interval** of every contrast: percentile ranks 600 and 23,401 (always percentile).
- **Exact decisions.** Estimates and order statistics are exact rationals (floats only locate candidates within 1e-9 before
  exact resolution). Every decision compares exact rationals; a bound equal to its threshold does **not** pass (strict
  ">"); coverage counts use ">="; the negative-control bands are inclusive. The jackknife-t decision is exact against the
  rounded-up rational quantile (L > 0 and L^2 > q^2 V_J); the studentized decision is exact by counting the resamples with
  T_b >= T*, each comparison by signs and squares. The attainable-value grid of per-event values is 1/440; the tie scan
  covers every bound the code computes, and the code makes no other threshold comparison (central rule
  AD-20261102T182522411687Z-c1af62740f4a).
- **Sensitivity bound, never decisive (R1-09):** the seed-jackknife t bound beside every percentile or studentized decision
  (or the 1/120 percentile bound beside a jackknife decision). It replaces V1's Student-t on seed-level cell means, which
  estimated a different quantity.
- Paired-reference matching: native and feature masses share event, window, seed, data and fit; there is no cross-seed
  reference.

### 9.3 Primary hypotheses and labels (AD-1, AD-11)

| ID | Stratum | Contrast | Threshold | Supported iff |
|---|---|---|---|---|
| H1 | coupling break | theta(coupling), native - feature | +delta_S = +0.03 | decision bound > +0.03 |
| H2 | stuck sensor | theta(stuck), native - feature | +delta_S = +0.03 | decision bound > +0.03 |
| H3 | bias | theta(bias), feature - native | -delta_NI = -0.03 | decision bound > -0.03 |
| H4 | drift | theta(drift), feature - native | -0.03 | decision bound > -0.03 |
| H5 | dropout | theta(dropout), feature - native | -0.03 | decision bound > -0.03 |
| H6 | thermal runaway | theta(runaway), feature - native | -0.03 | decision bound > -0.03 |

Confirmatory labels (central rule AD-20261003T154012081452Z-3b7ed8f76ed8): SUPPORTED; NOT_SUPPORTED;
INCONCLUSIVE_COVERAGE (section 9.5); INVALID_* (section 10). **REVERSE is descriptive only (R1-01):** the label
REVERSE_DESCRIPTIVE is attached when the two-sided 95% interval lies entirely beyond the opposite threshold (H1-H2: upper
< 0, the feature mass ranked better; H3-H6: upper < -0.03, the feature mass ranked worse by more than the tolerance). It is
reported with its estimate and interval, is outside the confirmatory family, and carries no error-rate claim. The decision
artifact keeps the estimate, its direction, the decision bound and procedure, the threshold, the two-sided interval, the
sensitivity bound and the undefined-resample count.

Multiplicity:

- Primary family H1-H6: Bonferroni over six one-sided tests at the calibrated procedure (level 1/120, or 1/240 for
  `percentile_1_240`); under the decided procedure `percentile_1_240` (D38, AD-11) each H1-H6 decision bound is the
  rank-100 order statistic of the 24,000 resample statistics (level 1/240), and its family-wise error is calibrated in
  section 9.7.
- Secondary family S-OCC1-6: the same six contrasts with occlusion in place of native, same thresholds and procedure,
  separately adjusted. It cannot change an H1-H6 verdict and does not share a single 5% guarantee with H1-H6 (AD-4).
- Detector-specific family (6 types x 5 primary detectors): Bonferroni 0.05/30 = 1/600 (1/1200 under
  `percentile_1_240`), descriptive. V2 (R1-06): each contrast has a one-detector family and requires that one detector's
  coverage; it executes in every mode (selftest: 30/30 on seeds 0-4). It can neither create nor rescue a stratum claim.
- Everything else is descriptive.

### 9.4 Margin justification (AD-1, decided by D38; R1-02)

Decision (D38, AD-1): delta_S = delta_NI = 0.03 AUROC, an **explicitly chosen ranking-scale tolerance**.

1. **Scale.** For a single-channel fault one rank position of the fault channel is 1/11 = 0.091 AUROC, so 0.03 is about one
   third of a mean rank position (0.03 x 11 = 0.33) under untied ranks. For the two-channel runaway faults one
   fault/non-fault pair order is 1/20 = 0.05, so 0.03 is 0.6 of one pair order (0.6 of one rank position of one of the two
   fault channels). The tolerance is a statement about the mean rank of the fault channel(s); it says nothing about how
   often the channel shown first changes, because an AUROC change can come from any rank position.
2. **What the tests state.** H1-H2: an average advantage of native explanations larger than 0.03 is demonstrated. H3-H6:
   the feature mass is demonstrated to be not worse than native explanations by more than 0.03. Non-inferiority is one-sided:
   it bounds how much worse the feature mass can be, not how much better; it is not equivalence, and no equivalence or
   "practically equivalent" wording is used for any hypothesis or outcome.
3. **One value for both claim types.** The same tolerance on the same scale keeps superiority and non-inferiority symmetric
   in their unit. It is a chosen value, not a validated scientific threshold.
4. **The project's earlier margin.** The ESA-ADB arm's H-E1 margin of 0.06 (TeX line 330) was derived from Table 8's mean
   primary ranks of the synthetic layer, (1.84 - 1.24)/11 = 0.055 for HGB, rounded up; it was itself derived from observed
   data, so halving it supplies no independent operational justification. Correction of V1: a 0.06 superiority margin would
   require an effect exceeding 0.06, not "at least 0.09"; 0.09 was a power-planning separation. The 0.06 analysis stays
   historical and is not interchangeable with this one.
5. **Provenance disclosure.** 0.03 was proposed (Codex consult section 6) after the five-seed exploratory effects were known;
   the detector-balanced design estimates of native minus feature are +0.0618 for coupling and +0.0762 for stuck
   (`power_sim_result_v2.json` -> `variance_model.per_stratum.<type>.design_balanced_estimate`). The justification above
   does not use these values; the author decision D38 approved AD-1 "with its provenance note", recording that the margin
   was chosen with knowledge of the
   exploratory effects. After the lock the margins cannot change.
6. **Alternatives** (all in the simulated margin grid, `power_sim_result_v2.json` and `calibration_result_v2.json`): 0.02
   (stricter non-inferiority, easier superiority); 1/22 = 0.0455 (half a rank position for single-channel faults, a
   transparent scale meaning); 0.04. The negative-control bands (+-0.05) and the 5% exclusion allowance are engineering
   tolerances, not validated scientific margins.

### 9.5 Coverage, completeness and "inconclusive" (R1-04, R1-07)

- A primary detector is covered for type t when it has at least 30 detected events of t over all fresh seeds and events in
  at least 10 distinct seeds. **All five** primary detectors must be covered (AD-10); otherwise the hypothesis is
  INCONCLUSIVE_COVERAGE and no claim is made in either direction. There is no fallback to fewer detectors.
- Coverage is decided from detection counts alone, before any bound is computed. Detection coverage (detected/injected per
  type and detector) is always reported. Design data, seeds 0-4 (detected of 30 injected; `power_sim_result_v2.json` ->
  `variance_model.per_stratum.<type>.design_events`): bias LR 22, IF 7, HGB 22, PCA 30, AE 30; drift LR 22, IF 9, HGB 26, PCA 29, AE 30; dropout LR 15, IF 4, HGB 16, PCA 24, AE 25; runaway LR 29, IF 12, HGB 29, PCA 30, AE 30; coupling LR 15, IF 4, HGB 20, PCA 15, AE 12; stuck LR 5, IF 4, HGB 18, PCA 11, AE 10.
- Every fresh seed must have the generator output, the feature unit (mandatory in V2) and all six model units (plus the
  first-alert extension, AD-5 being approved by D38). A seed is excluded only through a validated exclusion-ledger entry carrying
  its failure record (E0a; classes `deterministic` or `timeout`, at least two attempt records with log hashes). An
  undeclared missing output gives INVALID_COMPLETENESS; more than 5% excluded seeds gives INVALID_EXCLUDED_SEEDS. Seeds are
  never replaced.

### 9.6 Preregistered descriptive and sensitivity analyses (never decisive)

- Detector-balanced mean AUROC of each mass per type with two-sided 95% intervals; raw minus native, raw minus feature;
  chance 0.5.
- Event-weighted pooled feature minus native, share of events where the explanation is better, share of exact ties.
- The detector-specific family (section 9.3) and REVERSE_DESCRIPTIVE labels.
- **First-alert sensitivity (R1-08):** the six contrasts at the first-alert window, with native AND occlusion (when AD-5 is
  approved, as it is by D38; otherwise feature and raw only), the same thresholds and the same procedure. A discordant sensitivity is
  reported as such and does not change H1-H6. First-alert selection is retrospective and event-conditioned; it does not
  turn the experiment into an operational evaluation.
- DT sensitivity; the seed-jackknife t sensitivity bound (section 9.2).

### 9.7 Calibration of the decision procedure (R1-01; AD-11)

Script `code/rr001/calib_sim.py`; output `MD/02_design/rr001/calibration_result_v2.json`. Final run started 2026-11-17 23:38:30 +03:00, 1902.8 s, 10/10 self-checks passed, positive control 22/22; main model 8,000 studies per S for S = 120, 240, 360 and 3,000 for S = 480, 600; JS80 and MA 3,000, JS90 4,000; studentized sub-runs at S = 360 only (main model 1,000, JS90 500 studies; S = 120 and 240 cut for compute).

**Design.** For each seed count S and variance model (section 11) the script simulates studies of S fresh seeds and
applies the exact final decision procedures with the final bootstrap: all 24,000 rows of the analysis multiplicity matrix
`seed_multiplicities(S, 24000, [20261117, 101])` (the matrix the confirmatory run will use), the fixed five-detector
target, the coverage rule (a failure counts as no rejection) and undefined resamples at -inf. Under the **global boundary
null** every hypothesis sits exactly at its boundary in the same simulated study (H1-H2 at theta = +0.03, H3-H6 at theta =
-0.03), so the within-seed dependence across the six strata is kept by the shared donor seed and the shared multiplicity
matrix. Reported per procedure: the boundary rejection of each hypothesis and the family-wise rejection (at least one of
the six), with Clopper-Pearson 95% Monte Carlo intervals. The negative-control gate is not simulated; it can only remove
rejections. Before the grid, the vectorised engine was checked against the exact runner functions (`Boot`,
`jackknife_t_bound`, `studentized_bound`) on the design seeds 0-4 and on simulated studies: 168 comparisons, maximum absolute difference 1.07e-11.

**Choice rule (disposition R1-01(c)).** A procedure is calibrated when the upper 95% Monte Carlo bound of its
family-wise rejection under the global boundary null is at most 0.05 under the main model J at the chosen S. Tie-break,
added by the protocol writer after the first calibration cells were visible (disclosed as such): among calibrated
procedures the one with the higher power under J is preferred; the stress scenarios and MA are reported, and a procedure
calibrated under J but liberal under a stress scenario is flagged.

**Results** (family-wise boundary rejection, Clopper-Pearson 95% interval; number of simulated studies):

| Model | S | Studies | percentile_1_120 | percentile_1_240 | jackknife_t_1_120 | studentized_1_120 (sub-run) |
|---|---|---|---|---|---|---|
| J | 120 | 8000 | 0.0561 [0.0512, 0.0614] | 0.0289 [0.0253, 0.0328] | 0.0493 [0.0446, 0.0542] | not run |
| J | 240 | 8000 | 0.0540 [0.0491, 0.0592] | 0.0280 [0.0245, 0.0319] | 0.0503 [0.0456, 0.0553] | not run |
| J | 360 | 8000 | 0.0515 [0.0468, 0.0566] | 0.0240 [0.0208, 0.0276] | 0.0488 [0.0441, 0.0537] | 0.0530 [0.0399, 0.0688] (n = 1000) |
| J | 480 | 3000 | 0.0477 [0.0403, 0.0559] | 0.0257 [0.0203, 0.0320] | 0.0443 [0.0372, 0.0523] | not run |
| J | 600 | 3000 | 0.0503 [0.0428, 0.0588] | 0.0250 [0.0197, 0.0312] | 0.0467 [0.0394, 0.0548] | not run |
| JS80 | 120 | 3000 | 0.0470 [0.0397, 0.0552] | 0.0290 [0.0233, 0.0356] | 0.0417 [0.0348, 0.0494] | not run |
| JS80 | 240 | 3000 | 0.0450 [0.0379, 0.0530] | 0.0257 [0.0203, 0.0320] | 0.0427 [0.0357, 0.0505] | not run |
| JS80 | 360 | 3000 | 0.0573 [0.0493, 0.0663] | 0.0327 [0.0266, 0.0397] | 0.0517 [0.0440, 0.0602] | not run |
| JS90 | 120 | 4000 | 0.0540 [0.0472, 0.0615] | 0.0307 [0.0256, 0.0366] | 0.0450 [0.0388, 0.0519] | not run |
| JS90 | 240 | 4000 | 0.0480 [0.0416, 0.0551] | 0.0270 [0.0222, 0.0325] | 0.0430 [0.0369, 0.0498] | not run |
| JS90 | 360 | 4000 | 0.0542 [0.0474, 0.0617] | 0.0265 [0.0217, 0.0320] | 0.0510 [0.0444, 0.0583] | 0.0500 [0.0326, 0.0729] (n = 500) |
| JS90 | 480 | 3000 | 0.0500 [0.0425, 0.0584] | 0.0233 [0.0182, 0.0294] | 0.0480 [0.0406, 0.0563] | not run |
| JS90 | 600 | 3000 | 0.0590 [0.0508, 0.0680] | 0.0350 [0.0287, 0.0422] | 0.0563 [0.0484, 0.0652] | not run |
| MA | 120 | 3000 | 0.0623 [0.0539, 0.0716] | 0.0313 [0.0254, 0.0382] | 0.0540 [0.0462, 0.0627] | not run |
| MA | 240 | 3000 | 0.0443 [0.0372, 0.0523] | 0.0227 [0.0176, 0.0286] | 0.0410 [0.0342, 0.0487] | not run |
| MA | 360 | 3000 | 0.0480 [0.0406, 0.0563] | 0.0243 [0.0191, 0.0305] | 0.0433 [0.0363, 0.0512] | not run |

Reading. Nominal per-hypothesis levels are 1/120 = 0.00833 (percentile_1_120, jackknife_t_1_120, studentized_1_120) and 1/240 = 0.00417 (percentile_1_240); the Bonferroni family-wise levels are 0.05 and 0.025. (i) **percentile_1_120 is liberal**: under J its family-wise rejection is 0.0561 [0.0512, 0.0614] at S = 120, 0.0540 [0.0491, 0.0592] at S = 240, 0.0515 [0.0468, 0.0566] at S = 360, 0.0477 [0.0403, 0.0559] at S = 480, 0.0503 [0.0428, 0.0588] at S = 600; across all models and S it ranges 0.0443-0.0623, and its largest per-hypothesis boundary rejection is 0.0146 (J, S = 120, drift). (ii) **jackknife_t_1_120** is close to nominal, but its upper bound exceeds 0.05 under J at S = 120, 240, 360, 480, 600: 0.0493 [0.0446, 0.0542] at S = 120, 0.0503 [0.0456, 0.0553] at S = 240, 0.0488 [0.0441, 0.0537] at S = 360, 0.0443 [0.0372, 0.0523] at S = 480, 0.0467 [0.0394, 0.0548] at S = 600. (iii) **percentile_1_240** stays below 0.05 with its upper Monte Carlo bound in every cell: family-wise rejection 0.0227-0.0350 over all models and S (largest upper bound 0.0422); largest per-hypothesis rejection 0.0083 (J, S = 480, runaway). (iv) **studentized_1_120** (S = 360, main model, 1000 studies): 0.0530 [0.0399, 0.0688]; JS90 (500 studies): 0.0500 [0.0326, 0.0729]. The per-hypothesis boundary rejection of the 1/120 percentile bound exceeds 1/120 in 54 of 96 hypothesis-cells (all models and S), so the Bonferroni arithmetic does not deliver 0.05 with that bound on this ratio estimator; halving the level keeps the family-wise error below 0.05 with margin. The per-hypothesis rates of percentile_1_240 also exceed its nominal 1/240 in some cells (largest 0.0083), so its per-hypothesis level is not exactly 1/240 either; the calibrated and preregistered quantity is the family-wise error of the six-hypothesis family.

**Decision (D38, AD-11): `percentile_1_240`** (one-sided whole-seed percentile bound at level 1/240, rank 100 of 24,000; detector family 1/1200, rank 20). It is the only candidate calibrated (upper 95% Monte Carlo bound of the family-wise rejection <= 0.05) under the main model at every simulated S, and it stays calibrated under JS80, JS90 and MA. The jackknife-t bound is the sensitivity bound beside it. Its cost in power is shown in section 11; the per-hypothesis table for the main model:

| S | Procedure | bias | drift | dropout | runaway | coupling | stuck |
|---|---|---|---|---|---|---|---|
| 120 | percentile_1_120 | 0.0060 [0.0044, 0.0079] | 0.0146 [0.0121, 0.0175] | 0.0107 [0.0086, 0.0133] | 0.0081 [0.0063, 0.0103] | 0.0101 [0.0080, 0.0126] | 0.0090 [0.0070, 0.0113] |
| 120 | percentile_1_240 | 0.0021 [0.0012, 0.0034] | 0.0083 [0.0064, 0.0105] | 0.0056 [0.0041, 0.0075] | 0.0036 [0.0024, 0.0052] | 0.0061 [0.0045, 0.0081] | 0.0040 [0.0027, 0.0056] |
| 120 | jackknife_t_1_120 | 0.0053 [0.0038, 0.0071] | 0.0138 [0.0113, 0.0165] | 0.0115 [0.0093, 0.0141] | 0.0079 [0.0061, 0.0101] | 0.0086 [0.0067, 0.0109] | 0.0044 [0.0030, 0.0061] |
| 240 | percentile_1_120 | 0.0057 [0.0042, 0.0077] | 0.0130 [0.0106, 0.0157] | 0.0092 [0.0073, 0.0116] | 0.0071 [0.0054, 0.0092] | 0.0116 [0.0094, 0.0142] | 0.0099 [0.0078, 0.0123] |
| 240 | percentile_1_240 | 0.0019 [0.0010, 0.0031] | 0.0075 [0.0057, 0.0096] | 0.0040 [0.0027, 0.0056] | 0.0041 [0.0028, 0.0058] | 0.0056 [0.0041, 0.0075] | 0.0059 [0.0043, 0.0078] |
| 240 | jackknife_t_1_120 | 0.0050 [0.0036, 0.0068] | 0.0132 [0.0109, 0.0160] | 0.0100 [0.0079, 0.0124] | 0.0075 [0.0057, 0.0096] | 0.0097 [0.0077, 0.0122] | 0.0074 [0.0056, 0.0095] |
| 360 | percentile_1_120 | 0.0071 [0.0054, 0.0092] | 0.0107 [0.0086, 0.0133] | 0.0112 [0.0091, 0.0138] | 0.0069 [0.0052, 0.0089] | 0.0085 [0.0066, 0.0108] | 0.0089 [0.0069, 0.0112] |
| 360 | percentile_1_240 | 0.0025 [0.0015, 0.0039] | 0.0041 [0.0028, 0.0058] | 0.0059 [0.0043, 0.0078] | 0.0035 [0.0023, 0.0051] | 0.0047 [0.0034, 0.0065] | 0.0037 [0.0025, 0.0053] |
| 360 | jackknife_t_1_120 | 0.0070 [0.0053, 0.0091] | 0.0110 [0.0088, 0.0135] | 0.0119 [0.0096, 0.0145] | 0.0067 [0.0051, 0.0088] | 0.0080 [0.0062, 0.0102] | 0.0059 [0.0043, 0.0078] |
| 360 | studentized_1_120 (n = 1000) | 0.0090 [0.0041, 0.0170] | 0.0060 [0.0022, 0.0130] | 0.0080 [0.0035, 0.0157] | 0.0060 [0.0022, 0.0130] | 0.0130 [0.0069, 0.0221] | 0.0130 [0.0069, 0.0221] |
| 480 | percentile_1_120 | 0.0043 [0.0023, 0.0074] | 0.0080 [0.0051, 0.0119] | 0.0077 [0.0049, 0.0115] | 0.0113 [0.0079, 0.0158] | 0.0090 [0.0059, 0.0131] | 0.0093 [0.0062, 0.0135] |
| 480 | percentile_1_240 | 0.0027 [0.0012, 0.0052] | 0.0040 [0.0021, 0.0070] | 0.0037 [0.0018, 0.0066] | 0.0083 [0.0054, 0.0123] | 0.0047 [0.0026, 0.0078] | 0.0030 [0.0014, 0.0057] |
| 480 | jackknife_t_1_120 | 0.0040 [0.0021, 0.0070] | 0.0083 [0.0054, 0.0123] | 0.0080 [0.0051, 0.0119] | 0.0110 [0.0076, 0.0154] | 0.0083 [0.0054, 0.0123] | 0.0063 [0.0038, 0.0099] |
| 600 | percentile_1_120 | 0.0057 [0.0033, 0.0091] | 0.0113 [0.0079, 0.0158] | 0.0077 [0.0049, 0.0115] | 0.0097 [0.0065, 0.0139] | 0.0073 [0.0046, 0.0111] | 0.0107 [0.0073, 0.0150] |
| 600 | percentile_1_240 | 0.0020 [0.0007, 0.0043] | 0.0067 [0.0041, 0.0103] | 0.0040 [0.0021, 0.0070] | 0.0053 [0.0031, 0.0086] | 0.0043 [0.0023, 0.0074] | 0.0043 [0.0023, 0.0074] |
| 600 | jackknife_t_1_120 | 0.0043 [0.0023, 0.0074] | 0.0113 [0.0079, 0.0158] | 0.0077 [0.0049, 0.0115] | 0.0097 [0.0065, 0.0139] | 0.0080 [0.0051, 0.0119] | 0.0080 [0.0051, 0.0119] |

## 10. Controls

**P0, positive control on stored outputs (PASSED with V2 code, 2026-11-17, 22/22 checks, output identical line for line
to the V1 output recorded by the Codex review).** `rr001_analysis.py --mode positive-control --seeds 0-4 --allow-seeds 0-4`,
nothing refitted. V2's stricter validation (detection-vector reconstruction, replicate completeness, bitwise feature
recomputation, mandatory feature unit) passes on all 30 stored seed-detector units.

- P0-1: 624/624 native (hit1, hit3, rank) tuples equal `results/raw/model_seed<s>_<model>.json`; event mix 471
  single-channel / 153 two-channel event-detector records. (L-03) The 624 observations are **event-detector records across
  six detectors**, not 624 independent physical events: seeds 0-4 hold 180 injected test events (36 per seed), each
  detected by up to six detectors.
- P0-2: pooled feature-minus-native AUROC over the five primary detectors (event-detector records, n): bias +0.00655 (111),
  drift +0.00157 (116), dropout -0.00758 (84), runaway +0.04269 (130), coupling -0.07851 (66), stuck -0.14394 (48);
  explanation-better / tie shares 2.70/92.79, 1.72/93.10, 2.38/92.86, 4.62/50.00, 22.73/71.21, 39.58/52.08 %; per detector,
  coupling: PCA -0.11515, AE -0.10606, HGB -0.07273, LR -0.06061, IF +0.04545 (n = 4); stuck: HGB -0.31818, PCA -0.09917,
  AE -0.05455. All equal REJECTION_RECOVERY section 5A at its reported precision.
- Information only: raw-deviation AUROC on coupling per detector LR 0.448, IF 0.614 (n = 4), HGB 0.564, PCA 0.497, AE 0.485;
  maximum |stored Xte_F - recomputed Zte| = 0 for every seed.
- P0 is a computational reproduction control. It is not independent evidence that native explanations ought to outperform
  the comparator.

**P0a, generator reproduction** (section 5): PASSED on this host (V1 run) and in E0a A1 with the pinned environment
(generator arrays 5/5 bit-identical); repeated at E2 in the run environment (section 12.8).

**P0b, run-environment refit equivalence** (unchanged from V1): in the run environment the unchanged pipeline (generator,
feature unit, six model units, with the first-alert extension, AD-5 being approved by D38) is re-run on seeds 0-4 into a scratch
copy; required: bit-identical generator arrays, identical detection vectors for all 30 seed-detector units, identical 624
native tuples; with the extension, primary arrays identical to a run without it. Failure stops the arm before any fresh
seed. Status at FINAL: E0a ran P0b in the pinned environment of D39 (A1 PASS: generator arrays 5/5, detection vectors
30/30, native tuples 624/624; A7 PASS: primary arrays identical with and without the extension); it is repeated at E2
(section 12.8).

**P1, pipeline self-consistency (fresh seeds; R1-07).** Before any inference: (a) every input file and the running code
(`rr001_analysis.py`, `common.py`) match a frozen manifest (`--input-manifest`, schema `rr001-input-manifest-1`), otherwise
INVALID_MANIFEST; (b) the feature unit exists and equals the recomputation bit for bit (INVALID_COMPLETENESS /
INVALID_FEATURE_RECOMPUTE); (c) the complete detection vector of every unit, undetected events included, equals its
reconstruction from `ms_te`, `thr` and the event windows (INVALID_SELF_CONSISTENCY); (d) replicate arrays are complete
(INVALID_COMPLETENESS); (e) every recomputed native tuple equals the run's own JSON row and the JSON detected set equals the
detection vector (INVALID_SELF_CONSISTENCY); (f) all read files and the code are re-hashed at the end
(INVALID_INPUT_DRIFT). The selftest exercises (a)-(d) on scratch copies of seeds 0-4 (29/29 PASS with the V2 code; 28/29 with the FINAL
copy, section 22, OI-3); (e) is the P0-1
check; (f) is not exercised by the selftest (it is a re-hash at the end of every run).

**Negative controls (computed BEFORE any hypothesis; failure gives INVALID_NEGATIVE_CONTROL and the hypotheses are not
computed):**

- **NC-1**: the native mass under a seed-and-detector-fixed uniform channel permutation
  (`default_rng([20261117, 202, seed, detector_index])`); expected per-event AUROC exactly 0.5. Pass iff the
  detector-balanced pooled mean over all types has a two-sided 95% whole-seed interval inside [0.45, 0.55].
- **NC-2**: the same permutation applied to native and feature masses; expected paired difference exactly 0. Pass iff the
  95% interval lies inside [-0.05, +0.05].
- **NC-3 (assay specificity)**: the H1/H2 rule (calibrated procedure) applied to permuted native minus feature must not
  return SUPPORTED. **(L-02)** A coverage failure makes NC-3 UNEVALUABLE_COVERAGE (recorded, never counted as a pass); the
  hypothesis of that stratum is then INCONCLUSIVE_COVERAGE by the same coverage rule. If NC-1 or NC-2 is unevaluable the run
  verdict is INCONCLUSIVE_NEGATIVE_CONTROL_COVERAGE and no hypothesis is computed. NC-3 permutes native salience only, so
  it is an asymmetric diagnostic; it cannot certify inferential calibration (section 9.7 does that).
- Design run on seeds 0-4 (five seeds; exploratory, decisions not applied; `calibration_result_v2.json` ->
  `design_run_seeds_0_4`): NC-1 0.518, 95% [+0.482, +0.555] (FAIL); NC-2 +0.016, 95% [+0.009, +0.026] (PASS); NC-3 coupling -0.308 (EXPLORATORY_NOT_SUPPORTED, PASS) and stuck -0.280 (EXPLORATORY_NOT_SUPPORTED, PASS). With five seeds the interval half-widths are large and the fixed-family rule leaves many resamples undefined; the bands are applied only to fresh data. Exploratory H1-H6 (percentile_1_120, seeds 0-4): H1 +0.0618 (LB -inf, 252 undefined resamples); H2 +0.0762 (LB -inf, 522 undefined resamples); H3 +0.0137 (LB +0.003, 9 undefined resamples); H4 +0.0052 (LB -0.008, 0 undefined resamples); H5 +0.0122 (LB -inf, 252 undefined resamples); H6 +0.0416 (LB +0.005, 0 undefined resamples).

## 11. Seed count: design-time power simulation (AD-2; R1-04, R1-05)

Scripts `code/rr001/power_sim.py` (S grid, B = 2,400) and `code/rr001/calib_sim.py` (S = 120-600, B = 24,000); outputs
`MD/02_design/rr001/power_sim_result_v2.json` and `MD/02_design/rr001/calibration_result_v2.json`. Both start with the
positive control (22/22 PASS), read only seeds 0-4 through `rr001_analysis.py`, record the SHA-256 of every code file they
import at start and end (the run fails if any changed), `sys.orig_argv` and the interpreter flags, and do not import
`telemetry_generator.py`, `run_unit.py` or `models.py`. Power grid run started 2026-11-17 23:38:30 +03:00, 506.9 s, 61/61 self-checks passed, 3,000 simulated studies per cell, S = 120, 180, 240, 300, 360, 480, 600.

**Variance models** (every simulated seed copies a donor design seed 0-4, so all strata and detectors of a simulated seed
share one donor):

- **J, main model (R1-05).** For each fault type the donor's injected events of that type (event IDs within seed and fault
  type, six per type on seeds 0-4, detected or not) are resampled with replacement; each drawn event carries its whole
  detection vector and its per-detector paired difference across the five detectors. One physical event is thereby matched
  across detectors, and detection counts vary between seeds as they will on fresh seeds.
- **JS80, JS90, variance stress scenarios.** J plus a seed-level normal effect per stratum shared by the five detectors,
  scaled so that the per-seed influence variance of the balanced estimator equals 4 s2 / chi2_{q,4} (q = 0.20, 0.10), s2 being
  the influence variance of the five design seeds, whenever that exceeds the J variance. These are stress scenarios for the
  between-seed variance; five estimated influence values do not support an assurance statement, and none is made.
- **MA, sensitivity (the V1 model).** Donor detection counts kept per cell; events resampled independently inside each
  stratum-detector cell, which breaks the matching of one physical event across detectors.
- Alternatives are imposed by a location shift of every per-event difference; every procedure is shift-equivariant, so power
  for an assumed effect e and margin m is P(LB0 > m - e) from the centred bound LB0. A location shift does not keep the
  1/440 grid or the [-1, 1] range of AUROC differences; this is an approximation for planning, not a model of attainable
  data.

Per-seed influence variance of the balanced estimator (`power_sim_result_v2.json` -> `variance_model.per_stratum`):

| Stratum | five design seeds (s2) | J (main) | JS80 | JS90 | MA (V1 model, sensitivity) |
|---|---|---|---|---|---|
| bias | 0.00019 | 0.00063 | 0.00063 | 0.00070 | 0.00059 |
| drift | 0.00020 | 0.00026 | 0.00050 | 0.00077 | 0.00021 |
| dropout | 0.00167 | 0.00300 | 0.00405 | 0.00627 | 0.00275 |
| runaway | 0.00119 | 0.00143 | 0.00288 | 0.00447 | 0.00126 |
| coupling | 0.00301 | 0.01351 | 0.01351 | 0.01351 | 0.00793 |
| stuck | 0.00629 | 0.01031 | 0.01526 | 0.02365 | 0.00738 |

**Rank-quantile equivalence of the B = 2,400 grid** (R1-01): on 2,000 common simulated studies at S = 360 (J and JS90), the B = 2,400 percentile bounds (ranks 20 and 10 of the first 2,400 rows of the analysis matrix) differ from the B = 24,000 bounds (ranks 200 and 100) by 0.00019-0.00034 AUROC on average (maximum 0.0029); over the boundary and seven power thresholds the rejection rates differ by at most 0.0033 (paired Monte Carlo SE 0.0012) (`power_sim_result_v2.json` -> `rank_quantile_equivalence`). The B = 2,400 grid is used for sizing between the calibrated seed counts; every decision-relevant number uses B = 24,000.

**Power** of the recommended procedure `percentile_1_240` against the 0.03 margin: H1 (coupling) / H2 (stuck) / joint H1-H2, with
the Monte Carlo standard error of the joint power in parentheses (B = 24,000, `calibration_result_v2.json`; J and JS90 at
S = 120-600, JS80 and MA at S = 120-360; per-hypothesis standard errors are in the JSON):

| Model | S | effect 0.06: H1 / H2 / joint (SE) | effect 0.05: H1 / H2 / joint (SE) | effect 0.045: H1 / H2 / joint (SE) | effect 0.04: H1 / H2 / joint (SE) |
|---|---|---|---|---|---|
| J | 120 | 0.576 / 0.816 / 0.474 (0.006) | 0.237 / 0.370 / 0.091 (0.003) | 0.123 / 0.178 / 0.026 (0.002) | 0.054 / 0.066 / 0.005 (0.001) |
| J | 240 | 0.915 / 0.989 / 0.906 (0.003) | 0.516 / 0.723 / 0.375 (0.005) | 0.271 / 0.400 / 0.116 (0.004) | 0.108 / 0.142 / 0.019 (0.002) |
| J | 360 | 0.989 / 1.000 / 0.988 (0.001) | 0.745 / 0.910 / 0.682 (0.005) | 0.434 / 0.619 / 0.276 (0.005) | 0.169 / 0.246 / 0.048 (0.002) |
| J | 480 | 0.998 / 1.000 / 0.998 (0.001) | 0.875 / 0.973 / 0.851 (0.006) | 0.585 / 0.767 / 0.451 (0.009) | 0.231 / 0.334 / 0.076 (0.005) |
| J | 600 | 1.000 / 1.000 / 1.000 (0.000) | 0.942 / 0.994 / 0.936 (0.004) | 0.696 / 0.868 / 0.610 (0.009) | 0.293 / 0.427 / 0.140 (0.006) |
| JS90 | 120 | 0.589 / 0.357 / 0.219 (0.007) | 0.245 / 0.143 / 0.035 (0.003) | 0.124 / 0.075 / 0.010 (0.002) | 0.048 / 0.038 / 0.002 (0.001) |
| JS90 | 240 | 0.909 / 0.669 / 0.609 (0.008) | 0.511 / 0.285 / 0.152 (0.006) | 0.266 / 0.141 / 0.040 (0.003) | 0.100 / 0.052 / 0.006 (0.001) |
| JS90 | 360 | 0.989 / 0.875 / 0.866 (0.005) | 0.732 / 0.480 / 0.352 (0.008) | 0.427 / 0.251 / 0.110 (0.005) | 0.161 / 0.101 / 0.016 (0.002) |
| JS90 | 480 | 1.000 / 0.955 / 0.955 (0.004) | 0.865 / 0.605 / 0.528 (0.009) | 0.575 / 0.319 / 0.184 (0.007) | 0.225 / 0.113 / 0.025 (0.003) |
| JS90 | 600 | 1.000 / 0.984 / 0.984 (0.002) | 0.941 / 0.723 / 0.677 (0.009) | 0.725 / 0.430 / 0.320 (0.009) | 0.312 / 0.159 / 0.055 (0.004) |
| JS80 | 120 | 0.581 / 0.568 / 0.332 (0.009) | 0.240 / 0.229 / 0.055 (0.004) | 0.122 / 0.124 / 0.018 (0.002) | 0.052 / 0.047 / 0.004 (0.001) |
| JS80 | 240 | 0.911 / 0.901 / 0.817 (0.007) | 0.521 / 0.483 / 0.256 (0.008) | 0.274 / 0.248 / 0.074 (0.005) | 0.108 / 0.089 / 0.012 (0.002) |
| JS80 | 360 | 0.986 / 0.985 / 0.971 (0.003) | 0.728 / 0.699 / 0.516 (0.009) | 0.427 / 0.382 / 0.176 (0.007) | 0.155 / 0.147 / 0.025 (0.003) |
| MA | 120 | 0.844 / 0.941 / 0.795 (0.007) | 0.440 / 0.555 / 0.254 (0.008) | 0.231 / 0.308 / 0.075 (0.005) | 0.092 / 0.120 / 0.013 (0.002) |
| MA | 240 | 0.994 / 1.000 / 0.993 (0.001) | 0.787 / 0.891 / 0.706 (0.008) | 0.491 / 0.596 / 0.308 (0.008) | 0.192 / 0.240 / 0.053 (0.004) |
| MA | 360 | 0.999 / 1.000 / 0.999 (0.001) | 0.949 / 0.979 / 0.929 (0.005) | 0.722 / 0.813 / 0.590 (0.009) | 0.312 / 0.400 / 0.141 (0.006) |

Coverage and undefined resamples (R1-04): in every simulated study at S >= 120 all five primary detectors met the coverage rule for every stratum (largest INCONCLUSIVE_COVERAGE rate 0.0000), and no undefined resample occurred (largest mean count per study and stratum 0.0000 of 24,000); on the five design seeds, by contrast, up to 522 of 24,000 resamples are undefined (section 10). Non-inferiority (H3-H6) at a true difference of -0.02 and S = 600, power under J (JS90): bias 1.000 (JS90 1.000); drift 1.000 (JS90 1.000); dropout 0.957 (JS90 0.671); runaway 1.000 (JS90 0.852); at true differences 0 and -0.01 every non-inferiority power is at least 0.999 under J and JS90. Margin grid (J, S = 360, effect 0.06, `percentile_1_240`): H1/H2 power 0.02: 1.000/1.000, 0.03: 0.989/1.000, 1/22: 0.406/0.583, 0.04: 0.745/0.910. B = 2,400 grid between the calibrated counts (`power_sim_result_v2.json`, J, joint at 0.06 / 0.05): S = 180 0.737 / 0.223; S = 300 0.955 / 0.540. For comparison the liberal percentile_1_120 bound would give joint power 0.995 (S = 360) and 1.000 (S = 600) at 0.06 under J.

**Decision (D38, AD-2 and AD-3): S = 600, fresh block 22000-22599.** Reasons: (1) the assumed native advantage 0.06 is about the five-seed design estimate for coupling (+0.0618) and below that for stuck (+0.0762), and both strata were singled out from those same five seeds, so a smaller true advantage is plausible; under the main model and the calibrated procedure the joint H1-H2 power at 0.05 is 0.682 at S = 360, 0.851 at S = 480 and 0.936 at S = 600; (2) under the stress scenario JS90 the joint power at 0.06 is 0.866, 0.955 and 0.984 at S = 360, 480, 600; (3) a NOT_SUPPORTED verdict cannot be rescued by adding seeds; (4) the extra cost over S = 360 is CPU hours and about 2 GB of disk, and 22000-22599 is a clean block (checked to S = 650). Even S = 600 does not protect against true advantages of 0.045 or 0.04 (joint power 0.610 and 0.140 under J); the protocol therefore states that a NOT_SUPPORTED verdict does not show that the advantage is absent or below the margin. Alternatives: S = 480 (joint power 0.998 at 0.06 and 0.851 at 0.05 under J; 0.955 at 0.06 under JS90) or S = 360 (the minimum that keeps joint power 0.988 at 0.06 under J, 0.866 under JS90).

## 12. Execution plan

### 12.1 Steps

| Step | Work | Gate | Status at FINAL |
|---|---|---|---|
| E0 | G04 decision on FINAL and prior-art status (L-01); author decisions AD-1 to AD-11; FINAL protocol; schema-3 prospective freeze contract; `experiment_freeze.py --phase prelaunch` PASS | G-A (closed by D38), then section 17 | decisions recorded (D38); FINAL = this candidate; G04, freeze chain and prelaunch pending |
| **E0a** | **Pre-lock durability step (R1-10, section 12.5): supervisor, first-alert extension (AD-5), frozen flat `src/` layout; interruption and resume test on seeds 0-4 in a scratch root; acceptance tests A1-A10 PASS** | before G-B | **PASSED 2026-11-18** (section 12.5) |
| E0b | `methodology_protocol_lock.py record` (only after E0a passes, G04 decides and the author approves the lock); public preregistration | G-B, G-C | pending (section 17) |
| E1 | Pinned environment (AD-6); `pip freeze` and platform record | - | DONE under D39 (section 12.6) |
| E2 | P0, P0a and P0b in the run environment, on scratch copies of seeds 0-4 | stop on failure | pending (section 12.8) |
| E3 | Fresh run under the E0a supervisor: generator, feature unit, six model units (plus extension) per seed, ascending seed order | G-D | pending (section 12.7) |
| E4 | Completeness: hash inventory of every unit into the frozen input manifest; exclusion ledger closed; no content read of the per-unit JSON | - | pending (section 12.7; OI-4) |
| E5 | `rr001_analysis.py --mode confirmatory` from the frozen `src/` (lock, seed block, manifest, ledger verified inside; negative controls first) | - | pending (section 12.7) |
| E6 | Independent recomputation (section 18) | before any manuscript use | pending |
| E7 | Ledger outcome entry; manuscript integration through the claim map of section 13; full Round A-F | - | pending |

Every Python call that imports frozen project code runs as `python -I -B -X utf8 ...` (no bytecode next to the frozen
files). A pre-existing `code/__pycache__/common.cpython-312.pyc` (17:46:40 +03:00, before this round) was observed and left
untouched.

Run root and run folder (AD-7; custody in section 12.9): the run executes in the working root
`C:/F07_RR001_RUN/<run_id>/`, outside the synchronised tree, with `<run_id>` = `<launch date YYYY-MM-DD>_claude_authorws_f07_rr001`.
The supervisor writes there `RUN_MANIFEST.json`, `STATUS.md`, `run_status.json`, `SRC_MANIFEST.json`,
`EXCLUSION_LEDGER.json`, `ledger/attempts.jsonl`, `events.jsonl`, `heartbeat.jsonl`, `heartbeat.json`,
`ARTIFACT_INVENTORY.json`, `src/` (flat byte copies of the generator, `common.py`, `run_unit.py`, `models.py`, the extension,
the supervisor and the FINAL copy of `rr001_analysis.py`, with hashes; R1-08: `rr001_analysis.py` detects the flat layout and
imports only from `src/`; OI-1), `data/`, `ckpt/`, `logs/` and `attempts/` (E0A_REPORT.md section 7); the lead adds
`commands.md`, `INPUT_MANIFEST.json` (E4) and `out/` (E5). After the run, the evidence the paper depends on is copied into
the project run folder `experiments/<run_id>/` (same basename; section 12.9). None of this is created before the lock.

### 12.2 Runtime, disk, host and ceilings (AD-7; Q-02, Q-03, Q-04)

V2's planning figures (17.2 s of model units per seed on the original host; 20-40 s per seed sequentially; about 8.1 MB per
seed) are replaced by the E0a measurement in the pinned run environment: test A1 on seeds 0-4, one worker, this host
(`q1-audit/rr001_e0a_20261118/pinned_env/harness/results/measure_pinned.json`, SHA-256 0d909da75d4556f8b8e7996495ef28d907a02c85d0527509b9e35c9da8996869, started
2026-11-18T18:02:09.238+03:00). The table is generated from that file.

| Unit kind | n | wall mean (max) s | CPU mean (max) s | output bytes (mean) |
|---|---|---|---|---|
| gen | 5 | 1.065 (1.266) | 0.894 (1.0469) | 2,931,325 |
| feat | 5 | 2.831 (3.781) | 2.484 (3.375) | 4,924,151 |
| model:lr | 5 | 2.225 (2.531) | 2.019 (2.2969) | 70,027 |
| model:dtree | 5 | 3.431 (4.297) | 3.188 (3.9844) | 12,875 |
| model:iforest | 5 | 10.0 (11.547) | 9.475 (10.7188) | 52,875 |
| model:hgb | 5 | 4.219 (4.781) | 3.997 (4.4844) | 77,547 |
| model:pca | 5 | 1.828 (2.032) | 1.584 (1.7344) | 75,543 |
| model:ae | 5 | 8.081 (9.782) | 7.628 (9.1094) | 76,160 |

Per seed (means over seeds 0-4): CPU 31.269 s, unit wall 33.68 s, controller-session wall 35.235 s,
output 8,220,504 B.

- **Host (Q-03):** author-workstation, this laptop (Windows-11-10.0.26300-SP0, AMD64, 12 logical CPUs, 16,837,500,928 B RAM;
  E0A_REPORT.md section 4), because P0b passed in the pinned environment on it; the Linux options were not needed.
  Host-selection basis (central `EXPERIMENT_DURABILITY_AND_RECOVERY.md` section 4): the ETA is below 12 h; the pinned
  Windows environment of D39 exists only on this host; `mta-cuda` has no such environment and its disk was 98 % full on
  2026-11-18 (ledger entry 17:12).
- **Working root:** `C:/F07_RR001_RUN/<run_id>/`, outside the synchronised tree (AD-7); one worker (the supervisor has no
  two-worker mode); below-normal priority; `OMP_NUM_THREADS=1` for every unit.
- **Ceilings for S = 600** (V2 section 12.5 formulas; Q-02: the CPU formula stays and every ceiling is derived from the
  run-environment measurement above; Q-04: the watchdog applies per controller session, E0a DEV-12):

| Quantity | Derivation | Value | Supervisor flag (section 12.7) |
|---|---|---|---|
| CPU ceiling | min(3 x mean CPU per seed x 600, 3 x 40 s x 600) | 56,283.8 CPU s (the cap 72,000 s does not bind) | `--cpu-ceiling-seconds 56283.8` |
| Disk ceiling (run-root bytes) | 2 x 8,220,504 B x 600 | 9,864,604,800 B | `--disk-ceiling-bytes 9864604800` |
| Free-space reserve | fixed (V2 section 12.5) | 20,000,000,000 B | `--reserve-bytes 20000000000` |
| ETA | 35.235 s x 600 | 21,140.9 s = 5.87 h | (`--eta-basis` text) |
| Whole-run watchdog | 1.5 x ETA, per controller session | 31,711.3 s | `--watchdog-seconds 31711.3` |
| Per-unit timeout | fixed (V2 section 12.5) | 600 s (longest measured unit 11.547 s, headroom 51.96x) | `--per-unit-timeout 600` |
| Heartbeat interval | central section 8.1 (at most 300 s) | 60 s | `--heartbeat-interval 60` |
| Kill grace | supervisor default, passed explicitly | 10 s | `--kill-grace 10` |
| Planned units | 8 per seed (1 + 1 + 6) x 600 | 4,800 | (from `--seeds`) |

The CPU ceiling 56,283.8 s is three times the unrounded mean CPU per seed (156.3439 s over five seeds) times 600; with
the rounded mean 31.269 s the product is 56,284.2 s. Expected use: 18,761.3 CPU s and 4,932,302,400 B of
outputs. Reaching a ceiling is a run-level `RESOURCE_STOP` without exclusion; all remaining ceilings are then resized once
from the delivered bytes (central section 4) and the stop is recorded before the resume.

### 12.3 First-alert extension (AD-5, approved by D38; written in E0a and tested there, A7 PASS)

Unchanged specification from V1: `code/rr001/run_unit_first.py`; `run_unit.py` and `models.py` stay byte-identical; it wraps
`models.fit_model` for one unit to capture the three fitted replicates, calls `run_unit.unit_model(seed, name)`, then
computes `native_attr` and `occlusion_attr` at each detected event's first-alert window with the captured models
(occlusion draws `default_rng([20261117, 404, seed, model_index])`, one generator per unit, consumed replicate by replicate
in order: Q-07, E0a DEV-19); output `ckpt/model_seed<s>_<model>_first.npz` with
`att_nat_first` (3, n_events, 12), `att_occ_first` (3, n_events, 12), `first_idx` (n_events; -1 when undetected). V2: the
runner validates this format (keys, shapes, `first_idx` equal to the recomputed first-alert window, -1 for undetected
events, complete replicates) and implements the native and occlusion first-alert contrasts (selftest with a synthetic
stand-in file: both execute; a missing or partial set gives INVALID_COMPLETENESS).

### 12.4 Durability and liveness during the fresh run

The fresh run is expected to exceed 30 minutes, so `EXPERIMENT_DURABILITY_AND_RECOVERY.md` applies in full. The contract
is the E0a supervisor of section 12.5. **No interim look:** while the run is active only completion counts, hashes,
heartbeats and schema validation are inspected; the per-unit JSON (which carries native hit/rank rows) is not read before
E5. Seeds are never added after the analysis has started. No unit is rerun because of a control or outcome value.

### 12.5 Pre-lock step E0a (R1-10; AD-7): PASSED on 2026-11-18

E0a is executed and passed before the protocol lock is recorded. It produces the supervisor, the first-alert extension and
the frozen layout, and proves them on seeds 0-4 in a scratch root (never in `data/` or `ckpt/` of the project). Nothing of
E0a touches a fresh seed.

**Result: PASSED (2026-11-18).** E0a ran on seeds 0-4 in non-synchronised scratch roots under `C:/F07_RR001_E0A/`:

- A2-A7, A9 and A10 PASS with the anaconda interpreter (E0a writer lane, 15:38-16:54 +03:00;
  `q1-audit/rr001_e0a_20261118/E0A_REPORT.md` SHA-256 0d58459aea75c7160057f54846944a0b799d5827f0d4dbcacdd9a9d608da1215, `E0A_RESULTS.json` SHA-256
  202a8e9bde80077e9cfd6cfb4efe7e280fdab3a5f7704d7fca8488ae48903005, `E0A_NOTES.json` SHA-256 e1727aae23bcf2f4b90eac9a5b44982a1ec98e35c4bd45dfa1c656bcd71e42bf with 23 deviations and the questions Q-01 to Q-10).
- A1, A7 and A8 PASS in the pinned environment (operation f07-rr001-pinned-env-20261118; evidence
  `q1-audit/rr001_e0a_20261118/pinned_env/`, manifest `PINNED_ENV_EVIDENCE_MANIFEST.json` SHA-256 eb17d24c65b5e9b75a7e1960ecf2d781d794a40f53cc30ce059b9aacbec6c072):
  A1 generator arrays 5/5, detection vectors 30/30 and native tuples 624/624 identical to the published seeds 0-4 (P0b on
  this host); A8 positive control 22/22 on the scratch outputs, against the published rows and on the project's checkpoints,
  selftest 29/29, the confirmatory refusals; A7 the 70 primary files identical with and without the extension and 30/30
  extension files valid. Second method (lead): a separate numpy comparison with its own positive control found the generator
  5/5 and the detection vectors 30/30 identical (ledger entry 2026-11-18 18:05).
- Q-01 (lead disposition, ledger entry 17:12): A1 and A8 were not PASS with the anaconda interpreter (the five hgb units
  differ under scikit-learn 1.9.0), so the pinned environment was moved before the lock (D39) and both tests re-ran there.
- Not repeated in the pinned environment: A2-A6, A9 and A10, which test the stdlib supervisor's own mechanics with the same
  code; the supervisor's POSIX branch was not executed (Windows host; Q-09 below).
- Code written in E0a (new files, unchanged since; hashes in section 20): `code/rr001/rr001_supervisor.py`,
  `code/rr001/run_unit_first.py`, `code/rr001/e0a_harness.py`.

**Supervisor** (`code/rr001/rr001_supervisor.py`, written in E0a): one controller process per run root with a single-writer
lock (PID + hostname + start time; a stale lock is cleared only with evidence: PID dead and heartbeat older than two
intervals). It runs the atomic units by subprocess from the flat `src/`:
`gen:<s>` (`python telemetry_generator.py <s>`), `feat:<s>` and `model:<s>:<name>` (`python run_unit.py ...`, with the
extension wrapper when AD-5 is approved). Planned units: 8 per seed (1 + 1 + 6), e.g. 2,880 for S = 360. `driver.sh` and its
`cross` units are not used.

- **Unit ledger and resume.** Every attempt gets an attempt ID and a record (run ID, unit ID, seed, code and config hash,
  start, end, duration, worker PID, exit code or signal, timed_out flag, output paths and SHA-256, status `pending`,
  `running`, `completed`, `failed`, `timed_out`, `cancelled` or `skipped_validated`). A unit is skipped on resume only when
  its ledger entry is `completed` AND every output exists, loads and validates (npz keys and shapes: generator
  `Xtr` 11,400 x 12, `Xval` 5,700 x 12, `Xtl`/`Xte` 24,700 x 12, `ev_te` with at most six events per type; feature unit keys
  and window counts; model npz `att_nat`, `att_occ` (3, n_events, 12), `det`, `ms_te`, `thr`; JSON parses with
  `n_detected` equal to the detection count; extension file as section 12.3) AND the hashes equal the ledger. `run_unit.py`
  writes its outputs directly and skips a feature unit when its npz exists and a model unit when its JSON exists
  (`run_unit.py` lines 20-22, 44-46), so before any rerun the supervisor moves every
  output of a failed or invalid attempt aside into `attempts/<unit>/<attempt_id>/` (retained, never deleted or overwritten).
- **Liveness.** `heartbeat.jsonl` (append-only, flushed) and `heartbeat.json` (atomic rename) after every unit and at least
  every 300 s, with the fields of central section 8.1 (timestamp, run ID, unit ID, attempt ID, worker PID, phase,
  phase_started_at, unit_elapsed_seconds, completed and planned units, last durable checkpoint, process-tree CPU seconds
  with the sampled PIDs, and the wrapper CPU separately when a wrapper is used). Stall: two intervals without heartbeat
  advance AND no process-tree CPU advance AND no new checkpoint.
- **Failure taxonomy and retry limits.**

| Class | Detection | Retries | Consequence |
|---|---|---|---|
| transient | external kill or signal not issued by the timeout, host sleep or reboot, I/O error, an output that fails validation after exit 0, lock contention | at most 2 (3 attempts), new attempt ID each | after the third failure the run stops `FAILED/TRANSIENT_EXHAUSTED` for human review; no automatic exclusion; Q-05: an interruption by a dead controller counts against this budget, a controlled stop (`CONTROLLED_STOP/75`) does not, and `run --human-reviewed <record>` resets the budget after review (E0a DEV-14) |
| deterministic | non-zero exit with a traceback | exactly 1 confirmation rerun on identical inputs | identical error signature (exception type, message, last frame) on both attempts: the seed is excluded through an exclusion-ledger entry; different signatures: counted as transient; Q-06: the remaining units of an excluded seed are not run (E0a DEV-15) |
| timeout | per-unit wall clock 600 s exceeded (exit 124/137 recorded, process tree killed) | 1 | a second timeout: the seed is excluded (both attempts `timed_out: true`); Q-06 as above |
| resource | free disk below the reserve, memory error or OOM kill, the CPU-hour or disk ceiling reached | none | run-level hard stop `RESOURCE_STOP` (no exclusion); resume only after the resource is restored and the stop is recorded; reaching a ceiling resizes all remaining ceilings once from delivered bytes (central section 4) |

- **Exclusion evidence** (`EXCLUSION_LEDGER.json`, schema `rr001-exclusion-ledger-1`): one entry per excluded seed with
  `seed`, `unit_id`, `failure_class` (`deterministic` or `timeout`), and at least two attempt records with `attempt_id`,
  `exit_code`, `error_signature`, `log_path`, `log_sha256` (and `timed_out: true` for timeouts). `rr001_analysis.py`
  validates exactly this (`load_exclusion_ledger`); more than 5% excluded seeds is INVALID_EXCLUDED_SEEDS.
- **Resource ceilings (AD-7, decided by D38; Q-02).** Derived from the E0a measurement in the run environment, not from
  the planning estimate: CPU ceiling =
  3 x (measured mean CPU seconds per seed) x S, and in any case at most 3 x 40 s x S CPU seconds (20 CPU-hours at S = 600); disk ceiling = 2 x (measured bytes per seed)
  x S, with a stop when free space falls below 20 GB. Per-unit timeout 600 s; whole-run watchdog 1.5 x the measured ETA,
  per controller session (Q-04, E0a DEV-12). Values for S = 600: section 12.2.
- **Terminal status.** `COMPLETED/0` or `FAILED/<code>` (and `CONTROLLED_STOP/75` for the controlled interruption smoke,
  central section 5.1) in `STATUS.md` and `RUN_MANIFEST.json` on every path (normal end, exception, timeout, SIGINT,
  SIGTERM); the central `controlled_exit_supervisor.py` may wrap the controller.

**Acceptance tests of E0a** (all on seeds 0-4, scratch roots only; every log, exit code and small output kept in the E0a
folder):

| ID | Test | Pass condition |
|---|---|---|
| A1 | uninterrupted reference run of the full pipeline from the flat `src/` | generator arrays bit-identical to `data/telemetry_seed0-4.npz`; detection vectors of all 30 units identical; 624 native tuples identical (P0b on this host) |
| A2 | interruption after at least two completed units and during a running unit (SIGTERM, then a hard kill), resume | completed units `skipped_validated` with unchanged hashes and modification times; the interrupted unit gets a new attempt ID; its partial outputs moved aside and kept; final outputs byte-identical to A1 except the JSON `runtime` field |
| A3 | a truncated npz and a truncated JSON planted as outputs | detected by validation, moved aside, recomputed |
| A4 | deterministic failure injected (corrupt input copy) and a transient failure injected | deterministic: two attempts, identical signature, ledger entry accepted by `load_exclusion_ledger`; transient: at most two retries |
| A5 | timeout with the per-unit limit lowered for the test | killed, one retry, second timeout gives a ledger entry with `timed_out: true` |
| A6 | liveness | two advancing heartbeats (timestamp and process-tree CPU) during one running unit; heartbeat resumes with the new attempt and PID after A2 |
| A7 | first-alert extension | extension files present and valid for all 30 units; primary arrays identical to a run without the extension |
| A8 | runner on the scratch outputs from the flat `src/` copy | positive-control mode 22/22 against the scratch ckpt; design mode runs; selftest 29/29; confirmatory mode refuses while FRESH_BLOCK is unset |
| A9 | second supervisor on the same root | refused by the single-writer lock |
| A10 | terminal status on every path | `COMPLETED/0`, `FAILED/<code>` or `CONTROLLED_STOP/75` written, with end time and artifact inventory |

Measured per-unit times and bytes from A1 replace the estimates of section 12.2 and set the ceilings. E0a records
`durability_preflight` fields of central section 10 in the run manifest template. Any failed acceptance test blocks the lock.

Lead dispositions of the remaining E0a questions, as protocol text (ledger entry 2026-11-18 17:12; Q-02, Q-03 and Q-04 are in
section 12.2, Q-05 and Q-06 in the failure table above, Q-07 in section 12.3, Q-10 in section 12.7):

- **Q-08.** In positive-control mode an INVALID_* refusal raised by the runner (for example INVALID_SELF_CONSISTENCY when a
  detection vector and its JSON rows disagree, P1(e)) ends the call uncaught with rc 1. This is the designed refusal, not a
  crash: it is recorded and never retried or tuned.
- **Q-09.** The supervisor's POSIX branch was not executed in E0a. A run on MTA or another Linux host would first need its
  own selfcheck and A1, A2, A5 and A10 there (`e0a_harness.py` with `--python <interpreter>`); the selected host is this
  laptop (section 12.2), so no Linux run is required.

### 12.6 Pinned run environment and recorded deviations (AD-6; D39)

- Interpreter: `<user-home>/.cache/akis-f07-rr001/venv/Scripts/python.exe` (outside the synchronised tree), CPython 3.12.12 for Windows (python-build-standalone release
  20260211, SHA-256 checked) with 33 hash-pinned PyPI files installed by `pip --require-hashes --no-deps
  --only-binary=:all:` (D39: 34 files, 278.9 MB).
- Versions as in `results/versions.txt`: python 3.12.12, numpy 2.3.5, scipy 1.17.1, scikit-learn 1.8.0, matplotlib 3.10.8,
  torch 2.10.0, shap 0.50.0. Re-measured with the interpreter in this round
  (`q1-audit/rr001_final_20261118/logs/env_probe.log`): 3.12.12, 2.3.5, 1.17.1, 1.8.0, 3.10.8, torch 2.10.0+cpu, 0.50.0.
- Freeze record: `q1-audit/rr001_e0a_20261118/pinned_env/environment/pip_freeze.txt`, 34 lines, SHA-256 cd0dc349e7a4985247ceb257273ad97b44e909e93aed95b2f7f64a04c77b64a3.
  A live `pip freeze --all` of the interpreter reproduced the file byte for byte in this round (plain `pip freeze` omits the
  line `pip==25.0.1`; `q1-audit/rr001_final_20261118/logs/pip_freeze_compare.log`). Platform record: `platform.json`,
  SHA-256 ddfbf74d2f06ae2fd089a211c2b13534c7f05512dbd1b3d9209b86ccd6b0498f.
- Binding rule: E2, E3 and E5 run only with an interpreter whose `pip freeze --all` output has SHA-256 cd0dc349e7a4985247ceb257273ad97b44e909e93aed95b2f7f64a04c77b64a3; the
  check is made and logged before E2 and again before E3.

Recorded deviations (section 14: recorded before any outcome):

- **DEV-F1 (torch build label).** The interpreter reports `torch.__version__` 2.10.0+cpu, while `results/versions.txt` and
  the pip metadata (`pip_freeze.txt` line 31, `torch==2.10.0`) say 2.10.0: the PyPI win_amd64 wheel of release 2.10.0
  carries the +cpu local label and the Linux build of the published experiment does not. Same release, different build
  variant.
- **DEV-F2 (floating-point level).** In some units the score and attribution arrays differ from the Linux-produced
  published arrays at floating-point level, while the detection vectors and the (hit1, hit3, rank) tuples are identical
  (A1). Every fresh seed runs in this one environment, so the run is internally consistent; a fresh-seed ranking that sits
  on a near-tie could resolve differently than on the original Linux stack (QUALITY_LEDGER F07-RR001-E0A-IDENTITY,
  residual risk).
- **DEV-F3 (platform).** Windows 11 on author-workstation instead of the Linux host of the published five-seed experiment; covered
  by P0b (A1 PASS) and repeated at E2.

### 12.7 Supervisor and runner command lines (Q-10)

Q-10: the code defaults of `rr001_supervisor.py init` stay the V2 planning values (CPU 3 x 40 s x S, disk 2 x 8.2 MB x S,
watchdog 1.5 x 40 s x S; supervisor lines 126-130 and 984-988); the values of section 12.2 are passed explicitly, so the
code does not change and no re-test is needed. Every numeric setting is passed explicitly, also where it equals the
default, so that no tool default governs the run (Protocol Argument Preflight). Flags: `rr001_supervisor.py --help`,
`init --help`, `run --help` and `plan --help` (`q1-audit/rr001_final_20261118/logs/supervisor_help.log`) and the argparse
lines 1948-1985. `<run_id>` is the only free token: `<launch date YYYY-MM-DD>_claude_authorws_f07_rr001`.

**Source staging (open item OI-1 for G04).** `init` copies its `SRC_FILES` from `<project>/code/...` into `<root>/src/`, and
that list names `code/rr001/rr001_analysis.py`, the V2 development copy with `FRESH_BLOCK`, `DECISION_PROCEDURE` and
`FIRST_ALERT_EXTENSION` unset (supervisor lines 95-103 and 976-1008). Run with `--project <project>`, the run's `src/` would
carry the development copy and E5 would refuse ("FRESH_BLOCK is unset"). Route proposed here, with no code change: build
the staging tree `C:/F07_RR001_RUN/<run_id>__src_stage/` holding byte copies of the six other `SRC_FILES` at their
project-relative paths and, at `code/rr001/rr001_analysis.py`, a byte copy of `code/rr001/final_candidate/rr001_analysis.py`;
verify all seven SHA-256 against section 20; pass `--project C:/F07_RR001_RUN/<run_id>__src_stage` to `init`. Hard stop if
`<root>/SRC_MANIFEST.json` does not list `rr001_analysis.py` with SHA-256 9e34d012801cae6ea46b2b8276527accab1daadb79a95a8c48d7ba81b50ed9bb.

Launch-time checks before `init` (central `EXPERIMENT_DURABILITY_AND_RECOVERY.md` sections 4 and 10): on this host,
immediately before the launch, `python <controlled-workspace>/AkademikAkisMerkezi/Akis1_AnaPipeline/tools/resource_snapshot.py --path C:/F07_RR001_RUN
--out C:/F07_RR001_RUN/<run_id>__src_stage/resource_snapshot.json`, then `durability_plan_gate.py plan-check` with
`--resource-snapshot` on the run plan (OI-2: the supervisor's manifest does not carry the launch freeze binding that the gate
asks for); the pinned interpreter's `pip freeze --all` SHA-256 must equal cd0dc349e7a4985247ceb257273ad97b44e909e93aed95b2f7f64a04c77b64a3 (section 12.6).

E3, initialise once (AD-5 is approved, so `--no-extension` is not passed; `--notify-cmd` is added only if the launch
measures that `mesaj` is reachable on this host, OI-7):

```text
<user-home>/.cache/akis-f07-rr001/venv/Scripts/python.exe -I -B -X utf8 C:/F07_RR001_RUN/<run_id>__src_stage/code/rr001/rr001_supervisor.py init --root C:/F07_RR001_RUN/<run_id> --seeds 22000-22599 --allow-seeds 22000-22599 --models lr,dtree,iforest,hgb,pca,ae --python <user-home>/.cache/akis-f07-rr001/venv/Scripts/python.exe --project C:/F07_RR001_RUN/<run_id>__src_stage --run-id <run_id> --run-kind canonical --purpose "F07-RR-001 confirmatory fresh run, S = 600, seeds 22000-22599 (MCC-F07-FAULT-TYPE-CONDITIONAL-20261117)" --per-unit-timeout 600 --heartbeat-interval 60 --reserve-bytes 20000000000 --cpu-ceiling-seconds 56283.8 --disk-ceiling-bytes 9864604800 --watchdog-seconds 31711.3 --kill-grace 10 --priority below_normal --eta-basis "E0a A1 in the pinned environment: 35.235 s controller-session wall per seed x 600 = 21140.9 s (measure_pinned.json); watchdog 1.5 x ETA per controller session" --host-selection-basis "author-workstation: the pinned Windows environment of D39 exists only on this host and P0b passed in it; mta-cuda has no such environment and its disk was 98 % full on 2026-11-18; ETA 5.87 h"
```

E3, dry plan, then run; the same `run` command resumes after any interruption (completed units are `skipped_validated`
only after their hashes and schemas validate):

```text
<user-home>/.cache/akis-f07-rr001/venv/Scripts/python.exe -I -B -X utf8 C:/F07_RR001_RUN/<run_id>/src/rr001_supervisor.py plan --root C:/F07_RR001_RUN/<run_id> --allow-seeds 22000-22599
<user-home>/.cache/akis-f07-rr001/venv/Scripts/python.exe -I -B -X utf8 C:/F07_RR001_RUN/<run_id>/src/rr001_supervisor.py run --root C:/F07_RR001_RUN/<run_id> --allow-seeds 22000-22599
```

A resume after a recorded `RESOURCE_STOP` adds `--resource-restored "<record>"`; after `FAILED/TRANSIENT_EXHAUSTED` and
human review, `--human-reviewed "<record>"`. Test hooks (`--test-*`) are never passed in E3. Supervisor exit codes: 0
COMPLETED, 2 refused, 3 lock held, 70 TRANSIENT_EXHAUSTED, 71 RESOURCE_STOP, 72 WATCHDOG, 73 INTERNAL_ERROR, 74
SRC_MANIFEST_MISMATCH, 75 CONTROLLED_STOP (E0A_REPORT.md section 7).

E4, frozen input manifest (OI-4): `C:/F07_RR001_RUN/<run_id>/INPUT_MANIFEST.json`, schema `rr001-input-manifest-1`; `files`
maps every path the runner reads, relative to the run root, to its SHA-256: `data/telemetry_seed<s>.npz`,
`ckpt/feat_seed<s>.npz` and, for each of the six models, `ckpt/model_seed<s>_<model>.npz`, `ckpt/model_seed<s>_<model>.json`
and `ckpt/model_seed<s>_<model>_first.npz` (20 files per kept seed); `code` maps `src/rr001_analysis.py` and `src/common.py`
to their SHA-256 (9e34d012801cae6ea46b2b8276527accab1daadb79a95a8c48d7ba81b50ed9bb and 9f327b6536b094b659983efaa5823d325dacf2ffaebbfe1f71d012fa75ceeb12). Hashes only; no content of the per-unit JSON is read before E5.

E5, confirmatory analysis, after the lock record (the runner verifies the lock, the seed block, the manifest and the ledger
before any inference, and the negative controls before any hypothesis):

```text
<user-home>/.cache/akis-f07-rr001/venv/Scripts/python.exe -I -B -X utf8 C:/F07_RR001_RUN/<run_id>/src/rr001_analysis.py <controlled-workspace>/CALISMALAR/60_GONDERILDI/SCI-f07-telemetry_alarm_xai --mode confirmatory --seeds 22000-22599 --allow-seeds 22000-22599 --data-dir C:/F07_RR001_RUN/<run_id>/data --ckpt-dir C:/F07_RR001_RUN/<run_id>/ckpt --published-dir C:/F07_RR001_RUN/<run_id>/ckpt --protocol <controlled-workspace>/CALISMALAR/60_GONDERILDI/SCI-f07-telemetry_alarm_xai/MD/02_design/rr001/final_candidate/F07_RR001_PROTOCOL_FINAL_CANDIDATE_20261118.md --lock-tool <controlled-workspace>/AkademikAkisMerkezi/Akis1_AnaPipeline/tools/methodology_protocol_lock.py --input-manifest C:/F07_RR001_RUN/<run_id>/INPUT_MANIFEST.json --exclusion-ledger C:/F07_RR001_RUN/<run_id>/EXCLUSION_LEDGER.json --out C:/F07_RR001_RUN/<run_id>/out
```

`--protocol` names the file that the `Protocol lock:` line hashes (this path unless the locked bytes are stored elsewhere).
`--published-dir` is the run's `ckpt/` because `run_unit.py` writes the per-unit JSON rows to `<root>/ckpt/` (lines 13 and
44). `verify_lock` starts the lock tool with the same interpreter (OI-6).

### 12.8 E2: controls in the run environment (after the lock record and the preregistration, before E3)

With the pinned interpreter, from a flat `src/` copy that carries the FINAL copy, on seeds 0-4 only, in a scratch root:

- P0: `rr001_analysis.py <project> --mode positive-control --seeds 0-4 --allow-seeds 0-4`; 22/22 PASS required.
- P0a: `rr001_analysis.py <project> --mode generator-check --seeds 0-4 --allow-seeds 0-4`; `bit_identical=True` for seeds 0-4
  and rc 0 required.
- P0b: the unchanged pipeline with the extension on seeds 0-4 into a scratch root (`code/rr001/e0a_harness.py a1 --python
  <pinned interpreter>`, as E0a A1): generator arrays 5/5, detection vectors 30/30 and native tuples 624/624 identical
  required; primary arrays identical to a run without the extension (A7).
- `check-seed-block --seeds 22000-22599 --allow-seeds 22000-22599` with the FINAL copy: 0 collisions and 0 internal derived
  collisions required.
- Selftest with the FINAL copy: 28/29 is the expected count (section 22, OI-3); the one differing sub-check, "R1-07
  confirmatory refuses 22000-22119", expects the message of the `FRESH_BLOCK`-unset branch, whereas with `FRESH_BLOCK` set
  the 120-seed subset is refused by the branch "confirmatory --seeds must equal the locked fresh block exactly (no
  subsets)". Every other sub-check must PASS.

A failure of P0, P0a or P0b stops the arm before any fresh seed (section 13, hard stops).

### 12.9 Custody of the evidence after the run

After E5, the evidence the paper depends on is copied from the working root into the project run folder
`experiments/<run_id>/` (central `EXPERIMENT_DURABILITY_AND_RECOVERY.md` section 11.2): the data or a verifiable archive of
`data/` and `ckpt/`, the immutable `src/` snapshot with `SRC_MANIFEST.json`, the configuration, seed and environment records
(`RUN_MANIFEST.json`, `pip_freeze.txt`, `platform.json`), `commands.md`, `INPUT_MANIFEST.json`, `EXCLUSION_LEDGER.json`, the
ledgers, logs and heartbeats, `out/` and the local delivery receipt. `compute_complete` (the supervisor's `COMPLETED/0`) and
`local_evidence_verified` (member-by-member SHA-256 equality with `ARTIFACT_INVENTORY.json` and `INPUT_MANIFEST.json`, with
administrative files listed apart, section 11.1) are recorded separately. `vps_folder_cleanup.py custody <project> --root
C:/F07_RR001_RUN` runs before the working root is cleaned, and nothing in the working root is deleted without the author's
decision. None of this exists before the run.

## 13. Kill and failure criteria; outcome-to-claim map (R1-03)

Predeclared criteria:

- **K-1 (primary kill).** H1 and H2 both NOT_SUPPORTED (valid run, both evaluable): the fault-type-conditional reframing
  proposed in REJECTION_RECOVERY section 9 is dropped. The manuscript keeps the aggregate negative message and reports b1 as
  a prospective test that did not demonstrate the post hoc pattern (new_evidence_plan lines 210-211).
- **K-2 (partial).** Exactly one of H1/H2 SUPPORTED: the claim narrows to the supported type.
- **K-3 (marginal non-inferiority).** An H3-H6 NOT_SUPPORTED removes that type from every "not worse than native" sentence.
- Inconclusive is not failed replication: INCONCLUSIVE_COVERAGE means no evidence either way for that type and is reported
  as such; INVALID_* means an invalid computation, not a negative result.
- **Hard stops** (confirmatory and exploratory alike): P0, P0a, P0b or E0a failure; `methodology_protocol_lock.py verify`
  rc not 0; a seed outside the allow-list or colliding with the used-seed/derived-RNG inventory; NC failure; P1 failure;
  more than 5% excluded seeds; resource ceiling; hash drift of frozen code, inputs or protocol.
- Freeze-contract continuation block: `confirmatory_on_primary_fail: forbidden`;
  `exploratory_non_rescue.authorization: none`. No re-stratification, no detector subsetting, no alternative windows or
  masses, no margin or procedure change, no added seeds, no control-driven rerun.

| Pattern | Verdicts | The paper may say | The paper may not say |
|---|---|---|---|
| O1 | H1-H6 all SUPPORTED | the central claim of section 1, with "on S fresh seeds of the unchanged generator", "averaged over the five primary detectors and their detected events" and "by more than 0.03 AUROC" / "not worse by more than 0.03"; within this generator the fixed comparison can register a native advantage over this deviation baseline | anything about real telemetry, physical realism or operations; generator independence; equivalence or adequacy of the deviation mass; a relational or any mechanism; faithfulness or causal localization; that the aggregate near-equivalence of the core layer is explained by its fault mix (no decomposition is preregistered); occlusion statements beyond the S-OCC verdicts; policy or utility statements |
| O2 | exactly one of H1/H2 SUPPORTED | the O1 statement for the supported type; for the other type the prespecified advantage was not demonstrated | "no advantage" or "below the margin" for the other type; any difference or interaction between the two types; claims about level-preserving faults in general |
| O3 | H1 and H2 NOT_SUPPORTED | the prespecified native advantage was not demonstrated for either level-preserving type; the post hoc pattern of seeds 0-4 was not replicated at the prespecified tolerance; estimates and intervals reported descriptively | that native explanations have no advantage; that the advantage is below 0.03 (no preregistered upper-bound statement exists); b1 as an answer to CONSTRUCTION-02 |
| O4 | H1 or H2 with REVERSE_DESCRIPTIVE | descriptively, the feature mass ranked the fault channels higher for that type (estimate and two-sided interval) | any confirmatory or error-rate claim about the reverse direction |
| O5 | an H3-H6 NOT_SUPPORTED | non-inferiority of the deviation mass was not demonstrated for that type | "the deviation mass suffices" or "native explanations are better" for that type |
| O6 | an H3-H6 with REVERSE_DESCRIPTIVE | descriptively, native explanations ranked better than the deviation mass by more than the tolerance for that type (exploratory) | a mechanism story; a confirmatory claim |
| O7 | INCONCLUSIVE_COVERAGE | inconclusive for that type because a primary detector detected too few events | either direction |
| O8 | INVALID_* | nothing from b1; deviation entry; a new change ID before any retry | any partial result |

Partial support yields individual claims only; a supported and an unsupported type do not establish a between-type
interaction. S-OCC verdicts may qualify O1-O2 only with an explicitly model-agnostic wording ("occlusion also ..."), and
only where S-OCC is SUPPORTED.

## 14. Deviation policy

Unchanged from V1: before outcomes, host changes, environment differences (through P0b) and unit failures are recorded
before the analysis, excluded seeds are listed with their failure records, no seed is substituted; a defect found after the
lock but before any outcome: fix, new FINAL hash, new `Protocol lock:` line, ledger entry; after outcomes are opened: no
analysis change, a defect that invalidates a computation is corrected only under a new change ID with both outputs kept.
Any analysis not listed in sections 9-10 is exploratory and cannot change a verdict. Every invalid attempt is retained.

## 15. Optional mechanism-isolating challenge family: DEFERRED (AD-8, D38)

Decision (D38, AD-8), with the reasons of V1 section 15: defer to a separate change ID. The sketched time-shift challenge is
only a sketch: a shifted segment does not automatically preserve finite-window distributions, boundary continuity, mode
composition or detection difficulty, and these would need validation before it could be called mechanism-isolating. The
deferral does not make such a family unnecessary for the wider aerospace argument; credible mission relevance still
requires competent real-data evaluation or independently justified physical challenges.

## 16. Author decisions (D38, 2026-11-18; L-04)

The author approved the V2 recommendations unchanged ("Önerileri onaylıyorum", D38). The third column is V2's
recommendation text, carried verbatim; the fourth names where FINAL implements the decision.

| ID | Decision | Approved value (D38; V2 recommendation text) | FINAL carries it in |
|---|---|---|---|
| AD-1 | Tolerances delta_S and delta_NI | 0.03 and 0.03 as an explicitly chosen ranking-scale tolerance (section 9.4), with the provenance note; alternatives 0.02, 1/22, 0.04 simulated | delta_S = delta_NI = 0.03 (sections 9.3, 9.4); code `MARGIN_SUP` and `MARGIN_NI` = `Fraction(3, 100)` (unchanged V2 constants) |
| AD-2 | Fresh seed count S | S = 600 (block 22000-22599): joint H1-H2 power 1.000 at 0.06 and 0.936 at 0.05 under the main model with `percentile_1_240`; 0.984 at 0.06 under JS90 (section 11). Alternatives 480 or 360 | S = 600 (sections 11, 12.2); code `FRESH_BLOCK` holds 600 seeds |
| AD-3 | Fresh seed block | 22000 to 22000+S-1 (section 5.1), not 21000+ and not 2000-2039 | 22000-22599 (section 5.1); code `FRESH_BLOCK = tuple(range(22000, 22600))` |
| AD-4 | Occlusion: separate secondary family or co-primary | separate secondary family (unchanged) | S-OCC1-6, adjusted separately (section 9.3) |
| AD-5 | First-alert sensitivity with native/occlusion through the in-process extension | approve; written and tested in E0a (section 12.3) | approved; extension written and tested in E0a, A7 PASS (sections 7, 12.3); code `FIRST_ALERT_EXTENSION = True` |
| AD-6 | Run environment | pin to `results/versions.txt`; gate with P0b | pinned environment built under D39, P0b PASS in it (A1); deviations DEV-F1 to DEV-F3 (sections 6, 12.6) |
| AD-7 | Host, working root and resource ceilings | local with a non-synchronised working root, or MTA; ceilings as section 12.5, sized from E0a measurements | this laptop with the working root `C:/F07_RR001_RUN/<run_id>/` (Q-03); ceilings from the pinned-environment measurement (section 12.2) |
| AD-8 | Mechanism-isolating challenge family | defer to a separate change ID | deferred (section 15) |
| AD-9 | Seeds 5-9 | excluded from every b1 analysis | seeds 5-9 stay outside every b1 analysis; the FINAL block 22000-22599 excludes them (section 5.1) |
| AD-10 | Primary target | the fixed five-detector mean with INCONCLUSIVE_COVERAGE on any coverage failure (recommended) | fixed five-detector target (sections 9.1, 9.5); code `PRIMARY` |
| AD-11 | Decision procedure | `percentile_1_240` (one-sided whole-seed percentile bound at level 1/240, rank 100 of 24,000): the only candidate whose family-wise boundary rejection has an upper 95% Monte Carlo bound <= 0.05 under the main model at every simulated S and under every stress scenario (section 9.7); percentile_1_120 is liberal and jackknife_t_1_120 is not certifiably calibrated | `percentile_1_240` (sections 9.2, 9.3, 9.7); code `DECISION_PROCEDURE = "percentile_1_240"` |

## 17. Lock, freeze and preregistration plan (actual sequence)

Done before this FINAL candidate:

1. Author decisions AD-1 to AD-11 recorded (D38, 2026-11-18 15:23 +03:00).
2. E0a passed (section 12.5): A2-A7, A9 and A10 with the anaconda interpreter; A1, A7 and A8 in the pinned environment of
   D39 (2026-11-18 18:05 +03:00).
3. This FINAL candidate and the FINAL copy of the analysis code (section 20).

Remaining, in this order; no step starts before the previous one is closed:

4. G04 gate decision on this FINAL candidate (T4: claude-fable-5-2 / max through `claude_round_guard`, after 2026-11-20 22:59
   +03:00), with the prior-art status of L-01 recorded in `MD/01_literature/closest_prior_work.md`, the open items of section
   22, and a written disposition of every finding. A finding that changes an AD value goes back to the author before the lock
   (D38); any change to this file yields a new FINAL candidate with a new SHA-256.
5. The author's lock approval (F07-RR001-PROTOCOL-LOCK-20261117).
6. On the bytes that are locked, before the lock record (V2 section 17 items 4 and 5): the candidate -> review -> decision ->
   final hash chain under `MD/03_experiments/RR001_FREEZE_<date>/`; the schema-3 prospective `EXPERIMENT_FREEZE_CONTRACT.json`
   completed from `MD/02_design/rr001/final_candidate/EXPERIMENT_FREEZE_CONTRACT.draft.json` (required metrics: per-event
   AUROC by mass and window, H1-H6 and S-OCC decisions with their bounds, NC-1 to NC-3, coverage, undefined-resample counts;
   required baselines: native, occlusion, feature, raw, chance 0.5; `evaluator_semantics: not_applicable`; the continuation
   block of section 13; the confirmatory binding with tolerances, procedure and level, B = 24,000, entropies and coverage
   rules, `reuse_policy: forbidden`; the timebase 30 s sampling, window 20, stride 5); `experiment_freeze.py <project>
   --phase prelaunch --contract <contract>` PASS; the Protocol Argument Preflight (every numeric value of this file equals the
   constants of the FINAL copy and the supervisor flags of section 12.7; `rr001_analysis.py` refuses margin and procedure
   overrides outside design mode), repeated on the locked bytes.
7. `methodology_protocol_lock.py record <project> --change-id MCC-F07-FAULT-TYPE-CONDITIONAL-20261117 --protocol <this FINAL
   file>`; the runner calls `verify` first and stops on rc 2 or 3.
8. Public preregistration (author-gated write): V1 section 17 item 6 plus `calib_sim.py`, both V2 result JSONs, the
   reconciliation, the E0a evidence, this FINAL file, the FINAL code copy, `pip_freeze.txt` and `platform.json`.
9. E2: P0, P0a and P0b in the pinned environment on scratch copies of seeds 0-4 (section 12.8).
10. E3 to E7 of section 12.1 (commands in section 12.7; custody in section 12.9).

## 18. Independent recomputation plan

Unchanged from V1 (R1 analysis recomputation from a written arithmetic specification and an input manifest, tolerance zero
for integers and rationals, the multiplicity matrix and the chosen procedure part of the specification; R2 determinism
refit of five fresh seeds chosen by `default_rng([20261117, 505]).choice(S, 5, replace=False)`; R3 code identity), with the
V2 addition that R1 recomputes the undefined-resample counts and the decision of the locked procedure exactly.

## 19. Out of scope

Unchanged: b2 (`MCC-F07-ESA-ADB-COMPETENT-ARM-20261117`); the utility/decision layer, criticality profiles and the
criticality generator; seeds 0-9 as evidence and every other used seed; the mechanism-isolating family; new detectors or
explainers; manuscript text.

## 20. Frozen inputs (SHA-256, re-hashed 2026-11-18 18:40 +03:00 by the FINAL build script; re-hashed at lock)

| File | Role | SHA-256 | Against V2 |
|---|---|---|---|
| `code/telemetry_generator.py` | V2 frozen input | 544128bf98b67c1ddc8ddfe76dbcaa2ff2c3867a429ca82cc140e08f14106fd0 | equal to V2 |
| `code/common.py` | V2 frozen input | 9f327b6536b094b659983efaa5823d325dacf2ffaebbfe1f71d012fa75ceeb12 | equal to V2 |
| `code/run_unit.py` | V2 frozen input | 5849a82c25ca802b290a1cb276ea885589c1cfdb766fcc95709c4347df5a22b8 | equal to V2 |
| `code/models.py` | V2 frozen input | f4d6b23560ca511e9299fddf2dadaed79f9979d7f8c69e5e06318f9983a7d05a | equal to V2 |
| `code/driver.sh` | V2 frozen input | dbab515a16f2436a0a29d61f7e6787a1d0a9d3bc0100ba19116c45656a0ec622 | equal to V2 |
| `github-telemetry_alarm_xai/code/make_table8_modelfree_salience.py` | V2 frozen input | 96d2c2eb53eb581fe3eea061134da5349ab409cbd8db2f25a1028637bd198aff | equal to V2 |
| `results/versions.txt` | V2 frozen input | 5958c020e44c330006236c8d3f9b48193d2bac23e0cd3a5f6a9380de438bfdb9 | equal to V2 |
| `code/rr001/rr001_analysis.py` | V2 analysis code: development copy only; never copied into a run's `src/` and never run in E2-E5 (section 12.7, OI-1) | 186ab9900fcf84d3665a2f9817b95e75352ec0df09949277eca5018484c1b1b1 | equal to V2 |
| `code/rr001/power_sim.py` | V2 design-time code | 29664555c7f58a6e67cc7bcec4ba5ec4a7c7ee660c766ba94407ad384fd78af6 | equal to V2 |
| `code/rr001/calib_sim.py` | V2 design-time code | 9ececf581642a3fa65b2196318f2d632fdb325b5bf83940bb5a68e55810a18c1 | equal to V2 |
| `code/rr001/rr001_supervisor.py` | E0a supervisor (written in E0a; the run's controller) | 452fe90a4a502602961babba9843f94c14e4f87b112b8e939b4edd1e815fa46d | new in FINAL |
| `code/rr001/run_unit_first.py` | E0a first-alert extension (AD-5) | 3a5ebb0c222f6c743a0f668beb2fd35f14bd62994da75c799953d99498c51525 | new in FINAL |
| `code/rr001/e0a_harness.py` | E0a acceptance-test harness (P0b at E2) | bc63ff2396f80946fef1bd6c1c0ecdbcd35988968bcfe0ab80004ad1ed7e425d | new in FINAL |
| `code/rr001/final_candidate/rr001_analysis.py` | FINAL copy of the analysis code; the run uses it (diff: `q1-audit/rr001_final_20261118/final_code.diff`, SHA-256 d18f68415c4ec78f3f775c062c64e8cc4f8a92cad818074ba6bd7d5ae39ec74c) | 9e34d012801cae6ea46b2b8276527accab1daadb79a95a8c48d7ba81b50ed9bb | new in FINAL |
| `q1-audit/rr001_e0a_20261118/pinned_env/environment/pip_freeze.txt` | pinned environment, `pip freeze --all` record (D39) | cd0dc349e7a4985247ceb257273ad97b44e909e93aed95b2f7f64a04c77b64a3 | new in FINAL |
| `q1-audit/rr001_e0a_20261118/pinned_env/environment/platform.json` | pinned environment, platform record (D39) | ddfbf74d2f06ae2fd089a211c2b13534c7f05512dbd1b3d9209b86ccd6b0498f | new in FINAL |
| `q1-audit/rr001_e0a_20261118/pinned_env/harness/results/measure_pinned.json` | pinned-environment measurement behind the ceilings of section 12.2 | 0d909da75d4556f8b8e7996495ef28d907a02c85d0527509b9e35c9da8996869 | new in FINAL |

Every V2 row equals its V2 value. The SHA-256 of every input file read by the positive control and the simulations (data,
checkpoints, JSON rows of seeds 0-4) is listed in both V2 result JSONs under `inputs_sha256`.

## 21. Risks and inconsistencies found in V2, with their status at FINAL

1. The V1 fresh block 21000-21599 collides at the integer level with an uninventoried criticality-analysis RNG formula
   (18 cross-generator coincidences); the V1 inventory also missed criticality seeds 200-209. Fixed: block 22000 and the
   reconciled inventory (section 5.1).
2. The 1/120 percentile bound is liberal on this ratio estimator: family-wise boundary rejection 0.0443-0.0623 across models and S (section 9.7); the recommended `percentile_1_240` costs power (section 11).
3. Under the joint event model the coupling stratum's influence variance is about 1.7 times the V1 model's (J 0.01351 vs
   MA 0.00793), because detection counts now vary with the resampled events; the stress scenarios add nothing for
   coupling (the five-seed limit is below J). The stuck stratum remains the most between-seed-sensitive (JS90 0.02365).
4. On seeds 0-4 the fixed five-detector rule leaves H1 and H2 bounds at -inf in the design run (IF and LR have few stuck and
   coupling events, so many five-seed resamples lack a detector); this is a property of five design seeds, simulated as
   negligible at S >= 120 (section 11).
5. The environment differs from `results/versions.txt` in Python, scipy, scikit-learn, torch and shap (unchanged; P0b).
6. TeX `eq:observable-deviation` adds 10^-9 to the raw-mass denominator; the runner follows the published script (no effect
   here).
7. The project-side `experiments/EXPERIMENT_REGISTRY.csv` is still missing on this host; the archive copy was used.
8. The supervisor, the extension and the frozen-layout smoke do not exist yet (E0a); the lock cannot precede them.
9. The archive RNG constant 20260904 is documented but not yet in the code inventory (FINAL copy).

Status at FINAL (2026-11-18 18:40 +03:00):

| V2 item | Status at FINAL |
|---|---|
| 1 | resolved by AD-3 (D38): block 22000-22599; FINAL check-seed-block 0 collisions (section 5.1) |
| 2 | resolved by AD-11 (D38): `percentile_1_240`; its power cost stays as stated in section 11 |
| 3 | unchanged design property; S = 600 (AD-2) was decided with it in view |
| 4 | unchanged; a property of the five design seeds, simulated as negligible at S >= 120 (section 11) |
| 5 | resolved for the run host by D39: pinned environment, P0b PASS in it; recorded deviations DEV-F1 to DEV-F3 (section 12.6) |
| 6 | unchanged (no effect here) |
| 7 | `experiments/EXPERIMENT_REGISTRY.csv` is still absent on this host (measured 2026-11-18 18:40 +03:00) |
| 8 | resolved: E0a wrote and tested the supervisor, the extension and the frozen layout (section 12.5); the lock still waits for G04 and the author (section 17) |
| 9 | resolved: 20260904 is in `EXTRA_RNG_INTEGERS` of the FINAL copy (`final_code.diff`, line 173); the integer was already caught by the `q1_audit_label_budget.py` fraction-grid entry (20260627 + 277), so the change adds the archive-constant label rather than new coverage |

## 22. Open items for G04

None of these items changes the science of sections 1-11 and 13; each is an execution or record point where V2, D38, the E0a
results or the pinned environment do not yet fit together. FINAL proposes a route and leaves the decision to G04 and the lead.

- **OI-1 (run `src/` carries the development copy).** V2 section 12.1 puts `rr001_analysis.py` into the run's flat `src/`,
  and FINAL requires the FINAL copy there; the E0a supervisor copies `code/rr001/rr001_analysis.py` (the development copy,
  `FRESH_BLOCK` unset) from `--project`. Unresolved, E5 refuses (fail-closed, no wrong result). Routes: (A) the staging tree of
  section 12.7, no code change (proposed); (B) a FINAL copy of the supervisor whose `SRC_FILES` names
  `code/rr001/final_candidate/rr001_analysis.py`, a code change that needs the supervisor selfcheck and A1/A2 again; (C)
  promoting the FINAL copy to `code/rr001/rr001_analysis.py` at the lock, which changes a frozen row of section 20.
- **OI-2 (launch freeze binding).** For a manuscript-facing JSON run manifest dated 2026-11-04 or later the central launch
  gate (`durability_plan_gate.py`, `_REQUIRED_LAUNCH_BINDING = ("freeze_id", "final_sha256")`, `freeze_contract_path`)
  requires a `freeze` object; the supervisor's `RUN_MANIFEST.json` (schema `rr001-run-manifest-1`) writes the section 10
  durability fields but no `freeze` object and no `freeze_contract_path`. A launch-binding record is needed before E3 (for
  example the central `run_manifest_writer.py` beside the supervisor's manifest, or a supervisor change with a re-test).
- **OI-3 (selftest count of the FINAL copy).** 28/29 (`q1-audit/rr001_final_20261118/logs/selftest_final.log`): the
  sub-check "R1-07 confirmatory refuses 22000-22119" expects the substring `FRESH_BLOCK` of the unset-block message; with the
  block set, the 120-seed subset is still refused, by the no-subset branch. The code was not edited. G04 may accept 28/29 as
  the expected outcome of the FINAL copy (section 12.8) or ask for a test-only change, which would give a new FINAL code hash.
- **OI-4 (E4 input-manifest writer).** E0a wrote no tool for `INPUT_MANIFEST.json`; section 12.7 fixes its content. The
  writer must hash without reading contents and should be exercised on scratch seeds 0-4 before E3.
- **OI-5 (prior-art status, L-01).** Unchanged from V2: G04 returns it and the lead records it before the lock.
- **OI-6 (lock tool under the pinned interpreter).** E5's `verify_lock` starts `methodology_protocol_lock.py` with the pinned
  interpreter; its imports are the standard library and the sibling `reviewer_request_coverage.py` (not read in this round).
  The first `verify` after the lock record should be run with the pinned interpreter.
- **OI-7 (notifications).** Central section 7 requires lifecycle notifications when `mesaj` is reachable; E0a ran without
  them (DEV-16). The launch measures whether `mesaj` exists on author-workstation and passes `--notify-cmd` if it does.

2026-11-18 18:40 +03:00;Claude Code (Windows) FINAL writer;claude-opus-5-5[1m] (max);f07-rr001-final-20261118
