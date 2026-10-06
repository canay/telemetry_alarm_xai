# ESA-ADB Mission1 bounded arm: derived evaluation outputs and verification records

Date/time: 2026-10-06 11:55 +03:00
Tool: Cowork-Claude
Model: claude-fable-5-1 (max, user-attested)
Operation ID: `f07-round-f-eswa-package-20261006`

Derived outputs of the preregistered ESA-ADB Mission1 bounded arm whose protocol, code and freeze contract are published under
`preregistrations/f07-esa-adb-20260926/` (methodology change `MCC-F07-ESA-ADB-BOUNDED-ARM-20260925`). The run completed
147/147 units on the validated resume (terminal `COMPLETED/0`, 2026-09-28); its outputs were re-verified file by file (433 files,
0 missing, 0 mismatched) and the primary endpoint was independently recomputed from the stored per-replicate scores, episodes
and channel masses (4,059 comparisons, 0 mismatches, max float difference 1.8e-12; the E3 supplement recompute agrees after
rounding to 12 decimals, with three near-tie Spearman values documented in `recompute/RECOMPUTE_E3.md`).

Contents:

- `results/DECISION_H_E1.json`: the prespecified H-E1 decision (feature-deviation mass versus native explanations, AUROC on
  annotated affected channels; verdict SUPPORTED with the manuscript boundary "within 0.06 AUROC of native explanations").
- `results/primary/`, `results/light/`: E1 (channel ranking), E2, E3 (primary only), E4 (detection, sub-period and year
  context) summaries and event rows, plus `EVAL_SUMMARY.json`, for the primary and light detector sets.
- `postrun/`: checkpoint index, output verification, produced-metrics check, timebase equivalence, calibration evidence and
  terminal status written when the run closed.
- `recompute/`: the independent recomputation records (`RECOMPUTE.json`, `RECOMPUTE_E3.json`, their Markdown reports, the
  input manifest with SHA-256 digests) and the recompute code.

Excluded, by the strict public-repository payload contract: results/primary/episode_rows.csv (43.7 MB) and results/light/episode_rows.csv (70.5 MB): per-episode derived rows, regenerable from the preregistered code; too large for the repository payload. recompute/code/*.npz episode arrays, logs and guard launch records: not scientific payload. No raw or preprocessed ESA-ADB telemetry is
redistributed; the Mission1 telemetry is available from the benchmark providers under the CC BY 3.0 IGO license.

Text files were sanitized of workspace, user-profile and machine identities (placeholders `<controlled-workspace>`,
`<user-profile>`, `<posix-home>`, `<host>`); numbers, decisions and file digests are unchanged. Interpretation boundary: a
channel-evidence test on one annotated real mission at detections near or below chance; not an alarm-utility or operational
validation.
