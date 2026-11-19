# F07-RR-001: fresh block 22000-22599 checked with the central seed_disjointness tool

Date/time: 2026-11-18 09:39 +03:00
Tool: Claude Code (Windows) lead
Model, if known: claude-opus-5-5 (max)
Operation ID: f07-rr001-g04-fable-20261118
Rule: `Akis1_AnaPipeline/STUDY_DESIGN_AND_EXPERIMENTS.md` -> Multi-Seed And Repeat Protocol: a claim that a preregistered seed block is fresh cites the output of `Akis1_AnaPipeline/tools/seed_disjointness.py check` (added 2026-11-18 by AkisDev AD-20261117T212750614986Z-9a4a6b4672fe).
Tool version: `seed_disjointness.py` SHA-256 4FED8CAA0C93E66078102B9B6DD6C8FF6595DA5386E4CBEEE369E41CDBD95ABD.

## Result

The candidate block 22000-22599 (S = 600, AD-2 and AD-3 of protocol V2) has no exact collision with any used seed, and no formula value inside the block for any analysable RNG formula over the variable domains this project actually used. Every run passed its mandatory positive control.

Scan (identical in every run): 1146 Python files (58 RNG constants, 792 RNG formulas, 156 not analysable RNG arguments), 1 record file under experiments/, 21 zips (1806 members read), 92 distinct used seeds.

| Run | Variable ranges (`--range`) | Positive control (`--known-used`) | Exit | Collisions | Formula hits |
|---|---|---|---|---|---|
| D0 | none (tool default 0-1000 for every variable) | 2007 found | 1 | 0 | 8 (see below) |
| D1 | seed=0-29, rep_seed=0-2, rep=0-2 | 2007 found | 0 (PASS) | 0 | 0 |
| D2 | seed=200-209, rep_seed=100-902, rep=100-902 | 100007 found | 0 (clean) | 0 | 0 |
| D3 | seed=300-319, rep_seed=0-2, rep=0-2 | 2007 found | 0 (PASS) | 0 | 0 |
| D4 | seed=1000-1039, rep_seed=0-2, rep=0-2 | 2007 found | 0 (PASS) | 0 | 0 |

Command shape: `python <central>/Akis1_AnaPipeline/tools/seed_disjointness.py check <project> --block 22000-22599 --known-used <seed> [--range <var>=<lo>-<hi>]...`. A first D2 attempt with `--known-used 2007` stopped with exit 3 (CONTROL_FAILED), as it should: 2007 = 1000*2 + 7 lies outside rep_seed 100-902; the rerun used 100007 = 1000*100 + 7 (core seed 1, replicate 0), which the tool found.

Why D1-D4 and not one run: the tool takes one contiguous range per variable name, and the same name carries different domains in different files. The union of D1-D4 covers every value the analysable variables took in this project: `seed` (core generator 0-9; criticality generator 0-29, 200-209, 300-319, 1000-1039), `rep_seed` and `rep` (100*s + r with r = 0-2 for core seeds 0-9, i.e. 0-2 and 100-902).

The eight D0 hits are values of variables outside those domains: 22007 = 1000*rep_seed + 7 and 1000*rep + 7 at 22 (never a used rep_seed), and 22032, 22129, 22226, 22323, 22420, 22517 = 97*seed + 13 at seed 227-232 (never a used core seed). They come from `code/models.py`, `code/run_unit.py` and their copies under `.orchestrator/snapshots/`, `archive/` and the blind replication packages.

The 156 formulas the tool marks "not analysable (read by hand)" (for example the criticality analysis formulas 10000019*seed + 100003*M.MODELS.index(model) + ..., 70000027*seed + ..., `SeedSequence([20260904, int(seed), 431])`, and this arm's own list entropies) are the ones protocol V2 analyses by hand in `code/rr001/rr001_analysis.py` (`RNG_FORMULAS`, `--mode check-seed-block`: 22000-22649, 0 collisions, 0 internal coincidences; `MD/02_design/rr001/SEED_INVENTORY_RECONCILIATION_20261117.md`). The archive constant 20260904 cannot fall inside 22000-22599.

2026-11-18 09:39 +03:00;Claude Code (Windows) lead;claude-opus-5-5 (max);f07-rr001-g04-fable-20261118
