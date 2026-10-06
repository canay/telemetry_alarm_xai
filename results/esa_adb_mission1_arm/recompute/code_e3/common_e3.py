"""Shared logic for the E3 / equal-event MUC / tail-surprisal supplement recomputation.

Written by the independent recomputer (claude-fable-5-1) from the written specification S1-S8 of
RECOMPUTE_E3_PROMPT.md and FINAL.json. No pipeline source code was read. The label parsing, window
geometry, false-alarm rule and episode-event overlap mapping are re-used (copied, not modified) from the
first recomputation's recompute/code/recompute_esa.py, which was confirmed on 4059 quantities.
"""
import json
import math

import numpy as np
import pandas as pd
from scipy.stats import rankdata

ARM = "C:/ESA_ADB_RAW/work/arm"
META = "C:/ESA_ADB_RAW/work/meta"
RUN = "<controlled-workspace>"
OUT_DIR = RUN + "/recompute/code_e3"

MODELS = ["lr", "dtree", "iforest", "hgb", "pca", "ae"]
MODEL_INDEX = {m: i for i, m in enumerate(MODELS)}
SOURCES = ["native", "occlusion", "raw", "feature"]
VARIANTS = ["all", "stale_excluded", "pre_drift", "drift"]
LOADS = (0.05, 0.10, 0.20, 0.40)
SEC = 1_000_000_000
STEP = 30 * SEC
STRIDE = 5 * STEP
WSPAN = 19 * STEP
W = 20
STALE_S = 3600.0
SEED0 = 20260926
N_ORDERINGS = 100
EPS_T = 1e-12

TEST_START = int(pd.Timestamp("2007-01-01T00:00:00Z").value)
VAL_START = int(pd.Timestamp("2006-10-01T00:00:00Z").value)
DRIFT_START = int(pd.Timestamp("2012-07-01T00:00:00Z").value)

_trapz = getattr(np, "trapezoid", None) or np.trapz

# ----------------------------------------------------------------------------- geometry (re-used)
with open(ARM + "/grid.json") as f:
    GRID = json.load(f)
G0 = int(GRID["grid_start_ns"])
GEND = int(GRID["grid_end_ns"])
NW = int(GRID["n_windows"])
NGRID = int(GRID["n_grid"])
assert NW == (NGRID - W) // 5 + 1


def wtime(k):
    return G0 + int(k) * STRIDE


def seg_windows(S, E):
    """Inclusive window-index range overlapping closed segment [S, E] (ns). None if empty."""
    k_lo = -((-(S - WSPAN - G0)) // STRIDE)
    k_hi = (E - G0) // STRIDE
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


# ----------------------------------------------------------------------------- labels (re-used)
labels = pd.read_csv(META + "/labels.csv")
types = pd.read_csv(META + "/anomaly_types.csv")
chans = pd.read_csv(META + "/channels.csv")
labels["S"] = pd.to_datetime(labels["StartTime"], utc=True).astype("int64")
labels["E"] = pd.to_datetime(labels["EndTime"], utc=True).astype("int64")
cat_of = dict(zip(types["ID"], types["Category"]))
labels["Category"] = labels["ID"].map(cat_of)
assert labels["Category"].notna().all()

labeled_w = np.zeros(NW, dtype=bool)
for r in labels.itertuples(index=False):
    rg = seg_windows(int(r.S), int(r.E))
    if rg is not None:
        labeled_w[rg[0]:rg[1] + 1] = True
CS_LABELED = np.concatenate([[0], np.cumsum(labeled_w, dtype=np.int64)])

ev_rows = labels[labels["Category"].isin(["Anomaly", "Rare Event"])]
EVENTS_ALL = {}
for eid, g in ev_rows.groupby("ID", sort=False):
    EVENTS_ALL[eid] = {
        "id": eid,
        "category": cat_of[eid],
        "first_start": int(g["S"].min()),
        "rows": [(int(s), int(e), c) for s, e, c in zip(g["S"], g["E"], g["Channel"])],
    }
TEST_EVENTS = {k: v for k, v in EVENTS_ALL.items() if v["first_start"] >= TEST_START}
for v in TEST_EVENTS.values():
    v["subperiod"] = "drift" if v["first_start"] >= DRIFT_START else "pre_drift"
    v["ranges"] = merge_ranges([seg_windows(s, e) for s, e, c in v["rows"]])


class SetContext:
    """Per channel set: channels, valid test windows, scoreable events (universe sorted by ID string)."""

    def __init__(self, S):
        self.S = S
        with open(f"{ARM}/{S}/stats.json") as f:
            stats = json.load(f)
        self.channels = list(stats["channels"])
        self.C = len(self.channels)
        ch_index = {c: i for i, c in enumerate(self.channels)}
        meta = np.load(f"{ARM}/{S}/meta.npz")
        self.test_idx = meta["test_idx"]
        self.val_idx = meta["val_idx"]
        self.nominal_val = meta["nominal_val"]
        del meta
        self.n_test_valid = len(self.test_idx)
        evs = []
        for eid in sorted(TEST_EVENTS):
            v = TEST_EVENTS[eid]
            m = len({c for s, e, c in v["rows"] if c in ch_index})
            if m >= 1:
                evs.append({"id": eid, "m": m, "subperiod": v["subperiod"], "ranges": v["ranges"], "category": v["category"]})
        self.events = evs  # scoreable universe, ID-string order
        self.n_ev = len(evs)
        self.sub_events = {sp: [j for j, e in enumerate(evs) if e["subperiod"] == sp] for sp in ("pre_drift", "drift")}
        self.drift_first_k = -((-(DRIFT_START - G0)) // STRIDE)


def episode_geometry(ctx, ep_start, ep_end):
    """Window bounds, false-alarm flag, drift flag and universe event lists of every episode."""
    ws = ctx.test_idx[ep_start]
    we = ctx.test_idx[ep_end]
    assert np.all(np.diff(ws) > 0)
    is_fa = (CS_LABELED[we + 1] - CS_LABELED[ws]) == 0
    ep_drift = ws >= ctx.drift_first_k  # start window time >= 2012-07-01
    assert np.array_equal(ep_drift, np.array([wtime(k) >= DRIFT_START for k in ws]))
    n = len(ws)
    lists = [[] for _ in range(n)]
    for j, ev in enumerate(ctx.events):
        for lo, hi in ev["ranges"]:
            i0 = int(np.searchsorted(we, lo, side="left"))
            i1 = int(np.searchsorted(ws, hi, side="right")) - 1
            for i in range(i0, i1 + 1):
                if j not in lists[i]:
                    lists[i].append(j)
    lists = [tuple(sorted(l)) for l in lists]
    return ws, we, is_fa, ep_drift, lists


# ----------------------------------------------------------------------------- S1 tail surprisal
def tail_surprisal(ref, q):
    """S1: G = #ref >= q; F = descending average rank within the G group / (s + 1); p = (G+F+1)/(R+1)."""
    ref = np.asarray(ref, dtype=np.float64)
    q = np.asarray(q, dtype=np.float64)
    R = len(ref)
    sref = np.sort(ref)
    G = R - np.searchsorted(sref, q, side="left")  # ties count as >=
    F = np.empty(len(q), dtype=np.float64)
    order = np.argsort(G, kind="stable")
    Gs = G[order]
    bounds = np.flatnonzero(np.diff(Gs) != 0) + 1
    starts = np.concatenate([[0], bounds])
    ends = np.concatenate([bounds, [len(q)]])
    for a, b in zip(starts, ends):
        idx = order[a:b]
        s = b - a
        rk = rankdata(-q[idx], method="average")
        F[idx] = rk / (s + 1.0)
    p = (G + F + 1.0) / (R + 1.0)
    return -np.log(p), G, F


# ----------------------------------------------------------------------------- S2 orderings
def has_ties(v):
    return np.unique(v).size != v.size


def orderings(v, seed):
    """S2: one stable descending ordering if all values distinct, else 100 lexsort orderings."""
    v = np.asarray(v, dtype=np.float64)
    n = v.size
    if not has_ties(v):
        yield np.argsort(-v, kind="stable")
        return
    g = np.random.default_rng(seed)
    for _ in range(N_ORDERINGS):
        r = g.random(n)
        yield np.lexsort((r, -v))


# ----------------------------------------------------------------------------- S3 load points
def load_points(n):
    return [min(n, max(1, int(math.floor(f * n)))) for f in LOADS]


# ----------------------------------------------------------------------------- S5 matching
def kuhn_matching(adj):
    """Maximum bipartite matching size; adj = list of event-index lists (one per episode)."""
    match_ev = {}

    def try_ep(i, seen):
        for e in adj[i]:
            if e in seen:
                continue
            seen.add(e)
            if e not in match_ev or try_ep(match_ev[e], seen):
                match_ev[e] = i
                return True
        return False

    return sum(1 for i in range(len(adj)) if try_ep(i, set()))


def matching_size_bruteforce(ev_lists, n_ev):
    """Reference maximum matching (scipy) for self-tests of the fast path."""
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import maximum_bipartite_matching
    rows, cols = [], []
    for i, l in enumerate(ev_lists):
        for e in l:
            rows.append(i)
            cols.append(e)
    if not rows:
        return 0
    m = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(ev_lists), n_ev))
    return int((maximum_bipartite_matching(m, perm_type="column") >= 0).sum())


class Queue:
    """A queue of episodes with false-alarm flags and universe event lists (S4-S6)."""

    def __init__(self, is_fa, ev_lists, n_ev):
        self.n = len(is_fa)
        self.is_fa = np.asarray(is_fa, dtype=np.int64)
        self.n_fa = int(self.is_fa.sum())
        self.n_ev = n_ev
        self.ev_lists = ev_lists
        single = [(i, l[0]) for i, l in enumerate(ev_lists) if len(l) == 1]
        self.single_ep = np.array([i for i, _ in single], dtype=np.int64)
        self.single_ev = np.array([e for _, e in single], dtype=np.int64)
        self.multi = [(i, l) for i, l in enumerate(ev_lists) if len(l) > 1]
        self.multi_ep = np.array([i for i, _ in self.multi], dtype=np.int64)
        self.D = len({e for l in ev_lists for e in l})
        self.ks = load_points(self.n)

    def evaluate(self, perm):
        """False-alarm shares (S4) and captured utilities (S5) at the four load points."""
        n = self.n
        pos = np.empty(n, dtype=np.int64)
        pos[perm] = np.arange(n)
        fa_cs = np.cumsum(self.is_fa[perm])
        fa_shares = [float(fa_cs[k - 1]) / k for k in self.ks]
        first_pos = np.full(self.n_ev, n, dtype=np.int64)
        if self.single_ep.size:
            np.minimum.at(first_pos, self.single_ev, pos[self.single_ep])
        multi_pos = pos[self.multi_ep] if self.multi_ep.size else np.empty(0, dtype=np.int64)
        captured = []
        for k in self.ks:
            singly = first_pos < k
            cnt = int(singly.sum())
            adj = []
            for (i, l), p in zip(self.multi, multi_pos):
                if p < k:
                    rest = [e for e in l if not singly[e]]
                    if rest:
                        adj.append(rest)
            if adj:
                cnt += kuhn_matching(adj)
            captured.append(cnt)
        return fa_shares, captured

    def captured_reference(self, perm):
        """Slow reference: scipy maximum matching over the first k episodes (self-test only)."""
        out = []
        for k in self.ks:
            sel = perm[:k]
            out.append(matching_size_bruteforce([self.ev_lists[i] for i in sel], self.n_ev))
        return out

    def muc(self, captured):
        return muc_area(self.n, self.n_ev, self.ks, captured)

    def attainable(self):
        return muc_area(self.n, self.n_ev, self.ks, [min(k, self.D) for k in self.ks])

    def run(self, v, seed):
        """Mean over the S2 orderings of the four FA shares and the MUC; also reports the branch."""
        if self.n == 0:
            return {"fa": [float("nan")] * 4, "muc": 0.0, "tied": False, "n_orderings": 0}
        fa_all = []
        muc_all = []
        tied = has_ties(v)
        for perm in orderings(v, seed):
            fa, cap = self.evaluate(perm)
            fa_all.append(fa)
            muc_all.append(self.muc(cap))
        fa_all = np.array(fa_all, dtype=np.float64)
        return {"fa": [float(x) for x in fa_all.mean(axis=0)], "muc": float(np.mean(muc_all)), "tied": bool(tied), "n_orderings": len(muc_all)}


def muc_area(n, n_ev, ks, captured):
    """S6: point map, flat extension to 0.40, trapezoid area / 0.40."""
    if n < 3 or n_ev == 0:
        return 0.0
    P = {0.0: 0.0}
    for k, c in zip(ks, captured):
        P[k / n] = c / n_ev
    P[0.40] = P[max(P.keys())]
    xs = sorted(x for x in P if x <= 0.40 + 1e-12)
    ys = [P[x] for x in xs]
    return float(_trapz(ys, xs) / 0.40)


# ----------------------------------------------------------------------------- masses (re-used rule)
def normalize_rows(M):
    """Normalize each row to sum one; total <= 1e-12 -> uniform. NaN rows stay NaN."""
    M = np.asarray(M, dtype=np.float64)
    s = M.sum(axis=1)
    out = np.empty_like(M)
    nanrow = np.isnan(s)
    deg = (~nanrow) & (s <= 1e-12)
    ok = (~nanrow) & (~deg)
    out[ok] = M[ok] / s[ok][:, None]
    out[deg] = 1.0 / M.shape[1]
    out[nanrow] = np.nan
    return out


def mean_mass(reps):
    acc = None
    for R in reps:
        nrm = normalize_rows(R)
        acc = nrm if acc is None else acc + nrm
    return normalize_rows(acc / len(reps))
