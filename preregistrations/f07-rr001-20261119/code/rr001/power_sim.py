#!/usr/bin/env python3
"""Design-time simulation engine and power grid for F07-RR-001, protocol candidate V2.

Date/time: 2026-11-17 22:02 +03:00 (V1 written); 2026-11-17 22:28 +03:00 (V1 amended); 2026-11-17 23:22 +03:00 (V2)
Tool: Claude Code (Windows), protocol-drafting subagent (V1) and protocol-writing subagent (V2) of the lead session
Model, if known: claude-opus-5-5
Operation ID: f07-rejection-recovery-b-mcc-20261117 (lead operation)
Change ID: MCC-F07-FAULT-TYPE-CONDITIONAL-20261117 (ACCEPT_PREPARATION_ONLY; protocol CANDIDATE, NOT locked)
V2 implements review1 dispositions R1-02 (1/22 in the margin grid), R1-04 (fixed five-detector target, undefined
resamples at -inf), R1-05 (joint physical-event variance model as main model; V1 model as sensitivity; stress
scenarios without assurance language; power at 0.06/0.05/0.045/0.04 with Monte Carlo standard errors). The V1 byte
copy of this file is in MD/02_design/rr001/candidate_v1_snapshot/. calib_sim.py imports this module as its engine.

Usage (-B: no bytecode cache next to the frozen code):
  python -I -B -X utf8 code/rr001/power_sim.py <project> --out MD/02_design/rr001/power_sim_result_v2.json

Inputs: ONLY the exploratory seeds 0-4 through rr001_analysis.py (which refuses any other seed); the positive control
runs first and must pass. Nothing is fitted and no generator seed is produced. The JSON records the SHA-256 of this
script, of rr001_analysis.py and of code/common.py at start and end (the run fails if any changed), sys.orig_argv and
the interpreter flags; telemetry_generator.py, run_unit.py and models.py are neither imported nor read.

Estimator and decision rule simulated (rr001_analysis.py V2): per stratum, the fixed five-detector balanced ratio
estimator; coverage requires EVERY primary detector to have >= 30 events in >= 10 seeds (otherwise
INCONCLUSIVE_COVERAGE, counted as no rejection); a bootstrap resample in which any primary detector has no event of the
stratum sits at -inf for the lower bound. Procedures: percentile_1_120, percentile_1_240 and jackknife_t_1_120 here;
studentized_1_120 in calib_sim.py. This grid uses the first 2,400 rows of the analysis multiplicity matrix
(ENTROPY_BOOT) with ranks 20 (1/120) and 10 (1/240); the equivalence block compares them with all 24,000 rows (ranks
200 and 100) on the same simulated studies.

Variance models (every model draws a donor design seed 0-4 uniformly for each simulated seed, so all six strata and all
detectors of a simulated seed come from one donor and within-seed dependence across strata is kept):
  J     main model (R1-05). For each fault type the donor's INJECTED events of that type (event IDs within seed and fault
        type, normally six, detected or not) are resampled with replacement, and each drawn event carries its whole
        detection vector and its per-detector paired difference across the five detectors. One physical event is
        therefore matched across detectors, and detection counts vary from seed to seed as they will on fresh seeds.
  JS80, JS90  variance stress scenarios (no assurance reading): J plus a seed-level normal effect per stratum, shared
        by the five detectors, scaled so that the per-seed influence variance of the balanced estimator equals
        4 s2 / chi2_{q,4} (q = 0.20 or 0.10), s2 being the influence variance of the five design seeds, whenever that
        exceeds the J variance.
  MA    the V1 two-stage model (sensitivity): donor detection counts kept per cell, events resampled independently
        inside every stratum-detector cell (this breaks the matching of one physical event across detectors).
Alternatives are imposed by a location shift of every per-event difference. The simulated data are centred so that
the balanced estimand is 0; every procedure is shift-equivariant, so the decision for an assumed effect e and margin
m follows from the centred lower bound LB0: superiority passes iff LB0 > m - e, non-inferiority iff LB0 > -m - true.
"""
import argparse
import datetime
import json
import math
import os
import platform
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rr001_analysis as RA  # noqa: E402

GRID = RA.GRID
TYPES, PRIMARY = RA.TYPES, RA.PRIMARY
T, M = len(TYPES), len(PRIMARY)
SUP_IDX = [TYPES.index(t) for t in RA.SUPERIORITY_TYPES]
NI_IDX = [TYPES.index(t) for t in RA.NONINFERIORITY_TYPES]
MODELS_V = ("J", "JS80", "JS90", "MA")
STRESS_Q = {"JS80": 0.20, "JS90": 0.10}
VAR_ENTROPY = (20261117, 303, 2, 0)        # variance-model diagnostics (shared with calib_sim.py)
POWER_ENTROPY = (20261117, 303, 2, 1)      # power grid: + (model index, S)
EQUIV_ENTROPY = (20261117, 303, 2, 2)      # rank-quantile equivalence: + (model index, S)
GRID_S = (120, 180, 240, 300, 360, 480, 600)
B_SMALL = 2400
RANKS_SMALL = {"percentile_1_120": 20, "percentile_1_240": 10}
RANKS_FULL = {"percentile_1_120": 200, "percentile_1_240": 100}
LEVEL_1 = 1 / 120
EFFECTS = (0.04, 0.045, 0.05, 0.06)
MARGINS = {"0.02": 0.02, "0.03": 0.03, "1/22": 1 / 22, "0.04": 0.04}
NI_TRUE = (0.0, -0.01, -0.02)
MAIN_MARGIN = "0.03"
EXPECTED_DESIGN_N = {"bias": 111, "drift": 116, "dropout": 84, "runaway": 130, "coupling": 66, "stuck": 48}
BATCH = 10


class Design:
    """Design structures from the positive-control rows of seeds 0-4 (primary detectors only)."""

    def __init__(self, paths, rows):
        self.J = {t: {} for t in TYPES}
        self.cells = {t: {m: [] for m in PRIMARY} for t in TYPES}
        for d in sorted(RA.DESIGN_SEEDS):
            z = np.load(paths.note(os.path.join(paths.data, f"telemetry_seed{d}.npz")))
            events = json.loads(str(z["ev_te"]))
            look = {(r["model"], r["k"]): r for r in rows if r["seed"] == d}
            for t in TYPES:
                sup = t in RA.SUPERIORITY_TYPES
                ks = [k for k, e in enumerate(events) if e["type"] == t]
                V = np.zeros((len(ks), M))
                K = np.zeros((len(ks), M))
                for i, k in enumerate(ks):
                    for mi, m in enumerate(PRIMARY):
                        r = look.get((m, k))
                        if r is not None:
                            V[i, mi] = (r["au_native"] - r["au_feature"]) if sup else (r["au_feature"] - r["au_native"])
                            K[i, mi] = 1.0
                self.J[t][d] = (V, K)
                for mi, m in enumerate(PRIMARY):
                    self.cells[t][m].append(V[K[:, mi] > 0, mi])
        self.theta_m = np.zeros((T, M))
        self.theta_u = np.zeros(T)                    # balanced design estimate in 1/440 units
        self.n_design = {}
        self.injected = {}
        for ti, t in enumerate(TYPES):
            Nd = sum(self.J[t][d][0].sum(0) for d in range(5))
            nd = sum(self.J[t][d][1].sum(0) for d in range(5))
            self.theta_m[ti] = Nd / nd
            self.theta_u[ti] = self.theta_m[ti].mean()
            self.n_design[t] = int(nd.sum())
            self.injected[t] = [int(len(self.J[t][d][0])) for d in range(5)]


def simulate_batch(design, model, S, Rb, rng, sig_u_units):
    """Rb simulated studies of S seeds: N, n of shape (Rb, S, T, M) in 1/440 units (integers except under JS*)."""
    N = np.zeros((Rb, S, T, M))
    n = np.zeros((Rb, S, T, M))
    donors = rng.integers(0, 5, size=(Rb, S))
    for d in range(5):
        mask = donors == d
        cnt = int(mask.sum())
        if not cnt:
            continue
        for ti, t in enumerate(TYPES):
            if model == "MA":
                for mi, m in enumerate(PRIMARY):
                    v = design.cells[t][m][d]
                    if len(v) == 0:
                        continue
                    draws = rng.integers(0, len(v), size=(cnt, len(v)))
                    N[:, :, ti, mi][mask] = v[draws].sum(1)
                    n[:, :, ti, mi][mask] = len(v)
            else:
                V, K = design.J[t][d]
                ne = len(V)
                if ne == 0:
                    continue
                cts = rng.multinomial(ne, np.full(ne, 1.0 / ne), size=cnt).astype(np.float64)
                N[:, :, ti, :][mask] = cts @ V
                n[:, :, ti, :][mask] = cts @ K
    if model in STRESS_Q:
        u = rng.standard_normal((Rb, S, T)) * sig_u_units[None, None, :]
        N += n * u[..., None]
    return N, n


def bounds_batch(N, n, C, theta_u, ranks, tq):
    """Centred lower bounds LB0 (AUROC units) of every stratum for the percentile ranks and the jackknife-t bound,
    with the fixed five-detector coverage rule and undefined resamples at -inf. C is float64 (exact integers)."""
    Rb, S, _, _ = N.shape
    B = C.shape[0]
    tot = n.sum(1)
    sw = (n > 0).sum(1)
    evaluable = ((tot >= RA.N_MIN_EVENTS) & (sw >= RA.N_MIN_SEEDS)).all(axis=2)
    TN = N.sum(1)
    with np.errstate(divide="ignore", invalid="ignore"):
        th_hat = (TN / tot).mean(2)                                  # (Rb, T) units, uncentred
        A = (C @ N.transpose(1, 0, 2, 3).reshape(S, -1)).reshape(B, Rb, T, M)
        D = (C @ n.transpose(1, 0, 2, 3).reshape(S, -1)).reshape(B, Rb, T, M)
        undefined = (D == 0).any(axis=3)
        f = (A / D).mean(axis=3) - theta_u[None, None, :]
    f[undefined] = -np.inf
    out = dict(evaluable=evaluable, undefined=undefined.sum(0), est=(th_hat - theta_u[None, :]) / GRID, lb={})
    ks = sorted(set(ranks.values()))
    part = np.partition(f, [k - 1 for k in ks], axis=0)
    for name, k in ranks.items():
        lb = part[k - 1] / GRID
        out["lb"][name] = np.where(evaluable, lb, -np.inf)
    rem_n = tot[:, None] - n
    rem_N = TN[:, None] - N
    jk_undef = (rem_n <= 0).any(axis=(1, 3))
    with np.errstate(divide="ignore", invalid="ignore"):
        loo = (rem_N / rem_n).mean(3)                                 # (Rb, S, T)
        var = (S - 1) / S * ((loo - loo.mean(1, keepdims=True)) ** 2).sum(1)
        lb_jk = (th_hat - tq * np.sqrt(var) - theta_u[None, :]) / GRID
    lb_jk[jk_undef | ~evaluable | ~np.isfinite(lb_jk)] = -np.inf
    out["lb"]["jackknife_t_1_120"] = lb_jk
    return out


def studentized_batch(N, n, C, theta_u, k):
    """Centred lower bound LB0 (AUROC units) of the studentized whole-seed bootstrap (rr001_analysis.studentized_bound)
    for every stratum; coverage and undefined resamples as in bounds_batch (T = +inf for an undefined resample)."""
    Rb, S, _, _ = N.shape
    B = C.shape[0]
    iu = [(i, j) for i in range(M) for j in range(i, M)]
    full = [(i, j) for i in range(M) for j in range(M)]
    tot = n.sum(1)
    sw = (n > 0).sum(1)
    evaluable = ((tot >= RA.N_MIN_EVENTS) & (sw >= RA.N_MIN_SEEDS)).all(axis=2)
    out = np.full((Rb, T), -np.inf)
    for ti in range(T):
        Nt, nt = N[:, :, ti, :], n[:, :, ti, :]
        X = np.concatenate([Nt, nt, np.stack([Nt[..., i] * Nt[..., j] for i, j in iu], -1),
                            np.stack([Nt[..., i] * nt[..., j] for i, j in full], -1),
                            np.stack([nt[..., i] * nt[..., j] for i, j in iu], -1)], -1)
        W = X.shape[-1]
        Q = (C @ X.transpose(1, 0, 2).reshape(S, Rb * W)).reshape(B, Rb, W)
        Q = np.ascontiguousarray(Q.transpose(2, 0, 1))              # (W, B, Rb): contiguous slices below
        A, D = Q[0:M], Q[M:2 * M]
        QNN, QNn = Q[2 * M:2 * M + len(iu)], Q[2 * M + len(iu):2 * M + len(iu) + len(full)]
        Qnn = Q[2 * M + len(iu) + len(full):]
        undefined = (D == 0).any(0)
        Ds = np.where(D > 0, D, 1.0)
        th = A / Ds
        a, be = 1.0 / Ds, th / Ds
        v = np.zeros((B, Rb))
        for p, (i, j) in enumerate(iu):
            w = 1.0 if i == j else 2.0
            v += w * (a[i] * a[j] * QNN[p] + be[i] * be[j] * Qnn[p])
        for p, (i, j) in enumerate(full):
            v -= 2.0 * a[i] * be[j] * QNn[p]
        TN, Tn = Nt.sum(1), nt.sum(1)
        okT = (Tn > 0).all(-1)
        Tns = np.where(Tn > 0, Tn, 1.0)
        th_hat_m = TN / Tns
        th_hat = th_hat_m.mean(-1)
        g = ((Nt - th_hat_m[:, None, :] * nt) / Tns[:, None, :]).sum(-1)
        v_hat = (g ** 2).sum(-1)
        ok = ~undefined & (v > 0)
        Tst = np.full((B, Rb), np.inf)
        vals = M * (th.mean(0) - th_hat[None, :]) / np.sqrt(np.where(v > 0, v, 1.0))
        Tst[ok] = vals[ok]
        tq = np.partition(Tst, B - k, axis=0)[B - k]
        with np.errstate(invalid="ignore"):
            lb0 = (th_hat - tq * np.sqrt(v_hat) / M - theta_u[ti]) / GRID
        lb0[~okT | ~evaluable[:, ti] | ~np.isfinite(lb0) | (v_hat <= 0)] = -np.inf
        out[:, ti] = lb0
    return out


def run_cell(design, model, S, R, C, ranks, entropy, sig_u_units, studentized_k=None, keep=False):
    """R simulated studies under one variance model and seed count; returns per-study centred lower bounds."""
    rng = np.random.default_rng(list(entropy))
    tq = float(RA.t_quantile_rational(S - 1, LEVEL_1)[0])
    lbs = {name: [] for name in list(ranks) + ["jackknife_t_1_120"] + (["studentized_1_120"] if studentized_k else [])}
    ev, und, est = [], [], []
    t0 = time.time()
    done = 0
    while done < R:
        rb = min(BATCH, R - done)
        N, n = simulate_batch(design, model, S, rb, rng, sig_u_units)
        o = bounds_batch(N, n, C, design.theta_u, ranks, tq)
        for name, v in o["lb"].items():
            lbs[name].append(v)
        if studentized_k:
            lbs["studentized_1_120"].append(studentized_batch(N, n, C, design.theta_u, studentized_k))
        ev.append(o["evaluable"])
        und.append(o["undefined"])
        est.append(o["est"])
        done += rb
    res = dict(lb={k: np.concatenate(v) for k, v in lbs.items()}, evaluable=np.concatenate(ev),
               undefined=np.concatenate(und), est=np.concatenate(est), seconds=round(time.time() - t0, 1))
    return res


def cp_interval(x, n, conf=0.95):
    from scipy.stats import beta
    lo = 0.0 if x == 0 else float(beta.ppf((1 - conf) / 2, x, n - x + 1))
    hi = 1.0 if x == n else float(beta.ppf(1 - (1 - conf) / 2, x + 1, n - x))
    return [lo, hi]


def prop(mask):
    R = len(mask)
    p = float(np.mean(mask))
    return dict(p=p, mc_se=math.sqrt(p * (1 - p) / R), x=int(np.sum(mask)), R=R)


def calibration_summary(cell):
    """Boundary rejection (each hypothesis at its boundary: LB0 > 0) per hypothesis and family-wise (global boundary
    null: all six at their boundaries in the same simulated study), with Clopper-Pearson 95% MC intervals."""
    ev = cell["evaluable"]
    R = ev.shape[0]
    out = {}
    for name, lb in cell["lb"].items():
        per = {}
        anyrej = np.zeros(R, dtype=bool)
        for ti, t in enumerate(TYPES):
            r = ev[:, ti] & (lb[:, ti] > 0.0)
            x = int(r.sum())
            per[t] = dict(rejections=x, rate=x / R, cp95=cp_interval(x, R))
            anyrej |= r
        x = int(anyrej.sum())
        out[name] = dict(per_hypothesis=per, familywise=dict(rejections=x, rate=x / R, cp95=cp_interval(x, R)),
                         studies=R)
    return out


def power_summary(cell):
    ev = cell["evaluable"]
    out = {}
    for name, lb in cell["lb"].items():
        e = {}
        for ti in SUP_IDX:
            e[TYPES[ti]] = {f"effect={ef},margin={mk}": prop(ev[:, ti] & (lb[:, ti] > mg - ef))
                            for ef in EFFECTS for mk, mg in MARGINS.items()}
        for ti in NI_IDX:
            e[TYPES[ti]] = {f"true={tr:+.2f},margin={mk}": prop(ev[:, ti] & (lb[:, ti] > -mg - tr))
                            for tr in NI_TRUE for mk, mg in MARGINS.items()}
        joint, all6 = {}, {}
        for ef in EFFECTS:
            for mk, mg in MARGINS.items():
                sup = np.ones(len(ev), dtype=bool)
                for ti in SUP_IDX:
                    sup &= ev[:, ti] & (lb[:, ti] > mg - ef)
                ni = np.ones(len(ev), dtype=bool)
                for ti in NI_IDX:
                    ni &= ev[:, ti] & (lb[:, ti] > -mg)
                joint[f"effect={ef},margin={mk}"] = prop(sup)
                all6[f"effect={ef},margin={mk},ni_true=0"] = prop(sup & ni)
        e["joint_H1_H2"] = joint
        e["all_six"] = all6
        out[name] = e
    out["inconclusive_coverage_rate"] = {t: float(1 - np.mean(ev[:, ti])) for ti, t in enumerate(TYPES)}
    out["undefined_resamples_mean_per_study"] = {t: float(np.mean(cell["undefined"][:, ti])) for ti, t in enumerate(TYPES)}
    out["undefined_resamples_max"] = {t: int(np.max(cell["undefined"][:, ti])) for ti, t in enumerate(TYPES)}
    out["estimator"] = {t: dict(mean_centred_estimate=float(np.mean(cell["est"][ev[:, ti], ti])),
                                sd_estimate=float(np.std(cell["est"][ev[:, ti], ti], ddof=1)))
                        for ti, t in enumerate(TYPES) if ev[:, ti].sum() > 1}
    return out


def variance_model(design, n_sim=200_000):
    """Per-stratum influence variances: five design seeds (s2), the J and MA models (simulated seeds) and the JS80/JS90
    stress scales (normal random effect sigma_u, AUROC units)."""
    from scipy.stats import chi2
    rng = np.random.default_rng(list(VAR_ENTROPY))
    out = {}
    NJ, nJ = simulate_batch(design, "J", n_sim, 1, rng, None)
    NA, nA = simulate_batch(design, "MA", n_sim, 1, rng, None)
    for ti, t in enumerate(TYPES):
        Nd = np.array([design.J[t][d][0].sum(0) for d in range(5)])
        nd = np.array([design.J[t][d][1].sum(0) for d in range(5)])
        th_m, nbar = design.theta_m[ti], nd.mean(0)
        psi5 = ((Nd - th_m * nd) / nbar).mean(1) / GRID
        s2 = float(np.var(psi5, ddof=1))
        entry = dict(design_balanced_estimate=float(design.theta_u[ti] / GRID),
                     design_detector_estimates={m: float(design.theta_m[ti, mi] / GRID) for mi, m in enumerate(PRIMARY)},
                     design_events={m: int(nd[:, mi].sum()) for mi, m in enumerate(PRIMARY)},
                     events_per_seed={m: [int(x) for x in nd[:, mi]] for mi, m in enumerate(PRIMARY)},
                     injected_per_seed=design.injected[t], influence_per_seed=[float(x) for x in psi5],
                     s2_influence_5_seeds=s2)
        for name, (Nx, nx) in (("J", (NJ, nJ)), ("MA", (NA, nA))):
            Ns, ns = Nx[0, :, ti, :], nx[0, :, ti, :]
            psi = ((Ns - th_m * ns) / nbar).mean(1) / GRID
            entry[f"var_influence_{name}"] = float(np.var(psi))
        ns = nJ[0, :, ti, :]
        ew2 = float(np.mean(((ns / nbar).mean(1)) ** 2))
        entry["E_w2_J"] = ew2
        entry["sigma_u"] = {"J": 0.0, "MA": 0.0}
        entry["var_influence"] = {"J": entry["var_influence_J"], "MA": entry["var_influence_MA"]}
        for name, q in STRESS_Q.items():
            ucl = 4.0 * s2 / float(chi2.ppf(q, 4))
            su2 = max(0.0, ucl - entry["var_influence_J"]) / ew2
            entry[f"ucl_{name}"] = ucl
            entry["sigma_u"][name] = float(math.sqrt(su2))
            entry["var_influence"][name] = float(entry["var_influence_J"] + su2 * ew2)
        out[t] = entry
    return out


def sigma_units(vm, model):
    return np.array([vm[t]["sigma_u"].get(model, 0.0) * GRID for t in TYPES])


def provenance_start(files):
    started = datetime.datetime.now().astimezone()
    z = started.strftime("%z")
    text = started.strftime("%Y-%m-%d %H:%M:%S ") + z[:3] + ":" + z[3:]
    sha = {k: RA.sha256_file(p) for k, p in files.items()}
    command = dict(orig_argv=list(sys.orig_argv), executable=sys.executable,
                   flags=dict(isolated=sys.flags.isolated, dont_write_bytecode=sys.flags.dont_write_bytecode,
                              utf8_mode=sys.flags.utf8_mode))
    return text, sha, command


NOT_IMPORTED = ("telemetry_generator", "run_unit", "models")


def load_design(project, check):
    """Positive control FIRST (seeds 0-4 only, enforced inside rr001_analysis), then the design structures."""
    RA.guard_seeds("positive-control", sorted(RA.DESIGN_SEEDS), sorted(RA.DESIGN_SEEDS))
    paths = RA.Paths(project)
    pc, rows_all, _ = RA.positive_control(paths)
    check("positive control passed", pc["passed"], f"{sum(c['passed'] for c in pc['checks'])}/{len(pc['checks'])} checks")
    rows = [r for r in rows_all if r["model"] in PRIMARY]
    assert {r["seed"] for r in rows} == set(RA.DESIGN_SEEDS), "design rows must come from seeds 0-4 only"
    design = Design(paths, rows)
    for t in TYPES:
        check(f"design events {t}", design.n_design[t] == EXPECTED_DESIGN_N[t],
              f"{design.n_design[t]} (expected {EXPECTED_DESIGN_N[t]}); injected per seed {design.injected[t]}")
    return paths, pc, rows_all, design


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--out", required=True)
    ap.add_argument("--reps", type=int, default=3000)
    ap.add_argument("--equiv-reps", type=int, default=2000)
    ap.add_argument("--grid", default=",".join(str(s) for s in GRID_S))
    args = ap.parse_args()
    t_start = time.time()
    files = {"code/rr001/power_sim.py": os.path.abspath(__file__),
             "code/rr001/rr001_analysis.py": os.path.abspath(RA.__file__),
             "code/common.py": os.path.abspath(sys.modules["common"].__file__)}
    started_text, sha_start, command = provenance_start(files)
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
    paths, pc, _, design = load_design(args.project, check)
    print("== variance model ==", flush=True)
    vm = variance_model(design)
    for t in TYPES:
        v = vm[t]
        print(f"{t:9s} design={v['design_balanced_estimate']:+.4f} s2(5 seeds)={v['s2_influence_5_seeds']:.5f} "
              f"J={v['var_influence']['J']:.5f} JS80={v['var_influence']['JS80']:.5f} JS90={v['var_influence']['JS90']:.5f} "
              f"MA={v['var_influence']['MA']:.5f}", flush=True)
    grid_s = [int(x) for x in args.grid.split(",")]

    print("== rank-quantile equivalence (B = 2,400 vs 24,000 on the same studies) ==", flush=True)
    equivalence = {}
    for mi, model in enumerate(("J", "JS90")):
        S = 360
        C_full = RA.seed_multiplicities(S, RA.B_BOOT, RA.ENTROPY_BOOT).astype(np.float64)
        cells = {}
        for label, C, ranks in (("B24000", C_full, RANKS_FULL), ("B2400", C_full[:B_SMALL], RANKS_SMALL)):
            cells[label] = run_cell(design, model, S, args.equiv_reps, C, ranks, (*EQUIV_ENTROPY, mi, S),
                                    sigma_units(vm, model))
        ev = cells["B24000"]["evaluable"]
        assert np.array_equal(ev, cells["B2400"]["evaluable"])
        rep = {}
        for name in RANKS_FULL:
            l24, l2 = cells["B24000"]["lb"][name], cells["B2400"]["lb"][name]
            fin = np.isfinite(l24) & np.isfinite(l2)
            thresholds = {"boundary(0)": 0.0}
            for ef in EFFECTS:
                thresholds[f"sup effect={ef},margin=0.03"] = 0.03 - ef
            for tr in NI_TRUE:
                thresholds[f"ni true={tr:+.2f},margin=0.03"] = -0.03 - tr
            rows_ = {}
            worst = 0.0
            for lab, thr in thresholds.items():
                d24 = ev & (l24 > thr)
                d2 = ev & (l2 > thr)
                b = int(np.sum(d24 & ~d2))
                c = int(np.sum(~d24 & d2))
                Rn = d24.size
                diff = (c - b) / Rn
                se = math.sqrt(max(b + c - (b - c) ** 2 / Rn, 0.0)) / Rn
                rows_[lab] = dict(rate_B24000=float(d24.mean()), rate_B2400=float(d2.mean()), discordant=b + c,
                                  discordance_rate=(b + c) / Rn, difference_B2400_minus_B24000=diff, paired_mc_se=se)
                worst = max(worst, abs(diff))
            rep[name] = dict(mean_abs_lb_difference=float(np.mean(np.abs(l24[fin] - l2[fin]))),
                             max_abs_lb_difference=float(np.max(np.abs(l24[fin] - l2[fin]))),
                             thresholds=rows_, max_abs_rate_difference=worst, studies=int(ev.shape[0]))
            print(f"{model} {name}: mean |LB24000-LB2400| {rep[name]['mean_abs_lb_difference']:.5f}; max |rate diff| "
                  f"over {len(thresholds)} thresholds x 6 strata pooled {worst:.4f}", flush=True)
        equivalence[model] = dict(S=S, per_procedure=rep, seconds=cells["B24000"]["seconds"] + cells["B2400"]["seconds"])

    print("== power grid (B = 2,400) ==", flush=True)
    sims = {}
    for mi, model in enumerate(MODELS_V):
        sims[model] = {}
        for S in grid_s:
            C = RA.seed_multiplicities(S, RA.B_BOOT, RA.ENTROPY_BOOT)[:B_SMALL].astype(np.float64)
            cell = run_cell(design, model, S, args.reps, C, RANKS_SMALL, (*POWER_ENTROPY, mi, S),
                            sigma_units(vm, model))
            ps = power_summary(cell)
            cal = calibration_summary(cell)
            sims[model][str(S)] = dict(power=ps, calibration_B2400=cal, seconds=cell["seconds"])
            key = f"effect=0.06,margin={MAIN_MARGIN}"
            print(f"{model} S={S:3d} " + " ".join(
                f"{p}: H1={ps[p]['coupling'][key]['p']:.3f} H2={ps[p]['stuck'][key]['p']:.3f} "
                f"FWER={cal[p]['familywise']['rate']:.4f}" for p in ("percentile_1_120", "percentile_1_240",
                                                                     "jackknife_t_1_120"))
                  + f" [{cell['seconds']} s]", flush=True)

    # self-checks on the simulation
    for model in MODELS_V:
        Smax = str(max(grid_s))
        for t, e in sims[model][Smax]["power"]["estimator"].items():
            se = e["sd_estimate"] / math.sqrt(args.reps)
            check(f"{model} centring {t} at S={Smax}", abs(e["mean_centred_estimate"]) <= 4 * se + 1e-12,
                  f"mean {e['mean_centred_estimate']:+.5f}, 4 MC SE {4 * se:.5f}")
        for S in grid_s:
            inc = sims[model][str(S)]["power"]["inconclusive_coverage_rate"]
            check(f"{model} coverage S={S}", max(inc.values()) == 0.0, json.dumps(inc))
    sha_end = {k: RA.sha256_file(p) for k, p in files.items()}
    check("code unchanged during the run", sha_end == sha_start, ", ".join(f"{k} {v[:12]}" for k, v in sha_end.items()))
    check("frozen pipeline modules not imported", not any(m in sys.modules for m in NOT_IMPORTED), ", ".join(NOT_IMPORTED))

    result = dict(
        metadata=dict(date_time=started_text, tool="Claude Code (Windows), protocol-writing subagent of the lead session",
                      model="claude-opus-5-5", operation_id="f07-rejection-recovery-b-mcc-20261117",
                      change_id=RA.CHANGE_ID, status="design-time planning on exploratory seeds 0-4; not a result",
                      protocol="MD/02_design/rr001/F07_RR001_PROTOCOL_CANDIDATE_V2_20261117.md",
                      run_started_at=started_text, command=command, code_sha256_at_start=sha_start,
                      code_sha256_at_end=sha_end, code_not_imported_or_read=[f"code/{m}.py" for m in NOT_IMPORTED],
                      python=platform.python_version(), numpy=np.__version__, scipy=__import__("scipy").__version__,
                      platform=platform.platform()),
        settings=dict(variance_models=list(MODELS_V), stress_quantiles=STRESS_Q, var_entropy=list(VAR_ENTROPY),
                      power_entropy=list(POWER_ENTROPY), equivalence_entropy=list(EQUIV_ENTROPY),
                      reps_per_cell=args.reps, equivalence_reps=args.equiv_reps, bootstrap_resamples=B_SMALL,
                      bootstrap_matrix="first 2,400 rows of rr001_analysis.seed_multiplicities(S, 24000, ENTROPY_BOOT)",
                      ranks=RANKS_SMALL, jackknife_t_level="1/120", seed_grid=grid_s, effects=list(EFFECTS),
                      margins=MARGINS, ni_true=list(NI_TRUE), fixed_family=list(PRIMARY),
                      coverage=dict(n_min_events=RA.N_MIN_EVENTS, n_min_seeds=RA.N_MIN_SEEDS, all_five_required=True)),
        positive_control=dict(passed=pc["passed"], checks=pc["checks"],
                              pooled_feature_minus_native=pc["pooled_feature_minus_native"],
                              detector_feature_minus_native=pc["detector_feature_minus_native"],
                              raw_coupling_auroc=pc["raw_coupling_auroc"]),
        inputs_sha256={os.path.relpath(p, paths.project).replace("\\", "/"): h for p, h in sorted(paths.read.items())},
        variance_model=dict(description=__doc__.split("Variance models")[1].split("Alternatives")[0].strip(),
                            per_stratum=vm),
        rank_quantile_equivalence=equivalence,
        simulation=sims,
        self_checks=checks,
        runtime_seconds=round(time.time() - t_start, 1))
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(result, fh, indent=1)
        fh.write("\n")
    print(f"wrote {args.out} ({result['runtime_seconds']} s)")


if __name__ == "__main__":
    main()
