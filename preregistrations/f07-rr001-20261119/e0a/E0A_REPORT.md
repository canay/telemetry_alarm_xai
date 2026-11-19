# F07-RR-001 pre-lock step E0a: writer report (supervisor, first-alert extension, frozen flat layout, A1-A10)

Date/time: 2026-11-18 16:40 +03:00 (written 16:40-16:41; section 6.1 corrected at 16:42 after a read-back against results/a1.json)
Tool: Claude Code (Windows), E0a writer lane (`ai run`, session 9a977501-44e1-4256-ab47-a90c4f0f4ec0; account hop 2 at 16:31)
Model, if known: claude-opus-5-5[1m] / max
Operation ID: f07-rr001-e0a-20261118
Brief: `q1-audit/rr001_e0a_20261118/E0A_WRITER_PROMPT.md`; capsule `MD/_state/context_capsule_f07_20261118_e0a.json`
(validate PASS at 15:38 and again at 16:32, build_attempt_id 096CBCEB30D792FB8487C6461F9E185E0EE5D606E2C472058C72D09292B1F3F8)
Machine-readable companion: `E0A_RESULTS.json` (153,798 B, SHA-256 202a8e9bde80077e9cfd6cfb4efe7e280fdab3a5f7704d7fca8488ae48903005);
writer notes `E0A_NOTES.json` (adjudication, 23 deviations, 10 open questions); progress log `E0A_PROGRESS.md`.

## 1. Outcome

The supervisor, the first-alert extension and the frozen flat `src/` layout passed every durability test on this host
(A2-A7, A9, A10). Identity with the published seeds 0-4 artefacts is ENV_DEPENDENT: the generator and the feature units are
bit-identical, the five `hgb` model units are not (A1, and through it A8), because this host runs scikit-learn 1.9.0 instead of
the pinned 1.8.0 (AD-6). The POSIX branch of the supervisor was not executed (Windows host). Nothing touched a fresh seed,
the manuscript, `MD/`, `data/`, `ckpt/`, `results/` or `experiments/`.

| Test | Verdict | Evidence (results file; key logs) | One line of evidence |
|---|---|---|---|
| A1 | ENV_DEPENDENT | `results/a1.json`; `logs/a1/`; `logs/second_method_generator_check.log` | COMPLETED/0, 40 units; generator arrays of seeds 0-4 bit-identical (two methods); feature units bit-identical; detection vectors 25/30 and native tuples 608/624 identical, every difference in the five hgb units |
| A2 | PASS | `results/a2.json`; `logs/a2/`; `roots/a2_interrupt/` | CTRL_BREAK during `model:0:iforest` -> CONTROLLED_STOP/75, partial outputs moved aside; hard kill during `model:1:iforest` -> no terminal written, unit gone; restart refused at heartbeat age 25.3 s; stale lock cleared at 125.2 s (> 120 s) with PID dead; COMPLETED/0; 4 + 12 completed units `skipped_validated` with unchanged hashes and mtimes; 100 files equal to A1 (JSON except `runtime`) |
| A3 | PASS | `results/a3.json`; `logs/a3/` | truncated `feat_seed0.npz` and `model_seed0_pca.json` planted before their units were moved aside first; truncated `model_seed0_hgb.npz` and `model_seed0_lr.json` of completed units were caught at resume (BadZipFile, JSONDecodeError), moved aside, recomputed; 20 files equal to A1 |
| A4 | PASS | `results/a4.json`; `logs/a4/` | external kill of `model:0:dtree` (no traceback, rc 1) -> transient, new attempt completed; corrupt input copy of `feat:1` -> two attempts with the identical signature `zipfile.BadZipFile: File is not a zip file | ...line 1416, in _RealGetContents` on identical inputs -> seed 1 excluded; ledger accepted by `load_exclusion_ledger` from `<root>/src`; the same ledger with one altered log hash rejected |
| A5 | PASS | `results/a5.json`; `logs/a5/` | per-unit timeout 16 s (this test only): `model:0:iforest` stopped twice at 16.16 s by CTRL_BREAK (exit 124, raw 0xC000013A), workers gone; timeout ledger entry with `timed_out: true` on both attempts accepted by `load_exclusion_ledger` |
| A6 | PASS | `results/a6.json`; `logs/a6/`; A2 for the second half | heartbeat 1 s (this test only): 27 advancing pairs (timestamp and process-tree CPU) during `model_0_iforest__a01__20261118T132937934795Z`; 94 records carry the section 8.1 fields; heartbeat.json equals the last jsonl record; after both A2 interruptions the heartbeat shows the new attempt and the new worker PID |
| A7 | PASS | `results/a7.json`; `logs/a7/`; `results/a7_design_on_a1/` | run without the extension: 70 primary files identical to A1 (npz bytes; JSON except `runtime`); extension files present and valid for 30/30 units; `rr001_analysis` design run on A1 accepted them (`first_alert_extension_present: true`) |
| A8 | ENV_DEPENDENT (harness FAIL, adjudicated) | `results/a8.json`; `logs/a8/`; `E0A_NOTES.json` -> adjudicated_verdicts.A8 | positive-control on the scratch checkpoints 9/22 (P0-1 624/624; P0-2 values move with the hgb units); control on the project's own checkpoints from the flat `src/` copy 22/22; design EXPLORATORY_DESIGN_RUN; selftest 29/29 on a view of the scratch outputs and 29/29 on the project; confirmatory refusal "FRESH_BLOCK is unset"; the one failing harness check is the writer's own information sub-check (see 6.8) |
| A9 | PASS | `results/a9.json`; `logs/a9/` | second `run` on a live root: rc 3 "single-writer lock held", lock file unchanged, every events.jsonl record from the first controller (PID 30140), which completed COMPLETED/0 |
| A10 | PASS | `results/a10.json`; `logs/a10/`; `roots/a10_*` | COMPLETED/0 (A1), CONTROLLED_STOP/75 (A2), FAILED/73 controller exception, FAILED/72 watchdog, FAILED/71 resource stop, FAILED/70 transient exhausted, FAILED/74 src mismatch: STATUS.md, RUN_MANIFEST.json terminal and run_status.json agree with the process exit code, end time present, inventory hash matches; central `controlled_exit_supervisor.py` restarted a CONTROLLED_STOP/75 run to COMPLETED/0 |

Additional checks (`results/final.json`): frozen files equal at start and end and to V2 section 20 (PASS); 70 published
identity inputs unchanged (PASS); evidence folder 420+ files, every file < 1 MB, total about 2.6 MB (PASS); no `__pycache__`
in `code/rr001` (PASS); write-boundary check FAIL on one file, `MD/_state/WRITER_LEASE.json`, which the `ai run` launcher
refreshes (tool `ai-run`, PID 10592; also named in `writer_run/ai_run.log`), not this writer (DEV-23).

## 2. Created files

| File | Bytes | SHA-256 |
|---|---|---|
| `code/rr001/rr001_supervisor.py` | 105,386 | 452fe90a4a502602961babba9843f94c14e4f87b112b8e939b4edd1e815fa46d |
| `code/rr001/run_unit_first.py` | 8,558 | 3a5ebb0c222f6c743a0f668beb2fd35f14bd62994da75c799953d99498c51525 |
| `code/rr001/e0a_harness.py` | 78,969 | bc63ff2396f80946fef1bd6c1c0ecdbcd35988968bcfe0ab80004ad1ed7e425d |
| `q1-audit/rr001_e0a_20261118/E0A_RESULTS.json` | 153,798 | 202a8e9bde80077e9cfd6cfb4efe7e280fdab3a5f7704d7fca8488ae48903005 |
| `q1-audit/rr001_e0a_20261118/E0A_NOTES.json` | 11,812 | e1727aae23bcf2f4b90eac9a5b44982a1ec98e35c4bd45dfa1c656bcd71e42bf |
| `q1-audit/rr001_e0a_20261118/RUN_MANIFEST_TEMPLATE_S600.json` | 9,355 | f4838c6f8146c58b288a121253819469d5251a49029e4737515f77b57177d54b |
| `q1-audit/rr001_e0a_20261118/logs/T1_baseline.log` | 10,707 | b9ad3b1b897359f24bcdeacaf64e5271f10474b8ce4e3ae81653eac39fb01f46 |
| `q1-audit/rr001_e0a_20261118/logs/second_method_generator_check.log` | - | 99c845d8b672b7b55ec225167d2b383e3608bebe52b778b17ec892e6ee55721e |
| `results/a1.json` ... `results/a10.json`, `measure.json`, `final.json` | - | 7cef622e..., e67b8884..., fed6b53b..., 643f3c84..., 121fb01f..., bd80e678..., b8002ac7..., dc84e04d..., c0baeee8..., ca8329c2..., 449fd5ae..., 3329da80... |

Every file of the evidence folder is listed with bytes and SHA-256 in `E0A_RESULTS.json` -> `evidence_files` (423 entries,
re-hashed against the disk after writing: 0 mismatches). `E0A_PROGRESS.md` keeps growing after that listing (its listed hash
is the 16:39 state); this report and `E0A_RESULTS.json` are not in the list (self-reference). No helper module was created.
`run_unit_first.py` and `rr001_supervisor.py` were not edited after the tests, so every scratch `src/` copy equals them;
`e0a_harness.py` got the `aggregate` step after all tests (A1 ran with 93c98904..., A2-A10 with 1cccacca..., see DEV-08).
Scratch roots (not deleted): `C:/F07_RR001_E0A/` with `a1_reference`, `a2_interrupt`, `a3_truncated`, `a4_failures`,
`a5_timeout`, `a6_liveness`, `a7_noext`, `a8_view`, `a8_selftest_scratch` (empty), `a9_lock`, six `a10_*` roots,
`dev_smoke`, `t2_smoke`, `t2_smoke_noext`; each root's terminal label, sessions and ARTIFACT_INVENTORY.json hash are in
`E0A_RESULTS.json` -> `scratch_roots`.

## 3. Frozen files, start and end

Start: GNU `sha256sum` at 15:51:35 (`logs/T1_baseline.log`). End: Python `hashlib` in `results/final.json` (16:38) and
`sha256sum` again for the final message. All ten equal and equal to V2 section 20.

| File | SHA-256 (start = end) |
|---|---|
| `code/run_unit.py` | 5849a82c25ca802b290a1cb276ea885589c1cfdb766fcc95709c4347df5a22b8 |
| `code/models.py` | f4d6b23560ca511e9299fddf2dadaed79f9979d7f8c69e5e06318f9983a7d05a |
| `code/common.py` | 9f327b6536b094b659983efaa5823d325dacf2ffaebbfe1f71d012fa75ceeb12 |
| `code/telemetry_generator.py` | 544128bf98b67c1ddc8ddfe76dbcaa2ff2c3867a429ca82cc140e08f14106fd0 |
| `code/driver.sh` | dbab515a16f2436a0a29d61f7e6787a1d0a9d3bc0100ba19116c45656a0ec622 |
| `code/rr001/rr001_analysis.py` | 186ab9900fcf84d3665a2f9817b95e75352ec0df09949277eca5018484c1b1b1 |
| `code/rr001/power_sim.py` | 29664555c7f58a6e67cc7bcec4ba5ec4a7c7ee660c766ba94407ad384fd78af6 |
| `code/rr001/calib_sim.py` | 9ececf581642a3fa65b2196318f2d632fdb325b5bf83940bb5a68e55810a18c1 |
| `github-telemetry_alarm_xai/code/make_table8_modelfree_salience.py` (V2 section 20) | 96d2c2eb53eb581fe3eea061134da5349ab409cbd8db2f25a1028637bd198aff |
| `results/versions.txt` (V2 section 20) | 5958c020e44c330006236c8d3f9b48193d2bac23e0cd3a5f6a9380de438bfdb9 |

## 4. Environment record

- Host author-workstation, Windows-11-10.0.26300-SP0, AMD64, Intel64 Family 6 Model 154, 12 logical CPUs, RAM 16,837,500,928 B;
  C: free 86,922,199,040 B at 15:51 (85.5-87 GB during the work).
- Interpreter `<user-home>\anaconda3\python.exe` for the supervisor, the units and the runner: python 3.12.7, numpy 2.3.5,
  scipy 1.18.0, sklearn 1.9.0, matplotlib 3.11.1, torch 2.11.0+cpu, shap 0.52.0. Pinned (`results/versions.txt`): python
  3.12.12, numpy 2.3.5, scipy 1.17.1, sklearn 1.8.0, matplotlib 3.10.8, torch 2.10.0, shap 0.50.0. Nothing was installed or
  downloaded.
- Units: `python -I -B -X utf8 <script>` with cwd `<root>/src`, inherited environment plus `OMP_NUM_THREADS=1`; variable names
  present: PYTHONIOENCODING, PYTHONUTF8, PYTHONDONTWRITEBYTECODE (ignored under `-I`); BELOW_NORMAL_PRIORITY_CLASS; one
  worker; Job Object per attempt (kill-on-close, CPU accounting, PID list, peak memory). The generator writes
  `../data/telemetry_seed<s>.npz` relative to its working directory (`telemetry_generator.py` line 172), so with cwd
  `<root>/src` it writes `<root>/data/`; `run_unit.py`'s `BASE` is `<root>`.
- `psutil` 5.9.0 is installed but not used (stdlib only: ctypes kernel32 on Windows, /proc on Linux).

## 5. Measurements (A1, uncontended, 5 seeds x 8 units) and derived ceilings for S = 600

| Unit | n | wall mean (max) s | CPU mean (max) s | output bytes (mean) | peak memory max B |
|---|---|---|---|---|---|
| gen | 5 | 1.431 (2.032) | 1.209 (1.547) | 2,931,325 | 73,428,992 |
| feat | 5 | 3.828 (4.532) | 3.563 (4.172) | 4,924,151 | 182,464,512 |
| model:lr | 5 | 4.237 (6.547) | 3.713 (5.094) | 70,026 | 205,606,912 |
| model:dtree | 5 | 6.143 (8.812) | 5.644 (7.656) | 12,875 | 284,893,184 |
| model:iforest | 5 | 22.841 (27.625) | 21.472 (25.516) | 52,876 | 296,751,104 |
| model:hgb | 5 | 9.265 (12.875) | 8.206 (10.891) | 77,941 | 286,744,576 |
| model:pca | 5 | 3.181 (4.531) | 2.809 (4.188) | 75,543 | 176,230,400 |
| model:ae | 5 | 13.456 (17.313) | 12.428 (15.391) | 76,160 | 421,830,656 |

Per seed (unit wall s / CPU s / output bytes): seed 0 76.423 / 69.422 / 8,191,259; seed 1 77.001 / 67.766 / 8,226,958;
seed 2 55.094 / 51.531 / 8,223,820; seed 3 56.107 / 52.625 / 8,216,079; seed 4 57.295 / 53.875 / 8,246,364. Means: CPU
59.044 s, unit wall 64.384 s, controller session wall 66.334 s, output 8,220,896 B per seed.

Derived for S = 600 (`results/measure.json` -> `derived_ceilings_S600`; template `RUN_MANIFEST_TEMPLATE_S600.json`):

- CPU ceiling = min(3 x 59.044 x 600, 3 x 40 x 600) = min(106,278.8, 72,000) = **72,000 CPU s** (cap binding; expected
  35,426.3 s).
- Disk ceiling = 2 x 8,220,896 x 600 = **9,865,075,200 B** (expected outputs 4,932,537,600 B); free-space reserve **20 GB**.
- ETA = 66.334 s x 600 = 39,800.3 s = **11.06 h** with one worker on this host; whole-run watchdog = 1.5 x ETA =
  **59,700.4 s**.
- Per-unit timeout **600 s**; the longest measured unit took 27.625 s (headroom 21.7x).
- The template carries all 31 fields of central section 10 (checked mechanically: none missing) plus
  `host_selection_basis`.

## 6. Test notes

6.1 A1. Comparators work on arrays (stdlib npy reader: dtype, shape, payload bytes), not npz file bytes; npz files differ from
the published Linux files in zip `create_system` only. Positive controls in the same run: one flipped byte of `Xte`, one
flipped detection bit and one altered rank were each reported as exactly one difference. Model-unit array differences per
unit (count, max |diff|): hgb units differ in `att_nat`, `att_occ`, `det` (2, 4, 2, 1, 1 events), `ms_te`, `thr` (max
|ms_te diff| 0.27-0.46); lr, pca and ae units differ only below the detection decision (largest `ms_te` difference: lr 0.0105,
pca 1.09e-11, ae 5.43 for seed 2), with identical detection vectors and tuples; dtree identical; iforest `ms_te` differs in
2-5 elements by at most 1.1e-16 (seed 4 also one `att_occ` element by 1.1e-16). Full table: `results/a1.json` ->
`model_units` (figures read back from that file). Second method: `rr001_analysis --mode
generator-check` from the A1 flat `src/` copy regenerated seeds 0-4 and found them bit-identical (rc 0,
`logs/second_method_generator_check.log`).

6.2 A2. Default heartbeat 60 s. Session 1: 4 units completed, `model:0:iforest` interrupted after it had written its npz and
JSON; CTRL_BREAK_EVENT to the controller's process group; the controller stopped the unit (CTRL_BREAK to the unit's own
group), recorded the attempt `cancelled`, moved both partial files into `attempts/model_0_iforest/<attempt>/`, wrote
CONTROLLED_STOP/75 and exited 75. Session 2: resumed, 4 units `skipped_validated`, then hard kill (TerminateProcess of the
controller only) during `model:1:iforest` after its partial outputs existed; the Job Object killed the unit; no terminal
status; lock left. Session 3a (immediately): refused, rc 3 (PID dead but heartbeat 25.3 s old < 120 s). Session 3 (after
99.7 s wait): stale lock moved to `attempts/_stale_locks/`, evidence recorded (PID dead, heartbeat 125.2 s > 120 s); session
2 marked `interrupted_unknown`; the running attempt finalised `cancelled`/`interrupted_unknown` with its partial outputs moved
aside; 12 units `skipped_validated`; COMPLETED/0.

6.3 A3 and A4 used `plan` (dry run) and the test hook `--test-pause-before feat:1` (recorded in the session record) to
corrupt the input copy deterministically between `gen:1` and `feat:1`.

6.4 A5. Per-unit timeout 16 s and kill grace 5 s for this test only; the other units of seed 0 run below 9 s in A1.

6.5 A6. Interval 1 s for this test only (no A1 unit lasts two 60 s intervals). The first samples: CPU 0.0 s at 0.015 s
elapsed, 0.81 s at 0.88 s, 1.77 s at 1.91 s; sampled PID list from the Job Object.

6.6 A7. The extension wraps `models.fit_model` in the unit's own process, calls the unchanged `run_unit.unit_model`, then
computes the first-alert attributions; primary npz files are byte-identical with and without it.

6.7 A9/A10. Refusals before the lock write nothing (rc 2 usage or refused resume, rc 3 lock held). Test hooks
(`--test-raise-after-units`, `--test-controlled-stop-after-units`) and lowered limits (watchdog 6 s, disk ceiling 4 MB) are
recorded per root.

6.8 A8 adjudication. The harness verdict is FAIL because of one information sub-check that the writer added: positive-control
with the A1 scratch checkpoints against the published `results/raw` JSON. The writer expected rc 0 or 2; the runner raised
`INVALID_SELF_CONSISTENCY: seed 0 hgb: detected events differ from the JSON rows` (uncaught, rc 1), which is the refusal
protocol P1(e) requires when a detection vector and its JSON rows disagree. The protocol's A8 conditions are met as
described in the table; the 22/22 count is reached on the project's own checkpoints and not on the scratch ones, which
follows A1. Not re-run, not tuned (`E0A_NOTES.json` -> adjudicated_verdicts.A8).

## 7. Supervisor review map (`code/rr001/rr001_supervisor.py`)

Module docstring: units, signal and kill mapping (Windows CTRL_BREAK_EVENT through new process groups then
TerminateJobObject or `taskkill /F /T`; POSIX SIGTERM to the process group then SIGKILL, PR_SET_PDEATHSIG), exit codes,
failure taxonomy, test hooks. Line anchors: `npz_read` 312; validators 392-540 (`validate_gen`, `validate_feat`,
`validate_model`, `validate_unit`); Windows `Job` 642; `kill_tree_hard` 759; `graceful_signal` 777; `parse_traceback` 791;
`durability_preflight` 885; `cmd_init` 963; `Controller` 1047 (`heartbeat` 1099, `acquire_lock` 1167, `stale_lock_evidence`
1194, `verify_src` 1240, `move_aside` 1259, `completed_valid` 1297, `resource_problem` 1316, `run_attempt` 1347,
`decide_after_failure` 1519, `exclude_seed` 1539, `write_terminal` 1559, `main` 1625); `cmd_plan` 1846; `cmd_selfcheck`
1902. Exit codes: 0 COMPLETED, 2 refused (no write), 3 lock held (no write), 70 TRANSIENT_EXHAUSTED, 71 RESOURCE_STOP, 72
WATCHDOG, 73 INTERNAL_ERROR, 74 SRC_MANIFEST_MISMATCH, 75 CONTROLLED_STOP. Run-root files: RUN_MANIFEST.json (plan,
settings, durability_preflight, sessions, terminal), STATUS.md, run_status.json, SRC_MANIFEST.json, EXCLUSION_LEDGER.json
(`rr001-exclusion-ledger-1`), ledger/attempts.jsonl (append-only record versions), events.jsonl, heartbeat.jsonl,
heartbeat.json, ARTIFACT_INVENTORY.json, src/, data/, ckpt/, logs/<unit>/<attempt>.log, attempts/<unit>/<attempt>/.

## 8. Deviations (full reasons in `E0A_NOTES.json`)

DEV-01 environment not pinned (AD-6); DEV-02 unit environment versus `driver.sh` (no extra variable; PYTHONPYCACHEPREFIX not
needed under `-I -B`; one worker; below-normal priority); DEV-03 POSIX branch not executed; DEV-04 init defaults are the V2
planning values, the derived ceilings must be passed explicitly; DEV-05 test-only lowered values (A5 16 s, A6 1 s, A10 6 s
and 4 MB); DEV-06 seed subsets (A1, A2, A7 all five seeds); DEV-07 three concurrent streams after A1; DEV-08 harness
versions; DEV-09 A8 adjudication; DEV-10 selftest through a project-shaped view; DEV-11 where each status value lives (no
UNITS.json written); DEV-12 watchdog per controller session; DEV-13 every controlled stop ends CONTROLLED_STOP/75; DEV-14
retry accounting (dead-controller interruptions count, controlled stops do not, `--human-reviewed` resets); DEV-15 units of
an excluded seed stay unrun; DEV-16 notifications not configured; DEV-17 typed docstring stamps versus measured file times
and one corrected progress stamp; DEV-18 account switch and context boundary at 16:31:38 with recovery; DEV-19 first-alert
occlusion generator (one per unit, replicate by replicate); DEV-20 confirmatory refusal with `--seeds 22000-22599`
(argument-level, nothing read); DEV-21 writer start 15:38:11 for the changed-files check; DEV-22 timeout exit codes 124/137
with the raw Windows code kept; DEV-23 WRITER_LEASE.json written by the launcher.

## 9. Open questions for the lead (`E0A_NOTES.json` -> open_questions)

Q-01 repeat A1 and A8 in the pinned environment before the lock or only at E2 (P0b)? Q-02 accept the capped CPU ceiling
72,000 s? Q-03 host choice (11.06 h with one worker here; compare mta-cuda; no two-worker mode). Q-04 watchdog per session or
cumulative? Q-05 count dead-controller interruptions in the transient budget? Q-06 run the remaining units of an excluded seed?
Q-07 confirm the first-alert occlusion generator reading for FINAL. Q-08 positive-control mode raises INVALID_* uncaught
(rc 1); acceptable? Q-09 run selfcheck, A1, A2, A5, A10 on MTA Linux with `--python`? Q-10 keep the planning defaults in
code and pass the derived ceilings explicitly, or change the defaults in FINAL (would need a re-test)?

## 10. Read record (owner files read in full; last line reached)

Capsule full reads: CS_CE_IS_MANUSCRIPT_STANDARD.md 992; EXPERIMENT_DURABILITY_AND_RECOVERY.md 1145;
MANUSCRIPT_QUALITY_PROFILES.json 157; METHODOLOGY_CHANGE_CONTROL.md 183; powershell_windows_card.md 303 (re-read after the
boundary); python_ml_environment.md 214; state_workflow_card.md 274; OPERATIONAL_MEMORY_STANDING.md 266 (re-read);
REFERENCE_INTEGRITY_GATE.md 522; STUDY_DESIGN_AND_EXPERIMENTS.md 1047; Prompt-02 48; claim_boundary_rules.md 76;
writing_principles.md 106; MANUSCRIPT_QUALITY_CONTRACT.json 561; METHODOLOGY_CHANGE_LEDGER.md 1580;
PROJECT_STATE_MAKALE_KUNYE.json 2693; PROJECT_RULES.md 24 (re-read). Bounded: HANDOFF.md 4537-4591, HUMAN_TASKS.md
2810-2836, JOURNAL_PLAN.md 2084-2102, QUALITY_LEDGER.md 3512-3554. Also reads: V2 protocol 817; V2 change log 172;
rr001_analysis.py 1523; run_unit.py 204; models.py 124; common.py 92; telemetry_generator.py 173; driver.sh 37;
versions.txt 7; controlled_exit_supervisor.py 154. Brief 170; DECISION_LOG D38 2722-2753. After the boundary:
STATE_AND_HANDOFF.md recovery section 1479-1570, SKILL_RUNTIME_ROUTES.md 1112, SKILL_BRIDGE.md 210.

## 11. Commands for the lead's verification

```text
cd <controlled-workspace>/CALISMALAR/60_GONDERILDI/SCI-f07-telemetry_alarm_xai
sha256sum code/run_unit.py code/models.py code/common.py code/telemetry_generator.py code/driver.sh code/rr001/rr001_analysis.py code/rr001/power_sim.py code/rr001/calib_sim.py
python -I -B -X utf8 C:/F07_RR001_E0A/a1_reference/src/rr001_analysis.py "<controlled-workspace>/CALISMALAR/60_GONDERILDI/SCI-f07-telemetry_alarm_xai" --mode generator-check --seeds 0-4 --allow-seeds 0-4
python -I -B -X utf8 C:/F07_RR001_E0A/a1_reference/src/rr001_analysis.py "<controlled-workspace>/CALISMALAR/60_GONDERILDI/SCI-f07-telemetry_alarm_xai" --mode selftest --seeds 0-4 --allow-seeds 0-4 --scratch-root C:/F07_RR001_E0A/a8_selftest_scratch
python -X utf8 <controlled-workspace>/AkademikAkisMerkezi/Akis1_AnaPipeline/tools/unlogged_writes.py "<controlled-workspace>/CALISMALAR/60_GONDERILDI/SCI-f07-telemetry_alarm_xai" --log q1-audit/rr001_e0a_20261118/E0A_PROGRESS.md
python -I -B -X utf8 code/rr001/e0a_harness.py a1 --python <interpreter> --tag <label>    (repeat in another environment)
```

Expected: the eight frozen digests of section 3; `bit_identical=True` for seeds 0-4 and rc 0; `SELFTEST PASSED (29/29)`.

2026-11-18 16:40 +03:00;Claude Code (Windows) E0a writer;claude-opus-5-5[1m] (max);f07-rr001-e0a-20261118
2026-11-18 16:42 +03:00;Claude Code (Windows) E0a writer;claude-opus-5-5[1m] (max);f07-rr001-e0a-20261118 (read-back correction of section 6.1: pca and iforest difference figures)
