"""Measurement of the base on source instances and the targets of the main measure (interfaces §13.4 I-D13,
I-D14, §13.8-§13.11; card `elympus-domain-graph.md` D-G4c, D-G13a; registry G1 R4 S16, S20, R6-A, R6-B).

- context_lists (I-D13, R4 S20; W-D13): the context lists of D, deterministic at an explicit seed; the
  generator and the seed go to the manifest.
- measure_source (I-D13; Q1-50 (b), Q1-57 (b); W-D13): D per pair and objective with filter B at the
  constant sigma (I-D3) of the two replicas; N per pair = `noise_level` of replicas 1 and 2 (D-G3; §13.13,
  I1-15 (c)); SOURCE_ONLY_GUARD first.
- targets_from_traces, targets_from_v005 (I-D14, D-G13a; Q1-51, Q1-59, Q1-62, Q1-63; W-D14): targets
  @50 / @75 / @100 / @200 / @350 = medians of canonical P3 over the v005 seeds 62-91 from the prefix of the
  b = 350 runs, with the cell check b in {50, 100, 200} and the sha256 of the canonical JSON.
- V005_KEY (§13.11 Q1-64 (i)): v006 instance name -> key of `analysis_v005.spec.SPACES`.

Reading JAHS / FCNet before the G6a hash is refused by `p3net.v006.stages` (A4, I-D10), which the base
measurement script calls; this module only refuses target instances.
"""

from __future__ import annotations

import hashlib
import json
import random
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path
from statistics import median

from p3net.problem.genotype import Genotype, SearchSpace
from p3net.v006.analysis import SOURCE_ONLY_GUARD
from p3net.v006.graph import all_pairs, noise_level, pair_strength, sigma_estimate

#: §13.11 (Q1-64 (i)) [SPR `instance:` of `configs/search_spaces/*_v006.yaml`, `analysis_v005/spec.py:25-35`]
V005_KEY: dict[str, str] = {
    "FCNet/naval": "fcnet_naval_propulsion_v005",
    "FCNet/parkinsons": "fcnet_parkinsons_telemonitoring_v005",
    "FCNet/protein": "fcnet_protein_structure_v005",
    "FCNet/slice": "fcnet_slice_localization_v005",
    "JAHS-Bench-201/cifar10": "jahs_bench_201_v005",
    "JAHS-Bench-201/colorectal": "jahs_bench_201_colorectal_v005",
    "JAHS-Bench-201/fashion": "jahs_bench_201_fashion_v005",
    "NB201/cifar10-valid": "nas_bench_201_v005",
    "NAS-HPO-Bench-II/cifar10": "nas_hpo_bench_ii_v005",
}
#: D-G13a (A8-I, v005 decision R3 b): seeds of the v005 records that give the targets
V005_SEEDS: tuple[int, ...] = tuple(range(62, 92))
#: D-G13a / Q1-51: canonical P3 records of commit c674c91e, b = 350
V005_METHOD = "v005_p3_canonical"
V005_COMMIT = "c674c91e"
V005_BUDGET = 350
#: D-G13a: target budgets; Q1-51 / Q1-59 (v): cells checked against the prefix of the b = 350 run
TARGET_BUDGETS: tuple[int, ...] = (50, 75, 100, 200, 350)
CELL_BUDGETS: tuple[int, ...] = (50, 100, 200)
#: Q1-59 (ii) (b): record files read
V005_RECORD_GLOB = "raw/v005_*.json"
#: R4 S20 / Q1-50 (b): context generator written to the manifest
CONTEXT_GENERATOR = "random.Random(seed); SearchSpace.sample_uniform, n draws"


# ---------------------------------------------------------------------------
# Contexts and the measurement of one source (I-D13)
# ---------------------------------------------------------------------------

def context_lists(space: SearchSpace, n: int, *, seed: int) -> list[Genotype]:
    """W-D13 (I-D13, R4 S20): n uniform contexts from `random.Random(seed)` (`CONTEXT_GENERATOR`)."""
    if n < 1:
        raise ValueError("context_lists needs n >= 1")
    rng = random.Random(seed)
    return [space.sample_uniform(rng) for _ in range(n)]


class _Replica:
    """One replica as functions of the objectives, one substrate query per genotype."""

    def __init__(self, substrate) -> None:
        self._substrate = substrate
        self.cache: dict[Genotype, tuple[float, float]] = {}

    def __call__(self, g: Genotype) -> tuple[float, float]:
        if g not in self.cache:
            f1, f2 = self._substrate.query(g)
            self.cache[g] = (float(f1), float(f2))
        return self.cache[g]

    def objective(self, k: int) -> Callable[[Genotype], float]:
        return lambda g: self(g)[k]


def measure_source(substrate_rep1, substrate_rep2, space: SearchSpace, contexts: Sequence[Genotype], *, c: float,
                   instance: str, target: str, replicas: tuple, context_seed: int) -> dict:
    """W-D13 (I-D13; §13.8 Q1-50 (b), §13.9 Q1-57 (b)): `SOURCE_ONLY_GUARD(instance, target)` before any query;
    substrates = objects with `query(genotype) -> (f1, f2)`. Per objective k in {0, 1}:
    sigma_k = `sigma_estimate` over the configurations evaluated by the D measurement in both replicas (I-D3);
    D_k = `pair_strength` of replica 1 (the graph replica, D-G15a) with filter (c, sigma_k) for every pair;
    N_k = {pair: `noise_level`(replica 1, replica 2)} for the same pairs as D (D-G3; §13.13 I1-15 (c), §13.14
    Q1-65); reported only, enters no arm decision (W-G9). Replica 1 = the graph replica of D (D-G3: NB201 777),
    `replicas[0]` = its seed, written to the manifest as `graph_replica`.
    Output {"D": {0: {pair: D}, 1: {...}}, "N": {0: {pair: float}, 1: {...}}, "sigma": {0: float, 1: float},
    "manifest": {instance, target, replicas, graph_replica, context_seed, context_generator, n_contexts}}."""
    SOURCE_ONLY_GUARD(instance, target)
    contexts = list(contexts)
    rep1, rep2 = _Replica(substrate_rep1), _Replica(substrate_rep2)
    pairs = all_pairs(space.n)
    # the cells of D (unfiltered pass): fixes the evaluated configurations of sigma
    for i, j in pairs:
        pair_strength(rep1.objective(0), space, i, j, contexts)
    configs = list(rep1.cache)
    for g in configs:
        rep2(g)
    out: dict = {"D": {}, "N": {}, "sigma": {}}
    for k in (0, 1):
        f1, f2 = rep1.objective(k), rep2.objective(k)
        sigma = sigma_estimate(f1, f2, configs)
        out["sigma"][k] = sigma
        out["D"][k] = {(i, j): pair_strength(f1, space, i, j, contexts, c=c, sigma=sigma) for i, j in pairs}
        out["N"][k] = {(i, j): float(noise_level(f1, f2, space, i, j, contexts)) for i, j in pairs}
    out["manifest"] = {"instance": instance, "target": target, "replicas": list(replicas),
                       "graph_replica": replicas[0],
                       "context_seed": context_seed, "context_generator": CONTEXT_GENERATOR,
                       "n_contexts": len(contexts)}
    return out


# ---------------------------------------------------------------------------
# Targets from v005 (I-D14, D-G13a)
# ---------------------------------------------------------------------------

def _one_key(space: str, by_seed: Mapping) -> str:
    keys = {frozenset(t) for t in by_seed.values()}
    if len(keys) != 1 or len(next(iter(keys))) != 1:
        raise ValueError(f"{space!r}: expected one indicator key per space (R6-B), got {sorted(map(sorted, keys))}")
    return next(iter(next(iter(keys))))


def targets_from_traces(traces: Mapping[str, Mapping[int, Mapping[str, Sequence[float]]]], *,
                        budgets: Sequence[int] = TARGET_BUDGETS) -> dict:
    """W-D14 (D-G13a; §13.8 Q1-51, §13.10 Q1-62 (i)): {space: {seed: {key: trace}}} -> {space: {b: {key: median}}},
    value @b = trace[b - 1], median = `statistics.median` over the seeds; one indicator key per space (the one
    of the traces). Seeds != 62-91 or a trace shorter than 350 -> ValueError."""
    out: dict = {}
    for space, by_seed in traces.items():
        if sorted(by_seed) != list(V005_SEEDS):
            raise ValueError(f"{space!r}: seeds must be exactly {V005_SEEDS[0]}-{V005_SEEDS[-1]} (D-G13a)")
        key = _one_key(space, by_seed)
        for seed, t in by_seed.items():
            if len(t[key]) < V005_BUDGET:
                raise ValueError(f"{space!r}, seed {seed}: trace of length {len(t[key])} < {V005_BUDGET}")
        out[space] = {b: {key: median(by_seed[s][key][b - 1] for s in V005_SEEDS)} for b in budgets}
    return out


def targets_sha256(targets: Mapping) -> str:
    """W-D14 (§13.10 Q1-63 (b)): sha256 of the canonical JSON of `targets` with the budget keys as `str`
    (`sort_keys=True`, `separators=(",", ":")`) -- the same in memory and after reading the file."""
    as_file = json.loads(json.dumps(targets))
    return hashlib.sha256(json.dumps(as_file, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def _load_records(records_root: Path, keys: set[str]) -> dict:
    """{(search_space, budget, seed): record} of canonical P3 (Q1-59 (ii) (b)); a duplicate -> ValueError."""
    out: dict = {}
    for path in sorted(Path(records_root).glob(V005_RECORD_GLOB)):
        rec = json.loads(path.read_text(encoding="utf-8"))
        if rec.get("method") != V005_METHOD or rec.get("search_space") not in keys:
            continue
        b, seed = rec.get("budget"), rec.get("seed")
        if b not in (V005_BUDGET, *CELL_BUDGETS) or seed not in V005_SEEDS:
            continue
        k = (rec["search_space"], b, seed)
        if k in out:
            raise ValueError(f"duplicate v005 record {k} ({path.name})")
        out[k] = rec
    return out


def targets_from_v005(records_root, spaces: Sequence[str], *,
                      indicator: Callable[[list, str], Mapping[str, Sequence[float]]]) -> dict:
    """W-D14 (I-D14, D-G13a, R6-A; §13.8-§13.11 Q1-51, Q1-59, Q1-62-Q1-64): targets of the v006 instances
    `spaces` from the records `records_root/raw/v005_*.json` with `method == "v005_p3_canonical"`,
    `search_space == V005_KEY[space]`, seeds 62-91; traces = `indicator(rec["history"], space)` of the b = 350
    records -> `targets_from_traces`. `cell_check[space][b]` (b in {50, 100, 200}) = for every seed the history
    of the cell record b == `history[:b]` of the b = 350 record (exact); a missing cell record -> ValueError
    (space, b, seed). Output {"targets", "seeds", "source_commit", "cell_check", "sha256"}."""
    unknown = [s for s in spaces if s not in V005_KEY]
    if unknown:
        raise ValueError(f"no v005 key for {unknown} (V005_KEY, §13.11)")
    records = _load_records(Path(records_root), {V005_KEY[s] for s in spaces})
    traces: dict = {}
    cell_check: dict = {}
    for space in spaces:
        key = V005_KEY[space]
        full = {s: records[(key, V005_BUDGET, s)] for s in V005_SEEDS if (key, V005_BUDGET, s) in records}
        traces[space] = {s: dict(indicator(rec["history"], space)) for s, rec in full.items()}
        cell_check[space] = {}
        for b in CELL_BUDGETS:
            ok = True
            for s in V005_SEEDS:
                cell = records.get((key, b, s))
                if cell is None:
                    raise ValueError(f"missing v005 cell record: space {space!r}, b = {b}, seed {s}")
                if s not in full or cell["history"] != full[s]["history"][:b]:
                    ok = False
            cell_check[space][b] = ok
    targets = targets_from_traces(traces)
    return {"targets": targets, "seeds": list(V005_SEEDS), "source_commit": V005_COMMIT,
            "cell_check": cell_check, "sha256": targets_sha256(targets)}
