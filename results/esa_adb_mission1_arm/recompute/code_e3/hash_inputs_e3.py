"""Hash every input file this supplement reads and compare with INPUT_MANIFEST.json."""
import hashlib
import json
import os

RUN = "<controlled-workspace>"
ARM = "C:/ESA_ADB_RAW/work/arm"
META = "C:/ESA_ADB_RAW/work/meta"
FINAL = "<controlled-workspace>"
MODELS = ["lr", "dtree", "iforest", "hgb", "pca", "ae"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


files = [ARM + "/grid.json", META + "/labels.csv", META + "/anomaly_types.csv", META + "/channels.csv", FINAL]
for S in ["primary", "light"]:
    files += [f"{ARM}/{S}/meta.npz", f"{ARM}/{S}/stats.json"]
    files += [f"{ARM}/{S}/episodes/{m}.npz" for m in MODELS]
    files += [f"{ARM}/{S}/fits/{m}_r{r}.val.npy" for m in MODELS for r in range(3)]
files += [f"{ARM}/primary/attr/episode_{m}_r{r}.npz" for m in MODELS for r in range(3)]
files += [f"{RUN}/results/primary/E3_channel_rows.csv", f"{RUN}/results/primary/E3_summary.csv"]
files += [f"{RUN}/results/{S}/{n}" for S in ["primary", "light"] for n in ["E4_detection.csv", "E4_subperiod.csv"]]

man_path = RUN + "/recompute/INPUT_MANIFEST.json"
with open(man_path) as f:
    man = json.load(f)
man_sha = {e["path"]: (e["sha256"], e["bytes"]) for e in man["files"]}

report = {"manifest_sha256": sha256(man_path), "recompute_json_sha256": sha256(RUN + "/recompute/RECOMPUTE.json"), "files": []}
n_ok = n_bad = 0
tot = 0
for p in files:
    h = sha256(p)
    b = os.path.getsize(p)
    tot += b
    exp = man_sha.get(p)
    status = "not_in_manifest" if exp is None else ("ok" if exp[0] == h and exp[1] == b else "MISMATCH")
    if status == "ok":
        n_ok += 1
    elif status == "MISMATCH":
        n_bad += 1
    report["files"].append({"path": p, "bytes": b, "sha256": h, "status": status})
    print(status, p, flush=True)
report["files_verified"] = n_ok
report["files_mismatched"] = n_bad
report["bytes"] = tot
report["not_in_manifest"] = [f["path"] for f in report["files"] if f["status"] == "not_in_manifest"]
with open(RUN + "/recompute/code_e3/hash_report_e3.json", "w") as f:
    json.dump(report, f, indent=1)
print("verified", n_ok, "mismatched", n_bad, "bytes", tot)
