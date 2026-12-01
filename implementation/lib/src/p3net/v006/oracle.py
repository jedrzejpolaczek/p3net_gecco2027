"""Oracle base: the strengths measured on an instance itself (interfaces §13.23 I-D37, I-D38, I-D40 and the R13
clarifications Q1-77-Q1-80; registry G1 G1-O10, A7, R5-B, R12-A, R12-C, R12-E; card `elympus-domain-graph.md` §2).

oracle-KG is a measuring arm (upper limit of the transfer), outside the leakage properties; its base is measured by
the procedure of the source base and stored in its own file, which no other arm reads.

- measure_oracle (I-D37, I-D34; Q1-79, Q1-80; W-D30): the guard of the oracle, then the core shared with
  `measure_source`, without SOURCE_ONLY_GUARD; the NB201 sources at any time, every other known instance only after
  the G6b hash, NB201/cifar10 and unknown names never. c is an input (R11-D).
- save_oracle_strengths, load_oracle_strengths (I-D38, I-D40; Q1-77, Q1-78; W-D31): one JSON file with
  `"oracle": true` and a checksum of {"strengths", "q_star"}, so a base file (checksum of {"strengths", "q_star",
  "q_r_star"}) with an added flag is refused. The caller chooses the directory and the name
  (`results/v006/oracle/oracle__<space>__<dataset>.json`) and gives q_star of the main base of the target (I-D40).
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping, Sequence
from pathlib import Path

from p3net.problem.genotype import Genotype, SearchSpace
from p3net.v006.analysis import KNOWN_INSTANCES
from p3net.v006.graph import _OBJ_KEYS, NB201_SOURCES, Pair, _check_not_frozen, _strengths_json
from p3net.v006.measure_base import _check_c, _context_fields, _measure_core
from p3net.v006.stages import _time

#: I-D37 (1) (R12-A; Q1-79): the known instances refused always, also after G6b
ORACLE_EXCLUDED: frozenset[str] = frozenset({"NB201/cifar10"})
#: I-D37 (2) (R5-B, R12-A): the instances measured at any time (before G6b only these)
ORACLE_ANY_TIME: frozenset[str] = frozenset(NB201_SOURCES)


# ---------------------------------------------------------------------------
# Measurement (I-D37)
# ---------------------------------------------------------------------------

def _oracle_guard(instance: str, *, measured_at, g6b_hash_at) -> None:
    """W-D30 (I-D37, Q1-79): (1) a name outside KNOWN_INSTANCES or in ORACLE_EXCLUDED -> ValueError; (2) an NB201
    source -> accepted; (3) any other known instance needs `g6b_hash_at` and `measured_at` strictly later than it
    (moments of ISO 8601 times with an offset, `stages._time`), otherwise ValueError."""
    if instance not in KNOWN_INSTANCES:
        raise ValueError(f"unknown instance {instance!r} (I-D37)")
    if instance in ORACLE_EXCLUDED:
        raise ValueError(f"oracle on {instance!r} is always refused (R12-A, Q1-79)")
    if instance in ORACLE_ANY_TIME:
        return
    if g6b_hash_at is None:
        raise ValueError(f"oracle on {instance!r} before the G6b hash (I-D37, R5-B)")
    if not _time(measured_at, "measured_at") > _time(g6b_hash_at, "g6b_hash_at"):
        raise ValueError(f"oracle on {instance!r} measured not later than the G6b hash (I-D37)")


def measure_oracle(rep1, rep2, space: SearchSpace, contexts: Sequence[Genotype] | Mapping[Pair, Sequence[Genotype]],
                   *, c: Mapping[int, float], instance: str, replicas: tuple, context_seed: int | None,
                   measured_at: str, g6b_hash_at: str | None = None) -> dict:
    """W-D30 (I-D37, I-D34; G1-O10, R12-A, R12-C; Q1-79, Q1-80): `_oracle_guard` before any query, then the checks of
    c, contexts and `context_seed` of `measure_source` (also before any query) and the shared core `_measure_core`.
    `rep1`, `rep2` = substrates with `query(genotype) -> (f1, f2)`; without a second replica the caller gives
    rep2 = rep1 (sigma = 0). `c` = {0: c_0, 1: c_1}, not computed here (R11-D).
    Output as `measure_source` plus `"oracle": True`; the manifest has `target` = `instance` (the oracle measures the
    target itself, G1-O10), `measured_at` and `g6b_hash_at`."""
    _oracle_guard(instance, measured_at=measured_at, g6b_hash_at=g6b_hash_at)
    c_map = _check_c(c)
    contexts = contexts if isinstance(contexts, Mapping) else list(contexts)
    fields = _context_fields(space, contexts, context_seed)
    # OPEN I1-19: every pair of `space` is measured, also on II-Plus (A7, R12-C: 28 pairs)
    out = _measure_core(rep1, rep2, space, contexts, c_map)
    out["manifest"] = {"instance": instance, "target": instance, "replicas": list(replicas),
                       "graph_replica": replicas[0], "c": c_map, **fields,
                       "measured_at": measured_at, "g6b_hash_at": g6b_hash_at}
    out["oracle"] = True
    return out


# ---------------------------------------------------------------------------
# Oracle strengths file (I-D38, I-D40)
# ---------------------------------------------------------------------------

def _oracle_hash(strengths, q_star) -> str:
    """W-D31 (Q1-78): SHA-256 of the canonical JSON of {"strengths", "q_star"}; a base file also has the key
    "q_r_star" there (`graph._strengths_hash`), so the two checksums differ also at q_r_star = None."""
    obj = {"strengths": strengths, "q_star": q_star}
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def save_oracle_strengths(base_strengths: Mapping[int, Mapping[Pair, float]], path, *, target: str,
                          q_star: int | None, manifest: Mapping) -> dict:
    """W-D31 (I-D38, I-D40; Q1-77, Q1-78): writes exactly `path` with {"oracle": true, "target", "strengths_hash",
    "q_star", "strengths": {"f1": [[i, j, D], ...], "f2": [...]} sorted by (i, j) as in I-B6, "manifest"}; no
    `sources`. `q_star` = q_star of the main base of the target, given by the caller (I-D40). A base directory frozen
    at G6b (I-D21, W-D18) -> ValueError. Returns the document."""
    _check_not_frozen(path)
    strengths = _strengths_json(base_strengths)
    data = {"oracle": True, "target": target, "strengths_hash": _oracle_hash(strengths, q_star), "q_star": q_star,
            "strengths": strengths, "manifest": dict(manifest)}
    Path(path).write_text(json.dumps(data, indent=1), encoding="utf-8")
    return data


def load_oracle_strengths(path, *, target: str) -> dict:
    """W-D31 (I-D38; Q1-77, Q1-78): {"base_strengths": {0: {(i, j): D}, 1: {...}}, "q_star"}; a file without
    `"oracle": true`, another target or a checksum that does not match the content (also a base file with an added
    flag) -> ValueError."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("oracle") is not True:
        raise ValueError(f"{path}: not an oracle strengths file ('oracle': true) (I-D38)")
    if data.get("target") != target:
        raise ValueError(f"oracle strengths of {data.get('target')!r}, not of {target!r} (I-D38)")
    strengths, q_star = data.get("strengths"), data.get("q_star")
    if _oracle_hash(strengths, q_star) != data.get("strengths_hash"):
        raise ValueError(f"{path}: content does not match strengths_hash (Q1-78)")
    base = {k: {(int(i), int(j)): float(d) for i, j, d in strengths[name]} for name, k in _OBJ_KEYS}
    return {"base_strengths": base, "q_star": q_star}
