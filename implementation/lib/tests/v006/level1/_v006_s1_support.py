"""Pomocnicze funkcje testów poziomu 1 v006, sesja 1 (karta grafu, W-G1–W-G22).

Napisane przez niezależnego autora testów wyłącznie z karty
`notes/plans/v006/v006-sources/elympus-domain-graph.md`, rejestrów G1/G2 i interfejsu
`notes/plans/v006/g3/v006-interfaces.md` — bez wglądu w implementację `p3net.v006`.

Zawiera:
- referencje „z definicji” (D_rank z D-G3/D-G4, k z R2-D21, liczba zamian z R2-D12) — liczone
  wprost ze wzorów karty, nie z kodu metody;
- problemy o znanej odpowiedzi (pułapki k-arne z `p3net.problem.synthetic_kary`, funkcje liniowe);
- stałe zależne od otwartych pytań (QUESTIONS_1.md) — zmiana odpowiedzi = zmiana w jednym miejscu.

Nazwa modułu jest unikalna, bo katalog testów nie jest pakietem (brak `__init__.py`, żeby nie
kolidować z pakietem `level1` z `tests/v005/level1`).
"""

from __future__ import annotations

import math
import random
from fractions import Fraction
from itertools import combinations
from statistics import mean
from typing import Any, Callable, Iterable, Mapping, Sequence

from p3net.harness.runner import Runner
from p3net.problem.genotype import CategoricalDomain, Genotype, SearchSpace
from p3net.problem.synthetic_kary import (
    build_k_ary_trap_space,
    k_ary_trap_fitness,
    true_dependency_graph,
)

Pair = tuple[int, int]

# ---------------------------------------------------------------------------
# Stałe zależne od pytań (QUESTIONS_1.md)
# ---------------------------------------------------------------------------

#: Q1-01 (odpowiedź, interfejs §10 I-S1): nazwy przestrzeni = `p3net.v006.arms.SPACES`; instancja = (przestrzeń,
#: zbiór), `arm_config(..., dataset=...)`; `dataset` = sam zbiór, nazwa instancji = space_name + "/" + dataset
#: (odpowiedź Q1-23 (a), Q1-12, I-S7).
NB201_SPACE_NAME = "NB201"
NB201_DATASET = "cifar10-valid"
IIPLUS_SPACE_NAME = "NAS-HPO-Bench-II-Plus"
IIPLUS_DATASET = "cifar10"
SPACES = ("NB201", "JAHS-Bench-201", "FCNet", "NAS-HPO-Bench-II", "NAS-HPO-Bench-II-Plus")
#: liczba współrzędnych genotypu NB201 (6 krawędzi komórki) — używana do kluczy par w bazie.
NB201_N_VARS = 6

#: Q1-10 (odpowiedź, I-S5): słownik werdyktów `interpretation_sentence`.
H1_KG_FASTER = "kg_better"
H1_NOT_REJECTED = "not_rejected"
H1_V0_FASTER = "v0_better"
H2_KG_FASTER = "kg_better"
H2_NOT_REJECTED = "not_rejected"
H2_RANDOM_FASTER = "random_better"
EX4_POWER_OK = "power_ok"
EX4_POWER_LOW = "power_low"


def base_strengths(strength_f1: Mapping[Pair, float],
                   strength_f2: Mapping[Pair, float] | None = None) -> dict[int, dict[Pair, float]]:
    """Q1-02 (odpowiedź, I-S2): jedna mapa sił na cel, klucze 0 = f1, 1 = f2. Bez `strength_f2` —
    te same siły dla obu celów."""
    return {0: dict(strength_f1), 1: dict(strength_f1 if strength_f2 is None else strength_f2)}


# ---------------------------------------------------------------------------
# Referencje z definicji karty
# ---------------------------------------------------------------------------

def sign(x: float) -> int:
    return (x > 0) - (x < 0)


def d_rank_reference(f: Callable[[Genotype], float], space: SearchSpace, i: int, j: int,
                     contexts: Sequence[Genotype], *, c: float | None = None,
                     sigma: float = 0.0) -> float:
    """D-G3 / U-4 wprost z definicji (bez komórek niepoprawnych — przestrzenie testowe ich nie mają).

    Kierunek a←b: dla każdej pary wartości (u, w) zmiennej a odsetek przypadków (para wartości
    (b, b′) zmiennej b, kontekst), w których sign(f(u,b) − f(w,b)) ≠ sign(f(u,b′) − f(w,b′));
    przy filtrze B (D-G4) zmiana liczy się tylko przy |Δ| > c·2σ,
    Δ = [f(u,b) − f(w,b)] − [f(u,b′) − f(w,b′)]. Średnia po parach (u, w); D = max obu kierunków.
    """

    def directed(a: int, b: int) -> float:
        dom_a = space.domains[a].values
        dom_b = space.domains[b].values
        per_pair = []
        for u, w in combinations(dom_a, 2):
            changes = 0
            total = 0
            for ctx in contexts:
                def g(va, vb):
                    return ctx.with_values(indices=[a, b], new_values=[va, vb])
                for bv, bv2 in combinations(dom_b, 2):
                    d1 = f(g(u, bv)) - f(g(w, bv))
                    d2 = f(g(u, bv2)) - f(g(w, bv2))
                    total += 1
                    if sign(d1) != sign(d2):
                        delta = d1 - d2
                        if c is None or abs(delta) > c * 2.0 * sigma:
                            changes += 1
            per_pair.append(changes / total)
        return mean(per_pair)

    return max(directed(i, j), directed(j, i))


def k_reference(q: int, p_plus: int) -> int:
    """R2-D21 (arytmetyka całkowita, A3 krok 1): k = 0 dla q = 0,
    k = max(⌈q·|P⁺|/100⌉, min(3, |P⁺|)) dla q > 0."""
    if q == 0:
        return 0
    return max((q * p_plus + 99) // 100, min(3, p_plus))


def swaps_reference(frac: Fraction, n_edges: int, n_non_edges: int) -> int:
    """R2-D12: s_zam = min(round_half_up(f·|E|), |E|, |nie-E|); przy |E| ≥ 1 i |nie-E| ≥ 1
    co najmniej 1; dla f = a/b round_half_up(f·|E|) = (2·a·|E| + b) // (2·b)."""
    a, b = frac.numerator, frac.denominator
    s = min((2 * a * n_edges + b) // (2 * b), n_edges, n_non_edges)
    if n_edges >= 1 and n_non_edges >= 1:
        s = max(s, 1)
    return s


def transfer_q_reference(q_sel: int, p_plus: Mapping[tuple[str, int], int],
                         grid: Sequence[int] = (5, 10, 20, 30, 50, 75)) -> int | None:
    """A3 (rejestr G1) krok po kroku: k_{S,c}(q) = max(⌊(q·P + 99)/100⌋, min(3, P)); P = 0 wszędzie → None
    („brak grafu”); Plateau = {q ∈ Q : dla każdego S para (k_{S,f1}(q), k_{S,f2}(q)) = para dla q_sel};
    wynik = max(Plateau)."""
    if all(v == 0 for v in p_plus.values()):
        return None
    sources = sorted({s for s, _ in p_plus})

    def signature(q):
        return tuple((k_reference(q, p_plus.get((s, 0), 0)), k_reference(q, p_plus.get((s, 1), 0)))
                     for s in sources)

    ref = signature(q_sel)
    return max(q for q in grid if signature(q) == ref)


def all_pairs(n_vars: int) -> list[Pair]:
    return [(i, j) for i in range(n_vars) for j in range(i + 1, n_vars)]


def true_graph_pairs(n_blocks: int, block_size: int) -> frozenset[Pair]:
    vig = true_dependency_graph(n_blocks, block_size)
    return frozenset((min(a, b), max(a, b)) for a, nb in vig.items() for b in nb if a != b)


def normalize_vig(v: Any) -> frozenset[Pair]:
    """Sprowadza VIG do zbioru par (i < j). Przyjmuje dict[int, set[int]] (jak `ELyMPuS.vig`)
    albo iterowalny zbiór par."""
    if isinstance(v, Mapping):
        return frozenset((min(a, b), max(a, b)) for a, nb in v.items() for b in nb if a != b)
    return frozenset((min(a, b), max(a, b)) for a, b in v)


# ---------------------------------------------------------------------------
# Problemy o znanej odpowiedzi
# ---------------------------------------------------------------------------

class CountingObjective:
    """Funkcja celu (f1, f2) z licznikiem wywołań."""

    def __init__(self, f: Callable[[Genotype], tuple[float, float]]):
        self._f = f
        self.calls = 0

    def __call__(self, g: Genotype) -> tuple[float, float]:
        self.calls += 1
        return self._f(g)


def trap_problem(n_blocks: int = 2, block_size: int = 3, alphabet_size: int = 5):
    """Pułapka k-arna: f1 = pułapka z celem 0, f2 = pułapka z celem 1 na tych samych blokach.
    Prawdziwy VIG obu celów = pary w obrębie bloku (`true_dependency_graph`)."""
    space = build_k_ary_trap_space(n_blocks=n_blocks, block_size=block_size,
                                   alphabet_size=alphabet_size)

    def f(g: Genotype) -> tuple[float, float]:
        return (float(k_ary_trap_fitness(g, block_size=block_size, target=0)),
                float(k_ary_trap_fitness(g, block_size=block_size, target=1)))

    return space, f, true_graph_pairs(n_blocks, block_size)


def linear_conflict_problem(n_vars: int = 12, alphabet_size: int = 4):
    """f1 = Σx, f2 = −Σx: każdy ruch jednej zmiennej poprawia jeden cel i pogarsza drugi, więc
    FIHC na dominacji nigdy się nie rusza; brak zależności niemonotonicznych (VIG zawsze pusty,
    RecursiveLL nigdy nie odkrywa krawędzi)."""
    space = SearchSpace(domains=tuple(CategoricalDomain(values=tuple(range(alphabet_size)))
                                      for _ in range(n_vars)))

    def f(g: Genotype) -> tuple[float, float]:
        s = float(sum(g.values))
        return (s, -s)

    return space, f


def run(method, objective, budget: int):
    return Runner(objective, budget).run(method)


def history_key(state) -> list[tuple[tuple, tuple]]:
    return [(tuple(o.genotype.values), tuple(o.objectives)) for o in state.history]


class Recorder:
    """Obserwator `observer(event, payload)`; zapisuje kopie ładunków w kolejności."""

    def __init__(self, hook: Callable[[str, dict], None] | None = None):
        self.events: list[tuple[str, dict]] = []
        self._hook = hook

    def __call__(self, event: str, payload: dict) -> None:
        self.events.append((event, dict(payload)))
        if self._hook is not None:
            self._hook(event, payload)

    def of(self, name: str) -> list[dict]:
        return [p for e, p in self.events if e == name]


def random_table_function(space: SearchSpace, seed: int) -> Callable[[Genotype], float]:
    """Funkcja „tablicowa” o losowych wartościach (bez remisów z prawdopodobieństwem 1)."""
    rng = random.Random(seed)
    table: dict[tuple, float] = {}

    def f(g: Genotype) -> float:
        key = tuple(g.values)
        if key not in table:
            table[key] = rng.random()
        return table[key]

    # wypełnienie deterministyczne niezależne od kolejności zapytań
    def fill(prefix: tuple, depth: int) -> None:
        if depth == space.n:
            f(Genotype(values=prefix))
            return
        for v in space.domains[depth].values:
            fill(prefix + (v,), depth + 1)

    fill((), 0)
    return f


def iter_keys(obj: Any) -> Iterable[str]:
    """Wszystkie klucze (rekurencyjnie) słowników / list w strukturze wyniku."""
    if isinstance(obj, Mapping):
        for k, v in obj.items():
            yield str(k)
            yield from iter_keys(v)
    elif isinstance(obj, (list, tuple, set, frozenset)):
        for v in obj:
            yield from iter_keys(v)


def looks_like_p_value_key(key: str) -> bool:
    k = key.lower().replace("-", "_").replace(" ", "_")
    return k in {"p", "pval", "p_val", "pvalue", "p_value", "p_values", "pvalues"} or k.startswith("p_value")


def close(a: float, b: float, tol: float = 1e-12) -> bool:
    return math.isclose(a, b, rel_tol=0.0, abs_tol=tol)
