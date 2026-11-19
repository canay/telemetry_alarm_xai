#!/usr/bin/env python3
"""Calibration study of the F07-RR-001 decision procedures (protocol candidate V2; review1 disposition R1-01).

Date/time: 2026-11-17 23:27 +03:00 (written)
Tool: Claude Code (Windows), protocol-writing subagent of the lead session
Model, if known: claude-opus-5-5
Operation ID: f07-rejection-recovery-b-mcc-20261117 (lead operation)
Change ID: MCC-F07-FAULT-TYPE-CONDITIONAL-20261117 (ACCEPT_PREPARATION_ONLY; protocol CANDIDATE, NOT locked)

Usage (-B: no bytecode cache next to the frozen code):
  python -I -B -X utf8 code/rr001/calib_sim.py <project> --out MD/02_design/rr001/calibration_result_v2.json

What it does. For S = 120, 240 and 360 fresh seeds it simulates studies under the main variance model J, the stress
scenarios JS80 and JS90 and the V1 sensitivity model MA (engine: power_sim.py), and applies the EXACT final decision
procedures of rr001_analysis.py V2 with the final bootstrap: B = 24,000 rows of the analysis multiplicity matrix
seed_multiplicities(S, 24000, ENTROPY_BOOT) (the very matrix the confirmatory run will use), the fixed five-detector
target, the coverage rule (all five detectors >= 30 events in >= 10 seeds, otherwise no rejection) and undefined
resamples at -inf. Under the global boundary null every hypothesis sits exactly at its boundary (H1-H2: theta = +0.03;
H3-H6: theta = -0.03) in the same simulated study, so within-seed dependence across the six strata is preserved by the
shared donor seed and the shared multiplicity matrix. Reported: per-hypothesis boundary rejection and the family-wise
rejection with Clopper-Pearson 95% Monte Carlo intervals, for percentile_1_120 (rank 200), percentile_1_240 (rank 100),
jackknife_t_1_120 and studentized_1_120 (fewer studies; it costs about 50 times more per study). Power at the assumed
native advantages 0.06/0.05/0.045/0.04 follows from the same studies by translation. The negative-control gate is not
simulated (it can only remove rejections), so the reported family-wise error is an upper reading for that step.
Before the grid, the vectorised engine is checked against the exact rr001_analysis.py functions (Boot, jackknife_t_bound,
studentized_bound) on the design seeds 0-4 and on simulated studies with integer data.
"""
import argparse
import json
import math
import os
import platform
import sys
import time
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import power_sim as PS  # noqa: E402
import rr001_analysis as RA  # noqa: E402

CALIB_ENTROPY = (20261117, 606)            # + (model index, S, sub-run)
S_GRID = (120, 240, 360)                   # the three seed counts of the disposition
S_EXTRA = (480, 600)                       # larger candidate seed counts, main model and JS90 only
REPS = {"J": 8000, "JS80": 3000, "JS90": 4000, "MA": 3000}
REPS_EXTRA = 3000
STUD_REPS = {"J": 1000, "JS90": 500}
STUD_S = {"J": (360,), "JS90": (360,)}     # compute ceiling: the studentized procedure costs ~10x per study
PROCS = ("percentile_1_120", "percentile_1_240", "jackknife_t_1_120", "studentized_1_120")
FWER_TARGET = 0.05


def engine_vs_exact(design, rows, check):
    """The vectorised engine equals the exact rr001_analysis.py procedures (no centring, no coverage rule)."""
    report = []
    seeds = sorted(RA.DESIGN_SEEDS)
    N0 = np.zeros((1, len(seeds), PS.T, PS.M))
    n0 = np.zeros_like(N0)
    for ti, t in enumerate(PS.TYPES):
        val = "native_minus_feature" if t in RA.SUPERIORITY_TYPES else "feature_minus_native"
        N, n = RA.cell_arrays(rows, seeds, PS.PRIMARY, t, val)
        N0[0, :, ti, :], n0[0, :, ti, :] = N, n
    rng = np.random.default_rng([*CALIB_ENTROPY, 99])
    Ns, ns = PS.simulate_batch(design, "J", 120, 3, rng, None)
    cases = [("design seeds 0-4", N0, n0)] + [(f"simulated J study {j} (S=120)", Ns[j:j + 1], ns[j:j + 1]) for j in range(3)]
    worst = 0.0
    for label, N, n in cases:
        S = N.shape[1]
        Ci = RA.seed_multiplicities(S, RA.B_BOOT, RA.ENTROPY_BOOT)
        Cf = Ci.astype(np.float64)
        tq = float(RA.t_quantile_rational(S - 1, PS.LEVEL_1)[0])
        if S >= 120:      # the batch functions themselves (coverage holds) must equal the raw engine values
            zero = np.zeros(PS.T)
            o = PS.bounds_batch(N, n, Cf, zero, PS.RANKS_FULL, tq)
            st = PS.studentized_batch(N, n, Cf, zero, RA.rank_for(Fraction(1, 120)))
        for ti, t in enumerate(PS.TYPES):
            Ni, ni = N[0, :, ti, :].astype(np.int64), n[0, :, ti, :].astype(np.int64)
            boot = RA.Boot(Ni, ni, Ci)
            ex = {"percentile_1_120": boot.lower(200), "percentile_1_240": boot.lower(100)}
            jk = RA.jackknife_t_bound(Ni, ni, Fraction(1, 120), Fraction(0))
            sb = RA.studentized_bound(boot, 200, Fraction(0))
            ex = {k: (None if v is None else float(v)) for k, v in ex.items()}
            ex["jackknife_t_1_120"] = jk["lower"]
            ex["studentized_1_120"] = sb["lower"]
            # engine values without coverage: recompute directly
            eng = _engine_raw(N[0:1, :, ti:ti + 1, :], n[0:1, :, ti:ti + 1, :], Cf, tq)
            variants = [("raw engine", eng)]
            if S >= 120:
                bat = {p: float(o["lb"][p][0, ti]) for p in PROCS[:3]}
                bat["studentized_1_120"] = float(st[0, ti])
                variants.append(("batch engine", {p: (None if not np.isfinite(v) else v) for p, v in bat.items()}))
            for vlabel, src in variants:
                for p in PROCS:
                    a, b = ex[p], src[p]
                    if a is None or b is None or not np.isfinite(b):
                        same = (a is None) and (b is None or not np.isfinite(b))
                        diff = 0.0 if same else float("inf")
                    else:
                        diff = abs(a - b)
                    worst = max(worst, diff)
                    report.append(dict(case=label, engine_variant=vlabel, stratum=t, procedure=p, exact=a,
                                       engine=None if (b is None or not np.isfinite(b)) else float(b), abs_diff=diff))
    check("engine equals the exact rr001_analysis.py procedures", worst < 1e-9,
          f"{len(report)} comparisons (4 procedures x 6 strata; design seeds 0-4 raw engine, 3 simulated studies raw "
          f"and batch engine), max |diff| {worst:.2e}")
    return dict(comparisons=report, max_abs_diff=worst)


def _engine_raw(N, n, C, tq):
    """Engine bounds for one stratum without the coverage rule (N, n of shape (1, S, 1, M)), uncentred AUROC."""
    S = N.shape[1]
    B = C.shape[0]
    A = C @ N[0, :, 0, :]
    D = C @ n[0, :, 0, :]
    und = (D == 0).any(1)
    with np.errstate(divide="ignore", invalid="ignore"):
        f = (A / D).mean(1)
    f[und] = -np.inf
    srt = np.sort(f)
    out = {"percentile_1_120": srt[199] / PS.GRID, "percentile_1_240": srt[99] / PS.GRID}
    for k in ("percentile_1_120", "percentile_1_240"):
        if not np.isfinite(out[k]):
            out[k] = None
    TN, Tn = N[0, :, 0, :].sum(0), n[0, :, 0, :].sum(0)
    rem_n, rem_N = Tn[None, :] - n[0, :, 0, :], TN[None, :] - N[0, :, 0, :]
    if (rem_n <= 0).any() or (Tn <= 0).any():
        out["jackknife_t_1_120"] = None
    else:
        loo = (rem_N / rem_n).mean(1)
        var = (S - 1) / S * ((loo - loo.mean()) ** 2).sum()
        out["jackknife_t_1_120"] = ((TN / Tn).mean() - tq * math.sqrt(var)) / PS.GRID
    st = _stud_one(N, n, C)
    out["studentized_1_120"] = None if not np.isfinite(st) else st
    assert B == RA.B_BOOT
    return out


def _stud_one(N, n, C):
    """Studentized bound without coverage for a single stratum (uncentred AUROC)."""
    Nt, nt = N[0, :, 0, :], n[0, :, 0, :]
    M = Nt.shape[1]
    B = C.shape[0]
    A, D = C @ Nt, C @ nt
    pairs = [(i, j) for i in range(M) for j in range(M)]
    QNN = C @ np.stack([Nt[:, i] * Nt[:, j] for i, j in pairs], 1)
    QNn = C @ np.stack([Nt[:, i] * nt[:, j] for i, j in pairs], 1)
    Qnn = C @ np.stack([nt[:, i] * nt[:, j] for i, j in pairs], 1)
    und = (D == 0).any(1)
    Ds = np.where(D > 0, D, 1.0)
    th = A / Ds
    a, be = 1.0 / Ds, th / Ds
    v = np.zeros(B)
    for p, (i, j) in enumerate(pairs):
        v += a[:, i] * a[:, j] * QNN[:, p] - 2.0 * a[:, i] * be[:, j] * QNn[:, p] + be[:, i] * be[:, j] * Qnn[:, p]
    TN, Tn = Nt.sum(0), nt.sum(0)
    if (Tn <= 0).any():
        return float("-inf")
    thm = TN / Tn
    g = ((Nt - thm[None, :] * nt) / Tn[None, :]).sum(1)
    v_hat = float((g ** 2).sum())
    ok = ~und & (v > 0)
    T = np.full(B, np.inf)
    T[ok] = (M * (th.mean(1) - thm.mean()) / np.sqrt(np.where(v > 0, v, 1.0)))[ok]
    tq = np.sort(T)[B - 200]
    if not np.isfinite(tq) or v_hat <= 0:
        return float("-inf")
    return (thm.mean() - tq * math.sqrt(v_hat) / M) / PS.GRID


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--out", required=True)
    ap.add_argument("--scale", type=float, default=1.0, help="multiplies every study count (smoke runs only)")
    args = ap.parse_args()
    t_start = time.time()
    files = {"code/rr001/calib_sim.py": os.path.abspath(__file__),
             "code/rr001/power_sim.py": os.path.abspath(PS.__file__),
             "code/rr001/rr001_analysis.py": os.path.abspath(RA.__file__),
             "code/common.py": os.path.abspath(sys.modules["common"].__file__)}
    started_text, sha_start, command = PS.provenance_start(files)
    checks = []

    def check(name, ok, detail):
        checks.append(dict(name=name, passed=bool(ok), detail=detail))
        print(("PASS " if ok else "FAIL ") + name + ": " + detail, flush=True)
        assert ok, name

    print("== provenance ==")
    for k, v in sha_start.items():
        print(f"{k} sha256 {v}")
    print("command:", " ".join(sys.orig_argv), flush=True)
    print("== positive control (rr001_analysis.positive_control, seeds 0-4) ==")
    paths, pc, rows_all, design = PS.load_design(args.project, check)
    vm = PS.variance_model(design)
    print("== engine versus exact analysis code ==", flush=True)
    cross = engine_vs_exact(design, [r for r in rows_all if r["model"] in PS.PRIMARY], check)

    print("== design run on seeds 0-4 (exploratory; rr001_analysis.analyze, design mode) ==", flush=True)
    design_runs = {}
    for p in PROCS:
        res, _ = RA.analyze(paths, sorted(RA.DESIGN_SEEDS), True, RA.MARGIN_SUP, RA.MARGIN_NI, p)
        keep = dict(verdict=res["verdict"], primary_family=[], negative_controls={})
        for h in res["primary_family"]:
            keep["primary_family"].append(dict(id=h["id"], stratum=h["stratum"], estimate=h.get("estimate"),
                                               interval95=h.get("interval95"), decision=h["decision"],
                                               descriptive_label=h.get("descriptive_label"),
                                               decision_bound=h.get("decision_bound"),
                                               resamples_undefined=h.get("resamples_undefined")))
        for name, nc in res["negative_controls"].items():
            if name.startswith("NC3"):
                keep["negative_controls"][name] = {t: dict(estimate=v.get("estimate"), decision=v["decision"],
                                                           status=v["status"],
                                                           lower=v.get("decision_bound", {}).get("lower"))
                                                   for t, v in nc.items()}
            else:
                keep["negative_controls"][name] = dict(estimate=nc.get("estimate"), interval95=nc.get("interval95"),
                                                       status=nc["status"], band=nc["band"])
        if p == PROCS[0]:
            keep["descriptive_balanced_auroc"] = {t: {v: e[v].get("estimate") for v in ("native", "occlusion", "feature",
                                                                                         "raw")}
                                                  for t, e in res["descriptive"].items()}
            keep["event_weighted_feature_minus_native"] = {t: e["event_weighted_feature_minus_native"]
                                                           for t, e in res["descriptive"].items()}
            keep["first_equals_peak_share"] = {t: e["first_equals_peak_share"] for t, e in res["descriptive"].items()}
        design_runs[p] = keep
        print(p + ": " + "; ".join(f"{h['id']} est={h['estimate']:+.4f} LB={PS_fmt(h['decision_bound'].get('lower'))} "
                                   f"{h['decision']}" for h in keep["primary_family"]), flush=True)

    print("== calibration grid (B = 24,000, exact analysis matrix) ==", flush=True)
    cells = {}
    for mi, model in enumerate(PS.MODELS_V):
        cells[model] = {}
        for S in S_GRID + (S_EXTRA if model in ("J", "JS90") else ()):
            C = RA.seed_multiplicities(S, RA.B_BOOT, RA.ENTROPY_BOOT).astype(np.float64)
            R = max(50, int((REPS[model] if S in S_GRID else REPS_EXTRA) * args.scale))
            cell = PS.run_cell(design, model, S, R, C, PS.RANKS_FULL, (*CALIB_ENTROPY, mi, S, 0),
                               PS.sigma_units(vm, model))
            entry = dict(calibration=PS.calibration_summary(cell), power=PS.power_summary(cell), seconds=cell["seconds"],
                         studies=R)
            if model in STUD_REPS and S in STUD_S[model]:
                Rs = max(20, int(STUD_REPS[model] * args.scale))
                cs = PS.run_cell(design, model, S, Rs, C, PS.RANKS_FULL, (*CALIB_ENTROPY, mi, S, 1),
                                 PS.sigma_units(vm, model), studentized_k=RA.rank_for(Fraction(1, 120)))
                entry["studentized_subrun"] = dict(calibration=PS.calibration_summary(cs), power=PS.power_summary(cs),
                                                   seconds=cs["seconds"], studies=Rs,
                                                   note="separate studies; all four procedures on the same studies")
            cells[model][str(S)] = entry
            cal = entry["calibration"]
            line = " ".join(f"{p}: FWER={cal[p]['familywise']['rate']:.4f} [{cal[p]['familywise']['cp95'][0]:.4f},"
                            f"{cal[p]['familywise']['cp95'][1]:.4f}]" for p in PROCS[:3])
            if "studentized_subrun" in entry:
                cs_cal = entry["studentized_subrun"]["calibration"]["studentized_1_120"]["familywise"]
                line += f" studentized: FWER={cs_cal['rate']:.4f} [{cs_cal['cp95'][0]:.4f},{cs_cal['cp95'][1]:.4f}]"
            print(f"{model} S={S}: {line} [{entry['seconds']} s"
                  + (f" + {entry['studentized_subrun']['seconds']} s" if "studentized_subrun" in entry else "") + "]",
                  flush=True)

    # summary: which procedures are calibrated (upper CP bound of the family-wise rejection <= 0.05)
    summary = {}
    for model in PS.MODELS_V:
        for S in [int(x) for x in cells[model]]:
            e = cells[model][str(S)]
            for p in PROCS:
                src = e["calibration"].get(p) or e.get("studentized_subrun", {}).get("calibration", {}).get(p)
                if src is None:
                    continue
                fw = src["familywise"]
                worst_h = max(src["per_hypothesis"].values(), key=lambda x: x["rate"])
                summary[f"{model}|S={S}|{p}"] = dict(fwer=fw["rate"], fwer_cp95=fw["cp95"], studies=src["studies"],
                                                     calibrated=fw["cp95"][1] <= FWER_TARGET,
                                                     max_per_hypothesis_rate=worst_h["rate"],
                                                     max_per_hypothesis_cp95=worst_h["cp95"])
    for model in PS.MODELS_V:
        for S in [int(x) for x in cells[model]]:
            for p in PROCS[:3]:
                rates = cells[model][str(S)]["power"]["inconclusive_coverage_rate"]
                if max(rates.values()) > 0:
                    print(f"NOTE coverage failures {model} S={S}: {rates}")
    sha_end = {k: RA.sha256_file(p) for k, p in files.items()}
    check("code unchanged during the run", sha_end == sha_start, ", ".join(f"{k} {v[:12]}" for k, v in sha_end.items()))
    check("frozen pipeline modules not imported", not any(m in sys.modules for m in PS.NOT_IMPORTED),
          ", ".join(PS.NOT_IMPORTED))
    result = dict(
        metadata=dict(date_time=started_text, tool="Claude Code (Windows), protocol-writing subagent of the lead session",
                      model="claude-opus-5-5", operation_id="f07-rejection-recovery-b-mcc-20261117",
                      change_id=RA.CHANGE_ID, status="design-time calibration on exploratory seeds 0-4; not a result",
                      protocol="MD/02_design/rr001/F07_RR001_PROTOCOL_CANDIDATE_V2_20261117.md",
                      run_started_at=started_text, command=command, code_sha256_at_start=sha_start,
                      code_sha256_at_end=sha_end, code_not_imported_or_read=[f"code/{m}.py" for m in PS.NOT_IMPORTED],
                      python=platform.python_version(), numpy=np.__version__, scipy=__import__("scipy").__version__,
                      platform=platform.platform(), scale=args.scale),
        settings=dict(seed_counts=list(S_GRID), extra_seed_counts_J_JS90=list(S_EXTRA), extra_studies=REPS_EXTRA, studies=REPS, studentized_studies=STUD_REPS, studentized_seed_counts=STUD_S,
                      calib_entropy=list(CALIB_ENTROPY), var_entropy=list(PS.VAR_ENTROPY), bootstrap_resamples=RA.B_BOOT,
                      bootstrap_matrix="rr001_analysis.seed_multiplicities(S, 24000, ENTROPY_BOOT), all rows",
                      ranks=PS.RANKS_FULL, studentized_rank=200, jackknife_t_level="1/120 (t quantile rounded up to 1e-9)",
                      global_boundary_null="H1-H2 at theta = +0.03, H3-H6 at theta = -0.03, in the same simulated study",
                      fwer_target=FWER_TARGET, interval="Clopper-Pearson 95%", margins=PS.MARGINS,
                      effects=list(PS.EFFECTS), ni_true=list(PS.NI_TRUE)),
        positive_control=dict(passed=pc["passed"], n_checks=len(pc["checks"]),
                              checks_passed=sum(c["passed"] for c in pc["checks"])),
        inputs_sha256={os.path.relpath(p, paths.project).replace("\\", "/"): h for p, h in sorted(paths.read.items())},
        variance_model=vm,
        engine_vs_exact=cross,
        design_run_seeds_0_4=design_runs,
        calibration=cells,
        calibration_summary=summary,
        self_checks=checks,
        runtime_seconds=round(time.time() - t_start, 1))
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(result, fh, indent=1)
        fh.write("\n")
    print(f"wrote {args.out} ({result['runtime_seconds']} s)")


def PS_fmt(x):
    return "-inf" if x is None else f"{x:+.4f}"


if __name__ == "__main__":
    main()
