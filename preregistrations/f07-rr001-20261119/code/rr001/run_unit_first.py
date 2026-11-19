#!/usr/bin/env python3
"""F07-RR-001 first-alert extension of one model unit (protocol candidate V2 section 12.3; AD-5 approved in D38).

Date/time: 2026-11-18 15:55 +03:00 (written in E0a)
Tool: Claude Code (Windows), E0a writer lane
Model, if known: claude-opus-5-5[1m] / max
Operation ID: f07-rr001-e0a-20261118
Change ID: MCC-F07-FAULT-TYPE-CONDITIONAL-20261117 (preparation; protocol not locked)

What it does, for ONE unit `model:<seed>:<name>`:
  1. wraps `models.fit_model` for this process only, so the three replicate models fitted by the unchanged
     `run_unit.unit_model(seed, name)` are captured (the wrapper calls the original function with the same arguments and
     returns its result; nothing else is touched, so the primary outputs are those of a run without the extension);
  2. calls `run_unit.unit_model(seed, name)`, which writes the unchanged primary outputs
     `ckpt/model_seed<s>_<name>.npz` and `ckpt/model_seed<s>_<name>.json`;
  3. reloads `ms_te`, `thr` and `det` from that npz and finds, for every detected event, the first-alert window: the first
     window, by start index, among the event's overlapping windows whose ensemble-mean test score is strictly above the
     threshold (the rule `rr001_analysis.seed_events` reconstructs);
  4. computes `native_attr` and `occlusion_attr` of the captured replicates at those windows, with the occlusion draws
     from `numpy.random.default_rng([20261117, 404, seed, model_index])` (model_index = position of <name> in
     `models.MODELS`), one generator consumed replicate by replicate exactly as `run_unit.unit_model` consumes its own;
  5. writes `ckpt/model_seed<s>_<name>_first.npz` atomically (temporary file in the same folder, flush, fsync, rename)
     with `att_nat_first` (3, n_events, 12), `att_occ_first` (3, n_events, 12) and `first_idx` (n_events; window index;
     -1 when undetected). Undetected events stay all-NaN, detected events are finite in every replicate.

Layout guard: the script runs only from a frozen flat `src/` folder that also holds `run_unit.py`, `models.py` and
`common.py`; there `run_unit.BASE` resolves to the run root, so outputs go to `<root>/ckpt/`. Run from the development tree
(`code/rr001/`) it refuses, because there `run_unit.BASE` would be the project root and the project `ckpt/` must never be
written. It also refuses when any output of the unit already exists (the supervisor moves outputs of failed or invalid
attempts aside first), because `run_unit.unit_model` returns early when its JSON exists and no model would be fitted.

Usage (cwd = <root>/src, as the E0a supervisor runs it):
  python -I -B -X utf8 run_unit_first.py model:<seed>:<name>
Exit codes: 0 done; 2 usage or layout refusal; 3 an output already exists; any exception propagates (traceback, rc 1).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REQUIRED_SIBLINGS = ("run_unit.py", "models.py", "common.py")
ENTROPY_FIRST = (20261117, 404)


def _refuse(code, msg):
    sys.stderr.write("REFUSED: " + msg + "\n")
    sys.stderr.flush()
    raise SystemExit(code)


def _layout_guard():
    missing = [n for n in REQUIRED_SIBLINGS if not os.path.isfile(os.path.join(HERE, n))]
    if missing:
        _refuse(2, f"run_unit_first.py runs only from a frozen flat src/ folder; missing beside it: {missing} ({HERE})")


def _same_dir(path):
    return os.path.normcase(os.path.dirname(os.path.abspath(path))) == os.path.normcase(HERE)


def main(argv):
    if len(argv) != 2:
        _refuse(2, "usage: run_unit_first.py model:<seed>:<name>")
    parts = argv[1].split(":")
    if len(parts) != 3 or parts[0] != "model":
        _refuse(2, f"unit must be model:<seed>:<name>, got {argv[1]!r}")
    try:
        seed = int(parts[1])
    except ValueError:
        _refuse(2, f"bad seed in {argv[1]!r}")
    name = parts[2]

    _layout_guard()
    sys.path.insert(0, HERE)            # python -I never adds the script folder by itself
    import numpy as np
    import run_unit as RU
    import common as C
    M = RU.M
    for mod in (RU, M, C):
        if not _same_dir(mod.__file__):
            _refuse(2, f"{mod.__name__} imported from {mod.__file__}, expected the folder {HERE}")
    if sys.modules.get("models") is not M:
        _refuse(2, "run_unit.M is not the imported models module")
    if name not in M.MODELS:
        _refuse(2, f"unknown model {name!r}; expected one of {M.MODELS}")
    model_index = M.MODELS.index(name)

    ckpt = os.path.abspath(RU.CKPT)
    out_npz = os.path.join(ckpt, f"model_seed{seed}_{name}.npz")
    out_json = os.path.join(ckpt, f"model_seed{seed}_{name}.json")
    out_first = os.path.join(ckpt, f"model_seed{seed}_{name}_first.npz")
    present = [p for p in (out_npz, out_json, out_first) if os.path.exists(p)]
    if present:
        _refuse(3, f"output(s) already exist, move them aside first: {present}")

    # 1-2: capture the replicate models fitted by the unchanged unit
    captured = []
    original_fit = M.fit_model

    def capturing_fit(name_, rep_seed, Ztr_, Ztl_, ytl_):
        model = original_fit(name_, rep_seed, Ztr_, Ztl_, ytl_)
        captured.append((name_, int(rep_seed), model))
        return model

    M.fit_model = capturing_fit
    try:
        RU.unit_model(seed, name)
    finally:
        M.fit_model = original_fit
    if not (os.path.isfile(out_npz) and os.path.isfile(out_json)):
        raise RuntimeError(f"run_unit.unit_model did not write {out_npz} and {out_json}")
    expected = [(name, 100 * seed + r) for r in range(RU.N_REP)]
    if [(c[0], c[1]) for c in captured] != expected:
        raise RuntimeError(f"captured fits {[(c[0], c[1]) for c in captured]} differ from the expected {expected}")

    # 3: first-alert windows from the stored ensemble-mean scores, threshold and detection vector
    with np.load(out_npz) as z:
        ms = np.array(z["ms_te"])
        thr = float(z["thr"])
        det = np.asarray(z["det"], dtype=bool)
    f, events = RU._load(seed)
    Ztr = np.array(f["Xtr_F"])
    Zte = np.array(f["Xte_F"])
    Ste = np.array(f["Xte_S"])
    n_ev = len(events)
    if det.shape != (n_ev,) or ms.shape != Ste.shape:
        raise RuntimeError(f"unexpected shapes: det {det.shape}, ms_te {ms.shape}, windows {Ste.shape}, events {n_ev}")
    first_idx = np.full(n_ev, -1, dtype=np.int64)
    for k, ev in enumerate(events):
        wi = C.windows_of_event(Ste, ev)
        flagged = wi[ms[wi] > thr]
        if bool(det[k]) != bool(len(flagged)):
            raise RuntimeError(f"event {k}: stored detection {bool(det[k])} differs from its reconstruction")
        if det[k]:
            first_idx[k] = int(flagged[0])

    # 4: native and occlusion attributions of the captured replicates at the first-alert windows
    n_rep = RU.N_REP
    att_nat_first = np.full((n_rep, n_ev, C.NCH), np.nan)
    att_occ_first = np.full((n_rep, n_ev, C.NCH), np.nan)
    det_idx = [k for k in range(n_ev) if det[k]]
    if det_idx:
        Zq = Zte[[int(first_idx[k]) for k in det_idx]]
        rng = np.random.default_rng([*ENTROPY_FIRST, seed, model_index])
        for r, (_, _, model) in enumerate(captured):
            att_nat_first[r, det_idx] = M.native_attr(name, model, Zq, Ztr)
            att_occ_first[r, det_idx] = M.occlusion_attr(name, model, Zq, Ztr, rng)
    for label, arr in (("att_nat_first", att_nat_first), ("att_occ_first", att_occ_first)):
        if not np.isfinite(arr[:, det]).all():
            raise RuntimeError(f"{label}: non-finite value for a detected event")
        if not np.isnan(arr[:, ~det]).all():
            raise RuntimeError(f"{label}: value stored for an undetected event")

    # 5: atomic write
    tmp = f"{out_first}.tmp-{os.getpid()}"
    with open(tmp, "wb") as fh:
        np.savez_compressed(fh, att_nat_first=att_nat_first, att_occ_first=att_occ_first, first_idx=first_idx)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, out_first)

    peak = {}
    for k in det_idx:
        wi = C.windows_of_event(Ste, events[k])
        peak[k] = int(wi[np.argmax(ms[wi])])
    same = sum(1 for k in det_idx if peak[k] == int(first_idx[k]))
    print("FIRST_ALERT " + json.dumps(dict(unit=argv[1], n_events=n_ev, n_detected=len(det_idx),
                                           first_equals_peak=same, model_index=model_index,
                                           occlusion_entropy=[*ENTROPY_FIRST, seed, model_index]), sort_keys=True))
    print("DONE", argv[1], "+first")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
