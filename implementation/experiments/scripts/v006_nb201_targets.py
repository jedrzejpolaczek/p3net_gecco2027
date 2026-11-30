"""Targets of the NB201 sources cifar100 and ImageNet16-120 (interfaces §13.19 I-D27, §13.20 Q3-52-Q3-54,
§13.21; registry g1 A8-I, R2-D6; W-D24).

`build_nb201_targets(run_root, *, front_dir=FRONT_DIR, out_dir=TARGETS_DIR, repo=REPO_ROOT) -> Path`:
0. `source_commit(repo)` with "-dirty" -> ValueError before any front or run file is read (§13.21 I2-33 pt 4);
1. `stages.check_front_for_hash` of both source fronts (`front_dir/oracle__nb201_<dataset>_v006.json`, I-D23)
   before any trace;
2. the run files of the plan `configs/pipeline/v006-nb201-targets.yaml` under `run_root` (every `*.json` with
   `search_space` = a `v006_tgt__*` configuration; the pipeline's `quarantine/` is skipped, §13.21 I2-31 (a)): method
   `v005_p3_canonical`, b = 350, seeds exactly 182-211 per space -- a missing run or a duplicate (space, seed)
   -> ValueError with the space name;
3. `indicator_traces(history, instance, front_dir=front_dir)` per run (IGD+ against the I-D23 front,
   `analysis_v006/traces.py`) -> `targets_from_traces(..., seeds=NB201_TARGET_SEEDS)`;
4. `out_dir/targets__NB201_sources.json` = {"targets", "seeds", "source_commit", "front_sha256", "sha256"}
   (`targets_sha256`), atomic write.

Run only on the author's "uruchom", on the run root `<commit>-tgt` of the 60 target runs:

    python scripts/v006_nb201_targets.py results/runs/<commit>-tgt
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

EXPERIMENTS_ROOT = Path(__file__).resolve().parent.parent
if str(EXPERIMENTS_ROOT) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS_ROOT))

from p3net.v006.measure_base import (  # noqa: E402
    NB201_TARGET_SEEDS,
    V005_BUDGET,
    V005_METHOD,
    targets_from_traces,
    targets_sha256,
)
from p3net.v006.stages import check_front_for_hash  # noqa: E402

from analysis_v005.fronts import FRONT_DIR  # noqa: E402
from analysis_v006.traces import (  # noqa: E402
    NB201_SOURCE_INSTANCES,
    SOURCE_FRONT_FILE,
    indicator_traces,
)
from scripts.v006_build_source_fronts import REPO_ROOT, source_commit  # noqa: E402

#: §13.19 I-D27: output directory and file of the targets.
TARGETS_DIR = EXPERIMENTS_ROOT / "results" / "v006" / "targets"
TARGETS_FILE = "targets__NB201_sources.json"
#: I-D27: space configurations of the target runs -> instance (configs/search_spaces/v006_tgt__*.yaml).
TGT_SPACES: dict[str, str] = {"v006_tgt__NB201-cifar100": "NB201/cifar100",
                              "v006_tgt__NB201-ImageNet16-120": "NB201/ImageNet16-120"}
#: run_pipeline.py: directory of the quarantined (replaced) run files of a run root (§13.21 I2-31 (a)).
QUARANTINE_DIR = "quarantine"


def _front_file(instance: str, front_dir) -> Path:
    return Path(front_dir) / SOURCE_FRONT_FILE.format(dataset=instance.split("/", 1)[1])


def _run_files(run_root: Path) -> dict[str, dict[int, dict]]:
    """{space config: {seed: run record}} of the TGT runs under `run_root`; ValueError (with the space name) for
    another method / b, a seed outside 182-211, a duplicate (space, seed) or a missing seed."""
    runs: dict[str, dict[int, dict]] = {name: {} for name in TGT_SPACES}
    where: dict[tuple[str, int], Path] = {}
    for path in sorted(run_root.rglob("*.json")):
        if path.relative_to(run_root).parts[0] == QUARANTINE_DIR:
            continue
        try:
            rec = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(rec, dict) or rec.get("search_space") not in TGT_SPACES:
            continue
        space, seed = rec["search_space"], rec.get("seed")
        if rec.get("method") != V005_METHOD or rec.get("budget") != V005_BUDGET:
            raise ValueError(f"{space}: {path.name} is not {V005_METHOD} at b = {V005_BUDGET} (I-D27)")
        if seed not in NB201_TARGET_SEEDS:
            raise ValueError(f"{space}: {path.name} has seed {seed!r} outside "
                             f"{NB201_TARGET_SEEDS[0]}-{NB201_TARGET_SEEDS[-1]} (A8-I)")
        if (space, seed) in where:
            raise ValueError(f"{space}: duplicate run for seed {seed}: {where[space, seed]} and {path} (I-D27)")
        where[space, seed] = path
        runs[space][seed] = rec
    for space, by_seed in runs.items():
        missing = [s for s in NB201_TARGET_SEEDS if s not in by_seed]
        if missing:
            raise ValueError(f"{space} ({TGT_SPACES[space]}): missing runs for seeds {missing} (I-D27)")
    return runs


def _atomic_json(path: Path, payload) -> None:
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


def build_nb201_targets(run_root, *, front_dir=FRONT_DIR, out_dir=TARGETS_DIR, repo=REPO_ROOT) -> Path:
    """§13.19 I-D27, §13.20 Q3-54 (a), §13.21; W-D24. Returns `out_dir/targets__NB201_sources.json`."""
    commit = source_commit(repo)
    if commit.endswith("-dirty"):
        raise ValueError(f"uncommitted changes in the code directories ({commit}); commit first (§13.21 I2-33)")
    front_sha: dict[str, str] = {}
    for instance in NB201_SOURCE_INSTANCES:
        path = _front_file(instance, front_dir)
        check_front_for_hash(path)
        front_sha[instance] = json.loads(path.read_text(encoding="utf-8"))["sha256"]
    runs = _run_files(Path(run_root))
    traces = {TGT_SPACES[space]: {seed: dict(indicator_traces(rec["history"], TGT_SPACES[space],
                                                              front_dir=front_dir))
                                  for seed, rec in sorted(by_seed.items())}
              for space, by_seed in runs.items()}
    targets = targets_from_traces(traces, seeds=NB201_TARGET_SEEDS)
    out = Path(out_dir) / TARGETS_FILE
    _atomic_json(out, {"targets": targets, "seeds": list(NB201_TARGET_SEEDS), "source_commit": commit,
                       "front_sha256": front_sha, "sha256": targets_sha256(targets)})
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="I-D27: targets of the NB201 sources (run on 'uruchom').")
    parser.add_argument("run_root", type=Path, help="results/runs/<commit>-tgt")
    args = parser.parse_args(argv)
    print(build_nb201_targets(args.run_root))
    return 0


if __name__ == "__main__":
    sys.exit(main())
