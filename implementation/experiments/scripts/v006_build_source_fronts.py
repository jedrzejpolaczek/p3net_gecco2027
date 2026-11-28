"""Exact oracle fronts of the NB201 sources cifar100 and ImageNet16-120 (interfaces §13.9 I-D23, §13.10, §13.11,
§13.12; registry g1 R6-B, R6-C; W-D20).

Rule K1 of v005 (`analysis_v005/fronts.py`, `scripts/build_oracle_front.py`) on the substrate of the source runs:
every configuration of the space in `itertools.product` order, invalid ones dropped by `is_valid`, points =
`NB201SourceSubstrate.query(g)`, front = `analysis_v005.fronts.nondominated` (imported unchanged: minimisation,
duplicates collapsed, sorted by f1). `source_seed` comes only from the space configuration of the source runs
(R6-C, I2-16; missing field -> ValueError, never a default). Output
`results/reference_fronts/oracle__nb201_<dataset>_v006.json` with the v005 fields and `dataset`, `source_seed`,
`substrate`, `source_commit` (`source_commit(repo)`, §13.11), `sha256` (canonical JSON of `front`, as
`strengths_hash`); atomic write; an existing file is refused without `overwrite=True` (Q3-40). The file enters
the G6a hash (I-D15) through `p3net.v006.stages.check_front_for_hash`.

Run only on the author's "uruchom" (R6-C: ~11 min, ~0.2 worker-h [SZACUNEK]):

    python scripts/v006_build_source_fronts.py cifar100 configs/search_spaces/nb201_source_cifar100_v006.yaml
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import subprocess
import sys
import time
from pathlib import Path, PurePosixPath
from typing import Any

EXPERIMENTS_ROOT = Path(__file__).resolve().parent.parent
if str(EXPERIMENTS_ROOT) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS_ROOT))

import yaml  # noqa: E402
from p3net.problem.decoding import is_valid  # noqa: E402
from p3net.problem.genotype import Genotype  # noqa: E402
from p3net.v006.benchmarks import nb201_source  # noqa: E402
from p3net.v006.stages import front_sha256  # noqa: E402

from analysis_v005.fronts import FRONT_DIR, nondominated  # noqa: E402
from scripts import run_experiment_v006  # noqa: E402

REPO_ROOT = EXPERIMENTS_ROOT.parents[1]
#: I-D23 (G1-O6): the only datasets with a source front.
SOURCE_DATASETS: tuple[str, ...] = nb201_source.SOURCE_DATASETS
#: §13.10: field values of the front file.
SUBSTRATE_NAME = "NB201SourceSubstrate"
OBJECTIVES = "NB201SourceSubstrate.query: (100 − x-valid accuracy @200, edgegpu_energy)"
#: §13.11 (Q3-43): directories whose changes (tracked, staged or untracked) mark `source_commit` "-dirty".
FRONT_CODE_DIRS: tuple[str, ...] = ("implementation/lib", "implementation/experiments/scripts",
                                    "implementation/experiments/analysis_v005",
                                    "implementation/experiments/analysis_v006")


def front_path(dataset: str, out_dir=FRONT_DIR) -> Path:
    """I-D23: `out_dir/oracle__nb201_<dataset>_v006.json`."""
    return Path(out_dir) / f"oracle__nb201_{dataset}_v006.json"


def _check_dataset(dataset: Any) -> None:
    """I-D23 (W-D20): only the NB201 sources; checked before any data access."""
    if not isinstance(dataset, str) or dataset not in SOURCE_DATASETS:
        raise ValueError(f"dataset {dataset!r} is not an NB201 source {SOURCE_DATASETS} (G1-O6, I-D23)")


def _git(repo: Path, *args: str) -> str:
    proc = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8")
    if proc.returncode != 0:
        raise ValueError(f"git {' '.join(args)} failed in {repo}: {proc.stderr.strip()}")
    return proc.stdout


def _under(path: str, directory: str) -> bool:
    """§13.12 Q3-45 (i): prefix by path components (`implementation/library_notes` is not under `implementation/lib`)."""
    p, d = PurePosixPath(path).parts, PurePosixPath(directory).parts
    return p[:len(d)] == d


def source_commit(repo=REPO_ROOT) -> str:
    """§13.11 (Q3-43), §13.12 (Q3-44): full 40-character sha of HEAD of `repo`; suffix "-dirty" when
    `git status --porcelain` reports a change (also untracked files) under one of FRONT_CODE_DIRS."""
    top = Path(_git(Path(repo), "rev-parse", "--show-toplevel").strip())
    head = _git(top, "rev-parse", "HEAD").strip()
    # pathspecs limit the scan to the code directories; `_under` below still compares by path components
    entries = _git(top, "status", "--porcelain=v1", "-z", "--untracked-files=all", "--",
                   *FRONT_CODE_DIRS).split("\0")
    paths: list[str] = []
    i = 0
    while i < len(entries):
        entry = entries[i]
        i += 1
        if len(entry) < 4:
            continue
        status, path = entry[:2], entry[3:]
        paths.append(path)
        if status[0] in "RC" or status[1] in "RC":  # rename / copy: the original path follows
            if i < len(entries):
                paths.append(entries[i])
            i += 1
    dirty = any(_under(p.rstrip("/"), d) for p in paths for d in FRONT_CODE_DIRS)
    return f"{head}-dirty" if dirty else head


def _atomic_write(path: Path, payload: dict) -> None:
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


def build_source_front(dataset: str, *, space_config: dict, substrate=None, space=None, out_dir=FRONT_DIR,
                       overwrite: bool = False, repo=REPO_ROOT) -> Path:
    """I-D23, §13.10 (Q3-39-Q3-41), §13.12 (Q3-44); W-D20. Order: (1) `dataset` is an NB201 source; (2)
    `dataset == space_config["dataset"]`; (3) `space_config` has `source_seed` -- all before any data access;
    (4) an existing output file without `overwrite` -> FileExistsError before the first substrate query; (5)
    `space=None` -> `build_search_space_v006(space_config)`, `substrate=None` ->
    `NB201SourceSubstrate(dataset, seed=source_seed)`; (6) enumeration, front, atomic write. Returns the path."""
    _check_dataset(dataset)
    if space_config.get("dataset") != dataset:
        raise ValueError(f"dataset {dataset!r} != space_config['dataset'] {space_config.get('dataset')!r} (Q3-41)")
    if "source_seed" not in space_config:
        raise ValueError("space_config has no source_seed (R6-C: taken only from the source run config)")
    source_seed = space_config["source_seed"]
    out = front_path(dataset, out_dir)
    if out.exists() and not overwrite:
        raise FileExistsError(f"{out} exists; pass overwrite=True to rebuild it (Q3-40)")
    if space is None:
        space = run_experiment_v006.build_search_space_v006(space_config)
    search_space, validity = space
    if substrate is None:
        substrate = nb201_source.NB201SourceSubstrate(dataset, seed=source_seed)
    start = time.perf_counter()
    points, n_all, n_valid = [], 0, 0
    for combo in itertools.product(*(d.values for d in search_space.domains)):
        n_all += 1
        g = Genotype(values=tuple(combo))
        if not is_valid(g, validity):
            continue
        n_valid += 1
        points.append(tuple(map(float, substrate.query(g))))
    front = [[float(f1), float(f2)] for f1, f2 in nondominated(points)]
    payload = {"search_space": f"NB201/{dataset}", "front": front, "n_enumerated": n_all, "n_valid": n_valid,
               "objectives": OBJECTIVES, "seconds": time.perf_counter() - start, "dataset": dataset,
               "source_seed": source_seed, "substrate": SUBSTRATE_NAME, "source_commit": source_commit(repo),
               "sha256": front_sha256(front)}
    _atomic_write(out, payload)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="I-D23: oracle front of an NB201 source (run on 'uruchom').")
    parser.add_argument("dataset", choices=SOURCE_DATASETS)
    parser.add_argument("space_config", type=Path, help="configs/search_spaces/nb201_source_<dataset>_v006.yaml")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args(argv)
    cfg = yaml.safe_load(args.space_config.read_text(encoding="utf-8"))
    print(build_source_front(args.dataset, space_config=cfg, overwrite=args.overwrite))
    return 0


if __name__ == "__main__":
    sys.exit(main())
