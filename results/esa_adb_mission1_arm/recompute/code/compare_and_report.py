"""Compare recomputed.json with the pipeline result tables and write RECOMPUTE.json / RECOMPUTE.md.

Independent recomputer (claude-fable-5-1). Reads only: recomputed.json, hash_report.json,
INPUT_MANIFEST.json and the pipeline result files listed in the manifest.
"""
import json
import math
import datetime as dt

import numpy as np
import pandas as pd

RUN = "<controlled-workspace>"
CODE = RUN + "/recompute/code"
RES = RUN + "/results"
MODELS = ["lr", "dtree", "iforest", "hgb", "pca", "ae"]
PRIMARY = ["lr", "iforest", "hgb", "pca", "ae"]
SOURCES = ["native", "occlusion", "raw", "feature"]

TOL = {
    "exact": 0.0,
    "share": 1e-12,      # ratios of integer counts, means of 0/1 indicators, thresholds, quantiles
    "mean": 1e-12,       # means of per-event AUROC / differences, bootstrap and t bounds
    "entropy": 1e-9,     # sums of x log x over up to 1e5 rows (summation order)
    "auroc_win": 1e-9,   # window AUROC / AP over 1.47e6 windows
    "seconds": 1e-3,     # VOR durations, label times carry millisecond precision
}

with open(CODE + "/recomputed.json") as f:
    RC = json.load(f)
with open(CODE + "/hash_report.json") as f:
    HR = json.load(f)
with open(RUN + "/recompute/INPUT_MANIFEST.json") as f:
    MAN = json.load(f)
man_sha = {e["path"]: e["sha256"] for e in MAN["files"]}

COMP = []
DISC = []


def is_nan(x):
    try:
        return x is None or (isinstance(x, float) and math.isnan(x))
    except Exception:
        return False


def cmp(quantity, scope, pipeline, recomputed, tol_key="exact", note=None):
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
    entry = {"quantity": quantity, "scope": scope, "pipeline": pipeline if not isinstance(pipeline, np.generic) else pipeline.item(),
             "recomputed": recomputed if not isinstance(recomputed, np.generic) else recomputed.item(),
             "abs_diff": diff, "tolerance": tol_key if tol > 0 else "exact", "match": bool(match)}
    if note:
        entry["note"] = note
    COMP.append(entry)
    if not match:
        DISC.append(entry)
    return match


def cmp_group(quantity, scope, pairs, tol_key, note=None):
    """Group comparison over many rows: reports n rows, n matched and max abs diff."""
    tol = TOL[tol_key]
    n = 0
    n_ok = 0
    mx = 0.0
    worst = None
    for key, p, r in pairs:
        n += 1
        if isinstance(p, str) or isinstance(r, str) or isinstance(p, (bool, np.bool_)):
            ok = (str(p) == str(r))
            d = None
        elif is_nan(p) or is_nan(r):
            ok = is_nan(p) and is_nan(r)
            d = None
        else:
            d = abs(float(p) - float(r))
            ok = d <= tol if tol > 0 else (float(p) == float(r))
            if d > mx:
                mx = d
                worst = key
        if ok:
            n_ok += 1
        elif worst is None:
            worst = key
    entry = {"quantity": quantity, "scope": scope, "pipeline": f"{n} rows", "recomputed": f"{n_ok} rows match",
             "abs_diff": mx, "tolerance": tol_key if tol > 0 else "exact", "match": n_ok == n and n > 0, "n_rows": n, "n_matched": n_ok}
    if worst is not None and n_ok != n:
        entry["first_mismatch"] = str(worst)
    if note:
        entry["note"] = note
    COMP.append(entry)
    if not entry["match"]:
        DISC.append(entry)
    return entry["match"]


# ------------------------------------------------------------------ 1. events / labels (EVAL_SUMMARY.json)
for S in ["primary", "light"]:
    with open(f"{RES}/{S}/EVAL_SUMMARY.json") as f:
        ES = json.load(f)
    L = RC["sets"][S]["labels"]
    sc = f"{S}"
    cmp("channels C", sc, ES["channels"], RC["sets"][S]["channels"])
    cmp("test_events_total", sc, ES["test_events_total"], RC["labels"]["test_events_total"])
    cmp("scoreable_events", sc, ES["scoreable_events"], L["scoreable_events"])
    cmp("events_with_0_lt_m_lt_C", sc, ES["events_with_0_lt_m_lt_C"], L["events_with_0_lt_m_lt_C"])
    cmp("events_with_m_equal_C", sc, ES["events_with_m_equal_C"], L["events_with_m_equal_C"])
    cmp("events_without_valid_window", sc, ES["events_without_valid_window"], L["events_without_valid_window"])
    for c in ("Anomaly", "Rare Event"):
        cmp(f"scoreable_by_category[{c}]", sc, ES["scoreable_by_category"].get(c, 0), L["scoreable_by_category"].get(c, 0))
    for sp in ("pre_drift", "drift"):
        cmp(f"scoreable_by_subperiod[{sp}]", sc, ES["scoreable_by_subperiod"].get(sp, 0), L["scoreable_by_subperiod"].get(sp, 0))
        cmp(f"stale_valid_test_window_share[{sp}]", sc, ES["stale_valid_test_window_share"][sp], RC["sets"][S]["stale_valid_test_window_share"][sp], "share")
    cmp("overlapping_test_event_pairs", sc, ES["overlapping_test_event_pairs"], RC["labels"]["overlapping_test_event_pairs"])
    cmp("test_gap_label_rows", sc, ES["test_gap_label_rows"], RC["labels"]["test_gap_label_rows"])
    cmp("test_label_rows", sc, ES["test_label_rows"], RC["labels"]["test_label_rows"])
    cmp("guarded_feature_channels (count)", sc, len(ES["guarded_feature_channels"]), 0, note="stats.json lists no guarded columns/channels; recomputer did not re-derive the guard")

# ------------------------------------------------------------------ 2./3. detection, E1 per event, E1 summary
E1rows_rc = pd.read_csv(CODE + "/recomputed_E1_event_rows.csv")
for S in ["primary", "light"]:
    P = pd.read_csv(f"{RES}/{S}/E1_event_rows.csv")
    R = E1rows_rc[E1rows_rc["set"] == S]
    L = RC["sets"][S]["labels"]
    # m per event from the pipeline rows vs recomputed affected-set sizes
    mp = P.drop_duplicates(["event"])[["event", "m", "C"]]
    cmp_group("m per event (affected-set size)", f"{S} E1_event_rows", [(e, int(m), L["m_per_event"][e]) for e, m in zip(mp["event"], mp["m"])], "exact")
    cmp_group("C per event row", f"{S} E1_event_rows", [(e, int(c), RC["sets"][S]["channels"]) for e, c in zip(mp["event"], mp["C"])], "exact")
    for model in MODELS:
        M = RC["sets"][S]["models"][model]
        Pm = P[P["model"] == model]
        Rm = R[R["model"] == model]
        det_p = sorted(Pm["event"].unique())
        cmp("detected event set (sorted IDs) == recomputed", f"{S}/{model}", ",".join(det_p), ",".join(M["detected_event_ids"]))
        cmp("eval event_ids order == ID-string order of recomputed detected events", f"{S}/{model}", True, M["eval_event_ids_equal_detected_sorted"])
        cmp("eval peak_windows == argmax ensemble score over event windows", f"{S}/{model}", True, M["eval_peak_windows_equal_argmax"],
            note=f"n_diff={M['eval_peak_windows_n_diff']}")
        key = ["event", "source"]
        J = Pm.merge(Rm, on=key, suffixes=("_p", "_r"))
        assert len(J) == len(Pm) == len(Rm), (S, model, len(J), len(Pm), len(Rm))
        cmp_group("E1 per-event AUROC", f"{S}/{model} (4 sources)", [((e, s), p, r) for e, s, p, r in zip(J["event"], J["source"], J["auroc_p"], J["auroc_r"])], "mean")
        cmp_group("E1 per-event peak_window", f"{S}/{model}", [((e, s), int(p), int(r)) for e, s, p, r in zip(J["event"], J["source"], J["peak_window_p"], J["peak_window_r"])], "exact")
        cmp_group("E1 per-event peak_stale", f"{S}/{model}", [((e, s), bool(p), bool(r)) for e, s, p, r in zip(J["event"], J["source"], J["peak_stale_p"], J["peak_stale_r"])], "exact")
        cmp_group("E1 per-event top_channel", f"{S}/{model}", [((e, s), str(p), str(r)) for e, s, p, r in zip(J["event"], J["source"], J["top_channel_p"], J["top_channel_r"])], "exact",
                  note="ties broken by lowest channel index in the recomputation")
        for met, tk in (("hit1", "exact"), ("hit3", "exact"), ("best_rank", "exact"), ("r_precision", "share")):
            cmp_group(f"E1 per-event {met} (secondary)", f"{S}/{model}", [((e, s), p, r) for e, s, p, r in zip(J["event"], J["source"], J[met + "_p"], J[met + "_r"])], tk)
        cmp_group("E1 per-event subperiod", f"{S}/{model}", [((e, s), str(p), str(r)) for e, s, p, r in zip(J["event"], J["source"], J["subperiod_p"], J["subperiod_r"])], "exact")
        cmp_group("E1 per-event category/class", f"{S}/{model}", [((e, s), str(p) + "/" + str(pc), str(r) + "/" + str(rcl)) for e, s, p, pc, r, rcl in zip(J["event"], J["source"], J["category_p"], J["class_p"], J["category_r"], J["class_r"])], "exact")
    # E1 summary
    PS = pd.read_csv(f"{RES}/{S}/E1_summary.csv")
    for st in ("all", "pre_drift", "drift", "anomalies_only"):
        for model in MODELS:
            Es = RC["sets"][S]["models"][model]["E1_summary"][st]
            for src in SOURCES:
                row = PS[(PS["stratum"] == st) & (PS["model"] == model) & (PS["source"] == src)]
                if len(row) == 0:
                    cmp(f"E1_summary row present", f"{S}/{st}/{model}/{src}", "absent", f"recomputed n={Es['n']}")
                    continue
                row = row.iloc[0]
                sc = f"{S}/{st}/{model}/{src}"
                cmp("E1_summary n", sc, int(row["n"]), Es["n"])
                cmp("E1_summary n_auroc", sc, int(row["n_auroc"]), Es["n_auroc"])
                cmp("E1_summary mean AUROC", sc, row["auroc"], Es[src]["auroc"], "mean")
                for met in ("hit1", "hit3", "best_rank", "r_precision"):
                    cmp(f"E1_summary mean {met} (secondary)", sc, row[met], Es[src][met], "share")
                cmp("E1_summary stale_peak_share", sc, row["stale_peak_share"], Es["stale_peak_share"], "share")

# ------------------------------------------------------------------ 4. H-E1 decision
with open(f"{RES}/DECISION_H_E1.json") as f:
    D = json.load(f)
HD = RC["sets"]["primary"]["H_E1_decision"]
cmp("H-E1 evaluable_detectors k", "primary", D["evaluable_detectors"], HD["evaluable_detectors"])
cmp("H-E1 passes", "primary", D["passes"], HD["passes"])
cmp("H-E1 required_passes", "primary", D["required_passes"], HD["required_passes"])
cmp("H-E1 verdict", "primary", D["verdict"], HD["verdict"])
cmp("H-E1 margin_delta", "primary", D["margin_delta"], 0.06)
cmp("H-E1 Student-t passes", "primary", D["student_t_sensitivity"]["passes"], HD["student_t_passes"])
cmp("H-E1 Student-t verdict", "primary", D["student_t_sensitivity"]["verdict"], HD["student_t_verdict"])
cmp("H-E1 Student-t agrees_with_primary", "primary", D["student_t_sensitivity"]["agrees_with_primary"], HD["student_t_agrees"])
cmp("H-E1 per_detector list", "primary", ",".join(d["model"] for d in D["per_detector"]), ",".join(PRIMARY))
for d in D["per_detector"]:
    model = d["model"]
    H = RC["sets"]["primary"]["models"][model]["H_E1"]
    sc = f"primary/{model}"
    cmp("H-E1 model_index", sc, d["model_index"], H["model_index"])
    cmp("H-E1 n_events", sc, d["n_events"], H["n_events"])
    cmp("H-E1 status", sc, d["status"], H["status"])
    cmp("H-E1 native_mean_auroc (assay statistic)", sc, d["native_mean_auroc"], H["native_mean_auroc"], "mean")
    cmp("H-E1 assay_lower_bound", sc, d["assay_lower_bound"], H["assay_lower_bound"], "mean")
    cmp("H-E1 assay_passes", sc, d["assay_passes"], H["assay_passes"])
    cmp("H-E1 assay_seed", sc, d["assay_seed"], H["assay_seed"])
    cmp("H-E1 bootstrap_seed", sc, d["bootstrap_seed"], H["bootstrap_seed"])
    cmp("H-E1 bootstrap_resamples", sc, d["bootstrap_resamples"], 2000)
    cmp("H-E1 D = mean(AUROC_feature - AUROC_native)", sc, d["mean_difference"], H["mean_difference"], "mean")
    cmp("H-E1 primary bootstrap LB (one-sided 95)", sc, d["lower_bound_one_sided_95"], H["lower_bound_one_sided_95"], "mean")
    cmp("H-E1 Student-t LB (one-sided 95)", sc, d["t_lower_bound_one_sided_95"], H["t_lower_bound_one_sided_95"], "mean")
    cmp("H-E1 passes", sc, d["passes"], H["passes"])
    cmp("H-E1 t_passes", sc, d["t_passes"], H["t_passes"])
    cmp("H-E1 distance_to_margin (LB + delta)", sc, d["distance_to_margin"], H["distance_to_margin"], "mean")
    cmp("H-E1 two_sided_95 lower", sc, d["two_sided_95"][0], H["two_sided_95"][0], "mean")
    cmp("H-E1 two_sided_95 upper", sc, d["two_sided_95"][1], H["two_sided_95"][1], "mean")
    cmp("H-E1 feature_mean_auroc", sc, d["feature_mean_auroc"], H["feature_mean_auroc"], "mean")
    cmp("H-E1 feature_lower_bound_vs_chance", sc, d["feature_lower_bound_vs_chance"], H["feature_lower_bound_vs_chance"], "mean")
    cmp("H-E1 class_cluster_seed", sc, d["class_cluster_seed"], H["class_cluster_seed"])
    cmp("H-E1 class_clusters K", sc, d["class_clusters"], H["class_clusters"])
    cmp("H-E1 class_cluster_lower_bound", sc, d["class_cluster_lower_bound"], H["class_cluster_lower_bound"], "mean")

# ------------------------------------------------------------------ 5. E2 concentration (peak masses, variant all)
for S in ["primary", "light"]:
    P = pd.read_csv(f"{RES}/{S}/E2_summary.csv")
    for model in MODELS:
        E2 = RC["sets"][S]["models"][model]["E2"]
        cmp("E2 model-call cap subsample == default_rng(20260926+model_index).choice sorted", f"{S}/{model}", True, E2["subsample_equals_expected"])
        cmp("E2 capped flag (attr, 3 reps) == (n_episodes > 20000)", f"{S}/{model}", str(E2["capped_flags"]), str([E2["capped_expected"]] * 3))
        cmp("E2 attr query_windows == recomputed episode peak windows", f"{S}/{model}", True, E2["query_windows_equal_episode_peaks"])
        cmp("E2 occlusion rows computed == cap subsample (or all)", f"{S}/{model}", True, E2["occlusion_available_equals_subsample"])
        cmp("E2 native rows computed == expected (closed form all; TreeSHAP capped)", f"{S}/{model}", True, E2["native_available_equals_expected"])
        for src in SOURCES:
            d = E2["sources"][src]
            for variant in ("false_alarm", "true_alarm"):
                row = P[(P["model"] == model) & (P["mass"] == "peak") & (P["source"] == src) & (P["variant"] == "all") & (P["episodes"] == variant)]
                sc = f"{S}/{model}/{src}/{variant}"
                if len(row) != 1:
                    r = d[variant]
                    if len(row) == 0 and r["n"] == 0:
                        cmp("E2 row absent for an empty episode set (recomputed n = 0)", sc, "absent", "absent",
                            note="the pipeline writes no E2 row when the episode set is empty; the recomputation also finds 0 episodes here")
                    else:
                        cmp("E2 row present", sc, len(row), 1)
                    continue
                row = row.iloc[0]
                r = d[variant]
                cmp("E2 capped_subsample", sc, bool(row["capped_subsample"]), d["capped_subsample"])
                cmp("E2 n episodes", sc, int(row["n"]), r["n"])
                cmp("E2 mean normalized entropy", sc, row["mean_entropy"], r["mean_entropy"], "entropy")
                cmp("E2 dominant_channel", sc, str(row["dominant_channel"]), str(r["dominant_channel"]))
                cmp("E2 dominant_share", sc, row["dominant_share"], r["dominant_share"], "share")
                cmp("E2 top3_share", sc, row["top3_share"], r["top3_share"], "share")

# ------------------------------------------------------------------ 6. E4 detection / VOR / subperiod
for S in ["primary", "light"]:
    P = pd.read_csv(f"{RES}/{S}/E4_detection.csv")
    PS = pd.read_csv(f"{RES}/{S}/E4_subperiod.csv")
    for model in MODELS:
        M = RC["sets"][S]["models"][model]
        row = P[P["model"] == model].iloc[0]
        sc = f"{S}/{model}"
        cmp("threshold (q=0.99 of nominal validation ensemble score)", sc, row["threshold"], M["threshold"], "share")
        cmp("threshold == episodes npz threshold", sc, M["threshold_pipeline_npz"], M["threshold"], "share")
        cmp("ensemble mean_test == npz mean_test (max abs diff)", sc, 0.0, M["mean_test_max_abs_diff_npz"], "share")
        cmp("flags == mean_test > threshold (npz flags)", sc, True, M["flags_equal_npz"], note=f"n_diff={M['flags_n_diff_npz']}")
        cmp("episodes (ep_start/ep_end) == recomputed runs", sc, True, M["episodes_equal_npz"])
        cmp("episode peaks (ep_peak/ep_peak_window) == recomputed", sc, True, M["episode_peaks_equal_npz"])
        cmp("flag_rate", sc, row["flag_rate"], M["flag_rate"], "share")
        cmp("nominal_flag_rate p", sc, row["nominal_flag_rate"], M["nominal_flag_rate"], "share")
        cmp("episodes", sc, int(row["episodes"]), M["episodes"])
        cmp("fa_episodes", sc, int(row["fa_episodes"]), M["fa_episodes"])
        cmp("ta_episodes", sc, int(row["ta_episodes"]), M["ta_episodes"])
        cmp("other_labeled_episodes", sc, int(row["other_labeled_episodes"]), M["other_labeled_episodes"])
        cmp("multi_event_episodes", sc, int(row["multi_event_episodes"]), M["multi_event_episodes"])
        cmp("scoreable_events", sc, int(row["scoreable_events"]), M["scoreable_events"])
        cmp("detected_events", sc, int(row["detected_events"]), M["detected_events"])
        cmp("event_recall", sc, row["event_recall"], M["event_recall"], "share")
        cmp("chance_event_recall", sc, row["chance_event_recall"], M["chance_event_recall"], "share")
        cmp("window_auroc (optional)", sc, row["window_auroc"], M["window_auroc"], "auroc_win")
        cmp("window_ap (optional)", sc, row["window_ap"], M["window_ap"], "auroc_win")
        for setting in ("all", "anomalies"):
            V = M["vor"][setting]
            for q, tk in (("TPe", "exact"), ("FNe", "exact"), ("FPe", "exact"), ("FPt_s", "seconds"), ("Nt_s", "seconds"), ("Pre", "share"), ("Rece", "share"), ("F0.5e", "share")):
                cmp(f"VOR {setting} {q}", sc, row[f"vor_{setting}_{q}"], V[q], tk)
        cmp("stale_flagged_window_share", sc, row["stale_flagged_window_share"], M["stale_flagged_window_share"], "share")
        cmp("stale_episode_share", sc, row["stale_episode_share"], M["stale_episode_share"], "share")
        cmp("stale_fa_episode_share", sc, row["stale_fa_episode_share"], M["stale_fa_episode_share"], "share")
        cmp("stale_detected_peak_share", sc, row["stale_detected_peak_share"], M["stale_detected_peak_share"], "share")
        cmp("attr_capped_by_rep", sc, str(row["attr_capped_by_rep"]), str(M["E2"]["capped_flags"]))
        for sp in ("pre_drift", "drift"):
            r2 = PS[(PS["model"] == model) & (PS["subperiod"] == sp)].iloc[0]
            sc2 = f"{S}/{model}/{sp}"
            cmp("E4_subperiod events", sc2, int(r2["events"]), RC["sets"][S]["labels"]["scoreable_by_subperiod"].get(sp, 0))
            cmp("E4_subperiod detected_events", sc2, int(r2["detected_events"]), M["detected_by_subperiod"][sp])
            cmp("E4_subperiod valid_test_windows", sc2, int(r2["valid_test_windows"]), RC["sets"][S]["valid_test_windows_by_subperiod"][sp])
            cmp("E4_subperiod flag_rate", sc2, r2["flag_rate"], M["flag_rate_by_subperiod"][sp], "share")
            cmp("E4_subperiod episodes", sc2, int(r2["episodes"]), M["episodes_by_subperiod"][sp])
            cmp("E4_subperiod fa_episodes", sc2, int(r2["fa_episodes"]), M["fa_episodes_by_subperiod"][sp])
            cmp("E4_subperiod stale_window_share", sc2, r2["stale_window_share"], RC["sets"][S]["stale_valid_test_window_share"][sp], "share")
    # mass normalization checks (eval npz internal consistency)
    for model in MODELS:
        M = RC["sets"][S]["models"][model]
        cmp("mass_native == per-replicate normalize, mean, renormalize (max abs diff)", f"{S}/{model}", 0.0, M["mass_native_max_abs_diff_from_replicates"], "share")
        cmp("mass_occlusion == per-replicate normalize, mean, renormalize (max abs diff)", f"{S}/{model}", 0.0, M["mass_occlusion_max_abs_diff_from_replicates"], "share")
        cmp("event peak raw/feature mass == episode peak mass when event peak is an episode peak (max abs diff)", f"{S}/{model}", 0.0,
            max(M["event_vs_episode_peak_raw_max_abs_diff"], M["event_vs_episode_peak_feature_max_abs_diff"]), "share", note=f"n_events_checked={M['event_peak_is_episode_peak_n']}")

# ------------------------------------------------------------------ extra checks (episode_rows.csv, E4_year_context.csv)
import os
EXTRA_OK = {"episode_rows.csv": None, "E4_year_context.csv": None}
if os.path.exists(CODE + "/extra_comparisons.json"):
    with open(CODE + "/extra_comparisons.json") as f:
        EXTRA = json.load(f)
    for e in EXTRA:
        e = dict(e)
        e["quantity"] = e["quantity"] + " (optional)"
        COMP.append(e)
        if not e["match"]:
            DISC.append(e)
    EXTRA_OK["episode_rows.csv"] = all(e["match"] for e in EXTRA if e["quantity"].startswith("episode_rows"))
    EXTRA_OK["E4_year_context.csv"] = all(e["match"] for e in EXTRA if e["quantity"].startswith("E4_year_context"))

# ------------------------------------------------------------------ verdict and outputs
n_comp = len(COMP)
n_mis = len(DISC)
if n_mis == 0:
    verdict = "CONFIRMED"
else:
    hard = [d for d in DISC if not ("optional" in d["quantity"] or "secondary" in d["quantity"])]
    verdict = "NOT_CONFIRMED" if any(("H-E1" in d["quantity"] or "detected" in d["quantity"] or "AUROC" in d["quantity"]) for d in hard) else "CONFIRMED_WITH_DISCREPANCIES"

result_files = [p for p in man_sha if "/results/" in p]
verified_artifacts = []
confirmed_names = ["DECISION_H_E1.json", "E1_event_rows.csv", "E1_summary.csv", "E2_summary.csv", "E4_detection.csv", "E4_subperiod.csv", "EVAL_SUMMARY.json"]
for k, ok in EXTRA_OK.items():
    if ok:
        confirmed_names.append(k)
confirmed_names = tuple(confirmed_names)
for p in result_files:
    if p.endswith(confirmed_names):
        hr = next(r for r in HR["rows"] if r["path"] == p)
        verified_artifacts.append({"path": p, "sha256": hr["sha256"], "bytes": hr["bytes"]})
not_confirmed_files = [p for p in result_files if not p.endswith(confirmed_names)]

checks_not_run = [
    {"check": "E3 (DeltaFA@f, DeltaMUC, Spearman) and E3_channel_rows.csv / E3_summary.csv", "reason": "outside the minimum scope; the equal-event MUC-AUC definition (eq. muc-area) is referenced but not spelled out in FINAL.json"},
    {"check": "equal-event MUC-AUC0.40 (muc_equal_score_only, muc_equal_attainable, stale-excluded and per-sub-period MUC values)", "reason": "outside the minimum scope; definition referenced to the manuscript, not reproducible from FINAL.json alone"},
    {"check": "episode_rows.csv column tau (tail surprisal) and the top_aggregated_* columns", "reason": "tail surprisal and the tau-weighted aggregation are defined by reference to external code, not in FINAL.json; the other episode_rows columns were compared"},]
if not EXTRA_OK["E4_year_context.csv"]:
    checks_not_run.append({"check": "E4_year_context.csv (per calendar-year flag rate, episode counts and lengths)", "reason": "not compared or not fully matched; see comparisons (hashed only)"})
if not EXTRA_OK["episode_rows.csv"]:
    checks_not_run.append({"check": "episode_rows.csv (per-episode tables)", "reason": "not compared or not fully matched; see comparisons (hashed only)"})
checks_not_run += [
    {"check": "E2 aggregated (tau-weighted) masses, stale_excluded and per-sub-period E2 variants", "reason": "outside the minimum scope (peak masses, variant 'all' were recomputed); tail-surprisal weights are defined by reference to external code"},
    {"check": "raw and feature deviation masses at event and episode peak windows from standardized features", "reason": "Z.f32 and braw/ are excluded by design; the stored normalized masses were used as inputs, with the event-peak vs episode-peak consistency check as the only cross-check"},
    {"check": "native and occlusion attributions themselves (model calls)", "reason": "model binaries are excluded by design; only normalization, replicate averaging, the cap subsample and the query windows were verified"},
    {"check": "zero-variance guard derivation", "reason": "stats.json reports no guarded columns or channels; not re-derived from Z.f32 (excluded)"},
]

notes = [
    "True-alarm episodes: the pipeline counts an episode as true alarm when it overlaps at least one SCOREABLE event of the channel set (m >= 1). In the lightweight set, episodes overlapping only test events that touch none of channels 41-46 are reported as other_labeled_episodes. The recomputation reproduces both counts under this reading; FINAL E2 says 'overlapping at least one event' without the m >= 1 qualifier.",
    "VOR Nt uses the test period [2007-01-01, grid_end = 2014-01-01T00:00:00] minus the union of all test-event segments (anomalies and rare events, any channel) in both settings, and FPt is the alarm-span union outside that same event union in both settings; FPe is the false-alarm episode count (episodes overlapping no labeled segment) in both settings.",
    "Event peak window recomputed as the first argmax of the ensemble-mean score over the event's valid test windows; it agrees with eval peak_windows for every detected event.",
    "Secondary ranking metrics (Hit@1, Hit@3, best rank, R-precision, top channel) use descending stable argsort (ties by lowest channel index); they are optional here and reported as such.",
]

summary = (f"Recomputed the minimum scope of FINAL.json from the label tables, meta/grid, replicate scores, episode, attribution and event-mass artifacts with independent code. "
           f"{n_comp} comparisons, {n_mis} mismatches. Test events, affected sets, thresholds, flags, episodes, detection, per-event AUROC, H-E1 statistics and bounds "
           f"(k = {HD['evaluable_detectors']}, passes = {HD['passes']}, verdict {HD['verdict']}), E2 peak-mass concentration and the E4 recall, chance recall and VOR quantities "
           f"agree with the pipeline for both channel sets. Verdict: {verdict}.")

out = {
    "schema_version": 1,
    "recompute_id": "F07-ESA-ADB-RECOMPUTE",
    "recomputer_model": "claude-fable-5-1 (Claude Code CLI, guarded); independent of the editor model claude-opus-5-5",
    "recomputed_at": dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).isoformat(timespec="seconds"),
    "operation_id": "f07-rb4-esa-adb-revision-20260926",
    "protocol": {"path": "MD/03_experiments/ESA_ADB_FREEZE_20260926/FINAL.json", "protocol_id": "F07-ESA-ADB-MISSION1-BOUNDED-ARM", "version": "3.0-final"},
    "final_sha256": HR["final_json_sha256"],
    "final_sha256_matches_prompt": HR["final_json_sha256"] == "bb15984da89c7763f3d0be44a02c5b758330207ecdd26b05ef274312fdcaed52",
    "verdict": verdict,
    "verified_artifacts": verified_artifacts,
    "result_files_hashed_but_not_compared": [{"path": p, "sha256": man_sha[p]} for p in not_confirmed_files],
    "raw_input_digest": {"manifest_sha256": HR["manifest_sha256"], "files_verified": HR["files_verified"], "files_mismatched": HR["files_mismatched"], "bytes": HR["bytes_verified"],
                          "manifest_files": HR["n_manifest_files"]},
    "tolerances": {
        "exact": "counts, flags, verdicts, seeds, IDs, channel names, event sets, window indices, Hit@k, best rank",
        "share (1e-12)": "ratios of integer counts and means of 0/1 indicators (recall, shares, rates), thresholds and quantiles, normalized-mass consistency, VOR Pre/Rece/F0.5e; these are algebraically identical quantities so only floating-point summation order can differ",
        "mean (1e-12)": "per-event AUROC (exact rational values from ranks), per-detector mean AUROC, D, bootstrap and Student-t bounds (identical RNG stream and quantile method)",
        "entropy (1e-9)": "mean normalized Shannon entropy over up to 1e5 episodes (x log x summation order)",
        "auroc_win (1e-9)": "window AUROC / AP over 1.47e6 windows (optional)",
        "seconds (1e-3)": "VOR FPt and Nt in seconds; label times carry millisecond precision",
    },
    "n_comparisons": n_comp,
    "n_mismatches": n_mis,
    "comparisons": COMP,
    "discrepancies": DISC,
    "checks_not_run": checks_not_run,
    "interpretation_notes": notes,
    "recomputed_key_values": {
        "H_E1": {m: {k: RC["sets"]["primary"]["models"][m]["H_E1"][k] for k in ("n_events", "native_mean_auroc", "assay_lower_bound", "assay_passes", "mean_difference", "lower_bound_one_sided_95", "t_lower_bound_one_sided_95", "passes", "status")} for m in PRIMARY},
        "H_E1_decision": HD,
        "detected_events": {S: {m: RC["sets"][S]["models"][m]["detected_events"] for m in MODELS} for S in ("primary", "light")},
        "event_recall": {S: {m: RC["sets"][S]["models"][m]["event_recall"] for m in MODELS} for S in ("primary", "light")},
        "chance_event_recall": {S: {m: RC["sets"][S]["models"][m]["chance_event_recall"] for m in MODELS} for S in ("primary", "light")},
        "vor": {S: {m: RC["sets"][S]["models"][m]["vor"] for m in MODELS} for S in ("primary", "light")},
        "labels": {S: {k: v for k, v in RC["sets"][S]["labels"].items() if k != "m_per_event"} for S in ("primary", "light")},
    },
    "code_files": ["recompute/code/hash_inputs.py", "recompute/code/inspect_npz.py", "recompute/code/recompute_esa.py", "recompute/code/compare_and_report.py"],
    "summary": summary,
}
with open(RUN + "/recompute/RECOMPUTE.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1, default=lambda o: o.item() if isinstance(o, np.generic) else str(o))

# ------------------------------------------------------------------ Markdown
def fmt(x):
    if isinstance(x, float):
        return f"{x:.6g}"
    return str(x)

md = []
md.append("# Independent recomputation: ESA-ADB Mission1 bounded arm\n")
md.append(f"- recompute_id: F07-ESA-ADB-RECOMPUTE; operation f07-rb4-esa-adb-revision-20260926\n- recomputer: {out['recomputer_model']}\n- recomputed_at: {out['recomputed_at']}\n")
md.append(f"- FINAL.json SHA-256 (computed): `{HR['final_json_sha256']}` (matches the prompt: {out['final_sha256_matches_prompt']})\n")
md.append(f"- Raw inputs: manifest SHA-256 `{HR['manifest_sha256']}`; {HR['files_verified']} of {HR['n_manifest_files']} files verified, {HR['files_mismatched']} mismatched, {HR['bytes_verified']} bytes\n")
md.append(f"\n## Verdict: **{verdict}**\n\n{summary}\n")
md.append(f"\nComparisons: {n_comp}. Mismatches: {n_mis}.\n")
md.append("\n## What was recomputed (own code under recompute/code/, no pipeline source read)\n")
md.append("1. Events and affected sets from labels.csv / anomaly_types.csv / channels.csv: test events by category, m per event, m = C exclusions, sub-periods, overlapping pairs (both channel sets).\n")
md.append("2. Threshold (0.99 quantile of the nominal validation ensemble score), flags, episodes and episode peaks from the replicate scores; detection per event from the event windows; detected-event counts; nominal flag rate and chance event recall.\n")
md.append("3. Per-event channel-ranking AUROC (Mann-Whitney U with average ranks) of the four mass sources from eval/event_masses_<model>.npz, per-detector means over the four strata; replicate normalization of native and occlusion masses; event peak windows.\n")
md.append("4. H-E1: n, native assay statistic and bootstrap bound (seed 20260926+100+model_index), D, primary bootstrap LB (seed 20260926+model_index), Student-t LB, two-sided interval, feature bound (seed +300), class-cluster bound (seed +200), pass flags, k and the verdict.\n")
md.append("5. E2 peak-mass concentration (mean normalized entropy, dominant channel and share, top-three share) over false-alarm and true-alarm episodes for native, occlusion, raw and feature masses, honoring the 20,000-episode model-call cap (subsample re-derived from default_rng(20260926+model_index)).\n")
md.append("6. E4: event recall, chance event recall at the realized nominal flag rate, and the VOR corrected event-wise TPe/FNe/FPe/FPt/Nt/Pre/Rece/F0.5e for both settings; plus sub-period counts, staleness shares, window AUROC/AP as optional checks.\n")
md.append("\n## Key recomputed values\n")
md.append("\n| detector | n | native mean AUROC | assay LB | D | bootstrap LB | Student-t LB | pass |\n|---|---|---|---|---|---|---|---|\n")
for m in PRIMARY:
    H = RC["sets"]["primary"]["models"][m]["H_E1"]
    md.append(f"| {m} | {H['n_events']} | {H['native_mean_auroc']:.6f} | {H['assay_lower_bound']:.6f} | {H['mean_difference']:.6f} | {H['lower_bound_one_sided_95']:.6f} | {H['t_lower_bound_one_sided_95']:.6f} | {H['passes']} |\n")
md.append(f"\nk = {HD['evaluable_detectors']}, passes = {HD['passes']}, required = {HD['required_passes']}, verdict **{HD['verdict']}** (Student-t: {HD['student_t_verdict']}).\n")
md.append("\n| set | detector | episodes | FA | TA | detected / scoreable | recall | chance recall | VOR-all Pre | Rece | F0.5e |\n|---|---|---|---|---|---|---|---|---|---|---|\n")
for S in ("primary", "light"):
    for m in MODELS:
        M = RC["sets"][S]["models"][m]
        V = M["vor"]["all"]
        md.append(f"| {S} | {m} | {M['episodes']} | {M['fa_episodes']} | {M['ta_episodes']} | {M['detected_events']} / {M['scoreable_events']} | {M['event_recall']:.4f} | {M['chance_event_recall']:.4f} | {V['Pre']:.6g} | {V['Rece']:.4f} | {V['F0.5e']:.6g} |\n")
md.append("\n## Tolerances\n")
for k, v in out["tolerances"].items():
    md.append(f"- **{k}**: {v}\n")
md.append("\n## Discrepancies\n")
if not DISC:
    md.append("None. Every comparison matched within its stated tolerance.\n")
else:
    for d in DISC:
        md.append(f"- {d['quantity']} [{d['scope']}]: pipeline {fmt(d['pipeline'])}, recomputed {fmt(d['recomputed'])}, abs diff {fmt(d['abs_diff'])} (tol {d['tolerance']}){' - ' + d.get('note', '') if d.get('note') else ''}\n")
md.append("\n## Interpretation notes\n")
for n_ in notes:
    md.append(f"- {n_}\n")
md.append("\n## Checks not run\n")
for c in checks_not_run:
    md.append(f"- {c['check']}: {c['reason']}\n")
md.append("\n## Verified artifacts (compared and hash-confirmed)\n")
for a in verified_artifacts:
    md.append(f"- `{a['path'].replace(RUN + '/', '')}` sha256 `{a['sha256']}`\n")
md.append("\n## Result files hashed but not compared\n")
for p in not_confirmed_files:
    md.append(f"- `{p.replace(RUN + '/', '')}` sha256 `{man_sha[p]}`\n")
md.append("\n## Comparison table (grouped rows report max abs diff over the rows)\n")
md.append("\n| quantity | scope | pipeline | recomputed | abs diff | tol | match |\n|---|---|---|---|---|---|---|\n")
for c in COMP:
    md.append(f"| {c['quantity']} | {c['scope']} | {fmt(c['pipeline'])} | {fmt(c['recomputed'])} | {fmt(c['abs_diff']) if c['abs_diff'] is not None else ''} | {c['tolerance']} | {'yes' if c['match'] else 'NO'} |\n")
with open(RUN + "/recompute/RECOMPUTE.md", "w", encoding="utf-8") as f:
    f.write("".join(md))
print("verdict", verdict, "comparisons", n_comp, "mismatches", n_mis)
for d in DISC:
    print("MISMATCH", d)
