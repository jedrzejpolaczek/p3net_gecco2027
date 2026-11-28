"""Indicator traces of a run history (registry G1 R6-A, R6-B, R6-C; interfaces §13.9-§13.11, I-D23; card
`elympus-domain-graph.md` D-G12a).

R6-A: the trace is computed with `analysis_v005.metrics` / `analysis_v005.fronts` unchanged, so the
normalisation of v006 = v005 by construction. R6-B: one indicator per space --
- the 9 v005 spaces (`V005_KEY`): the metric of `analysis_v005.spec.SPACES` (IGD+ against the oracle front:
  FCNet x4, NAS-HPO-Bench-II, NB201/cifar10-valid; HV with the JAHS bounds: JAHS x3);
- NB201/cifar100, NB201/ImageNet16-120: IGD+ against the source front of I-D23
  (`oracle__nb201_<dataset>_v006.json` in `front_dir`, checked: `search_space`, sha256 of `front`);
- NAS-HPO-Bench-II-Plus/cifar10: HV with the bounds of `nhb2plus.load_hv_bounds()` (U-2 (a));
every other name -> ValueError before any file is read.

trace[t] = indicator of `history[:t + 1]`, length = len(history); HV without a sign change
(`p3net.v006.measures.INDICATORS["hv"] = True`). `front` / `bounds` given -> no file access (tests).
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping, Sequence
from pathlib import Path

import numpy as np
from p3net.v006.measure_base import V005_KEY

from analysis_v005 import metrics, spec
from analysis_v005.fronts import FRONT_DIR, load_jahs_bounds, load_oracle

#: R6-B, R6-C: NB201 source instances with an I-D23 front; II-Plus with HV bounds (U-2 (a))
NB201_SOURCE_INSTANCES: tuple[str, ...] = ("NB201/cifar100", "NB201/ImageNet16-120")
IIPLUS_INSTANCE = "NAS-HPO-Bench-II-Plus/cifar10"
#: I-D23 (§13.9): file name of the source front
SOURCE_FRONT_FILE = "oracle__nb201_{dataset}_v006.json"
#: analysis_v005.spec metric name -> v006 indicator key (`p3net.v006.measures.INDICATORS`)
_V005_METRIC = {"hv": "hv", "igd": "igd+"}


def indicator_key(space: str) -> str:
    """R6-B: the one indicator ("hv" / "igd+") of a v006 instance name; outside the table -> ValueError."""
    if space in V005_KEY:
        return _V005_METRIC[spec.SPACES[V005_KEY[space]][1]]
    if space in NB201_SOURCE_INSTANCES:
        return "igd+"
    if space == IIPLUS_INSTANCE:
        return "hv"
    raise ValueError(f"no indicator for {space!r} (R6-B table: V005_KEY, NB201 sources, II-Plus)")


def _front_sha256(front) -> str:
    """I-D23: sha256 of the canonical JSON of `front` (as `strengths_hash`)."""
    return hashlib.sha256(json.dumps(front, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def load_source_front(space: str, front_dir=FRONT_DIR) -> list[tuple[float, float]]:
    """W-D20 (I-D23; §13.11 Q1-64 (iii)-(iv)): the front of an NB201 source from its I-D23 file; no file ->
    FileNotFoundError; `search_space != space` or sha256 of `front` != the stored one -> ValueError."""
    dataset = space.split("/", 1)[1]
    path = Path(front_dir) / SOURCE_FRONT_FILE.format(dataset=dataset)
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("search_space") != space:
        raise ValueError(f"{path.name}: search_space {data.get('search_space')!r} != {space!r}")
    if _front_sha256(data["front"]) != data.get("sha256"):
        raise ValueError(f"{path.name}: sha256 of the front does not match")
    return [tuple(p) for p in data["front"]]


def _bounds(space: str) -> Mapping:
    if space == IIPLUS_INSTANCE:
        from p3net.v006.benchmarks.nhb2plus import load_hv_bounds

        b = load_hv_bounds()
        return {"f1": list(b["f1"]), "f2": list(b["f2"])}
    return load_jahs_bounds()[V005_KEY[space]]


def _front(space: str, front_dir) -> list[tuple[float, float]]:
    if space in NB201_SOURCE_INSTANCES:
        return load_source_front(space, front_dir)
    return load_oracle(V005_KEY[space])


def indicator_traces(history: Sequence[Mapping], space: str, *, front=None, bounds=None,
                     front_dir=FRONT_DIR) -> dict[str, list[float]]:
    """R6-A, R6-B, W-D20 (§13.9, §13.10 Q1-61, Q3-42): {"hv": [...]} or {"igd+": [...]} of the run history
    (`[{"genotype", "objectives"}, ...]`) on the v006 instance `space`. IGD+ = `metrics.IGDPlus(front)(points)`,
    HV = `metrics.hv_jahs(points, bounds, spec.HV_REF)`, bounds {"f1": [lo, hi], "f2": [lo, hi]}."""
    key = indicator_key(space)
    points = [tuple(float(x) for x in h["objectives"]) for h in history]
    if key == "igd+":
        ref = _front(space, front_dir) if front is None else front
        ind = metrics.IGDPlus(np.asarray(ref, dtype=float))
        return {key: [float(ind(points[:t])) for t in range(1, len(points) + 1)]}
    bnd = _bounds(space) if bounds is None else bounds
    return {key: [float(metrics.hv_jahs(points[:t], bnd, spec.HV_REF)) for t in range(1, len(points) + 1)]}
