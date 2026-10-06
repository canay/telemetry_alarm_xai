"""Step 0b: list keys, shapes and dtypes of the npz/npy artifacts without loading big arrays."""
import zipfile
import numpy as np
from numpy.lib import format as npf
import io

ARM = "C:/ESA_ADB_RAW/work/arm"


def _hdr(f):
    version = npf.read_magic(f)
    if version == (1, 0):
        return npf.read_array_header_1_0(f)
    return npf.read_array_header_2_0(f)


def npz_headers(path):
    out = []
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            with z.open(name) as f:
                shape, fortran, dtype = _hdr(f)
                out.append((name, shape, str(dtype)))
    return out


def npy_header(path):
    with open(path, "rb") as f:
        shape, fortran, dtype = _hdr(f)
    return shape, str(dtype)


for S in ["primary", "light"]:
    print("=====", S)
    print("meta.npz:")
    for r in npz_headers(f"{ARM}/{S}/meta.npz"):
        print("   ", r)
    for m in ["lr", "dtree", "iforest", "hgb", "pca", "ae"]:
        print(f"-- {m}: fits val {npy_header(f'{ARM}/{S}/fits/{m}_r0.val.npy')} test {npy_header(f'{ARM}/{S}/fits/{m}_r0.test.npy')}")
        print("   episodes:")
        for r in npz_headers(f"{ARM}/{S}/episodes/{m}.npz"):
            print("     ", r)
        print("   attr r0:")
        for r in npz_headers(f"{ARM}/{S}/attr/episode_{m}_r0.npz"):
            print("     ", r)
        print("   eval:")
        for r in npz_headers(f"{ARM}/{S}/eval/event_masses_{m}.npz"):
            print("     ", r)

# small content checks
d = np.load(f"{ARM}/primary/episodes/dtree.npz")
print("dtree threshold", d["threshold"], "n flags", d["flags"].shape, d["flags"].sum())
print("ep_start[:5]", d["ep_start"][:5], "ep_end[:5]", d["ep_end"][:5], "ep_peak[:5]", d["ep_peak"][:5], "ep_peak_window[:5]", d["ep_peak_window"][:5])
print("tau[:5]", d["tau"][:5])
print("flag_pos[:5]", d["flag_pos"][:5], "window_weight[:5]", d["window_weight"][:5])
print("peak_raw row0 sum", d["peak_raw"][0].sum(), "peak_feature row0 sum", d["peak_feature"][0].sum())
print("deg keys", [k for k in d.files if k.endswith("_deg")], [d[k].shape for k in d.files if k.endswith("_deg")])
print("peak_staleness_s[:5]", d["peak_staleness_s"][:5])
a = np.load(f"{ARM}/primary/attr/episode_dtree_r0.npz")
print("attr dtree keys", a.files)
print("subsample", a["subsample"][:5], len(a["subsample"]), "capped", a["capped"], "native_rows", a["native_rows"][:5], len(a["native_rows"]))
print("query_windows", a["query_windows"][:5], len(a["query_windows"]))
print("native row0", a["native"][0][:5], "nan rows", np.isnan(a["native"]).any(axis=1).sum())
print("occl row0", a["occlusion"][0][:5], "nan rows", np.isnan(a["occlusion"]).any(axis=1).sum())
e = np.load(f"{ARM}/primary/eval/event_masses_dtree.npz")
print("eval keys", e.files)
print("event_ids", e["event_ids"][:10], e["event_ids"].dtype)
print("peak_windows", e["peak_windows"][:10])
print("mass_native row0 sum", e["mass_native"][0].sum(), "native_replicates shape", e["native_replicates"].shape)
a2 = np.load(f"{ARM}/primary/attr/episode_lr_r0.npz")
print("attr lr keys", a2.files)
print("lr subsample", a2["subsample"][:5], len(a2["subsample"]), "capped", a2["capped"], "native_rows", len(a2["native_rows"]))
for k in a2.files:
    if k.endswith("_deg") or "native_agg" in k:
        print("  ", k, a2[k].shape, a2[k].dtype)
m = np.load(f"{ARM}/primary/meta.npz")
print("meta keys", m.files)
print("period counts", np.bincount(m["period"].astype(np.int64) + 0), "valid", m["valid"].sum(), "val_idx", m["val_idx"][:3], len(m["val_idx"]), "test_idx", m["test_idx"][:3], len(m["test_idx"]), "nominal_val", m["nominal_val"].sum())
for k in m.files:
    print("   meta", k, m[k].shape, m[k].dtype)
