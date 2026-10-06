"""Extra checks (beyond the minimum scope): episode_rows.csv and E4_year_context.csv against the
recomputed per-episode arrays (episodes_<set>_<model>.npz written by recompute_esa.py).
Writes extra_comparisons.json under RUN/recompute/code/.
"""
import json
import numpy as np
import pandas as pd

ARM = "C:/ESA_ADB_RAW/work/arm"
RUN = "<controlled-workspace>"
CODE = RUN + "/recompute/code"
RES = RUN + "/results"
MODELS = ["lr", "dtree", "iforest", "hgb", "pca", "ae"]
G0 = 946684800000000000
STRIDE = 150 * 1_000_000_000
STALE_S = 3600.0

OUT = []


def group(quantity, scope, p, r, tol=0.0, note=None):
    p = np.asarray(p)
    r = np.asarray(r)
    n = len(p)
    if p.dtype.kind in "OUSb" or r.dtype.kind in "OUSb":
        ok = (p.astype(str) == r.astype(str))
        mx = None
    else:
        d = np.abs(p.astype(np.float64) - r.astype(np.float64))
        ok = d <= tol if tol > 0 else (p == r)
        mx = float(d.max()) if n else 0.0
    n_ok = int(ok.sum())
    e = {"quantity": quantity, "scope": scope, "pipeline": f"{n} rows", "recomputed": f"{n_ok} rows match", "abs_diff": mx,
         "tolerance": "exact" if tol == 0 else f"{tol:g}", "match": bool(n_ok == n and n > 0), "n_rows": int(n), "n_matched": n_ok}
    if n_ok != n:
        e["first_mismatch_row"] = int(np.flatnonzero(~ok)[0])
    if note:
        e["note"] = note
    OUT.append(e)


def scalar(quantity, scope, p, r, tol=0.0):
    if isinstance(p, str):
        ok = p == r
        d = None
    else:
        d = abs(float(p) - float(r))
        ok = d <= tol if tol > 0 else float(p) == float(r)
    OUT.append({"quantity": quantity, "scope": scope, "pipeline": p, "recomputed": r, "abs_diff": d, "tolerance": "exact" if tol == 0 else f"{tol:g}", "match": bool(ok)})


for S in ["primary", "light"]:
    with open(f"{ARM}/{S}/stats.json") as f:
        channels = json.load(f)["channels"]
    meta = np.load(f"{ARM}/{S}/meta.npz")
    test_idx = meta["test_idx"]
    stale = np.fromfile(f"{ARM}/{S}/stale.f32", dtype="<f4")
    stale_test = stale[test_idx] > STALE_S
    years_test = pd.to_datetime(G0 + test_idx.astype(np.int64) * STRIDE, unit="ns", utc=True).year.values
    YC = pd.read_csv(f"{RES}/{S}/E4_year_context.csv")
    usecols = ["set", "model", "episode", "start_window", "peak_window", "length_windows", "fa", "ta", "other_labeled", "n_events", "subperiod", "year", "peak_stale",
               "top_peak_native", "top_peak_occlusion", "top_peak_raw", "top_peak_feature"]
    ER = pd.read_csv(f"{RES}/{S}/episode_rows.csv", usecols=usecols)
    for model in MODELS:
        e = np.load(f"{CODE}/episodes_{S}_{model}.npz")
        ws, we, pk = e["start_window"], e["end_window"], e["peak_window"]
        n_ep = len(ws)
        P = ER[ER["model"] == model].sort_values("episode").reset_index(drop=True)
        sc = f"{S}/{model}"
        scalar("episode_rows: n episodes", sc, int(len(P)), int(n_ep))
        if len(P) != n_ep:
            continue
        group("episode_rows: episode index 0..n-1", sc, P["episode"].values, np.arange(n_ep))
        group("episode_rows: start_window", sc, P["start_window"].values, ws)
        group("episode_rows: peak_window", sc, P["peak_window"].values, pk)
        group("episode_rows: length_windows", sc, P["length_windows"].values, we - ws + 1)
        group("episode_rows: fa", sc, P["fa"].values.astype(bool), e["fa"])
        group("episode_rows: ta", sc, P["ta"].values.astype(bool), e["ta"])
        group("episode_rows: other_labeled", sc, P["other_labeled"].values.astype(bool), e["other"])
        group("episode_rows: n_events (scoreable events overlapped)", sc, P["n_events"].values, e["n_events"])
        group("episode_rows: subperiod", sc, P["subperiod"].values.astype(str), np.where(e["drift"], "drift", "pre_drift"))
        group("episode_rows: year", sc, P["year"].values, e["year"])
        group("episode_rows: peak_stale", sc, P["peak_stale"].values.astype(bool), e["peak_stale"])
        for src in ("native", "occlusion", "raw", "feature"):
            t = e["top_" + src]
            avail = t >= 0
            pcol = P["top_peak_" + src].values
            p_avail = pd.notna(pcol)
            scalar(f"episode_rows: top_peak_{src} rows available (cap)", sc, int(p_avail.sum()), int(avail.sum()))
            both = avail & p_avail
            rc = np.array([channels[i] if i >= 0 else "" for i in t])
            group(f"episode_rows: top_peak_{src} channel", sc, pcol[both].astype(str), rc[both], note="ties broken by lowest channel index in the recomputation")
        # year context
        ep_npz = np.load(f"{ARM}/{S}/episodes/{model}.npz")
        flags = ep_npz["flags"]
        lens = we - ws + 1
        for _, row in YC[YC["model"] == model].iterrows():
            y = int(row["year"])
            wsel = years_test == y
            esel = e["year"] == y
            sc2 = f"{S}/{model}/{y}"
            scalar("E4_year_context valid_test_windows", sc2, int(row["valid_test_windows"]), int(wsel.sum()))
            scalar("E4_year_context flag_rate", sc2, float(row["flag_rate"]), float(flags[wsel].mean()), 1e-12)
            scalar("E4_year_context episodes", sc2, int(row["episodes"]), int(esel.sum()))
            if esel.any():
                scalar("E4_year_context episode_len_median", sc2, float(row["episode_len_median"]), float(np.median(lens[esel])), 1e-9)
                scalar("E4_year_context episode_len_p90", sc2, float(row["episode_len_p90"]), float(np.percentile(lens[esel], 90)), 1e-9)
                scalar("E4_year_context episode_len_max", sc2, int(row["episode_len_max"]), int(lens[esel].max()))
            scalar("E4_year_context multi_event_episodes", sc2, int(row["multi_event_episodes"]), int((e["n_events"][esel] > 1).sum()))
            scalar("E4_year_context stale_window_share", sc2, float(row["stale_window_share"]), float(stale_test[wsel].mean()), 1e-12)
        del ep_npz, flags
    del ER

with open(CODE + "/extra_comparisons.json", "w") as f:
    json.dump(OUT, f, indent=1)
n = len(OUT)
bad = [o for o in OUT if not o["match"]]
print("extra comparisons", n, "mismatches", len(bad))
for b in bad[:40]:
    print("MISMATCH", b)
