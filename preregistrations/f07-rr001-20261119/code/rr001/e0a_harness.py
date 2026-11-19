#!/usr/bin/env python3
"""F07-RR-001 E0a acceptance-test harness (protocol candidate V2 section 12.5, tests A1-A10; stdlib only).

Date/time: 2026-11-18 16:15 +03:00 (written in E0a; typed stamp, file created about 16:11, see E0A_PROGRESS.md);
           edited 16:14:41 (graceful-stop fallback) and 2026-11-18 16:37 +03:00 (aggregate step, after all tests)
Tool: Claude Code (Windows), E0a writer lane
Model, if known: claude-opus-5-5[1m] / max
Operation ID: f07-rr001-e0a-20261118

Every test runs in its own scratch root under --scratch (default C:/F07_RR001_E0A), only on seeds 0-4, and keeps its
logs, exit codes and small outputs under --evidence (default <project>/q1-audit/rr001_e0a_20261118). The published seeds
0-4 artefacts (data/, ckpt/, results/raw/) are only read. Units and the supervisor run with --python (default: this
interpreter), so the lead can repeat the environment-dependent tests in another environment with --python and --tag.

Usage:  python -I -B -X utf8 code/rr001/e0a_harness.py <test> [--python PY] [--tag T] [--scratch DIR] [--evidence DIR]
Tests:  a1 a2 a3 a4 a5 a6 a7 a8 a9 a10 measure final aggregate (aggregate writes E0A_RESULTS.json; it runs nothing)
A test refuses to reuse an existing scratch root (use --tag for a repeat). Results: <evidence>/results/<test>[_tag].json.
"""
import argparse
import importlib.util
import json
import math
import os
import shutil
import signal
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(os.path.dirname(HERE))
_spec = importlib.util.spec_from_file_location("rr001_supervisor_dev", os.path.join(HERE, "rr001_supervisor.py"))
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)
IS_WINDOWS = S.IS_WINDOWS
SEEDS = (0, 1, 2, 3, 4)
MODELS = S.MODELS
FROZEN = ("code/run_unit.py", "code/models.py", "code/common.py", "code/telemetry_generator.py", "code/driver.sh",
          "code/rr001/rr001_analysis.py", "code/rr001/power_sim.py", "code/rr001/calib_sim.py")
V2_SEC20 = {"code/telemetry_generator.py": "544128bf98b67c1ddc8ddfe76dbcaa2ff2c3867a429ca82cc140e08f14106fd0",
            "code/common.py": "9f327b6536b094b659983efaa5823d325dacf2ffaebbfe1f71d012fa75ceeb12",
            "code/run_unit.py": "5849a82c25ca802b290a1cb276ea885589c1cfdb766fcc95709c4347df5a22b8",
            "code/models.py": "f4d6b23560ca511e9299fddf2dadaed79f9979d7f8c69e5e06318f9983a7d05a",
            "code/driver.sh": "dbab515a16f2436a0a29d61f7e6787a1d0a9d3bc0100ba19116c45656a0ec622",
            "github-telemetry_alarm_xai/code/make_table8_modelfree_salience.py":
                "96d2c2eb53eb581fe3eea061134da5349ab409cbd8db2f25a1028637bd198aff",
            "results/versions.txt": "5958c020e44c330006236c8d3f9b48193d2bac23e0cd3a5f6a9380de438bfdb9",
            "code/rr001/rr001_analysis.py": "186ab9900fcf84d3665a2f9817b95e75352ec0df09949277eca5018484c1b1b1",
            "code/rr001/power_sim.py": "29664555c7f58a6e67cc7bcec4ba5ec4a7c7ee660c766ba94407ad384fd78af6",
            "code/rr001/calib_sim.py": "9ececf581642a3fa65b2196318f2d632fdb325b5bf83940bb5a68e55810a18c1"}
GENEROUS = ["--watchdog-seconds", "7200", "--cpu-ceiling-seconds", "7200", "--disk-ceiling-bytes", "2000000000"]


class H:
    """Harness context: paths, interpreter, logging of every command with its exit code."""

    def __init__(self, args):
        self.args = args
        self.py = os.path.abspath(shutil.which(args.python) or args.python) if args.python else sys.executable
        self.scratch = os.path.abspath(args.scratch)
        self.ev = os.path.abspath(args.evidence)
        self.tag = args.tag
        self.test = args.test
        self.name = args.test + (f"_{args.tag}" if args.tag else "")
        self.logdir = os.path.join(self.ev, "logs", self.name)
        os.makedirs(self.logdir, exist_ok=True)
        os.makedirs(os.path.join(self.ev, "results"), exist_ok=True)
        self.steps = []
        self.result = dict(test=args.test, tag=args.tag, started_at=S.now_local(), python=self.py,
                           harness=os.path.relpath(os.path.abspath(__file__), PROJECT).replace("\\", "/"),
                           harness_sha256=S.sha256_file(os.path.abspath(__file__)), steps=self.steps, checks=[])

    def root(self, suffix):
        r = os.path.join(self.scratch, suffix + (f"_{self.tag}" if self.tag else ""))
        if os.path.exists(r):
            raise SystemExit(f"REFUSED: scratch root {r} exists; use --tag for a repeat")
        return r

    def sup(self, root):
        return [self.py, "-I", "-B", "-X", "utf8", os.path.join(root, "src", "rr001_supervisor.py")]

    def dev_sup(self):
        return [self.py, "-I", "-B", "-X", "utf8", os.path.join(HERE, "rr001_supervisor.py")]

    def run(self, label, cmd, timeout=3600, cwd=None):
        log = os.path.join(self.logdir, f"{len(self.steps):02d}_{label}.log")
        t0 = time.monotonic()
        started = S.now_local()
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                               timeout=timeout, cwd=cwd)
            rc, out, err = r.returncode, r.stdout, r.stderr
        except subprocess.TimeoutExpired as exc:
            rc, out, err = "harness_timeout", str(exc.stdout or ""), str(exc.stderr or "")
        dt = round(time.monotonic() - t0, 3)
        with open(log, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(f"# started {started} duration {dt} s rc {rc}\n# command {json.dumps(cmd)}\n")
            fh.write("# ---- stdout\n" + out + "\n# ---- stderr\n" + err + "\n")
        self.steps.append(dict(label=label, command=cmd, rc=rc, seconds=dt, started_at=started, log=self.rel(log),
                               log_sha256=S.sha256_file(log)))
        return rc, out, err

    def start_bg(self, label, cmd):
        log = os.path.join(self.logdir, f"{len(self.steps):02d}_{label}.log")
        fh = open(log, "ab")
        fh.write(f"# started {S.now_local()}\n# command {json.dumps(cmd)}\n".encode("utf-8"))
        fh.flush()
        kw = dict(stdin=subprocess.DEVNULL, stdout=fh, stderr=subprocess.STDOUT)
        if IS_WINDOWS:
            kw["creationflags"] = S.CREATE_NEW_PROCESS_GROUP
        else:
            kw["start_new_session"] = True
        p = subprocess.Popen(cmd, **kw)
        step = dict(label=label, command=cmd, background=True, pid=p.pid, started_at=S.now_local(), log=self.rel(log))
        self.steps.append(step)
        return p, fh, step

    def finish_bg(self, p, fh, step, timeout=3600):
        try:
            p.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            step["harness_timeout"] = True
            p.kill()
            p.wait()
        fh.write(f"# ended {S.now_local()} rc {p.returncode}\n".encode("utf-8"))
        fh.close()
        step.update(rc=p.returncode, ended_at=S.now_local(), log_sha256=S.sha256_file(self.abs_ev(step["log"])))
        return p.returncode

    def rel(self, p):
        return os.path.relpath(p, self.ev).replace("\\", "/")

    def abs_ev(self, rel):
        return os.path.join(self.ev, *rel.split("/"))

    def check(self, name, ok, detail):
        self.result["checks"].append(dict(name=name, passed=bool(ok), detail=detail))
        print(("PASS " if ok else "FAIL ") + name + ": " + (detail if isinstance(detail, str) else json.dumps(detail))[:400])
        return ok

    def keep_root_files(self, root, label=None):
        """Copy the small state files and logs of a scratch root into the evidence folder (each file < 1 MB)."""
        dest = os.path.join(self.ev, "roots", label or os.path.basename(root))
        kept, skipped = [], []
        for base, dirs, files in os.walk(root):
            relb = os.path.relpath(base, root).replace("\\", "/")
            top = relb.split("/")[0]
            if top in ("data", "ckpt", "src") or (top == "attempts" and relb != "attempts/_stale_locks"
                                                 and not relb.startswith("attempts/_stale_locks")):
                if top == "attempts":
                    for f in files:
                        p = os.path.join(base, f)
                        skipped.append(dict(path=os.path.relpath(p, root).replace("\\", "/"), bytes=os.path.getsize(p),
                                            sha256=S.sha256_file(p), reason="moved-aside output kept in the scratch root"))
                continue
            for f in files:
                p = os.path.join(base, f)
                size = os.path.getsize(p)
                rel = os.path.relpath(p, root).replace("\\", "/")
                if size >= 1_000_000:
                    skipped.append(dict(path=rel, bytes=size, sha256=S.sha256_file(p), reason=">= 1 MB"))
                    continue
                t = os.path.join(dest, *rel.split("/"))
                os.makedirs(os.path.dirname(t), exist_ok=True)
                shutil.copyfile(p, t)
                kept.append(rel)
        self.result.setdefault("kept_roots", []).append(dict(root=root, evidence_copy=self.rel(dest), files=len(kept),
                                                              not_copied=skipped))

    def save(self, verdict, **extra):
        self.result.update(verdict=verdict, ended_at=S.now_local(), **extra)
        out = os.path.join(self.ev, "results", self.name + ".json")
        S.atomic_write_json(out, self.result)
        print(f"VERDICT {self.name}: {verdict}  ({self.rel(out)})")
        return 0 if verdict in ("PASS", "ENV_DEPENDENT") else 1


# ---------------------------------------------------------------------------------------------------------------------
# helpers on run roots
def ledger(root):
    recs, torn = S.read_jsonl(os.path.join(root, "ledger", "attempts.jsonl"))
    return S.latest_attempts(recs), recs, torn


def events(root):
    return S.read_jsonl(os.path.join(root, "events.jsonl"))[0]


def heartbeats(root):
    return S.read_jsonl(os.path.join(root, "heartbeat.jsonl"))[0]


def running_attempt(root):
    latest, _, _ = ledger(root)
    run = [a for a in latest.values() if a["status"] == "running"]
    return run[-1] if run else None


def completed_units(root):
    latest, _, _ = ledger(root)
    return {a["unit_id"]: a for a in latest.values() if a["status"] == "completed"}


def wait_until(pred, timeout, interval=0.25):
    t_end = time.monotonic() + timeout
    while time.monotonic() < t_end:
        v = pred()
        if v:
            return v
        time.sleep(interval)
    return None


def output_snapshot(root):
    snap = {}
    for sub in ("data", "ckpt"):
        d = os.path.join(root, sub)
        if os.path.isdir(d):
            for f in sorted(os.listdir(d)):
                p = os.path.join(d, f)
                st = os.stat(p)
                snap[f"{sub}/{f}"] = dict(sha256=S.sha256_file(p), mtime_ns=st.st_mtime_ns, bytes=st.st_size)
    return snap


def run_status(root):
    return S.read_json(os.path.join(root, "run_status.json"))


def manifest(root):
    return S.read_json(os.path.join(root, "RUN_MANIFEST.json"))


def init_cmd(h, root, seeds="0-4", extra=()):
    return h.dev_sup() + ["init", "--root", root, "--seeds", seeds, "--allow-seeds", "0-4", "--python", h.py,
                          "--project", PROJECT, *extra]


def run_cmd(h, root, extra=()):
    return h.sup(root) + ["run", "--root", root, "--allow-seeds", "0-4", *extra]


def graceful_stop(pid, root=None):
    try:
        if IS_WINDOWS:
            os.kill(pid, signal.CTRL_BREAK_EVENT)
            return "CTRL_BREAK_EVENT to the controller's process group"
        os.kill(pid, signal.SIGTERM)
        return "SIGTERM to the controller"
    except OSError as exc:            # no shared console: fall back to the portable stop file, and say so
        if root is None:
            raise
        with open(os.path.join(root, "STOP_REQUEST"), "w", encoding="utf-8") as fh:
            fh.write(S.now_local() + "\n")
        return f"signal failed ({exc}); STOP_REQUEST file written instead"


def hard_kill_only(p):
    """Hard kill of the controller process itself (not its tree): TerminateProcess on Windows, SIGKILL on POSIX."""
    if IS_WINDOWS:
        p.kill()
        return "TerminateProcess (Popen.kill) of the controller only"
    os.kill(p.pid, signal.SIGKILL)
    return "SIGKILL to the controller only"


def kill_worker(pid):
    """External kill of a unit process, not issued by the supervisor or its timeout."""
    if IS_WINDOWS:
        r = subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture_output=True, text=True)
        return f"taskkill /F /PID {pid} rc={r.returncode}"
    os.kill(pid, signal.SIGKILL)
    return f"SIGKILL {pid}"


def terminal_consistent(root, rc):
    """A10: STATUS.md, RUN_MANIFEST.json terminal, run_status.json and the process exit code agree; end time and artifact
    inventory present and the inventory hash matches."""
    man = manifest(root)
    term = man.get("terminal") or {}
    rs = run_status(root)
    with open(os.path.join(root, "STATUS.md"), encoding="utf-8") as fh:
        status_md = fh.read()
    inv = term.get("artifact_inventory") or {}
    inv_path = os.path.join(root, "ARTIFACT_INVENTORY.json")
    inv_ok = os.path.isfile(inv_path) and S.sha256_file(inv_path) == inv.get("inventory_sha256")
    ok = (term.get("exit_code") == rc and rs.get("exit_code") == rc and rs.get("label") == term.get("label")
          and term.get("label", "x") in status_md and bool(term.get("ended_at")) and inv_ok
          and not os.path.exists(os.path.join(root, "supervisor.lock")))
    return ok, dict(process_rc=rc, terminal_label=term.get("label"), run_status=rs.get("status"),
                    run_status_exit_code=rs.get("exit_code"), ended_at=term.get("ended_at"), reason=term.get("reason"),
                    inventory_files=inv.get("files"), inventory_hash_matches=inv_ok,
                    lock_released=not os.path.exists(os.path.join(root, "supervisor.lock")))


# ---------------------------------------------------------------------------------------------------------------------
# array comparison (stdlib; arrays, not npz file bytes)
def _vals(descr, payload):
    if descr.startswith("<U"):
        return None
    return S._as_array(descr, payload)


def compare_arrays(a, b):
    """a, b: (descr, shape, payload). Returns dict(identical, n_diff, max_abs_diff, nan_mismatch)."""
    if a[0] != b[0] or a[1] != b[1]:
        return dict(identical=False, descr=[a[0], b[0]], shape=[list(a[1]), list(b[1])])
    if a[2] == b[2]:
        return dict(identical=True, n_diff=0, max_abs_diff=0.0)
    va, vb = _vals(a[0], a[2]), _vals(b[0], b[2])
    if va is None:
        return dict(identical=False, n_diff=None, note="text payload differs")
    n_diff, mx, nanm = 0, 0.0, 0
    for x, y in zip(va, vb):
        if x == y:
            continue
        if isinstance(x, float) and math.isnan(x) and math.isnan(y):
            continue
        n_diff += 1
        if isinstance(x, float) and (math.isnan(x) or math.isnan(y)):
            nanm += 1
            continue
        mx = max(mx, abs(float(x) - float(y)))
    return dict(identical=n_diff == 0, n_diff=n_diff, n_total=len(va), max_abs_diff=mx, nan_mismatch=nanm)


def compare_npz(pa, pb):
    za, zb = S.npz_read(pa), S.npz_read(pb)
    out = dict(keys_equal=sorted(za) == sorted(zb), arrays={})
    for k in sorted(set(za) | set(zb)):
        if k not in za or k not in zb:
            out["arrays"][k] = dict(identical=False, note="missing on one side")
        else:
            out["arrays"][k] = compare_arrays(za[k], zb[k])
    out["identical"] = out["keys_equal"] and all(v["identical"] for v in out["arrays"].values())
    out["file_bytes_identical"] = S.sha256_file(pa) == S.sha256_file(pb)
    return out


def native_tuples(json_path):
    with open(json_path, encoding="utf-8") as fh:
        js = json.load(fh)
    return {int(r["k"]): (int(r["hit1"]), int(r["hit3"]), int(r["rank"])) for r in js["attr_native"]}


def json_minus_runtime(path):
    with open(path, encoding="utf-8") as fh:
        js = json.load(fh)
    js.pop("runtime", None)
    return js


def outputs_equal_to_reference(root, ref, seeds, extension=True):
    """npz byte identity (same host) and JSON equality except `runtime`, against a reference root."""
    diffs, n = [], 0
    for s in seeds:
        files = [f"data/telemetry_seed{s}.npz", f"ckpt/feat_seed{s}.npz"]
        for m in MODELS:
            files += [f"ckpt/model_seed{s}_{m}.npz", f"ckpt/model_seed{s}_{m}.json"]
            if extension:
                files.append(f"ckpt/model_seed{s}_{m}_first.npz")
        for rel in files:
            pa, pb = os.path.join(root, *rel.split("/")), os.path.join(ref, *rel.split("/"))
            n += 1
            if not (os.path.isfile(pa) and os.path.isfile(pb)):
                diffs.append(dict(file=rel, why="missing"))
            elif rel.endswith(".json"):
                if json_minus_runtime(pa) != json_minus_runtime(pb):
                    diffs.append(dict(file=rel, why="JSON differs beyond runtime"))
            elif S.sha256_file(pa) != S.sha256_file(pb):
                diffs.append(dict(file=rel, why="npz bytes differ", arrays=compare_npz(pa, pb)["arrays"]))
    return n, diffs


# ---------------------------------------------------------------------------------------------------------------------
# A1
def test_a1(h):
    root = h.root("a1_reference")
    rc, _, _ = h.run("init", init_cmd(h, root, extra=GENEROUS))
    h.check("init", rc == 0, f"rc {rc}")
    rc, _, _ = h.run("run", run_cmd(h, root), timeout=7200)
    term_ok, term = terminal_consistent(root, rc)
    h.check("uninterrupted run COMPLETED/0 with a consistent terminal status", rc == 0 and term_ok, term)
    pub_data, pub_ckpt, pub_raw = (os.path.join(PROJECT, d) for d in ("data", "ckpt", os.path.join("results", "raw")))
    # positive controls of the three comparators, on copies with one perturbed element (same run, before any verdict)
    za = S.npz_read(os.path.join(root, "data", "telemetry_seed0.npz"))
    d, shp, pl = za["Xte"]
    pert = bytearray(pl)
    pert[0] ^= 0x01
    pc_gen = compare_arrays((d, shp, pl), (d, shp, bytes(pert)))
    zm = S.npz_read(os.path.join(root, "ckpt", "model_seed0_lr.npz"))
    d2, shp2, pl2 = zm["det"]
    p2 = bytearray(pl2)
    p2[0] = 1 - p2[0]
    pc_det = compare_arrays((d2, shp2, pl2), (d2, shp2, bytes(p2)))
    tup = native_tuples(os.path.join(root, "ckpt", "model_seed0_lr.json"))
    k0 = sorted(tup)[0]
    tup_p = dict(tup)
    tup_p[k0] = (tup[k0][0], tup[k0][1], tup[k0][2] + 1)
    pc_tup = sum(1 for k in tup if tup[k] != tup_p.get(k))
    pc_ok = (not pc_gen["identical"] and pc_gen["n_diff"] == 1 and not pc_det["identical"] and pc_det["n_diff"] == 1
             and pc_tup == 1)
    h.check("positive control: each comparator flags a copy with one perturbed element", pc_ok,
            dict(generator_array=pc_gen, detection_vector=pc_det, tuple_mismatches=pc_tup))
    gen = {}
    for s in SEEDS:
        c = compare_npz(os.path.join(root, "data", f"telemetry_seed{s}.npz"),
                        os.path.join(pub_data, f"telemetry_seed{s}.npz"))
        gen[s] = dict(arrays_bit_identical=c["identical"], file_bytes_identical=c["file_bytes_identical"],
                      differing=[k for k, v in c["arrays"].items() if not v["identical"]])
    gen_ok = all(v["arrays_bit_identical"] for v in gen.values())
    h.check("P0a/A1 generator arrays bit-identical to data/telemetry_seed0-4.npz", gen_ok, gen)
    feat = {}
    for s in SEEDS:
        c = compare_npz(os.path.join(root, "ckpt", f"feat_seed{s}.npz"), os.path.join(pub_ckpt, f"feat_seed{s}.npz"))
        feat[s] = dict(arrays_bit_identical=c["identical"], differing=[k for k, v in c["arrays"].items()
                                                                       if not v["identical"]])
    h.check("feature units bit-identical to ckpt/feat_seed0-4.npz (information)",
            all(v["arrays_bit_identical"] for v in feat.values()), feat)
    units, det_same, tup_total, tup_equal, tup_pub_total = {}, 0, 0, 0, 0
    for s in SEEDS:
        for m in MODELS:
            c = compare_npz(os.path.join(root, "ckpt", f"model_seed{s}_{m}.npz"),
                            os.path.join(pub_ckpt, f"model_seed{s}_{m}.npz"))
            mine = native_tuples(os.path.join(root, "ckpt", f"model_seed{s}_{m}.json"))
            pub = native_tuples(os.path.join(pub_raw, f"model_seed{s}_{m}.json"))
            eq = sum(1 for k in pub if mine.get(k) == pub[k])
            tup_total += len(mine)
            tup_pub_total += len(pub)
            tup_equal += eq
            dsame = c["arrays"]["det"]["identical"]
            det_same += dsame
            units[f"{s}:{m}"] = dict(det_identical=dsame, tuples_equal=f"{eq}/{len(pub)}", scratch_tuples=len(mine),
                                     arrays={k: {kk: v[kk] for kk in ("identical", "n_diff", "max_abs_diff")
                                                 if kk in v} for k, v in c["arrays"].items()})
    h.check("A1 detection vectors of all 30 units identical to the published units", det_same == 30, f"{det_same}/30")
    h.check("A1 native (hit1, hit3, rank) tuples identical to results/raw", tup_equal == tup_pub_total == tup_total == 624,
            f"{tup_equal} equal of {tup_pub_total} published, {tup_total} in the scratch run (expected 624)")
    model_bit = all(all(v["identical"] for v in u["arrays"].values()) for u in units.values())
    h.check("model-unit arrays bit-identical to the published npz (information)", model_bit,
            {k: [a for a, v in u["arrays"].items() if not v["identical"]] for k, u in units.items()})
    probe = h.run("layout_probe", [h.py, "-I", "-B", "-X", "utf8", os.path.join(root, "src", "rr001_analysis.py"), root,
                                   "--mode", "layout-probe", "--seeds", "0", "--allow-seeds", "0"])
    h.check("T4 rr001_analysis.py --mode layout-probe from <root>/src prints LAYOUT frozen_flat_src",
            probe[0] == 0 and "LAYOUT frozen_flat_src" in probe[1], probe[1].strip()[:300])
    h.check("T4 no __pycache__ in <root>/src", not os.path.exists(os.path.join(root, "src", "__pycache__")),
            sorted(os.listdir(os.path.join(root, "src"))))
    man = manifest(root)
    h.check("T4 SRC_MANIFEST.json verified at the session start", all(not s.get("src_manifest_problems")
                                                                      for s in man["sessions"]),
            [s.get("src_manifest_problems") for s in man["sessions"]])
    h.keep_root_files(root)
    if rc == 0 and gen_ok and det_same == 30 and tup_equal == 624 and pc_ok and term_ok:
        verdict = "PASS"
    elif rc == 0 and gen_ok and pc_ok and term_ok:
        verdict = "ENV_DEPENDENT"
    else:
        verdict = "FAIL"
    return h.save(verdict, root=root, generator=gen, feature_units=feat, model_units=units,
                  model_arrays_bit_identical=model_bit)


# ---------------------------------------------------------------------------------------------------------------------
# A2 (+ A6 second half)
def test_a2(h, ref):
    root = h.root("a2_interrupt")
    h.run("init", init_cmd(h, root, extra=GENEROUS))
    interval = manifest(root)["settings"]["heartbeat_interval_seconds"]
    # session 1: graceful stop during a running unit that has already written partial outputs
    p, fh, st = h.start_bg("run_session1", run_cmd(h, root))
    target = "model:0:iforest"
    part = os.path.join(root, "ckpt", "model_seed0_iforest.json")
    att = wait_until(lambda: (len(completed_units(root)) >= 2 and os.path.exists(part)
                              and (running_attempt(root) or {}).get("unit_id") == target and running_attempt(root)),
                     900)
    h.check("session 1 reached >= 2 completed units and a running unit with partial outputs", att is not None,
            dict(completed=len(completed_units(root)), running=(att or {}).get("attempt_id")))
    snap1 = output_snapshot(root)
    done1 = sorted(completed_units(root))
    sent = graceful_stop(p.pid, root)
    rc1 = h.finish_bg(p, fh, st, timeout=300)
    rs1 = run_status(root)
    latest, _, _ = ledger(root)
    interrupted = latest.get(att["attempt_id"]) if att else None
    h.check("graceful stop: CONTROLLED_STOP/75, the running attempt cancelled, its partial outputs moved aside",
            rc1 == 75 and rs1.get("label") == "CONTROLLED_STOP/75" and interrupted is not None
            and interrupted["status"] == "cancelled" and len(interrupted["moved_aside"]) >= 1
            and all(os.path.isfile(os.path.join(root, *m["dst"].split("/"))) for m in interrupted["moved_aside"]),
            dict(signal=sent, rc=rc1, run_status=rs1.get("label"), attempt=(interrupted or {}).get("status"),
                 moved=(interrupted or {}).get("moved_aside")))
    # session 2: resume, then hard kill of the controller during a running unit with partial outputs
    p, fh, st = h.start_bg("run_session2", run_cmd(h, root))
    target2 = "model:1:iforest"
    part2 = os.path.join(root, "ckpt", "model_seed1_iforest.json")
    att2 = wait_until(lambda: (os.path.exists(part2) and (running_attempt(root) or {}).get("unit_id") == target2
                               and running_attempt(root)), 1200)
    snap2 = output_snapshot(root)
    done2 = sorted(completed_units(root))
    kill = hard_kill_only(p)
    rc2 = h.finish_bg(p, fh, st, timeout=120)
    worker = (att2 or {}).get("worker_pid")
    gone = wait_until(lambda: not S.proc_alive(worker), 30) if worker else None
    h.check("hard kill of the controller: no terminal status written, unit process gone (kill-on-close / PDEATHSIG)",
            att2 is not None and run_status(root).get("status") == "running" and bool(gone),
            dict(kill=kill, rc=rc2, run_status=run_status(root).get("status"), worker_pid=worker,
                 worker_gone=bool(gone), lock_present=os.path.exists(os.path.join(root, "supervisor.lock"))))
    # immediate restart must be refused: the lock is not stale yet (heartbeat younger than two intervals)
    rc3a, _, err3a = h.run("run_session3a_refused", run_cmd(h, root), timeout=120)
    h.check("restart within two heartbeat intervals is refused by the lock (stale only with evidence)",
            rc3a == 3 and "single-writer lock held" in err3a, err3a.strip()[:400])
    hb_last = S.read_json(os.path.join(root, "heartbeat.json"))["epoch"]
    wait_s = max(0.0, hb_last + 2 * interval + 5 - time.time())
    time.sleep(wait_s)
    rc3, _, _ = h.run("run_session3", run_cmd(h, root), timeout=7200)
    term_ok, term = terminal_consistent(root, rc3)
    h.check("resume after the stale lock: COMPLETED/0", rc3 == 0 and term_ok, term)
    evs = events(root)
    man = manifest(root)
    stale = [e for e in evs if e["kind"] == "stale_lock_cleared"]
    rec = [e for e in evs if e["kind"] == "stale_attempt_recovered"]
    h.check("stale lock cleared with evidence (PID dead, heartbeat older than two intervals) and the killed session "
            "recorded interrupted_unknown",
            len(stale) == 1 and stale[0]["evidence"].get("stale") is True and stale[0]["evidence"].get("pid_alive") is False
            and man["sessions"][1].get("outcome") == "interrupted_unknown",
            dict(evidence=stale[0]["evidence"] if stale else None, session2=man["sessions"][1].get("outcome")))
    latest, _, _ = ledger(root)
    rec_att = latest.get((att2 or {}).get("attempt_id"))
    h.check("the hard-killed unit's attempt finalised cancelled/interrupted_unknown, partial outputs moved aside and kept",
            rec_att is not None and rec_att["status"] == "cancelled" and rec_att["terminal_reason"] == "interrupted_unknown"
            and len(rec_att["moved_aside"]) >= 1
            and all(os.path.isfile(os.path.join(root, *m["dst"].split("/"))) for m in rec_att["moved_aside"]),
            dict(record=dict((k, (rec_att or {}).get(k)) for k in ("status", "terminal_reason", "moved_aside")),
                 recovered_events=len(rec)))
    final = output_snapshot(root)
    unchanged1 = [f for f in snap1 if f in final and snap1[f] == final[f]]
    kept1 = [u for u in done1]
    skips = [e for e in evs if e["kind"] == "skipped_validated"]
    s2, s3 = man["sessions"][1]["session_id"], man["sessions"][2]["session_id"]
    skipped2 = sorted({e["unit_id"] for e in skips if e["session_id"] == s2})
    skipped3 = sorted({e["unit_id"] for e in skips if e["session_id"] == s3})
    h.check("units completed before the graceful stop: skipped_validated in session 2, hashes and mtimes unchanged",
            set(kept1) <= set(skipped2) and all(snap1[f] == final[f] for f in snap1 if f in final
                                                and not f.endswith(("iforest.json", "iforest.npz", "iforest_first.npz"))),
            dict(completed_before=kept1, skipped_in_session2=skipped2, unchanged_files=len(unchanged1)))
    h.check("units completed before the hard kill: skipped_validated in session 3, hashes and mtimes unchanged",
            set(done2) <= set(skipped3) and all(snap2[f] == final[f] for f in snap2 if f in final
                                                and "seed1_iforest" not in f),
            dict(completed_before=len(done2), skipped_in_session3=len(skipped3)))
    by_unit = S.attempts_by_unit(latest)
    a_if0, a_if1 = by_unit.get(target, []), by_unit.get(target2, [])
    h.check("the interrupted units got new attempt IDs and completed",
            len(a_if0) == 2 and a_if0[-1]["status"] == "completed" and len(a_if1) == 2 and a_if1[-1]["status"] == "completed"
            and a_if0[0]["attempt_id"] != a_if0[1]["attempt_id"],
            {target: [a["attempt_id"] + "=" + a["status"] for a in a_if0],
             target2: [a["attempt_id"] + "=" + a["status"] for a in a_if1]})
    n, diffs = outputs_equal_to_reference(root, ref, SEEDS)
    h.check("final outputs byte-identical to A1 except the JSON runtime field", not diffs,
            dict(files_compared=n, differences=diffs[:5]))
    hbs = heartbeats(root)
    new_att = [x for x in hbs if x.get("attempt_id") == a_if0[-1]["attempt_id"]] if a_if0 else []
    new_att1 = [x for x in hbs if x.get("attempt_id") == a_if1[-1]["attempt_id"]] if a_if1 else []
    h.check("A6 (second half): heartbeat continues with the new attempt and the new worker PID after each interruption",
            bool(new_att) and bool(new_att1) and new_att[0]["pid"] != (interrupted or {}).get("worker_pid")
            and new_att1[0]["pid"] != (att2 or {}).get("worker_pid")
            and new_att[0]["session_id"] == s2 and new_att1[0]["session_id"] == s3,
            dict(after_graceful=dict(attempt=a_if0[-1]["attempt_id"] if a_if0 else None,
                                     pid=new_att[0]["pid"] if new_att else None,
                                     old_pid=(interrupted or {}).get("worker_pid")),
                 after_hard_kill=dict(attempt=a_if1[-1]["attempt_id"] if a_if1 else None,
                                      pid=new_att1[0]["pid"] if new_att1 else None, old_pid=(att2 or {}).get("worker_pid"))))
    h.keep_root_files(root)
    ok = all(c["passed"] for c in h.result["checks"])
    return h.save("PASS" if ok else "FAIL", root=root, heartbeat_interval_seconds=interval,
                  stale_wait_seconds=round(wait_s, 1))


# ---------------------------------------------------------------------------------------------------------------------
# A3
def _truncate_copy(src, dst):
    with open(src, "rb") as fh:
        data = fh.read()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "wb") as fh:
        fh.write(data[:len(data) // 2])
    return S.sha256_file(dst), len(data) // 2


def test_a3(h, ref):
    root = h.root("a3_truncated")
    h.run("init", init_cmd(h, root, seeds="0", extra=GENEROUS))
    planted = {}
    for rel in ("ckpt/feat_seed0.npz", "ckpt/model_seed0_pca.json"):
        planted[rel] = _truncate_copy(os.path.join(ref, *rel.split("/")), os.path.join(root, *rel.split("/")))
    rc1, _, _ = h.run("run_with_planted_partial_outputs", run_cmd(h, root), timeout=3600)
    evs = events(root)
    pre = [e for e in evs if e["kind"] == "preexisting_outputs_moved"]
    moved_pre = {m["src"]: m for e in pre for m in e["moved"]}
    h.check("truncated npz and JSON planted before their units: moved aside before the unit ran, then recomputed",
            rc1 == 0 and all(r in moved_pre and moved_pre[r]["sha256"] == planted[r][0] for r in planted),
            dict(rc=rc1, moved=moved_pre))
    corrupt = {}
    for rel in ("ckpt/model_seed0_hgb.npz", "ckpt/model_seed0_lr.json"):
        p = os.path.join(root, *rel.split("/"))
        with open(p, "rb") as fh:
            data = fh.read()
        with open(p, "wb") as fh:
            fh.write(data[:len(data) // 2])
        corrupt[rel] = S.sha256_file(p)
    plan_rc, plan_out, _ = h.run("plan_dry_run", h.sup(root) + ["plan", "--root", root, "--allow-seeds", "0-4"])
    h.check("plan (dry run) names the two corrupted units for rerun and keeps the others",
            plan_rc == 0 and plan_out.count("move aside and rerun") == 2, plan_out[-1500:])
    rc2, _, _ = h.run("resume_after_truncation", run_cmd(h, root), timeout=3600)
    evs = events(root)
    inv = [e for e in evs if e["kind"] == "completed_attempt_invalidated"]
    inv_units = sorted(e["unit_id"] for e in inv)
    moved = {m["src"]: m for e in inv for m in e["moved"]}
    latest, _, _ = ledger(root)
    by_unit = S.attempts_by_unit(latest)
    h.check("truncated outputs of completed units detected by validation at resume, moved aside, recomputed",
            rc2 == 0 and inv_units == ["model:0:hgb", "model:0:lr"]
            and all(r in moved and moved[r]["sha256"] == corrupt[r] for r in corrupt)
            and all(by_unit[u][-1]["status"] == "completed" and len(by_unit[u]) == 2 for u in inv_units),
            dict(rc=rc2, invalidated=[dict(unit=e["unit_id"], why=e["why"]) for e in inv], moved=moved))
    n, diffs = outputs_equal_to_reference(root, ref, (0,))
    h.check("recomputed outputs equal the A1 reference (npz bytes; JSON except runtime)", not diffs,
            dict(files=n, differences=diffs[:5]))
    term_ok, term = terminal_consistent(root, rc2)
    h.check("terminal COMPLETED/0", rc2 == 0 and term_ok, term)
    h.keep_root_files(root)
    ok = all(c["passed"] for c in h.result["checks"])
    return h.save("PASS" if ok else "FAIL", root=root, planted=planted, corrupted=corrupt)


# ---------------------------------------------------------------------------------------------------------------------
# A4
def load_ledger_with_runner(h, root, seeds, ledger_path=None):
    """rr001_analysis.load_exclusion_ledger imported from <root>/src (the frozen flat copy)."""
    code = ("import json,sys\nsys.path.insert(0, sys.argv[1])\nimport rr001_analysis as A\n"
            "try:\n    out, h = A.load_exclusion_ledger(sys.argv[2], [int(x) for x in sys.argv[3].split(',')])\n"
            "    print(json.dumps(dict(accepted=True, excluded=sorted(out), sha256=h, layout=A.LAYOUT)))\n"
            "except A.Invalid as exc:\n    print(json.dumps(dict(accepted=False, verdict=exc.verdict, detail=exc.detail)))\n")
    rc, out, err = h.run("load_exclusion_ledger", [h.py, "-I", "-B", "-X", "utf8", "-c", code, os.path.join(root, "src"),
                                                   ledger_path or os.path.join(root, "EXCLUSION_LEDGER.json"),
                                                   ",".join(str(s) for s in seeds)])
    try:
        return json.loads(out.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return dict(accepted=False, error=err[-500:])


def test_a4(h, ref):
    root = h.root("a4_failures")
    h.run("init", init_cmd(h, root, seeds="0,1", extra=GENEROUS))
    p, fh, st = h.start_bg("run", run_cmd(h, root, ["--test-pause-before", "feat:1"]))
    # transient: external kill of model:0:dtree attempt 1 while it runs
    att = wait_until(lambda: ((running_attempt(root) or {}).get("unit_id") == "model:0:dtree" and running_attempt(root)),
                     900)
    time.sleep(1.0)
    killed = kill_worker(att["worker_pid"]) if att else "no running attempt seen"
    # deterministic: corrupt the input copy of feat:1 while the controller pauses before it
    paused = wait_until(lambda: os.path.exists(os.path.join(root, "TEST_PAUSED__feat_1")), 1200)
    corrupt = None
    if paused:
        corrupt = _truncate_copy(os.path.join(root, "data", "telemetry_seed1.npz"),
                                 os.path.join(root, "data", "telemetry_seed1.npz.corrupt-tmp"))
        os.replace(os.path.join(root, "data", "telemetry_seed1.npz.corrupt-tmp"),
                   os.path.join(root, "data", "telemetry_seed1.npz"))
        with open(os.path.join(root, "TEST_RELEASE__feat_1"), "w") as f:
            f.write(S.now_local() + "\n")
    rc = h.finish_bg(p, fh, st, timeout=3600)
    latest, _, _ = ledger(root)
    by_unit = S.attempts_by_unit(latest)
    dt = by_unit.get("model:0:dtree", [])
    h.check("transient failure (external kill, no traceback): retried under a new attempt ID, at most two retries",
            len(dt) == 2 and dt[0]["status"] == "failed" and dt[0]["failure_class"] == "transient"
            and dt[1]["status"] == "completed",
            dict(kill=killed, attempts=[(a["attempt_id"], a["status"], a["failure_class"], a["os_returncode"],
                                         a["error_signature"]) for a in dt]))
    f1 = by_unit.get("feat:1", [])
    h.check("deterministic failure (corrupt input copy): two attempts with the identical signature on identical inputs",
            len(f1) == 2 and all(a["failure_class"] == "deterministic" for a in f1)
            and f1[0]["error_signature"] == f1[1]["error_signature"]
            and [i["sha256"] for i in f1[0]["inputs"]] == [i["sha256"] for i in f1[1]["inputs"]],
            dict(corrupt_input=corrupt, attempts=[(a["attempt_id"], a["exit_code"], a["error_signature"]) for a in f1]))
    led = S.read_json(os.path.join(root, "EXCLUSION_LEDGER.json"))
    acc = load_ledger_with_runner(h, root, [0, 1])
    h.check("exclusion-ledger entry for seed 1 accepted by rr001_analysis.load_exclusion_ledger (from <root>/src)",
            acc.get("accepted") is True and acc.get("excluded") == [1] and led["exclusions"][0]["failure_class"]
            == "deterministic", dict(runner=acc, entry=led["exclusions"]))
    bad = json.loads(json.dumps(led))
    bad["exclusions"][0]["attempts"][0]["log_sha256"] = "0" * 64
    bad_path = os.path.join(root, "EXCLUSION_LEDGER.negative_control.json")
    S.atomic_write_json(bad_path, bad)
    nacc = load_ledger_with_runner(h, root, [0, 1], bad_path)
    h.check("negative control: the same ledger with one altered log hash is rejected", nacc.get("accepted") is False
            and nacc.get("verdict") == "INVALID_EXCLUSION_LEDGER", nacc)
    pend = [u for u in manifest(root)["planned_units"] if u.startswith(("model:1", ))]
    h.check("the excluded seed's remaining units are not run", all(u not in by_unit for u in pend),
            dict(not_run=pend))
    term_ok, term = terminal_consistent(root, rc)
    h.check("terminal COMPLETED/0 with seed 1 excluded", rc == 0 and term_ok and term_ok and
            manifest(root)["terminal"]["excluded_seeds"] == [1], term)
    n, diffs = outputs_equal_to_reference(root, ref, (0,))
    h.check("seed 0 outputs (after the transient retry) equal the A1 reference", not diffs,
            dict(files=n, differences=diffs[:5]))
    h.keep_root_files(root)
    ok = all(c["passed"] for c in h.result["checks"])
    return h.save("PASS" if ok else "FAIL", root=root)


# ---------------------------------------------------------------------------------------------------------------------
# A5
def test_a5(h, timeout_s):
    root = h.root("a5_timeout")
    h.run("init", init_cmd(h, root, seeds="0", extra=GENEROUS + ["--per-unit-timeout", str(timeout_s),
                                                                 "--kill-grace", "5"]))
    rc, _, _ = h.run("run", run_cmd(h, root), timeout=3600)
    latest, _, _ = ledger(root)
    by_unit = S.attempts_by_unit(latest)
    to = [(u, a) for u, al in by_unit.items() for a in al if a["status"] == "timed_out"]
    units_to = sorted({u for u, _ in to})
    first = by_unit.get(units_to[0], []) if units_to else []
    gone = all(not S.proc_alive(a["worker_pid"]) for _, a in to)
    h.check(f"per-unit timeout lowered to {timeout_s} s for this test only: the unit is killed (exit 124/137, tree "
            "killed), retried once, and the second timeout ends the retries",
            len(units_to) == 1 and len(first) == 2 and all(a["timed_out"] and a["exit_code"] in (124, 137) for a in first),
            dict(unit=units_to, attempts=[(a["attempt_id"], a["exit_code"], a["os_returncode"], a["duration_seconds"],
                                           a.get("kill_actions")) for a in first], workers_gone=gone))
    led = S.read_json(os.path.join(root, "EXCLUSION_LEDGER.json"))
    acc = load_ledger_with_runner(h, root, [0])
    h.check("ledger entry with timed_out: true on both attempts, accepted by load_exclusion_ledger",
            acc.get("accepted") is True and led["exclusions"] and led["exclusions"][0]["failure_class"] == "timeout"
            and all(x["timed_out"] is True for x in led["exclusions"][0]["attempts"]), dict(runner=acc,
                                                                                         entry=led["exclusions"]))
    term_ok, term = terminal_consistent(root, rc)
    h.check("terminal COMPLETED/0 with seed 0 excluded", rc == 0 and term_ok, term)
    h.keep_root_files(root)
    ok = all(c["passed"] for c in h.result["checks"])
    return h.save("PASS" if ok else "FAIL", root=root, per_unit_timeout_seconds_for_this_test=timeout_s)


# ---------------------------------------------------------------------------------------------------------------------
# A6
def test_a6(h, a2_result_path=None):
    root = h.root("a6_liveness")
    h.run("init", init_cmd(h, root, seeds="0", extra=GENEROUS + ["--heartbeat-interval", "1"]))
    rc, _, _ = h.run("run", run_cmd(h, root), timeout=3600)
    hbs = heartbeats(root)
    best = None
    for a in {x["attempt_id"] for x in hbs if x.get("attempt_id")}:
        seq = [x for x in hbs if x.get("attempt_id") == a and x["phase"] == "running"
               and x.get("process_tree_cpu_seconds") is not None]
        pairs = [(seq[i], seq[i + 1]) for i in range(len(seq) - 1)
                 if seq[i + 1]["epoch"] > seq[i]["epoch"]
                 and seq[i + 1]["process_tree_cpu_seconds"] > seq[i]["process_tree_cpu_seconds"]]
        if best is None or len(pairs) > best[1]:
            best = (a, len(pairs), [dict(seq=x["seq"], timestamp=x["timestamp"], cpu=x["process_tree_cpu_seconds"],
                                         pids=x["sampled_pids"], unit_elapsed=x["unit_elapsed_seconds"]) for x in seq[:6]])
    h.check("two advancing heartbeats (timestamp and process-tree CPU) during one running unit (interval lowered to 1 s "
            "for this test only)", best is not None and best[1] >= 2, dict(attempt=best[0] if best else None,
                                                                          advancing_pairs=best[1] if best else 0,
                                                                          first_samples=best[2] if best else None))
    fields = ("timestamp", "run_id", "unit_id", "attempt_id", "pid", "phase", "phase_started_at", "unit_elapsed_seconds",
              "completed_atomic_units", "planned_atomic_units", "last_durable_checkpoint_at", "process_tree_cpu_seconds",
              "sampled_pids", "wrapper_cpu_seconds")
    h.check("heartbeat records carry the central section 8.1 fields", all(all(f in x for f in fields) for x in hbs),
            dict(records=len(hbs), fields=list(fields)))
    h.check("heartbeat.json equals the last heartbeat.jsonl record (atomic snapshot)",
            S.read_json(os.path.join(root, "heartbeat.json")) == hbs[-1], hbs[-1].get("seq"))
    h.check("no stall flag during a healthy run", not any(x.get("stall_suspected") for x in hbs),
            sum(1 for x in hbs if x.get("stall_suspected")))
    term_ok, term = terminal_consistent(root, rc)
    h.check("terminal COMPLETED/0", rc == 0 and term_ok, term)
    if a2_result_path and os.path.isfile(a2_result_path):
        a2 = S.read_json(a2_result_path)
        c = [x for x in a2["checks"] if x["name"].startswith("A6 (second half)")]
        h.check("A6 second half taken from A2: heartbeat resumes with the new attempt and PID", bool(c) and c[0]["passed"],
                c[0]["detail"] if c else "A2 result missing")
    h.keep_root_files(root)
    ok = all(c["passed"] for c in h.result["checks"])
    return h.save("PASS" if ok else "FAIL", root=root, heartbeat_interval_seconds_for_this_test=1)


# ---------------------------------------------------------------------------------------------------------------------
# A7
def test_a7(h, ref):
    root = h.root("a7_noext")
    h.run("init", init_cmd(h, root, extra=GENEROUS + ["--no-extension"]))
    rc, _, _ = h.run("run", run_cmd(h, root), timeout=7200)
    h.check("run without the extension COMPLETED/0", rc == 0, f"rc {rc}")
    n, diffs = outputs_equal_to_reference(root, ref, SEEDS, extension=False)
    h.check("primary arrays (and files) with the extension identical to a run without it: data, feature units, model npz "
            "byte-identical; model JSON identical except runtime", not diffs, dict(files=n, differences=diffs[:5]))
    latest, _, _ = ledger(ref)
    ext_ok = [a for a in latest.values() if a["status"] == "completed" and a["unit_kind"] == "model"
              and any(o["path"].endswith("_first.npz") for o in a["outputs"]) and a["validation"]["ok"]]
    h.check("extension files present for all 30 A1 units and valid under the supervisor's validation",
            len(ext_ok) == 30, f"{len(ext_ok)}/30")
    out_dir = os.path.join(h.ev, "results", "a7_design_on_a1")
    rc2, out2, err2 = h.run("rr001_analysis_design_on_a1", [h.py, "-I", "-B", "-X", "utf8",
                                                             os.path.join(ref, "src", "rr001_analysis.py"), ref, "--mode",
                                                             "design", "--seeds", "0-4", "--allow-seeds", "0-4",
                                                             "--procedure", "percentile_1_240", "--data-dir",
                                                             os.path.join(ref, "data"), "--ckpt-dir",
                                                             os.path.join(ref, "ckpt"), "--published-dir",
                                                             os.path.join(ref, "ckpt"), "--out", out_dir], timeout=1800)
    res = S.read_json(os.path.join(out_dir, "rr001_result.json")) if os.path.isfile(os.path.join(out_dir,
                                                                                               "rr001_result.json")) else {}
    fa = res.get("descriptive", {}).get("coupling", {}).get("first_alert", {})
    h.check("rr001_analysis (format validation of section 12.3) accepts the extension files and runs the native and "
            "occlusion first-alert contrasts", rc2 == 0 and res.get("first_alert_extension_present") is True
            and isinstance(fa.get("first_native_minus_feature"), dict)
            and isinstance(fa.get("first_occlusion_minus_feature"), dict),
            dict(rc=rc2, verdict=res.get("verdict"), present=res.get("first_alert_extension_present")))
    shrink = os.path.join(out_dir, "rr001_events.csv")
    if os.path.isfile(shrink) and os.path.getsize(shrink) >= 1_000_000:
        os.replace(shrink, os.path.join(h.scratch, f"a7_rr001_events{('_' + h.tag) if h.tag else ''}.csv"))
    h.keep_root_files(root)
    ok = all(c["passed"] for c in h.result["checks"])
    return h.save("PASS" if ok else "FAIL", root=root, reference=ref)


# ---------------------------------------------------------------------------------------------------------------------
# A8
def test_a8(h, ref, a1_verdict):
    src = os.path.join(ref, "src", "rr001_analysis.py")
    base = [h.py, "-I", "-B", "-X", "utf8", src]
    outd = os.path.join(h.ev, "results", "a8")
    rc, out, _ = h.run("positive_control_scratch", base + [ref, "--mode", "positive-control", "--seeds", "0-4",
                                                           "--allow-seeds", "0-4", "--data-dir", os.path.join(ref, "data"),
                                                           "--ckpt-dir", os.path.join(ref, "ckpt"), "--published-dir",
                                                           os.path.join(ref, "ckpt"), "--out",
                                                           os.path.join(outd, "pc_scratch")], timeout=1800)
    n_pass = out.count("\nPASS ") + (1 if out.startswith("PASS ") else 0)
    n_fail = out.count("\nFAIL ") + (1 if out.startswith("FAIL ") else 0)
    h.check("positive-control mode on the scratch outputs (published-dir = scratch ckpt)", rc in (0, 2),
            f"rc {rc}; {n_pass} PASS / {n_fail} FAIL (22/22 expected only when the scratch units equal the published ones)")
    pc_scratch = dict(rc=rc, passed=n_pass, failed=n_fail)
    rc_b, out_b, _ = h.run("positive_control_scratch_vs_results_raw",
                           base + [ref, "--mode", "positive-control", "--seeds", "0-4", "--allow-seeds", "0-4",
                                   "--data-dir", os.path.join(ref, "data"), "--ckpt-dir", os.path.join(ref, "ckpt"),
                                   "--published-dir", os.path.join(PROJECT, "results", "raw"), "--out",
                                   os.path.join(outd, "pc_scratch_vs_raw")], timeout=1800)
    pc_raw = dict(rc=rc_b, passed=out_b.count("PASS "), failed=out_b.count("FAIL "))
    h.check("positive-control: scratch checkpoints against the published results/raw JSON (information)",
            rc_b in (0, 2), pc_raw)
    rc_c, out_c, _ = h.run("positive_control_project_control", base + [PROJECT, "--mode", "positive-control", "--seeds",
                                                                        "0-4", "--allow-seeds", "0-4", "--out",
                                                                        os.path.join(outd, "pc_project")], timeout=1800)
    h.check("control: positive-control from the flat src/ copy on the project's own checkpoints is 22/22",
            rc_c == 0 and out_c.count("PASS ") == 22 and "POSITIVE CONTROL PASSED" in out_c,
            f"rc {rc_c}; {out_c.count('PASS ')} PASS")
    rc_d, out_d, _ = h.run("design_scratch", base + [ref, "--mode", "design", "--seeds", "0-4", "--allow-seeds", "0-4",
                                                     "--procedure", "percentile_1_240", "--data-dir",
                                                     os.path.join(ref, "data"), "--ckpt-dir", os.path.join(ref, "ckpt"),
                                                     "--published-dir", os.path.join(ref, "ckpt"), "--out",
                                                     os.path.join(outd, "design_scratch")], timeout=1800)
    h.check("design mode runs on the scratch outputs (EXPLORATORY_DESIGN_RUN)", rc_d == 0
            and "verdict: EXPLORATORY_DESIGN_RUN" in out_d, out_d[:200])
    ev_csv = os.path.join(outd, "design_scratch", "rr001_events.csv")
    if os.path.isfile(ev_csv) and os.path.getsize(ev_csv) >= 1_000_000:
        os.replace(ev_csv, os.path.join(h.scratch, f"a8_design_events{('_' + h.tag) if h.tag else ''}.csv"))
    view = os.path.join(h.scratch, "a8_view" + (f"_{h.tag}" if h.tag else ""))
    if os.path.exists(view):
        raise SystemExit(f"REFUSED: {view} exists")
    for sub in ("data", "ckpt", os.path.join("results", "raw")):
        os.makedirs(os.path.join(view, sub))
    for s in SEEDS:
        shutil.copyfile(os.path.join(ref, "data", f"telemetry_seed{s}.npz"), os.path.join(view, "data",
                                                                                          f"telemetry_seed{s}.npz"))
        shutil.copyfile(os.path.join(ref, "ckpt", f"feat_seed{s}.npz"), os.path.join(view, "ckpt", f"feat_seed{s}.npz"))
        for m in MODELS:
            shutil.copyfile(os.path.join(ref, "ckpt", f"model_seed{s}_{m}.npz"),
                            os.path.join(view, "ckpt", f"model_seed{s}_{m}.npz"))
            shutil.copyfile(os.path.join(ref, "ckpt", f"model_seed{s}_{m}.json"),
                            os.path.join(view, "results", "raw", f"model_seed{s}_{m}.json"))
    st_root = os.path.join(h.scratch, "a8_selftest_scratch" + (f"_{h.tag}" if h.tag else ""))
    os.makedirs(st_root, exist_ok=False)
    rc_e, out_e, _ = h.run("selftest_on_scratch_view", base + [view, "--mode", "selftest", "--seeds", "0-4",
                                                               "--allow-seeds", "0-4", "--scratch-root", st_root],
                           timeout=1800)
    m_e = [ln for ln in out_e.splitlines() if ln.startswith("SELFTEST")]
    h.check("selftest from the flat src/ copy on a project-shaped view of the scratch outputs "
            "(--scratch-root under the E0a scratch root)", rc_e == 0 and m_e and "(29/29)" in m_e[-1],
            m_e[-1] if m_e else out_e[-400:])
    rc_f, out_f, _ = h.run("selftest_on_project", base + [PROJECT, "--mode", "selftest", "--seeds", "0-4",
                                                          "--allow-seeds", "0-4", "--scratch-root", st_root],
                           timeout=1800)
    m_f = [ln for ln in out_f.splitlines() if ln.startswith("SELFTEST")]
    h.check("selftest from the flat src/ copy on the project's stored seeds 0-4 (read-only)", rc_f == 0 and m_f
            and "(29/29)" in m_f[-1], m_f[-1] if m_f else out_f[-400:])
    h.check("selftest scratch copies were removed (only under the E0a scratch root)", os.listdir(st_root) == [],
            os.listdir(st_root))
    created_before = set(os.listdir(ref))
    rc_g, out_g, err_g = h.run("confirmatory_refusal", base + [ref, "--mode", "confirmatory", "--seeds", "22000-22599",
                                                               "--allow-seeds", "22000-22599"])
    h.check("confirmatory mode refuses while FRESH_BLOCK is unset (argument-level refusal; nothing read or written)",
            rc_g != 0 and "REFUSED: FRESH_BLOCK is unset" in (out_g + err_g) and set(os.listdir(ref)) == created_before,
            (out_g + err_g).strip()[:300])
    rc_h, out_h, err_h = h.run("confirmatory_refusal_used_seeds", base + [ref, "--mode", "confirmatory", "--seeds", "0-4",
                                                                          "--allow-seeds", "0-4"])
    h.check("confirmatory mode also refuses the used seeds 0-4", rc_h != 0 and "already used seed" in (out_h + err_h),
            (out_h + err_h).strip()[:300])
    ok = all(c["passed"] for c in h.result["checks"])
    return h.save("PASS" if ok else "FAIL", reference=ref, a1_verdict=a1_verdict, positive_control_scratch=pc_scratch,
                  positive_control_scratch_vs_raw=pc_raw, view=view)


# ---------------------------------------------------------------------------------------------------------------------
# A9
def test_a9(h):
    root = h.root("a9_lock")
    h.run("init", init_cmd(h, root, seeds="0", extra=GENEROUS))
    p, fh, st = h.start_bg("run_first", run_cmd(h, root))
    att = wait_until(lambda: running_attempt(root), 600)
    lock_before = S.sha256_file(os.path.join(root, "supervisor.lock"))
    rc2, out2, err2 = h.run("run_second_refused", run_cmd(h, root), timeout=120)
    second_pid = None
    for line in err2.splitlines():
        if "single-writer lock held" in line:
            second_pid = "refused"
    lock_after = S.sha256_file(os.path.join(root, "supervisor.lock"))
    rc1 = h.finish_bg(p, fh, st, timeout=3600)
    evs = events(root)
    pids = {e["pid"] for e in evs}
    h.check("second supervisor on the same root refused by the single-writer lock (rc 3), lock unchanged",
            att is not None and rc2 == 3 and "single-writer lock held" in err2 and lock_before == lock_after,
            dict(rc=rc2, stderr=err2.strip()[:500], lock_unchanged=lock_before == lock_after))
    h.check("the refused process wrote no event (every events.jsonl record comes from the first controller)",
            pids == {st["pid"]}, dict(event_pids=sorted(pids), first_controller=st["pid"]))
    term_ok, term = terminal_consistent(root, rc1)
    h.check("the first controller completed normally (COMPLETED/0)", rc1 == 0 and term_ok, term)
    h.keep_root_files(root)
    ok = all(c["passed"] for c in h.result["checks"])
    return h.save("PASS" if ok else "FAIL", root=root)


# ---------------------------------------------------------------------------------------------------------------------
# A10
def test_a10(h, central):
    paths = {}
    # FAILED/73 controller exception
    r = h.root("a10_exception")
    h.run("exception_init", init_cmd(h, r, seeds="0", extra=GENEROUS))
    rc, _, _ = h.run("exception_run", run_cmd(h, r, ["--test-raise-after-units", "2"]))
    ok, d = terminal_consistent(r, rc)
    h.check("controller exception -> FAILED/73 with end time and inventory", rc == 73 and ok
            and "traceback" in (manifest(r)["terminal"].get("extra") or {}), d)
    paths["exception"] = r
    # FAILED/72 watchdog
    r = h.root("a10_watchdog")
    h.run("watchdog_init", init_cmd(h, r, seeds="0", extra=["--watchdog-seconds", "6", "--cpu-ceiling-seconds", "7200",
                                                            "--disk-ceiling-bytes", "2000000000"]))
    rc, _, _ = h.run("watchdog_run", run_cmd(h, r))
    ok, d = terminal_consistent(r, rc)
    h.check("whole-run watchdog (6 s for this test) -> FAILED/72", rc == 72 and ok, d)
    paths["watchdog"] = r
    # FAILED/71 resource stop (disk ceiling) and the resume refusal without --resource-restored
    r = h.root("a10_resource")
    h.run("resource_init", init_cmd(h, r, seeds="0", extra=["--watchdog-seconds", "7200", "--cpu-ceiling-seconds", "7200",
                                                            "--disk-ceiling-bytes", "4000000"]))
    rc, _, _ = h.run("resource_run", run_cmd(h, r))
    ok, d = terminal_consistent(r, rc)
    h.check("run-root byte ceiling (4 MB for this test) -> FAILED/71 RESOURCE_STOP, no exclusion", rc == 71 and ok
            and manifest(r)["terminal"]["excluded_seeds"] == [], d)
    rc_b, _, err_b = h.run("resource_resume_refused", run_cmd(h, r))
    h.check("resume after RESOURCE_STOP without --resource-restored is refused and writes nothing", rc_b == 2
            and "resource-restored" in err_b and manifest(r)["terminal"]["label"] == "FAILED/71", err_b.strip()[:300])
    paths["resource"] = r
    # FAILED/70 transient exhausted (three external kills of the same unit), refusal, human-reviewed resume
    r = h.root("a10_transient")
    h.run("transient_init", init_cmd(h, r, seeds="0", extra=GENEROUS))
    p, fh, st = h.start_bg("transient_run", run_cmd(h, r))
    seen, kills = set(), []
    for _ in range(3):
        att = wait_until(lambda: ((running_attempt(r) or {}).get("unit_id") == "model:0:dtree"
                                  and running_attempt(r)["attempt_id"] not in seen and running_attempt(r)), 900)
        if not att:
            break
        seen.add(att["attempt_id"])
        time.sleep(1.0)
        kills.append(kill_worker(att["worker_pid"]))
    rc = h.finish_bg(p, fh, st, timeout=1800)
    ok, d = terminal_consistent(r, rc)
    h.check("three transient failures of one unit -> FAILED/70 TRANSIENT_EXHAUSTED, no automatic exclusion",
            rc == 70 and ok and manifest(r)["terminal"]["excluded_seeds"] == [], dict(kills=kills, **d))
    rc_b, _, err_b = h.run("transient_resume_refused", run_cmd(h, r))
    h.check("resume after TRANSIENT_EXHAUSTED without --human-reviewed is refused", rc_b == 2 and "human-reviewed" in err_b,
            err_b.strip()[:300])
    rc_c, _, _ = h.run("transient_resume_reviewed", run_cmd(h, r, ["--human-reviewed", "E0a A10 test: kills were "
                                                                                       "injected by the harness"]))
    ok_c, d_c = terminal_consistent(r, rc_c)
    h.check("resume with --human-reviewed resets that unit's retry budget and completes (COMPLETED/0)", rc_c == 0 and ok_c,
            d_c)
    paths["transient"] = r
    # FAILED/74 src manifest mismatch
    r = h.root("a10_src_mismatch")
    h.run("src_init", init_cmd(h, r, seeds="0", extra=GENEROUS))
    with open(os.path.join(r, "src", "common.py"), "a", encoding="utf-8") as fh2:
        fh2.write("# E0a A10: deliberate change of the scratch copy\n")
    rc, _, _ = h.run("src_run", run_cmd(h, r))
    ok, d = terminal_consistent(r, rc)
    h.check("a changed src/ copy -> FAILED/74 SRC_MANIFEST_MISMATCH before any unit", rc == 74 and ok
            and not os.listdir(os.path.join(r, "data")), d)
    paths["src_mismatch"] = r
    # CONTROLLED_STOP/75 restarted by central controlled_exit_supervisor.py -> COMPLETED/0
    r = h.root("a10_controlled_exit")
    h.run("ces_init", init_cmd(h, r, seeds="0", extra=GENEROUS))
    rc, out, _ = h.run("ces_run", [h.py, "-X", "utf8", central, "--status-file", os.path.join(r, "run_status.json"),
                                   "--controlled-exit-code", "75", "--max-controlled-restarts", "1", "--",
                                   *run_cmd(h, r, ["--test-controlled-stop-after-units", "3"])], timeout=3600)
    man = manifest(r)
    outcomes = [s.get("outcome") for s in man["sessions"]]
    h.check("CONTROLLED_STOP/75 read by central controlled_exit_supervisor.py, restarted once, COMPLETED/0",
            rc == 0 and outcomes == ["CONTROLLED_STOP/75", "COMPLETED/0"] and "PASS controlled-exit supervisor rc=0" in out,
            dict(rc=rc, outcomes=outcomes, wrapper=out.strip()[-300:]))
    paths["controlled_exit"] = r
    for k, r in paths.items():
        h.keep_root_files(r)
    ok = all(c["passed"] for c in h.result["checks"])
    return h.save("PASS" if ok else "FAIL", roots=paths)


# ---------------------------------------------------------------------------------------------------------------------
# measurement and ceilings (from A1)
def measure(h, ref):
    latest, _, _ = ledger(ref)
    man = manifest(ref)
    rows = []
    for a in latest.values():
        if a["status"] != "completed":
            continue
        rows.append(dict(unit_id=a["unit_id"], kind=a["unit_kind"], seed=a["seed"], model=a["model"],
                         wall_seconds=a["duration_seconds"], cpu_seconds=a["cpu_seconds"],
                         output_bytes=sum(o["bytes"] for o in a["outputs"]), peak_memory_bytes=a["peak_memory_bytes"]))
    rows.sort(key=lambda x: man["planned_units"].index(x["unit_id"]))
    per_seed = {}
    for x in rows:
        d = per_seed.setdefault(x["seed"], dict(wall_seconds=0.0, cpu_seconds=0.0, output_bytes=0, units=0))
        d["wall_seconds"] += x["wall_seconds"]
        d["cpu_seconds"] += x["cpu_seconds"]
        d["output_bytes"] += x["output_bytes"]
        d["units"] += 1
    by_kind = {}
    for x in rows:
        k = x["kind"] if x["kind"] != "model" else f"model:{x['model']}"
        d = by_kind.setdefault(k, dict(n=0, wall=[], cpu=[], bytes=[], peak=[]))
        d["n"] += 1
        d["wall"].append(x["wall_seconds"])
        d["cpu"].append(x["cpu_seconds"])
        d["bytes"].append(x["output_bytes"])
        d["peak"].append(x["peak_memory_bytes"] or 0)
    kind_summary = {k: dict(n=v["n"], wall_mean=round(sum(v["wall"]) / v["n"], 3), wall_max=max(v["wall"]),
                            cpu_mean=round(sum(v["cpu"]) / v["n"], 3), cpu_max=max(v["cpu"]),
                            bytes_mean=round(sum(v["bytes"]) / v["n"]), peak_memory_max=max(v["peak"]))
                    for k, v in by_kind.items()}
    n = len(per_seed)
    mean_cpu = sum(d["cpu_seconds"] for d in per_seed.values()) / n
    mean_wall = sum(d["wall_seconds"] for d in per_seed.values()) / n
    mean_bytes = sum(d["output_bytes"] for d in per_seed.values()) / n
    ses = man["sessions"][-1]
    sess_wall = (S.parse_iso(ses["ended_at"]) - S.parse_iso(ses["started_at"])) if ses.get("ended_at") else None
    wall_per_seed_incl = sess_wall / n if sess_wall else None
    S_target = 600
    cpu_raw = 3 * mean_cpu * S_target
    cpu_cap = 3 * 40 * S_target
    eta = wall_per_seed_incl * S_target if wall_per_seed_incl else mean_wall * S_target
    derived = dict(S=S_target, cpu_ceiling_formula="3 x mean CPU s per seed x S, capped at 3 x 40 x S",
                   cpu_ceiling_uncapped=round(cpu_raw, 1), cpu_ceiling_cap=cpu_cap,
                   cpu_ceiling_seconds=round(min(cpu_raw, cpu_cap), 1), cpu_cap_binding=cpu_raw > cpu_cap,
                   expected_cpu_seconds=round(mean_cpu * S_target, 1),
                   disk_ceiling_formula="2 x bytes per seed x S", disk_ceiling_bytes=int(round(2 * mean_bytes * S_target)),
                   expected_output_bytes=int(round(mean_bytes * S_target)), free_space_reserve_bytes=20 * 10 ** 9,
                   eta_basis="A1 controller session wall time per seed (units plus supervisor validation, 1 worker)",
                   eta_seconds=round(eta, 1), eta_hours=round(eta / 3600, 2),
                   watchdog_formula="1.5 x measured ETA", whole_run_watchdog_seconds=round(1.5 * eta, 1),
                   per_unit_timeout_seconds=600,
                   max_unit_wall_seconds=max(x["wall_seconds"] for x in rows),
                   per_unit_timeout_headroom=round(600 / max(x["wall_seconds"] for x in rows), 2))
    settings = dict(man["settings"])
    settings.update(cpu_ceiling_seconds=derived["cpu_ceiling_seconds"], disk_ceiling_bytes=derived["disk_ceiling_bytes"],
                    whole_run_watchdog_seconds=derived["whole_run_watchdog_seconds"], per_unit_timeout_seconds=600.0,
                    heartbeat_interval_seconds=60.0, free_space_reserve_bytes=20 * 10 ** 9,
                    eta_basis=f"E0a A1 ({ref}): {round(wall_per_seed_incl or mean_wall, 2)} s per seed with 1 worker on "
                              f"{man['platform']['host']} ({man['platform']['cpu_count']} logical CPUs); ETA for S = 600: "
                              f"{derived['eta_hours']} h; watchdog 1.5 x ETA")
    template = dict(schema="rr001-run-manifest-1", template_for="F07-RR-001 fresh run (E3), S = 600, block 22000-22599",
                    note="TEMPLATE written by the E0a harness from A1 measurements; not a run manifest; the fresh block is "
                         "not authorised in E0a", run_kind="canonical", seeds="22000-22599 (AD-2, AD-3; not used in E0a)",
                    models=list(MODELS), first_alert_extension=True, planned_unit_count=8 * S_target, settings=settings,
                    durability_preflight=S.durability_preflight(settings, 8 * S_target, "canonical"),
                    host_selection_basis=f"E0a measured on {man['platform']['host']}; ETA {derived['eta_hours']} h exceeds "
                                         "12 h only if it does; compare with mta-cuda before launch (AD-7)",
                    measured_from=dict(root=ref, per_seed=per_seed, by_kind=kind_summary))
    S.atomic_write_json(os.path.join(h.ev, "RUN_MANIFEST_TEMPLATE_S600.json"), template)
    return h.save("PASS", reference=ref, units=rows, per_seed=per_seed, by_kind=kind_summary,
                  means_per_seed=dict(cpu_seconds=round(mean_cpu, 3), unit_wall_seconds=round(mean_wall, 3),
                                      session_wall_seconds_per_seed=round(wall_per_seed_incl, 3) if wall_per_seed_incl
                                      else None, output_bytes=round(mean_bytes)),
                  derived_ceilings_S600=derived, template="RUN_MANIFEST_TEMPLATE_S600.json")


# ---------------------------------------------------------------------------------------------------------------------
# final: frozen hashes, created files, files changed in the project after the start
def final(h, start_iso):
    rows = {}
    for rel in sorted(set(FROZEN) | set(V2_SEC20)):
        p = os.path.join(PROJECT, *rel.split("/"))
        rows[rel] = dict(sha256=S.sha256_file(p), v2_section20=V2_SEC20.get(rel))
    t1 = {}
    with open(os.path.join(h.ev, "logs", "T1_baseline.log"), encoding="utf-8") as fh:
        for line in fh:
            parts = line.strip().split(" *")
            if len(parts) == 2 and len(parts[0]) == 64:
                t1[parts[1]] = parts[0]
    for rel, v in rows.items():
        v["start_sha256sum"] = t1.get(rel)
        v["equal_start_end"] = v["start_sha256sum"] == v["sha256"]
        v["equal_v2"] = v["v2_section20"] is None or v["v2_section20"] == v["sha256"]
    frozen_ok = all(v["equal_start_end"] and v["equal_v2"] for v in rows.values())
    h.check("frozen files byte-identical at start (sha256sum) and end (hashlib), equal to V2 section 20", frozen_ok,
            {k: v["equal_start_end"] for k, v in rows.items()})
    pub = {}
    for k, v in t1.items():
        if k.startswith(("data/", "ckpt/", "results/raw/")):
            pub[k] = (v == S.sha256_file(os.path.join(PROJECT, *k.split("/"))))
    h.check("published seeds 0-4 identity inputs unchanged (70 files)", len(pub) == 70 and all(pub.values()),
            f"{sum(pub.values())}/{len(pub)}")
    start = S.parse_iso(start_iso)
    changed = []
    for base, dirs, files in os.walk(PROJECT):
        dirs[:] = [d for d in dirs if d not in (".git",)]
        for f in files:
            p = os.path.join(base, f)
            try:
                if os.stat(p).st_mtime > start:
                    changed.append(os.path.relpath(p, PROJECT).replace("\\", "/"))
            except OSError:
                pass
    allowed = ("code/rr001/rr001_supervisor.py", "code/rr001/run_unit_first.py", "code/rr001/e0a_harness.py")
    outside = [c for c in changed if not (c in allowed or c.startswith("q1-audit/rr001_e0a_20261118/"))]
    h.check("project files changed after the writer's start lie inside the write boundary", not outside,
            dict(outside_boundary=outside, changed_count=len(changed)))
    created = {}
    for rel in allowed:
        p = os.path.join(PROJECT, *rel.split("/"))
        created[rel] = dict(sha256=S.sha256_file(p), bytes=os.path.getsize(p))
    ev_files = {}
    total = 0
    for base, _, files in os.walk(h.ev):
        for f in files:
            p = os.path.join(base, f)
            size = os.path.getsize(p)
            total += size
            ev_files[h.rel(p)] = size
    big = {k: v for k, v in ev_files.items() if v >= 1_000_000}
    h.check("evidence folder: every file < 1 MB and the folder < 50 MB", not big and total < 50_000_000,
            dict(files=len(ev_files), bytes=total, too_big=big))
    h.check("no __pycache__ created in code/rr001 (pre-existing code/__pycache__ untouched)",
            not os.path.exists(os.path.join(PROJECT, "code", "rr001", "__pycache__")),
            sorted(os.listdir(os.path.join(PROJECT, "code", "rr001"))))
    ok = all(c["passed"] for c in h.result["checks"])
    return h.save("PASS" if ok else "FAIL", frozen=rows, created_code_files=created, changed_project_files=changed,
                  evidence_bytes=total, writer_start=start_iso)


def aggregate(h):
    """E0A_RESULTS.json from results/*.json, the writer's E0A_NOTES.json, the scratch roots and the evidence folder.
    Added after all tests had run (T6); it reads files only and runs nothing."""
    suffix = f"_{h.tag}" if h.tag else ""
    notes_path = os.path.join(h.ev, "E0A_NOTES.json")
    notes = S.read_json(notes_path) if os.path.isfile(notes_path) else {}
    adj = notes.get("adjudicated_verdicts", {})
    tests, verdicts = {}, {}
    for n in ("a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8", "a9", "a10", "measure", "final"):
        p = os.path.join(h.ev, "results", n + suffix + ".json")
        if not os.path.isfile(p):
            tests[n] = dict(missing=True)
            continue
        r = S.read_json(p)
        checks = r.get("checks", [])
        tests[n] = dict(harness_verdict=r.get("verdict"), checks_passed=sum(1 for c in checks if c["passed"]),
                        checks_total=len(checks), failed_checks=[c["name"] for c in checks if not c["passed"]],
                        result=h.rel(p), result_sha256=S.sha256_file(p), started_at=r.get("started_at"),
                        ended_at=r.get("ended_at"), harness_sha256=r.get("harness_sha256"), python=r.get("python"),
                        root=r.get("root") or r.get("roots") or r.get("reference"))
        if n.startswith("a"):
            a = adj.get(n.upper())
            verdicts[n.upper()] = dict(verdict=a["verdict"] if a else r.get("verdict"), harness_verdict=r.get("verdict"),
                                       adjudicated=bool(a), evidence=[h.rel(p)] + (a.get("evidence", []) if a else []))
    m = S.read_json(os.path.join(h.ev, "results", "measure" + suffix + ".json"))
    f = S.read_json(os.path.join(h.ev, "results", "final" + suffix + ".json"))
    ev_files = []
    for base, _, files in os.walk(h.ev):
        for fn in sorted(files):
            pth = os.path.join(base, fn)
            rel = h.rel(pth)
            if rel in ("E0A_RESULTS.json", "E0A_REPORT.md"):
                continue
            ev_files.append(dict(path=rel, bytes=os.path.getsize(pth), sha256=S.sha256_file(pth)))
    roots = []
    for name in sorted(os.listdir(h.scratch)):
        rp = os.path.join(h.scratch, name)
        man = os.path.join(rp, "RUN_MANIFEST.json")
        if os.path.isfile(man):
            mm = S.read_json(man)
            term = mm.get("terminal") or {}
            inv = os.path.join(rp, "ARTIFACT_INVENTORY.json")
            roots.append(dict(root=rp, run_id=mm.get("run_id"), run_kind=mm.get("run_kind"), seeds=mm.get("seeds"),
                              terminal=term.get("label"), sessions=[s.get("outcome") for s in mm.get("sessions", [])],
                              inventory_files=(term.get("artifact_inventory") or {}).get("files"),
                              inventory_sha256=S.sha256_file(inv) if os.path.isfile(inv) else None))
    a1man = S.read_json(os.path.join(h.scratch, "a1_reference" + suffix, "RUN_MANIFEST.json"))
    t1 = os.path.join(h.ev, "logs", "T1_baseline.log")
    env = dict(t1_log=h.rel(t1), t1_log_sha256=S.sha256_file(t1), platform=a1man["platform"],
               unit_python=a1man["unit_python"], unit_environment=a1man["unit_environment"],
               pinned_versions_txt=open(os.path.join(PROJECT, "results", "versions.txt"), encoding="utf-8").read().split("\n"),
               free_disk_c_bytes_at_aggregate=shutil.disk_usage(h.scratch).free)
    tmpl = os.path.join(h.ev, "RUN_MANIFEST_TEMPLATE_S600.json")
    out = dict(schema="rr001-e0a-results-1", operation_id="f07-rr001-e0a-20261118", change_id=S.CHANGE_ID,
               written_at=S.now_local(), tool="Claude Code (Windows), E0a writer lane", model="claude-opus-5-5[1m] / max",
               brief="q1-audit/rr001_e0a_20261118/E0A_WRITER_PROMPT.md",
               capsule="MD/_state/context_capsule_f07_20261118_e0a.json",
               capsule_build_attempt_id="096CBCEB30D792FB8487C6461F9E185E0EE5D606E2C472058C72D09292B1F3F8",
               verdicts=verdicts, tests=tests,
               measurements=dict(source=h.rel(os.path.join(h.ev, "results", "measure" + suffix + ".json")),
                                 per_seed=m["per_seed"], by_kind=m["by_kind"], means_per_seed=m["means_per_seed"],
                                 units=m["units"]),
               derived_ceilings_S600=m["derived_ceilings_S600"],
               run_manifest_template=dict(path=h.rel(tmpl), sha256=S.sha256_file(tmpl)),
               frozen_files=f["frozen"], created_code_files=f["created_code_files"],
               changed_project_files_after_writer_start=f["changed_project_files"], evidence_files=ev_files,
               scratch_roots=roots, environment=env, adjudicated_verdicts=adj, deviations=notes.get("deviations", []),
               open_questions=notes.get("open_questions", []),
               notes=dict(path=h.rel(notes_path), sha256=S.sha256_file(notes_path)) if notes else None)
    path = os.path.join(h.ev, "E0A_RESULTS.json")
    S.atomic_write_json(path, out)
    for k, v in verdicts.items():
        print(f"{k}: {v['verdict']} (harness {v['harness_verdict']})")
    print(f"wrote {h.rel(path)} {os.path.getsize(path)} B sha256 {S.sha256_file(path)}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("test", choices=["a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8", "a9", "a10", "measure", "final",
                                     "aggregate"])
    ap.add_argument("--python")
    ap.add_argument("--tag")
    ap.add_argument("--scratch", default="C:/F07_RR001_E0A" if IS_WINDOWS else "/tmp/F07_RR001_E0A")
    ap.add_argument("--evidence", default=os.path.join(PROJECT, "q1-audit", "rr001_e0a_20261118"))
    ap.add_argument("--reference", help="A1 root (default <scratch>/a1_reference[_tag])")
    ap.add_argument("--timeout-seconds", type=float, default=18.0, help="A5 per-unit timeout")
    ap.add_argument("--central", default="<controlled-workspace>/AkademikAkisMerkezi/Akis1_AnaPipeline/tools/"
                                         "controlled_exit_supervisor.py")
    ap.add_argument("--writer-start", default="2026-11-18T15:38:11+03:00")
    args = ap.parse_args()
    h = H(args)
    ref = os.path.abspath(args.reference) if args.reference else os.path.join(h.scratch, "a1_reference" +
                                                                              (f"_{args.tag}" if args.tag else ""))
    if args.test == "a1":
        return test_a1(h)
    if args.test == "a2":
        return test_a2(h, ref)
    if args.test == "a3":
        return test_a3(h, ref)
    if args.test == "a4":
        return test_a4(h, ref)
    if args.test == "a5":
        return test_a5(h, args.timeout_seconds)
    if args.test == "a6":
        return test_a6(h, os.path.join(h.ev, "results", "a2" + (f"_{args.tag}" if args.tag else "") + ".json"))
    if args.test == "a7":
        return test_a7(h, ref)
    if args.test == "a8":
        a1 = os.path.join(h.ev, "results", "a1" + (f"_{args.tag}" if args.tag else "") + ".json")
        return test_a8(h, ref, S.read_json(a1).get("verdict") if os.path.isfile(a1) else None)
    if args.test == "a9":
        return test_a9(h)
    if args.test == "a10":
        return test_a10(h, args.central)
    if args.test == "measure":
        return measure(h, ref)
    if args.test == "aggregate":
        return aggregate(h)
    return final(h, args.writer_start)


if __name__ == "__main__":
    sys.exit(main())
