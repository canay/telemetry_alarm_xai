#!/usr/bin/env python3
"""F07-RR-001 fault-type-conditional channel-evidence analysis (runner skeleton), protocol candidate V2.

Date/time: 2026-11-17 21:53 +03:00 (V1 written); 2026-11-17 22:28 +03:00 (V1 amended); 2026-11-17 23:14 +03:00 (V2)
Tool: Claude Code (Windows), protocol-drafting subagent (V1) and protocol-writing subagent (V2) of the lead session
Model, if known: claude-opus-5-5
Operation ID: f07-rejection-recovery-b-mcc-20261117 (lead operation)
Change ID: MCC-F07-FAULT-TYPE-CONDITIONAL-20261117 (ACCEPT_PREPARATION_ONLY; protocol CANDIDATE, NOT locked)
Protocol candidate: MD/02_design/rr001/F07_RR001_PROTOCOL_CANDIDATE_V2_20261117.md (the V1 byte copy of this file is in
MD/02_design/rr001/candidate_v1_snapshot/). V2 implements the review1 dispositions R1-01 (REVERSE descriptive only;
candidate decision procedures), R1-04 (fixed five-detector target; undefined resamples), R1-06 (required detector
count from the family), R1-07 (confirmatory safeguards), R1-08 (first-alert occlusion; no silent drop; frozen flat
src/ layout), R1-09 (seed-jackknife t bound for the ratio estimator) and L-02 (NC-3 coverage failure is unevaluable)
of q1-audit/rr001_protocol_review_20261117/REVIEW1_DISPOSITION.md.

Usage (Windows host; pass the project root explicitly; -B keeps bytecode caches away from the frozen code):
  python -I -B -X utf8 code/rr001/rr001_analysis.py <project> --mode positive-control --seeds 0-4 --allow-seeds 0-4
  python -I -B -X utf8 code/rr001/rr001_analysis.py <project> --mode generator-check  --seeds 0-4 --allow-seeds 0-4
  python -I -B -X utf8 code/rr001/rr001_analysis.py <project> --mode design --seeds 0-4 --allow-seeds 0-4 \
         --procedure percentile_1_240 [--out DIR]
  python -I -B -X utf8 code/rr001/rr001_analysis.py <project> --mode selftest --seeds 0-4 --allow-seeds 0-4 \
         --scratch-root SCRATCH
  python -I -B -X utf8 code/rr001/rr001_analysis.py <project> --mode check-seed-block --seeds 22000-22649 --allow-seeds 22000-22649
  python -I -B -X utf8 <run>/src/rr001_analysis.py <project> --mode confirmatory --seeds A-B --allow-seeds A-B \
         --data-dir RUN/data --ckpt-dir RUN/ckpt --published-dir RUN/ckpt --protocol FINAL --lock-tool LOCKPY \
         --input-manifest RUN/INPUT_MANIFEST.json [--exclusion-ledger RUN/EXCLUSION_LEDGER.json] --out RUN/out

Modes
  positive-control  Seeds 0-4 only, stored outputs only, nothing refitted (protocol P0): (P0-1) the 624 published
                    native (hit1, hit3, rank) tuples of results/raw/model_seed<s>_<model>.json and the 471/153
                    single/two-channel event mix; (P0-2) the exploratory pooled per-type and per-detector
                    feature-minus-native AUROC numbers and shares of REJECTION_RECOVERY_ESWA_20261117.md section 5A.
  generator-check   Seeds 0-4 only (protocol P0a). Regenerates each seed with the unchanged generator into a temporary
                    directory and compares every stored array bit for bit. Nothing is written to the project.
  design            Seeds 0-4 only. Exercises the full analysis code path on the exploratory seeds with one candidate
                    decision procedure. Every number is exploratory design input (labels EXPLORATORY_*).
  selftest          Seeds 0-4 only. Exercises the V2 safeguards (R1-04, R1-06, R1-07, R1-08, L-02, the four candidate
                    decision procedures, the confirmatory refusals) on the stored seeds 0-4 and on scratch copies that
                    are written ONLY under --scratch-root and removed afterwards.
  confirmatory      Fresh seeds only. Refuses to run while FRESH_BLOCK, DECISION_PROCEDURE (AD-11) or
                    FIRST_ALERT_EXTENSION (AD-5) is unset. Verifies the protocol lock, the full seed and derived-RNG
                    collision check, the frozen input/code manifest, the exclusion ledger, completeness, feature
                    recomputation, detection-vector reconstruction and replicate completeness BEFORE any inference;
                    negative controls come before any hypothesis.
  check-seed-block  Checks a candidate fresh block against the used-seed inventory and the derived RNG integers.
  layout-probe      Prints the import layout (development or frozen flat src/) and exits.

Every per-event channel-ranking AUROC (TeX eq:esa-auroc with C = 12 and fault set = primary plus recorded secondary
channel) is an exact multiple of 1/440, because |F| is 1 or 2 (denominators 22 and 40). All sums are kept as integers
on that grid and every threshold decision (margins, control bands, coverage, bound comparisons) is made in exact
rational arithmetic (central rule AD-20261102T182522411687Z-c1af62740f4a); floats are used only for reporting and for
locating order statistics before their exact resolution. The jackknife-t quantile is a rational rounded UP to 1e-9.
"""
import argparse
import csv
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# R1-08: a frozen run keeps byte copies of this file, common.py, the generator, run_unit.py and models.py side by side
# in <run>/src/ ("frozen_flat_src"), and only that folder is put on sys.path. In the development tree this file sits in
# code/rr001/ and imports from code/. python -I never adds the script folder by itself, so the insert is explicit.
if os.path.isfile(os.path.join(HERE, "common.py")):
    CODE_DIR, LAYOUT = HERE, "frozen_flat_src"
else:
    CODE_DIR, LAYOUT = os.path.dirname(HERE), "development"
sys.path.insert(0, CODE_DIR)
import common as _common  # noqa: E402
from common import NCH, NFEAT_PER_CH, W, window_features, windows_of_event  # noqa: E402

if os.path.normcase(os.path.dirname(os.path.abspath(_common.__file__))) != os.path.normcase(CODE_DIR):
    raise SystemExit(f"REFUSED: common.py imported from {_common.__file__}, expected the folder {CODE_DIR}")

CHANGE_ID = "MCC-F07-FAULT-TYPE-CONDITIONAL-20261117"
ALL_MODELS = ("lr", "dtree", "iforest", "hgb", "pca", "ae")      # order of make_table8_modelfree_salience.py
PRIMARY = ("lr", "iforest", "hgb", "pca", "ae")                   # the five primary detectors (fixed target, R1-04)
SENSITIVITY_MODELS = ("dtree",)                                   # mandatory sensitivity, never decisive
TYPES = ("bias", "drift", "dropout", "runaway", "coupling", "stuck")
SUPERIORITY_TYPES = ("coupling", "stuck")                         # H1, H2
NONINFERIORITY_TYPES = ("bias", "drift", "dropout", "runaway")    # H3-H6
DESIGN_SEEDS = frozenset(range(5))
GRID = 440                       # lcm(22, 40): every per-event AUROC is k/440 with integer k in [0, 440]
TOL = 1e-9                       # float band used only to locate order statistics before exact resolution

# ---- candidate design constants (AUTHOR DECISION BEFORE LOCK; must equal the locked protocol) -----------------
MARGIN_SUP = Fraction(3, 100)    # H1-H2: native - feature > +0.03 (AD-1)
MARGIN_NI = Fraction(3, 100)     # H3-H6: feature - native > -0.03 (AD-1)
ALPHA_FAMILY = Fraction(1, 20)   # one-sided familywise level of each confirmatory family
N_PRIMARY_HYP = 6                # Bonferroni: 0.05/6 = 1/120 per primary hypothesis
N_DETECTOR_HYP = 30              # detector-specific family: 6 strata x 5 primary detectors, 0.05/30 = 1/600
B_BOOT = 24000                   # 1/120 -> 200, 1/240 -> 100, 1/600 -> 40, 1/1200 -> 20, 1/40 -> 600 (integer ranks)
ENTROPY_BOOT = (20261117, 101)   # SeedSequence entropy of the seed-multiplicity matrix (list entropy: disjoint
ENTROPY_NC = (20261117, 202)     # from every integer seed used anywhere in the project)
N_MIN_EVENTS = 30                # coverage: detected events of the stratum, summed over seeds, for EVERY detector
N_MIN_SEEDS = 10                 # coverage: distinct seeds with >= 1 detected event of the stratum, for EVERY detector
A_TWO_SIDED_95 = Fraction(1, 40)  # descriptive two-sided 95% percentile interval (ranks 600 and 23401)
NC1_BAND = (Fraction(45, 100), Fraction(55, 100))    # permuted-native AUROC: two-sided 95% interval inside
NC2_BAND = (Fraction(-5, 100), Fraction(5, 100))     # permuted native - permuted feature: 95% interval inside
MAX_EXCLUDED_SEED_FRACTION = Fraction(1, 20)         # > 5% excluded seeds -> INVALID
T_QUANTILE_RESOLUTION = 10 ** 9  # jackknife-t quantile: rational rounded UP to 1e-9 (conservative)
# Candidate decision procedures (R1-01 / AD-11): name -> (method, divisor of the Bonferroni level). The level of a
# hypothesis is ALPHA_FAMILY / (family size * divisor): percentile_1_240 halves every level of every family.
PROCEDURES = {
    "percentile_1_120": ("percentile", 1),
    "percentile_1_240": ("percentile", 2),
    "jackknife_t_1_120": ("jackknife_t", 1),
    "studentized_1_120": ("studentized", 1),
}
DECISION_PROCEDURE = "percentile_1_240"        # AD-11: set ONLY in the locked FINAL copy; confirmatory mode refuses while unset
FIRST_ALERT_EXTENSION = True     # AD-5: True/False ONLY in the locked FINAL copy; confirmatory mode refuses while unset
FRESH_BLOCK = tuple(range(22000, 22600))               # AD-2/AD-3: set ONLY in the locked FINAL copy, e.g. tuple(range(22000, 22000 + S));
                                 # confirmatory mode refuses to run unless --seeds equals this block exactly
EXCLUDABLE_FAILURE_CLASSES = ("deterministic", "timeout")   # E0a taxonomy: only these can exclude a seed
MIN_ATTEMPTS_FOR_EXCLUSION = 2

# ---- exploratory reference numbers reproduced by P0-2 (REJECTION_RECOVERY_ESWA_20261117.md, section 5A) ------
EXPECTED_POOLED = {"bias": ("0.007", 111), "drift": ("0.002", 116), "dropout": ("-0.008", 84),
                   "runaway": ("0.043", 130), "coupling": ("-0.079", 66), "stuck": ("-0.144", 48)}
EXPECTED_DETECTOR = {("coupling", "pca"): "-0.115", ("coupling", "ae"): "-0.106", ("coupling", "hgb"): "-0.073",
                     ("coupling", "lr"): "-0.061", ("coupling", "iforest"): "0.045", ("stuck", "hgb"): "-0.318",
                     ("stuck", "pca"): "-0.099", ("stuck", "ae"): "-0.055"}
EXPECTED_N_IFOREST_COUPLING = 4
EXPECTED_SHARES_PCT = {"bias": (3, 93), "drift": (2, 93), "dropout": (2, 93), "runaway": (5, 50),
                       "coupling": (23, 71), "stuck": (40, 52)}  # (explanation better, tie) in whole percent
EXPECTED_NATIVE_TUPLES = 624
EXPECTED_MIX = (471, 153)        # single-channel, two-channel detected events (manuscript Table 8 notes)

# ---- used-seed inventory (generator seeds); reconciled in MD/02_design/rr001/SEED_INVENTORY_RECONCILIATION_20261117.md
USED_SEED_BLOCKS = (
    ("core generator: published five-seed experiment", tuple(range(0, 5)), "code/driver.sh; data/telemetry_seed0-4.npz"),
    ("core generator: exploratory seed expansion", tuple(range(5, 10)), "data/telemetry_seed5-9.npz; ckpt/model_seed5-9_*"),
    ("criticality generator: discovery", tuple(range(0, 10)), "code/criticality_analysis_v4.py --seeds 0-9"),
    ("criticality generator: V3 confirmation", tuple(range(10, 22)), "code/confirmatory_analysis_v3.py SEEDS"),
    ("criticality generator: V4 confirmation", tuple(range(10, 30)), "code/run_confirmation_v4.py SEEDS"),
    ("criticality generator: V5 confirmation (endpoints never opened)", tuple(range(300, 320)),
     "MD/_state/METHODOLOGY_CHANGE_LEDGER.md lines 118, 797-798"),
    ("criticality generator: fresh internal replication (MTA)", tuple(range(1000, 1040)),
     "MD/_state/METHODOLOGY_CHANGE_LEDGER.md lines 78, 1057; MD/02_design/FRESH_VALIDATION_CANDIDATE_20260904.md"),
    ("criticality generator: V5 property pilot (Drive-archive runs only, not registry rows)", tuple(range(200, 210)),
     "experiments.zip: 2026-08-28_local_criticality_v5_property_pilot(_r7)/ model_seed200-209_*; _smoke_v5_seed200, "
     "_smoke_v5_seed201"),
)
CRITICALITY_SEEDS = tuple(sorted({s for label, block, _ in USED_SEED_BLOCKS if label.startswith("criticality")
                                  for s in block}))
# Affine RNG-seed formulas found in code/ and code/esa_adb_mission1_arm/src/ (integer = sum coef*value + constant).
# Membership is decided by bounded exact search (the expanded sets are too large to list). Parameter ranges are the
# recorded ones: six models, the three SCENARIOS of criticality_analysis*.py, 200 null draws (--null-draws default 200;
# the archived V3b/V5 run commands use 200), criticality replicates widened to 0-9 (R = 7 recorded).
RNG_FORMULAS = (
    ("run_criticality_unit.py default_rng: 1000003*seed + 10007*replicate + 29 (criticality seeds, replicates 0-9)",
     ((1_000_003, CRITICALITY_SEEDS), (10_007, tuple(range(10)))), (29,)),
    ("criticality_analysis.py/_v4 null and control default_rng: 10000019*seed + 100003*model + 1009*scenario + 17*draw "
     "+ {1,2} (criticality seeds, models 0-5, scenarios 0-2, draws 0-199)",
     ((10_000_019, CRITICALITY_SEEDS), (100_003, tuple(range(6))), (1_009, tuple(range(3))),
      (17, tuple(range(200)))), (1, 2)),
    ("criticality_analysis.py/_v4 utility-permutation default_rng: 70000027*seed + 700001*model + 7001*scenario + draw "
     "(criticality seeds, models 0-5, scenarios 0-2, draws 0-199)",
     ((70_000_027, CRITICALITY_SEEDS), (700_001, tuple(range(6))), (7_001, tuple(range(3))),
      (1, tuple(range(200)))), (0,)),
    ("esa_core.py occlusion default_rng: 1000003*query_offset + 10007*replicate + 29 (offsets 700001 and 1400009, "
     "replicates 0-2)", ((1_000_003, (700_001, 1_400_009)), (10_007, (0, 1, 2))), (29,)),
)
EXTRA_RNG_INTEGERS = tuple((s, "run_second_transfer_benchmark.py default_rng/random_state (KDD seeds 0-4)")
                           for s in range(5)) + ((20260904, "archive-only RNG constant of 2026-09-04_local_fresh_validation_candidate/reference_snapshot/run_policies.py (SEED_INVENTORY_RECONCILIATION_20261117.md section 6)"),)


def _representable(y, terms):
    if not terms:
        return y == 0
    coef, values = terms[0]
    rest_max = sum(cf * max(vals) for cf, vals in terms[1:])
    lo = max(-(-(y - rest_max) // coef), min(values))
    hi = min(y // coef, max(values))
    vs = set(values)
    return any(v in vs and _representable(y - coef * v, terms[1:]) for v in range(lo, hi + 1))


def formula_hits(x):
    """Labels of the RNG_FORMULAS that can produce the integer x."""
    return [label for label, terms, consts in RNG_FORMULAS if any(_representable(x - c, terms) for c in consts)]


def used_generator_seeds():
    return sorted({s for _, block, _ in USED_SEED_BLOCKS for s in block})


def used_rng_integers():
    """Every integer known to be passed to an RNG constructor anywhere in the project code (code/ and
    code/esa_adb_mission1_arm/src/) or in a historical run of the Drive-archive registry, with a label. Derived
    formulas are expanded for every used seed."""
    used = {}

    def add(x, label):
        used.setdefault(int(x), []).append(label)

    for label, block, _ in USED_SEED_BLOCKS:
        for s in block:
            add(s, "generator seed: " + label)
    for s in range(10):                                   # core pipeline, run_unit.py and models.py
        add(97 * s + 13, f"run_unit.py occlusion rng of core seed {s}")
        for r in range(3):
            add(100 * s + r, f"run_unit.py replicate seed of core seed {s}")
            add(1000 * (100 * s + r) + 7, f"models.py bootstrap rng of core seed {s} replicate {r}")
    for rep in range(3):
        add(1000 * rep + 7, "esa_arm.py bootstrap rng")
        add(100 + rep, "run_openml.py replicate rng")
    for s in range(5):
        add(s + 707, "run_opssat_transfer_benchmark.py rng")
        for f in range(0, 1001):
            add(20_260_627 + s * 1009 + f, "q1_audit_label_budget.py rng (fraction grid)")
    for mi in range(6):
        add(20_260_926 + mi, "esa_arm.py episode-cap rng")
    add(20_260_926, "esa_core.py BG_SEED / esa_property_tests.py")
    add(20_260_826, "criticality_analysis_v3/v4.py BOOTSTRAP_SEED")
    add(20_260_826 + 9000, "criticality_analysis_v3/v4.py master rng")
    add(20_260_826 + 44_000, "power_freeze_v4.py POWER_SEED")
    add(20_260_624, "q1_audit_revision_stats.py rng")
    add(7, "verify_post_review_fixes.py rng")
    for x, label in EXTRA_RNG_INTEGERS:
        add(x, label)
    return used


def derived_core_integers(seed):
    """RNG integers the unchanged core pipeline derives from a generator seed (run_unit.py, models.py)."""
    out = {seed: "generator default_rng(seed)", 97 * seed + 13: "occlusion default_rng(97*seed+13)"}
    for r in range(3):
        out[100 * seed + r] = f"replicate seed r={r} (sklearn random_state, torch.manual_seed)"
        out[1000 * (100 * seed + r) + 7] = f"bootstrap default_rng(1000*(100*seed+r)+7) r={r}"
    return out


def check_seed_block(seeds):
    """Collisions of a candidate block (generator seeds and every derived RNG integer) with the used-seed inventory,
    the explicit used RNG integers and the RNG_FORMULAS, plus internal coincidences inside the block."""
    used = used_rng_integers()
    gen_used = set(used_generator_seeds())
    collisions = []
    fresh_derived = {}
    for s in seeds:
        if s in gen_used:
            collisions.append((s, s, "generator seed already used", used[s]))
        for x, why in derived_core_integers(s).items():
            hits = list(used.get(x, [])) + formula_hits(x)
            if hits:
                collisions.append((s, x, why, hits))
            fresh_derived.setdefault(x, []).append((s, why))
    internal = {x: v for x, v in fresh_derived.items() if len(v) > 1}
    return collisions, internal


# ---- seed handling ----------------------------------------------------------------------------------------------
def parse_seeds(text):
    out = set()
    for part in str(text).split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            a, b = int(a), int(b)
            if b < a:
                raise SystemExit(f"REFUSED: bad seed range {part!r}")
            out.update(range(a, b + 1))
        else:
            out.add(int(part))
    return sorted(out)


def guard_seeds(mode, seeds, allow):
    if not seeds:
        raise SystemExit("REFUSED: empty seed list")
    outside = sorted(set(seeds) - set(allow))
    if outside:
        raise SystemExit(f"REFUSED: seeds outside the explicit allow-list: {outside[:20]}")
    if mode in ("positive-control", "generator-check", "design", "selftest", "layout-probe"):
        bad = sorted(set(seeds) - DESIGN_SEEDS)
        if bad:
            raise SystemExit(f"REFUSED: mode {mode} runs only on the exploratory seeds 0-4; got {bad[:20]}")
    if mode == "confirmatory":
        bad = sorted(set(seeds) & set(used_generator_seeds()))
        if bad:
            raise SystemExit(f"REFUSED: confirmatory mode never runs on an already used seed: {bad[:20]}")
        collisions, internal = check_seed_block(seeds)          # R1-07: full seed and derived-RNG collision check
        if collisions or internal:
            first = collisions[:3] or list(internal.items())[:3]
            raise SystemExit(f"REFUSED: seed block collides with the used-seed/derived-RNG inventory "
                             f"({len(collisions)} collisions, {len(internal)} internal): {first}")
        if FRESH_BLOCK is None:
            raise SystemExit("REFUSED: FRESH_BLOCK is unset; it is fixed only in the locked FINAL copy of this file")
        if sorted(seeds) != sorted(FRESH_BLOCK):
            raise SystemExit("REFUSED: confirmatory --seeds must equal the locked fresh block exactly (no subsets)")
        if DECISION_PROCEDURE not in PROCEDURES:
            raise SystemExit("REFUSED: DECISION_PROCEDURE is unset (AD-11); it is fixed only in the locked FINAL copy")
        if FIRST_ALERT_EXTENSION not in (True, False):
            raise SystemExit("REFUSED: FIRST_ALERT_EXTENSION is unset (AD-5); it is fixed only in the locked FINAL copy")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


class Invalid(Exception):
    """A validity failure with its preregistered verdict label (INVALID_*)."""

    def __init__(self, verdict, detail):
        super().__init__(f"{verdict}: {detail}")
        self.verdict, self.detail = verdict, detail


class Paths:
    def __init__(self, project, data=None, ckpt=None, published=None):
        self.project = os.path.abspath(project)
        self.data = os.path.abspath(data) if data else os.path.join(self.project, "data")
        self.ckpt = os.path.abspath(ckpt) if ckpt else os.path.join(self.project, "ckpt")
        self.published = os.path.abspath(published) if published else os.path.join(self.project, "results", "raw")
        self.read = {}
        self.manifest = None     # {normcase(abs path): sha256} once a frozen input manifest is bound (R1-07)

    def note(self, path):
        path = os.path.abspath(path)
        if path not in self.read:
            h = sha256_file(path)
            if self.manifest is not None:
                exp = self.manifest.get(os.path.normcase(path))
                if exp is None:
                    raise Invalid("INVALID_MANIFEST", f"{path} is not listed in the frozen input manifest")
                if exp != h:
                    raise Invalid("INVALID_MANIFEST", f"{path}: sha256 {h} differs from the manifest {exp}")
            self.read[path] = h
        return path


def code_hashes():
    return {"rr001_analysis.py": sha256_file(os.path.abspath(__file__)),
            "common.py": sha256_file(os.path.abspath(_common.__file__))}


def load_manifest(paths, manifest_path):
    """R1-07: bind the run to a frozen manifest of every input file and of the code that runs. Paths in the manifest
    are relative to the manifest's folder (the run folder)."""
    with open(manifest_path, encoding="utf-8") as fh:
        man = json.load(fh)
    if man.get("schema") != "rr001-input-manifest-1":
        raise Invalid("INVALID_MANIFEST", "unknown manifest schema")
    root = os.path.dirname(os.path.abspath(manifest_path))
    files = {os.path.normcase(os.path.abspath(os.path.join(root, rel))): h for rel, h in man.get("files", {}).items()}
    now = code_hashes()
    for name, h in now.items():
        exp = sorted({v for k, v in man.get("code", {}).items() if os.path.basename(k) == name})
        if exp != [h]:
            raise Invalid("INVALID_MANIFEST", f"running {name} sha256 {h} is not the frozen code {exp}")
    paths.manifest = files
    return dict(path=os.path.abspath(manifest_path), sha256=sha256_file(manifest_path), n_files=len(files),
                code_sha256=now)


def load_exclusion_ledger(path, seeds):
    """R1-07 / E0a: a seed is excluded only through a ledger entry that carries its failure record."""
    if not path:
        return {}, None
    with open(path, encoding="utf-8") as fh:
        led = json.load(fh)
    if led.get("schema") != "rr001-exclusion-ledger-1":
        raise Invalid("INVALID_EXCLUSION_LEDGER", "unknown ledger schema")
    root = os.path.dirname(os.path.abspath(path))
    out = {}
    for e in led.get("exclusions", []):
        s = int(e.get("seed", -1))
        if s not in set(seeds):
            raise Invalid("INVALID_EXCLUSION_LEDGER", f"excluded seed {s} is not a requested seed")
        cls = e.get("failure_class")
        if cls not in EXCLUDABLE_FAILURE_CLASSES:
            raise Invalid("INVALID_EXCLUSION_LEDGER", f"seed {s}: failure class {cls!r} cannot exclude a seed")
        attempts = e.get("attempts", [])
        if len(attempts) < MIN_ATTEMPTS_FOR_EXCLUSION or not e.get("unit_id"):
            raise Invalid("INVALID_EXCLUSION_LEDGER", f"seed {s}: a unit id and >= {MIN_ATTEMPTS_FOR_EXCLUSION} "
                                                      "attempt records are required")
        sigs = set()
        for a in attempts:
            for key in ("attempt_id", "exit_code", "error_signature", "log_path", "log_sha256"):
                if key not in a:
                    raise Invalid("INVALID_EXCLUSION_LEDGER", f"seed {s}: attempt record lacks {key}")
            lp = os.path.join(root, a["log_path"])
            if not os.path.isfile(lp):
                raise Invalid("INVALID_EXCLUSION_LEDGER", f"seed {s}: failure record {a['log_path']} is missing")
            if sha256_file(lp) != a["log_sha256"]:
                raise Invalid("INVALID_EXCLUSION_LEDGER", f"seed {s}: failure record {a['log_path']} hash differs")
            if cls == "timeout" and a.get("timed_out") is not True:
                raise Invalid("INVALID_EXCLUSION_LEDGER", f"seed {s}: a timeout exclusion needs timed_out=true")
            sigs.add(str(a["error_signature"]))
        if cls == "deterministic" and len(sigs) != 1:
            raise Invalid("INVALID_EXCLUSION_LEDGER", f"seed {s}: a deterministic exclusion needs one identical error "
                                                      "signature on every attempt")
        out[s] = e
    return out, sha256_file(path)


# ---- per-event masses and metrics ------------------------------------------------------------------------------
def rank_hits(mass, event):
    """Identical to make_table8_modelfree_salience.rank_hits and run_unit.attr_eval."""
    order = np.argsort(mass)[::-1]
    rank = int(np.where(order == event["ch"])[0][0]) + 1
    ok = {event["ch"]} | ({event["sec"]} if event["sec"] >= 0 else set())
    return int(order[0] in ok), int(len(ok & set(order[:3].tolist())) > 0), rank


def auroc_units(mass, fault):
    """Channel-ranking AUROC of a channel mass against the fault set, as an integer k with AUROC = k/440.
    Pairs (fault, non-fault): 1 if the fault channel has the larger mass, 1/2 for an exact float tie."""
    mass = np.asarray(mass, dtype=np.float64)
    assert mass.shape == (NCH,) and np.isfinite(mass).all()
    fault = sorted(fault)
    non = [c for c in range(NCH) if c not in fault]
    num2 = 0
    for c in fault:
        for c2 in non:
            if mass[c] > mass[c2]:
                num2 += 2
            elif mass[c] == mass[c2]:
                num2 += 1
    den2 = 2 * len(fault) * len(non)
    assert 0 < len(fault) < NCH and GRID % den2 == 0
    return num2 * (GRID // den2)


def feature_mass(zrow):
    return np.abs(zrow).reshape(NFEAT_PER_CH, NCH).sum(0)


def _check_replicates(arr, det, label):
    """R1-07: every replicate value of a detected event is finite and every undetected event is all-NaN, so no
    missing replicate can be averaged out silently."""
    if not np.isfinite(arr[:, det]).all():
        bad = sorted({int(k) for k in np.flatnonzero(det) if not np.isfinite(arr[:, k]).all()})
        raise Invalid("INVALID_COMPLETENESS", f"{label}: non-finite replicate value for detected events {bad[:10]}")
    if not np.isnan(arr[:, ~det]).all():
        raise Invalid("INVALID_COMPLETENESS", f"{label}: values stored for an undetected event")


def seed_events(paths, seed, models, require_first=False):
    """All detected test events of one seed for the given detectors, with the four masses at the ensemble-mean peak
    window (run_unit.py rule) and at the first-alert window. Follows
    github-telemetry_alarm_xai/code/make_table8_modelfree_salience.py line for line for the peak-window masses.
    V2 (R1-07): mandatory feature unit, bitwise feature recomputation, complete detection-vector reconstruction
    (undetected events included), complete replicate arrays; (R1-08) validated first-alert extension files."""
    d = np.load(paths.note(os.path.join(paths.data, f"telemetry_seed{seed}.npz")))
    events = json.loads(str(d["ev_te"]))
    Xtr, Xte = d["Xtr"], d["Xte"]
    Ftr, _ = window_features(Xtr)
    Fte, Ste = window_features(Xte)
    Zte = (Fte - Ftr.mean(0)) / (Ftr.std(0) + 1e-9)        # the standardization of run_unit.unit_feat
    rmu, rsd = Xtr.mean(0), Xtr.std(0)
    fp = os.path.join(paths.ckpt, f"feat_seed{seed}.npz")
    if not os.path.exists(fp):
        raise Invalid("INVALID_COMPLETENESS", f"feature unit missing: {fp}")
    f = np.load(paths.note(fp))
    if f["Xte_S"].shape != Ste.shape or not np.array_equal(f["Xte_S"], Ste):
        raise Invalid("INVALID_FEATURE_RECOMPUTE", f"seed {seed}: window starts differ from the stored feature unit")
    if f["Xte_F"].shape != Zte.shape:
        raise Invalid("INVALID_FEATURE_RECOMPUTE", f"seed {seed}: stored Xte_F shape {f['Xte_F'].shape}")
    feat_diff = float(np.max(np.abs(f["Xte_F"] - Zte)))
    if not np.array_equal(f["Xte_F"], Zte):
        raise Invalid("INVALID_FEATURE_RECOMPUTE", f"seed {seed}: stored Xte_F differs from the recomputed "
                                                   f"features (max abs diff {feat_diff:.3g})")
    injected = {t: sum(1 for e in events if e["type"] == t) for t in TYPES}
    wins = [windows_of_event(Ste, e) for e in events]
    rows = []
    first_present = {}
    for mi, model in enumerate(models):
        z = np.load(paths.note(os.path.join(paths.ckpt, f"model_seed{seed}_{model}.npz")))
        for key in ("att_nat", "att_occ", "det", "ms_te", "thr"):
            if key not in z.files:
                raise Invalid("INVALID_COMPLETENESS", f"seed {seed} {model}: model unit lacks {key}")
        ms, thr, det = z["ms_te"], float(z["thr"]), np.asarray(z["det"], dtype=bool)
        att_nat, att_occ = z["att_nat"], z["att_occ"]
        if (len(det) != len(events) or att_nat.shape != (3, len(events), NCH) or att_occ.shape != att_nat.shape
                or ms.shape != Ste.shape):
            raise Invalid("INVALID_COMPLETENESS", f"seed {seed} {model}: unexpected array shapes")
        det_rec = np.array([bool((ms[wi] > thr).any()) if len(wi) else False for wi in wins], dtype=bool)
        if not np.array_equal(det_rec, det):
            raise Invalid("INVALID_SELF_CONSISTENCY", f"seed {seed} {model}: stored detection vector differs from its "
                                                      f"reconstruction at events {np.flatnonzero(det_rec != det).tolist()}")
        _check_replicates(att_nat, det, f"seed {seed} {model} att_nat")
        _check_replicates(att_occ, det, f"seed {seed} {model} att_occ")
        with open(paths.note(os.path.join(paths.published, f"model_seed{seed}_{model}.json")), encoding="utf-8") as fh:
            pub = json.load(fh)
        published = {r["k"]: r for r in pub["attr_native"]}
        detk = np.flatnonzero(det)
        if sorted(published) != detk.tolist() or int(pub.get("n_detected", -1)) != len(detk):
            raise Invalid("INVALID_SELF_CONSISTENCY", f"seed {seed} {model}: detected events differ from the JSON rows")
        first_path = os.path.join(paths.ckpt, f"model_seed{seed}_{model}_first.npz")
        first = None
        if os.path.exists(first_path):
            first = np.load(paths.note(first_path))
            for key in ("att_nat_first", "att_occ_first", "first_idx"):
                if key not in first.files:
                    raise Invalid("INVALID_COMPLETENESS", f"{first_path} lacks {key}")
            if first["att_nat_first"].shape != att_nat.shape or first["att_occ_first"].shape != att_nat.shape \
                    or first["first_idx"].shape != det.shape:
                raise Invalid("INVALID_COMPLETENESS", f"{first_path}: unexpected array shapes")
            if not np.all(first["first_idx"][~det] == -1):
                raise Invalid("INVALID_SELF_CONSISTENCY", f"{first_path}: first_idx set for an undetected event")
            _check_replicates(first["att_nat_first"], det, f"{first_path} att_nat_first")
            _check_replicates(first["att_occ_first"], det, f"{first_path} att_occ_first")
        elif require_first:
            raise Invalid("INVALID_COMPLETENESS", f"first-alert extension output missing: {first_path}")
        first_present[model] = first is not None
        perm = np.random.default_rng([*ENTROPY_NC, seed, mi]).permutation(NCH)
        for k in detk:
            e = events[k]
            wi = wins[k]
            flagged = wi[ms[wi] > thr]
            peak = int(wi[np.argmax(ms[wi])])
            first_w = int(flagged[0])
            start, start_f = int(Ste[peak]), int(Ste[first_w])
            fault = {e["ch"]} | ({e["sec"]} if e["sec"] >= 0 else set())
            # replicate arrays are validated complete above, so nanmean equals the plain mean here; nanmean is kept
            # to stay bit-identical to run_unit.attr_eval and make_table8_modelfree_salience.py
            nat = np.nanmean(att_nat[:, k], 0)
            occ = np.nanmean(att_occ[:, k], 0)
            fea = feature_mass(Zte[peak])
            raw = np.abs((Xte[start:start + W] - rmu) / rsd).mean(0)
            p = published[int(k)]
            tup = rank_hits(nat, e)
            row = dict(seed=int(seed), model=model, k=int(k), type=e["type"], n_fault=len(fault), peak=peak,
                       first=first_w, native_tuple_ok=bool(tup == (p["hit1"], p["hit3"], p["rank"])),
                       au_native=auroc_units(nat, fault), au_occlusion=auroc_units(occ, fault),
                       au_feature=auroc_units(fea, fault), au_raw=auroc_units(raw, fault),
                       au_native_perm=auroc_units(nat[perm], fault),
                       au_feature_perm=auroc_units(fea[perm], fault),
                       au_feature_first=auroc_units(feature_mass(Zte[first_w]), fault),
                       au_raw_first=auroc_units(np.abs((Xte[start_f:start_f + W] - rmu) / rsd).mean(0), fault),
                       au_native_first=None, au_occlusion_first=None)
            if first is not None:
                if int(first["first_idx"][k]) != first_w:
                    raise Invalid("INVALID_SELF_CONSISTENCY", f"seed {seed} {model} event {int(k)}: first-alert "
                                                              "window differs from the extension file")
                row["au_native_first"] = auroc_units(np.nanmean(first["att_nat_first"][:, k], 0), fault)
                row["au_occlusion_first"] = auroc_units(np.nanmean(first["att_occ_first"][:, k], 0), fault)
            rows.append(row)
    return rows, injected, feat_diff, first_present


def collect(paths, seeds, models, require_first=False):
    rows, injected, feat_diffs, present = [], {}, {}, {}
    for s in seeds:
        r, inj, fd, fp = seed_events(paths, s, models, require_first)
        rows.extend(r)
        injected[s] = inj
        feat_diffs[s] = fd
        for m, v in fp.items():
            present[(s, m)] = v
    kinds = set(present.values())
    if len(kinds) > 1:                                   # R1-08: no silent drop of a partially present extension
        missing = sorted(k for k, v in present.items() if not v)
        raise Invalid("INVALID_COMPLETENESS", f"first-alert extension outputs exist for some units only; missing for "
                                              f"{missing[:10]}")
    return rows, injected, feat_diffs, kinds == {True}


# ---- cells, exact fixed-family balanced estimator, seed bootstrap --------------------------------------------------
def _diff(a, b):
    return lambda r: None if (r[a] is None or r[b] is None) else r[a] - r[b]


VALUE_FNS = {
    "native_minus_feature": _diff("au_native", "au_feature"),
    "feature_minus_native": _diff("au_feature", "au_native"),
    "occlusion_minus_feature": _diff("au_occlusion", "au_feature"),
    "feature_minus_occlusion": _diff("au_feature", "au_occlusion"),
    "raw_minus_native": _diff("au_raw", "au_native"),
    "raw_minus_feature": _diff("au_raw", "au_feature"),
    "native": lambda r: r["au_native"],
    "occlusion": lambda r: r["au_occlusion"],
    "feature": lambda r: r["au_feature"],
    "raw": lambda r: r["au_raw"],
    "native_perm": lambda r: r["au_native_perm"],
    "native_perm_minus_feature_perm": _diff("au_native_perm", "au_feature_perm"),
    "native_perm_minus_feature": _diff("au_native_perm", "au_feature"),
    "first_feature": lambda r: r["au_feature_first"],
    "first_raw": lambda r: r["au_raw_first"],
    "first_native": lambda r: r["au_native_first"],
    "first_occlusion": lambda r: r["au_occlusion_first"],
    "first_native_minus_feature": _diff("au_native_first", "au_feature_first"),
    "first_feature_minus_native": _diff("au_feature_first", "au_native_first"),
    "first_occlusion_minus_feature": _diff("au_occlusion_first", "au_feature_first"),
    "first_feature_minus_occlusion": _diff("au_feature_first", "au_occlusion_first"),
}


def cell_arrays(rows, seeds, models, stratum, value):
    """N[s, m] = sum of per-event values (units of 1/440) and n[s, m] = event count in the seed-type-detector cell.
    R1-08: a missing value is never dropped silently; it invalidates the run."""
    fn = VALUE_FNS[value]
    si = {s: i for i, s in enumerate(seeds)}
    mi = {m: j for j, m in enumerate(models)}
    N = np.zeros((len(seeds), len(models)), dtype=np.int64)
    n = np.zeros_like(N)
    for r in rows:
        if r["model"] not in mi or (stratum != "ALL" and r["type"] != stratum):
            continue
        v = fn(r)
        if v is None:
            raise Invalid("INVALID_COMPLETENESS", f"{value} unavailable for seed {r['seed']} {r['model']} event "
                                                  f"{r['k']} (no silent drop)")
        N[si[r["seed"]], mi[r["model"]]] += v
        n[si[r["seed"]], mi[r["model"]]] += 1
    return N, n


def exact_balanced(a_row, d_row):
    """Fixed-family balanced ratio estimate (R1-04): (1/|family|) sum_m (sum of values of m)/(440 * events of m).
    Undefined (None) when ANY detector of the family has no event."""
    if any(int(b) <= 0 for b in d_row):
        return None
    terms = [Fraction(int(a), GRID * int(b)) for a, b in zip(a_row, d_row)]
    return sum(terms, Fraction(0)) / len(terms)


def seed_multiplicities(n_seeds, n_boot, entropy):
    """(n_boot x n_seeds) multiplicities of a whole-seed bootstrap (each row resamples the seeds with replacement)."""
    rng = np.random.default_rng(list(entropy))
    idx = rng.integers(0, n_seeds, size=(n_boot, n_seeds))
    flat = idx + (np.arange(n_boot, dtype=np.int64) * n_seeds)[:, None]
    return np.bincount(flat.ravel(), minlength=n_boot * n_seeds).reshape(n_boot, n_seeds).astype(np.int64)


def rank_for(alpha):
    k = Fraction(alpha) * B_BOOT
    assert k.denominator == 1 and k >= 1, ("bootstrap size must make the rank an integer", alpha, B_BOOT)
    return int(k)


class Boot:
    """Whole-seed bootstrap of one contrast and family: A = C N, D = C n. A resample in which ANY detector of the
    family has no event of the stratum is undefined (R1-04): it sits at -inf for every lower bound and at +inf for
    every upper bound and is counted."""

    def __init__(self, N, n, C):
        self.N, self.n, self.C = N, n, C
        self.A, self.D = C @ N, C @ n
        self.B = C.shape[0]
        self.defined = (self.D > 0).all(axis=1)
        self.f = np.full(self.B, np.nan)
        self.f[self.defined] = (self.A[self.defined] / (GRID * self.D[self.defined].astype(np.float64))).mean(axis=1)
        self.n_undef = int((~self.defined).sum())
        self.fd = self.f[self.defined]
        self.srt = np.sort(self.fd)

    def _exact_kth(self, kk):                 # 1-based rank among the defined resamples
        center = self.srt[kk - 1]
        band = np.flatnonzero(self.defined & (np.abs(self.f - center) <= TOL))
        below = int(np.sum(self.fd < center - TOL))
        exact = sorted(exact_balanced(self.A[b], self.D[b]) for b in band)
        return exact[kk - 1 - below]

    def lower(self, k):                       # k-th smallest; None = -inf
        return None if k <= self.n_undef else self._exact_kth(k - self.n_undef)

    def upper(self, k):                       # (B+1-k)-th smallest; None = +inf
        ku = self.B + 1 - k
        return None if ku > len(self.fd) else self._exact_kth(ku)


def t_quantile_rational(df, level):
    from scipy.stats import t as student_t
    q = float(student_t.ppf(1.0 - float(level), df))
    return Fraction(math.ceil(q * T_QUANTILE_RESOLUTION), T_QUANTILE_RESOLUTION), q


def jackknife_t_bound(N, n, level, threshold):
    """R1-09 / AD-11 candidate: seed-influence (leave-one-seed-out jackknife) Student-t lower bound of the fixed-family
    balanced ratio estimator. theta_(-s) drops seed s from every detector's numerator and denominator;
    V = (S-1)/S sum_s (theta_(-s) - mean)^2; LB = theta_hat - t_{S-1}(1 - level) sqrt(V). Exact decision:
    LB > threshold iff L = theta_hat - threshold > 0 and L^2 > q^2 V with q the t quantile rounded UP to 1e-9."""
    S = N.shape[0]
    TN, Tn = N.sum(0), n.sum(0)
    if S < 2 or (Tn[None, :] - n <= 0).any():
        return dict(method="jackknife_t", defined=False, lower=None, lower_exact="-inf", passes=False)
    theta = exact_balanced(TN, Tn)
    loo = [exact_balanced(TN - N[s], Tn - n[s]) for s in range(S)]
    mean = sum(loo, Fraction(0)) / S
    V = Fraction(S - 1, S) * sum(((x - mean) ** 2 for x in loo), Fraction(0))
    q, qf = t_quantile_rational(S - 1, level)
    L = theta - Fraction(threshold)
    passes = bool(L > 0 and L * L > q * q * V)
    return dict(method="jackknife_t", defined=True, lower=float(theta) - qf * math.sqrt(float(V)),
                se_jackknife=math.sqrt(float(V)), t_quantile=qf, t_quantile_rational_up=str(q), df=S - 1,
                passes=passes)


def _ge_sqrt(a, p, c, q):
    """Exact a/sqrt(p) >= c/sqrt(q) for rationals a, c and p, q > 0."""
    if a >= 0 and c <= 0:
        return True
    if a < 0 and c >= 0:
        return False
    if a >= 0:
        return a * a * q >= c * c * p
    return a * a * q <= c * c * p


def _stud_exact_v(N, n, cvec, A_row, D_row):
    """Exact linearised variance numerator v = sum_s c_s g_s^2, g_s = sum_m (N_sm - theta_m n_sm)/D_m."""
    th = [Fraction(int(a), int(d)) for a, d in zip(A_row, D_row)]
    v = Fraction(0)
    for s in range(N.shape[0]):
        c = int(cvec[s])
        if c == 0:
            continue
        g = sum((Fraction(int(N[s, m])) - th[m] * int(n[s, m])) / int(D_row[m]) for m in range(N.shape[1]))
        v += c * g * g
    return v


def studentized_bound(boot, k, threshold):
    """AD-11 candidate: studentized whole-seed bootstrap (bootstrap-t). T_b = (theta_b - theta_hat)/se_b with se the
    seed-level linearisation of the balanced ratio estimator, se = sqrt(v)/|family|; LB = theta_hat - T_(B+1-k) se_hat.
    Undefined resamples and resamples with v = 0 sit at T = +inf. Exact decision by counting: LB > threshold iff at
    most k-1 resamples have T_b >= T* = |family| (theta_hat - threshold)/sqrt(v_hat), each comparison exact."""
    N, n, C, A, D = boot.N, boot.n, boot.C, boot.A, boot.D
    S, M = N.shape
    B = boot.B
    TN, Tn = N.sum(0), n.sum(0)
    if (Tn <= 0).any():
        return dict(method="studentized", defined=False, lower=None, passes=False)
    pairs = [(i, j) for i in range(M) for j in range(M)]
    QNN = C @ np.stack([N[:, i] * N[:, j] for i, j in pairs], 1)
    QNn = C @ np.stack([N[:, i] * n[:, j] for i, j in pairs], 1)
    Qnn = C @ np.stack([n[:, i] * n[:, j] for i, j in pairs], 1)
    Df = np.where(D > 0, D, 1).astype(np.float64)
    th = A / Df
    a, be = 1.0 / Df, th / Df
    v = np.zeros(B)
    for p, (i, j) in enumerate(pairs):
        v += a[:, i] * a[:, j] * QNN[:, p] - 2.0 * a[:, i] * be[:, j] * QNn[:, p] + be[:, i] * be[:, j] * Qnn[:, p]
    theta_hat_u = Fraction(0)
    for m in range(M):
        theta_hat_u += Fraction(int(TN[m]), int(Tn[m]))
    theta_hat_u /= M
    ones = np.ones(S, dtype=np.int64)
    v_hat = _stud_exact_v(N, n, ones, TN, Tn)
    if v_hat <= 0:
        return dict(method="studentized", defined=False, lower=None, passes=False)
    theta_b = th.mean(axis=1)
    ok = boot.defined & (v > 0)
    T = np.full(B, np.inf)
    T[ok] = M * (theta_b[ok] - float(theta_hat_u)) / np.sqrt(v[ok])
    L = theta_hat_u - GRID * Fraction(threshold)
    t_star = M * float(L) / math.sqrt(float(v_hat))
    band_tol = TOL * max(1.0, abs(t_star))
    clear_ge = int(np.sum(T > t_star + band_tol))           # +inf entries included
    band = np.flatnonzero(np.isfinite(T) & (np.abs(T - t_star) <= band_tol))
    n_ge = clear_ge
    for b in band:
        x_b = sum((Fraction(int(A[b, m]), int(D[b, m])) for m in range(M)), Fraction(0)) / M - theta_hat_u
        v_b = _stud_exact_v(N, n, C[b], A[b], D[b])
        if _ge_sqrt(x_b, v_b, L, v_hat):
            n_ge += 1
    Ts = np.sort(T)
    tq = Ts[B - k]                                         # the (B+1-k)-th smallest
    lower = None if not np.isfinite(tq) else (float(theta_hat_u) - tq * math.sqrt(float(v_hat)) / M) / GRID
    return dict(method="studentized", defined=True, lower=lower, t_quantile=float(tq), rank=k,
                resamples_T_inf=int(np.sum(~np.isfinite(T))), passes=bool(n_ge <= k - 1))


def decision_bound(boot, procedure, level, threshold):
    """The one-sided bound of a candidate procedure and its exact decision 'bound > threshold' (strict)."""
    method, div = PROCEDURES[procedure]
    lvl = Fraction(level) / div
    out = dict(procedure=procedure, level=str(lvl))
    if method == "percentile":
        k = rank_for(lvl)
        lb = boot.lower(k)
        out.update(method="percentile", rank=k, lower=None if lb is None else float(lb),
                   lower_exact="-inf" if lb is None else str(lb), passes=bool(lb is not None and lb > threshold))
    elif method == "jackknife_t":
        out.update(jackknife_t_bound(boot.N, boot.n, lvl, threshold))
    else:
        out.update(studentized_bound(boot, rank_for(lvl), threshold))
    return out


def coverage(n, design_mode):
    """R1-04: every detector of the family must be covered. Design mode on seeds 0-4 relaxes the counts only."""
    tot = n.sum(0)
    seeds_with = (n > 0).sum(0)
    if design_mode:
        ok = (tot >= 1) & (seeds_with >= 1)
    else:
        ok = (tot >= N_MIN_EVENTS) & (seeds_with >= N_MIN_SEEDS)
    return ok, tot, seeds_with


def evaluate_contrast(rows, seeds, models, stratum, value, kind, margin, n_hyp, C, design_mode, procedure):
    """kind: 'superiority' (H: theta > +margin), 'noninferiority' (H: theta > -margin), 'interval' (two-sided 95%,
    descriptive). R1-06: the required detector count is the family size (5 for the fixed primary target, 1 for a
    detector-specific contrast), in every mode. R1-01: the decision is SUPPORTED or NOT_SUPPORTED only; REVERSE is a
    descriptive label from the two-sided 95% interval, outside the confirmatory family."""
    N, n = cell_arrays(rows, seeds, models, stratum, value)
    ok, tot, seeds_with = coverage(n, design_mode)
    res = dict(stratum=stratum, value=value, kind=kind, margin=None if margin is None else str(margin),
               family=list(models), family_size=len(models),
               detectors={m: dict(events=int(tot[j]), seeds_with_events=int(seeds_with[j]), covered=bool(ok[j]))
                          for j, m in enumerate(models)})
    if not ok.all():
        res["decision"] = "INCONCLUSIVE_COVERAGE"
        return res
    est = exact_balanced(N.sum(0), n.sum(0))
    boot = Boot(N, n, C)
    k95 = rank_for(A_TWO_SIDED_95)
    lo95, hi95 = boot.lower(k95), boot.upper(k95)
    res.update(estimate=float(est), estimate_exact=str(est),
               estimate_direction="+" if est > 0 else ("-" if est < 0 else "0"),
               interval95=[None if lo95 is None else float(lo95), None if hi95 is None else float(hi95)],
               interval95_exact=["-inf" if lo95 is None else str(lo95), "+inf" if hi95 is None else str(hi95)],
               resamples_undefined=boot.n_undef, resamples_total=boot.B)
    if kind == "interval":
        res["decision"] = "INTERVAL"
        return res
    level = ALPHA_FAMILY / n_hyp
    threshold = margin if kind == "superiority" else -margin
    db = decision_bound(boot, procedure, level, threshold)
    res["threshold"] = str(threshold)
    res["decision_bound"] = db
    dec = "SUPPORTED" if db["passes"] else "NOT_SUPPORTED"
    res["decision"] = ("EXPLORATORY_" + dec) if design_mode else dec
    rev = 0 if kind == "superiority" else -margin
    res["descriptive_label"] = "REVERSE_DESCRIPTIVE" if (hi95 is not None and hi95 < rev) else "NONE"
    sens = "percentile_1_120" if PROCEDURES[procedure][0] == "jackknife_t" else "jackknife_t_1_120"
    res["sensitivity_bound"] = decision_bound(boot, sens, level, threshold)   # never decisive
    return res


def band_check(res, band):
    if "interval95_exact" not in res or "-inf" in res["interval95_exact"][0] or "+inf" in res["interval95_exact"][1]:
        return False
    lo, hi = Fraction(res["interval95_exact"][0]), Fraction(res["interval95_exact"][1])
    return bool(band[0] <= lo and hi <= band[1])


def nc3_eval(rows, seeds, stratum, margin_sup, C, design_mode, procedure):
    """NC-3 assay specificity: the H1/H2 rule on the permuted native mass must not return SUPPORTED. L-02: a coverage
    failure is UNEVALUABLE (passed None), never a pass."""
    r3 = evaluate_contrast(rows, seeds, PRIMARY, stratum, "native_perm_minus_feature", "superiority", margin_sup,
                           N_PRIMARY_HYP, C, design_mode, procedure)
    if r3["decision"] == "INCONCLUSIVE_COVERAGE":
        r3["status"], r3["passed"] = "UNEVALUABLE_COVERAGE", None
    else:
        r3["passed"] = r3["decision"] not in ("SUPPORTED", "EXPLORATORY_SUPPORTED")
        r3["status"] = "PASS" if r3["passed"] else "FAIL"
    return r3


# ---- positive control (P0) ---------------------------------------------------------------------------------------
def positive_control(paths, verbose=True):
    rows, injected, feat_diffs, _ = collect(paths, sorted(DESIGN_SEEDS), ALL_MODELS)
    out = {"checks": []}

    def check(name, ok, detail):
        out["checks"].append(dict(name=name, passed=bool(ok), detail=detail))
        if verbose:
            print(("PASS " if ok else "FAIL ") + name + ": " + detail)

    n_ok = sum(r["native_tuple_ok"] for r in rows)
    check("P0-1 native (hit1, hit3, rank) tuples equal results/raw", n_ok == len(rows) == EXPECTED_NATIVE_TUPLES,
          f"{n_ok}/{len(rows)} equal, expected {EXPECTED_NATIVE_TUPLES}")
    mix = (sum(r["n_fault"] == 1 for r in rows), sum(r["n_fault"] == 2 for r in rows))
    check("P0-1 event mix single/two-channel", mix == EXPECTED_MIX, f"{mix[0]}/{mix[1]}, expected {EXPECTED_MIX}")
    prim = [r for r in rows if r["model"] in PRIMARY]
    half = Fraction(1, 2000)
    pooled = {}
    for t in TYPES:
        sel = [r for r in prim if r["type"] == t]
        dvals = [r["au_feature"] - r["au_native"] for r in sel]
        mean = Fraction(sum(dvals), GRID * len(dvals))
        better = Fraction(sum(1 for v in dvals if v < 0), len(dvals))
        tie = Fraction(sum(1 for v in dvals if v == 0), len(dvals))
        exp_mean, exp_n = EXPECTED_POOLED[t]
        exp_b, exp_t = EXPECTED_SHARES_PCT[t]
        pooled[t] = dict(n=len(dvals), mean=float(mean), explanation_better_share=float(better),
                         tie_share=float(tie))
        check(f"P0-2 pooled feature-native {t}",
              len(dvals) == exp_n and abs(mean - Fraction(exp_mean)) <= half,
              f"n={len(dvals)} (exp {exp_n}), mean={float(mean):+.5f} (exp {exp_mean})")
        check(f"P0-2 shares {t}",
              abs(100 * better - exp_b) <= Fraction(1, 2) and abs(100 * tie - exp_t) <= Fraction(1, 2),
              f"better={float(100 * better):.2f}% (exp {exp_b}%), tie={float(100 * tie):.2f}% (exp {exp_t}%)")
    per_det = {}
    for (t, m), exp in EXPECTED_DETECTOR.items():
        sel = [r["au_feature"] - r["au_native"] for r in prim if r["type"] == t and r["model"] == m]
        mean = Fraction(sum(sel), GRID * len(sel))
        per_det[f"{t}/{m}"] = dict(n=len(sel), mean=float(mean))
        extra = (len(sel) == EXPECTED_N_IFOREST_COUPLING) if (t, m) == ("coupling", "iforest") else True
        check(f"P0-2 detector {t}/{m}", extra and abs(mean - Fraction(exp)) <= half,
              f"n={len(sel)}, mean={float(mean):+.5f} (exp {exp})")
    raw_coupling = {}
    for m in PRIMARY:
        sel = [r["au_raw"] for r in prim if r["type"] == "coupling" and r["model"] == m]
        if sel:
            raw_coupling[m] = dict(n=len(sel), mean_auroc=float(Fraction(sum(sel), GRID * len(sel))))
    if verbose:
        print("INFO raw-deviation AUROC on coupling breaks per detector (5A reports 0.45-0.56): "
              + ", ".join(f"{m} {v['mean_auroc']:.3f} (n={v['n']})" for m, v in raw_coupling.items()))
        print("INFO max |stored Xte_F - recomputed Zte| per seed: "
              + ", ".join(f"{s}: {v:.3g}" for s, v in feat_diffs.items()))
    out.update(pooled_feature_minus_native=pooled, detector_feature_minus_native=per_det,
               raw_coupling_auroc=raw_coupling, feature_recompute_max_abs_diff=feat_diffs,
               n_events_all_models=len(rows), passed=all(c["passed"] for c in out["checks"]))
    out["inputs_sha256"] = {os.path.relpath(p, paths.project).replace("\\", "/"): h
                            for p, h in sorted(paths.read.items())}
    if verbose:
        print("POSITIVE CONTROL " + ("PASSED" if out["passed"] else "FAILED"))
    return out, rows, injected


# ---- generator check (P0a) ---------------------------------------------------------------------------------------
def generator_check(paths, seeds):
    import time
    import telemetry_generator as G
    if os.path.normcase(os.path.dirname(os.path.abspath(G.__file__))) != os.path.normcase(CODE_DIR):
        raise SystemExit(f"REFUSED: telemetry_generator imported from {G.__file__}, expected {CODE_DIR}")
    report = {}
    with tempfile.TemporaryDirectory() as td:
        for s in seeds:
            t0 = time.time()
            tmp = os.path.join(td, f"telemetry_seed{s}.npz")
            G.generate_seed(s, tmp)
            dt = time.time() - t0
            with np.load(tmp) as fa:
                a = {k: fa[k] for k in fa.files}
            stored = paths.note(os.path.join(paths.data, f"telemetry_seed{s}.npz"))
            with np.load(stored) as fb:
                b = {k: fb[k] for k in fb.files}
            same_keys = sorted(a) == sorted(b)
            diffs = [k for k in b if k not in a or a[k].dtype != b[k].dtype
                     or a[k].shape != b[k].shape or a[k].tobytes() != b[k].tobytes()]
            report[s] = dict(seconds=round(dt, 2), same_member_names=same_keys, differing_arrays=diffs,
                             bit_identical=bool(same_keys and not diffs), regenerated_file_sha256=sha256_file(tmp),
                             stored_file_sha256=paths.read[stored])
            print(f"seed {s}: bit_identical={report[s]['bit_identical']} differing={diffs} ({dt:.2f} s)")
    return report


# ---- full analysis (design / confirmatory) -----------------------------------------------------------------------
def verify_lock(args):
    if not (args.protocol and args.lock_tool):
        raise SystemExit("REFUSED: confirmatory mode needs --protocol and --lock-tool")
    cmd = [sys.executable, args.lock_tool, "verify", args.project, "--change-id", CHANGE_ID, "--protocol", args.protocol]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    print(proc.stdout.strip())
    if proc.returncode != 0:
        raise SystemExit(f"REFUSED: protocol lock verify returned rc {proc.returncode}: {proc.stderr.strip()}")
    return proc.stdout.strip()


def seed_completeness(paths, seeds, exclusions, require_first):
    """Section 9.5: every seed needs the generator output, the feature unit and all six model units (plus the
    first-alert extension when AD-5 is approved). A seed lacking any of them must carry a validated exclusion-ledger
    entry; undeclared gaps make the run INVALID_COMPLETENESS, > 5% exclusions INVALID_EXCLUDED_SEEDS."""
    missing = {}
    for s in seeds:
        need = [os.path.join(paths.data, f"telemetry_seed{s}.npz"), os.path.join(paths.ckpt, f"feat_seed{s}.npz")]
        for m in ALL_MODELS:
            need += [os.path.join(paths.ckpt, f"model_seed{s}_{m}.npz"),
                     os.path.join(paths.published, f"model_seed{s}_{m}.json")]
            if require_first:
                need.append(os.path.join(paths.ckpt, f"model_seed{s}_{m}_first.npz"))
        gone = [os.path.basename(p) for p in need if not os.path.exists(p)]
        if gone:
            missing[s] = gone
    excluded = sorted(set(exclusions) & set(seeds))
    undeclared = sorted(set(missing) - set(excluded))
    verdict = None
    if undeclared:
        verdict = "INVALID_COMPLETENESS"
    elif Fraction(len(excluded), len(seeds)) > MAX_EXCLUDED_SEED_FRACTION:
        verdict = "INVALID_EXCLUDED_SEEDS"
    return [s for s in seeds if s not in excluded], excluded, missing, verdict


def analyze(paths, seeds, design_mode, margin_sup, margin_ni, procedure, exclusions=None, require_first=False):
    exclusions = exclusions or {}
    kept, excluded, missing, bad_verdict = seed_completeness(paths, seeds, exclusions, require_first)
    base = dict(change_id=CHANGE_ID, mode="design" if design_mode else "confirmatory", seeds_requested=list(seeds),
                seeds_excluded=excluded, missing_outputs={str(k): v for k, v in missing.items()},
                decision_procedure=procedure, first_alert_extension_required=bool(require_first), layout=LAYOUT)
    if bad_verdict:
        base["verdict"] = bad_verdict
        return base, []
    seeds = kept
    try:
        return _analyze(paths, seeds, design_mode, margin_sup, margin_ni, procedure, require_first, base)
    except Invalid as exc:
        base.update(verdict=exc.verdict, invalid_detail=exc.detail)
        return base, []


def _analyze(paths, seeds, design_mode, margin_sup, margin_ni, procedure, require_first, base):
    rows, injected, feat_diffs, first_ok = collect(paths, seeds, ALL_MODELS, require_first)
    result = dict(base, seeds=seeds,
                  n_seeds=len(seeds), primary_detectors=list(PRIMARY), sensitivity_detectors=list(SENSITIVITY_MODELS),
                  settings=dict(margin_sup=str(margin_sup), margin_ni=str(margin_ni), alpha_family=str(ALPHA_FAMILY),
                                procedure=procedure, procedure_definition=list(PROCEDURES[procedure]),
                                bootstrap_resamples=B_BOOT, entropy_boot=list(ENTROPY_BOOT),
                                entropy_nc=list(ENTROPY_NC), n_min_events=N_MIN_EVENTS, n_min_seeds=N_MIN_SEEDS,
                                fixed_family=list(PRIMARY), grid=GRID),
                  feature_recompute_max_abs_diff={str(k): v for k, v in feat_diffs.items()},
                  first_alert_extension_present=first_ok)
    bad = [(r["seed"], r["model"], r["k"]) for r in rows if not r["native_tuple_ok"]]
    result["self_consistency"] = dict(events=len(rows), native_tuple_mismatches=len(bad), first=bad[:10],
                                      detection_vectors_reconstructed=True, replicate_arrays_complete=True,
                                      feature_recompute_bitwise_equal=True)
    if bad:
        result["verdict"] = "INVALID_SELF_CONSISTENCY"
        return result, rows
    C = seed_multiplicities(len(seeds), B_BOOT, ENTROPY_BOOT)
    nc1 = evaluate_contrast(rows, seeds, PRIMARY, "ALL", "native_perm", "interval", None, 1, C, design_mode, procedure)
    nc2 = evaluate_contrast(rows, seeds, PRIMARY, "ALL", "native_perm_minus_feature_perm", "interval", None, 1, C,
                            design_mode, procedure)
    for nc, band in ((nc1, NC1_BAND), (nc2, NC2_BAND)):
        nc["band"] = [str(x) for x in band]
        if nc["decision"] == "INCONCLUSIVE_COVERAGE":
            nc["status"], nc["passed"] = "UNEVALUABLE_COVERAGE", None
        else:
            nc["passed"] = band_check(nc, band)
            nc["status"] = "PASS" if nc["passed"] else "FAIL"
    nc3 = {t: nc3_eval(rows, seeds, t, margin_sup, C, design_mode, procedure) for t in SUPERIORITY_TYPES}
    result["negative_controls"] = dict(NC1_permuted_native_auroc=nc1, NC2_permuted_difference=nc2,
                                       NC3_permuted_native_superiority=nc3)
    if not design_mode:
        if nc1["passed"] is None or nc2["passed"] is None:
            result["verdict"] = "INCONCLUSIVE_NEGATIVE_CONTROL_COVERAGE"
            return result, rows
        if not (nc1["passed"] and nc2["passed"]) or any(v["passed"] is False for v in nc3.values()):
            result["verdict"] = "INVALID_NEGATIVE_CONTROL"
            return result, rows          # hypotheses are not computed after a failed control
    primary, secondary = [], []
    for i, t in enumerate(SUPERIORITY_TYPES + NONINFERIORITY_TYPES, start=1):
        sup = t in SUPERIORITY_TYPES
        kind, margin = ("superiority", margin_sup) if sup else ("noninferiority", margin_ni)
        h = evaluate_contrast(rows, seeds, PRIMARY, t, "native_minus_feature" if sup else "feature_minus_native",
                              kind, margin, N_PRIMARY_HYP, C, design_mode, procedure)
        h["id"] = f"H{i}"
        primary.append(h)
        s = evaluate_contrast(rows, seeds, PRIMARY, t, "occlusion_minus_feature" if sup else "feature_minus_occlusion",
                              kind, margin, N_PRIMARY_HYP, C, design_mode, procedure)
        s["id"] = f"S-OCC{i}"
        secondary.append(s)
    result["primary_family"] = primary
    result["secondary_occlusion_family"] = secondary
    det_family = []
    for t in TYPES:
        sup = t in SUPERIORITY_TYPES
        for m in PRIMARY:
            r = evaluate_contrast(rows, seeds, (m,), t, "native_minus_feature" if sup else "feature_minus_native",
                                  "superiority" if sup else "noninferiority", margin_sup if sup else margin_ni,
                                  N_DETECTOR_HYP, C, design_mode, procedure)
            r["detector"] = m
            det_family.append(r)
    result["detector_family_adjusted_descriptive"] = det_family
    desc = {}
    for t in TYPES:
        sup = t in SUPERIORITY_TYPES
        kind, margin = ("superiority", margin_sup) if sup else ("noninferiority", margin_ni)
        entry = {}
        for v in ("native", "occlusion", "feature", "raw", "raw_minus_native", "raw_minus_feature"):
            entry[v] = evaluate_contrast(rows, seeds, PRIMARY, t, v, "interval", None, 1, C, design_mode, procedure)
        sel = [r for r in rows if r["type"] == t and r["model"] in PRIMARY]
        dv = [r["au_feature"] - r["au_native"] for r in sel]
        entry["event_weighted_feature_minus_native"] = float(Fraction(sum(dv), GRID * len(dv))) if dv else None
        entry["explanation_better_share"] = (sum(1 for v in dv if v < 0) / len(dv)) if dv else None
        entry["tie_share"] = (sum(1 for v in dv if v == 0) / len(dv)) if dv else None
        entry["first_equals_peak_share"] = (sum(1 for r in sel if r["first"] == r["peak"]) / len(sel)) if sel else None
        inj = sum(injected[s][t] for s in seeds)
        entry["detection_coverage"] = {m: dict(detected=sum(1 for r in rows if r["type"] == t and r["model"] == m),
                                               injected=inj) for m in ALL_MODELS}
        fa = {v: evaluate_contrast(rows, seeds, PRIMARY, t, v, "interval", None, 1, C, design_mode, procedure)
              for v in ("first_feature", "first_raw")}
        if first_ok:                                     # R1-08: native AND occlusion first-alert contrasts
            for src in ("native", "occlusion"):
                v = f"first_{src}_minus_feature" if sup else f"first_feature_minus_{src}"
                fa[v] = evaluate_contrast(rows, seeds, PRIMARY, t, v, kind, margin, N_PRIMARY_HYP, C, design_mode,
                                          procedure)
                fa[f"first_{src}"] = evaluate_contrast(rows, seeds, PRIMARY, t, f"first_{src}", "interval", None, 1,
                                                       C, design_mode, procedure)
        else:
            fa["native_and_occlusion"] = ("not available: no model_seed<s>_<model>_first.npz files (allowed only in "
                                          "design mode or when AD-5 is not approved)")
        entry["first_alert"] = fa
        entry["dtree_sensitivity"] = evaluate_contrast(
            rows, seeds, SENSITIVITY_MODELS, t, "native_minus_feature" if sup else "feature_minus_native",
            "interval", None, 1, C, True, procedure)
        desc[t] = entry
    result["descriptive"] = desc
    result["verdict"] = "EXPLORATORY_DESIGN_RUN" if design_mode else "COMPLETED"
    return result, rows


def write_outputs(out_dir, result, rows, paths):
    os.makedirs(out_dir, exist_ok=True)
    result["inputs_sha256"] = {os.path.relpath(p, paths.project).replace("\\", "/"): h
                               for p, h in sorted(paths.read.items())}
    with open(os.path.join(out_dir, "rr001_result.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(result, fh, indent=1, sort_keys=False)
        fh.write("\n")
    if rows:
        with open(os.path.join(out_dir, "rr001_events.csv"), "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)


def _fmt(x, inf):
    return inf if x is None else f"{x:+.4f}"


def summarize(result):
    print(f"verdict: {result.get('verdict')}" + (f" ({result['invalid_detail']})" if "invalid_detail" in result else ""))
    for key in ("primary_family", "secondary_occlusion_family"):
        for h in result.get(key, []):
            if "estimate" in h:
                db, sb = h["decision_bound"], h["sensitivity_bound"]
                print(f"{h['id']:8s} {h['stratum']:9s} {h['value']:24s} est={h['estimate']:+.4f} "
                      f"LB[{db['procedure']}]={_fmt(db.get('lower'), '-inf')} threshold={h['threshold']} "
                      f"-> {h['decision']} ({h['descriptive_label']}; 95% [{_fmt(h['interval95'][0], '-inf')}, "
                      f"{_fmt(h['interval95'][1], '+inf')}]; sens {sb['procedure']} LB={_fmt(sb.get('lower'), '-inf')}; "
                      f"undefined resamples {h['resamples_undefined']})")
            else:
                print(f"{h['id']:8s} {h['stratum']:9s} -> {h['decision']}")
    for name, nc in result.get("negative_controls", {}).items():
        if name.startswith("NC3"):
            for t, v in nc.items():
                print(f"{name} {t}: est={v.get('estimate', float('nan')):+.4f} "
                      f"LB={_fmt(v.get('decision_bound', {}).get('lower'), '-inf')} -> {v['decision']} {v['status']}")
        elif "estimate" in nc:
            print(f"{name}: est={nc['estimate']:+.4f} 95% [{_fmt(nc['interval95'][0], '-inf')}, "
                  f"{_fmt(nc['interval95'][1], '+inf')}] band {nc['band']} {nc['status']}")
        else:
            print(f"{name}: {nc['decision']} {nc.get('status')}")
    for t, e in result.get("descriptive", {}).items():
        print(f"  {t:9s} balanced AUROC native={e['native'].get('estimate', float('nan')):.3f} "
              f"occl={e['occlusion'].get('estimate', float('nan')):.3f} feat={e['feature'].get('estimate', float('nan')):.3f} "
              f"raw={e['raw'].get('estimate', float('nan')):.3f}; coverage "
              + " ".join(f"{m}:{v['detected']}/{v['injected']}" for m, v in e["detection_coverage"].items()))


# ---- selftest (seeds 0-4; scratch writes only under --scratch-root) --------------------------------------------------
def _write_synthetic_first(paths, ck, seed, model):
    """Selftest only: an extension file in the format of protocol section 12.3 whose attributions are the stored
    peak-window attributions (a code-path stand-in, not a first-alert attribution)."""
    d = np.load(os.path.join(paths.data, f"telemetry_seed{seed}.npz"))
    events = json.loads(str(d["ev_te"]))
    _, Ste = window_features(d["Xte"])
    z = np.load(os.path.join(ck, f"model_seed{seed}_{model}.npz"))
    ms, thr, det = z["ms_te"], float(z["thr"]), np.asarray(z["det"], dtype=bool)
    first_idx = np.full(len(events), -1, dtype=np.int64)
    for k, e in enumerate(events):
        wi = windows_of_event(Ste, e)
        flagged = wi[ms[wi] > thr]
        if det[k]:
            first_idx[k] = int(flagged[0])
    np.savez_compressed(os.path.join(ck, f"model_seed{seed}_{model}_first.npz"), att_nat_first=z["att_nat"],
                        att_occ_first=z["att_occ"], first_idx=first_idx)
    z.close()


def _resave(path, **changes):
    z = np.load(path)
    arrs = {k: z[k] for k in z.files}
    z.close()
    for k, fn in changes.items():
        arrs[k] = fn(arrs[k].copy())
    np.savez_compressed(path, **arrs)


def selftest(project, scratch_root):
    results = []

    def check(name, ok, detail):
        results.append(dict(name=name, passed=bool(ok), detail=detail))
        print(("PASS " if ok else "FAIL ") + name + ": " + detail)

    seeds = sorted(DESIGN_SEEDS)
    base = Paths(project)
    rows, _, _, first_ok = collect(base, seeds, ALL_MODELS)
    C = seed_multiplicities(len(seeds), B_BOOT, ENTROPY_BOOT)
    proc = "percentile_1_120"
    check("R1-07 stored seeds 0-4 pass the V2 validation (detection vectors, replicates, features)", len(rows) == 624,
          f"{len(rows)} event-detector records, first-alert files present: {first_ok}")
    # R1-06: detector-specific contrasts execute (family of one detector), in design coverage
    det = [evaluate_contrast(rows, seeds, (m,), t, "native_minus_feature" if t in SUPERIORITY_TYPES
                             else "feature_minus_native", "superiority" if t in SUPERIORITY_TYPES else "noninferiority",
                             MARGIN_SUP if t in SUPERIORITY_TYPES else MARGIN_NI, N_DETECTOR_HYP, C, True, proc)
           for t in TYPES for m in PRIMARY]
    executed = sum(r["decision"] in ("EXPLORATORY_SUPPORTED", "EXPLORATORY_NOT_SUPPORTED") for r in det)
    r1 = [r for r in det if r["stratum"] == "stuck" and r["family"] == ["hgb"]][0]
    check("R1-06 detector-specific contrasts execute with a one-detector family", executed == 30
          and r1["family_size"] == 1, f"{executed}/30 executed; stuck/hgb est={r1['estimate']:+.5f} "
                                      f"LB={_fmt(r1['decision_bound']['lower'], '-inf')} rank {r1['decision_bound']['rank']} "
                                      f"-> {r1['decision']}")
    # R1-04: fixed five-detector target, no fallback, undefined resamples counted
    r5 = evaluate_contrast(rows, seeds, PRIMARY, "stuck", "native_minus_feature", "superiority", MARGIN_SUP,
                           N_PRIMARY_HYP, C, True, proc)
    N, n = cell_arrays(rows, seeds, PRIMARY, "stuck", "native_minus_feature")
    direct = int(((C @ n) == 0).any(axis=1).sum())
    check("R1-04 undefined resamples (a primary detector without events) are counted", r5["resamples_undefined"] == direct
          and direct > 0, f"{r5['resamples_undefined']} of {B_BOOT} (direct recount {direct})")
    k = rank_for(ALPHA_FAMILY / N_PRIMARY_HYP)
    check("R1-04 undefined resamples sit at -inf for the lower bound", (r5["decision_bound"]["lower"] is None)
          == (k <= direct), f"rank {k}, undefined {direct}, lower {_fmt(r5['decision_bound']['lower'], '-inf')}")
    rows_drop = [x for x in rows if not (x["model"] == "iforest" and x["type"] == "stuck")]
    r4 = evaluate_contrast(rows_drop, seeds, PRIMARY, "stuck", "native_minus_feature", "superiority", MARGIN_SUP,
                           N_PRIMARY_HYP, C, True, proc)
    check("R1-04 a primary detector without events gives INCONCLUSIVE_COVERAGE (no fallback to fewer)",
          r4["decision"] == "INCONCLUSIVE_COVERAGE", r4["decision"])
    nc3 = nc3_eval(rows_drop, seeds, "stuck", MARGIN_SUP, C, True, proc)
    check("L-02 NC-3 coverage failure is UNEVALUABLE, not a pass", nc3["status"] == "UNEVALUABLE_COVERAGE"
          and nc3["passed"] is None, f"{nc3['status']} passed={nc3['passed']}")
    # R1-01 and AD-11: the four candidate procedures; decisions are SUPPORTED/NOT_SUPPORTED only
    labels, inconsistent = set(), []
    for p in PROCEDURES:
        for t in TYPES:
            sup = t in SUPERIORITY_TYPES
            h = evaluate_contrast(rows, seeds, PRIMARY, t, "native_minus_feature" if sup else "feature_minus_native",
                                  "superiority" if sup else "noninferiority", MARGIN_SUP if sup else MARGIN_NI,
                                  N_PRIMARY_HYP, C, True, p)
            labels.add(h["decision"])
            db = h["decision_bound"]
            thr = float(Fraction(h["threshold"]))
            consistent = (db["lower"] is None and not db["passes"]) or (db["lower"] is not None and (
                abs(db["lower"] - thr) < 1e-9 or db["passes"] == (db["lower"] > thr)))
            if not consistent:
                inconsistent.append((p, t, db))
    check("R1-01 confirmatory labels are SUPPORTED/NOT_SUPPORTED only (REVERSE descriptive)",
          labels <= {"EXPLORATORY_SUPPORTED", "EXPLORATORY_NOT_SUPPORTED", "INCONCLUSIVE_COVERAGE"}, str(sorted(labels)))
    check("AD-11 four candidate procedures executed on H1-H6 with exact decisions consistent with their bounds",
          not inconsistent, f"{', '.join(PROCEDURES)}; inconsistent {inconsistent[:2]}")
    # R1-07: confirmatory refusals (FRESH_BLOCK unset; collisions)
    for tried, expect in (([3], "already used"), ([2007], "collides"), ([21001], "collides"),
                          (list(range(22000, 22120)), "FRESH_BLOCK")):
        try:
            guard_seeds("confirmatory", tried, tried)
            msg = "NOT REFUSED"
        except SystemExit as exc:
            msg = str(exc)
        check(f"R1-07 confirmatory refuses {tried[0]}{'-' + str(tried[-1]) if len(tried) > 1 else ''}",
              expect in msg, msg[:160])
    # R1-07 / R1-08 on scratch copies of the seeds 0-4 checkpoints (written ONLY under scratch_root)
    with tempfile.TemporaryDirectory(dir=scratch_root, prefix="rr001_selftest_") as td:
        ck = os.path.join(td, "ckpt")
        os.makedirs(ck)
        for s in seeds:
            shutil.copy2(os.path.join(base.ckpt, f"feat_seed{s}.npz"), ck)
            for m in ALL_MODELS:
                shutil.copy2(os.path.join(base.ckpt, f"model_seed{s}_{m}.npz"), ck)

        def fresh():
            return Paths(project, ckpt=ck)

        rows2, _, _, _ = collect(fresh(), seeds, ALL_MODELS)
        check("scratch copies reproduce the stored rows", rows2 == rows, f"{len(rows2)} rows")
        for s in seeds:
            for m in ALL_MODELS:
                _write_synthetic_first(base, ck, s, m)
        res, _ = analyze(fresh(), seeds, True, MARGIN_SUP, MARGIN_NI, proc, require_first=True)
        fa = res.get("descriptive", {}).get("coupling", {}).get("first_alert", {})
        ran = [v for v in ("first_native_minus_feature", "first_occlusion_minus_feature") if
               isinstance(fa.get(v), dict) and fa[v]["decision"].startswith("EXPLORATORY_")]
        check("R1-08 first-alert native and occlusion contrasts execute", res.get("verdict") == "EXPLORATORY_DESIGN_RUN"
              and len(ran) == 2, f"verdict {res.get('verdict')}; executed {ran}")
        os.remove(os.path.join(ck, "model_seed2_ae_first.npz"))
        res, _ = analyze(fresh(), seeds, True, MARGIN_SUP, MARGIN_NI, proc, require_first=True)
        check("R1-08 a missing extension file gives INVALID_COMPLETENESS (required)",
              res.get("verdict") == "INVALID_COMPLETENESS", str(res.get("verdict")))
        res, _ = analyze(fresh(), seeds, True, MARGIN_SUP, MARGIN_NI, proc, require_first=False)
        check("R1-08 a partially present extension gives INVALID_COMPLETENESS (no silent drop)",
              res.get("verdict") == "INVALID_COMPLETENESS", f"{res.get('verdict')}: {res.get('invalid_detail', '')[:90]}")
        for s in seeds:
            for m in ALL_MODELS:
                p = os.path.join(ck, f"model_seed{s}_{m}_first.npz")
                if os.path.exists(p):
                    os.remove(p)
        mp = os.path.join(ck, "model_seed1_hgb.npz")
        z = np.load(mp)
        kdet = int(np.flatnonzero(z["det"])[0])
        kund = int(np.flatnonzero(~np.asarray(z["det"], dtype=bool))[0])
        z.close()

        def nan_one(a):
            a[1, kdet, 0] = np.nan
            return a

        def flip(a):
            a[kund] = True
            return a

        def nudge(a):
            a.flat[0] += 1e-12
            return a

        for label, fn_path, change, expect in (
                ("R1-07 a missing replicate value gives INVALID_COMPLETENESS", mp, dict(att_nat=nan_one),
                 "INVALID_COMPLETENESS"),
                ("R1-07 a detection vector inconsistent with ms_te/thr gives INVALID_SELF_CONSISTENCY", mp,
                 dict(det=flip), "INVALID_SELF_CONSISTENCY"),
                ("R1-07 a feature unit differing from the recomputation gives INVALID_FEATURE_RECOMPUTE",
                 os.path.join(ck, "feat_seed3.npz"), dict(Xte_F=nudge), "INVALID_FEATURE_RECOMPUTE")):
            keep = fn_path + ".keep"
            shutil.copy2(fn_path, keep)
            _resave(fn_path, **change)
            try:
                collect(fresh(), seeds, ALL_MODELS)
                got = "no failure"
            except Invalid as exc:
                got = exc.verdict
            shutil.move(keep, fn_path)
            check(label, got == expect, got)
        fpth = os.path.join(ck, "feat_seed0.npz")
        shutil.move(fpth, fpth + ".keep")
        res, _ = analyze(fresh(), seeds, True, MARGIN_SUP, MARGIN_NI, proc)
        shutil.move(fpth + ".keep", fpth)
        check("R1-07 a missing feature unit gives INVALID_COMPLETENESS (mandatory checkpoint)",
              res.get("verdict") == "INVALID_COMPLETENESS", f"{res.get('verdict')} missing {res.get('missing_outputs')}")
        # frozen input manifest
        pth = fresh()
        files = {}
        for s in seeds:
            for p in [os.path.join(pth.data, f"telemetry_seed{s}.npz"), os.path.join(pth.ckpt, f"feat_seed{s}.npz")] + \
                    [os.path.join(pth.ckpt, f"model_seed{s}_{m}.npz") for m in ALL_MODELS] + \
                    [os.path.join(pth.published, f"model_seed{s}_{m}.json") for m in ALL_MODELS]:
                files[os.path.relpath(p, td).replace("\\", "/")] = sha256_file(p)
        man = dict(schema="rr001-input-manifest-1", files=files,
                   code={"src/rr001_analysis.py": code_hashes()["rr001_analysis.py"],
                         "src/common.py": code_hashes()["common.py"]})
        mpath = os.path.join(td, "INPUT_MANIFEST.json")
        with open(mpath, "w", encoding="utf-8") as fh:
            json.dump(man, fh)
        pth = fresh()
        info = load_manifest(pth, mpath)
        rows3, _, _, _ = collect(pth, seeds, ALL_MODELS)
        check("R1-07 inputs and code verified against a frozen manifest before inference",
              rows3 == rows and len(pth.read) == info["n_files"], f"{info['n_files']} files, code {sorted(info['code_sha256'])}")
        _resave(os.path.join(ck, "model_seed4_pca.npz"), thr=lambda a: a + 1.0)
        pth = fresh()
        load_manifest(pth, mpath)
        try:
            collect(pth, seeds, ALL_MODELS)
            got = "no failure"
        except Invalid as exc:
            got = exc.verdict
        check("R1-07 a changed input file gives INVALID_MANIFEST", got == "INVALID_MANIFEST", got)
        man_bad = dict(man, code={"src/rr001_analysis.py": "0" * 64, "src/common.py": man["code"]["src/common.py"]})
        with open(mpath, "w", encoding="utf-8") as fh:
            json.dump(man_bad, fh)
        try:
            load_manifest(fresh(), mpath)
            got = "no failure"
        except Invalid as exc:
            got = exc.verdict
        check("R1-07 running code that differs from the frozen code gives INVALID_MANIFEST", got == "INVALID_MANIFEST", got)
        # exclusion ledger
        logs = os.path.join(td, "logs")
        os.makedirs(logs)
        recs = []
        for i in range(2):
            lp = os.path.join(logs, f"model_4_ae_attempt{i}.log")
            with open(lp, "w", encoding="utf-8") as fh:
                fh.write("Traceback (most recent call last):\nValueError: synthetic selftest failure\n")
            recs.append(dict(attempt_id=f"a{i}", exit_code=1, error_signature="ValueError: synthetic selftest failure",
                             log_path=f"logs/model_4_ae_attempt{i}.log", log_sha256=sha256_file(lp)))
        led = dict(schema="rr001-exclusion-ledger-1", exclusions=[dict(seed=4, unit_id="model:4:ae",
                                                                       failure_class="deterministic", attempts=recs)])
        lpath = os.path.join(td, "EXCLUSION_LEDGER.json")
        with open(lpath, "w", encoding="utf-8") as fh:
            json.dump(led, fh)
        exc_ok, _ = load_exclusion_ledger(lpath, seeds)
        shutil.move(os.path.join(ck, "model_seed4_ae.npz"), os.path.join(td, "moved_aside.npz"))
        _, excl, _, verdict = seed_completeness(fresh(), seeds, exc_ok, False)
        check("R1-07 a ledger-backed exclusion is accepted and the 5% ceiling applies", excl == [4]
              and verdict == "INVALID_EXCLUDED_SEEDS", f"excluded {excl}, verdict {verdict} (1/5 > 1/20)")
        _, _, _, verdict = seed_completeness(fresh(), seeds, {}, False)
        check("R1-07 an undeclared missing output gives INVALID_COMPLETENESS", verdict == "INVALID_COMPLETENESS",
              str(verdict))
        for label, mutate in (("a failure record whose hash differs", lambda L: L["exclusions"][0]["attempts"][0].update(
                log_sha256="0" * 64)), ("a transient failure class", lambda L: L["exclusions"][0].update(
                failure_class="transient")), ("a single attempt", lambda L: L["exclusions"][0].update(
                attempts=L["exclusions"][0]["attempts"][:1]))):
            bad = json.loads(json.dumps(led))
            mutate(bad)
            with open(lpath, "w", encoding="utf-8") as fh:
                json.dump(bad, fh)
            try:
                load_exclusion_ledger(lpath, seeds)
                got = "accepted"
            except Invalid as exc:
                got = exc.verdict
            check(f"R1-07 exclusion with {label} is rejected", got == "INVALID_EXCLUSION_LEDGER", got)
    # R1-08: frozen flat src/ layout imports only from its own folder
    with tempfile.TemporaryDirectory(dir=scratch_root, prefix="rr001_layout_") as td:
        src = os.path.join(td, "src")
        os.makedirs(src)
        shutil.copy2(os.path.abspath(__file__), src)
        shutil.copy2(os.path.abspath(_common.__file__), src)
        proc_ = subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", os.path.join(src, "rr001_analysis.py"),
                                project, "--mode", "layout-probe", "--seeds", "0", "--allow-seeds", "0"],
                               capture_output=True, text=True)
        out = proc_.stdout.strip()
        check("R1-08 a flat src/ copy imports common.py only from its own folder",
              proc_.returncode == 0 and "LAYOUT frozen_flat_src" in out
              and os.path.normcase(os.path.join(src, "common.py")) in os.path.normcase(out)
              and not os.path.exists(os.path.join(src, "__pycache__")), out[:200])
    n_pass = sum(r["passed"] for r in results)
    print(f"SELFTEST {'PASSED' if n_pass == len(results) else 'FAILED'} ({n_pass}/{len(results)})")
    return results


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("project")
    ap.add_argument("--mode", required=True,
                    choices=["positive-control", "generator-check", "design", "confirmatory", "check-seed-block",
                             "selftest", "layout-probe"])
    ap.add_argument("--seeds", required=True)
    ap.add_argument("--allow-seeds", required=True, help="explicit allow-list; every seed must be in it")
    ap.add_argument("--data-dir")
    ap.add_argument("--ckpt-dir")
    ap.add_argument("--published-dir", help="per-unit JSON rows (results/raw for seeds 0-4; the run ckpt dir later)")
    ap.add_argument("--protocol")
    ap.add_argument("--lock-tool")
    ap.add_argument("--out")
    ap.add_argument("--procedure", choices=sorted(PROCEDURES), help="design mode only (AD-11 candidates)")
    ap.add_argument("--margin-sup", help="design mode only")
    ap.add_argument("--margin-ni", help="design mode only")
    ap.add_argument("--input-manifest", help="confirmatory: frozen manifest of every input and code file (R1-07)")
    ap.add_argument("--exclusion-ledger", help="excluded seeds with their failure records (R1-07, E0a)")
    ap.add_argument("--scratch-root", help="selftest only: the folder under which scratch copies are written")
    args = ap.parse_args()
    seeds, allow = parse_seeds(args.seeds), parse_seeds(args.allow_seeds)
    guard_seeds(args.mode, seeds, allow)
    if args.mode != "design" and (args.margin_sup or args.margin_ni or args.procedure):
        raise SystemExit("REFUSED: margins and the procedure can be overridden only in design mode")
    if args.mode == "layout-probe":
        print(f"LAYOUT {LAYOUT} code_dir={CODE_DIR} common={os.path.abspath(_common.__file__)}")
        sys.exit(0)
    paths = Paths(args.project, args.data_dir, args.ckpt_dir, args.published_dir)
    if args.mode == "check-seed-block":
        collisions, internal = check_seed_block(seeds)
        print(f"candidate block {seeds[0]}-{seeds[-1]} ({len(seeds)} seeds): {len(collisions)} collisions with used "
              f"RNG integers, {len(internal)} internal derived collisions")
        for c in collisions[:20]:
            print("  COLLISION", c)
        sys.exit(1 if collisions or internal else 0)
    if args.mode == "positive-control":
        out, _, _ = positive_control(paths)
        if args.out:
            os.makedirs(args.out, exist_ok=True)
            with open(os.path.join(args.out, "rr001_positive_control.json"), "w", encoding="utf-8", newline="\n") as fh:
                json.dump(out, fh, indent=1)
                fh.write("\n")
        sys.exit(0 if out["passed"] else 2)
    if args.mode == "generator-check":
        rep = generator_check(paths, seeds)
        sys.exit(0 if all(v["bit_identical"] for v in rep.values()) else 2)
    if args.mode == "selftest":
        if not args.scratch_root or not os.path.isdir(args.scratch_root):
            raise SystemExit("REFUSED: selftest needs an existing --scratch-root (scratch copies are written there only)")
        res = selftest(args.project, os.path.abspath(args.scratch_root))
        sys.exit(0 if all(r["passed"] for r in res) else 2)
    lock_line, manifest_info, ledger_sha = None, None, None
    design = args.mode == "design"
    if design:
        procedure = args.procedure or DECISION_PROCEDURE
        if procedure not in PROCEDURES:
            raise SystemExit("REFUSED: design mode needs --procedure while DECISION_PROCEDURE (AD-11) is unset")
        require_first = False
    else:
        lock_line = verify_lock(args)
        if not (args.data_dir and args.ckpt_dir and args.published_dir and args.out and args.input_manifest):
            raise SystemExit("REFUSED: confirmatory mode needs explicit --data-dir, --ckpt-dir, --published-dir, "
                             "--input-manifest and --out")
        procedure, require_first = DECISION_PROCEDURE, bool(FIRST_ALERT_EXTENSION)
    ms = Fraction(args.margin_sup) if args.margin_sup else MARGIN_SUP
    mn = Fraction(args.margin_ni) if args.margin_ni else MARGIN_NI
    code_start = code_hashes()
    try:
        if not design:
            manifest_info = load_manifest(paths, args.input_manifest)
        exclusions, ledger_sha = load_exclusion_ledger(args.exclusion_ledger, seeds)
    except Invalid as exc:
        result, rows = dict(change_id=CHANGE_ID, mode=args.mode, verdict=exc.verdict, invalid_detail=exc.detail), []
    else:
        result, rows = analyze(paths, seeds, design, ms, mn, procedure, exclusions, require_first)
    drift = [p for p, h in paths.read.items() if sha256_file(p) != h]
    if code_hashes() != code_start or drift:
        result["verdict"] = "INVALID_INPUT_DRIFT"
        result["drifted_files"] = drift[:20]
    result.update(protocol_lock_verify=lock_line, input_manifest=manifest_info, exclusion_ledger_sha256=ledger_sha,
                  code_sha256=code_start, command=dict(orig_argv=list(sys.orig_argv), flags=dict(
                      isolated=sys.flags.isolated, dont_write_bytecode=sys.flags.dont_write_bytecode,
                      utf8_mode=sys.flags.utf8_mode)))
    summarize(result)
    if args.out:
        write_outputs(args.out, result, rows, paths)
    sys.exit(0 if result["verdict"] in ("COMPLETED", "EXPLORATORY_DESIGN_RUN") else 2)


if __name__ == "__main__":
    main()
