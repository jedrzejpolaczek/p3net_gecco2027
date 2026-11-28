"""Testy poziomu 1 — `p3net.v006.graph` (interfejs §1; karta grafu D-G1–D-G10).

Własności: W-G5, W-G6, W-G7, W-G9 (N), W-G10 (select_q), W-G11 (perturbed_graph), W-G12
(random_graph, arm_rng), W-G18 (definition_edges w DomainGraph) oraz W z rejestru, na których
karta stoi (R2-D12, R2-D21, G1-V6, D-G5, D-G6, D-G7).
Autor: niezależny autor testów (sesja 1), bez wglądu w implementację.
"""

from __future__ import annotations

import dataclasses
import math
import random
from collections import Counter
from fractions import Fraction

import pytest

from _v006_s1_support import (
    transfer_q_reference,
    all_pairs,
    close,
    d_rank_reference,
    k_reference,
    random_table_function,
    swaps_reference,
    trap_problem,
)
from p3net.problem.genotype import CategoricalDomain, Genotype, SearchSpace
from p3net.v006.graph import (
    EMPTY_GRAPH,
    Q_GRID,
    DomainGraph,
    arm_rng,
    calibrate_c,
    combine_sources,
    filter_b_counts,
    noise_level,
    pair_strength,
    perturbed_graph,
    random_graph,
    select_q,
    top_k_edges,
    transfer_q,
)


# ---------------------------------------------------------------------------
# Ręczny przykład z policzonym D_rank (2 zmienne: x0 ∈ {0,1,2}, x1 ∈ {0,1})
# ---------------------------------------------------------------------------
#   x1=0: f(0,0)=0.0  f(1,0)=1.0  f(2,0)=2.0
#   x1=1: f(0,1)=0.5  f(1,1)=3.0  f(2,1)=2.2
# D(0←1): pary (0,1): −1 vs −2.5 brak zmiany; (0,2): −2 vs −1.7 brak; (1,2): −1 vs +0.8 ZMIANA → 1/3
#         Δ zmiany = (−1) − (0.8) = −1.8
# D(1←0): f(x0,0) − f(x0,1) = −0.5, −2.0, −0.2 — zawsze ujemne → 0
# D = max(1/3, 0) = 1/3.  Filtr B: c·2σ = 1.9 > 1.8 → D = 0;  c·2σ = 1.7 < 1.8 → D = 1/3.

_HAND_TABLE = {(0, 0): 0.0, (1, 0): 1.0, (2, 0): 2.0, (0, 1): 0.5, (1, 1): 3.0, (2, 1): 2.2}
_HAND_SPACE = SearchSpace(domains=(CategoricalDomain(values=(0, 1, 2)), CategoricalDomain(values=(0, 1))))


def _hand_f(g: Genotype) -> float:
    return _HAND_TABLE[tuple(g.values)]


_HAND_CTX = [Genotype(values=(0, 0))]


def test_G1_V6_hand_computed_d_rank():
    """D-G3 (G1-V6 (i)–(iii)): D_rank = odsetek przypadków ze zmianą kolejności u vs w, średnia po
    parach wartości, max symetryczne. Ręczny przykład: D(0←1) = 1/3, D(1←0) = 0 ⇒ D = 1/3
    (test nie przejdzie dla min zamiast max ani dla D liczonego tylko w jednym kierunku)."""
    assert close(pair_strength(_hand_f, _HAND_SPACE, 0, 1, _HAND_CTX), 1 / 3)
    assert close(pair_strength(_hand_f, _HAND_SPACE, 1, 0, _HAND_CTX), 1 / 3)


def test_G1_V6_d_rank_matches_definition_on_random_function():
    """D-G3: na losowej funkcji tablicowej (3 zmienne, liczności 3/4/2, 3 konteksty) D_rank z
    `pair_strength` = D_rank liczony wprost z definicji karty (referencja w teście)."""
    space = SearchSpace(domains=(CategoricalDomain(values=(0, 1, 2)), CategoricalDomain(values=(0, 1, 2, 3)),
                                 CategoricalDomain(values=(0, 1))))
    f = random_table_function(space, seed=20261126)
    rng = random.Random(11)
    contexts = [space.sample_uniform(rng) for _ in range(3)]
    for i, j in all_pairs(3):
        expected = d_rank_reference(f, space, i, j, contexts)
        assert close(pair_strength(f, space, i, j, contexts), expected), (i, j)


def test_G1_V6_d_rank_zero_across_blocks_positive_within_on_trap():
    """D-G3 na pułapce k-arnej (addytywnie separowalnej): pary z różnych bloków nigdy nie
    zmieniają kolejności (D = 0), pary w obrębie bloku mają D > 0 (prawdziwy VIG)."""
    space, obj, true_pairs = trap_problem()
    rng = random.Random(7)
    contexts = [space.sample_uniform(rng) for _ in range(5)]

    def f1(g):
        return obj(g)[0]

    for i, j in all_pairs(space.n):
        d = pair_strength(f1, space, i, j, contexts)
        if (i, j) in true_pairs:
            assert d > 0, (i, j)
        else:
            assert d == 0, (i, j)


# ---------------------------------------------------------------------------
# W-G5 — filtr B
# ---------------------------------------------------------------------------

def test_W_G5_filter_b_ties_small_delta():
    """W-G5 (D-G4, U-4): |Δ| ≤ c·2σ → porównanie jak remis (zmiana się nie liczy);
    |Δ| > c·2σ → liczy się jak bez filtra. Granica ścisła: |Δ| = c·2σ to remis."""
    assert filter_b_counts(0.5, 1.0, 0.25) is False          # |Δ| = c·2σ = 0.5 → remis
    assert filter_b_counts(0.5000001, 1.0, 0.25) is True
    assert filter_b_counts(-0.5000001, 1.0, 0.25) is True    # wartość bezwzględna
    assert filter_b_counts(-0.5, 1.0, 0.25) is False
    assert filter_b_counts(0.3, 2.0, 0.1) is False           # 0.3 ≤ 0.4
    assert filter_b_counts(0.41, 2.0, 0.1) is True


def test_W_G5_filter_b_sigma_zero_is_strict_nonzero():
    """W-G5 / W-G6 (interfejs §1): sigma = 0 → liczy się dokładnie |Δ| > 0."""
    assert filter_b_counts(0.0, 3.0, 0.0) is False
    assert filter_b_counts(1e-12, 3.0, 0.0) is True
    assert filter_b_counts(-1e-12, 3.0, 0.0) is True


def test_W_G5_filter_b_in_pair_strength_hand_example():
    """W-G5 (D-G4) w `pair_strength`: jedyna zmiana kolejności ma |Δ| = 1.8.
    c·2σ = 1.9 → zmiana jak remis → D = 0; c·2σ = 1.7 → D jak bez filtra (1/3)."""
    assert pair_strength(_hand_f, _HAND_SPACE, 0, 1, _HAND_CTX, c=1.0, sigma=0.95) == 0
    assert close(pair_strength(_hand_f, _HAND_SPACE, 0, 1, _HAND_CTX, c=1.0, sigma=0.85), 1 / 3)
    assert close(pair_strength(_hand_f, _HAND_SPACE, 0, 1, _HAND_CTX, c=None), 1 / 3)


def test_W_G5_filter_b_matches_definition_on_random_function():
    """W-G5: z filtrem B (c, σ) `pair_strength` = referencja z definicji D-G4 przy kilku progach."""
    space = SearchSpace(domains=(CategoricalDomain(values=(0, 1, 2)), CategoricalDomain(values=(0, 1, 2)),
                                 CategoricalDomain(values=(0, 1))))
    f = random_table_function(space, seed=5)
    rng = random.Random(3)
    contexts = [space.sample_uniform(rng) for _ in range(4)]
    for c, sigma in [(0.5, 0.1), (1.0, 0.2), (2.0, 0.05), (1.0, 10.0)]:
        for i, j in all_pairs(3):
            expected = d_rank_reference(f, space, i, j, contexts, c=c, sigma=sigma)
            assert close(pair_strength(f, space, i, j, contexts, c=c, sigma=sigma), expected), (c, sigma, i, j)
    # wysoki próg usuwa wszystkie zmiany (f ∈ [0, 1), więc |Δ| < 2 < c·2σ = 20)
    for i, j in all_pairs(3):
        assert pair_strength(f, space, i, j, contexts, c=1.0, sigma=10.0) == 0


# ---------------------------------------------------------------------------
# W-G6 — σ = 0 ⇒ bajtowo ta sama baza
# ---------------------------------------------------------------------------

def test_W_G6_sigma_zero_equals_no_filter_bytewise():
    """W-G6 (D-G4, JAHS σ = 0): filtr B z σ = 0 daje bajtowo tę samą bazę co brak filtra
    (te same wartości D, `==` na float) i ten sam zbiór krawędzi top q."""
    space, obj, _ = trap_problem()
    rng = random.Random(1)
    contexts = [space.sample_uniform(rng) for _ in range(4)]

    def f1(g):
        return obj(g)[0]

    no_filter = {p: pair_strength(f1, space, *p, contexts) for p in all_pairs(space.n)}
    for c in (0.5, 1.0, 3.0):
        with_filter = {p: pair_strength(f1, space, *p, contexts, c=c, sigma=0.0) for p in all_pairs(space.n)}
        assert with_filter == no_filter
        for q in Q_GRID:
            assert top_k_edges(with_filter, q) == top_k_edges(no_filter, q)
    rand_f = random_table_function(SearchSpace(domains=space.domains[:3]), seed=9)
    sub = SearchSpace(domains=space.domains[:3])
    ctx3 = [sub.sample_uniform(random.Random(2)) for _ in range(3)]
    for p in all_pairs(3):
        assert pair_strength(rand_f, sub, *p, ctx3, c=2.0, sigma=0.0) == pair_strength(rand_f, sub, *p, ctx3)


# ---------------------------------------------------------------------------
# W-G7 — kalibracja c
# ---------------------------------------------------------------------------

# Q1-04 (odpowiedź: format potwierdzony): `noise_pairs`: jedna krotka na parę zmiennych z samego szumu (dwa seedy tej
# samej konfiguracji), elementy = |Δ| / (2σ) przypadków ze zmianą kolejności; para ma D > 0 przy
# danym c ⇔ któryś element > c.
_NOISE = [(0.5,), (1.5, 0.2), (3.0,), ()]
# odsetek par z D > 0: c=0 → 3/4, c=1 → 2/4, c=2 → 1/4, c=4 → 0


def test_W_G7_calibrate_c_smallest_grid_value_meeting_alpha():
    """W-G7 (D-G4, U-4 (1)): najmniejsze c z siatki, przy którym odsetek par z D > 0 na samym
    szumie ≤ α; α zadeklarowane wprost; równość = spełnione (≤)."""
    grid = (0.0, 1.0, 2.0, 4.0)
    assert calibrate_c(_NOISE, grid, alpha=0.05) == 4.0
    assert calibrate_c(_NOISE, grid, alpha=0.25) == 2.0     # 1/4 ≤ 0.25 (równość)
    assert calibrate_c(_NOISE, grid, alpha=0.5) == 1.0
    assert calibrate_c(_NOISE, grid, alpha=0.75) == 0.0
    assert calibrate_c(_NOISE, grid) == 4.0                 # domyślne α = 0.05 (D-G4)


def test_W_G7_calibrate_c_grid_order_irrelevant():
    """W-G7: „najmniejsze c z siatki” — wynik nie zależy od kolejności siatki."""
    assert calibrate_c(_NOISE, (4.0, 1.0, 2.0, 0.0), alpha=0.25) == 2.0
    assert calibrate_c(_NOISE, (2.0, 4.0), alpha=0.5) == 2.0


def test_W_G7_calibrate_c_monotone_in_alpha():
    """W-G7: większe α nie może dać większego c (odsetek par z D > 0 nie rośnie z c)."""
    grid = (0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 100.0)  # 100 > każdy element → zawsze jest wynik
    rng = random.Random(20261126)
    noise = [tuple(rng.expovariate(1.0) for _ in range(rng.randint(0, 4))) for _ in range(40)]
    cs = [calibrate_c(noise, grid, alpha=a) for a in (0.01, 0.05, 0.1, 0.2, 0.5, 1.0)]
    assert cs == sorted(cs, reverse=True)
    assert all(c in grid for c in cs)


def test_W_G7a_no_c_meeting_alpha_returns_none():
    """W-G7a (D-G4a): gdy żadne c z siatki nie spełnia warunku (odsetek par z D > 0 na szumie ≤ α),
    `calibrate_c` zwraca None — żadnej wartości domyślnej (ani największego c z siatki, ani 0)."""
    # przy c ∈ {0, 1, 2} odsetek par z D > 0: 3/4, 2/4, 1/4 — każdy > 0.05
    assert calibrate_c(_NOISE, (0.0, 1.0, 2.0), alpha=0.05) is None
    assert calibrate_c([(5.0,), (6.0,)], (1.0, 2.0, 4.0), alpha=0.05) is None
    # kontrola: ta sama siatka z c = 4 daje wynik
    assert calibrate_c(_NOISE, (0.0, 1.0, 2.0, 4.0), alpha=0.05) == 4.0


def test_W_G7a_no_c_writes_log_entry(caplog):
    """W-G7a / D-G4a („brak wyniku, wpis w logu; stop do decyzji autora”): przy braku c powstaje wpis
    w logu. Odpowiedź Q1-24 (a): rekord modułu `logging` (poziom ≥ WARNING) z loggera pakietu
    `p3net.v006`; przy udanej kalibracji takiego wpisu nie ma."""
    import logging
    with caplog.at_level(logging.WARNING, logger="p3net.v006"):
        calibrate_c(_NOISE, (0.0, 1.0, 2.0, 4.0), alpha=0.05)
    assert not [r for r in caplog.records if r.name.startswith("p3net.v006")]
    caplog.clear()
    with caplog.at_level(logging.WARNING, logger="p3net.v006"):
        assert calibrate_c(_NOISE, (0.0, 1.0, 2.0), alpha=0.05) is None
    recs = [r for r in caplog.records if r.name.startswith("p3net.v006") and r.levelno >= logging.WARNING]
    assert len(recs) >= 1


# ---------------------------------------------------------------------------
# W-G9 — N (opis szumu)
# ---------------------------------------------------------------------------

def test_W_G9_noise_level_zero_for_identical_seeds():
    """W-G9 (D-G3: N tą samą formułą jako opis szumu): dwa „seedy” dające identyczne wartości
    nie mają szumu ⇒ N = 0; N ∈ [0, 1]."""
    space, obj, _ = trap_problem()
    rng = random.Random(4)
    contexts = [space.sample_uniform(rng) for _ in range(3)]

    def fa(g):
        return obj(g)[0]

    for i, j in [(0, 1), (0, 3), (4, 5)]:
        assert noise_level(fa, fa, space, i, j, contexts) == 0


def test_W_G9_noise_level_invariant_to_constant_offset():
    """W-G9: przesunięcie wszystkich wartości drugiego seeda o stałą nie zmienia żadnego
    porównania wartości ⇒ N = 0 (N opisuje zmiany kolejności, nie poziom)."""
    space, obj, _ = trap_problem()
    rng = random.Random(4)
    contexts = [space.sample_uniform(rng) for _ in range(3)]

    def fa(g):
        return obj(g)[0]

    def fb(g):
        return obj(g)[0] + 17.25

    for i, j in [(0, 1), (2, 3)]:
        assert noise_level(fa, fb, space, i, j, contexts) == 0


def test_W_G9_noise_level_positive_for_order_flipping_noise():
    """W-G9: gdy drugi seed odwraca kolejność wartości zmiennej i (f_b = −f_a), N > 0 i N ≤ 1.
    Q1-05 (odpowiedź): N = odsetek zmian kolejności u vs w między seedem a i b tej samej konfiguracji
    (seed w miejscu zmiany drugiej zmiennej), w tych samych kontekstach. Przy f_b = −f_a każda para
    wartości zmienia kolejność w każdym kontekście ⇒ N = 1."""
    space = SearchSpace(domains=(CategoricalDomain(values=(0, 1, 2)), CategoricalDomain(values=(0, 1, 2))))
    fa = random_table_function(space, seed=8)

    def fb(g):
        return -fa(g)

    contexts = [Genotype(values=(0, 0)), Genotype(values=(1, 2))]
    n = noise_level(fa, fb, space, 0, 1, contexts)
    assert n == pytest.approx(1.0)


# ---------------------------------------------------------------------------
# D-G5 / R2-D21 / G1-V6 (iv) — top_k_edges
# ---------------------------------------------------------------------------

def _strengths(n_vars: int, values: list[float]) -> dict:
    pairs = all_pairs(n_vars)
    assert len(values) <= len(pairs)
    return {p: v for p, v in zip(pairs, values)}


def test_R2_D21_q_zero_gives_no_edges():
    """R2-D21 / D-G5: k = 0 dla q = 0, także gdy P⁺ jest niepuste."""
    s = _strengths(5, [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1, 0.05])
    assert top_k_edges(s, 0) == frozenset()


@pytest.mark.parametrize("q", [5, 10, 20, 30, 50, 75, 100])
@pytest.mark.parametrize("p_plus", [1, 2, 3, 4, 7, 10, 15])
def test_R2_D21_k_formula_without_ties(q, p_plus):
    """R2-D21 / D-G5: k = max(⌈q·|P⁺|/100⌉, min(3, |P⁺|)); ranking tylko par z D > 0 (P⁺);
    bez remisów zwracane są dokładnie k najsilniejsze pary."""
    n_vars = 6  # 15 par
    vals = [1.0 - 0.05 * r for r in range(p_plus)] + [0.0] * (15 - p_plus)
    s = _strengths(n_vars, vals)
    k = k_reference(q, p_plus)
    expected = frozenset(sorted(s, key=lambda p: -s[p])[:k])
    got = top_k_edges(s, q)
    assert got == expected
    assert len(got) == k


def test_R2_D21_integer_arithmetic_boundaries():
    """R2-D21 (A3: arytmetyka całkowita): q·|P⁺| podzielne przez 100 nie jest zaokrąglane w górę."""
    for q, p_plus, k in [(5, 60, 3), (10, 30, 3), (20, 15, 3), (75, 4, 3), (50, 10, 5), (30, 10, 3), (5, 80, 4),
                         (75, 10, 8), (100, 15, 15)]:
        assert k_reference(q, p_plus) == k
        s = {p: 1.0 - 1e-3 * r for r, p in enumerate(all_pairs(14)[:p_plus])}  # 91 par
        assert len(top_k_edges(s, q)) == k, (q, p_plus)


def test_D_G5_only_positive_strength_pairs_ranked():
    """D-G5 (G1-V6 (iv)): ranking tylko par z D > 0 — pary z D = 0 nie wchodzą nawet przy q = 100
    ani przy minimum min(3, |P⁺|)."""
    s = _strengths(4, [0.5, 0.0, 0.3, 0.0, 0.0, 0.0])
    assert top_k_edges(s, 100) == frozenset({(0, 1), (0, 3)})
    assert top_k_edges(s, 5) == frozenset({(0, 1), (0, 3)})   # min(3, |P⁺| = 2) = 2
    assert top_k_edges({p: 0.0 for p in all_pairs(4)}, 50) == frozenset()


def test_G1_V6_tie_at_threshold_includes_all_equal():
    """D-G5 / R2-D12 („remis na progu → wszystkie pary z D ≥ D_progu”): |P⁺| = 6, q = 50 → k = 3;
    trzecia para ma D = 0.5, a dwie kolejne też 0.5 → wynik ma 5 par."""
    pairs = all_pairs(4)  # 6 par
    s = dict(zip(pairs, [0.9, 0.8, 0.5, 0.5, 0.5, 0.1]))
    got = top_k_edges(s, 50)
    assert got == frozenset(pairs[:5])
    # bez remisu na progu: dokładnie k
    s2 = dict(zip(pairs, [0.9, 0.8, 0.5, 0.4, 0.4, 0.1]))
    assert top_k_edges(s2, 50) == frozenset(pairs[:3])


def test_R2_D12_k_nondecreasing_in_q():
    """R2-D12 W: k(q) niemalejące — krawędzie przy większym q ⊇ krawędzie przy mniejszym."""
    rng = random.Random(12)
    s = {p: (rng.random() if rng.random() < 0.7 else 0.0) for p in all_pairs(8)}
    prev = frozenset()
    for q in Q_GRID:
        cur = top_k_edges(s, q)
        assert prev <= cur
        prev = cur


def test_D_G5_result_pairs_are_ordered_and_from_input():
    """Interfejs §1: Pair = (i, j), i < j; wynik ⊆ klucze wejścia; typ frozenset."""
    s = _strengths(5, [0.3, 0.2, 0.9, 0.0, 0.4, 0.1, 0.7, 0.0, 0.05, 0.6])
    got = top_k_edges(s, 30)
    assert isinstance(got, frozenset)
    assert got <= set(s)
    assert all(i < j for i, j in got)


# ---------------------------------------------------------------------------
# D-G6 — łączenie źródeł
# ---------------------------------------------------------------------------

def test_D_G6_combine_sources_mean():
    """D-G6 (G1-O7 (d)): siła pary w KG = średnia D ze źródeł."""
    a = {(0, 1): 0.2, (0, 2): 0.0, (1, 2): 0.9}
    b = {(0, 1): 0.4, (0, 2): 0.3, (1, 2): 0.1}
    c = {(0, 1): 0.0, (0, 2): 0.3, (1, 2): 0.5}
    got = combine_sources([a, b, c])
    assert set(got) == set(a)
    assert close(got[(0, 1)], 0.2)
    assert close(got[(0, 2)], 0.2)
    assert close(got[(1, 2)], 0.5)
    one = combine_sources([b])
    assert all(close(one[p], b[p]) for p in b)
    # niezależność od kolejności źródeł
    rev = combine_sources([c, b, a])
    assert all(close(rev[p], got[p]) for p in got)


# ---------------------------------------------------------------------------
# D-G7 / R2-D2 / W-G10 — siatka i selekcja q
# ---------------------------------------------------------------------------

def test_D_G7_q_grid_constant():
    """D-G7 / R2-D12: siatka q = {0, 5, 10, 20, 30, 50, 75, 100}."""
    assert tuple(Q_GRID) == (0, 5, 10, 20, 30, 50, 75, 100)


def test_W_G10_select_q_minimum_score_and_tie_smaller():
    """W-G10 / D-G7 / R2-D2: selekcja = q z minimalną miarą (miara D-G12: mniej = lepiej);
    remis → mniejsze q."""
    scores = {5: 9.0, 10: 7.0, 20: 7.0, 30: 8.0, 50: 7.5, 75: 12.0}
    assert select_q(lambda q: scores[q]) == 10
    scores2 = {5: 3.0, 10: 3.0, 20: 3.0, 30: 3.0, 50: 3.0, 75: 3.0}
    assert select_q(lambda q: scores2[q]) == 5
    scores3 = {5: 9.0, 10: 8.0, 20: 7.0, 30: 6.0, 50: 5.0, 75: 4.0}
    assert select_q(lambda q: scores3[q]) == 75


def test_W_G10_select_q_never_zero_or_hundred_by_default():
    """W-G10 / R2-D2 W („gdy fold ma graf, q* ∉ {0, 100}”): domyślna siatka selekcji = {5, …, 75};
    `score` nie jest wołane dla q = 0 ani q = 100, nawet gdy dałyby lepszą miarę."""
    called = []

    def score(q):
        called.append(q)
        return {0: -100.0, 100: -100.0}.get(q, float(q))

    q = select_q(score)
    assert q == 5
    assert set(called) == {5, 10, 20, 30, 50, 75}


def test_W_G10_select_q_custom_grid_and_determinism():
    """W-G10 / R2-D2 W: deterministyczny wybór przy remisie; siatka podana jawnie jest respektowana."""
    scores = {10: 2.0, 30: 1.0, 50: 1.0}
    for _ in range(3):
        assert select_q(lambda q: scores[q], grid=(50, 30, 10)) == 30


# ---------------------------------------------------------------------------
# W-G11 — perturbed_graph (słaba, zła)
# ---------------------------------------------------------------------------

def _graph(edges_f1, edges_f2, definition=frozenset()):
    return DomainGraph(edges_f1=frozenset(edges_f1), edges_f2=frozenset(edges_f2),
                       definition_edges=frozenset(definition))


@pytest.mark.parametrize("frac", [Fraction(1, 10), Fraction(1, 2)])
@pytest.mark.parametrize("n_e1,n_e2", [(5, 3), (1, 14), (14, 1), (7, 7), (0, 4), (15, 2)])
def test_W_G11_perturbed_graph_density_and_swap_count(frac, n_e1, n_e2):
    """W-G11 (R2-D12, G1-V7, Plan (b-1)): zamiana krawędź ↔ para nieznana per cel, gęstość stała,
    liczba zamian s = min(round_half_up(f·|E|), |E|, |nie-E|), ≥ 1 przy |E|, |nie-E| ≥ 1;
    usunięte ⊆ E, dodane ⊆ nie-E. E = ∅ → graf celu bez zmian (pusty); |nie-E| = 0 → bez zmian."""
    n_vars = 6
    pairs = all_pairs(n_vars)
    rng0 = random.Random(n_e1 * 31 + n_e2)
    e1 = frozenset(rng0.sample(pairs, n_e1))
    e2 = frozenset(rng0.sample(pairs, n_e2))
    g = _graph(e1, e2)
    out = perturbed_graph(g, float(frac), n_vars, random.Random(122 + 10**6))
    for before, after in [(e1, out.edges_f1), (e2, out.edges_f2)]:
        s = swaps_reference(frac, len(before), len(pairs) - len(before))
        assert len(after) == len(before)                    # gęstość stała
        assert len(before - after) == s                     # s krawędzi usuniętych
        assert len(after - before) == s                     # s par nieznanych dodanych
        assert after <= set(pairs)
        assert all(i < j for i, j in after)
    assert out.definition_edges == g.definition_edges


def test_W_G11_perturbed_graph_deterministic_and_seed_dependent():
    """W-G11 / R2-D12 W: determinizm przy tym samym strumieniu; różne seedy runów dają (zwykle) różne
    zamiany — co najmniej jeden z 10 seedów różni się od seeda 122."""
    n_vars = 8
    pairs = all_pairs(n_vars)
    e = frozenset(pairs[::3])
    g = _graph(e, e)
    a = perturbed_graph(g, 0.5, n_vars, random.Random(122 + 10**6))
    b = perturbed_graph(g, 0.5, n_vars, random.Random(122 + 10**6))
    assert a == b
    others = [perturbed_graph(g, 0.5, n_vars, random.Random(s + 10**6)) for s in range(123, 133)]
    assert any(o != a for o in others)


def test_W_G11_perturbed_graph_does_not_touch_definition_edge():
    """W-G11 + W-G18 (R3-N6: „zepsucie i losowanie jej nie dotyczą”): krawędź z definicji zostaje
    w definition_edges i nie trafia do krawędzi bazy przez zamianę."""
    n_vars = 5
    d = frozenset({(1, 3)})
    e = frozenset({(0, 1), (2, 4)})
    g = _graph(e, e, d)
    for s in range(122, 142):
        out = perturbed_graph(g, 0.5, n_vars, random.Random(s + 10**6))
        assert out.definition_edges == d
        assert (1, 3) not in out.edges_f1
        assert (1, 3) not in out.edges_f2


# ---------------------------------------------------------------------------
# W-G12 — random_graph i arm_rng
# ---------------------------------------------------------------------------

def test_W_G11_W_G12_arm_rng_stream_seed_plus_million():
    """W-G11, W-G12 (G1-V7, R2-D20): strumień grafu per run = seed + 10⁶."""
    for seed in (122, 150, 181):
        a = arm_rng(seed)
        b = random.Random(seed + 10**6)
        assert isinstance(a, random.Random)
        assert [a.random() for _ in range(5)] == [b.random() for _ in range(5)]


def test_W_G12_random_graph_exact_edge_count_and_determinism():
    """W-G12 (R2-D12: „losowa = |E| krawędzi jednostajnie ze wszystkich par”; interfejs §10 I-S3: liczby
    krawędzi k_f1, k_f2): 3 i 6 krawędzi na 6 zmiennych; ten sam strumień → ten sam graf; pary (i < j) z zakresu."""
    g1 = random_graph(6, 3, 6, random.Random(7))
    g2 = random_graph(6, 3, 6, random.Random(7))
    assert g1 == g2
    assert len(g1.edges_f1) == 3
    assert len(g1.edges_f2) == 6
    assert g1.edges_f1 <= set(all_pairs(6)) and g1.edges_f2 <= set(all_pairs(6))
    assert g1.definition_edges == frozenset()


def test_W_G12_random_graph_extremes():
    """W-G12 (I-S3): k = 0 → brak krawędzi; k = liczba wszystkich par (10 przy 5 zmiennych) → wszystkie pary."""
    g = random_graph(5, 0, 10, random.Random(1))
    assert g.edges_f1 == frozenset()
    assert g.edges_f2 == frozenset(all_pairs(5))


def test_W_G12_random_graph_uniform_over_pairs():
    """W-G12 (R2-D12: losowanie jednostajne ze wszystkich par): przy 3 krawędziach z 15 par i 3 000
    losowaniach każda para pojawia się ~600 razy; dopuszczalny zakres 450–750 (≈ ±6σ dla
    rozkładu dwumianowego p = 0.2, n = 3 000) — test nie przejdzie dla losowania preferującego
    pary o małych indeksach."""
    counts = Counter()
    rng = random.Random(20261126)
    for _ in range(3000):
        g = random_graph(6, 3, 3, rng)
        counts.update(g.edges_f1)
    assert set(counts) == set(all_pairs(6))
    assert all(450 <= counts[p] <= 750 for p in all_pairs(6)), counts


# ---------------------------------------------------------------------------
# DomainGraph (D-G1, W-G18)
# ---------------------------------------------------------------------------

def test_D_G1_domain_graph_edges_union_definition():
    """D-G1, W-G18 (interfejs §1): edges(0) = edges_f1 ∪ definition_edges, edges(1) = edges_f2 ∪
    definition_edges; is_empty tylko przy braku krawędzi bazy i definicji dla obu celów."""
    g = _graph({(0, 1)}, {(2, 3)}, {(1, 4)})
    assert g.edges(0) == frozenset({(0, 1), (1, 4)})
    assert g.edges(1) == frozenset({(2, 3), (1, 4)})
    assert not g.is_empty()
    assert _graph(set(), set(), {(1, 4)}).is_empty() is False
    assert _graph({(0, 1)}, set()).is_empty() is False
    assert _graph(set(), set()).is_empty() is True
    assert EMPTY_GRAPH.is_empty() is True
    assert EMPTY_GRAPH.edges(0) == frozenset() and EMPTY_GRAPH.edges(1) == frozenset()
    assert EMPTY_GRAPH == _graph(set(), set())


def test_D_G1_domain_graph_frozen():
    """D-G1 (interfejs §1): DomainGraph jest niemutowalny (frozen dataclass) — graf ramienia nie
    może się zmienić po konfiguracji."""
    g = _graph({(0, 1)}, set())
    with pytest.raises(dataclasses.FrozenInstanceError):
        g.edges_f1 = frozenset()  # type: ignore[misc]
    assert hash(g) == hash(_graph({(0, 1)}, set()))


# ---------------------------------------------------------------------------
# A3 / D-G9 — transfer_q (interfejs §10 I-S9)
# ---------------------------------------------------------------------------
# Przykład ręczny: źródła S1, S2; |P⁺|: (S1, f1) = 10, (S1, f2) = 4, (S2, f1) = 6, (S2, f2) = 0.
# k(q) z R2-D21: q = 5…30 → (3, 3) dla S1 i (3, 0) dla S2; q = 50 → (5, 3), (3, 0); q = 75 → (8, 3), (5, 0).
# q_sel = 10 → Plateau = {5, 10, 20, 30} → 30;  q_sel = 50 → {50} → 50;  q_sel = 75 → {75} → 75.

_P_HAND = {("S1", 0): 10, ("S1", 1): 4, ("S2", 0): 6, ("S2", 1): 0}


def test_A3_transfer_q_hand_example():
    """A3 (D-G9, G1-O11): q_transfer = max(Plateau), Plateau = q z siatki o tej samej parze
    (k_f1, k_f2) dla każdego źródła co q_sel. P = 0 w jednym źródle i celu nie zawęża plateau."""
    assert transfer_q(10, _P_HAND) == 30
    assert transfer_q(5, _P_HAND) == 30
    assert transfer_q(30, _P_HAND) == 30
    assert transfer_q(50, _P_HAND) == 50
    assert transfer_q(75, _P_HAND) == 75


def test_A3_transfer_q_no_graph_returns_none():
    """A3 krok 2: P = 0 dla wszystkich źródeł i celów → „brak grafu” (None; ramię = kontrola q = 0)."""
    assert transfer_q(10, {("S1", 0): 0, ("S1", 1): 0, ("S2", 0): 0, ("S2", 1): 0}) is None


def test_A3_transfer_q_whole_grid_plateau_and_custom_grid():
    """A3: gdy k nie zależy od q (|P⁺| ≤ 3, minimum min(3, |P⁺|) dominuje), plateau = cała siatka →
    75; siatka podana jawnie jest respektowana."""
    p = {("A", 0): 1, ("A", 1): 2}
    for q in (5, 10, 20, 30, 50, 75):
        assert transfer_q(q, p) == 75
    assert transfer_q(10, _P_HAND, grid=(5, 10, 20)) == 20


def test_A3_transfer_q_properties_random():
    """A3 W: q° ∈ Plateau i q_transfer ≥ q°; plateau spójne na siatce (wszystkie q między q° a wynikiem
    mają to samo q_transfer); niezależność od kolejności źródeł; arytmetyka całkowita — zgodność
    z referencją A3 (`transfer_q_reference`) na 500 losowych układach (seed 20261126)."""
    grid = (5, 10, 20, 30, 50, 75)
    rng = random.Random(20261126)
    for _ in range(500):
        n_src = rng.randint(1, 3)
        p = {}
        for s in range(n_src):
            for c in (0, 1):
                p[(f"S{s}", c)] = rng.choice([0, 0, 1, 2, 3, 4, 7, 10, 15, 28, 33, 60, 66])
        q_sel = rng.choice(grid)
        expected = transfer_q_reference(q_sel, p, grid)
        got = transfer_q(q_sel, p)
        assert got == expected, (q_sel, p)
        if got is not None:
            assert got >= q_sel and got in grid
            assert all(transfer_q_reference(q, p, grid) == expected for q in grid if q_sel <= q <= got)
        reordered = dict(reversed(list(p.items())))
        assert transfer_q(q_sel, reordered) == got


def test_A3_transfer_q_reads_only_counts():
    """A3 W („czytane są tylko liczności”): sygnatura przyjmuje wyłącznie q_sel, liczności |P⁺| i siatkę."""
    import inspect
    assert list(inspect.signature(transfer_q).parameters) == ["q_sel", "p_plus", "grid"]


# ---------------------------------------------------------------------------
# I-B4 — zapis i odczyt grafu bazy z manifestem (§11.4)
# ---------------------------------------------------------------------------

_BASE_G = DomainGraph(edges_f1=frozenset({(0, 1), (2, 4)}), edges_f2=frozenset({(1, 3)}),
                      definition_edges=frozenset())
_NB_T = "NB201/cifar10-valid"
_NB_SRC = ["NB201/cifar100", "NB201/ImageNet16-120"]


def test_I_B4_save_load_roundtrip_and_manifest(tmp_path):
    """§11.4 I-B4: `save_base_graph` zwraca manifest z `target`, `sources`, `graph_hash`
    (= `arms.graph_hash(g)`); `load_base_graph(path, target=...)` odtwarza ten sam `DomainGraph`
    (także z krawędzią z definicji)."""
    from p3net.v006.arms import graph_hash
    from p3net.v006.graph import load_base_graph, save_base_graph
    for g in (_BASE_G, DomainGraph(edges_f1=frozenset({(0, 1)}), edges_f2=frozenset(),
                                   definition_edges=frozenset({(3, 5)}))):
        path = tmp_path / f"base_{graph_hash(g)[:8]}.json"
        man = save_base_graph(g, path, target=_NB_T, sources=_NB_SRC)
        assert man["target"] == _NB_T
        assert list(man["sources"]) == _NB_SRC
        assert man["graph_hash"] == graph_hash(g)
        assert load_base_graph(path, target=_NB_T) == g


def test_I_B4_load_refuses_other_target(tmp_path):
    """§11.4 I-B4 (D-G2: „graf … nigdy ze zbioru docelowego”; tabela źródło → cel): odczyt grafu zapisanego dla
    innego celu → ValueError."""
    from p3net.v006.graph import load_base_graph, save_base_graph
    path = tmp_path / "base.json"
    save_base_graph(_BASE_G, path, target=_NB_T, sources=_NB_SRC)
    with pytest.raises(ValueError):
        load_base_graph(path, target="NAS-HPO-Bench-II/cifar10")


@pytest.mark.parametrize("sources", [[_NB_T, "NB201/cifar100"], ["NB201/cifar10", "NB201/cifar100"],
                                     ["NB201/cifar100", "NAS-HPO-Bench-II-Plus/cifar10"]])
def test_I_B4_source_equal_target_or_excluded_refused(tmp_path, sources):
    """§11.4 I-B4 (G1-T6; „Wykluczone wszędzie” `rej:186`): graf ze źródłem = cel albo ze źródłem wykluczonym
    wszędzie nie da się użyć — ValueError przy zapisie albo przy odczycie (I-B4 wymaga odmowy przy odczycie;
    wcześniejsza odmowa przy zapisie też spełnia własność)."""
    from p3net.v006.graph import load_base_graph, save_base_graph
    path = tmp_path / "base.json"
    with pytest.raises(ValueError):
        save_base_graph(_BASE_G, path, target=_NB_T, sources=sources)
        load_base_graph(path, target=_NB_T)


def test_I_B5_base_graph_file_format(tmp_path):
    """§11.5 I-B5 (odpowiedź Q1-42): plik bazy = jeden JSON z kluczami target, sources, graph_hash, edges_f1,
    edges_f2, definition_edges; krawędzie jako posortowane listy [i, j] (i < j, lista par posortowana)."""
    import json
    from p3net.v006.arms import graph_hash
    from p3net.v006.graph import save_base_graph
    g = DomainGraph(edges_f1=frozenset({(2, 4), (0, 1)}), edges_f2=frozenset({(1, 3)}),
                    definition_edges=frozenset({(3, 5)}))
    path = tmp_path / "base.json"
    save_base_graph(g, path, target=_NB_T, sources=_NB_SRC)
    data = json.loads(path.read_text(encoding="utf-8"))
    assert set(data) == {"target", "sources", "graph_hash", "edges_f1", "edges_f2", "definition_edges"}
    assert data["target"] == _NB_T and list(data["sources"]) == _NB_SRC
    assert data["graph_hash"] == graph_hash(g)
    assert data["edges_f1"] == [[0, 1], [2, 4]]
    assert data["edges_f2"] == [[1, 3]]
    assert data["definition_edges"] == [[3, 5]]


def test_I_B4_load_refuses_tampered_graph(tmp_path):
    """§11.4 I-B4: niezgodny hash (graf zmieniony po zapisie) → ValueError. Format pliku wg §11.5 I-B5
    (odpowiedź Q1-42): test usuwa jedną krawędź z "edges_f1", nie zmieniając zapisanego hasha."""
    import json
    from p3net.v006.graph import load_base_graph, save_base_graph
    path = tmp_path / "base.json"
    save_base_graph(_BASE_G, path, target=_NB_T, sources=_NB_SRC)
    data = json.loads(path.read_text(encoding="utf-8"))

    def drop_edge(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k == "edges_f1" and isinstance(v, list) and v:
                    obj[k] = v[1:]
                    return True
                if drop_edge(v):
                    return True
        return False

    assert drop_edge(data)
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError):
        load_base_graph(path, target=_NB_T)


# ---------------------------------------------------------------------------
# I-B6 — zapis i odczyt sił bazy z q* / q_r* (§11.6)
# ---------------------------------------------------------------------------

_STRENGTHS = {0: {(2, 4): 0.25, (0, 1): 0.5, (1, 3): 0.0}, 1: {(0, 2): 0.125, (3, 5): 0.75}}


def test_I_B6_save_load_strengths_roundtrip(tmp_path):
    """§11.6 I-B6: `load_base_strengths(path, target=...)` zwraca `{"base_strengths", "q_star", "q_r_star"}`
    równe zapisanym (siły per cel 0 = f1, 1 = f2, klucze par (i, j)); q* = None też się odtwarza."""
    from p3net.v006.graph import load_base_strengths, save_base_strengths
    for q_star, q_r_star in ((20, 50), (None, None)):
        path = tmp_path / f"strengths_{q_star}.json"
        save_base_strengths(_STRENGTHS, path, target=_NB_T, sources=_NB_SRC, q_star=q_star, q_r_star=q_r_star)
        got = load_base_strengths(path, target=_NB_T)
        assert set(got) == {"base_strengths", "q_star", "q_r_star"}
        assert got["q_star"] == q_star and got["q_r_star"] == q_r_star
        bs = got["base_strengths"]
        assert set(bs) == {0, 1}
        for c in (0, 1):
            assert {tuple(p): v for p, v in bs[c].items()} == _STRENGTHS[c]


def test_I_B6_strengths_file_format(tmp_path):
    """§11.6 I-B6: plik JSON `{"target", "sources", "strengths_hash", "q_star", "q_r_star", "strengths"}`;
    `strengths = {"f1": [[i, j, D], …], "f2": [...]}` posortowane po (i, j)."""
    import json
    from p3net.v006.graph import save_base_strengths
    path = tmp_path / "strengths.json"
    save_base_strengths(_STRENGTHS, path, target=_NB_T, sources=_NB_SRC, q_star=20, q_r_star=None)
    data = json.loads(path.read_text(encoding="utf-8"))
    assert set(data) == {"target", "sources", "strengths_hash", "q_star", "q_r_star", "strengths"}
    assert data["target"] == _NB_T and list(data["sources"]) == _NB_SRC
    assert data["q_star"] == 20 and data["q_r_star"] is None
    assert isinstance(data["strengths_hash"], str) and data["strengths_hash"]
    assert set(data["strengths"]) == {"f1", "f2"}
    assert data["strengths"]["f1"] == [[0, 1, 0.5], [1, 3, 0.0], [2, 4, 0.25]]
    assert data["strengths"]["f2"] == [[0, 2, 0.125], [3, 5, 0.75]]


def test_I_B6_load_strengths_refuses_other_target(tmp_path):
    """§11.6 I-B6 (jak I-B4): odczyt sił zapisanych dla innego celu → ValueError."""
    from p3net.v006.graph import load_base_strengths, save_base_strengths
    path = tmp_path / "strengths.json"
    save_base_strengths(_STRENGTHS, path, target=_NB_T, sources=_NB_SRC, q_star=20, q_r_star=50)
    with pytest.raises(ValueError):
        load_base_strengths(path, target="NAS-HPO-Bench-II/cifar10")


def test_I_B6_load_strengths_refuses_tampered_value(tmp_path):
    """§11.6 I-B6 (jak I-B4: niezgodny hash): zmiana jednej siły D w pliku bez zmiany `strengths_hash` →
    ValueError."""
    import json
    from p3net.v006.graph import load_base_strengths, save_base_strengths
    path = tmp_path / "strengths.json"
    save_base_strengths(_STRENGTHS, path, target=_NB_T, sources=_NB_SRC, q_star=20, q_r_star=50)
    data = json.loads(path.read_text(encoding="utf-8"))
    data["strengths"]["f1"][0][2] = 0.9
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError):
        load_base_strengths(path, target=_NB_T)


@pytest.mark.parametrize("sources", [[_NB_T, "NB201/cifar100"], ["NB201/cifar10", "NB201/cifar100"],
                                     ["NB201/cifar100", "NAS-HPO-Bench-II/cifar10"]])
def test_I_B6_strengths_source_equal_target_or_excluded_refused(tmp_path, sources):
    """§11.6 I-B6 (jak I-B4; G1-T6, „Wykluczone wszędzie” `rej:186`): siły ze źródłem = cel albo wykluczonym
    wszędzie → ValueError przy zapisie albo przy odczycie."""
    from p3net.v006.graph import load_base_strengths, save_base_strengths
    path = tmp_path / "strengths.json"
    with pytest.raises(ValueError):
        save_base_strengths(_STRENGTHS, path, target=_NB_T, sources=sources, q_star=20, q_r_star=50)
        load_base_strengths(path, target=_NB_T)
