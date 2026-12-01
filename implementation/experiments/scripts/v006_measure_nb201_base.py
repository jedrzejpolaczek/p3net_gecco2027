"""Measurement of the base on the NB201 sources cifar100 and ImageNet16-120 (interfaces §13.22 I-D35, §13.19 I-D26,
§13.20 Q3-51 (b), Q3-55 (a), Q3-56 (a); §13.23 R12-C, §13.24 clarifications R13; registry g1 R11-A, R11-B, R11-D, R11-E,
R11-H, R12-C, R12-E, A4, A10, D-G3; W-D23, W-D28, W-D33).

- `measure_nb201(*, substrates=None, out_dir=BASE_DIR, repo=REPO_ROOT) -> list[Path]`: contexts = the map
  {(i, j): `graph.pair_contexts(space, i, j)`} over all pairs (R11-B, R11-H), the same for c and D; per source
  c_k = `graph.calibrate_c_quantile` (replicas 777 / 888, k in {0, 1}; R11-A, R11-D) at sigma_k of the unfiltered pass
  of D on these contexts (Q3-57), then `measure_source(rep1, rep2, space, contexts, c={0: c_0, 1: c_1})` ->
  `out_dir/measure__NB201__<dataset>.json`; then the pilot bases of EX2 / EX4 / EX5 (A10, "base from the other
  source"): `base_strengths_path(S, root=out_dir)` <- D of the other source, q* = q_r* = `PILOT_Q` (R12-C).
- Measurement file: {"instance", "D", "N", "sigma", "c", "c_quantile", "manifest", "source_commit"}; "c_quantile" =
  `C_QUANTILE` (Q3-58); the manifest of a map of contexts has `context_seed` = None and `n_contexts` =
  [[i, j, number], ...] (Q1-74, Q1-76, Q3-61).
- `substrates` = {dataset: (replica 777, replica 888)}, keys exactly {cifar100, ImageNet16-120} (Q3-56 (a));
  None -> `NB201SourceSubstrate(dataset, seed=777 / 888, api=api)` with one `nats_bench` API shared by the four
  substrates (R12-E: memory of the job), all built only after every guard.
- Guards before the first query (and before any substrate is built): the keys of `substrates`; `source_commit(repo)`
  without "-dirty" (changes in `FRONT_CODE_DIRS`, Q3-55 (a));
  `stages.check_base_measurement({"instances": both sources, "measured_at": now, "g6a_hash_at": None})` (A4).
- No target instance is read; nothing is written outside `out_dir`.

Run only on the author's "uruchom", after the commit and the rebuild of the NB201 fronts (§13.19 order):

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
from p3net.v006.analysis import SOURCE_ONLY_GUARD  # noqa: E402
from p3net.v006.benchmarks import nb201_source  # noqa: E402
from p3net.v006.graph import (  # noqa: E402
    NB201_NOISE_SEEDS,
    NB201_SOURCES,
    NB201_TARGET,
    all_pairs,
    calibrate_c_quantile,
    contexts_by_pair,
    pair_contexts,
    save_base_strengths,
    sigma_estimate,
)
from p3net.v006.measure_base import (  # noqa: E402
    C_QUANTILE,
    C_STEP,
    _d_configs,
    _Replica,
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
#: §13.23 R12-C (W-D33): q_star = q_r_star of the pilot bases (EX5; EX2 / EX4 override it by `params.q`).
PILOT_Q = 30
#: §13.19 I-D26: measurement file in `out_dir`.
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
    first source's configuration is used, §13.21 I2-33 (2))."""
    cfg = yaml.safe_load((SPACE_DIR / SPACE_CONFIGS[NB201_SOURCES[0]]).read_text(encoding="utf-8"))
    space = build_search_space_v006(cfg)
    return space[0] if isinstance(space, tuple) else space


def _replicas(substrates) -> dict[str, tuple]:
    """{instance: (rep1, rep2)} in the order of `NB201_SOURCES`; None -> the real substrates 777 / 888 on one API
    (W-D28, R12-E), created as `NB201SourceSubstrate._get_api` creates it."""
    if substrates is None:
        import nats_bench

        rep1, rep2 = NB201_NOISE_SEEDS
        api = nats_bench.create(str(nb201_source.DEFAULT_DATA_DIR), "tss", fast_mode=True, verbose=False)
        substrates = {ds: (nb201_source.NB201SourceSubstrate(ds, seed=rep1, api=api),
                           nb201_source.NB201SourceSubstrate(ds, seed=rep2, api=api))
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


def _calibrate_c(instance: str, rep1, rep2, space, contexts) -> dict[int, float]:
    """W-D28 (I-D35, R11-A, R11-D): {k: c_k} of one source, c_k = `calibrate_c_quantile` (replica 777 / 888, objective
    k) on `contexts`. sigma_k = `sigma_estimate` over the configurations of the unfiltered pass of D on the same
    contexts (`_d_configs`, the pass of `measure_source`; Q3-57). `SOURCE_ONLY_GUARD` before the first query."""
    SOURCE_ONLY_GUARD(instance, NB201_TARGET)
    r1, r2 = _Replica(rep1), _Replica(rep2)
    configs = _d_configs(r1, space, contexts_by_pair(space, contexts))
    c: dict[int, float] = {}
    for k in (0, 1):
        f1, f2 = r1.objective(k), r2.objective(k)
        c[k] = calibrate_c_quantile(f1, f2, space, contexts, sigma=sigma_estimate(f1, f2, configs),
                                    quantile=C_QUANTILE, step=C_STEP)
    return c


def measure_nb201(*, substrates=None, out_dir=BASE_DIR, repo=REPO_ROOT) -> list[Path]:
    """W-D23, W-D28, W-D33 (I-D35; §13.19 I-D26, §13.20 Q3-51 (b); R12-C): returns the two measurement
    files and the two pilot base files, all in `out_dir`. No calibration file is read (R11-E) and no `n_kal` is written (I2-35)."""
    _check_substrates(substrates)
    commit = _clean_commit(repo)
    _guard_measurement()
    space = _space()
    contexts = {(i, j): pair_contexts(space, i, j) for i, j in all_pairs(space.n)}
    replicas = _replicas(substrates)
    out_dir = Path(out_dir)
    paths: list[Path] = []
    d_of: dict[str, dict] = {}
    for s in NB201_SOURCES:
        rep1, rep2 = replicas[s]
        c = _calibrate_c(s, rep1, rep2, space, contexts)
        res = measure_source(rep1, rep2, space, contexts, c=c, instance=s, target=NB201_TARGET,
                             replicas=tuple(NB201_NOISE_SEEDS), context_seed=None)
        d_of[s] = res["D"]
        path = out_dir / MEASURE_FILE.format(dataset=_dataset(s))
        _atomic_json(path, {"instance": s, "D": _pairs_json(res["D"]), "N": _pairs_json(res["N"]),
                            "sigma": {str(k): v for k, v in res["sigma"].items()},
                            "c": {str(k): v for k, v in c.items()}, "c_quantile": C_QUANTILE,
                            "manifest": json.loads(json.dumps(res["manifest"])), "source_commit": commit})
        paths.append(path)
    for pilot in NB201_SOURCES:  # A10: base of the pilot on S = D of the other source
        (other,) = [s for s in NB201_SOURCES if s != pilot]
        path = base_strengths_path(pilot, root=out_dir)
        save_base_strengths(d_of[other], path, target=pilot, sources=[other], q_star=PILOT_Q, q_r_star=PILOT_Q)
        paths.append(path)
    return paths


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="I-D35: base of the NB201 sources (run on 'uruchom').")
    parser.add_argument("mode", choices=("measure",))
    parser.parse_args(argv)
    for path in measure_nb201():
        print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
