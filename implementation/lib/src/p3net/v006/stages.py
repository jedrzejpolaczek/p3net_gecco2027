"""Stage guards and closed reports of track G before G6b (interfaces §13.3, §13.6, §13.8, §13.9, §13.11, §13.12).

Registry g1 (`notes/plans/v006/g1/v006-g1-decisions.md`): A11 (closed list of exceptions before G6b, manifest
fields, EX1 / EX5 / EX6 rules), A11a (item table after b-1), R5-A (EX2 seeds 31-45 / 150 runs, EX3 from the V0
runs of EX2, EX4 seeds 46-60 / 150 runs), A4 (before G6a only the NB201 sources are measured), A10 (closed log
and report fields after b-1), EX4 (b_class = b-1 recorded before G6a), N-4 (report fields; S14: the N-5 plan is
written before N-4), R4 S20 (frozen base directory after G6b), R6-C / §13.11 (front files enter the G6a hash only
from committed code).

- `STAGES`, `ITEMS` (I-D9, W-D9): the A11a table as a constant.
- `check_manifest(manifest, stage, *, g6a_hash_at=None)` (I-D9, Q3-30, W-D9, W-D11): refuses every arm, instance,
  seed, b, fold layout or stage outside the item; EX3 has no run manifest (R5-A); EX4 only with b_class = b-1
  recorded before the manifest and before the G6a hash.
- `check_base_measurement(manifest)` (I-D10, A4, Q3-31, W-D10).
- `closed_report(item, values, *, log_path)` (I-D11, Q3-32, W-D11): full values to the closed log, registry fields
  only on output.
- `check_n4_start(manifest, plan_path, *, repo)` (I-D20, S14, Q3-34, Q3-37, W-D17).
- `freeze_base_dir(root, *, g6b_hash)` + marker `G6B_FROZEN.json` (`graph.FROZEN_MARKER`) (I-D21, Q3-35, W-D18).
- `run_root_name(*, commit, item)` (I-D21, W-D18): `<commit>-<item>`; the directory is chosen by
  `scripts/run_pipeline_v006.run_root_for`.
- `check_front_for_hash(front_file)` (§13.11, §13.12, Q3-43, Q3-45, W-D20).
- `check_targets_manifest(manifest)` (§13.19 I-D27, §13.20 Q3-52 (a); W-D24): the NB201 source targets (A8-I,
  R2-D6) -- canonical P3 of v005, both NB201 sources, seeds 182-211, b = 350; run root `<commit>-tgt` (Q3-53).
  TGT is not an item of `ITEMS` (A11a: only the track-G arms).
- `check_q3cost_manifest(manifest)` (§13.24 I-D43, Q3-66; W-D36): the cost of the gate arm (R3-Q3, R12-D) -- the method
  `v006_p3net_gate_q`, both NB201 sources, seeds 31-33, b = 350; run root `<commit>-q3cost`, report `closed_report`
  with time and failures only. Q3COST is not an item of `ITEMS` either.
- `n_contexts_nhb(total_ms, count, *, budget_gpu_h, ...)` (§13.22 I-D36, SP2, R11-B, R11-F, R11-I; W-D29).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from collections.abc import Mapping
from datetime import datetime
from fractions import Fraction
from pathlib import Path
from typing import Any

from p3net.v006.arms import ARMS, base_sources
from p3net.v006.graph import FROZEN_MARKER
from p3net.v006.measure_base import N_BUD_MIN, NB201_TARGET_SEEDS, V005_BUDGET, V005_METHOD

# ---------------------------------------------------------------------------
# Stages and items (A11, A11a, R5-A)
# ---------------------------------------------------------------------------

#: I-D9: stages of track G in order (R2-D4: G6a -> trainings -> G6b -> G7).
STAGES: tuple[str, ...] = ("pre_G6a", "G6a", "between_G6a_G6b", "G6b", "G7")

_NB201_SOURCES: tuple[str, ...] = ("NB201/cifar100", "NB201/ImageNet16-120")
#: A11 EX6: JAHS datasets in the order (cifar10, colorectal, fashion) of the rotation (i + 1) mod 3, (i + 2) mod 3.
JAHS_ORDER: tuple[str, ...] = ("JAHS-Bench-201/cifar10", "JAHS-Bench-201/colorectal", "JAHS-Bench-201/fashion")
#: A11a EX1: targets with a selection of q* (NHB / II-Plus take q by transfer_q from NB201, D-G9).
_SELECTION_TARGETS: tuple[str, ...] = (
    "NB201/cifar10-valid", *JAHS_ORDER, "FCNet/protein", "FCNet/slice", "FCNet/naval", "FCNet/parkinsons")
#: A11a EX1: the 20 fold configurations (T, S), S in sources(T) (D-G8, D-G10; `arms.selection_config`).
EX1_FOLDS: tuple[tuple[str, str], ...] = tuple((t, s) for t in _SELECTION_TARGETS for s in base_sources(t))

_EX5_ARMS = tuple(ARMS)                                        # A11a EX5: 7 eLyMPuS arms + MO-LS
_EX6_ARMS = tuple(a for a in ARMS if a != "oracle-KG")          # A11a EX6: 6 arms without oracle + MO-LS

#: I-D9 (W-D9): table A11a after R5-A. "instances" = allowed run instances; "runs" = number of runs of the item.
ITEMS: dict[str, dict[str, Any]] = {
    "EX1": {"arms": ("KG", "KG-random"), "instances": tuple(sorted({s for _, s in EX1_FOLDS})),
            "folds": EX1_FOLDS, "seeds": tuple(range(1, 31)), "b": 350, "stage": "between_G6a_G6b",
            "runs": 7200},
    "EX2": {"arms": ("V0", "KG", "KG-random"), "instances": _NB201_SOURCES, "seeds": tuple(range(31, 46)),
            "b": 100, "stage": "pre_G6a", "runs": 150},
    "EX3": {"arms": ("V0",), "instances": _NB201_SOURCES, "seeds": tuple(range(31, 46)), "b": 100,
            "stage": "pre_G6a", "runs": 0, "from": "EX2"},
    "EX4": {"arms": ("V0", "KG", "KG-random"), "instances": _NB201_SOURCES, "seeds": tuple(range(46, 61)),
            "b": 350, "stage": "pre_G6a", "runs": 150},
    "EX5": {"arms": _EX5_ARMS, "instances": _NB201_SOURCES, "seeds": tuple(range(31, 41)), "b": 350,
            "stage": "G6a", "runs": 160},
    "EX6": {"arms": _EX6_ARMS, "instances": JAHS_ORDER, "seeds": (31, 32), "b": 350,
            "stage": "between_G6a_G6b", "runs": 42},
}
#: A11 manifest fields; EX1 / EX6 also the fold layout (A11), EX4 also the dated class (EX4, Q3-30).
MANIFEST_FIELDS: tuple[str, ...] = ("item", "arms", "instances", "seeds", "b", "stage", "code_hash")
FOLD_FIELDS: tuple[str, ...] = ("run_instance", "base_source", "fold_target")
EX4_FIELDS: tuple[str, ...] = ("b_class", "b_class_recorded_at", "created_at")
#: EX4 (registry; b_class decision of the author 2026-11-24): the only class that lets EX4 run.
EX4_B_CLASS = "b-1"


def _time(value: Any, field: str) -> datetime:
    """ISO 8601 time with a UTC offset (comparisons across offsets are exact)."""
    if not isinstance(value, str) or not value:
        raise ValueError(f"{field}: missing or not an ISO 8601 time: {value!r}")
    try:
        t = datetime.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"{field}: not an ISO 8601 time: {value!r}") from exc
    if t.tzinfo is None:
        raise ValueError(f"{field}: time without UTC offset: {value!r}")
    return t


def _names(value: Any, field: str) -> list:
    if not isinstance(value, (list, tuple)) or not value:
        raise ValueError(f"manifest {field}: expected a non-empty list, got {value!r}")
    if len(set(map(repr, value))) != len(value):
        raise ValueError(f"manifest {field}: duplicates in {value!r}")
    return list(value)


def _check_fold_layout(item: str, m: Mapping[str, Any]) -> None:
    """A11 EX1 / EX6, A11a EX1: run on S = `run_instance`, base = `base_source`, fold target T = `fold_target`."""
    run, base, fold_target = m["run_instance"], m["base_source"], m["fold_target"]
    if list(m["instances"]) != [run]:
        raise ValueError(f"{item}: instances {m['instances']!r} != [run_instance {run!r}] (A11)")
    base = _names(base, "base_source")
    if item == "EX1":
        if (fold_target, run) not in EX1_FOLDS:
            raise ValueError(f"EX1: fold (T={fold_target!r}, S={run!r}) is not one of the 20 folds (A11a)")
        expected = [s for s in base_sources(fold_target) if s != run]  # sources \ {S, T}
    else:  # EX6: run on i, base (i + 1) mod 3, fold (i + 2) mod 3
        if run not in JAHS_ORDER:
            raise ValueError(f"EX6: run instance {run!r} is not a JAHS dataset (A11 EX6)")
        i = JAHS_ORDER.index(run)
        if fold_target != JAHS_ORDER[(i + 2) % 3]:
            raise ValueError(f"EX6: fold target {fold_target!r} != {JAHS_ORDER[(i + 2) % 3]!r} (A11 EX6)")
        expected = [JAHS_ORDER[(i + 1) % 3]]
    if sorted(base) != sorted(expected):
        raise ValueError(f"{item}: base_source {base!r} != {expected!r} (A11 / A11a)")


def check_manifest(manifest: Mapping[str, Any], stage: str, *, g6a_hash_at: str | None = None) -> None:
    """I-D9 (A11, A11a after R5-A; W-D9, W-D11; Q3-30): ValueError for every arm, instance, seed, b, fold layout or
    stage outside the item of the manifest; None when the manifest is within its item.

    Algorithm: (1) `stage` in STAGES; (2) every field of A11 present (EX1 / EX6: fold layout, EX4: dated class);
    (3) `item` in ITEMS, not EX3 (R5-A: Y from the V0 runs of EX2, no run manifest); (4) `stage` of the manifest ==
    argument == stage of the item; (5) arms, instances, seeds subsets of the item (no duplicates), b equal;
    (6) EX1 / EX6 fold layout (`_check_fold_layout`); (7) EX4: b_class == "b-1", b_class_recorded_at < created_at
    and, when `g6a_hash_at` is given (written by the script from the record of the G6a hash), < g6a_hash_at."""
    if stage not in STAGES:
        raise ValueError(f"unknown stage {stage!r}; expected one of {STAGES}")
    if not isinstance(manifest, Mapping):
        raise ValueError("manifest must be a mapping")
    item = manifest.get("item")
    if item == "EX3":
        raise ValueError("EX3 has no run manifest: Y is computed from the V0 runs of EX2 (R5-A)")
    if item not in ITEMS:
        raise ValueError(f"manifest item {item!r} is not on the closed list A11a {tuple(ITEMS)}")
    required = MANIFEST_FIELDS + (FOLD_FIELDS if item in ("EX1", "EX6") else ()) + (
        EX4_FIELDS if item == "EX4" else ())
    missing = [f for f in required if f not in manifest]
    if missing:
        raise ValueError(f"{item}: manifest fields missing {missing} (A11)")
    spec = ITEMS[item]
    if manifest["stage"] != stage or stage != spec["stage"]:
        raise ValueError(f"{item}: runs at {spec['stage']!r}, manifest stage {manifest['stage']!r}, "
                         f"checked at {stage!r} (A11a)")
    if not isinstance(manifest["code_hash"], str) or not manifest["code_hash"]:
        raise ValueError(f"{item}: code_hash missing (A11)")
    arms = _names(manifest["arms"], "arms")
    if not set(arms) <= set(spec["arms"]):
        raise ValueError(f"{item}: arms {sorted(set(arms) - set(spec['arms']))} outside A11a")
    instances = _names(manifest["instances"], "instances")
    if not set(instances) <= set(spec["instances"]):
        raise ValueError(f"{item}: instances {sorted(set(instances) - set(spec['instances']))} outside A11a")
    seeds = _names(manifest["seeds"], "seeds")
    if any(isinstance(s, bool) or not isinstance(s, int) for s in seeds):
        raise ValueError(f"{item}: seeds must be integers, got {seeds!r}")
    if not set(seeds) <= set(spec["seeds"]):
        raise ValueError(f"{item}: seeds {sorted(set(seeds) - set(spec['seeds']))} outside A11a")
    b = manifest["b"]
    if isinstance(b, bool) or b != spec["b"]:
        raise ValueError(f"{item}: b = {b!r}, A11a: {spec['b']}")
    if item in ("EX1", "EX6"):
        _check_fold_layout(item, manifest)
    if item == "EX4":
        if manifest["b_class"] != EX4_B_CLASS:
            raise ValueError(f"EX4 runs only with b_class = {EX4_B_CLASS!r}, got {manifest['b_class']!r} (EX4)")
        recorded = _time(manifest["b_class_recorded_at"], "b_class_recorded_at")
        if not recorded < _time(manifest["created_at"], "created_at"):
            raise ValueError("EX4: b_class recorded after the manifest was created (EX4)")
        if g6a_hash_at is not None and not recorded < _time(g6a_hash_at, "g6a_hash_at"):
            raise ValueError("EX4: b_class recorded after the G6a hash (EX4)")


# ---------------------------------------------------------------------------
# A4: base measurement (I-D10)
# ---------------------------------------------------------------------------

#: A4: measured before G6a (NB201 sources only).
MEASURE_BEFORE_G6A: frozenset[str] = frozenset(_NB201_SOURCES)
#: A4, I-D10: measured only after the G6a hash -- JAHS, FCNet and the G1-15 slice (base of NHB / II-Plus; §13.13,
#: I2-27 (a): before G6a only NB201 cifar100 and ImageNet16-120).
MEASURE_AFTER_G6A: frozenset[str] = frozenset({
    *JAHS_ORDER, "FCNet/protein", "FCNet/slice", "FCNet/naval", "FCNet/parkinsons", "G1-15/cifar100"})


def check_base_measurement(manifest: Mapping[str, Any]) -> None:
    """I-D10 (A4; Q3-31; W-D10): a measurement manifest {"instances", "measured_at", "g6a_hash_at"} is accepted iff
    every instance is an NB201 source (any time) or a JAHS / FCNet / G1-15 instance measured strictly after the G6a hash
    (`g6a_hash_at` not None). Any other name (target instance, excluded everywhere, typo) -> ValueError (default
    refusal of an unknown instance, Q1-38)."""
    instances = _names(manifest.get("instances"), "instances")
    late = [i for i in instances if i in MEASURE_AFTER_G6A]
    unknown = [i for i in instances if i not in MEASURE_BEFORE_G6A and i not in MEASURE_AFTER_G6A]
    if unknown:
        raise ValueError(f"measurement of {unknown} refused: not a source instance measured in track G (A4, Q3-31)")
    if late:
        g6a = manifest.get("g6a_hash_at")
        if g6a is None:
            raise ValueError(f"measurement of {late} before the G6a hash (A4)")
        if not _time(manifest.get("measured_at"), "measured_at") > _time(g6a, "g6a_hash_at"):
            raise ValueError(f"measurement of {late} not later than the G6a hash (A4)")


# ---------------------------------------------------------------------------
# Number of contexts of the NHB base (I-D36, SP2)
# ---------------------------------------------------------------------------

#: SP2: milliseconds of one GPU-hour (B_ms = budget_gpu_h * 3 600 000).
MS_PER_GPU_H = 3_600_000
#: SP2, I-D36: factors s_tr and 417 of the denominator of n_bud.
NHB_S_TR = 2
NHB_PER_CONTEXT = 417


def n_contexts_nhb(total_ms, count, *, budget_gpu_h, s_tr=NHB_S_TR, per_context=NHB_PER_CONTEXT) -> int | None:
    """W-D29 (I-D36; SP2, R11-B, R11-F, R11-I): n = n_bud = floor(B_ms * count / (per_context * s_tr * total_ms)),
    B_ms = `budget_gpu_h` * 3 600 000, in exact fractions; `budget_gpu_h` is a decimal number,
    `Fraction(str(budget_gpu_h))` (Q3-60). `total_ms` = total time and `count` = number of successful trainings of A5.
    A cost equal to the budget fits; no upper limit (R11-F). `count` = 0, `total_ms` = 0 or n_bud < `N_BUD_MIN` ->
    None (stop to the author, R11-I)."""
    if count == 0 or total_ms == 0:
        return None
    budget_ms = Fraction(str(budget_gpu_h)) * MS_PER_GPU_H
    n_bud = int(budget_ms * Fraction(count) // (Fraction(per_context) * Fraction(s_tr) * Fraction(total_ms)))
    return n_bud if n_bud >= N_BUD_MIN else None


# ---------------------------------------------------------------------------
# Closed logs and reports (I-D11)
# ---------------------------------------------------------------------------

#: I-D11 (W-D11): the only output fields per item. EX1: A11 EX1; EX2: A10 after b-1 (Q3-32); EX4: EX4 (4 fields);
#: EX5: A11 EX5; EX6: A11 EX6; N-4: N-4 (6 fields); Q3COST: I-D43 (R3-Q3: time and failures only).
REPORT_FIELDS: dict[str, tuple[str, ...]] = {
    "EX1": ("q_star", "q_r_star", "failures"),
    "EX2": ("item", "zones", "B_bar_star", "runs", "failures"),
    "EX4": ("item", "runs", "failures", "power_class"),
    "EX5": ("status", "missing"),
    "EX6": ("item", "runs", "failures", "worker_seconds_total"),
    "N-4": ("item", "runs", "failures", "pilot_seconds", "grid_forecast_seconds", "fits_limit"),
    "Q3COST": ("item", "runs", "failures", "seconds_total"),
}
#: A10 after b-1 (card of the graph §13 q. 2; Q3-32): the two contrasts and the zones (worst over q).
A10_CONTRASTS: tuple[str, ...] = ("KG-V0", "KG-KG-random")
A10_ZONES: tuple[str, ...] = ("W", "P", "N", "A", "undetermined")
#: A11 EX6, N-4: times reported with 2 significant digits.
_TWO_SIGNIFICANT: frozenset[str] = frozenset({"worker_seconds_total", "grid_forecast_seconds"})


def _two_significant(x: float) -> float:
    return float(f"{float(x):.2g}")


def _atomic_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as handle:
        handle.write(json.dumps(obj, indent=1, sort_keys=True, default=str))
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp, path)


def closed_report(item: str, values: Mapping[str, Any], *, log_path) -> dict[str, Any]:
    """I-D11 (A10, EX4, A11 EX1 / EX5 / EX6, N-4, Q3COST; Q3-32, Q3-66; W-D11, W-D36): writes every value to the
    closed log `log_path` (a file covered by the hash; atomic) and returns only the registry fields of the item.
    EX2 (A10): `zones` = exactly {"KG-V0", "KG-KG-random"} with a zone in A10_ZONES, `B_bar_star` = a fraction as text (min over q for
    KG-V0, no q label). Times of EX6 / N-4 with 2 significant digits. A missing field -> ValueError, nothing
    written."""
    if item not in REPORT_FIELDS:
        raise ValueError(f"no closed report for item {item!r}; expected one of {tuple(REPORT_FIELDS)}")
    fields = REPORT_FIELDS[item]
    missing = [f for f in fields if f not in values]
    if missing:
        raise ValueError(f"{item}: report fields missing {missing}")
    out = {f: values[f] for f in fields}
    if "item" in out and out["item"] != item:
        raise ValueError(f"report item {out['item']!r} != {item!r}")
    if item == "EX2":
        zones = out["zones"]
        if not isinstance(zones, Mapping) or set(zones) != set(A10_CONTRASTS):
            raise ValueError(f"EX2: zones must have exactly {A10_CONTRASTS} (A10 after b-1)")
        if not set(zones.values()) <= set(A10_ZONES):
            raise ValueError(f"EX2: zones outside {A10_ZONES}: {dict(zones)}")
        out["zones"] = {k: zones[k] for k in A10_CONTRASTS}
        b_bar = out["B_bar_star"]
        if not isinstance(b_bar, (str, Fraction)) or isinstance(b_bar, bool):
            raise ValueError(f"EX2: B_bar_star must be an exact fraction, got {b_bar!r} (A10)")
        out["B_bar_star"] = str(Fraction(b_bar))
    for f in _TWO_SIGNIFICANT & set(out):
        out[f] = _two_significant(out[f])
    _atomic_json(Path(log_path), {"item": item, "values": dict(values)})
    return out


# ---------------------------------------------------------------------------
# N-4 start: the N-5 plan in a commit (I-D20, S14)
# ---------------------------------------------------------------------------

def _git(repo: Path, *args: str, binary: bool = False):
    proc = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=not binary)
    if proc.returncode != 0:
        err = proc.stderr if not binary else proc.stderr.decode("utf-8", "replace")
        raise ValueError(f"git {' '.join(args)} failed in {repo}: {err.strip()}")
    return proc.stdout


def check_n4_start(manifest: Mapping[str, Any], plan_path, *, repo) -> None:
    """I-D20 (S14, N-4; Q3-34 decision of the author "hash + commit", Q3-37 (a); W-D17): ValueError unless
    sha256(current plan file) == `manifest["n5_plan_sha256"]` == sha256 of the plan's content (as checked out) in
    some commit of `repo` whose committer date is strictly earlier than `manifest["created_at"]`."""
    plan = Path(plan_path).resolve()
    repo = Path(repo).resolve()
    if not plan.is_file():
        raise ValueError(f"N-5 plan {plan} does not exist")
    try:
        rel = plan.relative_to(repo).as_posix()
    except ValueError as exc:
        raise ValueError(f"N-5 plan {plan} is not inside the repository {repo}") from exc
    current = hashlib.sha256(plan.read_bytes()).hexdigest()
    if manifest.get("n5_plan_sha256") != current:
        raise ValueError("N-4 manifest: n5_plan_sha256 != sha256 of the N-5 plan (S14)")
    created = _time(manifest.get("created_at"), "created_at")
    log = _git(repo, "log", "--format=%H %cI", "--", rel)
    for line in log.splitlines():
        commit, _, date = line.partition(" ")
        if not commit or not _time(date, "commit date") < created:
            continue
        # content as `git checkout` writes it (eol filters), so it compares with the file on disk
        blob = _git(repo, "cat-file", "--filters", f"{commit}:{rel}", binary=True)
        if hashlib.sha256(blob).hexdigest() == current:
            return
    raise ValueError("N-5 plan in its current form is not in a commit older than the N-4 manifest (S14, Q3-37)")


# ---------------------------------------------------------------------------
# Base directory after G6b, run roots (I-D21)
# ---------------------------------------------------------------------------

#: I-D21 (R4 S20), W-D18: items with a run root of their own, `<commit>-<item>` (EX3 has no runs, R5-A); "tgt" =
#: the NB201 source targets (§13.20 Q3-53, I-D27; not in `ITEMS`); "q3" = Q-3 on II-Plus, "q3s9" = Q-3 on the 9 spaces
#: of v005, "q3cost" = Q3COST (§13.24 I-D42, I-D43, Q3-65, Q3-66; W-D35, W-D36; not in `ITEMS`).
RUN_ROOT_ITEMS: tuple[str, ...] = ("ex1", "ex2", "ex4", "ex5", "ex6", "n4", "n5", "tgt", "q3", "q3s9", "q3cost")


def freeze_base_dir(root, *, g6b_hash: str) -> Path:
    """I-D21 (R4 S20; Q3-35; W-D18): writes `root/G6B_FROZEN.json` = {"g6b_hash"}; afterwards the directory is
    read-only for `p3net.v006.graph.save_base_strengths` (which checks `graph.FROZEN_MARKER`). An already frozen
    directory -> ValueError."""
    if not isinstance(g6b_hash, str) or not g6b_hash:
        raise ValueError("g6b_hash missing")
    root = Path(root)
    marker = root / FROZEN_MARKER
    if marker.exists():
        raise ValueError(f"{root} is already frozen ({FROZEN_MARKER})")
    _atomic_json(marker, {"g6b_hash": g6b_hash})
    return marker


def run_root_name(*, commit: str, item: str) -> str:
    """I-D21 (W-D18): `<commit>-<item>`, item in RUN_ROOT_ITEMS."""
    if not isinstance(commit, str) or not commit or "/" in commit or "\\" in commit:
        raise ValueError(f"commit {commit!r} is not a commit id")
    if item not in RUN_ROOT_ITEMS:
        raise ValueError(f"item {item!r} has no run root of its own; expected one of {RUN_ROOT_ITEMS}")
    return f"{commit}-{item}"


# ---------------------------------------------------------------------------
# NB201 source targets (I-D27; A8-I, R2-D6)
# ---------------------------------------------------------------------------

#: §13.20 Q3-52 (a): fields of the targets manifest.
TARGETS_FIELDS: tuple[str, ...] = ("method", "instances", "seeds", "b")


def check_targets_manifest(manifest: Mapping[str, Any]) -> None:
    """§13.19 I-D27, §13.20 Q3-52 (a) (W-D24): accepted only with `method` = "v005_p3_canonical" (method code =
    c674c91e by AST, R2-D17), `instances` = both NB201 sources (any order, no duplicates), `seeds` = exactly
    182-211 (A8-I) and `b` = 350; a missing field or any other value -> ValueError."""
    missing = [f for f in TARGETS_FIELDS if f not in manifest]
    if missing:
        raise ValueError(f"targets manifest: fields {missing} missing (Q3-52)")
    if manifest["method"] != V005_METHOD:
        raise ValueError(f"targets manifest: method {manifest['method']!r} != {V005_METHOD!r} (I-D27)")
    instances = _names(manifest["instances"], "instances")
    if set(instances) != set(_NB201_SOURCES):
        raise ValueError(f"targets manifest: instances {instances!r} != the NB201 sources {_NB201_SOURCES} (I-D27)")
    seeds = _names(manifest["seeds"], "seeds")
    if any(isinstance(x, bool) or not isinstance(x, int) for x in seeds) or set(seeds) != set(NB201_TARGET_SEEDS):
        raise ValueError(f"targets manifest: seeds must be exactly {NB201_TARGET_SEEDS[0]}-{NB201_TARGET_SEEDS[-1]}"
                         " (A8-I)")
    b = manifest["b"]
    if isinstance(b, bool) or b != V005_BUDGET:
        raise ValueError(f"targets manifest: b = {b!r}, I-D27: {V005_BUDGET}")


# ---------------------------------------------------------------------------
# Cost of the gate arm (I-D43; R3-Q3, R12-D)
# ---------------------------------------------------------------------------

#: §13.24 I-D43, Q3-66: fields of the Q3COST manifest.
Q3COST_FIELDS: tuple[str, ...] = ("method", "instances", "seeds", "b")
#: I-D41, I-D43: the method kind of P3Net-gate-q.
Q3COST_METHOD = "v006_p3net_gate_q"
#: R3-Q3, I-D43: the run instances (both NB201 sources) and the seeds of the cost measurement.
Q3COST_INSTANCES: tuple[str, ...] = _NB201_SOURCES
Q3COST_SEEDS: tuple[int, ...] = (31, 32, 33)
#: R12-D, I-D43: the budget of the cost measurement.
Q3COST_BUDGET = 350


def check_q3cost_manifest(manifest: Mapping[str, Any]) -> None:
    """§13.24 I-D43, Q3-66 (R3-Q3, R12-D; W-D36): accepted only with `method` = "v006_p3net_gate_q", `instances` = both
    NB201 sources (any order, no duplicates), `seeds` = exactly 31-33 and `b` = 350; a missing field or any other
    value -> ValueError."""
    missing = [f for f in Q3COST_FIELDS if f not in manifest]
    if missing:
        raise ValueError(f"Q3COST manifest: fields {missing} missing (Q3-66)")
    if manifest["method"] != Q3COST_METHOD:
        raise ValueError(f"Q3COST manifest: method {manifest['method']!r} != {Q3COST_METHOD!r} (I-D43)")
    instances = _names(manifest["instances"], "instances")
    if set(instances) != set(Q3COST_INSTANCES):
        raise ValueError(f"Q3COST manifest: instances {instances!r} != {Q3COST_INSTANCES} (I-D43, R3-Q3)")
    seeds = _names(manifest["seeds"], "seeds")
    if any(isinstance(x, bool) or not isinstance(x, int) for x in seeds) or set(seeds) != set(Q3COST_SEEDS):
        raise ValueError(f"Q3COST manifest: seeds {seeds!r} != {Q3COST_SEEDS} (I-D43, R3-Q3)")
    b = manifest["b"]
    if isinstance(b, bool) or b != Q3COST_BUDGET:
        raise ValueError(f"Q3COST manifest: b = {b!r}, I-D43: {Q3COST_BUDGET}")


# ---------------------------------------------------------------------------
# Fronts in the G6a hash (§13.11, §13.12)
# ---------------------------------------------------------------------------

#: §13.12 Q3-45 (iii): exactly 40 lower-case hex digits, optionally "-dirty".
_COMMIT = re.compile(r"[0-9a-f]{40}(-dirty)?")


def front_sha256(front) -> str:
    """I-D23: SHA-256 of the canonical JSON of `front` (sort_keys, separators (",", ":"), as `strengths_hash`)."""
    return hashlib.sha256(json.dumps(front, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def check_front_for_hash(front_file) -> None:
    """§13.11 (Q3-43), §13.12 (Q3-45 (ii), (iii)); W-D20: a front file of I-D23 enters the G6a hash only when
    `source_commit` matches `[0-9a-f]{40}` without "-dirty" and `sha256` == SHA-256 of the canonical JSON of
    `front`. A missing field, another format or a mismatch -> ValueError; the file is not changed."""
    data = json.loads(Path(front_file).read_text(encoding="utf-8"))
    for field in ("source_commit", "sha256", "front"):
        if field not in data:
            raise ValueError(f"{front_file}: field {field!r} missing (§13.12)")
    commit = data["source_commit"]
    if not isinstance(commit, str) or _COMMIT.fullmatch(commit) is None:
        raise ValueError(f"{front_file}: source_commit {commit!r} is not [0-9a-f]{{40}}(-dirty)? (§13.12)")
    if commit.endswith("-dirty"):
        raise ValueError(f"{front_file}: built from code outside a commit ({commit}) (§13.11)")
    if data["sha256"] != front_sha256(data["front"]):
        raise ValueError(f"{front_file}: sha256 does not match the front (§13.11)")
