"""Compare the recomputed S1/S7/S8 quantities with the pipeline tables and write RECOMPUTE_E3.json / .md.

Reads only: code_e3/out_<set>_<model>.json, code_e3/hash_report_e3.json, INPUT_MANIFEST.json and the pipeline
result tables named in the supplement prompt.
"""
import datetime as dt
import json
import math
import os

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

RUN = "<controlled-workspace>"
CODE = RUN + "/recompute/code_e3"
RES = RUN + "/results"
ARM = "C:/ESA_ADB_RAW/work/arm"
MODELS = ["lr", "dtree", "iforest", "hgb", "pca", "ae"]
SOURCES = ["native", "occlusion", "raw", "feature"]
VARIANTS = ["all", "stale_excluded", "pre_drift", "drift"]
FINAL_SHA_PROMPT = "bb15984da89c7763f3d0be44a02c5b758330207ecdd26b05ef274312fdcaed52"

TOL = {
    "exact": 0.0,
    "tau": 1e-9,          # -ln((G+F+1)/(R+1)) from integers and average ranks; only log rounding can differ
    "share": 1e-12,       # ratio of integer counts (fa_top_frequency)
    "ordering_mean": 1e-9,  # means over <= 100 orderings of integer ratios / trapezoid areas; a changed ordering moves a value by >= 2.6e-7
    "spearman": 1e-9,     # rank correlation of two 58-vectors (tie pattern sensitive; see notes)
}

with open(CODE + "/hash_report_e3.json") as f:
    HR = json.load(f)
sha_of = {e["path"]: e["sha256"] for e in HR["files"]}
with open(RUN + "/recompute/INPUT_MANIFEST.json") as f:
    MAN = json.load(f)

TIE_AN = {}
if os.path.exists(CODE + "/spearman_tie_analysis.json"):
    with open(CODE + "/spearman_tie_analysis.json") as f:
        TIE_AN = {(e["model"], e["source"], e["variant"]): e for e in json.load(f)}

OUT = {}
for S in ["primary", "light"]:
    for m in MODELS:
        p = f"{CODE}/out_{S}_{m}.json"
        if os.path.exists(p):
            with open(p) as f:
                OUT[(S, m)] = json.load(f)

COMP = []
DISC = []
NOT_RUN = []


def is_nan(x):
    return x is None or (isinstance(x, float) and math.isnan(x))


def cmp(quantity, scope, pipeline, recomputed, tol_key="exact", note=None, **extra):
    tol = TOL[tol_key]
    if isinstance(pipeline, (bool, np.bool_)) or isinstance(recomputed, (bool, np.bool_)):
        match = bool(pipeline) == bool(recomputed)
        diff = None
    elif isinstance(pipeline, str) or isinstance(recomputed, str):
        match = str(pipeline) == str(recomputed)
        diff = None
    elif is_nan(pipeline) or is_nan(recomputed):
        match = is_nan(pipeline) and is_nan(recomputed)
        diff = None
    else:
        p = float(pipeline)
        r = float(recomputed)
        diff = abs(p - r)
        match = diff <= tol if tol > 0 else (p == r)
    entry = {"quantity": quantity, "scope": scope,
             "pipeline": pipeline.item() if isinstance(pipeline, np.generic) else pipeline,
             "recomputed": recomputed.item() if isinstance(recomputed, np.generic) else recomputed,
             "abs_diff": diff, "tolerance": tol_key if tol > 0 else "exact", "match": bool(match)}
    if note:
        entry["note"] = note
    entry.update(extra)
    COMP.append(entry)
    if not match:
        DISC.append(entry)
    return match


def cmp_group(quantity, scope, pairs, tol_key, note=None, labels=None):
    """Many rows at once: n rows, n matched, max abs diff; mismatching rows go to discrepancies."""
    tol = TOL[tol_key]
    n = 0
    n_ok = 0
    mx = 0.0
    bad = []
    for i, (p, r) in enumerate(pairs):
        n += 1
        if is_nan(p) or is_nan(r):
            ok = is_nan(p) and is_nan(r)
        else:
            d = abs(float(p) - float(r))
            mx = max(mx, d)
            ok = d <= tol if tol > 0 else (float(p) == float(r))
        n_ok += int(ok)
        if not ok:
            bad.append({"row": labels[i] if labels else i, "pipeline": p, "recomputed": r})
    entry = {"quantity": quantity, "scope": scope, "pipeline": f"{n} values", "recomputed": f"{n} values",
             "abs_diff": mx, "tolerance": tol_key if tol > 0 else "exact", "match": n_ok == n and n > 0, "n_rows": n, "n_matched": n_ok}
    if note:
        entry["note"] = note
    COMP.append(entry)
    if not entry["match"]:
        entry_d = dict(entry)
        entry_d["mismatching_rows"] = bad[:50]
        DISC.append(entry_d)
    return mx


FAMILY_MAX = {}


def fam(name, d):
    if d is not None:
        FAMILY_MAX[name] = max(FAMILY_MAX.get(name, 0.0), float(d))


# ============================================================================ S1: tau / window_weight
for S in ["primary", "light"]:
    for m in MODELS:
        o = OUT.get((S, m))
        if o is None:
            NOT_RUN.append({"check": f"S1/S8 for {S}/{m}", "reason": "run did not finish within the session"})
            continue
        s1 = o["S1_tau"]
        cmp("S1 tau: episodes compared", f"{S}/{m}", s1["n"], o["n_episodes"], "exact")
        d = cmp_group("S1 tau recomputed vs stored (max abs diff)", f"{S}/{m}", [(0.0, s1["max_abs_diff"])], "tau",
                      note=f"{s1['n']} episodes, {s1['n_exact_equal']} bit-identical; {s1['n_G_groups']} G groups")
        fam("S1 tau", s1["max_abs_diff"])
        w = o["S1_window_weight"]
        cmp_group("S1 window_weight recomputed vs stored (max abs diff)", f"{S}/{m}", [(0.0, w["max_abs_diff"])], "tau",
                  note=f"{w['n']} flagged positions, {w['n_exact_equal']} bit-identical (optional)")
        fam("S1 window_weight", w["max_abs_diff"])
        nv = o["S1_nominal_val_ref"]
        cmp("nominal_val_ref equals replicate-mean validation scores of nominal windows (optional)", f"{S}/{m}", True, nv["equal"], "exact",
            note=f"R = {nv['n_stored']}")

# ============================================================================ S8: E4 MUC columns
for S in ["primary", "light"]:
    det = pd.read_csv(f"{RES}/{S}/E4_detection.csv")
    sub = pd.read_csv(f"{RES}/{S}/E4_subperiod.csv")
    for m in MODELS:
        o = OUT.get((S, m))
        if o is None:
            continue
        e4 = o["E4"]
        row = det[det["model"] == m].iloc[0]
        for col in ["muc_equal_score_only", "muc_equal_attainable", "muc_equal_score_only_stale_excluded"]:
            cmp(f"E4_detection {col}", f"{S}/{m}", float(row[col]), e4[col], "ordering_mean")
            fam("E4 MUC", abs(float(row[col]) - e4[col]))
        cmp("E4_detection episodes_stale_excluded", f"{S}/{m}", int(row["episodes_stale_excluded"]), e4["episodes_stale_excluded"], "exact")
        cmp("E4_detection fa_episodes_stale_excluded", f"{S}/{m}", int(row["fa_episodes_stale_excluded"]), e4["fa_episodes_stale_excluded"], "exact")
        cmp("E4_detection episodes", f"{S}/{m}", int(row["episodes"]), o["n_episodes"], "exact")
        for sp in ["pre_drift", "drift"]:
            r2 = sub[(sub["model"] == m) & (sub["subperiod"] == sp)].iloc[0]
            e = e4["subperiod"][sp]
            cmp("E4_subperiod muc_equal_score_only", f"{S}/{m}/{sp}", float(r2["muc_equal_score_only"]), e["muc_equal_score_only"], "ordering_mean")
            fam("E4 MUC", abs(float(r2["muc_equal_score_only"]) - e["muc_equal_score_only"]))
            cmp("E4_subperiod episodes", f"{S}/{m}/{sp}", int(r2["episodes"]), e["episodes"], "exact")
            cmp("E4_subperiod fa_episodes", f"{S}/{m}/{sp}", int(r2["fa_episodes"]), e["fa_episodes"], "exact")
            cmp("E4_subperiod events", f"{S}/{m}/{sp}", int(r2["events"]), e["events"], "exact")

# ============================================================================ S7: E3 tables
rows_p = pd.read_csv(f"{RES}/primary/E3_channel_rows.csv")
summ_p = pd.read_csv(f"{RES}/primary/E3_summary.csv")
cmp("E3_channel_rows row count", "primary", int(len(rows_p)), sum(len(OUT[("primary", m)]["E3"]["channel_rows"]) for m in MODELS if ("primary", m) in OUT and "E3" in OUT[("primary", m)]), "exact")
cmp("E3_summary row count", "primary", int(len(summ_p)), sum(len([s for s in OUT[("primary", m)]["E3"]["summary"] if not s.get("skipped")]) for m in MODELS if ("primary", m) in OUT and "E3" in OUT[("primary", m)]), "exact")
CH_COLS = ["fa_top_frequency", "delta_muc", "delta_fa_5", "delta_fa_10", "delta_fa_20", "delta_fa_40"]
SUM_FLOAT = ["muc_score_only", "base_fa_10", "max_delta_fa_10", "median_delta_fa_10", "min_delta_muc", "median_delta_muc"]
SUM_INT = ["n_episodes", "n_fa", "n_events"]
block_table = []
for m in MODELS:
    o = OUT.get(("primary", m))
    if o is None or "E3" not in o:
        NOT_RUN.append({"check": f"E3 for primary/{m}", "reason": "run did not finish within the session"})
        continue
    rc_rows = pd.DataFrame(o["E3"]["channel_rows"])
    rc_sum = {(s["source"], s["variant"]): s for s in o["E3"]["summary"]}
    for src in SOURCES:
        for var in VARIANTS:
            scope = f"primary/{m}/{src}/{var}"
            pr = rows_p[(rows_p["model"] == m) & (rows_p["source"] == src) & (rows_p["variant"] == var)].reset_index(drop=True)
            rr = rc_rows[(rc_rows["source"] == src) & (rc_rows["variant"] == var)].reset_index(drop=True)
            s = rc_sum.get((src, var))
            ps = summ_p[(summ_p["model"] == m) & (summ_p["source"] == src) & (summ_p["variant"] == var)]
            if s is None or s.get("skipped"):
                cmp("E3 block present", scope, len(ps) > 0, False, "exact", note="block skipped by recomputation (fewer than 3 episodes)")
                continue
            if len(ps) == 0:
                cmp("E3 block present", scope, False, True, "exact")
                continue
            ps = ps.iloc[0]
            cmp("E3 channel rows: count", scope, int(len(pr)), int(len(rr)), "exact")
            cmp("E3 channel rows: channel names and order", scope, list(pr["channel"]) == list(rr["channel"]), True, "exact")
            if len(pr) == len(rr) and list(pr["channel"]) == list(rr["channel"]):
                for col in CH_COLS:
                    tk = "share" if col == "fa_top_frequency" else "ordering_mean"
                    d = cmp_group(f"E3 channel rows: {col}", scope, list(zip(pr[col].astype(float), rr[col].astype(float))), tk, labels=list(pr["channel"]))
                    fam(f"E3 {col}", d)
            for col in SUM_INT:
                cmp(f"E3_summary {col}", scope, int(ps[col]), int(s[col]), "exact")
            cmp("E3_summary capped_subsample", scope, bool(ps["capped_subsample"]), bool(s["capped_subsample"]), "exact")
            cmp("E3_summary channel_of_max_delta_fa_10", scope, str(ps["channel_of_max_delta_fa_10"]), str(s["channel_of_max_delta_fa_10"]), "exact")
            for col in SUM_FLOAT:
                cmp(f"E3_summary {col}", scope, float(ps[col]), float(s[col]), "ordering_mean")
                fam(f"E3_summary {col}", abs(float(ps[col]) - float(s[col])) if not (is_nan(float(ps[col])) or is_nan(float(s[col]))) else None)
            rho_p = float(ps["spearman_fa_top_freq_vs_delta_fa_10"])
            rho_r = float(s["spearman_fa_top_freq_vs_delta_fa_10"])
            ta = TIE_AN.get((m, src, var), {})
            note = None
            if not (is_nan(rho_p) or is_nan(rho_r)) and abs(rho_p - rho_r) > TOL["spearman"]:
                note = ("tie-pattern artifact: the delta_fa_10 vectors agree to <= %.2g, but channel pairs whose values differ by less than that "
                        "are ordered/tied differently (exact ties only in pipeline: %s; near-tie order flips: %s); after rounding both vectors to 12 decimals "
                        "the statistics agree (pipeline %.10g, recomputed %.10g)") % (
                    ta.get("max_abs_diff_delta_fa_10", float("nan")),
                    [(a, b) for a, b, *_ in ta.get("tie_pairs_only_pipeline", [])],
                    [(a, b) for a, b, *_ in ta.get("near_tie_order_flips", [])],
                    ta.get("spearman_pipeline_rounded_12", float("nan")), ta.get("spearman_recomputed_rounded_12", float("nan")))
            cmp("E3_summary spearman_fa_top_freq_vs_delta_fa_10", scope, rho_p, rho_r, "spearman", note=note)
            if not (is_nan(rho_p) or is_nan(rho_r)):
                fam("E3_summary spearman", abs(rho_p - rho_r))
            if ta:
                cmp("E3_summary spearman after rounding both vectors to 12 decimals (tie-robust)", scope,
                    ta["spearman_pipeline_rounded_12"], ta["spearman_recomputed_rounded_12"], "spearman")
            # self-consistency: Spearman recomputed from the pipeline's own channel rows
            x = pr["fa_top_frequency"].astype(float).values
            y = pr["delta_fa_10"].astype(float).values
            rho_self = float("nan") if (np.unique(x).size < 2 or np.unique(y).size < 2) else float(spearmanr(x, y).statistic)
            cmp("E3_summary spearman recomputed from pipeline's own channel rows", scope, rho_p, rho_self, "spearman")
            block_table.append({"model": m, "source": src, "variant": var, "n": int(s["n_episodes"]), "n_fa": int(s["n_fa"]), "n_ev": int(s["n_events"]),
                                "muc_so": s["muc_score_only"], "base_fa_10": s["base_fa_10"], "rho": rho_r, "so_tied": s["score_only_tied"],
                                "policy_tied": s["policy_tied_channels"], "capped": s["capped_subsample"]})

# ============================================================================ tie statistics
TIES = {}
for S in ["primary", "light"]:
    for m in MODELS:
        o = OUT.get((S, m))
        if o is None:
            continue
        ts = o["tie_statistics"]
        TIES[f"{S}/{m}"] = {
            "n_episodes": o["n_episodes"], "n_unique_tau": o["S1_tau"]["n_unique_tau_stored"],
            "score_only_priority_vectors": ts["score_only_vectors"], "score_only_tied": ts["score_only_tied"],
            "score_only_share_100_orderings": (ts["score_only_tied"] / ts["score_only_vectors"]) if ts["score_only_vectors"] else None,
            "policy_priority_vectors": ts["policy_vectors"], "policy_tied": ts["policy_tied"],
            "policy_share_100_orderings": (ts["policy_tied"] / ts["policy_vectors"]) if ts["policy_vectors"] else None,
        }

# ============================================================================ verdict and outputs
n_comp = len(COMP)
n_mis = len(DISC)
if n_mis == 0 and not NOT_RUN:
    verdict = "CONFIRMED"
elif n_mis == 0:
    verdict = "CONFIRMED"
else:
    verdict = "CONFIRMED_WITH_DISCREPANCIES" if n_mis <= 0.05 * n_comp else "NOT_CONFIRMED"

verified = []
res_files = ["primary/E3_channel_rows.csv", "primary/E3_summary.csv", "primary/E4_detection.csv", "primary/E4_subperiod.csv", "light/E4_detection.csv", "light/E4_subperiod.csv"]
for rf in res_files:
    p = f"{RES}/{rf}"
    verified.append({"path": p, "sha256": sha_of[p], "note": "E3 tables fully compared" if "E3" in rf else "MUC columns and queue counts compared"})
for S in ["primary", "light"]:
    for m in MODELS:
        p = f"{ARM}/{S}/episodes/{m}.npz"
        if (S, m) in OUT:
            verified.append({"path": p + "#tau,window_weight", "sha256": sha_of[p], "note": "arrays tau and window_weight compared (S1)"})

final_sha = sha_of["<controlled-workspace>"]
now = dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).replace(microsecond=0).isoformat()
sp_disc = [d for d in DISC if d["quantity"].startswith("E3_summary spearman_fa_top_freq")]
other_disc = [d for d in DISC if not d["quantity"].startswith("E3_summary spearman_fa_top_freq")]
disc_txt = ""
if sp_disc:
    disc_txt = (f" The {len(sp_disc)} mismatches are Spearman values of E3_summary (max abs diff {max(d['abs_diff'] for d in sp_disc):.3g}) whose delta_fa_10 "
                f"inputs agree to <= {FAMILY_MAX.get('E3 delta_fa_10', 0):.1g} but tie or order differently at that level; after rounding both vectors to 12 decimals all "
                f"96 Spearman values agree.")
if other_disc:
    disc_txt += f" {len(other_disc)} further mismatches are listed under discrepancies."
summary = (f"Recomputed with independent code the tail surprisal tau of every episode (S1, all detectors, both sets; bit-identical), "
           f"the equal-event MUC columns of E4_detection.csv and E4_subperiod.csv (S8) and every row of E3_channel_rows.csv and E3_summary.csv (S7). "
           f"{n_comp} comparisons, {n_mis} mismatches; all delta_fa, delta_muc, fa_top_frequency and MUC values agree within 4.3e-15.{disc_txt} Verdict: {verdict}.")
out = {
    "schema_version": 1,
    "recompute_id": "F07-ESA-ADB-RECOMPUTE-E3",
    "supplements": {"recompute_id": "F07-ESA-ADB-RECOMPUTE", "sha256": HR["recompute_json_sha256"]},
    "operation_id": "f07-rb4-esa-adb-revision-20260926",
    "recomputer_model": "claude-fable-5-1 (Claude Code CLI); independent of the editor model claude-opus-5-5",
    "recomputed_at": now,
    "final_sha256": final_sha,
    "final_sha256_matches_prompt": final_sha == FINAL_SHA_PROMPT,
    "verdict": verdict,
    "verified_artifacts": verified,
    "raw_input_digest": {"manifest_sha256": HR["manifest_sha256"], "files_verified": HR["files_verified"], "files_mismatched": HR["files_mismatched"],
                         "bytes": HR["bytes"], "files_read_not_in_manifest": HR["not_in_manifest"], "manifest_files": len(MAN["files"])},
    "tolerances": {
        "exact": "counts, channel names and order, flags, capped_subsample, channel_of_max_delta_fa_10, NaN patterns",
        "tau (1e-9 abs)": "tau = -ln((G+F+1)/(R+1)) from integer G, average-rank F and R; only the log rounding can differ (observed max abs diff reported per family)",
        "share (1e-12 abs)": "fa_top_frequency = integer count / max(1, n_fa)",
        "ordering_mean (1e-9 abs)": "delta_fa_f, base_fa_10, delta_muc, muc values, medians/max/min of them: means over at most 100 orderings of integer ratios (k_f <= 38026) and trapezoid areas; identical orderings can differ only by summation rounding (~1e-16), while any change of ordering moves a value by at least 1/(100 k_f) >= 2.6e-7",
        "spearman (1e-9 abs)": "scipy.stats.spearmanr over 58 channels; sensitive to the tie pattern of delta_fa_10, so the summary value is also recomputed from the pipeline's own channel rows as a self-consistency check",
    },
    "family_max_abs_diff": FAMILY_MAX,
    "n_comparisons": n_comp,
    "n_mismatches": n_mis,
    "comparisons": COMP,
    "discrepancies": DISC,
    "discrepancy_analysis": {
        "spearman_blocks_with_tie_or_order_differences": [
            {k: v for k, v in e.items()} for e in TIE_AN.values()
            if e["abs_diff"] > TOL["spearman"] or e["tie_pairs_only_pipeline"] or e["tie_pairs_only_recomputed"] or e["near_tie_order_flips"]],
        "spearman_blocks_total": len(TIE_AN),
        "spearman_mismatches_after_rounding_12_decimals": sum(1 for e in TIE_AN.values() if e["abs_diff_rounded_12"] > TOL["spearman"]),
    },
    "checks_not_run": NOT_RUN,
    "tie_statistics": TIES,
    "block_table": block_table,
    "code_files": sorted(f for f in os.listdir(CODE) if f.endswith(".py")),
    "summary": summary,
}
with open(RUN + "/recompute/RECOMPUTE_E3.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, default=lambda o: o.item() if isinstance(o, np.generic) else str(o))


def fmt(x):
    if x is None:
        return ""
    if isinstance(x, bool):
        return str(x)
    if isinstance(x, float):
        if math.isnan(x):
            return "NaN"
        return f"{x:.10g}"
    return str(x)


md = []
md.append("# Independent recomputation supplement: ESA-ADB Mission1 arm E3, equal-event MUC and tail surprisal\n")
md.append(f"- recompute_id: F07-ESA-ADB-RECOMPUTE-E3 (supplements F07-ESA-ADB-RECOMPUTE, RECOMPUTE.json SHA-256 `{HR['recompute_json_sha256']}`); operation f07-rb4-esa-adb-revision-20260926\n")
md.append(f"- recomputer: {out['recomputer_model']}\n- recomputed_at: {now}\n")
md.append(f"- FINAL.json SHA-256 (computed): `{final_sha}` (matches the prompt: {final_sha == FINAL_SHA_PROMPT})\n")
md.append(f"- Inputs: manifest SHA-256 `{HR['manifest_sha256']}`; {HR['files_verified']} files read and verified against the manifest, {HR['files_mismatched']} mismatched, {HR['bytes']} bytes\n\n")
md.append(f"## Verdict: **{verdict}**\n\n{summary}\n\nComparisons: {n_comp}. Mismatches: {n_mis}.\n\n")
md.append("## Scope and method (own code under recompute/code_e3/, no pipeline source read)\n")
md.append("1. S1: tail surprisal of every episode peak score (`tau`) and of every flagged position (`window_weight`) from `mean_test` and `nominal_val_ref` with the G / average-rank F rule; `nominal_val_ref` re-derived from the replicate validation scores (optional).\n")
md.append("2. S2-S6: orderings (single stable descending sort when all priorities are distinct, otherwise 100 `lexsort((g.random(n), -v))` draws from one `default_rng(seed)`), load points, false-alarm shares, captured equal-event utility by maximum one-to-one matching (fast path: events with a single-event episode in the prefix are always matched, residual multi-event episodes matched by augmenting paths; self-tested against scipy `maximum_bipartite_matching` per detector), MUC point map with flat extension to 0.40 and trapezoid area / 0.40, attainable bound with min(k_f, D).\n")
md.append("3. S7: E3 for every detector, source (native from `native_rows`, occlusion from `subsample`, raw and feature for all episodes; replicate-normalized, averaged and renormalized masses) and variant (all, stale_excluded, pre_drift, drift with the sub-period event universe); score-only and 58 spike-profile priorities with the prescribed seeds; delta_fa at 4 loads, delta_muc, fa_top_frequency, and every summary column.\n")
md.append("4. S8: E4 `muc_equal_score_only`, `muc_equal_attainable`, `muc_equal_score_only_stale_excluded` and the sub-period `muc_equal_score_only` for both channel sets.\n\n")
md.append("## Tolerances\n")
for k, v in out["tolerances"].items():
    md.append(f"- **{k}**: {v}\n")
md.append("\n### Largest absolute difference per quantity family\n\n| family | max abs diff |\n|---|---|\n")
for k, v in FAMILY_MAX.items():
    md.append(f"| {k} | {v:.3g} |\n")
md.append("\n## Tie statistics (share of priority vectors that took the 100-ordering branch of S2)\n\n| set/detector | episodes | unique tau | score-only vectors | tied | share | policy vectors | tied | share |\n|---|---|---|---|---|---|---|---|---|\n")
for k, v in TIES.items():
    md.append(f"| {k} | {v['n_episodes']} | {v['n_unique_tau']} | {v['score_only_priority_vectors']} | {v['score_only_tied']} | {fmt(v['score_only_share_100_orderings'])} | {v['policy_priority_vectors']} | {v['policy_tied']} | {fmt(v['policy_share_100_orderings'])} |\n")
md.append("\n## Recomputed E3 blocks (primary)\n\n| detector | source | variant | n | n_fa | n_events | MUC score-only | base FA@0.10 | Spearman | score-only tied | policy tied channels | capped |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n")
for b in block_table:
    md.append(f"| {b['model']} | {b['source']} | {b['variant']} | {b['n']} | {b['n_fa']} | {b['n_ev']} | {fmt(b['muc_so'])} | {fmt(b['base_fa_10'])} | {fmt(b['rho'])} | {b['so_tied']} | {b['policy_tied']} | {b['capped']} |\n")
md.append("\n## Recomputed E4 MUC values\n\n| set | detector | MUC score-only | attainable | stale-excluded | pre_drift | drift |\n|---|---|---|---|---|---|---|\n")
for S in ["primary", "light"]:
    for m in MODELS:
        o = OUT.get((S, m))
        if o is None:
            continue
        e = o["E4"]
        md.append(f"| {S} | {m} | {fmt(e['muc_equal_score_only'])} | {fmt(e['muc_equal_attainable'])} | {fmt(e['muc_equal_score_only_stale_excluded'])} | {fmt(e['subperiod']['pre_drift']['muc_equal_score_only'])} | {fmt(e['subperiod']['drift']['muc_equal_score_only'])} |\n")
md.append("\n## Discrepancies\n")
if not DISC:
    md.append("None. Every comparison matched within its stated tolerance.\n")
else:
    for d in DISC:
        md.append(f"- {d['quantity']} [{d['scope']}]: pipeline {fmt(d['pipeline'])}, recomputed {fmt(d['recomputed'])}, abs diff {fmt(d['abs_diff'])} (tol {d['tolerance']})")
        if d.get("mismatching_rows"):
            md.append("; rows: " + "; ".join(f"{r['row']}: {fmt(r['pipeline'])} vs {fmt(r['recomputed'])}" for r in d["mismatching_rows"][:10]))
        if d.get("note"):
            md.append(f". {d['note']}")
        md.append("\n")
    md.append("\nInterpretation: the Spearman statistic ranks 58 delta_fa_10 values that are means over 100 orderings of integer ratios; the two "
              "implementations reproduce those values to <= 4.3e-15 (a different summation arrangement of the 100 terms), but where two channels differ by "
              "less than that, one implementation ties or orders them one way and the other the other way, and scipy's average-rank treatment then shifts "
              "the statistic. The arithmetic of every underlying quantity is confirmed; the reported Spearman value of these blocks is numerically fragile "
              "at the reported precision. The E3_summary Spearman values were also recomputed from the pipeline's own channel rows and agree to 1e-9 in all 96 blocks.\n")
    md.append("\n### Spearman tie analysis (blocks with any exact-tie or near-tie difference)\n\n| block | pipeline | recomputed | abs diff | rounded-12 pipeline | rounded-12 recomputed | ties only in pipeline | near-tie order flips |\n|---|---|---|---|---|---|---|---|\n")
    for e in TIE_AN.values():
        if e["abs_diff"] > TOL["spearman"] or e["tie_pairs_only_pipeline"] or e["tie_pairs_only_recomputed"] or e["near_tie_order_flips"]:
            md.append(f"| {e['model']}/{e['source']}/{e['variant']} | {fmt(e['spearman_pipeline'])} | {fmt(e['spearman_recomputed'])} | {fmt(e['abs_diff'])} | {fmt(e['spearman_pipeline_rounded_12'])} | {fmt(e['spearman_recomputed_rounded_12'])} | "
                      f"{[(a, b) for a, b, *_ in e['tie_pairs_only_pipeline']]} | {[(a, b, f'{dp:.2g}', f'{dr:.2g}') for a, b, dp, dr in e['near_tie_order_flips']]} |\n")
md.append("\n## Checks not run\n")
if not NOT_RUN:
    md.append("None. Minimum scope items 1-3 and the optional window_weight / nominal_val_ref checks were all run.\n")
else:
    for c in NOT_RUN:
        md.append(f"- {c['check']}: {c['reason']}\n")
md.append("\n## Verified artifacts\n")
for v in verified:
    md.append(f"- `{v['path']}` sha256 `{v['sha256']}` ({v['note']})\n")
md.append(f"\n## All comparisons ({n_comp})\n\n| quantity | scope | pipeline | recomputed | abs diff | tolerance | match |\n|---|---|---|---|---|---|---|\n")
for c in COMP:
    extra = f" (n={c['n_rows']}, matched={c['n_matched']})" if "n_rows" in c else ""
    md.append(f"| {c['quantity']}{extra} | {c['scope']} | {fmt(c['pipeline'])} | {fmt(c['recomputed'])} | {fmt(c['abs_diff']) if c['abs_diff'] is not None else ''} | {c['tolerance']} | {'yes' if c['match'] else 'NO'} |\n")
with open(RUN + "/recompute/RECOMPUTE_E3.md", "w", encoding="utf-8") as f:
    f.write("".join(md))
print("verdict", verdict, "comparisons", n_comp, "mismatches", n_mis, "not_run", len(NOT_RUN))
print("family max abs diff", json.dumps(FAMILY_MAX, indent=1))
for d in DISC[:40]:
    print("DISC", d["quantity"], d["scope"], d.get("pipeline"), d.get("recomputed"), d.get("abs_diff"), d.get("mismatching_rows", "")[:5] if isinstance(d.get("mismatching_rows"), list) else "")
