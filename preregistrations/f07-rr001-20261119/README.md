# Preregistration: F07-RR-001, fault-type-conditional channel-evidence positive control

Date/time: 2026-11-20T02:02:21+03:00
Operation ID: f07-rr001-public-prereg-20261120

This package freezes, before any fresh seed is generated, the protocol, the decision procedure, the code and the
pre-lock evidence of a preregistered positive control on 600 fresh seeds (22000-22599) of the unchanged core
generator of this repository. For coupling breaks and stuck sensors it tests whether the detectors' native
explanations rank the fault channels higher than an explanation-free feature-deviation mass by more than 0.03 AUROC
(H1-H2), and for bias, drift, dropout and thermal runaway whether the deviation mass is not worse by more than 0.03
(H3-H6); the procedure is a one-sided whole-seed percentile bound at level 1/240 (rank 100 of 24,000 resamples),
averaged over five fixed primary detectors. It is an assay-sensitivity test within this generator, not a test on real
telemetry. No result of this arm exists at publication time; negative, inconclusive and invalid outcomes remain
reportable, and no rescue analysis, added seed or changed margin is permitted (protocol sections 13-14).

Locked protocol: `protocol/F07_RR001_PROTOCOL_FINAL_CANDIDATE_20261118.md`, private original SHA-256
`3c2ea505d2e6195c683fe1cb41d2c053c6414cfb753e9124c5ae9089bf3c99cb` (the value of the protocol lock in LOCK_RECORD.txt). Lineage candidate: `freeze/CANDIDATE.json`,
private original SHA-256 `d90af978c5ab381a0c91894877853d96371b0d1a15bbaab8f13dbbdf6493f884` (the value of the candidate lock). Freeze contract (schema 3):
`freeze/EXPERIMENT_FREEZE_CONTRACT.json`, private original SHA-256 `a9af4d2495ac382d6238cfadbdac0184414b586723b6c0d19766c0c885c2b39c`. Lineage: candidate -> independent review (`freeze/REVIEW.json`) ->
decision (`freeze/DECISION.json`) -> final (`freeze/FINAL.json`); the contract binds all four by SHA-256. Paths inside
these records are project-relative; `PUBLIC_PACKAGE_MANIFEST.json` maps every public file to its project path.

Projections: 22 text files differ from their private originals only by the replacements listed in
`PUBLIC_PACKAGE_MANIFEST.json` (Windows user-profile path prefix, compact host token in the planned run id, controlled-workspace path prefix, physical host name, tool token in historical run ids (YYYY-MM-DD_<tool>_)); no number, threshold, hypothesis or code logic changes. Each file's
original SHA-256 and the replacement counts are in the manifest. Every other file is byte-identical to the frozen
project file.

Seed block: `SEED_ALLOW_LIST.txt`. Data: none; the generator in `code/` produces the data on the fresh seeds. Check the
files with `sha256sum -c SHA256SUMS.txt` from this folder.
