"""Independent recomputation, step 0: hash every manifest-listed input and FINAL.json.

Written by the independent recomputer (claude-fable-5-1). Reads only INPUT_MANIFEST.json and
the files it lists. Writes hash_report.json under RUN/recompute/code/.
"""
import hashlib
import json
import os
import sys
import time

RUN = "<controlled-workspace>"
MANIFEST = RUN + "/recompute/INPUT_MANIFEST.json"
FINAL = "<controlled-workspace>"
OUT = RUN + "/recompute/code/hash_report.json"


def sha256_file(path, bufsize=8 * 1024 * 1024):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(bufsize)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def main():
    t0 = time.time()
    with open(MANIFEST, "rb") as f:
        raw = f.read()
    manifest_sha = hashlib.sha256(raw).hexdigest()
    man = json.loads(raw.decode("utf-8"))
    rows = []
    n_ok = 0
    n_bad = 0
    total_bytes = 0
    for e in man["files"]:
        p = e["path"]
        rec = {"path": p, "expected_sha256": e["sha256"].lower(), "expected_bytes": e["bytes"]}
        if not os.path.exists(p):
            rec["status"] = "MISSING"
            n_bad += 1
        else:
            size = os.path.getsize(p)
            dig = sha256_file(p)
            rec["bytes"] = size
            rec["sha256"] = dig
            ok = (dig == e["sha256"].lower()) and (size == e["bytes"])
            rec["status"] = "OK" if ok else "MISMATCH"
            if ok:
                n_ok += 1
                total_bytes += size
            else:
                n_bad += 1
        rows.append(rec)
        print(rec["status"], p, flush=True)
    final_sha = sha256_file(FINAL)
    rep = {
        "manifest_path": MANIFEST,
        "manifest_sha256": manifest_sha,
        "final_json_sha256": final_sha,
        "final_json_bytes": os.path.getsize(FINAL),
        "files_verified": n_ok,
        "files_mismatched": n_bad,
        "bytes_verified": total_bytes,
        "n_manifest_files": len(man["files"]),
        "elapsed_s": round(time.time() - t0, 1),
        "rows": rows,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=1)
    print("FINAL sha256", final_sha)
    print("verified", n_ok, "mismatched", n_bad, "bytes", total_bytes, "elapsed", rep["elapsed_s"])


if __name__ == "__main__":
    main()
