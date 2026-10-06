"""Regenerate the model-free salience comparison (manuscript Table 8, tab:modelfree-salience) without refitting.

Date/time: 2026-09-26 20:23 +03:00; Tool: Cowork-Claude; Model: claude-opus-5-5;
Operation ID: f07-rb4-esa-adb-revision-20260926 (finding RB4-S05).

Run from code/ after the five-seed synthetic experiment (REPRODUCE.md: telemetry_generator.py for seeds 0-4 and
driver.sh), which leaves ../data/telemetry_seed<s>.npz and ../ckpt/model_seed<s>_<model>.npz. Nothing is refitted:
the script reads the saved replicate attributions, the saved mean test scores and the generated telemetry.

For every detected event of every seed and detector, on the event's peak window (the window of maximal mean test
score among the windows overlapping the event, as in run_unit.py):
  native  = replicate mean of the saved native channel attribution (att_nat);
  feature = sum over the four window features of each channel of the absolute train-standardized feature value;
  raw     = window mean of the absolute train-standardized sample value of each channel (train mean and population
            standard deviation of the training samples).
Hit@1, Hit@3 and the rank of the primary channel follow run_unit.attr_eval (order = argsort(mass)[::-1]; a hit is the
primary or, for two-channel events, the secondary channel). Values are means over seeds of per-seed means.
Positive control: the native per-event ranks and hits must equal results/raw/model_seed<s>_<model>.json exactly.
Output: ../results/table8_modelfree_salience.csv (table layout) and ../results/table8_modelfree_salience_seed_rows.csv.
"""
import csv
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import NCH, NFEAT_PER_CH, W, window_features, windows_of_event  # noqa: E402

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
MODELS = ["lr", "dtree", "iforest", "hgb", "pca", "ae"]
SEEDS = [0, 1, 2, 3, 4]
SOURCES = ["native", "feature", "raw"]


def rank_hits(mass, event):
    order = np.argsort(mass)[::-1]
    rank = int(np.where(order == event["ch"])[0][0]) + 1
    ok = {event["ch"]} | ({event["sec"]} if event["sec"] >= 0 else set())
    return int(order[0] in ok), int(len(ok & set(order[:3].tolist())) > 0), rank


def main():
    seed_rows = []
    mix = {"single_channel": 0, "two_channel": 0}
    for seed in SEEDS:
        d = np.load(os.path.join(BASE, "data", f"telemetry_seed{seed}.npz"))
        events = json.loads(str(d["ev_te"]))
        Xtr, Xte = d["Xtr"], d["Xte"]
        Ftr, _ = window_features(Xtr)
        Fte, Ste = window_features(Xte)
        Zte = (Fte - Ftr.mean(0)) / (Ftr.std(0) + 1e-9)  # the standardization of run_unit.unit_feat
        rmu, rsd = Xtr.mean(0), Xtr.std(0)
        for model in MODELS:
            z = np.load(os.path.join(BASE, "ckpt", f"model_seed{seed}_{model}.npz"))
            with open(os.path.join(BASE, "results", "raw", f"model_seed{seed}_{model}.json"), encoding="utf-8") as fh:
                published = {r["k"]: r for r in json.load(fh)["attr_native"]}
            det = np.flatnonzero(z["det"])
            assert sorted(published) == det.tolist(), (seed, model, "detected events differ from the published rows")
            vals = {s: [] for s in SOURCES}
            for k in det:
                e = events[k]
                wi = windows_of_event(Ste, e)
                peak = int(wi[np.argmax(z["ms_te"][wi])])
                start = int(Ste[peak])
                masses = {"native": np.nanmean(z["att_nat"][:, k], 0),
                          "feature": np.abs(Zte[peak]).reshape(NFEAT_PER_CH, NCH).sum(0),
                          "raw": np.abs((Xte[start:start + W] - rmu) / rsd).mean(0)}
                for s in SOURCES:
                    vals[s].append(rank_hits(masses[s], e))
                h1, h3, rk = vals["native"][-1]
                p = published[int(k)]
                assert (h1, h3, rk) == (p["hit1"], p["hit3"], p["rank"]), (seed, model, int(k), "native control failed")
                mix["two_channel" if e["sec"] >= 0 else "single_channel"] += 1
            for s in SOURCES:
                a = np.asarray(vals[s], dtype=float)
                seed_rows.append({"seed": seed, "model": model, "source": s, "n_detected": len(a),
                                  "hit1": a[:, 0].mean(), "hit3": a[:, 1].mean(), "primary_rank": a[:, 2].mean()})
    out = os.path.join(BASE, "results")
    with open(os.path.join(out, "table8_modelfree_salience_seed_rows.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(seed_rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(seed_rows)
    table = []
    for model in MODELS:
        row = {"model": model}
        for metric in ("hit1", "hit3", "primary_rank"):
            for s in SOURCES:
                row[f"{metric}_{s}"] = float(np.mean([r[metric] for r in seed_rows if r["model"] == model
                                                      and r["source"] == s]))
        table.append(row)
    n1, n2 = mix["single_channel"], mix["two_channel"]
    chance = {"model": "chance", "hit1_native": (n1 * 1 / NCH + n2 * 2 / NCH) / (n1 + n2),
              "hit3_native": (n1 * 3 / NCH + n2 * (1 - (NCH - 2) * (NCH - 3) * (NCH - 4) / (NCH * (NCH - 1) * (NCH - 2))))
              / (n1 + n2), "primary_rank_native": (NCH + 1) / 2}
    with open(os.path.join(out, "table8_modelfree_salience.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(table[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(table)
        w.writerow({k: chance.get(k, "") for k in table[0]})
    print(f"native control passed on every detected event; event mix {n1} single-channel, {n2} two-channel")
    for row in table:
        print(row["model"], " ".join(f"{row[f'{m}_{s}']:.4f}" for m in ("hit1", "hit3", "primary_rank") for s in SOURCES))
    print("chance", f"{chance['hit1_native']:.4f} {chance['hit3_native']:.4f} {chance['primary_rank_native']:.2f}")


if __name__ == "__main__":
    main()
