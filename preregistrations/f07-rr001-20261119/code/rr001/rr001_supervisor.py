#!/usr/bin/env python3
"""F07-RR-001 run supervisor (protocol candidate V2 section 12.5, pre-lock step E0a; stdlib only).

Date/time: 2026-11-18 16:05 +03:00 (written in E0a)
Tool: Claude Code (Windows), E0a writer lane
Model, if known: claude-opus-5-5[1m] / max
Operation ID: f07-rr001-e0a-20261118
Change ID: MCC-F07-FAULT-TYPE-CONDITIONAL-20261117 (preparation; protocol not locked)
Owners: central Akis1_AnaPipeline/EXPERIMENT_DURABILITY_AND_RECOVERY.md sections 1-5, 8, 8.1, 9-13; V2 section 12.5.

One controller process per run root. Subcommands:
  init   (development tree) create <root>/{src,data,ckpt,logs,ledger,attempts}, copy the seven source files into the
         frozen flat <root>/src/ with SRC_MANIFEST.json, write RUN_MANIFEST.json (plan, settings, durability_preflight),
         STATUS.md, run_status.json and an empty EXCLUSION_LEDGER.json.
  run    (from <root>/src only) take the single-writer lock, verify SRC_MANIFEST.json, recover stale attempts, run the
         pending units by subprocess from <root>/src, write the terminal status on every path. A second `run` on the
         same root is a resume: a unit is skipped (skipped_validated) only when its last attempt is completed, every
         output exists and validates, and every output and input SHA-256 equals the attempt ledger.
  plan   read-only dry run of what `run` would keep and recompute.
  status read-only summary.  validate  read-only validation of one unit's outputs.  selfcheck  platform probe.

Atomic units (8 per seed, ascending seed order): gen:<s> (python telemetry_generator.py <s>, cwd <root>/src, so the
generator's relative path ../data/ is <root>/data/), feat:<s> (python run_unit.py feat:<s>), model:<s>:<name> for the six
models (python run_unit_first.py model:<s>:<name> with the first-alert extension, python run_unit.py model:<s>:<name>
without it). Every unit runs as `python -I -B -X utf8 ...` with the inherited environment plus OMP_NUM_THREADS=1 (as
code/driver.sh; driver.sh's PYTHONPYCACHEPREFIX=/tmp/pyc is not set: -I ignores PYTHON* variables and -B already
prevents bytecode). run_unit.py's BASE resolves to <root> because the unit runs from <root>/src.

Signal and kill mapping (documented as required by the E0a brief):
  * Linux/POSIX. Each unit starts in its own session (start_new_session, process group id = unit pid), at nice +10 when
    priority is below_normal, with PR_SET_PDEATHSIG=SIGKILL (best effort through libc prctl) so that a unit dies with a
    hard-killed controller. Graceful unit stop: SIGTERM to the unit's process group, wait `kill_grace_seconds`, then
    SIGKILL to the process group. The controller handles SIGTERM, SIGINT and SIGHUP as a controlled stop request.
  * Windows. Each unit starts with CREATE_NEW_PROCESS_GROUP (and BELOW_NORMAL_PRIORITY_CLASS when priority is
    below_normal) and is assigned to a per-attempt Job Object with JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE (the job also gives
    process-tree CPU accounting, the live PID list and the peak process memory). Graceful unit stop: CTRL_BREAK_EVENT to
    the unit's process group (os.kill(pid, signal.CTRL_BREAK_EVENT); Python's default handler ends the process with
    0xC000013A), wait `kill_grace_seconds`, then a hard tree kill (TerminateJobObject; fallback `taskkill /F /T /PID`).
    The controller handles SIGBREAK (CTRL_BREAK_EVENT sent to the controller's own new process group) and SIGINT as a
    controlled stop request. os.kill(pid, SIGTERM) on Windows is TerminateProcess, a hard kill that no handler sees; it is
    the "hard kill" path, recovered at the next start from the stale lock and the stale running attempt.
  * A controlled stop request (signal or the file <root>/STOP_REQUEST) stops the running unit as above, records its
    attempt as cancelled, moves its partial outputs aside and ends CONTROLLED_STOP/75.

Terminal status on every path (STATUS.md, RUN_MANIFEST.json `terminal`, run_status.json, ARTIFACT_INVENTORY.json):
  COMPLETED/0; CONTROLLED_STOP/75; FAILED/70 TRANSIENT_EXHAUSTED; FAILED/71 RESOURCE_STOP; FAILED/72 WATCHDOG;
  FAILED/73 INTERNAL_ERROR; FAILED/74 SRC_MANIFEST_MISMATCH. Refusals before the lock write nothing: rc 2 usage/refusal,
  rc 3 single-writer lock held. A hard kill cannot write a terminal status; the next start records that session as
  interrupted_unknown with the evidence used to clear its stale lock (PID dead and heartbeat older than two intervals).
  run_status.json carries {"status": completed|controlled_stop|failed, "exit_code": n}, the shape that central
  tools/controlled_exit_supervisor.py reads.

Failure taxonomy and retry limits (V2 section 12.5 table):
  transient      external kill or signal not issued by the timeout, interrupted controller, an output that fails
                 validation after exit 0, I/O error without traceback: at most 2 retries (3 attempts), then the run stops
                 FAILED/70 for human review (a resume then needs --human-reviewed); no automatic exclusion.
  deterministic  non-zero exit with a Python traceback: exactly 1 confirmation rerun on identical inputs; identical error
                 signature (exception type, message, last frame) on both: the seed is excluded through
                 EXCLUSION_LEDGER.json; different signatures count as transient.
  timeout        per-unit wall clock exceeded (exit 124 after the graceful stop, 137 after a hard kill; tree killed): 1
                 retry; a second timeout excludes the seed (both attempts timed_out: true).
  resource       free space below the reserve, MemoryError, CPU-second or run-root-byte ceiling reached: no retry,
                 FAILED/71 RESOURCE_STOP (a resume then needs --resource-restored).
EXCLUSION_LEDGER.json has schema rr001-exclusion-ledger-1, the shape rr001_analysis.load_exclusion_ledger validates.

Test hooks (each recorded in the session record; never used in a canonical run): --test-pause-before UNIT,
--test-raise-after-units N, --test-controlled-stop-after-units N.
"""
import argparse
import ast
import array
import datetime as _dt
import hashlib
import json
import math
import os
import platform
import shutil
import signal
import socket
import struct
import subprocess
import sys
import threading
import time
import traceback
import zipfile

IS_WINDOWS = os.name == "nt"
HERE = os.path.dirname(os.path.abspath(__file__))

CHANGE_ID = "MCC-F07-FAULT-TYPE-CONDITIONAL-20261117"
OPERATION_ID = "f07-rr001-e0a-20261118"
MODELS = ("lr", "dtree", "iforest", "hgb", "pca", "ae")          # models.MODELS order (unit order within a seed)
SRC_FILES = (                                                     # name in src/ -> path relative to the project root
    ("telemetry_generator.py", "code/telemetry_generator.py"),
    ("common.py", "code/common.py"),
    ("run_unit.py", "code/run_unit.py"),
    ("models.py", "code/models.py"),
    ("run_unit_first.py", "code/rr001/run_unit_first.py"),
    ("rr001_supervisor.py", "code/rr001/rr001_supervisor.py"),
    ("rr001_analysis.py", "code/rr001/rr001_analysis.py"),
)
PY_FLAGS = ("-I", "-B", "-X", "utf8")
UNIT_ENV_OVERRIDES = {"OMP_NUM_THREADS": "1"}                     # code/driver.sh
THREAD_ENV_PREFIXES = ("OMP_", "MKL_", "OPENBLAS_", "NUMEXPR_", "TORCH_", "KMP_", "PYTHON")
# expected array geometry (code/telemetry_generator.py and code/common.py: W = 20, STRIDE = 5, NCH = 12, 4 features)
W, STRIDE, NCH, NFEAT = 20, 5, 12, 4
N_SAMPLES = {"Xtr": 11400, "Xval": 5700, "Xtl": 24700, "Xte": 24700}
N_REP = 3
TYPES = ("stuck", "dropout", "bias", "drift", "coupling", "runaway")

EXIT_COMPLETED = 0
EXIT_USAGE = 2
EXIT_LOCK_HELD = 3
EXIT_TRANSIENT_EXHAUSTED = 70
EXIT_RESOURCE_STOP = 71
EXIT_WATCHDOG = 72
EXIT_INTERNAL_ERROR = 73
EXIT_SRC_MISMATCH = 74
EXIT_CONTROLLED_STOP = 75
REASONS = {EXIT_TRANSIENT_EXHAUSTED: "TRANSIENT_EXHAUSTED", EXIT_RESOURCE_STOP: "RESOURCE_STOP",
           EXIT_WATCHDOG: "WATCHDOG", EXIT_INTERNAL_ERROR: "INTERNAL_ERROR", EXIT_SRC_MISMATCH: "SRC_MANIFEST_MISMATCH"}
MAX_ATTEMPTS_TRANSIENT = 3
TIMEOUT_EXIT_GRACEFUL, TIMEOUT_EXIT_HARD = 124, 137
DEFAULTS = dict(per_unit_timeout_seconds=600.0, heartbeat_interval_seconds=60.0, free_space_reserve_bytes=20 * 10 ** 9,
                kill_grace_seconds=10.0, poll_seconds=0.25)
PLANNING_CPU_SECONDS_PER_SEED_CAP = 40.0      # V2 12.5: CPU ceiling at most 3 x 40 s x S
PLANNING_BYTES_PER_SEED = 8.2e6               # V2 12.2 planning figure (seed 0 about 8.1 MB), replaced by E0a measurements
PLANNING_SECONDS_PER_SEED = 40.0              # V2 12.2 upper planning estimate


class Refusal(Exception):
    def __init__(self, code, msg):
        super().__init__(msg)
        self.code = code


# ---------------------------------------------------------------------------------------------------------------------
# small utilities
def now_local():
    return _dt.datetime.now().astimezone().isoformat(timespec="milliseconds")


def now_utc_compact():
    t = _dt.datetime.now(_dt.timezone.utc)
    return t.strftime("%Y%m%dT%H%M%S") + "%06dZ" % t.microsecond


def parse_iso(s):
    try:
        return _dt.datetime.fromisoformat(s).timestamp()
    except (TypeError, ValueError):
        return None


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def canonical_json(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def parse_seeds(text):
    out = set()
    for part in str(text).split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            a, b = int(a), int(b)
            if b < a:
                raise Refusal(EXIT_USAGE, f"bad seed range {part!r}")
            out.update(range(a, b + 1))
        else:
            out.add(int(part))
    return sorted(out)


def unit_safe(unit_id):
    return unit_id.replace(":", "_")


def units_for(seeds, models):
    out = []
    for s in sorted(seeds):
        out += [f"gen:{s}", f"feat:{s}"] + [f"model:{s}:{m}" for m in models]
    return out


def unit_parts(unit_id):
    p = unit_id.split(":")
    return p[0], int(p[1]), (p[2] if len(p) > 2 else None)


def unit_outputs(unit_id, extension):
    kind, s, m = unit_parts(unit_id)
    if kind == "gen":
        return [f"data/telemetry_seed{s}.npz"]
    if kind == "feat":
        return [f"ckpt/feat_seed{s}.npz"]
    outs = [f"ckpt/model_seed{s}_{m}.npz", f"ckpt/model_seed{s}_{m}.json"]
    if extension:
        outs.append(f"ckpt/model_seed{s}_{m}_first.npz")
    return outs


def unit_inputs(unit_id):
    kind, s, _ = unit_parts(unit_id)
    if kind == "gen":
        return []
    if kind == "feat":
        return [f"data/telemetry_seed{s}.npz"]
    return [f"data/telemetry_seed{s}.npz", f"ckpt/feat_seed{s}.npz"]


def unit_deps(unit_id):
    kind, s, _ = unit_parts(unit_id)
    return [] if kind == "gen" else ([f"gen:{s}"] if kind == "feat" else [f"gen:{s}", f"feat:{s}"])


def unit_command(python, unit_id, extension):
    kind, s, m = unit_parts(unit_id)
    if kind == "gen":
        tail = ["telemetry_generator.py", str(s)]
    elif kind == "feat":
        tail = ["run_unit.py", unit_id]
    else:
        tail = ["run_unit_first.py" if extension else "run_unit.py", unit_id]
    return [python, *PY_FLAGS, *tail]


def replace_with_retry(src, dst, events=None):
    """os.replace with a short, bounded and recorded retry: on Windows a reader holding the target open makes the rename
    fail with PermissionError (powershell_windows card: WinError 5 blames the holder; a short announced retry is right)."""
    for i in range(40):
        try:
            os.replace(src, dst)
            if i and events is not None:
                events.append(dict(kind="replace_retry", target=dst, retries=i))
            return
        except PermissionError:
            time.sleep(0.05)
    os.replace(src, dst)


def atomic_write_text(path, text, retries_log=None):
    d = os.path.dirname(path)
    tmp = os.path.join(d, f".{os.path.basename(path)}.tmp-{os.getpid()}-{threading.get_ident()}")
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
        fh.flush()
        os.fsync(fh.fileno())
    replace_with_retry(tmp, path, retries_log)


def atomic_write_json(path, obj, retries_log=None):
    atomic_write_text(path, json.dumps(obj, indent=1, sort_keys=False, ensure_ascii=False) + "\n", retries_log)


def append_jsonl(path, obj):
    line = json.dumps(obj, sort_keys=False, ensure_ascii=False) + "\n"
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(line)
        fh.flush()
        os.fsync(fh.fileno())


def read_jsonl(path):
    """All complete JSON lines; a torn last line (hard kill during a write) is reported, never parsed as a record."""
    recs, torn = [], []
    if not os.path.exists(path):
        return recs, torn
    with open(path, "r", encoding="utf-8") as fh:
        for i, line in enumerate(fh):
            line = line.strip()
            if not line:
                continue
            try:
                recs.append(json.loads(line))
            except json.JSONDecodeError:
                torn.append(i + 1)
    return recs, torn


def read_json(path):
    with open(path, "r", encoding="utf-8-sig") as fh:
        return json.load(fh)


# ---------------------------------------------------------------------------------------------------------------------
# stdlib npz / npy reader (no numpy): zip CRC test, npy header, dtype, shape, payload length
_NPY_MAGIC = bytes([0x93]) + b"NUMPY"


def _itemsize(descr):
    kind = descr[1:2]
    size = int(descr[2:])
    return size * 4 if kind == "U" else size


def npz_read(path, keys=None):
    """Return {key: (descr, shape, payload_bytes)} for every member (or the listed keys) and run zipfile.testzip (CRC32
    over every decompressed member). Raises ValueError on any structural defect."""
    try:
        return _npz_read(path, keys)
    except ValueError:
        raise
    except Exception as exc:            # BadZipFile, zlib.error, EOFError, OSError ... are structural defects here
        raise ValueError(f"unreadable npz ({type(exc).__name__}: {exc})")


def _npz_read(path, keys):
    out = {}
    zf = zipfile.ZipFile(path)
    with zf:
        bad = zf.testzip()
        if bad is not None:
            raise ValueError(f"CRC error in member {bad}")
        names = zf.namelist()
        for name in names:
            if not name.endswith(".npy"):
                raise ValueError(f"unexpected member {name}")
            key = name[:-4]
            if keys is not None and key not in keys:
                out[key] = None
                continue
            data = zf.read(name)
            if data[:6] != _NPY_MAGIC:
                raise ValueError(f"{name}: no npy magic")
            major = data[6]
            if major == 1:
                hlen, start = struct.unpack("<H", data[8:10])[0], 10
            elif major in (2, 3):
                hlen, start = struct.unpack("<I", data[8:12])[0], 12
            else:
                raise ValueError(f"{name}: npy version {major}")
            header = ast.literal_eval(data[start:start + hlen].decode("latin1" if major < 3 else "utf8"))
            descr, fortran, shape = header["descr"], header["fortran_order"], tuple(header["shape"])
            if fortran:
                raise ValueError(f"{name}: fortran order")
            if not isinstance(descr, str):
                raise ValueError(f"{name}: structured dtype {descr!r}")
            payload = data[start + hlen:]
            n = 1
            for d in shape:
                n *= d
            if len(payload) != n * _itemsize(descr):
                raise ValueError(f"{name}: payload {len(payload)} B, expected {n * _itemsize(descr)} B for {descr} {shape}")
            out[key] = (descr, shape, payload)
    return out


def _as_array(descr, payload):
    code = {"<f8": "d", "<f4": "f", "<i8": "q", "<i4": "i", "|b1": "B", "|u1": "B"}.get(descr)
    if code is None:
        raise ValueError(f"unsupported dtype {descr}")
    arr = array.array(code)
    arr.frombytes(payload)
    if sys.byteorder != "little" and descr[0] == "<":
        arr.byteswap()
    return arr


def _as_text(descr, payload):
    if not descr.startswith("<U"):
        raise ValueError(f"expected a unicode scalar, got {descr}")
    return payload.decode("utf-32-le").rstrip("\x00")


def _windows_of_event(starts, ev):
    return [i for i, st in enumerate(starts) if st < ev["end"] and st + W > ev["start"]]


# ---------------------------------------------------------------------------------------------------------------------
# unit output validation (V2 12.5 list; the analysis re-validates independently with numpy)
def _need(cond, msg):
    if not cond:
        raise ValueError(msg)


def validate_gen(root, seed):
    path = os.path.join(root, "data", f"telemetry_seed{seed}.npz")
    z = npz_read(path)
    expect = {"Xtr", "Xval", "Xtl", "ytl", "Xte", "yte", "mtr", "mte", "ev_tl", "ev_te"}
    _need(set(z) == expect, f"keys {sorted(z)}")
    for k, n in N_SAMPLES.items():
        descr, shape, payload = z[k]
        _need(descr == "<f4" and shape == (n, NCH), f"{k} {descr} {shape}")
        _need(all(map(math.isfinite, _as_array(descr, payload))), f"{k} non-finite value")
    for k, n in (("ytl", 24700), ("yte", 24700), ("mtr", 11400), ("mte", 24700)):
        descr, shape, _ = z[k]
        _need(shape == (n,) and descr[1] in "if", f"{k} {descr} {shape}")
    events = {}
    for k in ("ev_tl", "ev_te"):
        descr, shape, payload = z[k]
        _need(shape == (), f"{k} shape {shape}")
        evs = json.loads(_as_text(descr, payload))
        _need(isinstance(evs, list) and evs, f"{k} empty")
        counts = {t: 0 for t in TYPES}
        for e in evs:
            _need(set(e) >= {"type", "ch", "sec", "start", "end", "sev", "mode"}, f"{k} event fields {sorted(e)}")
            _need(e["type"] in counts and 0 <= e["ch"] < NCH and (e["sec"] == -1 or 0 <= e["sec"] < NCH), f"{k} {e}")
            _need(0 <= e["start"] < e["end"] <= 24700, f"{k} bounds {e}")
            counts[e["type"]] += 1
        _need(max(counts.values()) <= 6, f"{k} more than six events of a type {counts}")
        events[k] = evs
    return dict(n_events=len(events["ev_te"]), events_te=events["ev_te"])


def _n_windows(n):
    return (n - W) // STRIDE + 1


def validate_feat(root, seed):
    path = os.path.join(root, "ckpt", f"feat_seed{seed}.npz")
    z = npz_read(path)
    expect = {f"{p}_{s}" for p in N_SAMPLES for s in ("F", "S")} | {"ytl_w", "yte_w"}
    _need(set(z) == expect, f"keys {sorted(z)}")
    starts_te = None
    for p, n in N_SAMPLES.items():
        nw = _n_windows(n)
        dF, sF, pF = z[f"{p}_F"]
        dS, sS, pS = z[f"{p}_S"]
        _need(dF == "<f8" and sF == (nw, NCH * NFEAT), f"{p}_F {dF} {sF}")
        _need(dS[1] == "i" and sS == (nw,), f"{p}_S {dS} {sS}")
        _need(all(map(math.isfinite, _as_array(dF, pF))), f"{p}_F non-finite value")
        starts = _as_array(dS, pS)
        _need(list(starts) == list(range(0, n - W + 1, STRIDE)), f"{p}_S window starts differ from the window rule")
        if p == "Xte":
            starts_te = list(starts)
    for k in ("ytl_w", "yte_w"):
        d, s, _ = z[k]
        _need(d[1] == "i" and s == (_n_windows(24700),), f"{k} {d} {s}")
    return dict(starts_te=starts_te)


def validate_model(root, seed, name, extension, gen_info=None, feat_info=None):
    gen_info = gen_info or validate_gen(root, seed)
    feat_info = feat_info or validate_feat(root, seed)
    events, starts = gen_info["events_te"], feat_info["starts_te"]
    n_ev = len(events)
    path = os.path.join(root, "ckpt", f"model_seed{seed}_{name}.npz")
    z = npz_read(path)
    _need(set(z) == {"att_nat", "att_occ", "det", "ms_te", "thr"}, f"model npz keys {sorted(z)}")
    d, s, p = z["det"]
    _need(d == "|b1" and s == (n_ev,), f"det {d} {s}")
    det = [bool(b) for b in p]
    d, s, p = z["ms_te"]
    _need(d == "<f8" and s == (len(starts),), f"ms_te {d} {s}")
    ms = _as_array(d, p)
    _need(all(map(math.isfinite, ms)), "ms_te non-finite")
    d, s, p = z["thr"]
    _need(d == "<f8" and s == (), f"thr {d} {s}")
    thr = _as_array(d, p)[0]
    _need(math.isfinite(thr), "thr non-finite")
    wins = [_windows_of_event(starts, e) for e in events]
    rec = [any(ms[i] > thr for i in wi) for wi in wins]
    _need(rec == det, f"detection vector differs from its reconstruction at {[k for k in range(n_ev) if rec[k] != det[k]]}")

    def check_rep(key, zz):
        dd, ss, pp = zz[key]
        _need(dd == "<f8" and ss == (N_REP, n_ev, NCH), f"{key} {dd} {ss}")
        a = _as_array(dd, pp)
        for r in range(N_REP):
            for k in range(n_ev):
                blk = a[(r * n_ev + k) * NCH:(r * n_ev + k + 1) * NCH]
                if det[k]:
                    _need(all(map(math.isfinite, blk)), f"{key}: non-finite replicate value, event {k}, replicate {r}")
                else:
                    _need(all(map(math.isnan, blk)), f"{key}: value stored for undetected event {k}")

    check_rep("att_nat", z)
    check_rep("att_occ", z)
    jpath = os.path.join(root, "ckpt", f"model_seed{seed}_{name}.json")
    with open(jpath, "r", encoding="utf-8") as fh:
        js = json.load(fh)
    for key in ("seed", "model", "n_detected", "attr_native", "attr_occl", "per_type", "runtime"):
        _need(key in js, f"JSON lacks {key}")
    _need(js["seed"] == seed and js["model"] == name, f"JSON seed/model {js['seed']}/{js['model']}")
    detk = [k for k in range(n_ev) if det[k]]
    _need(js["n_detected"] == len(detk) == len(js["attr_native"]) == len(js["attr_occl"]),
          f"JSON n_detected {js['n_detected']} vs det {len(detk)}")
    _need(sorted(r["k"] for r in js["attr_native"]) == detk, "JSON detected events differ from det")
    info = dict(n_events=n_ev, n_detected=len(detk))
    if extension:
        fpath = os.path.join(root, "ckpt", f"model_seed{seed}_{name}_first.npz")
        f = npz_read(fpath)
        _need(set(f) == {"att_nat_first", "att_occ_first", "first_idx"}, f"extension keys {sorted(f)}")
        check_rep("att_nat_first", f)
        check_rep("att_occ_first", f)
        d, s, p = f["first_idx"]
        _need(d == "<i8" and s == (n_ev,), f"first_idx {d} {s}")
        fi = _as_array(d, p)
        for k in range(n_ev):
            if det[k]:
                first = next(i for i in wins[k] if ms[i] > thr)
                _need(fi[k] == first, f"first_idx[{k}] = {fi[k]}, recomputed first-alert window {first}")
            else:
                _need(fi[k] == -1, f"first_idx[{k}] = {fi[k]} for an undetected event")
        info["first_alert_detected"] = sum(1 for k in range(n_ev) if det[k])
    return info


def validate_unit(root, unit_id, extension, cache=None):
    """Full validation of one unit's outputs; returns (ok, detail, info). `cache` holds parsed upstream geometry."""
    kind, s, m = unit_parts(unit_id)
    cache = cache if cache is not None else {}
    try:
        for rel in unit_outputs(unit_id, extension):
            _need(os.path.isfile(os.path.join(root, rel)), f"missing output {rel}")
        if kind == "gen":
            info = validate_gen(root, s)
            cache[("gen", s)] = info
        elif kind == "feat":
            info = validate_feat(root, s)
            cache[("feat", s)] = info
        else:
            g = cache.get(("gen", s)) or validate_gen(root, s)
            f = cache.get(("feat", s)) or validate_feat(root, s)
            cache[("gen", s)], cache[("feat", s)] = g, f
            info = validate_model(root, s, m, extension, g, f)
        return True, "valid", {k: v for k, v in info.items() if k not in ("events_te", "starts_te")}
    except (ValueError, KeyError, OSError, json.JSONDecodeError, StopIteration, struct.error, SyntaxError) as exc:
        return False, f"{type(exc).__name__}: {exc}", {}


# ---------------------------------------------------------------------------------------------------------------------
# process helpers (Windows: ctypes kernel32; Linux: /proc); psutil is not used
if IS_WINDOWS:
    import ctypes
    from ctypes import wintypes

    _k32 = ctypes.WinDLL("kernel32", use_last_error=True)

    class _FILETIME(ctypes.Structure):
        _fields_ = [("lo", wintypes.DWORD), ("hi", wintypes.DWORD)]

    class _BASIC_LIMIT(ctypes.Structure):
        _fields_ = [("PerProcessUserTimeLimit", ctypes.c_int64), ("PerJobUserTimeLimit", ctypes.c_int64),
                    ("LimitFlags", wintypes.DWORD), ("MinimumWorkingSetSize", ctypes.c_size_t),
                    ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", wintypes.DWORD),
                    ("Affinity", ctypes.c_size_t), ("PriorityClass", wintypes.DWORD), ("SchedulingClass", wintypes.DWORD)]

    class _IO_COUNTERS(ctypes.Structure):
        _fields_ = [(n, ctypes.c_uint64) for n in ("ReadOperationCount", "WriteOperationCount", "OtherOperationCount",
                                                   "ReadTransferCount", "WriteTransferCount", "OtherTransferCount")]

    class _EXT_LIMIT(ctypes.Structure):
        _fields_ = [("BasicLimitInformation", _BASIC_LIMIT), ("IoInfo", _IO_COUNTERS),
                    ("ProcessMemoryLimit", ctypes.c_size_t), ("JobMemoryLimit", ctypes.c_size_t),
                    ("PeakProcessMemoryUsed", ctypes.c_size_t), ("PeakJobMemoryUsed", ctypes.c_size_t)]

    class _ACCOUNTING(ctypes.Structure):
        _fields_ = [("TotalUserTime", ctypes.c_int64), ("TotalKernelTime", ctypes.c_int64),
                    ("ThisPeriodTotalUserTime", ctypes.c_int64), ("ThisPeriodTotalKernelTime", ctypes.c_int64),
                    ("TotalPageFaultCount", wintypes.DWORD), ("TotalProcesses", wintypes.DWORD),
                    ("ActiveProcesses", wintypes.DWORD), ("TotalTerminatedProcesses", wintypes.DWORD)]

    class _PID_LIST(ctypes.Structure):
        _fields_ = [("NumberOfAssignedProcesses", wintypes.DWORD), ("NumberOfProcessIdsInList", wintypes.DWORD),
                    ("ProcessIdList", ctypes.c_size_t * 256)]

    _k32.OpenProcess.restype = wintypes.HANDLE
    _k32.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
    _k32.CloseHandle.argtypes = (wintypes.HANDLE,)
    _k32.CloseHandle.restype = wintypes.BOOL
    _k32.GetExitCodeProcess.argtypes = (wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD))
    _k32.GetExitCodeProcess.restype = wintypes.BOOL
    _k32.GetProcessTimes.argtypes = (wintypes.HANDLE,) + (ctypes.POINTER(_FILETIME),) * 4
    _k32.GetProcessTimes.restype = wintypes.BOOL
    _k32.TerminateProcess.argtypes = (wintypes.HANDLE, wintypes.UINT)
    _k32.TerminateProcess.restype = wintypes.BOOL
    _k32.CreateJobObjectW.restype = wintypes.HANDLE
    _k32.CreateJobObjectW.argtypes = (wintypes.LPVOID, wintypes.LPCWSTR)
    _k32.SetInformationJobObject.argtypes = (wintypes.HANDLE, ctypes.c_int, wintypes.LPVOID, wintypes.DWORD)
    _k32.SetInformationJobObject.restype = wintypes.BOOL
    _k32.AssignProcessToJobObject.argtypes = (wintypes.HANDLE, wintypes.HANDLE)
    _k32.AssignProcessToJobObject.restype = wintypes.BOOL
    _k32.QueryInformationJobObject.argtypes = (wintypes.HANDLE, ctypes.c_int, wintypes.LPVOID, wintypes.DWORD,
                                               ctypes.POINTER(wintypes.DWORD))
    _k32.QueryInformationJobObject.restype = wintypes.BOOL
    _k32.TerminateJobObject.argtypes = (wintypes.HANDLE, wintypes.UINT)
    _k32.TerminateJobObject.restype = wintypes.BOOL
    _PROCESS_QUERY_LIMITED = 0x1000
    _PROCESS_TERMINATE = 0x0001
    _STILL_ACTIVE = 259
    _ERROR_ACCESS_DENIED = 5
    _JOB_KILL_ON_CLOSE = 0x2000
    CREATE_NEW_PROCESS_GROUP = 0x00000200
    BELOW_NORMAL_PRIORITY_CLASS = 0x00004000

    def _ft(ft):
        return ((ft.hi << 32) | ft.lo)

    def proc_alive(pid):
        h = _k32.OpenProcess(_PROCESS_QUERY_LIMITED, False, int(pid))
        if not h:
            return ctypes.get_last_error() == _ERROR_ACCESS_DENIED
        try:
            code = wintypes.DWORD()
            if not _k32.GetExitCodeProcess(h, ctypes.byref(code)):
                return True
            return code.value == _STILL_ACTIVE
        finally:
            _k32.CloseHandle(h)

    def proc_create_time(pid):
        h = _k32.OpenProcess(_PROCESS_QUERY_LIMITED, False, int(pid))
        if not h:
            return None
        try:
            c, e, k, u = _FILETIME(), _FILETIME(), _FILETIME(), _FILETIME()
            if not _k32.GetProcessTimes(h, ctypes.byref(c), ctypes.byref(e), ctypes.byref(k), ctypes.byref(u)):
                return None
            return round((_ft(c) - 116444736000000000) / 1e7, 3)
        finally:
            _k32.CloseHandle(h)

    def proc_cpu_seconds(pid):
        h = _k32.OpenProcess(_PROCESS_QUERY_LIMITED, False, int(pid))
        if not h:
            return None
        try:
            c, e, k, u = _FILETIME(), _FILETIME(), _FILETIME(), _FILETIME()
            if not _k32.GetProcessTimes(h, ctypes.byref(c), ctypes.byref(e), ctypes.byref(k), ctypes.byref(u)):
                return None
            return (_ft(k) + _ft(u)) / 1e7
        finally:
            _k32.CloseHandle(h)

    class Job:
        """Per-attempt Job Object: kill-on-close, process-tree CPU accounting, live PID list, peak process memory."""

        def __init__(self):
            self.handle = _k32.CreateJobObjectW(None, None)
            if not self.handle:
                raise OSError(ctypes.get_last_error(), "CreateJobObjectW failed")
            info = _EXT_LIMIT()
            info.BasicLimitInformation.LimitFlags = _JOB_KILL_ON_CLOSE
            if not _k32.SetInformationJobObject(self.handle, 9, ctypes.byref(info), ctypes.sizeof(info)):
                err = ctypes.get_last_error()
                self.close()
                raise OSError(err, "SetInformationJobObject failed")

        def assign(self, proc):
            ok = _k32.AssignProcessToJobObject(self.handle, wintypes.HANDLE(int(proc._handle)))
            if not ok:
                raise OSError(ctypes.get_last_error(), "AssignProcessToJobObject failed")

        def cpu_seconds(self):
            acc = _ACCOUNTING()
            if not _k32.QueryInformationJobObject(self.handle, 1, ctypes.byref(acc), ctypes.sizeof(acc), None):
                return None
            return (acc.TotalUserTime + acc.TotalKernelTime) / 1e7

        def pids(self):
            lst = _PID_LIST()
            if not _k32.QueryInformationJobObject(self.handle, 3, ctypes.byref(lst), ctypes.sizeof(lst), None):
                return []
            return [int(lst.ProcessIdList[i]) for i in range(lst.NumberOfProcessIdsInList)]

        def peak_memory(self):
            info = _EXT_LIMIT()
            if not _k32.QueryInformationJobObject(self.handle, 9, ctypes.byref(info), ctypes.sizeof(info), None):
                return None
            return int(info.PeakProcessMemoryUsed)

        def terminate(self, code=TIMEOUT_EXIT_HARD):
            return bool(_k32.TerminateJobObject(self.handle, code))

        def close(self):
            if self.handle:
                _k32.CloseHandle(self.handle)
                self.handle = None
else:
    CREATE_NEW_PROCESS_GROUP = 0
    BELOW_NORMAL_PRIORITY_CLASS = 0
    Job = None

    def _linux_stat(pid):
        with open(f"/proc/{int(pid)}/stat", "rb") as fh:
            data = fh.read().decode("utf-8", "replace")
        return data[data.rfind(")") + 2:].split()

    def proc_alive(pid):
        try:
            os.kill(int(pid), 0)
        except ProcessLookupError:
            return False
        except PermissionError:
            return True
        try:
            return _linux_stat(pid)[0] != "Z"
        except OSError:
            return True

    def _boot_time():
        with open("/proc/stat", "r") as fh:
            for line in fh:
                if line.startswith("btime"):
                    return float(line.split()[1])
        return 0.0

    def proc_create_time(pid):
        try:
            return round(_boot_time() + int(_linux_stat(pid)[19]) / os.sysconf("SC_CLK_TCK"), 2)
        except (OSError, IndexError, ValueError):
            return None

    def proc_cpu_seconds(pid):
        try:
            f = _linux_stat(pid)
            return (int(f[11]) + int(f[12])) / os.sysconf("SC_CLK_TCK")
        except (OSError, IndexError, ValueError):
            return None

    def proc_descendants(pid):
        children = {}
        for name in os.listdir("/proc"):
            if name.isdigit():
                try:
                    children.setdefault(int(_linux_stat(name)[1]), []).append(int(name))
                except (OSError, IndexError, ValueError):
                    pass
        out, todo = [], [int(pid)]
        while todo:
            p = todo.pop()
            for c in children.get(p, []):
                out.append(c)
                todo.append(c)
        return out

    def _linux_preexec(below_normal):
        def fn():
            if below_normal:
                try:
                    os.nice(10)
                except OSError:
                    pass
            try:
                import ctypes as _c
                _c.CDLL(None).prctl(1, signal.SIGKILL)      # PR_SET_PDEATHSIG
            except Exception:
                pass
        return fn


def kill_tree_hard(pid, job=None):
    """Hard kill of a process tree; returns the method used."""
    if IS_WINDOWS:
        if job is not None and job.handle and job.terminate():
            return "TerminateJobObject"
        r = subprocess.run(["taskkill", "/F", "/T", "/PID", str(int(pid))], capture_output=True, text=True)
        return f"taskkill rc={r.returncode}"
    try:
        os.killpg(int(pid), signal.SIGKILL)
        return "killpg SIGKILL"
    except (ProcessLookupError, PermissionError):
        try:
            os.kill(int(pid), signal.SIGKILL)
            return "kill SIGKILL"
        except ProcessLookupError:
            return "already gone"


def graceful_signal(pid):
    """CTRL_BREAK_EVENT to the unit's own process group (Windows) or SIGTERM to its process group (POSIX)."""
    try:
        if IS_WINDOWS:
            os.kill(int(pid), signal.CTRL_BREAK_EVENT)
            return "CTRL_BREAK_EVENT"
        os.killpg(int(pid), signal.SIGTERM)
        return "SIGTERM to process group"
    except OSError as exc:
        return f"graceful signal failed: {exc}"


# ---------------------------------------------------------------------------------------------------------------------
# error classification from an attempt log
def parse_traceback(text):
    lines = [ln for ln in text.splitlines() if not ln.startswith("#SUPERVISOR")]
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("Traceback (most recent call last):"):
            idx = i
    if idx is None:
        return None
    frames = [ln.strip() for ln in lines[idx + 1:] if ln.startswith('  File "')]
    tail = [ln for ln in lines[idx + 1:] if ln.strip() and not ln[:1].isspace()]
    exc_line = tail[-1].strip() if tail else "unknown exception line"
    last_frame = frames[-1] if frames else "no frame"
    exc_type = exc_line.split(":", 1)[0].strip()
    return dict(exc_type=exc_type, exc_line=exc_line, last_frame=last_frame, signature=f"{exc_line} | {last_frame}")


# ---------------------------------------------------------------------------------------------------------------------
# platform record
def unit_python_record(python):
    code = ("import json,sys,platform;v={'python':sys.version.split()[0],'executable':sys.executable,"
            "'platform':platform.platform()}\nfor m in ('numpy','scipy','sklearn','matplotlib','torch','shap'):\n"
            "    try:\n        v[m]=__import__(m).__version__\n    except Exception as e:\n        v[m]='missing: '+repr(e)\n"
            "print(json.dumps(v))")
    try:
        r = subprocess.run([python, "-I", "-X", "utf8", "-c", code], capture_output=True, text=True, timeout=300)
        return json.loads(r.stdout.strip().splitlines()[-1])
    except Exception as exc:
        return dict(error=repr(exc))


def platform_record():
    return dict(os_family="windows" if IS_WINDOWS else os.name, system=platform.system(), release=platform.release(),
                platform=platform.platform(), arch=platform.machine(), processor=platform.processor(),
                cpu_count=os.cpu_count(), python=sys.version.split()[0], python_executable=sys.executable,
                host=socket.gethostname())


def thread_env_names():
    return sorted(k for k in os.environ if k.upper().startswith(THREAD_ENV_PREFIXES))


# ---------------------------------------------------------------------------------------------------------------------
# run root model
class Root:
    def __init__(self, root):
        self.root = os.path.abspath(root)
        j = lambda *p: os.path.join(self.root, *p)
        self.src, self.data, self.ckpt, self.logs = j("src"), j("data"), j("ckpt"), j("logs")
        self.ledger_dir, self.attempts_dir = j("ledger"), j("attempts")
        self.manifest, self.status_md, self.run_status = j("RUN_MANIFEST.json"), j("STATUS.md"), j("run_status.json")
        self.src_manifest, self.lock = j("SRC_MANIFEST.json"), j("supervisor.lock")
        self.attempts_jsonl, self.events_jsonl = j("ledger", "attempts.jsonl"), j("events.jsonl")
        self.units_json, self.exclusion = j("UNITS.json"), j("EXCLUSION_LEDGER.json")
        self.hb_jsonl, self.hb_json = j("heartbeat.jsonl"), j("heartbeat.json")
        self.inventory, self.stop_request = j("ARTIFACT_INVENTORY.json"), j("STOP_REQUEST")

    def rel(self, path):
        return os.path.relpath(path, self.root).replace("\\", "/")

    def abs(self, rel):
        return os.path.join(self.root, *rel.split("/"))


def latest_attempts(records):
    """attempt_id -> latest record version (the ledger is append-only; each status change appends a full record)."""
    cur = {}
    for r in records:
        cur[r["attempt_id"]] = r
    return cur


def attempts_by_unit(latest):
    out = {}
    for r in latest.values():
        out.setdefault(r["unit_id"], []).append(r)
    for v in out.values():
        v.sort(key=lambda r: r["attempt_number"])
    return out


def dir_bytes(path):
    total, n = 0, 0
    for base, _, files in os.walk(path):
        for f in files:
            try:
                total += os.stat(os.path.join(base, f)).st_size
                n += 1
            except OSError:
                pass
    return total, n


# ---------------------------------------------------------------------------------------------------------------------
# init
def durability_preflight(settings, n_units, run_kind):
    t, hb = settings["per_unit_timeout_seconds"], settings["heartbeat_interval_seconds"]
    return {
        "atomic_unit": "gen:<s> (telemetry_generator.py), feat:<s> (run_unit.py feat), model:<s>:<name> (run_unit_first.py "
                       "with the first-alert extension, else run_unit.py); 8 per seed, ascending seed order",
        "planned_unit_count": n_units,
        "checkpoint_path_and_schema": "data/telemetry_seed<s>.npz (Xtr 11400x12, Xval 5700x12, Xtl/Xte 24700x12 float32; "
                                      "ytl, yte, mtr, mte; ev_tl/ev_te JSON); ckpt/feat_seed<s>.npz (X*_F/X*_S for 2277/1137/"
                                      "4937/4937 windows x 48 features, ytl_w, yte_w); ckpt/model_seed<s>_<name>.npz (att_nat, "
                                      "att_occ (3,n_events,12), det, ms_te (4937,), thr) and .json; ckpt/model_seed<s>_<name>"
                                      "_first.npz (att_nat_first, att_occ_first (3,n_events,12), first_idx); attempt ledger "
                                      "ledger/attempts.jsonl (schema rr001-attempt-1)",
        "atomic_write_strategy": "frozen run_unit.py and telemetry_generator.py write their outputs directly; a unit counts "
                                 "only after exit 0 AND full validation, with output SHA-256 in the ledger; outputs of a "
                                 "failed, cancelled, timed-out or invalid attempt are moved into attempts/<unit>/<attempt_id>/ "
                                 "before any rerun (never deleted or overwritten); the extension writes temp+fsync+rename; "
                                 "supervisor state files temp+fsync+os.replace; JSONL appends flushed and fsynced",
        "resume_command": "python -I -B -X utf8 <root>/src/rr001_supervisor.py run --root <root> --allow-seeds <seeds>",
        "resume_validation_rule": "skip (skipped_validated) only if the last attempt is completed AND every output exists and "
                                  "validates (zip CRC, npy header, keys, shapes, dtypes, finite values, replicate "
                                  "completeness, detection-vector and first-alert reconstruction, JSON n_detected) AND every "
                                  "output and input SHA-256 equals the ledger; otherwise outputs are moved aside and the unit "
                                  "reruns under a new attempt ID",
        "interruption_smoke_evidence": "q1-audit/rr001_e0a_20261118/ (A2: graceful stop, hard kill, resume)",
        "per_unit_timeout": f"{t} s, scope per_unit; graceful stop then hard tree kill; exit 124 (graceful) or 137 (hard)",
        "whole_run_watchdog": f"{settings['whole_run_watchdog_seconds']} s, scope whole_run, per controller session",
        "eta_basis_and_margin": settings.get("eta_basis", "planning estimate until E0a measurements replace it"),
        "max_workers_and_thread_limits": "1 worker (sequential units); OMP_NUM_THREADS=1 as code/driver.sh; models.AE sets "
                                         "torch.set_num_threads(1)",
        "disk_ram_resource_preflight": f"free-space reserve {settings['free_space_reserve_bytes']} B checked at start, before "
                                       f"and during every unit; run-root byte ceiling {settings['disk_ceiling_bytes']} B; CPU "
                                       f"ceiling {settings['cpu_ceiling_seconds']} s; peak process memory recorded per attempt "
                                       "(Windows job accounting; Linux VmHWM samples); Windows commit headroom: central "
                                       "resource_snapshot.py before a long launch",
        "progress_heartbeat_path_and_stall_threshold": f"heartbeat.jsonl (append, flushed, fsynced) and heartbeat.json "
                                                       f"(atomic); interval {hb} s plus unit start/end; stall flag after two "
                                                       "intervals without process-tree CPU advance and without a new "
                                                       "checkpoint (flag only; the per-unit timeout bounds a hung unit)",
        "heartbeat_cadence_schema_writer_and_atomicity": "single writer: the controller's heartbeat thread under a lock; "
                                                         "fields of central section 8.1 (timestamp, run_id, unit_id, "
                                                         "attempt_id, pid, phase, phase_started_at, unit_elapsed_seconds, "
                                                         "completed_atomic_units, planned_atomic_units, "
                                                         "last_durable_checkpoint_at, process_tree_cpu_seconds, sampled_pids, "
                                                         "wrapper_cpu_seconds) plus stall flags",
        "heartbeat_advancement_smoke_evidence": "q1-audit/rr001_e0a_20261118/ (A6)",
        "opaque_phase_supervisor_sampling_rule": "the worker is python started directly (no shell, no wrapper); the whole "
                                                 "process tree is sampled: Windows per-attempt Job Object accounting and PID "
                                                 "list; Linux /proc descendants of the worker; wrapper_cpu_seconds is null",
        "raw_output_contract": "the per-unit files above; the per-unit JSON carries native hit/rank rows and is not read "
                               "before E5 (protocol 12.4)",
        "aggregate_script_and_inputs": "src/rr001_analysis.py --mode confirmatory (protocol E5) on data/, ckpt/, "
                                       "INPUT_MANIFEST.json, EXCLUSION_LEDGER.json",
        "plot_script_and_inputs": "not_applicable: the run produces no figure",
        "decision_artifact_path_and_criterion_schema": "out/rr001_result.json (rr001_analysis.write_outputs): per hypothesis "
                                                       "estimate, direction, decision bound and procedure, threshold, "
                                                       "two-sided interval, sensitivity bound, undefined resamples",
        "decision_discriminator_statistics_persisted": "yes (rr001_analysis.evaluate_contrast writes every bound and count)",
        "notification_lifecycle": "notify command " + (settings.get("notify_cmd") and "configured" or "not configured")
                                  + "; best effort STARTED/COMPLETED/FAILED/CONTROLLED_STOP, failures logged in events.jsonl",
        "terminal_status_paths": "STATUS.md, RUN_MANIFEST.json terminal, run_status.json, ARTIFACT_INVENTORY.json, "
                                 "events.jsonl",
        "predecessor_terminal_status_poll_rule": "not_applicable: no predecessor stage; E5 starts only when run_status.json "
                                                 "reads completed/0",
        "container_image_layer_budget": "not_applicable: no container image (local interpreter)",
        "phased_engine_schedule_rule": "not_applicable: no container engine",
        "recovery_merge_equivalence_gate": "resume keeps only units whose inputs and outputs equal the ledger SHA-256 and whose "
                                           "code equals SRC_MANIFEST.json; E5 re-verifies through INPUT_MANIFEST.json",
        "opaque_runtime_bound_admission": "mode=heartbeat; threshold_seconds=300; evidence=q1-audit/rr001_e0a_20261118/; "
                                          "overrun=heartbeat_or_fail_closed",
        "code_snapshot_path_and_sha256": "src/ with SRC_MANIFEST.json (per-file SHA-256)",
        "local_delivery_and_verification_rule": "local run root outside the synchronised tree; promotion into the project "
                                                "follows EXPERIMENT_DURABILITY_AND_RECOVERY.md 11.1/11.2 (hash inventory, "
                                                "member set, byte verification)",
        "partial_result_promotion_policy": "prohibited",
        "run_kind": run_kind,
    }


def cmd_init(args):
    r = Root(args.root)
    if os.path.exists(r.root) and os.listdir(r.root):
        raise Refusal(EXIT_USAGE, f"run root {r.root} exists and is not empty")
    seeds, allow = parse_seeds(args.seeds), parse_seeds(args.allow_seeds)
    outside = sorted(set(seeds) - set(allow))
    if not seeds or outside:
        raise Refusal(EXIT_USAGE, f"seeds outside the explicit allow-list: {outside[:20]}")
    models = tuple(args.models.split(",")) if args.models else MODELS
    if any(m not in MODELS for m in models):
        raise Refusal(EXIT_USAGE, f"unknown model in {models}")
    project = os.path.abspath(args.project) if args.project else os.path.dirname(os.path.dirname(HERE))
    srcs = []
    for name, rel in SRC_FILES:
        p = os.path.join(project, *rel.split("/"))
        if not os.path.isfile(p):
            raise Refusal(EXIT_USAGE, f"source file missing: {p}")
        srcs.append((name, rel, p))
    python = (shutil.which(args.python) or os.path.abspath(args.python)) if args.python else sys.executable
    python = os.path.abspath(python)
    n_seeds = len(seeds)
    cpu_ceiling = args.cpu_ceiling_seconds if args.cpu_ceiling_seconds is not None else \
        3 * PLANNING_CPU_SECONDS_PER_SEED_CAP * n_seeds
    disk_ceiling = args.disk_ceiling_bytes if args.disk_ceiling_bytes is not None else \
        int(2 * PLANNING_BYTES_PER_SEED * n_seeds)
    watchdog = args.watchdog_seconds if args.watchdog_seconds is not None else 1.5 * PLANNING_SECONDS_PER_SEED * n_seeds
    settings = dict(per_unit_timeout_seconds=float(args.per_unit_timeout), heartbeat_interval_seconds=float(args.heartbeat_interval),
                    free_space_reserve_bytes=int(args.reserve_bytes), cpu_ceiling_seconds=float(cpu_ceiling),
                    disk_ceiling_bytes=int(disk_ceiling), whole_run_watchdog_seconds=float(watchdog),
                    kill_grace_seconds=float(args.kill_grace), poll_seconds=DEFAULTS["poll_seconds"],
                    priority=args.priority, max_workers=1, first_alert_extension=not args.no_extension,
                    retry_limits=dict(transient_max_attempts=MAX_ATTEMPTS_TRANSIENT, deterministic_confirmation_reruns=1,
                                      timeout_retries=1, resource_retries=0),
                    eta_basis=args.eta_basis or f"planning estimate {PLANNING_SECONDS_PER_SEED} s per seed (V2 12.2); "
                                                f"watchdog 1.5 x ETA",
                    notify_cmd=args.notify_cmd or None)
    for d in ("", "src", "data", "ckpt", "logs", "ledger", "attempts"):
        os.makedirs(os.path.join(r.root, d), exist_ok=True)
    files = {}
    for name, rel, p in srcs:
        dst = os.path.join(r.src, name)
        shutil.copyfile(p, dst)
        h_src, h_dst = sha256_file(p), sha256_file(dst)
        if h_src != h_dst:
            raise Refusal(EXIT_USAGE, f"copy of {rel} differs from its source")
        files[name] = dict(sha256=h_dst, bytes=os.path.getsize(dst), source=rel)
    src_man = dict(schema="rr001-src-manifest-1", created_at=now_local(), project_root=project, files=files,
                   rule="src/ must hold exactly these files, byte-identical, and no __pycache__; verified on every start")
    atomic_write_json(r.src_manifest, src_man)
    units = units_for(seeds, models)
    run_id = args.run_id or os.path.basename(r.root.rstrip("/\\"))
    upy = unit_python_record(python)
    manifest = dict(
        schema="rr001-run-manifest-1", run_id=run_id, run_kind=args.run_kind, change_id=CHANGE_ID,
        operation_id=OPERATION_ID, purpose=args.purpose, created_at_local=now_local(), created_at_utc=now_utc_compact(),
        platform=platform_record(), project_root=project, run_root=r.root, seeds=seeds, allow_seeds=allow,
        models=list(models), first_alert_extension=not args.no_extension, planned_units=units,
        planned_unit_count=len(units), settings=settings, settings_sha256=sha256_text(canonical_json(settings)),
        unit_environment=dict(python=python, python_flags=list(PY_FLAGS), cwd="src", overrides=UNIT_ENV_OVERRIDES,
                              inherited_environment=True,
                              thread_or_python_variable_names_present_at_init=thread_env_names(),
                              driver_sh_not_replicated=dict(PYTHONPYCACHEPREFIX="/tmp/pyc: no effect under -I (PYTHON* "
                                                            "ignored) and -B prevents bytecode writes"),
                              priority=args.priority),
        unit_python=upy, src_manifest=dict(path="SRC_MANIFEST.json", sha256=sha256_file(r.src_manifest)),
        commands=dict(run=f"python -I -B -X utf8 {os.path.join(r.src, 'rr001_supervisor.py')} run --root {r.root} "
                          f"--allow-seeds {args.allow_seeds}",
                      plan=f"python -I -B -X utf8 {os.path.join(r.src, 'rr001_supervisor.py')} plan --root {r.root} "
                           f"--allow-seeds {args.allow_seeds}"),
        durability_preflight=durability_preflight(settings, len(units), args.run_kind),
        host_selection_basis=args.host_selection_basis or "not_applicable: E0a smoke on the writer's host",
        sessions=[], budget_resets=[], ceiling_changes=[], terminal=None, status="initialized")
    atomic_write_json(r.manifest, manifest)
    atomic_write_json(r.exclusion, dict(schema="rr001-exclusion-ledger-1", run_id=run_id, exclusions=[]))
    atomic_write_json(r.run_status, dict(status="initialized", exit_code=None, run_id=run_id, updated_at=now_local()))
    atomic_write_text(r.status_md, f"# {run_id}\n\nStatus: INITIALIZED ({now_local()})\nPlanned units: {len(units)}\n")
    open(r.attempts_jsonl, "a").close()
    print(json.dumps(dict(initialized=r.root, run_id=run_id, planned_units=len(units), unit_python=upy.get("python"),
                          run_command=manifest["commands"]["run"]), indent=1))
    return 0


# ---------------------------------------------------------------------------------------------------------------------
# controller
class Controller:
    def __init__(self, args):
        self.args = args
        self.r = Root(args.root)
        self.man = None
        self.settings = None
        self.session = None
        self.stop_reason = None
        self.shared_lock = threading.RLock()
        self.cur = dict(unit_id=None, attempt_id=None, pid=None, phase="starting", phase_started_at=now_local(),
                        unit_t0=None, job=None, peak_rss=None)
        self.hb_seq = 0
        self.hb_prev = {}
        self.hb_thread = None
        self.hb_stop = threading.Event()
        self.replace_retries = []
        self.hash_cache = {}
        self.completed_in_session = 0
        self.planned = []
        self.excluded = set()
        self.unit_state = {}
        self.cpu_spent = 0.0
        self.bytes_root = 0
        self.lock_held = False
        self.session_t0 = time.monotonic()

    # ---- recording
    def event(self, kind, **fields):
        rec = dict(at=now_local(), kind=kind, session_id=self.session["session_id"] if self.session else None,
                   pid=os.getpid(), **fields)
        append_jsonl(self.r.events_jsonl, rec)

    def attempt_record(self, rec):
        rec = dict(rec)
        rec["record_version"] = rec.get("record_version", 0) + 1
        rec["recorded_at"] = now_local()
        append_jsonl(self.r.attempts_jsonl, rec)
        return rec

    def save_manifest(self):
        atomic_write_json(self.r.manifest, self.man, self.replace_retries)

    def file_hash(self, path):
        st = os.stat(path)
        key = (path, st.st_size, st.st_mtime_ns)
        h = self.hash_cache.get(key)
        if h is None:
            h = sha256_file(path)
            self.hash_cache[key] = h
        return h, st.st_size, st.st_mtime_ns

    # ---- heartbeat
    def heartbeat(self, reason):
        with self.shared_lock:
            c = dict(self.cur)
            job = c.get("job")
            cpu, pids, disappeared = None, [], []
            if c["pid"]:
                if IS_WINDOWS and job is not None and job.handle:
                    cpu = job.cpu_seconds()
                    pids = job.pids()
                elif not IS_WINDOWS:
                    tree = [c["pid"]] + proc_descendants(c["pid"])
                    vals = [(p, proc_cpu_seconds(p)) for p in tree]
                    pids = [p for p, v in vals if v is not None]
                    cpu = sum(v for _, v in vals if v is not None) if pids else None
                    try:
                        with open(f"/proc/{c['pid']}/status") as fh:
                            for line in fh:
                                if line.startswith("VmHWM:"):
                                    kb = int(line.split()[1]) * 1024
                                    self.cur["peak_rss"] = max(self.cur.get("peak_rss") or 0, kb)
                    except (OSError, ValueError, IndexError):
                        pass
            prev = self.hb_prev if self.hb_prev.get("attempt_id") == c["attempt_id"] else {}
            prev_pids = set(prev.get("sampled_pids", []))
            disappeared = sorted(prev_pids - set(pids))
            delta = (cpu - prev["process_tree_cpu_seconds"]) if (cpu is not None and prev.get("process_tree_cpu_seconds")
                                                                  is not None) else None
            advancing = None if delta is None else delta > 0
            no_adv = (prev.get("no_advance_count", 0) + 1) if advancing is False else 0
            interval = self.settings["heartbeat_interval_seconds"]
            unit_elapsed = round(time.monotonic() - c["unit_t0"], 3) if c["unit_t0"] is not None else None
            done = sum(1 for v in self.unit_state.values() if v in ("completed", "skipped_validated"))
            self.hb_seq += 1
            rec = dict(timestamp=now_local(), epoch=round(time.time(), 3), seq=self.hb_seq, reason=reason,
                       run_id=self.man["run_id"], session_id=self.session["session_id"], supervisor_pid=os.getpid(),
                       host=socket.gethostname(), unit_id=c["unit_id"], attempt_id=c["attempt_id"], pid=c["pid"],
                       phase=c["phase"], phase_started_at=c["phase_started_at"], unit_elapsed_seconds=unit_elapsed,
                       completed_atomic_units=done, planned_atomic_units=len(self.planned),
                       last_durable_checkpoint_at=self.man.get("last_durable_checkpoint_at"),
                       process_tree_cpu_seconds=None if cpu is None else round(cpu, 4), sampled_pids=pids,
                       disappeared_pids=disappeared, wrapper="none", wrapper_cpu_seconds=None,
                       cpu_delta_since_previous=None if delta is None else round(delta, 4), cpu_advancing=advancing,
                       no_advance_count=no_adv,
                       stall_suspected=bool(no_adv >= 2 and unit_elapsed is not None and unit_elapsed >= 2 * interval),
                       peak_process_memory_bytes=(job.peak_memory() if IS_WINDOWS and job is not None and job.handle
                                                  else c.get("peak_rss")),
                       free_disk_bytes=shutil.disk_usage(self.r.root).free, interval_seconds=interval,
                       supervisor_cpu_seconds=round(sum(os.times()[:2]), 3))
            append_jsonl(self.r.hb_jsonl, rec)
            atomic_write_json(self.r.hb_json, rec, self.replace_retries)
            self.hb_prev = rec

    def _hb_loop(self):
        interval = self.settings["heartbeat_interval_seconds"]
        while not self.hb_stop.wait(interval):
            try:
                self.heartbeat("periodic")
            except Exception as exc:          # the heartbeat must never kill the controller; it is recorded
                try:
                    self.event("heartbeat_error", error=repr(exc))
                except Exception:
                    pass

    def set_phase(self, phase, **fields):
        with self.shared_lock:
            self.cur.update(phase=phase, phase_started_at=now_local(), **fields)

    # ---- lock
    def acquire_lock(self):
        info = dict(pid=os.getpid(), host=socket.gethostname(), started_at=now_local(), process_create_time=
                    proc_create_time(os.getpid()), argv=list(sys.argv), run_root=self.r.root)
        evidence = None
        for _ in range(2):
            try:
                fd = os.open(self.r.lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            except FileExistsError:
                if evidence is not None:
                    raise Refusal(EXIT_LOCK_HELD, "lock re-created by another process while clearing a stale lock")
                evidence = self.stale_lock_evidence()
                if not evidence["stale"]:
                    raise Refusal(EXIT_LOCK_HELD, "single-writer lock held: " + json.dumps(evidence, sort_keys=True))
                dest_dir = os.path.join(self.r.attempts_dir, "_stale_locks")
                os.makedirs(dest_dir, exist_ok=True)
                dest = os.path.join(dest_dir, f"{now_utc_compact()}__supervisor.lock")
                os.replace(self.r.lock, dest)
                evidence["moved_to"] = self.r.rel(dest)
                continue
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                fh.write(json.dumps(info, indent=1))
                fh.flush()
                os.fsync(fh.fileno())
            self.lock_held = True
            return info, evidence
        raise Refusal(EXIT_LOCK_HELD, "could not acquire the lock")

    def stale_lock_evidence(self):
        ev = dict(lock_path=self.r.lock, checked_at=now_local())
        try:
            old = read_json(self.r.lock)
        except (OSError, ValueError) as exc:
            old = None
            ev["lock_unreadable"] = repr(exc)
        ev["old_lock"] = old
        interval = (self.settings or {}).get("heartbeat_interval_seconds", DEFAULTS["heartbeat_interval_seconds"])
        ev["threshold_seconds"] = 2 * interval
        if old is None:
            ev.update(stale=False, why="lock unreadable; refusing without evidence")
            return ev
        if old.get("host") != socket.gethostname():
            ev.update(stale=False, why=f"lock held on another host {old.get('host')!r}; liveness cannot be checked here")
            return ev
        pid = old.get("pid")
        alive = bool(pid) and proc_alive(pid)
        ct = proc_create_time(pid) if alive else None
        same = alive and (old.get("process_create_time") is None or ct is None
                          or abs(ct - old["process_create_time"]) < 1.0)
        ev.update(pid_alive=alive, pid_create_time_now=ct, same_process=same)
        last = None
        try:
            last = read_json(self.r.hb_json).get("epoch")
        except (OSError, ValueError):
            recs, _ = read_jsonl(self.r.hb_jsonl)
            last = recs[-1].get("epoch") if recs else None
        if last is None:
            last = parse_iso(old.get("started_at"))
        age = None if last is None else round(time.time() - last, 3)
        ev.update(heartbeat_last_epoch=last, heartbeat_age_seconds=age)
        stale = (not same) and age is not None and age > 2 * interval
        ev.update(stale=stale, why="PID dead (or reused) and heartbeat older than two intervals" if stale else
                  "PID alive, or heartbeat not older than two intervals")
        return ev

    def release_lock(self):
        if self.lock_held:
            try:
                os.remove(self.r.lock)
            except OSError:
                pass
            self.lock_held = False

    # ---- src manifest
    def verify_src(self):
        man = read_json(self.r.src_manifest)
        problems = []
        expected = set(man["files"])
        present = set(os.listdir(self.r.src))
        if present != expected:
            problems.append(f"src/ holds {sorted(present)}, expected exactly {sorted(expected)}")
        for name, meta in man["files"].items():
            p = os.path.join(self.r.src, name)
            if not os.path.isfile(p):
                problems.append(f"missing {name}")
            elif sha256_file(p) != meta["sha256"]:
                problems.append(f"{name} sha256 differs from SRC_MANIFEST.json")
        me = os.path.normcase(os.path.abspath(__file__))
        if me != os.path.normcase(os.path.join(self.r.src, "rr001_supervisor.py")):
            problems.append(f"controller runs from {me}, not from <root>/src")
        return problems, sha256_file(self.r.src_manifest)

    # ---- moving outputs aside
    def move_aside(self, unit_id, attempt_id, label=None):
        moved = []
        dest = os.path.join(self.r.attempts_dir, unit_safe(unit_id), attempt_id + (f"__{label}" if label else ""))
        for rel in unit_outputs(unit_id, self.man["first_alert_extension"]):
            p = self.r.abs(rel)
            folder, base = os.path.dirname(p), os.path.basename(p)
            cands = [p] + [os.path.join(folder, f) for f in (os.listdir(folder) if os.path.isdir(folder) else [])
                           if f.startswith(base + ".tmp-")]
            for c in cands:
                if not os.path.exists(c):
                    continue
                os.makedirs(dest, exist_ok=True)
                target = os.path.join(dest, os.path.basename(c))
                k = 1
                while os.path.exists(target):
                    target = os.path.join(dest, f"{os.path.basename(c)}.{k}")
                    k += 1
                h, size = sha256_file(c), os.path.getsize(c)
                os.replace(c, target)
                moved.append(dict(src=self.r.rel(c), dst=self.r.rel(target), sha256=h, bytes=size))
        return moved

    # ---- unit state
    def ledger(self):
        recs, torn = read_jsonl(self.r.attempts_jsonl)
        return latest_attempts(recs), torn

    def counted_failures(self, attempts, unit_id):
        resets = [parse_iso(b["at"]) for b in self.man.get("budget_resets", []) if b["unit_id"] == unit_id]
        cut = max(resets) if resets else None
        out = []
        for a in attempts:
            if a["status"] in ("failed", "timed_out") or (a["status"] == "cancelled" and a.get("failure_class")
                                                           == "transient"):
                if cut is None or (parse_iso(a["started_at"]) or 0) > cut:
                    out.append(a)
        return out

    def completed_valid(self, a, cache):
        """Full validation and hash equality of a completed attempt's outputs and inputs."""
        ok, detail, _ = validate_unit(self.r.root, a["unit_id"], self.man["first_alert_extension"], cache)
        if not ok:
            return False, "validation: " + detail
        for o in a.get("outputs", []):
            h, size, _ = self.file_hash(self.r.abs(o["path"]))
            if h != o["sha256"] or size != o["bytes"]:
                return False, f"output {o['path']} sha256/bytes differ from the ledger"
        for i in a.get("inputs", []):
            p = self.r.abs(i["path"])
            if not os.path.isfile(p):
                return False, f"input {i['path']} missing"
            h, _, _ = self.file_hash(p)
            if h != i["sha256"]:
                return False, f"input {i['path']} sha256 differs from the one this unit was computed from"
        return True, "outputs valid; output and input SHA-256 equal the ledger"

    # ---- resource checks
    def resource_problem(self, live_cpu=0.0):
        s = self.settings
        free = shutil.disk_usage(self.r.root).free
        if free < s["free_space_reserve_bytes"]:
            return f"free disk {free} B below the reserve {s['free_space_reserve_bytes']} B"
        if self.cpu_spent + live_cpu >= s["cpu_ceiling_seconds"]:
            return f"CPU ceiling reached: {round(self.cpu_spent + live_cpu, 3)} s >= {s['cpu_ceiling_seconds']} s"
        if self.bytes_root >= s["disk_ceiling_bytes"]:
            return f"disk ceiling reached: run-root bytes {self.bytes_root} >= {s['disk_ceiling_bytes']}"
        return None

    def watchdog_expired(self):
        return time.monotonic() - self.session_t0 > self.settings["whole_run_watchdog_seconds"]

    # ---- stop requests
    def request_stop(self, reason):
        if self.stop_reason is None:
            self.stop_reason = reason

    def _signal_handler(self, signum, frame):
        try:
            name = signal.Signals(signum).name
        except ValueError:
            name = str(signum)
        self.request_stop(f"signal {name}")

    def poll_stop_file(self):
        if os.path.exists(self.r.stop_request):
            self.request_stop("STOP_REQUEST file")

    # ---- running one attempt
    def run_attempt(self, unit_id, attempt_number):
        ext = self.man["first_alert_extension"]
        kind, s, m = unit_parts(unit_id)
        attempt_id = f"{unit_safe(unit_id)}__a{attempt_number:02d}__{now_utc_compact()}"
        pre = self.move_aside(unit_id, attempt_id, "preexisting_before_start")
        if pre:
            self.event("preexisting_outputs_moved", unit_id=unit_id, attempt_id=attempt_id, moved=pre)
        inputs = []
        for rel in unit_inputs(unit_id):
            h, size, _ = self.file_hash(self.r.abs(rel))
            inputs.append(dict(path=rel, sha256=h, bytes=size))
        cmd = unit_command(self.man["unit_environment"]["python"], unit_id, ext)
        log_rel = f"logs/{unit_safe(unit_id)}/{attempt_id}.log"
        log_abs = self.r.abs(log_rel)
        os.makedirs(os.path.dirname(log_abs), exist_ok=True)
        env = dict(os.environ)
        env.update(UNIT_ENV_OVERRIDES)
        below = self.settings["priority"] == "below_normal"
        rec = dict(schema="rr001-attempt-1", run_id=self.man["run_id"], session_id=self.session["session_id"],
                   unit_id=unit_id, unit_kind=kind, seed=s, model=m, attempt_id=attempt_id,
                   attempt_number=attempt_number, status="running", failure_class=None, terminal_reason=None,
                   command=cmd, cwd="src", env_overrides=UNIT_ENV_OVERRIDES, priority=self.settings["priority"],
                   src_manifest_sha256=self.session["src_manifest_sha256"], settings_sha256=self.man["settings_sha256"],
                   inputs=inputs, preexisting_moved=pre, started_at=now_local(), ended_at=None, duration_seconds=None,
                   worker_pid=None, worker_create_time=None, exit_code=None, os_returncode=None, timed_out=False,
                   cpu_seconds=None, peak_memory_bytes=None, log_path=log_rel, log_sha256=None, log_bytes=None,
                   outputs=[], validation=None, error_signature=None, moved_aside=[], decision=None)
        logf = open(log_abs, "ab")
        logf.write((f"#SUPERVISOR attempt {attempt_id} unit {unit_id} started {rec['started_at']}\n"
                    f"#SUPERVISOR cwd {self.r.src}\n#SUPERVISOR command {json.dumps(cmd)}\n").encode("utf-8"))
        logf.flush()
        kwargs = dict(cwd=self.r.src, env=env, stdin=subprocess.DEVNULL, stdout=logf, stderr=subprocess.STDOUT)
        if IS_WINDOWS:
            kwargs["creationflags"] = CREATE_NEW_PROCESS_GROUP | (BELOW_NORMAL_PRIORITY_CLASS if below else 0)
        else:
            kwargs["start_new_session"] = True
            kwargs["preexec_fn"] = _linux_preexec(below)
        job = None
        rus0 = None
        if not IS_WINDOWS:
            import resource
            rus0 = resource.getrusage(resource.RUSAGE_CHILDREN)
        t0 = time.monotonic()
        proc = subprocess.Popen(cmd, **kwargs)
        job_error = None
        if IS_WINDOWS:
            try:
                job = Job()
                job.assign(proc)
            except OSError as exc:
                job_error = repr(exc)
                if job is not None:
                    job.close()
                job = None
        rec.update(worker_pid=proc.pid, worker_create_time=proc_create_time(proc.pid), job_object=job is not None,
                   job_error=job_error)
        rec = self.attempt_record(rec)
        with self.shared_lock:
            self.cur.update(unit_id=unit_id, attempt_id=attempt_id, pid=proc.pid, unit_t0=t0, job=job, peak_rss=None)
        self.set_phase("running")
        self.heartbeat("unit_started")
        stop_kind, stop_detail, kill_info = None, None, []
        last_res_check = 0.0
        timeout = self.settings["per_unit_timeout_seconds"]
        while proc.poll() is None:
            time.sleep(self.settings["poll_seconds"])
            self.poll_stop_file()
            elapsed = time.monotonic() - t0
            if stop_kind is None:
                if self.stop_reason is not None:
                    stop_kind, stop_detail = "controlled_stop", self.stop_reason
                elif elapsed > timeout:
                    stop_kind, stop_detail = "timeout", f"wall clock {round(elapsed, 2)} s > {timeout} s"
                elif self.watchdog_expired():
                    stop_kind, stop_detail = "watchdog", "whole-run watchdog expired"
                elif elapsed - last_res_check >= 2.0:
                    last_res_check = elapsed
                    live = (job.cpu_seconds() or 0.0) if job is not None else (proc_cpu_seconds(proc.pid) or 0.0)
                    prob = self.resource_problem(live)
                    if prob:
                        stop_kind, stop_detail = "resource", prob
                if stop_kind is not None:
                    self.set_phase("stopping")
                    kill_info.append(dict(at=now_local(), action=graceful_signal(proc.pid), reason=stop_kind))
                    grace_end = time.monotonic() + self.settings["kill_grace_seconds"]
                    while proc.poll() is None and time.monotonic() < grace_end:
                        time.sleep(0.1)
                    if proc.poll() is None:
                        kill_info.append(dict(at=now_local(), action=kill_tree_hard(proc.pid, job), reason=stop_kind))
                        try:
                            proc.wait(timeout=30)
                        except subprocess.TimeoutExpired:
                            kill_info.append(dict(at=now_local(), action="process still alive 30 s after the hard kill"))
        t1 = time.monotonic()
        rc = proc.returncode
        cpu = peak = None
        if job is not None:
            cpu, peak = job.cpu_seconds(), job.peak_memory()
        elif not IS_WINDOWS:
            import resource
            rus1 = resource.getrusage(resource.RUSAGE_CHILDREN)
            cpu = (rus1.ru_utime - rus0.ru_utime) + (rus1.ru_stime - rus0.ru_stime)
            peak = self.cur.get("peak_rss")
        with self.shared_lock:
            self.cur.update(pid=None, job=None)
        if job is not None:
            job.close()
        logf.write((f"#SUPERVISOR ended {now_local()} os_returncode {rc} stop {stop_kind} {stop_detail or ''}\n")
                   .encode("utf-8"))
        logf.flush()
        os.fsync(logf.fileno())
        logf.close()
        rec.update(ended_at=now_local(), duration_seconds=round(t1 - t0, 3), os_returncode=rc,
                   cpu_seconds=None if cpu is None else round(cpu, 4), peak_memory_bytes=peak, kill_actions=kill_info,
                   log_sha256=sha256_file(log_abs), log_bytes=os.path.getsize(log_abs))
        self.cpu_spent += cpu or 0.0
        with open(log_abs, "r", encoding="utf-8", errors="replace") as fh:
            log_text = fh.read()
        tb = parse_traceback(log_text)
        if stop_kind == "timeout":
            graceful_only = len(kill_info) == 1
            rec.update(status="timed_out", timed_out=True, failure_class="timeout", terminal_reason="timeout",
                       exit_code=TIMEOUT_EXIT_GRACEFUL if graceful_only else TIMEOUT_EXIT_HARD,
                       error_signature=f"TIMEOUT: per-unit wall clock {timeout} s exceeded")
        elif stop_kind == "controlled_stop":
            rec.update(status="cancelled", failure_class=None, terminal_reason=f"controlled_stop ({stop_detail})",
                       exit_code=rc)
        elif stop_kind == "watchdog":
            rec.update(status="cancelled", failure_class=None, terminal_reason="watchdog", exit_code=rc)
        elif stop_kind == "resource":
            rec.update(status="failed", failure_class="resource", terminal_reason=f"resource: {stop_detail}",
                       exit_code=rc)
        elif rc == 0:
            ok, detail, info = validate_unit(self.r.root, unit_id, ext)
            rec["validation"] = dict(ok=ok, detail=detail, info=info)
            if ok:
                outs = []
                for rel in unit_outputs(unit_id, ext):
                    h, size, mt = self.file_hash(self.r.abs(rel))
                    outs.append(dict(path=rel, sha256=h, bytes=size, mtime_ns=mt))
                rec.update(status="completed", exit_code=0, outputs=outs)
            else:
                rec.update(status="failed", failure_class="transient", terminal_reason="output_invalid_after_exit_0",
                           exit_code=0, error_signature=f"OUTPUT_INVALID: {detail}")
        else:
            rec["exit_code"] = rc
            if tb and tb["exc_type"].endswith("MemoryError"):
                rec.update(status="failed", failure_class="resource", terminal_reason="MemoryError",
                           error_signature=tb["signature"])
            elif tb:
                rec.update(status="failed", failure_class="deterministic", terminal_reason="exit_nonzero_traceback",
                           error_signature=tb["signature"])
            else:
                rec.update(status="failed", failure_class="transient", terminal_reason="exit_nonzero_no_traceback "
                           "(external kill or signal not issued by the timeout)",
                           error_signature=f"NO_TRACEBACK: os_returncode={rc}")
        if rec["status"] != "completed":
            rec["moved_aside"] = self.move_aside(unit_id, attempt_id)
        for o in rec.get("outputs", []):
            self.bytes_root += o["bytes"]
        self.bytes_root += rec["log_bytes"] or 0
        rec = self.attempt_record(rec)
        if rec["status"] == "completed":
            self.man["last_durable_checkpoint_at"] = rec["ended_at"]
        self.set_phase("between_units", unit_id=None, attempt_id=None, unit_t0=None)
        self.heartbeat("unit_finished")
        self.event("attempt_finished", unit_id=unit_id, attempt_id=attempt_id, status=rec["status"],
                   failure_class=rec["failure_class"], duration_seconds=rec["duration_seconds"],
                   cpu_seconds=rec["cpu_seconds"])
        return rec

    # ---- decisions
    def decide_after_failure(self, unit_id, attempts):
        """Return ('retry'|'exclude'|'exhausted'|'resource', detail)."""
        fails = self.counted_failures(attempts, unit_id)
        last = fails[-1]
        prev = fails[-2] if len(fails) >= 2 else None
        cls = last.get("failure_class")
        if cls == "resource":
            return "resource", last.get("terminal_reason")
        if cls == "timeout":
            if prev is not None and prev.get("failure_class") == "timeout":
                return "exclude", "timeout"
            return ("exhausted", "transient limit") if len(fails) >= MAX_ATTEMPTS_TRANSIENT else ("retry", "timeout retry")
        if cls == "deterministic":
            if prev is None:
                return "retry", "deterministic confirmation rerun"
            if prev.get("failure_class") == "deterministic" and prev.get("error_signature") == last.get("error_signature") \
                    and [i["sha256"] for i in prev.get("inputs", [])] == [i["sha256"] for i in last.get("inputs", [])]:
                return "exclude", "deterministic"
        return ("exhausted", "transient limit") if len(fails) >= MAX_ATTEMPTS_TRANSIENT else ("retry", "transient retry")

    def exclude_seed(self, unit_id, cls, attempts):
        kind, s, _ = unit_parts(unit_id)
        led = read_json(self.r.exclusion)
        if any(int(e["seed"]) == s for e in led["exclusions"]):
            return
        fails = self.counted_failures(attempts, unit_id)[-2:]
        entry = dict(seed=s, unit_id=unit_id, failure_class=cls, decided_at=now_local(),
                     session_id=self.session["session_id"],
                     attempts=[dict(attempt_id=a["attempt_id"], exit_code=a["exit_code"],
                                    error_signature=a["error_signature"], log_path=a["log_path"],
                                    log_sha256=a["log_sha256"], timed_out=bool(a.get("timed_out")),
                                    os_returncode=a.get("os_returncode")) for a in fails])
        led["exclusions"].append(entry)
        led["updated_at"] = now_local()
        atomic_write_json(self.r.exclusion, led, self.replace_retries)
        self.excluded.add(s)
        self.event("seed_excluded", seed=s, unit_id=unit_id, failure_class=cls,
                   attempts=[a["attempt_id"] for a in fails])

    # ---- terminal
    def write_terminal(self, label, code, reason, extra=None):
        latest, _ = self.ledger()
        by_unit = attempts_by_unit(latest)
        counts = {}
        for u in self.planned:
            st = self.unit_state.get(u, "pending")
            counts[st] = counts.get(st, 0) + 1
        inv = []
        for sub in ("data", "ckpt", "attempts", "logs"):
            base = os.path.join(self.r.root, sub)
            for b, _, files in os.walk(base):
                for f in sorted(files):
                    p = os.path.join(b, f)
                    try:
                        inv.append(dict(path=self.r.rel(p), bytes=os.path.getsize(p), sha256=sha256_file(p)))
                    except OSError:
                        pass
        atomic_write_json(self.r.inventory, dict(schema="rr001-artifact-inventory-1", run_id=self.man["run_id"],
                                                 written_at=now_local(), files=inv), self.replace_retries)
        summary = dict(files=len(inv), bytes=sum(x["bytes"] for x in inv),
                       by_dir={d: dict(files=sum(1 for x in inv if x["path"].startswith(d + "/")),
                                       bytes=sum(x["bytes"] for x in inv if x["path"].startswith(d + "/")))
                               for d in ("data", "ckpt", "attempts", "logs")},
                       inventory_path="ARTIFACT_INVENTORY.json", inventory_sha256=sha256_file(self.r.inventory))
        led = read_json(self.r.exclusion)
        term = dict(label=f"{label}/{code}", status=label, exit_code=code, reason=reason, ended_at=now_local(),
                    session_id=self.session["session_id"], unit_counts=counts,
                    excluded_seeds=sorted(int(e["seed"]) for e in led["exclusions"]),
                    attempts_total=len(latest), cpu_seconds_all_attempts=round(sum((a.get("cpu_seconds") or 0)
                                                                                   for a in latest.values()), 3),
                    artifact_inventory=summary, extra=extra or {})
        self.session.update(ended_at=term["ended_at"], outcome=term["label"], reason=reason,
                            completed_units_this_session=self.completed_in_session,
                            replace_retries=len(self.replace_retries))
        self.man["terminal"] = term
        self.man["status"] = label.lower()
        self.save_manifest()
        status_word = {"COMPLETED": "completed", "CONTROLLED_STOP": "controlled_stop"}.get(label, "failed")
        atomic_write_json(self.r.run_status, dict(status=status_word, exit_code=code, label=term["label"],
                                                  reason=reason, run_id=self.man["run_id"], ended_at=term["ended_at"],
                                                  session_id=self.session["session_id"]), self.replace_retries)
        lines = [f"# {self.man['run_id']}", "", f"Terminal status: **{term['label']}**" + (f" ({reason})" if reason else ""),
                 f"Ended at: {term['ended_at']}", f"Session: {self.session['session_id']} (controller PID {os.getpid()})",
                 f"Planned units: {len(self.planned)}; unit states: {json.dumps(counts, sort_keys=True)}",
                 f"Excluded seeds: {term['excluded_seeds']}", f"Attempts in the ledger: {len(latest)}",
                 f"Artifact inventory: {summary['files']} files, {summary['bytes']} B "
                 f"(ARTIFACT_INVENTORY.json sha256 {summary['inventory_sha256']})",
                 f"Resume command: {self.man['commands']['run']}", ""]
        for u in self.planned:
            hist = by_unit.get(u, [])
            lines.append(f"- {u}: {self.unit_state.get(u, 'pending')}; attempts "
                         + (", ".join(f"{a['attempt_id']}={a['status']}" for a in hist) or "none"))
        atomic_write_text(self.r.status_md, "\n".join(lines) + "\n", self.replace_retries)
        self.event("terminal", label=term["label"], reason=reason)
        self.notify(f"{term['label']} {self.man['run_id']} {reason or ''}")

    def notify(self, msg):
        cmd = self.settings.get("notify_cmd")
        if not cmd:
            return
        try:
            subprocess.run(cmd.split() + [msg], timeout=10, capture_output=True)
        except Exception as exc:
            self.event("notify_failed", error=repr(exc))

    # ---- main
    def main(self):
        a = self.args
        me = os.path.normcase(os.path.abspath(__file__))
        if me != os.path.normcase(os.path.join(self.r.src, "rr001_supervisor.py")):
            raise Refusal(EXIT_USAGE, f"run executes only from <root>/src/rr001_supervisor.py (this is {me})")
        if not os.path.isfile(self.r.manifest):
            raise Refusal(EXIT_USAGE, f"no RUN_MANIFEST.json under {self.r.root}; run init first")
        self.man = read_json(self.r.manifest)
        if self.man.get("schema") != "rr001-run-manifest-1":
            raise Refusal(EXIT_USAGE, "unknown manifest schema")
        self.settings = self.man["settings"]
        allow = parse_seeds(a.allow_seeds)
        outside = sorted(set(self.man["seeds"]) - set(allow))
        if outside:
            raise Refusal(EXIT_USAGE, f"planned seeds outside the command-line allow-list: {outside[:20]}")
        last = self.man.get("terminal") or {}
        if last.get("label") == f"FAILED/{EXIT_RESOURCE_STOP}" and not a.resource_restored:
            raise Refusal(EXIT_USAGE, "the last session ended RESOURCE_STOP; resume needs --resource-restored NOTE")
        if last.get("label") == f"FAILED/{EXIT_TRANSIENT_EXHAUSTED}" and not a.human_reviewed:
            raise Refusal(EXIT_USAGE, "the last session ended TRANSIENT_EXHAUSTED; resume needs --human-reviewed NOTE")
        lock_info, stale = self.acquire_lock()
        # ---- from here on every path writes a terminal status
        code, label, reason, extra = EXIT_INTERNAL_ERROR, "FAILED", "INTERNAL_ERROR", {}
        installed = {}
        self.planned = list(self.man["planned_units"])
        self.session = dict(session_id=f"S{now_utc_compact()}_{os.getpid()}", started_at=now_local(),
                            controller_pid=os.getpid(), controller_create_time=lock_info["process_create_time"],
                            argv=list(sys.argv), host=socket.gethostname(), stale_lock_cleared=stale)
        self.man["sessions"].append(self.session)
        try:
            self.session.update(test_hooks=dict(pause_before=a.test_pause_before,
                                                raise_after_units=a.test_raise_after_units,
                                                controlled_stop_after_units=a.test_controlled_stop_after_units),
                                resource_restored=a.resource_restored, human_reviewed=a.human_reviewed,
                                platform=platform_record(), thread_or_python_variable_names=thread_env_names())
            for prev in self.man["sessions"][:-1]:
                if prev.get("ended_at") is None and prev.get("outcome") is None:
                    prev["outcome"] = "interrupted_unknown"
                    prev["outcome_recorded_by"] = self.session["session_id"]
                    prev["outcome_evidence"] = stale
            self.man["terminal"] = None
            self.man["status"] = "running"
            for sig in ((signal.SIGBREAK, signal.SIGINT) if IS_WINDOWS else (signal.SIGTERM, signal.SIGINT, signal.SIGHUP)):
                installed[sig] = signal.signal(sig, self._signal_handler)
            problems, src_sha = self.verify_src()
            self.session["src_manifest_sha256"] = src_sha
            self.session["src_manifest_problems"] = problems
            self.save_manifest()
            atomic_write_json(self.r.run_status, dict(status="running", exit_code=None, run_id=self.man["run_id"],
                                                      session_id=self.session["session_id"], updated_at=now_local()),
                              self.replace_retries)
            self.event("session_started", stale_lock=stale, src_problems=problems, argv=list(sys.argv))
            if stale:
                self.event("stale_lock_cleared", evidence=stale)
            if a.human_reviewed and last.get("label") == f"FAILED/{EXIT_TRANSIENT_EXHAUSTED}":
                u = (last.get("extra") or {}).get("unit_id")
                if u:
                    self.man["budget_resets"].append(dict(unit_id=u, at=now_local(), note=a.human_reviewed,
                                                          session_id=self.session["session_id"]))
            if problems:
                code, label, reason = EXIT_SRC_MISMATCH, "FAILED", REASONS[EXIT_SRC_MISMATCH]
                extra = dict(problems=problems)
                return code
            self.bytes_root, _ = dir_bytes(self.r.root)
            latest, torn = self.ledger()
            if torn:
                self.event("ledger_torn_lines", lines=torn)
            self.cpu_spent = sum((x.get("cpu_seconds") or 0.0) for x in latest.values())
            self.hb_thread = threading.Thread(target=self._hb_loop, name="heartbeat", daemon=True)
            self.heartbeat("session_started")
            self.hb_thread.start()
            # recover attempts left running by a dead controller
            for att in list(latest.values()):
                if att["status"] == "running":
                    pid = att.get("worker_pid")
                    alive = bool(pid) and proc_alive(pid)
                    same = alive and (att.get("worker_create_time") is None or
                                      abs((proc_create_time(pid) or 0) - att["worker_create_time"]) < 1.0)
                    kill = kill_tree_hard(pid) if same else None
                    fixed = dict(att, status="cancelled", failure_class="transient", terminal_reason="interrupted_unknown",
                                 ended_at=None, recovered_at=now_local(), recovered_by=self.session["session_id"],
                                 orphan_worker_alive=alive, orphan_same_process=same, orphan_kill=kill)
                    fixed["moved_aside"] = self.move_aside(att["unit_id"], att["attempt_id"])
                    self.attempt_record(fixed)
                    self.event("stale_attempt_recovered", attempt_id=att["attempt_id"], unit_id=att["unit_id"],
                               worker_alive=alive, same_process=same, kill=kill, moved=fixed["moved_aside"])
            led = read_json(self.r.exclusion)
            self.excluded = {int(e["seed"]) for e in led["exclusions"]}
            prob = self.resource_problem()
            if prob:
                code, label, reason, extra = EXIT_RESOURCE_STOP, "FAILED", REASONS[EXIT_RESOURCE_STOP], dict(problem=prob)
                return code
            cache = {}
            for unit_id in self.planned:
                kind, s, _ = unit_parts(unit_id)
                if s in self.excluded:
                    self.unit_state[unit_id] = "pending"
                    continue
                latest, _ = self.ledger()
                hist = attempts_by_unit(latest).get(unit_id, [])
                if hist and hist[-1]["status"] == "completed":
                    ok, why = self.completed_valid(hist[-1], cache)
                    if ok:
                        self.unit_state[unit_id] = "skipped_validated"
                        self.event("skipped_validated", unit_id=unit_id, attempt_id=hist[-1]["attempt_id"], why=why)
                        continue
                    inv = dict(hist[-1], status="failed", failure_class="transient",
                               terminal_reason="output_invalid_at_resume", invalid_detail=why,
                               invalidated_at=now_local(), invalidated_by=self.session["session_id"])
                    inv["moved_aside"] = self.move_aside(unit_id, hist[-1]["attempt_id"], "invalid_at_resume")
                    self.attempt_record(inv)
                    self.event("completed_attempt_invalidated", unit_id=unit_id, attempt_id=hist[-1]["attempt_id"],
                               why=why, moved=inv["moved_aside"])
                    cache.pop(("gen", s), None)
                    cache.pop(("feat", s), None)
                for dep in unit_deps(unit_id):
                    if self.unit_state.get(dep) not in ("completed", "skipped_validated"):
                        raise RuntimeError(f"dependency {dep} of {unit_id} is {self.unit_state.get(dep)}")
                while True:
                    latest, _ = self.ledger()
                    hist = attempts_by_unit(latest).get(unit_id, [])
                    fails = self.counted_failures(hist, unit_id)
                    if fails and hist[-1]["status"] != "completed":
                        decision, why = self.decide_after_failure(unit_id, hist)
                        if decision == "exclude":
                            self.exclude_seed(unit_id, why, hist)
                            self.unit_state[unit_id] = "excluded"
                            break
                        if decision == "exhausted":
                            code, label, reason = EXIT_TRANSIENT_EXHAUSTED, "FAILED", REASONS[EXIT_TRANSIENT_EXHAUSTED]
                            extra = dict(unit_id=unit_id, attempts=[x["attempt_id"] for x in fails])
                            self.unit_state[unit_id] = "failed"
                            return code
                        if decision == "resource":
                            code, label, reason = EXIT_RESOURCE_STOP, "FAILED", REASONS[EXIT_RESOURCE_STOP]
                            extra = dict(unit_id=unit_id, problem=why)
                            self.unit_state[unit_id] = "failed"
                            return code
                    self.poll_stop_file()
                    if self.stop_reason is not None:
                        code, label, reason = EXIT_CONTROLLED_STOP, "CONTROLLED_STOP", self.stop_reason
                        return code
                    if self.watchdog_expired():
                        code, label, reason = EXIT_WATCHDOG, "FAILED", REASONS[EXIT_WATCHDOG]
                        return code
                    prob = self.resource_problem()
                    if prob:
                        code, label, reason = EXIT_RESOURCE_STOP, "FAILED", REASONS[EXIT_RESOURCE_STOP]
                        extra = dict(problem=prob, before_unit=unit_id)
                        return code
                    if a.test_pause_before == unit_id and not self.session.get("pause_done"):
                        self.test_pause(unit_id)
                        if self.stop_reason is not None:
                            code, label, reason = EXIT_CONTROLLED_STOP, "CONTROLLED_STOP", self.stop_reason
                            return code
                    self.unit_state[unit_id] = "running"
                    rec = self.run_attempt(unit_id, len(hist) + 1)
                    self.save_manifest()
                    if rec["status"] == "completed":
                        self.unit_state[unit_id] = "completed"
                        self.completed_in_session += 1
                        break
                    self.unit_state[unit_id] = rec["status"]
                    if rec["status"] == "cancelled" and rec["terminal_reason"].startswith("controlled_stop"):
                        code, label, reason = EXIT_CONTROLLED_STOP, "CONTROLLED_STOP", self.stop_reason
                        return code
                    if rec["status"] == "cancelled" and rec["terminal_reason"] == "watchdog":
                        code, label, reason = EXIT_WATCHDOG, "FAILED", REASONS[EXIT_WATCHDOG]
                        return code
                if a.test_raise_after_units is not None and self.completed_in_session >= a.test_raise_after_units:
                    raise RuntimeError(f"test hook: controller exception after {self.completed_in_session} completed units")
                if a.test_controlled_stop_after_units is not None:
                    done = sum(1 for v in self.unit_state.values() if v in ("completed", "skipped_validated"))
                    earlier = [x for x in self.man["sessions"][:-1] if str(x.get("outcome", "")).startswith("CONTROLLED")]
                    if done >= a.test_controlled_stop_after_units and not earlier:
                        self.request_stop("test hook: controlled stop after units")
            code, label, reason = EXIT_COMPLETED, "COMPLETED", None
            return code
        except Exception as exc:
            code, label, reason = EXIT_INTERNAL_ERROR, "FAILED", REASONS[EXIT_INTERNAL_ERROR]
            extra = dict(exception=repr(exc), traceback=traceback.format_exc())
            return code
        finally:
            try:
                self.hb_stop.set()
                if self.hb_thread is not None and self.hb_thread.is_alive():
                    self.hb_thread.join(timeout=10)
                self.set_phase("terminal")
                self.heartbeat("terminal")
            except Exception as exc:
                extra = dict(extra or {}, heartbeat_error=repr(exc))
            try:
                self.write_terminal(label, code, reason, extra)
            finally:
                self.release_lock()
                for sig, old in installed.items():
                    try:
                        signal.signal(sig, old)
                    except (ValueError, OSError):
                        pass
                sys.stdout.flush()
                sys.stderr.flush()

    def test_pause(self, unit_id):
        flag = os.path.join(self.r.root, f"TEST_PAUSED__{unit_safe(unit_id)}")
        release = os.path.join(self.r.root, f"TEST_RELEASE__{unit_safe(unit_id)}")
        atomic_write_text(flag, now_local() + "\n")
        self.event("test_pause", unit_id=unit_id, flag=self.r.rel(flag), release=self.r.rel(release))
        self.set_phase("test_pause")
        t_end = time.monotonic() + 600
        while not os.path.exists(release) and time.monotonic() < t_end:
            self.poll_stop_file()
            if self.stop_reason is not None:
                break
            time.sleep(0.2)
        self.session["pause_done"] = True
        self.event("test_pause_released", unit_id=unit_id, released=os.path.exists(release))


# ---------------------------------------------------------------------------------------------------------------------
# read-only commands
def cmd_plan(args):
    r = Root(args.root)
    man = read_json(r.manifest)
    allow = parse_seeds(args.allow_seeds)
    outside = sorted(set(man["seeds"]) - set(allow))
    if outside:
        raise Refusal(EXIT_USAGE, f"planned seeds outside the allow-list: {outside[:20]}")
    recs, torn = read_jsonl(r.attempts_jsonl)
    by_unit = attempts_by_unit(latest_attempts(recs))
    excluded = {int(e["seed"]) for e in read_json(r.exclusion)["exclusions"]}
    ext = man["first_alert_extension"]
    cache, rows = {}, []
    for u in man["planned_units"]:
        _, s, _ = unit_parts(u)
        hist = by_unit.get(u, [])
        if s in excluded:
            action = "excluded_seed"
        elif not hist:
            action = "run (no attempt yet)"
        elif hist[-1]["status"] == "completed":
            ok, detail, _ = validate_unit(r.root, u, ext, cache)
            same = ok and all(os.path.isfile(r.abs(o["path"])) and sha256_file(r.abs(o["path"])) == o["sha256"]
                              for o in hist[-1].get("outputs", []))
            action = "keep (skipped_validated)" if same else f"move aside and rerun ({detail})"
        elif hist[-1]["status"] == "running":
            action = "recover stale running attempt, move aside, rerun"
        else:
            action = f"rerun after {hist[-1]['status']} ({hist[-1].get('failure_class')})"
        rows.append(dict(unit_id=u, attempts=len(hist), action=action))
    print(json.dumps(dict(run_id=man["run_id"], torn_ledger_lines=torn, units=rows), indent=1))
    return 0


def cmd_status(args):
    r = Root(args.root)
    man = read_json(r.manifest)
    out = dict(run_id=man["run_id"], status=man.get("status"), terminal=man.get("terminal"),
               sessions=[dict(session_id=s["session_id"], started_at=s["started_at"], ended_at=s.get("ended_at"),
                              outcome=s.get("outcome")) for s in man["sessions"]],
               lock_present=os.path.exists(r.lock))
    try:
        out["heartbeat"] = read_json(r.hb_json)
    except (OSError, ValueError):
        out["heartbeat"] = None
    print(json.dumps(out, indent=1))
    return 0


def cmd_validate(args):
    r = Root(args.root)
    man = read_json(r.manifest)
    ok, detail, info = validate_unit(r.root, args.unit, man["first_alert_extension"])
    print(json.dumps(dict(unit=args.unit, ok=ok, detail=detail, info=info), indent=1))
    return 0 if ok else 1


def cmd_selfcheck(args):
    """Platform probe: process-tree CPU sampling, graceful signal delivery and hard tree kill on this host."""
    res = dict(platform=platform_record(), is_windows=IS_WINDOWS)
    burn = "import time\nt=time.time()\nwhile time.time()-t<30:\n    sum(range(200000))\n"
    kw = dict(stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if IS_WINDOWS:
        kw["creationflags"] = CREATE_NEW_PROCESS_GROUP
    else:
        kw["start_new_session"] = True
    p = subprocess.Popen([sys.executable, "-I", "-c", burn], **kw)
    job = None
    if IS_WINDOWS:
        job = Job()
        job.assign(p)
    samples = []
    for _ in range(3):
        time.sleep(1.0)
        if IS_WINDOWS:
            samples.append(dict(cpu=job.cpu_seconds(), pids=job.pids(), peak=job.peak_memory()))
        else:
            samples.append(dict(cpu=sum(proc_cpu_seconds(x) or 0 for x in [p.pid] + proc_descendants(p.pid))))
    res["cpu_samples"] = samples
    res["cpu_advancing"] = all(samples[i + 1]["cpu"] > samples[i]["cpu"] for i in range(len(samples) - 1))
    res["create_time"] = proc_create_time(p.pid)
    res["alive_before"] = proc_alive(p.pid)
    res["graceful"] = graceful_signal(p.pid)
    t0 = time.monotonic()
    while p.poll() is None and time.monotonic() - t0 < 10:
        time.sleep(0.1)
    res["graceful_exit_code"] = p.returncode
    res["graceful_seconds"] = round(time.monotonic() - t0, 3)
    if p.poll() is None:
        res["hard"] = kill_tree_hard(p.pid, job)
        p.wait(timeout=30)
        res["hard_exit_code"] = p.returncode
    res["alive_after"] = proc_alive(p.pid)
    if job is not None:
        res["job_cpu_final"] = job.cpu_seconds()
        job.close()
    print(json.dumps(res, indent=1))
    return 0 if res["cpu_advancing"] and not res["alive_after"] else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init")
    p.add_argument("--root", required=True)
    p.add_argument("--seeds", required=True)
    p.add_argument("--allow-seeds", required=True)
    p.add_argument("--models")
    p.add_argument("--no-extension", action="store_true")
    p.add_argument("--python")
    p.add_argument("--project")
    p.add_argument("--run-id")
    p.add_argument("--run-kind", default="smoke")
    p.add_argument("--purpose", default="E0a acceptance test (scratch root; seeds 0-4 only)")
    p.add_argument("--per-unit-timeout", type=float, default=DEFAULTS["per_unit_timeout_seconds"])
    p.add_argument("--heartbeat-interval", type=float, default=DEFAULTS["heartbeat_interval_seconds"])
    p.add_argument("--reserve-bytes", type=int, default=DEFAULTS["free_space_reserve_bytes"])
    p.add_argument("--cpu-ceiling-seconds", type=float)
    p.add_argument("--disk-ceiling-bytes", type=int)
    p.add_argument("--watchdog-seconds", type=float)
    p.add_argument("--kill-grace", type=float, default=DEFAULTS["kill_grace_seconds"])
    p.add_argument("--priority", choices=("below_normal", "normal"), default="below_normal")
    p.add_argument("--eta-basis")
    p.add_argument("--notify-cmd")
    p.add_argument("--host-selection-basis")
    p = sub.add_parser("run")
    p.add_argument("--root", required=True)
    p.add_argument("--allow-seeds", required=True)
    p.add_argument("--resource-restored")
    p.add_argument("--human-reviewed")
    p.add_argument("--test-pause-before")
    p.add_argument("--test-raise-after-units", type=int)
    p.add_argument("--test-controlled-stop-after-units", type=int)
    for name in ("plan", "status", "validate"):
        p = sub.add_parser(name)
        p.add_argument("--root", required=True)
        if name == "plan":
            p.add_argument("--allow-seeds", required=True)
        if name == "validate":
            p.add_argument("--unit", required=True)
    sub.add_parser("selfcheck")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "init":
            return cmd_init(args)
        if args.cmd == "run":
            return Controller(args).main()
        if args.cmd == "plan":
            return cmd_plan(args)
        if args.cmd == "status":
            return cmd_status(args)
        if args.cmd == "validate":
            return cmd_validate(args)
        return cmd_selfcheck(args)
    except Refusal as exc:
        sys.stderr.write(f"REFUSED ({exc.code}): {exc}\n")
        sys.stderr.flush()
        return exc.code


if __name__ == "__main__":
    sys.exit(main())
