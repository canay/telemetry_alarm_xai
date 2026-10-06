"""Recompute the post hoc mechanism table (manuscript Table 13, tab:mechanism) from released policy inputs.

Date/time: 2026-09-26 20:28 +03:00; Tool: Cowork-Claude; Model: claude-opus-5-5
Operation ID: f07-rb4-esa-adb-revision-20260926 (finding RB4-S05)
Public consumer, separate from the frozen producer; no model fit, no telemetry, no policy evaluation.

Extract all four release assets to one directory and pass its run/ subdirectory as --run-dir (the option may be
repeated when the seeds lie under several extracted roots). Every policy_inputs.json and evaluation_key.json is checked
against PUBLIC_RESULTS_MANIFEST.json before it is read. For the PCA and autoencoder queues of all 40 seeds and each of
the four channel masses (raw deviation, feature deviation, native explanation, occlusion reference):
  entropy     = pooled mean over all episodes of the normalized Shannon entropy H(m) / ln 12 (0 log 0 = 0);
  load share  = percentage of false-alarm episodes whose largest mass component is load current (channel index 1);
  multiplier  = (m . c) / mean(c), the channel-informed policy factor, pooled separately over false-alarm and
                true-alarm episodes, for the platform-survival and payload-first profiles of policy_api.py.
An episode is a true alarm when the evaluation key links it to at least one event and a false alarm otherwise.
Means are pooled over episodes (episode-weighted), not means of per-seed means.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import math
import sys

import numpy as np

POLICY_API_SHA256 = "ea99327a1601d900ffdb9830f612bee8502f0699c30dc38680f7c2ff4a744e0c"
SEEDS = range(1000, 1040)
DETECTORS = ("pca", "ae")
MASSES = (("raw_nominal_deviation", "Raw deviation"), ("feature_nominal_deviation", "Feature deviation"),
          ("native_mass", "Native explanation"), ("occlusion_mass", "Occlusion reference"))
LOAD = 1


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def locate(run_dirs, relative):
    hits = [d / relative for d in run_dirs if (d / relative).is_file()]
    if len(hits) != 1:
        raise ValueError(f"{relative}: found {len(hits)} copies under --run-dir")
    return hits[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, action="append", required=True)
    parser.add_argument("--package-dir", type=Path,
                        default=Path(__file__).resolve().parents[1] / "results" / "f07-fresh-mta-20260920")
    parser.add_argument("--output", type=Path, help="optional new CSV; an existing file is never overwritten")
    args = parser.parse_args()
    package = args.package_dir.resolve()
    api = package / "code_snapshot/experiments/2026-09-05_codex_local_fresh_driver/code/policy_api.py"
    if sha(api) != POLICY_API_SHA256:
        raise ValueError("frozen policy_api.py hash mismatch")
    sys.path.insert(0, str(api.parent))
    import policy_api as PA
    profiles = {"platform": np.asarray(PA.PLATFORM, dtype=np.float64), "payload": np.asarray(PA.PAYLOAD, dtype=np.float64)}
    manifest = json.loads((package / "PUBLIC_RESULTS_MANIFEST.json").read_bytes())
    indexed = {r["path"]: r for r in manifest["scientific_members"]}
    acc = {}
    for seed in SEEDS:
        docs = {}
        for name in ("policy_inputs.json", "evaluation_key.json"):
            relative = f"policy/seed{seed}/{name}"
            p = locate(args.run_dir, relative)
            r = indexed[relative]
            if sha(p) != r["sha256"] or p.stat().st_size != r["size_bytes"]:
                raise ValueError(f"released input digest/size mismatch: {relative}")
            docs[name] = json.loads(p.read_bytes())
        pi, ek = docs["policy_inputs.json"], docs["evaluation_key.json"]
        if pi["seed"] != seed or ek["seed"] != seed:
            raise ValueError(f"seed identity mismatch: {seed}")
        for det in DETECTORS:
            eps = pi["models"][det]
            keyed = ek["models"][det]
            uids = [e["episode_uid"] for e in eps]
            if len(set(uids)) != len(uids) or set(uids) != set(keyed):
                raise ValueError(f"episode identity mismatch: seed {seed} {det}")
            true = np.asarray([len(keyed[u]) > 0 for u in uids], dtype=bool)
            for key, _ in MASSES:
                m = np.asarray([e[key] for e in eps], dtype=np.float64).reshape(len(eps), 12)
                if not (np.isfinite(m).all() and (m >= 0).all() and np.allclose(m.sum(axis=1), 1.0, atol=1e-8)):
                    raise ValueError(f"mass is not a probability vector: seed {seed} {det} {key}")
                with np.errstate(divide="ignore", invalid="ignore"):
                    h = -np.where(m > 0, m * np.log(m), 0.0).sum(axis=1) / math.log(12)
                a = acc.setdefault((det, key), {"h": 0.0, "n": 0, "load_fa": 0, "n_fa": 0, "n_ta": 0,
                                                **{f"{p}_{s}": 0.0 for p in profiles for s in ("fa", "ta")}})
                a["h"] += float(h.sum())
                a["n"] += len(eps)
                a["load_fa"] += int((np.argmax(m, axis=1) == LOAD)[~true].sum())
                a["n_fa"] += int((~true).sum())
                a["n_ta"] += int(true.sum())
                for pname, c in profiles.items():
                    mult = (m @ c) / c.mean()
                    a[f"{pname}_fa"] += float(mult[~true].sum())
                    a[f"{pname}_ta"] += float(mult[true].sum())
    rows = []
    for det in DETECTORS:
        for key, label in MASSES:
            a = acc[(det, key)]
            rows.append({"detector": "PCA" if det == "pca" else "Autoencoder", "channel_mass": label,
                         "entropy": a["h"] / a["n"], "load_share_pct": 100.0 * a["load_fa"] / a["n_fa"],
                         "platform_false": a["platform_fa"] / a["n_fa"], "platform_true": a["platform_ta"] / a["n_ta"],
                         "payload_false": a["payload_fa"] / a["n_fa"], "payload_true": a["payload_ta"] / a["n_ta"],
                         "episodes": a["n"], "false_alarm_episodes": a["n_fa"], "true_alarm_episodes": a["n_ta"]})
    if args.output:
        with args.output.open("x", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    for r in rows:
        print(f"{r['detector']:<12} {r['channel_mass']:<20} {r['entropy']:.3f} {r['load_share_pct']:.1f}% "
              f"{r['platform_false']:.3f} {r['platform_true']:.3f} {r['payload_false']:.3f} {r['payload_true']:.3f}")


if __name__ == "__main__":
    main()
