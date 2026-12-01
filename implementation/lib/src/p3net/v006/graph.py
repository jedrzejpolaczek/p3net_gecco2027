"""Variable-dependency graph of track G: the base, noise filter B, q selection and the arm graphs
(card `notes/plans/v006/v006-sources/elympus-domain-graph.md` D-G1-D-G10, D-G4a; interfaces §1, §10).

- DomainGraph (D-G1): only edges ("dependent"); every other pair is "unknown". `definition_edges` are the
  edges known from the definition of the space (II-Plus momentum-optimizer, D-N5 / R3-N6).
- pair_strength (D-G3): D_rank = share of cases (value pair u, w of i; value pair b, b' of j; context) in
  which the order of u vs w changes; mean over the value pairs, max of both directions; invalid cells
  skipped (G0-6). With c, sigma: filter B (D-G4), a change counts only when |Delta| > c * 2 sigma.
  Genotypes in the encoding of the space (§13.17, R8-E): `g.values[i]` in `space.domains[i].values`; loops
  run over indices u in range(k_i), the genotype gets `space.domains[i].values[u]`; cell validity
  `cell_valid` on values.
- noise_level (D-G3, Q1-05): the same formula with the seed in place of the change of the other variable.
- sigma_estimate, noise_strength (I-D3, I-D4, D-G4c, R5-C; W-D3, W-D4), calibration_plan (I-D5, D-G4d, D-G4e;
  W-D5), reference_graph (I-D6, D-G15a; W-D6), per-fold strengths file (I-D8; W-D8) and the G6b marker (I-D21;
  W-D18) -- round G4d (interfaces §13.1, §13.2, §13.8).
- calibrate_c_quantile (I-D31, R11-A, R11-G; W-D25), pair_contexts (I-D32, R11-B; W-D26), contexts_by_pair (I-D33,
  Q1-71, I1-18 (b); W-D27) -- rounds R11, R13 (interfaces §13.22).
- top_k_edges (D-G5, R2-D21), combine_sources (D-G6), select_q (D-G7), transfer_q (D-G9, A3), random_graph /
  perturbed_graph / arm_rng (R2-D12, R2-D20, G1-V7).

This module measures the base on source instances only. The run code (`p3net.v006.elympus`) never imports
the filter or the strength measurement (W-G8).
"""

from __future__ import annotations

import hashlib
import json
import logging
import math
import random
from array import array
from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from statistics import fmean

import numpy as np

from p3net.problem.genotype import Genotype, SearchSpace
from p3net.v005.common import CELL_EDGES

_LOG = logging.getLogger(__name__)

Pair = tuple[int, int]

#: D-G7 / R2-D12: q grid; selection only on SELECTION_GRID (R2-D2: q* not in {0, 100}).
Q_GRID: tuple[int, ...] = (0, 5, 10, 20, 30, 50, 75, 100)
SELECTION_GRID: tuple[int, ...] = (5, 10, 20, 30, 50, 75)
#: R2-D21: minimum number of edges for q > 0 (our constant, no literature source).
MIN_EDGES = 3
#: I-D31 step 3 (R11-A): tolerance on q / step in the rounding of c up to the step
CEIL_TOLERANCE = 1e-12
#: W-G11, W-G12 (G1-V7, R2-D20): the per-run graph stream is seed + 10**6.
ARM_STREAM_OFFSET = 10**6
#: G2-D12 D1 (author's decision 2026-11-26): NB201 seeds of the noise measurement (777 vs 888).
NB201_NOISE_SEEDS: tuple[int, int] = (777, 888)
#: D-G4b (corrected, author's decision 2026-11-28): FCNet noise of half A (seeds 0, 1) vs half B (seeds 2, 3),
#: as N in G1-V6 (v); one element per half (like NB201 777 vs 888); source order below
# I1-12 (accepted, g4/v006-g4-answers.md round 11): `seeds` = one tuple per half, ((0, 1), (2, 3))
FCNET_NOISE_SEEDS: tuple[tuple[int, int], tuple[int, int]] = ((0, 1), (2, 3))
FCNET_INSTANCES: tuple[str, ...] = ("FCNet/protein", "FCNet/slice", "FCNet/naval", "FCNet/parkinsons")
#: G1-10 / D-G10: the NB201 target and its two sources (calibration plan, D-G4d)
NB201_TARGET = "NB201/cifar10-valid"
NB201_SOURCES: tuple[str, str] = ("NB201/cifar100", "NB201/ImageNet16-120")
#: D-G4d (author's decision 2026-11-28; Q1-45): NHB-II and II-Plus take c_A, calibrated on NB201 cifar100
NHB_C_FROM: tuple[str, str] = ("NB201", "cifar100")
#: I-D21 (Q3-35): marker of a base directory frozen at the G6b hash; writes into it are refused
FROZEN_MARKER = "G6B_FROZEN.json"
_SQRT2 = math.sqrt(2.0)


# ---------------------------------------------------------------------------
# DomainGraph (D-G1)
# ---------------------------------------------------------------------------

def _check_pairs(pairs: frozenset) -> None:
    for p in pairs:
        if len(p) != 2 or not (0 <= p[0] < p[1]):
            raise ValueError(f"a pair must be (i, j) with 0 <= i < j, got {p!r}")


@dataclass(frozen=True)
class DomainGraph:
    """D-G1: the transferred graph; only edges, the rest of the pairs is "unknown" (W-G2, W-G18)."""

    edges_f1: frozenset[Pair]
    edges_f2: frozenset[Pair]
    definition_edges: frozenset[Pair] = frozenset()

    def __post_init__(self) -> None:
        for name in ("edges_f1", "edges_f2", "definition_edges"):
            value = frozenset(getattr(self, name))
            _check_pairs(value)
            object.__setattr__(self, name, value)

    def edges(self, objective: int) -> frozenset[Pair]:
        """D-G1, W-G18: base edges of objective 0 (f1) / 1 (f2) plus the definition edges."""
        if objective == 0:
            return self.edges_f1 | self.definition_edges
        if objective == 1:
            return self.edges_f2 | self.definition_edges
        raise ValueError(f"objective must be 0 or 1, got {objective!r}")

    def is_empty(self) -> bool:
        """W-G4: no base edge and no definition edge for either objective."""
        return not (self.edges_f1 or self.edges_f2 or self.definition_edges)


EMPTY_GRAPH = DomainGraph(edges_f1=frozenset(), edges_f2=frozenset())


def all_pairs(n_vars: int) -> list[Pair]:
    """Every pair (i, j), i < j, in lexicographic order."""
    return [(i, j) for i in range(n_vars) for j in range(i + 1, n_vars)]


# ---------------------------------------------------------------------------
# Pair strength D, filter B, noise N (D-G3, D-G4)
# ---------------------------------------------------------------------------

def _sign(x: float) -> int:
    return (x > 0) - (x < 0)


def filter_b_counts(delta: float, c: float, sigma: float) -> bool:
    """W-G5, W-G6 (D-G4, U-4): a change of order counts only when |Delta| > c * 2 sigma; sigma = 0 gives
    |Delta| > 0 (no filter)."""
    return abs(delta) > c * 2.0 * sigma


_NONE = "none"


def _is_cell_space(space: SearchSpace) -> bool:
    """§13.17 (Q1-67 (i)): as `p3net.v005.common._is_cell_space` -- n >= 6 and each of the first 6 domains
    contains 'none'."""
    return space.n >= len(CELL_EDGES) and all(_NONE in space.domains[i].values for i in range(len(CELL_EDGES)))


def cell_valid(space: SearchSpace, g: Genotype) -> bool:
    """G0-6 on the encoding of the space (§13.17, R8-E): the NB201 rule of `p3net.v005.common.is_valid`
    (an input-output path through edges whose operation is not 'none'; edge i joins `CELL_EDGES[i]`,
    Q1-67 (ii)) applied to the values `g.values[i]`, not to indices. Spaces without a cell: no constraint."""
    if not _is_cell_space(space):
        return True
    adjacency: dict[int, list[int]] = {n: [] for n in range(4)}
    for i, (src, dst) in enumerate(CELL_EDGES):
        if g.values[i] != _NONE:
            adjacency[src].append(dst)
    seen, frontier = {0}, [0]
    while frontier:
        for nxt in adjacency[frontier.pop()]:
            if nxt not in seen:
                seen.add(nxt)
                frontier.append(nxt)
    return 3 in seen


def _with(space: SearchSpace, ctx: Genotype, a: int, b: int, ua: int, ub: int) -> Genotype:
    """§13.17: the context with the values of index ua of variable a and ub of variable b."""
    return ctx.with_values(indices=[a, b], new_values=[space.domains[a].values[ua], space.domains[b].values[ub]])


class _PairCells:
    """Cells of the pair (i, j) on a list of contexts (D-G3): per context, validity (G0-6) and value of f of every
    (value of i, value of j). f is called lazily, once per context and cell, never on an invalid cell; both
    directions share the cells."""

    def __init__(self, f: Callable[[Genotype], float], space: SearchSpace, i: int, j: int,
                 contexts: Sequence[Genotype]) -> None:
        self._f, self._space, self._i, self._j = f, space, i, j
        self._contexts = contexts
        self._ki, self._kj = len(space.domains[i].values), len(space.domains[j].values)
        # index of a cell: ui * kj + uj; None = value not computed yet
        self._valid = [[cell_valid(space, self._genotype(ctx, x)) for x in range(self._ki * self._kj)]
                       for ctx in contexts]
        self._values: list[list] = [[None] * (self._ki * self._kj) for _ in contexts]

    def _genotype(self, ctx: Genotype, x: int) -> Genotype:
        return _with(self._space, ctx, self._i, self._j, *divmod(x, self._kj))

    def cases(self, *, reverse: bool) -> Iterator[Iterator[tuple[float, float]]]:
        """Direction a <- b = i <- j (reverse=True: j <- i): for every value pair (u, w) of a the stream of the valid
        cases (d1, d2) = (f_{u,b} - f_{w,b}, f_{u,b'} - f_{w,b'}) over the contexts and value pairs (b, b') of b."""
        ka, kb = (self._kj, self._ki) if reverse else (self._ki, self._kj)
        step_a, step_b = (1, self._kj) if reverse else (self._kj, 1)
        for u, w in combinations(range(ka), 2):
            yield self._value_pair_cases([(u * step_a + b * step_b, w * step_a + b * step_b,
                                           u * step_a + b2 * step_b, w * step_a + b2 * step_b)
                                          for b, b2 in combinations(range(kb), 2)])

    def _value_pair_cases(self, quads: Sequence[tuple[int, int, int, int]]) -> Iterator[tuple[float, float]]:
        f = self._f
        for ctx, valid, values in zip(self._contexts, self._valid, self._values):
            for quad in quads:
                x0, x1, x2, x3 = quad
                if not (valid[x0] and valid[x1] and valid[x2] and valid[x3]):
                    continue
                for x in quad:
                    if values[x] is None:
                        values[x] = f(self._genotype(ctx, x))
                yield values[x0] - values[x1], values[x2] - values[x3]


def _directed_strength(cells: _PairCells, reverse: bool, c, sigma) -> float:
    """D(a <- b): mean over value pairs (u, w) of a of the share of cases (b, b', context) with a change
    of the order of u vs w; cases with an invalid cell are skipped (G0-6)."""
    per_pair = []
    for cases in cells.cases(reverse=reverse):
        changes = total = 0
        for d1, d2 in cases:
            total += 1
            if _sign(d1) != _sign(d2) and (c is None or filter_b_counts(d1 - d2, c, sigma)):
                changes += 1
        if total:
            per_pair.append(changes / total)
    return fmean(per_pair) if per_pair else 0.0


def pair_strength(f: Callable[[Genotype], float], space: SearchSpace, i: int, j: int,
                  contexts: Sequence[Genotype], *, c: float | None = None, sigma: float = 0.0) -> float:
    """D-G3 (G1-V6 (i)-(iii)): D_rank of the pair (i, j), max of both directions. c=None: exact sign;
    c, sigma: filter B (D-G4, W-G5, W-G6). Measurement of the base only (W-G8)."""
    cells = _PairCells(f, space, i, j, contexts)
    return max(_directed_strength(cells, False, c, sigma), _directed_strength(cells, True, c, sigma))


def _directed_noise(fa, fb, space: SearchSpace, a: int, b: int, contexts) -> float:
    ka, kb = len(space.domains[a].values), len(space.domains[b].values)
    per_pair = []
    for u, w in combinations(range(ka), 2):
        changes = total = 0
        for ctx in contexts:
            for bv in range(kb):
                gu, gw = _with(space, ctx, a, b, u, bv), _with(space, ctx, a, b, w, bv)
                if not (cell_valid(space, gu) and cell_valid(space, gw)):
                    continue
                total += 1
                if _sign(fa(gu) - fa(gw)) != _sign(fb(gu) - fb(gw)):
                    changes += 1
        if total:
            per_pair.append(changes / total)
    return fmean(per_pair) if per_pair else 0.0


def noise_level(f_seed_a, f_seed_b, space: SearchSpace, i: int, j: int, contexts) -> float:
    """N (D-G3; Q1-05): the D_rank formula with the seed (a vs b, same configuration) in place of the
    change of the other variable; max of both directions. Reported only, enters no arm decision (W-G9)."""
    return max(_directed_noise(f_seed_a, f_seed_b, space, i, j, contexts),
               _directed_noise(f_seed_a, f_seed_b, space, j, i, contexts))


def pair_contexts(space: SearchSpace, i: int, j: int) -> list[Genotype]:
    """W-D26 (I-D32, R11-B; Q1-72): every setting of the other variables, variables i and j at the first value of
    their domain; lexicographic by the position of the value in the domain (last variable fastest), no repeats."""
    values = [d.values[:1] if k in (i, j) else d.values for k, d in enumerate(space.domains)]
    return [Genotype(values=v) for v in product(*values)]


def contexts_by_pair(space: SearchSpace, contexts) -> dict[Pair, list[Genotype]]:
    """W-D25, W-D27 (I-D31, I-D33; Q1-71, I1-18 (b)): `contexts` as a map {(i, j): list} in the order of
    `all_pairs(space.n)`. A list gives the same list for every pair; a map with a missing or a foreign pair, or with an
    empty list for any pair -> ValueError."""
    pairs = all_pairs(space.n)
    if not isinstance(contexts, Mapping):
        shared = list(contexts)
        return {p: shared for p in pairs}
    if set(contexts) != set(pairs):
        missing = [p for p in pairs if p not in contexts]
        foreign = [p for p in contexts if p not in set(pairs)]
        raise ValueError(f"contexts per pair (I-D33): missing pairs {missing}, foreign pairs {foreign}")
    by_pair = {p: list(contexts[p]) for p in pairs}
    empty = [p for p, ctx in by_pair.items() if not ctx]
    if empty:
        raise ValueError(f"contexts per pair: empty list for pairs {empty} (I1-18 (b))")
    return by_pair


def sigma_estimate(f_rep1: Callable[[Genotype], float], f_rep2: Callable[[Genotype], float],
                   configs: Sequence[Genotype]) -> float:
    """W-D3 (I-D3, D-G4c; §13.8 Q1-44): sigma = sqrt(1/2 * mean over `configs` of (f_rep1 - f_rep2)^2), one
    value per (source, objective). Replica: NB201 seed, FCNet half (mean of 2 seeds), NHB slice seed."""
    configs = list(configs)
    if not configs:
        raise ValueError("sigma_estimate needs at least one configuration")
    return math.sqrt(0.5 * fmean((f_rep1(g) - f_rep2(g)) ** 2 for g in configs))


def _noise_function(f_rep1, f_rep2) -> Callable[[Genotype], float]:
    """I-D4: e(x) = (f_rep1(x) - f_rep2(x)) / sqrt(2) (variance sigma^2 per point under independent noise)."""
    return lambda g: (f_rep1(g) - f_rep2(g)) / _SQRT2


def noise_strength(f_rep1: Callable[[Genotype], float], f_rep2: Callable[[Genotype], float], space: SearchSpace,
                   i: int, j: int, contexts: Sequence[Genotype], *, c: float | None = None, sigma: float) -> float:
    """W-D4 (I-D4, D-G4c, R5-C; §13.8 Q1-44 (ii)): `pair_strength(e, ...)` of the noise function e on the same
    structure of cases as D (pairs (u, w) x pairs (b, b'), C(kb, 2) cases, contexts, filter c * 2 sigma)."""
    return pair_strength(_noise_function(f_rep1, f_rep2), space, i, j, contexts, c=c, sigma=sigma)


def calibrate_c_quantile(f_rep1: Callable[[Genotype], float], f_rep2: Callable[[Genotype], float],
                         space: SearchSpace, contexts: Sequence[Genotype] | Mapping[Pair, Sequence[Genotype]], *,
                         sigma: float, quantile: float = 0.99, step: float = 0.25) -> float:
    """W-D25 (I-D31; R11-A, R11-G; D-G4c): c from the pure noise e = (f_rep1 - f_rep2) / sqrt(2).

    `contexts` = list or map {(i, j): list} as in I-D33 (missing / foreign pair, empty list of a pair -> ValueError
    before any query, Q1-71, I1-18 (b)). Cases: the cases of D (`_PairCells.cases`: all pairs together, both directions, cases with an invalid
    cell skipped) with a change of sign; x = |Delta e| / (2 sigma), Delta e as in D-G4. sigma = 0 or no case -> 0.0;
    otherwise q = `numpy.quantile(x, quantile, method="linear")`, c = ceil(q / step - 1e-12) * step. No upper limit,
    always a number. Defaults = `measure_base.C_QUANTILE`, `measure_base.C_STEP` (R11-A)."""
    by_pair = contexts_by_pair(space, contexts)
    if sigma == 0:
        return 0.0
    e = _noise_function(f_rep1, f_rep2)
    x = array("d")
    for (i, j), pair_ctx in by_pair.items():
        cells = _PairCells(e, space, i, j, pair_ctx)
        for reverse in (False, True):
            for cases in cells.cases(reverse=reverse):
                x.extend(abs(d1 - d2) / (2.0 * sigma) for d1, d2 in cases if _sign(d1) != _sign(d2))
    if not x:
        return 0.0
    q = float(np.quantile(np.frombuffer(x, dtype=float), quantile, method="linear"))
    return float(math.ceil(q / step - CEIL_TOLERANCE) * step)


def calibration_plan() -> list[dict]:
    """W-D5, W-G7 (I-D5, D-G4b, D-G4d, D-G4e; §13.8 Q1-45): 22 entries.

    - NB201 (D-G4d, G2-D12 D1): c_A on the noise of cifar100 filters D of cifar100, c_B on ImageNet16-120
      filters D of ImageNet16-120; validation on the other source (seeds 777 / 888). 2 entries.
    - NB201 selection folds (T, S) (D-G4e): one source is left, so c from S, `"from_selection_source": True`,
      `"c_from": ("NB201", <dataset of S>)`. 2 entries.
    - FCNet per T (D-G4b, main runs): noise of half A (0, 1) vs half B (2, 3); calibration on the 1st source,
      validation on the 2nd (order protein, slice, naval, parkinsons without T). 4 entries.
    - FCNet per (T, S) (D-G4e, selection runs): calibration and validation on the sources without S and T,
      same order. 12 entries.
    - NHB-II, II-Plus (D-G4d): c_A, `"c_from": ("NB201", "cifar100")`. 2 entries.
    JAHS: N = 0, no entry (Q1-41 (a))."""
    a, b = NB201_SOURCES
    plan: list[dict] = [{"target": NB201_TARGET, "calibrate_on": a, "validate_on": b, "seeds": NB201_NOISE_SEEDS},
                        {"target": NB201_TARGET, "calibrate_on": b, "validate_on": a, "seeds": NB201_NOISE_SEEDS}]
    for s in NB201_SOURCES:
        plan.append({"target": NB201_TARGET, "fold": (NB201_TARGET, s), "c_from": ("NB201", s.split("/", 1)[1]),
                     "from_selection_source": True})
    for t in FCNET_INSTANCES:
        sources = [x for x in FCNET_INSTANCES if x != t]
        plan.append({"target": t, "calibrate_on": sources[0], "validate_on": sources[1],
                     "seeds": FCNET_NOISE_SEEDS})
    for t in FCNET_INSTANCES:
        for s in FCNET_INSTANCES:
            if s == t:
                continue
            rest = [x for x in FCNET_INSTANCES if x not in (t, s)]
            plan.append({"target": t, "fold": (t, s), "calibrate_on": rest[0], "validate_on": rest[1],
                         "seeds": FCNET_NOISE_SEEDS})
    for t in ("NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10"):
        plan.append({"target": t, "c_from": NHB_C_FROM})
    return plan


def reference_graph(strengths_by_replica: Mapping[object, Mapping[int, Mapping[Pair, float]]], q: int, *,
                    graph_replica) -> DomainGraph:
    """W-D6 (I-D6, D-G15a; §13.8 Q1-46): the reference of the D-G15 validation = `top_k_edges(strength, q)` per
    objective from the replica disjoint with the studied graph (NB201: graph 777, reference 888; FCNet: graph
    A, reference B). `graph_replica` outside the map, or no other replica -> ValueError (never the same
    replica)."""
    if graph_replica not in strengths_by_replica:
        raise ValueError(f"graph replica {graph_replica!r} is not in the map of replicas")
    others = [r for r in strengths_by_replica if r != graph_replica]
    if len(others) != 1:
        raise ValueError(f"expected exactly one replica disjoint with {graph_replica!r}, got {others!r}")
    ref = strengths_by_replica[others[0]]
    return DomainGraph(edges_f1=top_k_edges(ref[0], q), edges_f2=top_k_edges(ref[1], q))


# ---------------------------------------------------------------------------
# Base graph file (I-B4)
# ---------------------------------------------------------------------------

def graph_hash(g: DomainGraph | None) -> str:
    """I-S10 (§8): SHA-256 of the canonical form of the graph; None = EMPTY_GRAPH."""
    g = EMPTY_GRAPH if g is None else g
    canon = {"f1": sorted(map(list, g.edges_f1)), "f2": sorted(map(list, g.edges_f2)),
             "definition": sorted(map(list, g.definition_edges))}
    return hashlib.sha256(json.dumps(canon, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _check_sources(target: str, sources: Sequence[str]) -> None:
    from p3net.v006.analysis import SOURCE_ONLY_GUARD  # local import: analysis imports this module

    for s in sources:
        SOURCE_ONLY_GUARD(s, target)


def _check_not_frozen(path) -> None:
    """W-D18 (I-D21, Q3-35): a base directory with the G6b marker is read-only."""
    if (Path(path).parent / FROZEN_MARKER).exists():
        raise ValueError(f"base directory {Path(path).parent} is frozen at the G6b hash ({FROZEN_MARKER})")


def save_base_graph(g: DomainGraph, path, *, target: str, sources: Sequence[str]) -> dict:
    """I-B4 (D-G2, G1-T6): one JSON file with the manifest (`target`, `sources`, `graph_hash`) and the
    edges; a source equal to the target or excluded everywhere -> ValueError; a directory frozen at G6b
    (I-D21) -> ValueError. Returns the manifest."""
    _check_sources(target, sources)
    _check_not_frozen(path)
    manifest = {"target": target, "sources": list(sources), "graph_hash": graph_hash(g)}
    data = {**manifest, "edges_f1": sorted(map(list, g.edges_f1)), "edges_f2": sorted(map(list, g.edges_f2)),
            "definition_edges": sorted(map(list, g.definition_edges))}
    Path(path).write_text(json.dumps(data, indent=1), encoding="utf-8")
    return manifest


def load_base_graph(path, *, target: str) -> DomainGraph:
    """I-B4: the graph of a base file; ValueError for another target, a hash that does not match the
    edges, or a source equal to the target / excluded everywhere."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("target") != target:
        raise ValueError(f"base graph built for {data.get('target')!r}, not for {target!r} (D-G2)")
    _check_sources(target, data.get("sources", []))
    g = DomainGraph(edges_f1=frozenset(map(tuple, data["edges_f1"])),
                    edges_f2=frozenset(map(tuple, data["edges_f2"])),
                    definition_edges=frozenset(map(tuple, data.get("definition_edges", []))))
    if graph_hash(g) != data.get("graph_hash"):
        raise ValueError("base graph file: edges do not match graph_hash")
    return g


# ---------------------------------------------------------------------------
# Base strengths file (I-B6, §11.6)
# ---------------------------------------------------------------------------

_OBJ_KEYS = (("f1", 0), ("f2", 1))


def _strengths_json(base_strengths: Mapping[int, Mapping[Pair, float]]) -> dict:
    return {name: [[i, j, float(d)] for (i, j), d in sorted((_norm(p), d) for p, d in base_strengths[c].items())]
            for name, c in _OBJ_KEYS}


def _strengths_hash(strengths: dict, q_star, q_r_star) -> str:
    """§11.6: SHA-256 of the canonical JSON of {"strengths", "q_star", "q_r_star"}."""
    obj = {"strengths": strengths, "q_star": q_star, "q_r_star": q_r_star}
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _check_fold(fold, target: str, sources: Sequence[str]) -> tuple[str, str]:
    """W-D8 (I-D8, Q1-48): fold = (T, S) of a selection run on S; the file target is S and T is no source."""
    t, s = tuple(fold)
    if s != target:
        raise ValueError(f"fold {(t, s)!r}: the run instance S must be the file target {target!r} (Q1-48 (ii))")
    if t in sources:
        raise ValueError(f"fold target {t!r} is among the sources of the base (I-D8)")
    return t, s


def save_base_strengths(base_strengths: Mapping[int, Mapping[Pair, float]], path, *, target: str,
                        sources: Sequence[str], q_star: int | None, q_r_star: int | None,
                        fold: tuple[str, str] | None = None) -> dict:
    """I-B6 (§11.6; D-G2, G1-T6, I2-12): one JSON file {"target", "sources", "strengths_hash", "q_star",
    "q_r_star", "strengths": {"f1": [[i, j, D], ...], "f2": [...]}} sorted by (i, j); a source equal to the
    target or excluded everywhere -> ValueError. I-D8 (W-D8, Q1-48): with `fold = (T, S)` (selection run on
    S, `target = S`) the file also has `"fold": [T, S]` and `"fold_target": T`; T among the sources ->
    ValueError. I-D21 (W-D18): a directory frozen at G6b -> ValueError. Returns the written document."""
    _check_sources(target, sources)
    fold_fields = {}
    if fold is not None:
        t, s = _check_fold(fold, target, sources)
        fold_fields = {"fold": [t, s], "fold_target": t}
    _check_not_frozen(path)
    strengths = _strengths_json(base_strengths)
    data = {"target": target, "sources": list(sources), **fold_fields,
            "strengths_hash": _strengths_hash(strengths, q_star, q_r_star),
            "q_star": q_star, "q_r_star": q_r_star, "strengths": strengths}
    Path(path).write_text(json.dumps(data, indent=1), encoding="utf-8")
    return data


def load_base_strengths(path, *, target: str, fold: tuple[str, str] | None = None) -> dict:
    """I-B6: {"base_strengths": {0: {(i, j): D}, 1: {...}}, "q_star", "q_r_star"} (objective keys 0 / 1,
    I-S2); ValueError for another target, a hash that does not match, or a source equal to the target /
    excluded everywhere. I-D8 (W-D8): a fold file (`fold_target`) needs `fold` equal to the file's (T, S);
    `fold_target` among the sources, a fold file read without `fold`, or `fold` given for a file without
    one -> ValueError."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("target") != target:
        raise ValueError(f"base strengths built for {data.get('target')!r}, not for {target!r} (D-G2)")
    _check_sources(target, data.get("sources", []))
    if "fold_target" in data or "fold" in data:
        if fold is None:
            raise ValueError("per-fold base strengths file read without `fold` (selection run, I-D8)")
        stored = (data.get("fold_target"), target)
        if tuple(fold) != stored or tuple(data.get("fold") or ()) != stored:
            raise ValueError(f"fold {tuple(fold)!r} does not match the file ({stored!r}) (I-D8)")
        _check_fold(fold, target, data.get("sources", []))
    elif fold is not None:
        raise ValueError(f"fold {tuple(fold)!r} given, but the file has no fold (I-D8)")
    strengths, q_star, q_r_star = data["strengths"], data.get("q_star"), data.get("q_r_star")
    if _strengths_hash(strengths, q_star, q_r_star) != data.get("strengths_hash"):
        raise ValueError("base strengths file: content does not match strengths_hash")
    base = {c: {(int(i), int(j)): float(d) for i, j, d in strengths[name]} for name, c in _OBJ_KEYS}
    return {"base_strengths": base, "q_star": q_star, "q_r_star": q_r_star}


# ---------------------------------------------------------------------------
# Ranking, sources, q (D-G5-D-G9)
# ---------------------------------------------------------------------------

def k_edges(q: int, p_plus: int) -> int:
    """R2-D21 (integer arithmetic, A3 step 1): k = 0 for q = 0, k = max(ceil(q * |P+| / 100),
    min(3, |P+|)) for q > 0."""
    if q == 0:
        return 0
    return max((q * p_plus + 99) // 100, min(MIN_EDGES, p_plus))


def _norm(p) -> Pair:
    i, j = p
    return (min(i, j), max(i, j))


def top_k_edges(strength: Mapping[Pair, float], q: int) -> frozenset[Pair]:
    """D-G5 (G1-V6 (iv), R2-D12, R2-D21): ranking of the pairs with D > 0 only (P+); k = k_edges(q, |P+|);
    a tie at the threshold takes every pair with D >= D_threshold."""
    positive = {_norm(p): float(d) for p, d in strength.items() if d > 0}
    k = k_edges(q, len(positive))
    if k == 0:
        return frozenset()
    ranked = sorted(positive.values(), reverse=True)
    threshold = ranked[k - 1]
    return frozenset(p for p, d in positive.items() if d >= threshold)


def combine_sources(strengths: Sequence[Mapping[Pair, float]]) -> dict[Pair, float]:
    """D-G6 (G1-O7 (d)): strength of a pair in KG = mean D over the sources. All sources must give the
    same pairs (one space)."""
    if not strengths:
        raise ValueError("combine_sources needs at least one source")
    keys = {_norm(p) for p in strengths[0]}
    for s in strengths[1:]:
        if {_norm(p) for p in s} != keys:
            raise ValueError("sources give different sets of pairs")
    norm = [{_norm(p): float(d) for p, d in s.items()} for s in strengths]
    return {p: fmean(s[p] for s in norm) for p in sorted(keys)}


def select_q(score: Callable[[int], float], grid: Sequence[int] = SELECTION_GRID) -> int:
    """W-G10 (D-G7, R2-D2): q with the minimal score (measure D-G12, smaller = better); a tie gives the
    smaller q."""
    best_q, best = None, None
    for q in sorted(grid):
        s = score(q)
        if best is None or s < best:
            best_q, best = q, s
    if best_q is None:
        raise ValueError("empty q grid")
    return best_q


def transfer_q(q_sel: int, p_plus: Mapping[tuple[str, int], int],
               grid: Sequence[int] = SELECTION_GRID) -> int | None:
    """D-G9 (A3, G1-O11): q_transfer = max(Plateau), Plateau = {q in grid : for every source S the pair
    (k_{S,f1}(q), k_{S,f2}(q)) equals the pair at q_sel}; |P+| = 0 everywhere -> None ("no graph").
    Reads only the counts |P+| per (source, objective)."""
    if all(v == 0 for v in p_plus.values()):
        _LOG.warning("transfer_q: |P+| = 0 for every source and objective -> no graph (A3 step 2)")
        return None
    sources = sorted({s for s, _ in p_plus})

    def signature(q: int) -> tuple:
        return tuple((k_edges(q, p_plus.get((s, 0), 0)), k_edges(q, p_plus.get((s, 1), 0)))
                     for s in sources)

    ref = signature(q_sel)
    return max(q for q in grid if signature(q) == ref)


# ---------------------------------------------------------------------------
# Arm graphs (R2-D12, R2-D20, G1-V7)
# ---------------------------------------------------------------------------

def arm_rng(seed: int) -> random.Random:
    """W-G11, W-G12: the per-run graph stream, seed + 10**6."""
    return random.Random(seed + ARM_STREAM_OFFSET)


def sample_graph(pairs: Sequence[Pair], k_f1: int, k_f2: int, rng,
                 definition_edges: frozenset[Pair] = frozenset()) -> DomainGraph:
    """R2-D12: k_f1 edges, then k_f2 edges, drawn uniformly from `pairs` (sorted) with one stream."""
    candidates = sorted(_norm(p) for p in pairs)
    e1 = frozenset(rng.sample(candidates, k_f1))
    e2 = frozenset(rng.sample(candidates, k_f2))
    return DomainGraph(edges_f1=e1, edges_f2=e2, definition_edges=definition_edges)


def random_graph(n_vars: int, k_f1: int, k_f2: int, rng) -> DomainGraph:
    """W-G12 (R2-D12, I-S3): random graph with k_f1 / k_f2 edges drawn uniformly from every pair."""
    return sample_graph(all_pairs(n_vars), k_f1, k_f2, rng)


def _swap_count(frac: Fraction, n_edges: int, n_non_edges: int) -> int:
    """R2-D12: s = min(round_half_up(f * |E|), |E|, |non-E|), at least 1 when |E|, |non-E| >= 1."""
    a, b = frac.numerator, frac.denominator
    s = min((2 * a * n_edges + b) // (2 * b), n_edges, n_non_edges)
    if n_edges >= 1 and n_non_edges >= 1:
        s = max(s, 1)
    return s


def perturbed_graph(g: DomainGraph, swap_fraction: float, n_vars: int, rng) -> DomainGraph:
    """W-G11 (R2-D12, G1-V7): per objective (f1, then f2) s pairs drawn from E and s from the unknown
    pairs, states swapped; density constant. Definition edges are neither swapped nor drawn (R3-N6)."""
    frac = Fraction(str(swap_fraction))
    pairs = all_pairs(n_vars)
    out = []
    for edges in (g.edges_f1, g.edges_f2):
        if not edges:
            _LOG.info("perturbed_graph: E is empty for an objective -> perturbed graph of it is empty")
        non_edges = [p for p in pairs if p not in edges and p not in g.definition_edges]
        s = _swap_count(frac, len(edges), len(non_edges))
        removed = set(rng.sample(sorted(edges), s))
        added = set(rng.sample(non_edges, s))
        out.append(frozenset((set(edges) - removed) | added))
    return DomainGraph(edges_f1=out[0], edges_f2=out[1], definition_edges=g.definition_edges)
