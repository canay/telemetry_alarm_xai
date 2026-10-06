"""Independent recomputation of the ESA-ADB Mission1 bounded arm (minimum scope of FINAL.json).

Written by the independent recomputer (claude-fable-5-1) from FINAL.json and the data dictionary
in the recompute prompt only. No pipeline source code was read. Reads: label tables, grid.json,
meta.npz, stale.f32, stats.json, fits/*.npy, episodes/*.npz, attr/*.npz, eval/*.npz.
Writes: recomputed.json and recomputed_E1_event_rows.csv under RUN/recompute/code/.
"""
import json
import math
import sys
import time

import numpy as np
import pandas as pd
from scipy.stats import rankdata
from scipy.stats import t as student_t

ARM = "C:/ESA_ADB_RAW/work/arm"
META = "C:/ESA_ADB_RAW/work/meta"
RUN = "<controlled-workspace>"
OUT_DIR = RUN + "/recompute/code"

MODELS = ["lr", "dtree", "iforest", "hgb", "pca", "ae"]
MODEL_INDEX = {m: i for i, m in enumerate(MODELS)}
PRIMARY = ["lr", "iforest", "hgb", "pca", "ae"]
SEC = 1_000_000_000
STEP = 30 * SEC          # grid step
STRIDE = 5 * STEP        # window stride 150 s
WSPAN = 19 * STEP        # window span 570 s (t_k .. t_k + 570 s inclusive)
W = 20
CAP = 20000
DELTA = 0.06
NBOOT = 2000
STALE_S = 3600.0

TEST_START = int(pd.Timestamp("2007-01-01T00:00:00Z").value)
VAL_START = int(pd.Timestamp("2006-10-01T00:00:00Z").value)
DRIFT_START = int(pd.Timestamp("2012-07-01T00:00:00Z").value)

T0 = time.time()


def log(*a):
    print(f"[{time.time() - T0:7.1f}s]", *a, flush=True)


# ----------------------------------------------------------------------------- geometry
with open(ARM + "/grid.json") as f:
    GRID = json.load(f)
G0 = int(GRID["grid_start_ns"])
GEND = int(GRID["grid_end_ns"])
NW = int(GRID["n_windows"])
NGRID = int(GRID["n_grid"])
assert NW == (NGRID - W) // 5 + 1, (NW, NGRID)
assert G0 + (NGRID - 1) * STEP == GEND


def wtime(k):
    return G0 + int(k) * STRIDE


def seg_windows(S, E):
    """Inclusive window-index range overlapping closed segment [S, E] (ns). None if empty."""
    k_lo = -((-(S - WSPAN - G0)) // STRIDE)   # ceil((S - 570 s - G0) / 150 s)
    k_hi = (E - G0) // STRIDE                 # floor((E - G0) / 150 s)
    k_lo = max(k_lo, 0)
    k_hi = min(k_hi, NW - 1)
    if k_lo > k_hi:
        return None
    return (int(k_lo), int(k_hi))


def merge_ranges(rs):
    rs = sorted(r for r in rs if r is not None)
    out = []
    for lo, hi in rs:
        if out and lo <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out


def merge_intervals(iv):
    """Merge closed real intervals [a, b] (ints, ns)."""
    iv = sorted(iv)
    out = []
    for a, b in iv:
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def total_len(iv):
    return sum(b - a for a, b in iv)


def intersect_len(A, B):
    i = j = 0
    tot = 0
    while i < len(A) and j < len(B):
        a0, a1 = A[i]
        b0, b1 = B[j]
        lo = max(a0, b0)
        hi = min(a1, b1)
        if hi > lo:
            tot += hi - lo
        if a1 < b1:
            i += 1
        else:
            j += 1
    return tot


def range_count(cs, lo, hi):
    return int(cs[hi + 1] - cs[lo])


# ----------------------------------------------------------------------------- labels
labels = pd.read_csv(META + "/labels.csv")
types = pd.read_csv(META + "/anomaly_types.csv")
chans = pd.read_csv(META + "/channels.csv")
labels["S"] = pd.to_datetime(labels["StartTime"], utc=True).astype("int64")
labels["E"] = pd.to_datetime(labels["EndTime"], utc=True).astype("int64")
assert (labels["E"] >= labels["S"]).all()
cat_of = dict(zip(types["ID"], types["Category"]))
class_of = dict(zip(types["ID"], types["Class"]))
labels["Category"] = labels["ID"].map(cat_of)
assert labels["Category"].notna().all()
target_channels = list(chans.loc[chans["Target"] == "YES", "Channel"])
assert len(target_channels) == 58

# labeled-any mask over all windows (any category, any channel) and event mask (Anomaly / Rare Event)
labeled_w = np.zeros(NW, dtype=bool)
event_any_w = np.zeros(NW, dtype=bool)
for r in labels.itertuples(index=False):
    rg = seg_windows(int(r.S), int(r.E))
    if rg is None:
        continue
    labeled_w[rg[0]:rg[1] + 1] = True
    if r.Category in ("Anomaly", "Rare Event"):
        event_any_w[rg[0]:rg[1] + 1] = True
cs_labeled = np.concatenate([[0], np.cumsum(labeled_w, dtype=np.int64)])
cs_event_any = np.concatenate([[0], np.cumsum(event_any_w, dtype=np.int64)])

# events
ev_rows = labels[labels["Category"].isin(["Anomaly", "Rare Event"])]
events_all = {}
for eid, g in ev_rows.groupby("ID", sort=False):
    events_all[eid] = {
        "id": eid,
        "category": cat_of[eid],
        "class": class_of[eid],
        "first_start": int(g["S"].min()),
        "last_end": int(g["E"].max()),
        "rows": [(int(s), int(e), c) for s, e, c in zip(g["S"], g["E"], g["Channel"])],
    }
test_events = {k: v for k, v in events_all.items() if v["first_start"] >= TEST_START}
# no event spans a split boundary: every row of a test event starts in the test period
for v in test_events.values():
    assert all(s >= TEST_START for s, e, c in v["rows"]), v["id"]
for v in events_all.values():
    if v["first_start"] < TEST_START:
        assert v["last_end"] < TEST_START, v["id"]
gap_test_rows = int(((labels["Category"] == "Communication Gap") & (labels["S"] >= TEST_START)).sum())
test_label_rows = int((labels["S"] >= TEST_START).sum())
for v in test_events.values():
    v["subperiod"] = "drift" if v["first_start"] >= DRIFT_START else "pre_drift"
    v["ranges"] = merge_ranges([seg_windows(s, e) for s, e, c in v["rows"]])

# overlapping pairs of test events in time
tev_sorted = sorted(test_events.values(), key=lambda v: v["first_start"])
n_overlap_pairs = 0
for i in range(len(tev_sorted)):
    for j in range(i + 1, len(tev_sorted)):
        a, b = tev_sorted[i], tev_sorted[j]
        if a["first_start"] <= b["last_end"] and b["first_start"] <= a["last_end"]:
            n_overlap_pairs += 1

# event-segment union over the test period (any channel, all test events) for VOR Nt / FPt
event_iv = merge_intervals([(max(s, TEST_START), min(e, GEND)) for v in test_events.values() for s, e, c in v["rows"] if min(e, GEND) >= max(s, TEST_START)])
anomaly_iv = merge_intervals([(max(s, TEST_START), min(e, GEND)) for v in test_events.values() if v["category"] == "Anomaly" for s, e, c in v["rows"] if min(e, GEND) >= max(s, TEST_START)])

log("labels parsed: test events", len(test_events), "categories", pd.Series([v["category"] for v in test_events.values()]).value_counts().to_dict())

RESULT = {
    "geometry": {"grid_start_ns": G0, "grid_end_ns": GEND, "n_windows": NW, "n_grid": NGRID,
                 "test_start_ns": TEST_START, "drift_start_ns": DRIFT_START},
    "labels": {
        "test_events_total": len(test_events),
        "test_events_by_category": pd.Series([v["category"] for v in test_events.values()]).value_counts().to_dict(),
        "test_label_rows": test_label_rows,
        "test_gap_label_rows": gap_test_rows,
        "overlapping_test_event_pairs": n_overlap_pairs,
        "events_by_subperiod": pd.Series([v["subperiod"] for v in test_events.values()]).value_counts().to_dict(),
        "event_time_union_test_s": total_len(event_iv) / SEC,
        "anomaly_time_union_test_s": total_len(anomaly_iv) / SEC,
    },
    "sets": {},
}
E1_ROWS = []


# ----------------------------------------------------------------------------- helpers
def normalize_rows(M):
    """Normalize each row to sum one; total <= 1e-12 -> uniform (degenerate). NaN rows stay NaN."""
    M = np.asarray(M, dtype=np.float64)
    s = M.sum(axis=1)
    out = np.empty_like(M)
    nanrow = np.isnan(s)
    deg = (~nanrow) & (s <= 1e-12)
    ok = (~nanrow) & (~deg)
    out[ok] = M[ok] / s[ok][:, None]
    out[deg] = 1.0 / M.shape[1]
    out[nanrow] = np.nan
    return out, deg


def mean_mass(reps):
    """Per-replicate normalization, mean over replicates, renormalization."""
    acc = None
    degs = []
    for R in reps:
        n, d = normalize_rows(R)
        degs.append(d)
        acc = n if acc is None else acc + n
    acc = acc / len(reps)
    out, d2 = normalize_rows(acc)
    return out, np.any(degs, axis=0), d2


def auroc_mass(mass, affected_bool):
    C = mass.shape[0]
    m = int(affected_bool.sum())
    if m == 0 or m == C:
        return float("nan")
    r = rankdata(mass, method="average")
    U = r[affected_bool].sum() - m * (m + 1) / 2.0
    return float(U / (m * (C - m)))


def ranking_metrics(mass, affected_bool):
    C = mass.shape[0]
    m = int(affected_bool.sum())
    order = np.argsort(-mass, kind="stable")  # descending, ties by index
    ranks = np.empty(C, dtype=np.int64)
    ranks[order] = np.arange(1, C + 1)
    top = order[:3]
    hit1 = int(affected_bool[order[0]])
    hit3 = int(affected_bool[top].any())
    best = int(ranks[affected_bool].min()) if m > 0 else 0
    rprec = float(affected_bool[order[:m]].mean()) if m > 0 else float("nan")
    return hit1, hit3, best, rprec, int(order[0])


def boot_lb(v, seed, q=0.05, nb=NBOOT):
    v = np.asarray(v, dtype=np.float64)
    n = len(v)
    idx = np.random.default_rng(seed).integers(0, n, size=(nb, n))
    means = v[idx].mean(axis=1)
    return float(np.quantile(means, q)), means


def entropy_norm(M):
    C = M.shape[1]
    P = np.where(M > 0, M, 1.0)
    H = -(np.where(M > 0, M * np.log(P), 0.0)).sum(axis=1)
    return H / math.log(C)


def concentration(M, channels):
    """n, mean normalized entropy, dominant channel, dominant share, top3 share."""
    n = M.shape[0]
    if n == 0:
        return {"n": 0, "mean_entropy": float("nan"), "dominant_channel": None, "dominant_share": float("nan"), "top3_share": float("nan")}
    ent = float(entropy_norm(M).mean())
    top = np.argmax(M, axis=1)
    counts = np.bincount(top, minlength=M.shape[1])
    dom = int(np.argmax(counts))
    srt = np.sort(counts)[::-1]
    return {"n": int(n), "mean_entropy": ent, "dominant_channel": channels[dom],
            "dominant_share": float(counts[dom] / n), "top3_share": float(srt[:3].sum() / n)}


def ap_score(y, s):
    """Average precision with tie-grouped thresholds (sum over distinct thresholds of dR * P)."""
    order = np.argsort(-s, kind="stable")
    s2 = s[order]
    y2 = y[order].astype(np.float64)
    tp = np.cumsum(y2)
    npos = tp[-1]
    n = len(s2)
    # last index of each distinct threshold
    last = np.flatnonzero(np.diff(s2) != 0)
    last = np.concatenate([last, [n - 1]])
    tp_t = tp[last]
    fp_t = (last + 1) - tp_t
    prec = tp_t / (tp_t + fp_t)
    rec = tp_t / npos
    rec_prev = np.concatenate([[0.0], rec[:-1]])
    return float(((rec - rec_prev) * prec).sum())


def auroc_scores(y, s):
    r = rankdata(s, method="average")
    npos = int(y.sum())
    nneg = len(y) - npos
    U = r[y].sum() - npos * (npos + 1) / 2.0
    return float(U / (npos * nneg))


# ----------------------------------------------------------------------------- per set
for S in ["primary", "light"]:
    log("=== set", S)
    with open(f"{ARM}/{S}/stats.json") as f:
        stats = json.load(f)
    channels = list(stats["channels"])
    C = len(channels)
    ch_index = {c: i for i, c in enumerate(channels)}
    if S == "primary":
        assert channels == target_channels
    meta = np.load(f"{ARM}/{S}/meta.npz")
    valid = meta["valid"]
    period = meta["period"]
    val_idx = meta["val_idx"]
    test_idx = meta["test_idx"]
    nominal_val = meta["nominal_val"]
    stale = np.fromfile(f"{ARM}/{S}/stale.f32", dtype="<f4")
    assert stale.shape[0] == NW
    # geometry checks of the period rule
    k_first_test = -((-(TEST_START - G0)) // STRIDE)
    assert test_idx[0] == k_first_test and wtime(test_idx[0]) == TEST_START
    assert wtime(val_idx[0]) == VAL_START
    assert (period[test_idx] == 2).all() and valid[test_idx].all()
    assert (period[val_idx] == 1).all() and valid[val_idx].all()
    n_test_valid = len(test_idx)
    assert n_test_valid == int(((period == 2) & valid).sum())
    test_valid_w = np.zeros(NW, dtype=bool)
    test_valid_w[test_idx] = True
    cs_test_valid = np.concatenate([[0], np.cumsum(test_valid_w, dtype=np.int64)])
    pos_of_window = np.full(NW, -1, dtype=np.int64)
    pos_of_window[test_idx] = np.arange(n_test_valid)
    drift_first_k = -((-(DRIFT_START - G0)) // STRIDE)
    test_drift_mask = test_idx >= drift_first_k          # window in drift sub-period by start time
    stale_test = stale[test_idx] > STALE_S

    # ---- events and affected sets in this set
    evs = {}
    for eid, v in test_events.items():
        aff = sorted({c for s, e, c in v["rows"] if c in ch_index})
        m = len(aff)
        n_e = sum(range_count(cs_test_valid, lo, hi) for lo, hi in v["ranges"])
        evs[eid] = dict(v, affected=aff, m=m, n_e=n_e, aff_bool=np.array([c in set(aff) for c in channels]))
    scoreable = {k: v for k, v in evs.items() if v["m"] >= 1}
    scoreable_ids_sorted = sorted(scoreable)  # ID string order
    scoreable_event_w = np.zeros(NW, dtype=bool)
    for v in scoreable.values():
        for lo, hi in v["ranges"]:
            scoreable_event_w[lo:hi + 1] = True
    cs_scoreable = np.concatenate([[0], np.cumsum(scoreable_event_w, dtype=np.int64)])
    m_counts = {
        "scoreable_events": len(scoreable),
        "events_with_m_equal_C": int(sum(v["m"] == C for v in scoreable.values())),
        "events_with_0_lt_m_lt_C": int(sum(0 < v["m"] < C for v in scoreable.values())),
        "events_with_m_zero": int(sum(v["m"] == 0 for v in evs.values())),
        "events_without_valid_window": int(sum(v["n_e"] == 0 for v in scoreable.values())),
        "scoreable_by_category": pd.Series([v["category"] for v in scoreable.values()]).value_counts().to_dict(),
        "scoreable_by_subperiod": pd.Series([v["subperiod"] for v in scoreable.values()]).value_counts().to_dict(),
        "m_per_event": {k: int(v["m"]) for k, v in sorted(evs.items())},
        "ids_0_lt_m_lt_C": [k for k in scoreable_ids_sorted if 0 < scoreable[k]["m"] < C],
        "ids_m_equal_C": [k for k in scoreable_ids_sorted if scoreable[k]["m"] == C],
        "m_median_scoreable": float(np.median([v["m"] for v in scoreable.values()])),
    }
    # nominal (unlabeled) valid test windows
    unlabeled_test = ~labeled_w[test_idx]
    n_unlabeled_test = int(unlabeled_test.sum())
    # stale share per subperiod
    set_res = {
        "channels": C,
        "n_test_valid": n_test_valid,
        "n_val_valid": int(len(val_idx)),
        "n_nominal_val": int(nominal_val[val_idx].sum()),
        "n_valid": int(valid.sum()),
        "n_boundary": int((period == 3).sum()),
        "n_unlabeled_valid_test_windows": n_unlabeled_test,
        "stale_valid_test_window_share": {
            "pre_drift": float(stale_test[~test_drift_mask].mean()),
            "drift": float(stale_test[test_drift_mask].mean()),
        },
        "valid_test_windows_by_subperiod": {"pre_drift": int((~test_drift_mask).sum()), "drift": int(test_drift_mask.sum())},
        "labels": m_counts,
        "models": {},
    }
    log(S, "events:", {k: v for k, v in m_counts.items() if k not in ("m_per_event", "ids_0_lt_m_lt_C")})

    # window labels for window AUROC / AP: positives = valid test windows overlapping a scoreable event
    y_win = scoreable_event_w[test_idx]

    # ---- per model
    for model in MODELS:
        log(S, model, "start")
        mi = MODEL_INDEX[model]
        R = {}
        # threshold and flags from the replicate scores
        vals = [np.load(f"{ARM}/{S}/fits/{model}_r{r}.val.npy") for r in range(3)]
        tests = [np.load(f"{ARM}/{S}/fits/{model}_r{r}.test.npy") for r in range(3)]
        assert all(v.shape == (len(val_idx),) for v in vals) and all(t.shape == (n_test_valid,) for t in tests)
        mean_val = (vals[0] + vals[1] + vals[2]) / 3.0
        mean_test = (tests[0] + tests[1] + tests[2]) / 3.0
        assert np.isfinite(mean_test).all() and np.isfinite(mean_val).all()
        del vals, tests
        nom_ref = mean_val[nominal_val[val_idx]]
        threshold = float(np.quantile(nom_ref, 0.99))
        flags = mean_test > threshold
        ep = np.load(f"{ARM}/{S}/episodes/{model}.npz")
        p_thr = float(ep["threshold"][0])
        p_flags = ep["flags"]
        p_mean_test = ep["mean_test"]
        p_mean_val = ep["mean_val"]
        p_nom_ref = ep["nominal_val_ref"]
        R["threshold"] = threshold
        R["threshold_pipeline_npz"] = p_thr
        R["threshold_abs_diff_npz"] = abs(threshold - p_thr)
        R["mean_test_max_abs_diff_npz"] = float(np.max(np.abs(mean_test - p_mean_test)))
        R["mean_val_max_abs_diff_npz"] = float(np.max(np.abs(mean_val - p_mean_val)))
        R["nominal_val_ref_equal_npz"] = bool(p_nom_ref.shape == nom_ref.shape and np.array_equal(p_nom_ref, nom_ref))
        R["flags_equal_npz"] = bool(np.array_equal(flags, p_flags))
        R["flags_n_diff_npz"] = int((flags != p_flags).sum())
        R["flags_recomputed_with_npz_threshold_equal"] = bool(np.array_equal(p_mean_test > p_thr, p_flags))
        # from here on use the pipeline's flags/mean_test only if they equal mine; else use mine and record
        use_flags = flags
        use_mean = mean_test
        R["n_flagged"] = int(use_flags.sum())
        R["flag_rate"] = float(use_flags.mean())
        R["nominal_flag_rate"] = float(use_flags[unlabeled_test].mean())
        R["flag_rate_by_subperiod"] = {"pre_drift": float(use_flags[~test_drift_mask].mean()), "drift": float(use_flags[test_drift_mask].mean())}
        R["stale_flagged_window_share"] = float(stale_test[use_flags].mean())
        flag_w = np.zeros(NW, dtype=bool)
        flag_w[test_idx] = use_flags
        cs_flag = np.concatenate([[0], np.cumsum(flag_w, dtype=np.int64)])
        mean_w = np.full(NW, -np.inf)
        mean_w[test_idx] = use_mean

        # ---- episodes: maximal runs of flagged windows with consecutive window indices
        pos = np.flatnonzero(use_flags)
        wpos = test_idx[pos]
        brk = np.flatnonzero(np.diff(wpos) != 1) + 1
        starts = pos[np.concatenate([[0], brk])]
        ends = pos[np.concatenate([brk - 1, [len(pos) - 1]])]
        n_ep = len(starts)
        peaks = np.empty(n_ep, dtype=np.int64)
        for i in range(n_ep):
            seg = use_mean[starts[i]:ends[i] + 1]
            peaks[i] = starts[i] + int(np.argmax(seg))
        peak_windows_ep = test_idx[peaks]
        R["episodes"] = int(n_ep)
        R["episodes_equal_npz"] = bool(len(ep["ep_start"]) == n_ep and np.array_equal(ep["ep_start"], starts) and np.array_equal(ep["ep_end"], ends))
        R["episode_peaks_equal_npz"] = bool(len(ep["ep_peak"]) == n_ep and np.array_equal(ep["ep_peak"], peaks) and np.array_equal(ep["ep_peak_window"], peak_windows_ep))
        R["flag_pos_equal_npz"] = bool(np.array_equal(ep["flag_pos"], pos))
        ws = test_idx[starts]
        we = test_idx[ends]
        lab_cnt = cs_labeled[we + 1] - cs_labeled[ws]
        sco_cnt = cs_scoreable[we + 1] - cs_scoreable[ws]
        anyev_cnt = cs_event_any[we + 1] - cs_event_any[ws]
        is_fa = lab_cnt == 0
        is_ta = sco_cnt > 0
        is_ta_anyevent = anyev_cnt > 0
        is_other = (~is_fa) & (~is_ta)
        R["fa_episodes"] = int(is_fa.sum())
        R["ta_episodes"] = int(is_ta.sum())
        R["ta_episodes_any_event_def"] = int(is_ta_anyevent.sum())
        R["other_labeled_episodes"] = int(is_other.sum())
        ep_drift = ws >= drift_first_k
        R["episodes_by_subperiod"] = {"pre_drift": int((~ep_drift).sum()), "drift": int(ep_drift.sum())}
        R["fa_episodes_by_subperiod"] = {"pre_drift": int((is_fa & ~ep_drift).sum()), "drift": int((is_fa & ep_drift).sum())}
        stale_peak_ep = stale[peak_windows_ep] > STALE_S
        R["stale_episode_share"] = float(stale_peak_ep.mean()) if n_ep else float("nan")
        R["stale_fa_episode_share"] = float(stale_peak_ep[is_fa].mean()) if is_fa.any() else float("nan")
        R["peak_staleness_equal_npz"] = bool(np.allclose(ep["peak_staleness_s"], stale[peak_windows_ep].astype(np.float64), rtol=0, atol=1e-3))

        # ---- detection per event; episodes overlapping >1 scoreable event
        ep_event_count = np.zeros(n_ep, dtype=np.int64)
        det = {}
        n_e_map = {}
        peak_of_event = {}
        for eid in scoreable_ids_sorted:
            v = scoreable[eid]
            nflag = sum(range_count(cs_flag, lo, hi) for lo, hi in v["ranges"])
            det[eid] = nflag > 0
            mark = np.zeros(n_ep, dtype=bool)
            best_val = -np.inf
            best_k = -1
            for lo, hi in v["ranges"]:
                i0 = int(np.searchsorted(we, lo, side="left"))
                i1 = int(np.searchsorted(ws, hi, side="right")) - 1
                if i1 >= i0:
                    mark[i0:i1 + 1] = True
                seg = mean_w[lo:hi + 1]
                j = int(np.argmax(seg))
                if seg[j] > best_val:
                    best_val = seg[j]
                    best_k = lo + j
            ep_event_count += mark
            assert (mark.sum() > 0) == det[eid], eid
            peak_of_event[eid] = int(best_k) if det[eid] else -1
        R["multi_event_episodes"] = int((ep_event_count > 1).sum())
        R["ta_episodes_via_event_marks"] = int((ep_event_count > 0).sum())
        detected_ids = [e for e in scoreable_ids_sorted if det[e]]
        R["detected_events"] = len(detected_ids)
        R["detected_event_ids"] = detected_ids
        R["scoreable_events"] = len(scoreable)
        R["event_recall"] = len(detected_ids) / len(scoreable)
        R["detected_by_subperiod"] = {sp: int(sum(1 for e in detected_ids if scoreable[e]["subperiod"] == sp)) for sp in ("pre_drift", "drift")}
        R["detected_by_category"] = {c: int(sum(1 for e in detected_ids if scoreable[e]["category"] == c)) for c in ("Anomaly", "Rare Event")}
        p = R["nominal_flag_rate"]
        R["chance_event_recall"] = float(np.mean([1.0 - (1.0 - p) ** scoreable[e]["n_e"] for e in scoreable_ids_sorted]))
        stale_det_peaks = [stale[peak_of_event[e]] > STALE_S for e in detected_ids]
        R["stale_detected_peak_share"] = float(np.mean(stale_det_peaks)) if detected_ids else float("nan")

        # window AUROC / AP (optional, E4)
        R["window_auroc"] = auroc_scores(y_win, use_mean)
        R["window_ap"] = ap_score(y_win, use_mean)

        # ---- VOR corrected event-wise quantities (time domain)
        alarm_iv = merge_intervals([(wtime(a), wtime(b) + WSPAN) for a, b in zip(ws, we)])
        alarm_len = total_len(alarm_iv)
        FPt = (alarm_len - intersect_len(alarm_iv, event_iv)) / SEC
        test_iv = [(TEST_START, GEND)]
        Nt = (total_len(test_iv) - intersect_len(test_iv, event_iv)) / SEC
        test_iv2 = [(TEST_START, wtime(NW - 1) + WSPAN)]
        Nt_lastwindow = (total_len(test_iv2) - intersect_len(test_iv2, event_iv)) / SEC
        vor = {}
        for setting in ("all", "anomalies"):
            if setting == "all":
                inc = scoreable_ids_sorted
            else:
                inc = [e for e in scoreable_ids_sorted if scoreable[e]["category"] == "Anomaly"]
            TPe = sum(1 for e in inc if det[e])
            FNe = len(inc) - TPe
            FPe = int(is_fa.sum())
            Pre = (TPe / (TPe + FPe)) * (1.0 - FPt / Nt) if TPe + FPe > 0 else float("nan")
            Rece = TPe / (TPe + FNe) if TPe + FNe > 0 else float("nan")
            F05 = 1.25 * Pre * Rece / (0.25 * Pre + Rece) if (0.25 * Pre + Rece) > 0 else float("nan")
            vor[setting] = {"TPe": TPe, "FNe": FNe, "FPe": FPe, "FPt_s": FPt, "Nt_s": Nt, "Pre": Pre, "Rece": Rece, "F0.5e": F05}
        vor["Nt_s_if_test_period_ends_at_last_window_end"] = Nt_lastwindow
        vor["alarm_union_s"] = alarm_len / SEC
        R["vor"] = vor

        # ---- E1 / H-E1 from eval/event_masses
        ev = np.load(f"{ARM}/{S}/eval/event_masses_{model}.npz")
        ev_ids = [str(x) for x in ev["event_ids"]]
        R["eval_event_ids_equal_detected_sorted"] = (ev_ids == detected_ids)
        R["eval_event_ids_set_equal_detected"] = (set(ev_ids) == set(detected_ids))
        ev_peak = ev["peak_windows"]
        my_peaks = np.array([peak_of_event.get(e, -1) for e in ev_ids])
        R["eval_peak_windows_equal_argmax"] = bool(np.array_equal(ev_peak, my_peaks))
        R["eval_peak_windows_n_diff"] = int((ev_peak != my_peaks).sum())
        R["eval_peak_windows_flagged"] = bool(flag_w[ev_peak].all())
        mn, deg_n, _ = mean_mass([ev["native_replicates"][r] for r in range(3)])
        mo, deg_o, _ = mean_mass([ev["occlusion_replicates"][r] for r in range(3)])
        R["mass_native_max_abs_diff_from_replicates"] = float(np.nanmax(np.abs(mn - ev["mass_native"])))
        R["mass_occlusion_max_abs_diff_from_replicates"] = float(np.nanmax(np.abs(mo - ev["mass_occlusion"])))
        R["mass_rows_sum_one_max_dev"] = float(max(np.max(np.abs(ev[k].sum(axis=1) - 1)) for k in ("mass_native", "mass_occlusion", "mass_raw", "mass_feature")))
        # cross-check: event peak masses equal the episode peak masses when the event peak is an episode peak
        ep_peak_map = {int(w): i for i, w in enumerate(peak_windows_ep)}
        n_cross = 0
        max_cross_raw = 0.0
        max_cross_feat = 0.0
        p_peak_raw = ep["peak_raw"]
        p_peak_feature = ep["peak_feature"]
        for j, w in enumerate(ev_peak):
            i = ep_peak_map.get(int(w))
            if i is not None:
                n_cross += 1
                max_cross_raw = max(max_cross_raw, float(np.max(np.abs(p_peak_raw[i] - ev["mass_raw"][j]))))
                max_cross_feat = max(max_cross_feat, float(np.max(np.abs(p_peak_feature[i] - ev["mass_feature"][j]))))
        R["event_peak_is_episode_peak_n"] = n_cross
        R["event_vs_episode_peak_raw_max_abs_diff"] = max_cross_raw
        R["event_vs_episode_peak_feature_max_abs_diff"] = max_cross_feat
        sources = {"native": ev["mass_native"], "occlusion": ev["mass_occlusion"], "raw": ev["mass_raw"], "feature": ev["mass_feature"]}
        per_event = {}
        for j, eid in enumerate(ev_ids):
            v = scoreable[eid]
            row = {"m": v["m"], "C": C, "category": v["category"], "class": v["class"], "subperiod": v["subperiod"],
                   "peak_window": int(ev_peak[j]), "peak_stale": bool(stale[int(ev_peak[j])] > STALE_S)}
            for src, M in sources.items():
                a = auroc_mass(M[j], v["aff_bool"])
                h1, h3, br, rp, topc = ranking_metrics(M[j], v["aff_bool"])
                row[src] = {"auroc": a, "hit1": h1, "hit3": h3, "best_rank": br, "r_precision": rp, "top_channel": channels[topc]}
                E1_ROWS.append({"set": S, "model": model, "event": eid, "category": v["category"], "class": v["class"], "subperiod": v["subperiod"],
                                "m": v["m"], "C": C, "source": src, "auroc": a, "hit1": h1, "hit3": h3, "best_rank": br, "r_precision": rp,
                                "peak_window": int(ev_peak[j]), "peak_stale": row["peak_stale"], "top_channel": channels[topc]})
            per_event[eid] = row
        R["E1_per_event"] = per_event
        # per-detector means (stratum all, anomalies_only, pre_drift, drift)
        strata = {"all": ev_ids, "anomalies_only": [e for e in ev_ids if scoreable[e]["category"] == "Anomaly"],
                  "pre_drift": [e for e in ev_ids if scoreable[e]["subperiod"] == "pre_drift"], "drift": [e for e in ev_ids if scoreable[e]["subperiod"] == "drift"]}
        E1s = {}
        for st, ids in strata.items():
            ids_au = [e for e in ids if 0 < scoreable[e]["m"] < C]
            d = {"n": len(ids), "n_auroc": len(ids_au)}
            for src in sources:
                d[src] = {
                    "auroc": float(np.mean([per_event[e][src]["auroc"] for e in ids_au])) if ids_au else float("nan"),
                    "hit1": float(np.mean([per_event[e][src]["hit1"] for e in ids])) if ids else float("nan"),
                    "hit3": float(np.mean([per_event[e][src]["hit3"] for e in ids])) if ids else float("nan"),
                    "best_rank": float(np.mean([per_event[e][src]["best_rank"] for e in ids])) if ids else float("nan"),
                    "r_precision": float(np.mean([per_event[e][src]["r_precision"] for e in ids])) if ids else float("nan"),
                }
            d["stale_peak_share"] = float(np.mean([per_event[e]["peak_stale"] for e in ids])) if ids else float("nan")
            E1s[st] = d
        R["E1_summary"] = E1s

        # ---- H-E1 (per detector; decision assembled later)
        ids_au = sorted(e for e in ev_ids if 0 < scoreable[e]["m"] < C)  # ordered by ID string
        n = len(ids_au)
        H = {"n_events": n, "model_index": mi}
        if n > 0:
            v_nat = np.array([per_event[e]["native"]["auroc"] for e in ids_au])
            v_feat = np.array([per_event[e]["feature"]["auroc"] for e in ids_au])
            d = v_feat - v_nat
            H["native_mean_auroc"] = float(v_nat.mean())
            H["feature_mean_auroc"] = float(v_feat.mean())
            H["assay_seed"] = 20260926 + 100 + mi
            H["assay_lower_bound"], _ = boot_lb(v_nat, H["assay_seed"])
            H["assay_passes"] = bool(n >= 30 and H["assay_lower_bound"] > 0.5)
            H["status"] = "EVALUABLE" if (n >= 30 and H["assay_passes"]) else ("NOT_EVALUABLE_N" if n < 30 else "NOT_INFORMATIVE")
            H["mean_difference"] = float(d.mean())
            H["bootstrap_seed"] = 20260926 + mi
            lb, means = boot_lb(d, H["bootstrap_seed"])
            H["lower_bound_one_sided_95"] = lb
            H["two_sided_95"] = [float(np.quantile(means, 0.025)), float(np.quantile(means, 0.975))]
            H["passes"] = bool(lb > -DELTA)
            H["distance_to_margin"] = lb + DELTA
            sd = float(d.std(ddof=1)) if n > 1 else float("nan")
            H["t_lower_bound_one_sided_95"] = float(d.mean() - student_t.ppf(0.95, n - 1) * sd / math.sqrt(n)) if n > 1 else float("nan")
            H["t_passes"] = bool(H["t_lower_bound_one_sided_95"] > -DELTA) if n > 1 else None
            H["feature_seed"] = 20260926 + 300 + mi
            H["feature_lower_bound_vs_chance"], _ = boot_lb(v_feat, H["feature_seed"])
            # class-cluster bootstrap
            cls = np.array([scoreable[e]["class"] for e in ids_au])
            K_labels = sorted(set(cls))
            K = len(K_labels)
            csum = np.array([d[cls == c].sum() for c in K_labels])
            ccnt = np.array([(cls == c).sum() for c in K_labels], dtype=np.float64)
            H["class_cluster_seed"] = 20260926 + 200 + mi
            H["class_clusters"] = K
            cidx = np.random.default_rng(H["class_cluster_seed"]).integers(0, K, size=(NBOOT, K))
            cmeans = csum[cidx].sum(axis=1) / ccnt[cidx].sum(axis=1)
            H["class_cluster_lower_bound"] = float(np.quantile(cmeans, 0.05))
        R["H_E1"] = H
        del ev

        # ---- E2: peak-mass concentration over false-alarm and true-alarm episodes
        capped_expected = n_ep > CAP
        sub_expected = np.sort(np.random.default_rng(20260926 + mi).choice(n_ep, CAP, replace=False)) if capped_expected else np.arange(n_ep)
        E2 = {"capped_expected": bool(capped_expected)}
        acc_nat = np.zeros((n_ep, C))
        acc_occ = np.zeros((n_ep, C))
        deg_nat_any = np.zeros(n_ep, dtype=bool)
        deg_occ_any = np.zeros(n_ep, dtype=bool)
        nat_nanrows = None
        occ_nanrows = None
        sub_ok = True
        cap_flags = []
        for r in range(3):
            a = np.load(f"{ARM}/{S}/attr/episode_{model}_r{r}.npz")
            sub = a["subsample"]
            cap_flags.append(bool(a["capped"][0]))
            sub_ok &= bool(np.array_equal(sub, sub_expected))
            if r == 0:
                E2["query_windows_equal_episode_peaks"] = bool(np.array_equal(a["query_windows"], peak_windows_ep))
                E2["native_rows_len"] = int(len(a["native_rows"]))
            nat = a["native"]
            occ = a["occlusion"]
            assert nat.shape == (n_ep, C) and occ.shape == (n_ep, C)
            nn = np.isnan(nat).any(axis=1)
            on = np.isnan(occ).any(axis=1)
            nat_nanrows = nn if nat_nanrows is None else (nat_nanrows | nn)
            occ_nanrows = on if occ_nanrows is None else (occ_nanrows | on)
            assert (occ[~on] >= 0).all()
            nrm, dg = normalize_rows(nat)
            acc_nat += np.where(np.isnan(nrm), 0.0, nrm)
            deg_nat_any |= dg
            nrm, dg = normalize_rows(occ)
            acc_occ += np.where(np.isnan(nrm), 0.0, nrm)
            deg_occ_any |= dg
            del a, nat, occ, nrm
        E2["subsample_equals_expected"] = bool(sub_ok)
        E2["capped_flags"] = cap_flags
        mass_nat, _ = normalize_rows(acc_nat / 3.0)
        mass_occ, _ = normalize_rows(acc_occ / 3.0)
        mass_nat[nat_nanrows] = np.nan
        mass_occ[occ_nanrows] = np.nan
        del acc_nat, acc_occ
        avail_nat = ~nat_nanrows
        avail_occ = ~occ_nanrows
        sub_mask = np.zeros(n_ep, dtype=bool)
        sub_mask[sub_expected] = True
        E2["native_available_rows"] = int(avail_nat.sum())
        E2["occlusion_available_rows"] = int(avail_occ.sum())
        E2["occlusion_available_equals_subsample"] = bool(np.array_equal(avail_occ, sub_mask))
        native_capped = model in ("dtree", "hgb", "iforest") and capped_expected
        E2["native_available_equals_expected"] = bool(np.array_equal(avail_nat, sub_mask if native_capped else np.ones(n_ep, dtype=bool)))
        E2["native_degenerate_rows"] = int(deg_nat_any[avail_nat].sum())
        E2["occlusion_degenerate_rows"] = int(deg_occ_any[avail_occ].sum())
        E2["peak_raw_degenerate_rows_npz"] = int(ep["peak_raw_deg"].sum())
        E2["peak_feature_degenerate_rows_npz"] = int(ep["peak_feature_deg"].sum())
        E2["peak_raw_rows_sum_one_max_dev"] = float(np.max(np.abs(p_peak_raw.sum(axis=1) - 1)))
        E2["peak_feature_rows_sum_one_max_dev"] = float(np.max(np.abs(p_peak_feature.sum(axis=1) - 1)))
        srcs = {
            "native": (mass_nat, avail_nat, native_capped),
            "occlusion": (mass_occ, avail_occ, capped_expected),
            "raw": (p_peak_raw, np.ones(n_ep, dtype=bool), False),
            "feature": (p_peak_feature, np.ones(n_ep, dtype=bool), False),
        }
        E2["sources"] = {}
        for src, (M, avail, cap) in srcs.items():
            d = {"capped_subsample": bool(cap)}
            for variant, sel in (("false_alarm", is_fa), ("true_alarm", is_ta), ("true_alarm_any_event_def", is_ta_anyevent)):
                rows = sel & avail
                d[variant] = concentration(M[rows], channels)
            E2["sources"][src] = d
        R["E2"] = E2
        # per-episode export for the episode_rows.csv / E4_year_context.csv checks (extra_checks.py)
        def top_or_minus1(M, avail):
            t = np.full(M.shape[0], -1, dtype=np.int16)
            t[avail] = np.argmax(M[avail], axis=1).astype(np.int16)
            return t
        ep_years = pd.to_datetime(np.array([wtime(k) for k in ws], dtype=np.int64), unit="ns", utc=True).year.values.astype(np.int16)
        np.savez_compressed(OUT_DIR + f"/episodes_{S}_{model}.npz", start_window=ws.astype(np.int64), end_window=we.astype(np.int64),
                            peak_window=peak_windows_ep.astype(np.int64), fa=is_fa, ta=is_ta, other=is_other, n_events=ep_event_count.astype(np.int32),
                            year=ep_years, drift=ep_drift, peak_stale=stale_peak_ep,
                            top_native=top_or_minus1(mass_nat, avail_nat), top_occlusion=top_or_minus1(mass_occ, avail_occ),
                            top_raw=top_or_minus1(p_peak_raw, np.ones(n_ep, dtype=bool)), top_feature=top_or_minus1(p_peak_feature, np.ones(n_ep, dtype=bool)))
        del mass_nat, mass_occ, ep, p_peak_raw, p_peak_feature, mean_w, flag_w, cs_flag
        set_res["models"][model] = R
        log(S, model, "done: episodes", n_ep, "detected", len(detected_ids), "fa", int(is_fa.sum()), "ta", int(is_ta.sum()))

    # ---- H-E1 decision across primary detectors
    k = sum(1 for m in PRIMARY if set_res["models"][m]["H_E1"].get("status") == "EVALUABLE")
    passes = sum(1 for m in PRIMARY if set_res["models"][m]["H_E1"].get("status") == "EVALUABLE" and set_res["models"][m]["H_E1"]["passes"])
    t_passes = sum(1 for m in PRIMARY if set_res["models"][m]["H_E1"].get("status") == "EVALUABLE" and set_res["models"][m]["H_E1"]["t_passes"])
    req = math.ceil(0.8 * k) if k else None
    verdict = "NOT_EVALUABLE" if k < 3 else ("SUPPORTED" if passes >= req else "NOT_SUPPORTED")
    t_verdict = "NOT_EVALUABLE" if k < 3 else ("SUPPORTED" if t_passes >= req else "NOT_SUPPORTED")
    set_res["H_E1_decision"] = {"evaluable_detectors": k, "passes": passes, "required_passes": req, "verdict": verdict,
                                "student_t_passes": t_passes, "student_t_verdict": t_verdict, "student_t_agrees": t_verdict == verdict}
    RESULT["sets"][S] = set_res
    del meta, valid, period, stale

RESULT["elapsed_s"] = time.time() - T0
with open(OUT_DIR + "/recomputed.json", "w", encoding="utf-8") as f:
    json.dump(RESULT, f, indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
pd.DataFrame(E1_ROWS).to_csv(OUT_DIR + "/recomputed_E1_event_rows.csv", index=False)
log("written", OUT_DIR + "/recomputed.json")
