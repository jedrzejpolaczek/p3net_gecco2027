"""NAS-Bench-201 source instances of the dependency base: cifar100 and ImageNet16-120 (interfaces §11.1, §11.4
I-B1-I-B3; W-B1-W-B7; register G1-O6, G1-T6, G1-V6 (v), G2-D12 D1).

f1 = 100 - `valid-accuracy` of the `x-valid` split after 200 epochs (for these datasets the API name has no
`-valid` suffix, validation = `x-valid`; `nats_bench/api_utils.py:867-872`, `api_topology.py:311-317` per §11),
of one seed (`is_random=seed`, D on 777, N = 777 vs 888) or the mean over seeds (`seed=None`, selection runs
only). f2 = `edgegpu_energy` of HW-NAS-Bench for the same dataset (Li et al. 2021 §3.1), from a per-dataset
table built by the v005 builder (`p3net.v005.benchmarks.build_energy_table_hwnasbench`, unchanged, R2-D17).

Leak guard (W-B1, W-B7): any dataset other than cifar100 / ImageNet16-120 -- in particular the target
`cifar10-valid` and `cifar10` (same images, "Wykluczone wszędzie") -- is refused before any data access.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

from p3net.problem.genotype import Genotype
from p3net.v005 import benchmarks as v005_benchmarks
from p3net.v005.benchmarks import DEFAULT_TABLE, NB201Energy, arch_str

#: G1-O6: the two source datasets of the NB201 base.
SOURCE_DATASETS: tuple[str, ...] = ("cifar100", "ImageNet16-120")
#: G1-O6, G2-D12 D1: D on seed 777, N = 777 vs 888.
SOURCE_SEEDS: tuple[int, ...] = (777, 888)
#: G1-O6: 200-epoch results only (12-epoch versions rejected).
EPOCHS = 200
#: x-valid split of the source datasets (§11, `api_topology.py:311-317`).
VALID_SPLIT = "x-valid"
#: Decision recorded in the table metadata (§11.1).
DECISION = "G1-O6"

_EXPERIMENTS = Path(__file__).resolve().parents[6] / "implementation" / "experiments"
#: As v005 `substrates/nas_bench_201.py` (`DEFAULT_DATA_DIR`).
DEFAULT_DATA_DIR = _EXPERIMENTS / "data" / "cache" / "nats_bench"
#: As v005 `scripts/download_data.py` (`HWNASBENCH_FILE`); sha256 = v005 `HWNASBENCH_SHA256` (W-B5).
HWNASBENCH_FILE = _EXPERIMENTS / "data" / "cache" / "hw_nas_bench" / "HW-NAS-Bench-v1_0.pickle"


def _check_dataset(dataset: str) -> None:
    """W-B1: only the source datasets; anything else -> ValueError before any data access."""
    if dataset not in SOURCE_DATASETS:
        raise ValueError(f"NB201 source adapter: dataset {dataset!r} refused; only {SOURCE_DATASETS} (G1-O6, G1-T6)")


def _check_seed(seed) -> None:
    """W-B3: seed None (mean over seeds) or one of SOURCE_SEEDS; never True / False (random / mean by flag)."""
    if seed is None:
        return
    if isinstance(seed, bool) or not isinstance(seed, int) or seed not in SOURCE_SEEDS:
        raise ValueError(f"NB201 source adapter: seed {seed!r} refused; only None or {SOURCE_SEEDS} (G2-D12 D1)")


def energy_table_path(dataset: str) -> Path:
    """W-B4 (§11.1): `results/benchmark_tables/nb201_energy_<dataset>.json`, next to the v005 table and never it."""
    _check_dataset(dataset)
    return DEFAULT_TABLE.parent / f"nb201_energy_{dataset}.json"


def build_source_energy_table(dataset: str, pickle_path=HWNASBENCH_FILE, *, nats_index: Callable[[str], int],
                              out_path: Path | None = None) -> dict:
    """W-B4, W-B5 (§11.1, §11.4 I-B2, I-B3): the v005 builder with `dataset=...` and the mandatory NATS index
    check; metadata overwritten: `dataset`, `input_resolution` = None (the pickle config has only `name`, `C`,
    `N`, `num_classes`), `decision` = "G1-O6"; `index_mismatches_vs_nats` (int) kept. Written to `out_path`
    (default `energy_table_path(dataset)`)."""
    _check_dataset(dataset)
    out = Path(out_path) if out_path is not None else energy_table_path(dataset)
    payload = v005_benchmarks.build_energy_table_hwnasbench(pickle_path, out, dataset=dataset,
                                                            nats_index=nats_index)
    meta = {**payload["metadata"], "dataset": dataset, "input_resolution": None, "decision": DECISION}
    meta["index_mismatches_vs_nats"] = int(meta["index_mismatches_vs_nats"])
    payload = {"metadata": meta, "energy": payload["energy"]}
    out.write_text(json.dumps(payload), encoding="utf-8")
    return payload


class NB201SourceSubstrate:
    """W-B1-W-B7 (§11.1, §11.4 I-B1). `api=None` -> `nats_bench.create(data_dir, "tss", fast_mode=True,
    verbose=False)` at the first query; the energy table (default `energy_table_path(dataset)`) is read at the
    first query and its metadata `dataset` must equal the adapter's (W-B4)."""

    def __init__(self, dataset: str, *, seed: int | None = None, data_dir=DEFAULT_DATA_DIR,
                 energy_table: str | Path | None = None, api=None):
        _check_dataset(dataset)
        _check_seed(seed)
        self.dataset = dataset
        self.seed = seed
        self.data_dir = Path(data_dir)
        self._energy_path = Path(energy_table) if energy_table is not None else energy_table_path(dataset)
        self._api = api
        self._energy = None

    def instance_name(self) -> str:
        """I-S7: "NB201/<dataset>"."""
        return f"NB201/{self.dataset}"

    def _get_api(self):
        if self._api is None:
            import nats_bench

            self._api = nats_bench.create(str(self.data_dir), "tss", fast_mode=True, verbose=False)
        return self._api

    def _get_energy(self):
        if self._energy is None:
            table = NB201Energy(self._energy_path)
            got = table.metadata().get("dataset")
            if got != self.dataset:
                raise ValueError(f"energy table {self._energy_path} is for dataset {got!r}, not {self.dataset!r} (W-B4)")
            self._energy = table
        return self._energy

    def _f1(self, g: Genotype) -> float:
        """W-B2, W-B3, W-B6: 100 - x-valid accuracy at 200 epochs; `is_random` = the seed or False, never True."""
        api = self._get_api()
        index = api.query_index_by_arch(arch_str(g))
        is_random = False if self.seed is None else int(self.seed)
        metrics = api.query_meta_info_by_index(index, hp=str(EPOCHS)).get_metrics(
            self.dataset, VALID_SPLIT, iepoch=None, is_random=is_random)
        acc = None if metrics is None else metrics.get("accuracy")
        if acc is None:
            raise ValueError(f"NB201 {self.dataset}: no {VALID_SPLIT} result for {arch_str(g)} (W-B2)")
        return 100.0 - float(acc)

    def query(self, genotype: Genotype) -> tuple[float, float]:
        """§11.1: (100 - valid-accuracy at x-valid, edgegpu_energy of the dataset)."""
        energy = self._get_energy()
        f1 = self._f1(genotype)
        return (f1, float(energy.energy(genotype)))
