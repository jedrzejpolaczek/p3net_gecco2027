"""Measurement of the base on the NB201 sources cifar100 and ImageNet16-120 (interfaces §13.19 I-D26, §13.20
Q3-51 (b), Q3-55 (a), Q3-56 (a); registry g1 R9-A-R9-H, A4, A10, D-G3; W-D23).

- `calibrate_nb201(*, substrates=None, out_dir=BASE_DIR, repo=REPO_ROOT) -> Path`: `p3net.v006.measure_base.calibrate_n`
  on both sources `graph.NB201_SOURCES`, target `graph.NB201_TARGET`, contexts
  `context_lists(space, N_CONTEXT_LIST, seed=BASE_CONTEXT_SEED)` (R9-H), `graph_replica = NB201_GRAPH_REPLICA`
  -> `out_dir/n_kal__NB201.json` = its output + `"source_commit"`.
- `measure_nb201(*, substrates=None, out_dir=BASE_DIR, repo=REPO_ROOT) -> list[Path]`: needs
  `out_dir/n_kal__NB201.json` of the current commit with `n_kal` != None and c for every (source, objective) at
  m = n_kal (D-G4a); per source `measure_source(rep1, rep2, space, contexts[:n_kal], c={k: c_k at m = n_kal})`
  -> `out_dir/measure__NB201__<dataset>.json`; then the pilot bases of EX2 / EX4 / EX5 (A10, "base from the other
  source"): `base_strengths_path(S, root=out_dir)` <- D of the other source, q* = q_r* = None.
- `substrates` = {dataset: (replica 777, replica 888)}, keys exactly {cifar100, ImageNet16-120} (Q3-56 (a));
  None -> `NB201SourceSubstrate(dataset, seed=777 / 888)`, built only after every guard.
- Guards before the first query (and before any substrate is built): the keys of `substrates`; `source_commit(repo)`
  without "-dirty" (changes in `FRONT_CODE_DIRS`, Q3-55 (a)); `measure`: the calibration file;
  `stages.check_base_measurement({"instances": both sources, "measured_at": now, "g6a_hash_at": None})` (A4).
- No target instance is read; nothing is written outside `out_dir`.

Run only on the author's "uruchom", after the commit and the rebuild of the NB201 fronts (§13.19 order):

    python scripts/v006_measure_nb201_base.py calibrate
    python scripts/v006_measure_nb201_base.py measure
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

EXPERIMENTS_ROOT = Path(__file__).resolve().parent.parent
if str(EXPERIMENTS_ROOT) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS_ROOT))

import yaml  # noqa: E402
from p3net.v006.benchmarks import nb201_source  # noqa: E402
from p3net.v006.graph import (  # noqa: E402
    NB201_NOISE_SEEDS,
    NB201_SOURCES,
    NB201_TARGET,
    save_base_strengths,
)
from p3net.v006.measure_base import (  # noqa: E402
    BASE_CONTEXT_SEED,
    N_CONTEXT_LIST,
    NB201_GRAPH_REPLICA,
    calibrate_n,
    context_lists,
    measure_source,
)
from p3net.v006.stages import check_base_measurement  # noqa: E402

from scripts.run_experiment_v006 import (  # noqa: E402
    BASE_DIR,
    base_strengths_path,
    build_search_space_v006,
)
from scripts.v006_build_source_fronts import REPO_ROOT, source_commit  # noqa: E402

#: §13.19 I-D26: space configuration of each source (configs/search_spaces).
SPACE_CONFIGS: dict[str, str] = {"NB201/cifar100": "nb201_source_cifar100_v006.yaml",
                                 "NB201/ImageNet16-120": "nb201_source_imagenet16_120_v006.yaml"}
SPACE_DIR = EXPERIMENTS_ROOT / "configs" / "search_spaces"
#: §13.19 I-D26: output files in `out_dir`.
CALIBRATION_FILE = "n_kal__NB201.json"
MEASURE_FILE = "measure__NB201__{dataset}.json"


def _dataset(instance: str) -> str:
    return instance.split("/", 1)[1]


def _check_substrates(substrates) -> None:
    """Q3-56 (a): keys exactly {cifar100, ImageNet16-120}; a missing or extra key -> ValueError."""
    if substrates is None:
        return
    want = {_dataset(s) for s in NB201_SOURCES}
    got = set(substrates)
    if got != want:
        raise ValueError(f"substrates keys {sorted(got)} != the NB201 sources {sorted(want)} (Q3-56, I-D26)")


def _clean_commit(repo) -> str:
    """§13.20 Q3-55 (a): `source_commit(repo)`; "-dirty" (a change in FRONT_CODE_DIRS) -> ValueError."""
    commit = source_commit(repo)
    if commit.endswith("-dirty"):
        raise ValueError(f"uncommitted changes in the code directories ({commit}); commit first (§13.11, Q3-55)")
    return commit


def _guard_measurement() -> None:
    """A4 (I-D10): only the NB201 sources, before the G6a hash."""
    check_base_measurement({"instances": list(NB201_SOURCES),
                            "measured_at": datetime.now(timezone.utc).isoformat(), "g6a_hash_at": None})


def _space():
    """§13.19 I-D26: the space of the source configuration (both sources share the NB201 genotype space; the
    first source's configuration is used for the one context list, R9-H)."""
    cfg = yaml.safe_load((SPACE_DIR / SPACE_CONFIGS[NB201_SOURCES[0]]).read_text(encoding="utf-8"))
    space = build_search_space_v006(cfg)
    return space[0] if isinstance(space, tuple) else space


def _replicas(substrates) -> dict[str, tuple]:
    """{instance: (rep1, rep2)} in the order of `NB201_SOURCES`; None -> the real substrates 777 / 888."""
    if substrates is None:
        rep1, rep2 = NB201_NOISE_SEEDS
        substrates = {ds: (nb201_source.NB201SourceSubstrate(ds, seed=rep1),
                           nb201_source.NB201SourceSubstrate(ds, seed=rep2))
                      for ds in (_dataset(s) for s in NB201_SOURCES)}
    return {s: tuple(substrates[_dataset(s)]) for s in NB201_SOURCES}


def _atomic_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    try:
        with open(tmp, "w", encoding="utf-8") as handle:
            handle.write(json.dumps(payload, indent=1))
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()


def _pairs_json(by_obj) -> dict[str, list]:
    """{k: {(i, j): v}} -> {"k": [[i, j, v], ...]} sorted by (i, j) (the list form of `save_base_strengths`)."""
    return {str(k): [[int(i), int(j), float(v)] for (i, j), v in sorted(m.items())] for k, m in by_obj.items()}


def calibrate_nb201(*, substrates=None, out_dir=BASE_DIR, repo=REPO_ROOT) -> Path:
    """§13.19 I-D26 `calibrate`, §13.20 Q3-51 (b); W-D23. Returns `out_dir/n_kal__NB201.json`; `n_kal = None` is
    written too (stop to the author, R9-B; `main` exits with a non-zero code)."""
    _check_substrates(substrates)
    commit = _clean_commit(repo)
    _guard_measurement()
    space = _space()
    contexts = context_lists(space, N_CONTEXT_LIST, seed=BASE_CONTEXT_SEED)
    out = calibrate_n(_replicas(substrates), space, target=NB201_TARGET, contexts=contexts,
                      context_seed=BASE_CONTEXT_SEED, graph_replica=NB201_GRAPH_REPLICA)
    path = Path(out_dir) / CALIBRATION_FILE
    _atomic_json(path, {**json.loads(json.dumps(out)), "source_commit": commit})
    return path


def _calibration_c(out_dir, commit: str) -> tuple[int, dict[str, dict[int, float]]]:
    """§13.19 I-D26 `measure`: the calibration file of this commit, `n_kal` != None, c for every (source, k) at
    m = n_kal -> (n_kal, {instance: {k: c_k}}); otherwise ValueError (D-G4a)."""
    path = Path(out_dir) / CALIBRATION_FILE
    if not path.is_file():
        raise ValueError(f"{path} missing: run `calibrate` first (I-D26)")
    doc = json.loads(path.read_text(encoding="utf-8"))
    if doc.get("source_commit") != commit:
        raise ValueError(f"{path.name}: source_commit {doc.get('source_commit')!r} != current commit {commit} (I-D26)")
    n_kal = doc.get("n_kal")
    if n_kal is None:
        raise ValueError(f"{path.name}: n_kal = None (no n passes, R9-B): stop to the author")
    c: dict[str, dict[int, float]] = {}
    for s in NB201_SOURCES:
        at_n = ((doc.get("per_source") or {}).get(s) or {}).get(str(n_kal)) or {}
        c_s = at_n.get("c") or {}
        missing = [k for k in (0, 1) if c_s.get(str(k)) is None]
        if missing:
            raise ValueError(f"{path.name}: no c for {s}, objective(s) {missing} at n_kal = {n_kal} (D-G4a)")
        c[s] = {k: float(c_s[str(k)]) for k in (0, 1)}
    return int(n_kal), c


def measure_nb201(*, substrates=None, out_dir=BASE_DIR, repo=REPO_ROOT) -> list[Path]:
    """§13.19 I-D26 `measure`, §13.20 Q3-51 (b); W-D23. Returns the two measurement files and the two pilot base
    files, all in `out_dir`."""
    _check_substrates(substrates)
    commit = _clean_commit(repo)
    n_kal, c = _calibration_c(out_dir, commit)
    _guard_measurement()
    space = _space()
    contexts = context_lists(space, N_CONTEXT_LIST, seed=BASE_CONTEXT_SEED)[:n_kal]
    replicas = _replicas(substrates)
    out_dir = Path(out_dir)
    paths: list[Path] = []
    d_of: dict[str, dict] = {}
    for s in NB201_SOURCES:
        rep1, rep2 = replicas[s]
        res = measure_source(rep1, rep2, space, contexts, c=c[s], instance=s, target=NB201_TARGET,
                             replicas=tuple(NB201_NOISE_SEEDS), context_seed=BASE_CONTEXT_SEED)
        d_of[s] = res["D"]
        path = out_dir / MEASURE_FILE.format(dataset=_dataset(s))
        _atomic_json(path, {"instance": s, "n_kal": n_kal, "D": _pairs_json(res["D"]), "N": _pairs_json(res["N"]),
                            "sigma": {str(k): v for k, v in res["sigma"].items()},
                            "c": {str(k): v for k, v in c[s].items()},
                            "manifest": json.loads(json.dumps(res["manifest"])), "source_commit": commit})
        paths.append(path)
    for pilot in NB201_SOURCES:  # A10: base of the pilot on S = D of the other source
        (other,) = [s for s in NB201_SOURCES if s != pilot]
        path = base_strengths_path(pilot, root=out_dir)
        save_base_strengths(d_of[other], path, target=pilot, sources=[other], q_star=None, q_r_star=None)
        paths.append(path)
    return paths


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="I-D26: base of the NB201 sources (run on 'uruchom').")
    parser.add_argument("mode", choices=("calibrate", "measure"))
    args = parser.parse_args(argv)
    if args.mode == "calibrate":
        path = calibrate_nb201()
        n_kal = json.loads(Path(path).read_text(encoding="utf-8")).get("n_kal")
        print(f"{path}: n_kal = {n_kal}")
        return 0 if n_kal is not None else 1
    for path in measure_nb201():
        print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
