"""Testy poziomu 1 — runda R11, sesja 1: kalibracja c kwantylem i konteksty bazy (interfejs §13.22, pierwszeństwo przed
§13.19–13.21; rejestr G1 R11-A–R11-J, R9-G; karta grafu D-G3, D-G4, D-G4f, D-G10a).

Własności: W-D25 (I-D31 `calibrate_c_quantile`), W-D26 (I-D32 `pair_contexts`), W-D27 (I-D33 `measure_source` z listą
albo mapą kontekstów), I-D34 (`_measure_core`), stałe §13.22, usunięcia R11-E. W-D28 i W-D29 — poza zakresem tej rundy.
Runda R13: I1-18 (b) (koniec §13.22) — pusta lista kontekstów pary.

Autor: niezależny autor testów (sesja 1), bez wglądu w implementację v006. Dane: wyłącznie atrapy (tablice wymyślone
w teście); żadnej tablicy NB201, żadnej instancji docelowej.

Referencja c (`_c_reference`) liczy przypadki, kwantyl `linear` i zaokrąglenie wprost z I-D31, bez numpy.
"""

from __future__ import annotations

import ast
import importlib.util
import inspect
import itertools
import math
import random
from pathlib import Path

import pytest

from _v006_s1_support import all_pairs, close, d_rank_reference, random_table_function, sign
from p3net.problem.genotype import CategoricalDomain, Genotype, SearchSpace

SRC = "NB201/cifar100"
TARGET = "NB201/cifar10-valid"
OPS = ("none", "skip_connect", "nor_conv_1x1", "nor_conv_3x3", "avg_pool_3x3")


def _space(*sizes):
    return SearchSpace(domains=tuple(CategoricalDomain(values=tuple(range(k))) for k in sizes))


def _g(*vals):
    return Genotype(values=tuple(vals))


def _grid(space):
    return [Genotype(values=v) for v in itertools.product(*(d.values for d in space.domains))]


NB_NUM = _space(5, 5, 5, 5, 5, 5)
NB_OPS = SearchSpace(domains=tuple(CategoricalDomain(values=OPS) for _ in range(6)))


# ---------------------------------------------------------------------------
# Referencja I-D31
# ---------------------------------------------------------------------------

def _cases(e, space, contexts, directions=("ab", "ba")):
    """[(|Δe|, czy zmiana znaku)] po wszystkich parach, kierunkach, parach wartości i kontekstach (I-D31 pkt 2)."""
    out = []
    for i, j in all_pairs(space.n):
        ctxs = contexts[(i, j)] if isinstance(contexts, dict) else contexts
        for a, b in [(i, j)] * ("ab" in directions) + [(j, i)] * ("ba" in directions):
            for u, w in itertools.combinations(space.domains[a].values, 2):
                for bv, bv2 in itertools.combinations(space.domains[b].values, 2):
                    for ctx in ctxs:
                        def at(va, vb):
                            return e(ctx.with_values(indices=[a, b], new_values=[va, vb]))
                        d1, d2 = at(u, bv) - at(w, bv), at(u, bv2) - at(w, bv2)
                        out.append((abs(d1 - d2), sign(d1) != sign(d2)))
    return out


def _quantile_linear(xs, q):
    xs = sorted(xs)
    pos = q * (len(xs) - 1)
    lo = math.floor(pos)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (pos - lo) * (xs[hi] - xs[lo])


def _c_of(xs, quantile=0.99, step=0.25):
    if not xs:
        return 0.0
    return math.ceil(_quantile_linear(xs, quantile) / step - 1e-12) * step


def _c_reference(f1, f2, space, contexts, *, sigma, quantile=0.99, step=0.25, only_changes=True,
                 directions=("ab", "ba")):
    def e(g):
        return (f1(g) - f2(g)) / math.sqrt(2.0)
    if sigma == 0:
        return 0.0
    xs = [d / (2 * sigma) for d, ch in _cases(e, space, contexts, directions) if ch or not only_changes]
    return _c_of(xs, quantile, step)


# ---------------------------------------------------------------------------
# W-D25 — przykład ręczny
# ---------------------------------------------------------------------------
# x0 ∈ {0, 1, 2}, x1 ∈ {0, 1}, e(·, 0) = 0, 1, 3;  e(·, 1) = 16, 14, 9 (= 16 + 0, −2, −7).
# Kierunek 0←1: różnice e_u − e_w przy x1 = 0 / 1: (0,1) −1 / +2, (0,2) −3 / +7, (1,2) −2 / +5 → 3 zmiany znaku,
#   |Δ| = 3, 10, 7.
# Kierunek 1←0: e(x0, 0) − e(x0, 1) = −16, −13, −6 — zawsze ujemne → brak zmian znaku (|Δ| też 3, 10, 7).
# σ = 0,5 (2σ = 1): x = {3, 7, 10}. [MÓJ RACHUNEK]

_E_HAND = {(0, 0): 0.0, (1, 0): 1.0, (2, 0): 3.0, (0, 1): 16.0, (1, 1): 14.0, (2, 1): 9.0}
_SP_HAND = _space(3, 2)
_CTX1 = [_g(0, 0)]
_SQ2 = math.sqrt(2.0)


def _rep1(table, key=lambda v: v):
    """f_rep1 = √2 · e, przy f_rep2 ≡ 0 daje funkcję szumu = e (I-D31 pkt 1)."""
    return lambda g: _SQ2 * table[key(tuple(g.values))]


def _zero(g):
    return 0.0


def _cq(*a, **k):
    from p3net.v006.graph import calibrate_c_quantile
    return calibrate_c_quantile(*a, **k)


def test_W_D25_reference_matches_hand_cases():
    """Precondition: referencja testu daje ręcznie wypisane przypadki: zmiany znaku |Δ| = {3, 7, 10} tylko w kierunku
    0←1, w kierunku 1←0 żadnej; bez warunku znaku każda wartość występuje dwa razy."""
    cases = _cases(lambda g: _E_HAND[tuple(g.values)], _SP_HAND, _CTX1)
    assert sorted(d for d, ch in cases if ch) == [3, 7, 10]
    assert sorted(d for d, _ in cases) == [3, 3, 7, 7, 10, 10]
    assert not any(ch for _, ch in _cases(lambda g: _E_HAND[tuple(g.values)], _SP_HAND, _CTX1, ("ba",)))


@pytest.mark.parametrize("sigma,quantile,step,expected", [
    (0.5, 0.99, 0.25, 10.0),     # 7 + 0,98·3 = 9,94 → 10,0
    (0.05, 0.99, 0.25, 99.5),    # 99,4 → 99,5 (maksimum dałoby 100; brak górnego limitu)
    (0.5, 0.60, 0.25, 7.75),     # pozycja 1,2 → 7,6 → 7,75 (lower 7, higher 10, midpoint 8,5, nearest 7)
    (0.5, 0.60, 0.5, 8.0),       # ten sam kwantyl, inny krok
    (0.5, 0.25, 0.25, 5.0),      # pozycja 0,5 → 5,0, dokładnie na siatce
    (0.5, 0.50, 0.25, 7.0),      # kwantyl = 7,0, dokładnie na siatce → bez podniesienia do 7,25
    (0.5, 1.00, 0.25, 10.0),
])
def test_W_D25_hand_quantile_and_rounding(sigma, quantile, step, expected):
    """W-D25 (§13.22 I-D31 pkt 2–3; R11-A): x = |Δe| / (2σ) po przypadkach ze zmianą znaku, kwantyl `linear`,
    c = ⌈q / step − 1e−12⌉ · step; bez górnego limitu. Wartości ręczne."""
    c = _cq(_rep1(_E_HAND), _zero, _SP_HAND, _CTX1, sigma=sigma, quantile=quantile, step=step)
    assert isinstance(c, float)
    assert c == pytest.approx(expected, abs=1e-12)


def test_W_D25_slightly_above_grid_rounds_up():
    """W-D25 (§13.22 I-D31 pkt 3: tolerancja 1e−12 na q / step): kwantyl 7·(1 + 1e−6) leży nad siatką → 7,25, nie 7,0
    (tolerancja nie może być większa, zaokrąglenie nie do najbliższej)."""
    sigma = 0.5 / (1 + 1e-6)
    assert _cq(_rep1(_E_HAND), _zero, _SP_HAND, _CTX1, sigma=sigma, quantile=0.5) == 7.25


def test_W_D25_defaults_are_quantile_099_step_025():
    """W-D25 (§13.22 I-D31: `quantile=0.99, step=0.25`): bez podania parametrów σ = 0,05 → 99,5 (ręcznie: 99,4
    w górę do 0,25)."""
    assert _cq(_rep1(_E_HAND), _zero, _SP_HAND, _CTX1, sigma=0.05) == pytest.approx(99.5, abs=1e-12)


def test_W_D25_negative_control_cases_without_sign_change():
    """W-D25, kontrola negatywna (§13.22 W-D25): zbiór z przypadkami bez zmiany znaku = {30, 30, 70, 70, 100, 100}
    przy σ = 0,05, kwantyl 0,99 = 100 → inne c niż 99,5. Implementacja musi dać wariant ze zmianą znaku."""
    f = _rep1(_E_HAND)
    right = _c_reference(f, _zero, _SP_HAND, _CTX1, sigma=0.05)
    wrong = _c_of([30.0, 30.0, 70.0, 70.0, 100.0, 100.0])
    assert right == pytest.approx(99.5) and wrong == pytest.approx(100.0)
    assert _cq(f, _zero, _SP_HAND, _CTX1, sigma=0.05) == pytest.approx(right, abs=1e-12)


def test_W_D25_direction_j_from_i_enters():
    """W-D25 („oba kierunki pary wchodzą do zbioru”; R11-G): ta sama tablica z zamienionymi zmiennymi — wszystkie zmiany
    znaku są w kierunku 1←0. Implementacja licząca tylko 0←1 dałaby 0."""
    swapped = _space(2, 3)
    f = _rep1(_E_HAND, key=lambda v: (v[1], v[0]))
    assert _c_reference(f, _zero, swapped, _CTX1, sigma=0.05, directions=("ab",)) == 0.0
    assert _cq(f, _zero, swapped, _CTX1, sigma=0.05) == pytest.approx(99.5, abs=1e-12)


def test_W_D25_both_directions_pooled_in_one_set():
    """W-D25 / R11-G („wszystkie pary razem, oba kierunki”): zmiany znaku w obu kierunkach, o różnych |Δ|. Tablica 3 × 3:
    referencja obu kierunków różni się od każdego kierunku z osobna (precondition), wynik = oba razem."""
    sp = _space(3, 3)
    q = 0.6
    for seed in range(200):
        f = random_table_function(sp, seed=seed)
        kw = dict(sigma=0.05, quantile=q)
        both = _c_reference(f, _zero, sp, _CTX1, **kw)
        one = {_c_reference(f, _zero, sp, _CTX1, directions=(d,), **kw) for d in ("ab", "ba")}
        if both not in one and both > 0:
            break
    else:
        pytest.fail("brak funkcji rozróżniającej kierunki")
    assert _cq(f, _zero, sp, _CTX1, **kw) == pytest.approx(both, abs=1e-12)


def test_W_D25_zero_difference_counts_as_sign():
    """W-D25 (§13.22 I-D31 pkt 2: sign(e_u,b − e_w,b) ≠ sign(e_u,b′ − e_w,b′)): 0 → dodatnia to zmiana znaku.
    e(0,0) = e(1,0) = 0, e(0,1) = 16, e(1,1) = 19: kierunek 0←1 różnice 0 i −3 → |Δ| = 3; kierunek 1←0 różnice −16 i
    −19 → brak. σ = 0,5 → c = 3,0."""
    table = {(0, 0): 0.0, (1, 0): 0.0, (0, 1): 16.0, (1, 1): 19.0}
    assert _cq(_rep1(table), _zero, _space(2, 2), _CTX1, sigma=0.5) == pytest.approx(3.0, abs=1e-12)


def test_W_D25_noise_uses_difference_of_replicas_over_sqrt2():
    """W-D25 (§13.22 I-D31 pkt 1: e = (f_rep1 − f_rep2) / √2): wspólny składnik obu replik (nieaddytywny, duży) nie
    zmienia c; zamiana replik (e → −e) też nie."""
    common = random_table_function(_SP_HAND, seed=5)
    r1 = lambda g: 8.0 * common(g) + _SQ2 * _E_HAND[tuple(g.values)]
    r2 = lambda g: 8.0 * common(g)
    assert _cq(r1, r2, _SP_HAND, _CTX1, sigma=0.05) == pytest.approx(99.5, abs=1e-12)
    assert _cq(r2, r1, _SP_HAND, _CTX1, sigma=0.05) == pytest.approx(99.5, abs=1e-12)


def test_W_D25_sigma_zero_gives_zero():
    """W-D25 (§13.22 I-D31 pkt 3: „σ = 0 … → `0.0`”): σ = 0 mimo przypadków ze zmianą znaku → 0,0 (float, bez
    dzielenia przez zero)."""
    c = _cq(_rep1(_E_HAND), _zero, _SP_HAND, _CTX1, sigma=0.0)
    assert isinstance(c, float) and c == 0.0


@pytest.mark.parametrize("kind", ["identical", "additive"])
def test_W_D25_no_sign_changes_gives_zero(kind):
    """W-D25 (§13.22 I-D31 pkt 3: „brak przypadków → `0.0`”; „zawsze liczba”, reguła „brak c” odpada): identyczne
    repliki (e ≡ 0) albo szum addytywny, przy σ > 0 → 0,0, nie None."""
    sp = _space(3, 2, 2)
    f = random_table_function(sp, seed=8)
    if kind == "identical":
        r1, r2 = f, f
    else:
        r1, r2 = (lambda g: float(g.values[0] + 4 * g.values[1] + 16 * g.values[2])), _zero
    c = _cq(r1, r2, sp, _grid(sp), sigma=0.3)
    assert isinstance(c, float) and c == 0.0


@pytest.mark.parametrize("extra", [1, 4])
def test_W_D25_pairs_without_sign_change_do_not_change_c(extra):
    """W-D25 (polecenie R11; powód R11-A: dawna reguła „≤ 5 % par” zależała od liczby par): dołożenie zmiennych
    addytywnych (każda nowa para bez zmian znaku, jeden kontekst) nie zmienia c = 99,5. Precondition z referencji:
    zbiór przypadków ze zmianą znaku bez zmian."""
    sp = _space(3, 2, *([2] * extra))
    ctx = [_g(*([0] * sp.n))]

    def e(g):
        return _E_HAND[tuple(g.values[:2])] + sum(64.0 * (k + 1) * v for k, v in enumerate(g.values[2:]))

    assert sorted(d for d, ch in _cases(e, sp, ctx) if ch) == [3, 7, 10]
    assert _cq(lambda g: _SQ2 * e(g), _zero, sp, ctx, sigma=0.05) == pytest.approx(99.5, abs=1e-12)


@pytest.mark.parametrize("seed", [1, 2, 3])
def test_W_D25_random_functions_match_reference(seed):
    """W-D25: losowe repliki, 3 zmienne (3, 2, 4), lista kontekstów = cała siatka; c = referencja z definicji I-D31 dla
    kilku kwantyli. Precondition: wariant bez warunku zmiany znaku daje inne c przy 0,5."""
    sp = _space(3, 2, 4)
    f1, f2 = random_table_function(sp, seed=seed), random_table_function(sp, seed=100 + seed)
    ctx = _grid(sp)
    assert _c_reference(f1, f2, sp, ctx, sigma=0.02, quantile=0.5) != \
        _c_reference(f1, f2, sp, ctx, sigma=0.02, quantile=0.5, only_changes=False)
    for q in (0.5, 0.9, 0.99):
        assert _cq(f1, f2, sp, ctx, sigma=0.02, quantile=q) == \
            pytest.approx(_c_reference(f1, f2, sp, ctx, sigma=0.02, quantile=q), abs=1e-12), q


def test_W_D25_quantile_one_removes_all_noise_pairs():
    """W-D25 + W-D4 (filtr: zmiana liczy się przy |Δ| > c·2σ): przy kwantylu 1,0 c ≥ największe |Δ| / (2σ), więc
    `noise_strength` = 0 dla każdej pary; przy c = 0 szum ma D > 0 (kontrola)."""
    from p3net.v006.graph import noise_strength
    sp = _space(3, 2, 4)
    f1, f2, ctx = random_table_function(sp, seed=4), random_table_function(sp, seed=104), _grid(sp)
    c = _cq(f1, f2, sp, ctx, sigma=0.02, quantile=1.0)
    assert all(noise_strength(f1, f2, sp, i, j, ctx, c=c, sigma=0.02) == 0 for i, j in all_pairs(3))
    assert any(noise_strength(f1, f2, sp, i, j, ctx, c=0.0, sigma=0.02) > 0 for i, j in all_pairs(3))


def test_W_D25_list_and_map_contexts():
    """W-D25 (§13.22 I-D31: „`contexts` = lista albo mapa `{(i, j): lista}`”): mapa z tą samą listą dla każdej pary =
    lista; mapa z różnymi listami per para = referencja per para (precondition: inne c niż dla listy)."""
    sp = _space(3, 2, 4)
    f1, f2 = random_table_function(sp, seed=6), random_table_function(sp, seed=106)
    ctx = _grid(sp)
    kw = dict(sigma=0.02, quantile=0.5)
    as_list = _cq(f1, f2, sp, ctx, **kw)
    assert as_list == _cq(f1, f2, sp, {p: ctx for p in all_pairs(3)}, **kw)
    per_pair = {p: [ctx[3 * n], ctx[3 * n + 1]] for n, p in enumerate(all_pairs(3))}
    ref = _c_reference(f1, f2, sp, per_pair, **kw)
    assert ref != _c_reference(f1, f2, sp, ctx, **kw)
    assert _cq(f1, f2, sp, per_pair, **kw) == pytest.approx(ref, abs=1e-12)


@pytest.mark.parametrize("bad", ["missing", "foreign"])
def test_W_D25_map_with_missing_or_foreign_pair_raises(bad):
    """W-D25 (§13.22 I-D31: mapa „jak w I-D33”; Q1-71 (a), 2026-11-30: odmowa jak `measure_source`): brak pary albo obca
    para w mapie kalibracji → `ValueError` przed zapytaniem replik."""
    sp = _space(2, 2, 2)
    m = {p: [_g(0, 0, 0)] for p in all_pairs(3)}
    if bad == "missing":
        del m[(0, 2)]
    else:
        m[(0, 3)] = [_g(0, 0, 0)]

    def untouchable(g):
        raise AssertionError("replika zapytana")

    with pytest.raises(ValueError):
        _cq(untouchable, untouchable, sp, m, sigma=0.1)


@pytest.mark.parametrize("sigma", [0.1, 0.0])
@pytest.mark.parametrize("empty", [(0, 1), (0, 2), (1, 2), "all"])
def test_W_D25_map_with_empty_list_raises_before_query(empty, sigma):
    """W-D25 / I1-18 (b) (§13.22, decyzja autora 2026-11-30): mapa z pustą listą dla którejkolwiek pary (pierwszej,
    środkowej, ostatniej, wszystkich) → `ValueError` przed pierwszym zapytaniem, także przy σ = 0 (zamiast 0,0).
    Kontrola: ta sama mapa z niepustymi listami przechodzi."""
    sp = _space(2, 2, 2)
    full = {p: [_g(0, 0, 0)] for p in all_pairs(3)}
    m = {p: [] if empty in (p, "all") else lst for p, lst in full.items()}

    def untouchable(g):
        raise AssertionError("replika zapytana")

    with pytest.raises(ValueError):
        _cq(untouchable, untouchable, sp, m, sigma=sigma)
    assert isinstance(_cq(_zero, _zero, sp, full, sigma=sigma), float)


# ---------------------------------------------------------------------------
# W-D26 — pair_contexts
# ---------------------------------------------------------------------------

def _pc(space, i, j):
    from p3net.v006.graph import pair_contexts
    return pair_contexts(space, i, j)


def _pc_reference(space, i, j):
    """Iloczyn kartezjański w porządku domen, ostatnia zmienna zmienia się najszybciej; i, j na pierwszej wartości."""
    doms = [(d.values[0],) if k in (i, j) else d.values for k, d in enumerate(space.domains)]
    return list(itertools.product(*doms))


def test_W_D26_nb201_625_contexts_per_pair():
    """W-D26 (§13.22 I-D32, R11-H): przestrzeń 6 × 5 nazw operacji: dla każdej z 15 par 625 różnych kontekstów
    (`Genotype`), i oraz j na pierwszej wartości domeny, zbiór = wszystkie ustawienia pozostałych czterech zmiennych
    (także komórki bez ścieżki: „wszystkie ustawienia”)."""
    for i, j in all_pairs(6):
        got = _pc(NB_OPS, i, j)
        assert isinstance(got, list) and all(isinstance(g, Genotype) for g in got)
        vals = [tuple(g.values) for g in got]
        assert len(vals) == len(set(vals)) == 625, (i, j)
        assert all(v[i] == OPS[0] and v[j] == OPS[0] for v in vals), (i, j)
        assert set(vals) == set(_pc_reference(NB_OPS, i, j)), (i, j)


def test_W_D26_lexicographic_order_increasing_numeric_domains():
    """W-D26 (§13.22 I-D32: „porządek leksykograficzny”): na rosnących domenach liczbowych lista = posortowana
    leksykograficznie (kolejność wartości i kolejność domeny są tu tożsame)."""
    for i, j in all_pairs(6):
        vals = [tuple(g.values) for g in _pc(NB_NUM, i, j)]
        assert vals == sorted(vals) == _pc_reference(NB_NUM, i, j), (i, j)


def test_W_D26_lexicographic_order_follows_domain_order():
    """W-D26 (Q1-72 (a), 2026-11-30: porządek leksykograficzny po pozycji w domenie): na nazwach operacji kolejność domeny
    ≠ alfabetyczna."""
    vals = [tuple(g.values) for g in _pc(NB_OPS, 1, 4)]
    assert vals == _pc_reference(NB_OPS, 1, 4)
    assert vals != sorted(vals)


@pytest.mark.parametrize("pair,count", [((0, 1), 20), ((0, 2), 8), ((0, 3), 10), ((1, 2), 12), ((1, 3), 15),
                                        ((2, 3), 6)])
def test_W_D26_domains_of_different_sizes(pair, count):
    """W-D26: domeny (3, 2, 5, 4) → liczba kontekstów = iloczyn pozostałych dwóch domen (ręcznie); bez powtórzeń;
    pierwsza wartość domeny nie musi być 0 (domena zmiennej 0 zaczyna się od 7)."""
    sp = SearchSpace(domains=(CategoricalDomain(values=(7, 8, 9)), CategoricalDomain(values=(0, 1)),
                              CategoricalDomain(values=(0, 1, 2, 3, 4)), CategoricalDomain(values=(0, 1, 2, 3))))
    vals = [tuple(g.values) for g in _pc(sp, *pair)]
    assert len(vals) == len(set(vals)) == count
    assert vals == _pc_reference(sp, *pair)


def test_W_D26_d_from_pair_contexts_equals_full_grid_small_space():
    """W-D26 („D z `pair_contexts` = D z całej siatki … powtórzenia nie zmieniają wyniku”): domeny (3, 2, 4, 2), losowa
    tablica: `pair_strength` na `pair_contexts` = `pair_strength` na całej siatce 48 ustawień = definicja, dla każdej
    pary, bez filtra i z filtrem (c, σ)."""
    from p3net.v006.graph import pair_strength
    sp = _space(3, 2, 4, 2)
    f, full = random_table_function(sp, seed=12), _grid(sp)
    assert len(full) == 48
    for i, j in all_pairs(4):
        for kw in ({}, {"c": 1.0, "sigma": 0.1}):
            a = pair_strength(f, sp, i, j, _pc(sp, i, j), **kw)
            assert close(a, pair_strength(f, sp, i, j, full, **kw), tol=1e-12), (i, j, kw)
            assert close(a, d_rank_reference(f, sp, i, j, full, **kw), tol=1e-12), (i, j, kw)


def _nb_table(space, seed):
    r = random.Random(seed)
    return {v: r.random() for v in itertools.product(*(d.values for d in space.domains))}


@pytest.mark.parametrize("i,j", [(0, 1), (2, 5), (3, 4)])
def test_W_D26_d_from_pair_contexts_equals_15625_settings(i, j):
    """W-D26: 6 zmiennych × 5 wartości, losowa tablica: `pair_strength` na 625 kontekstach `pair_contexts` = D_rank
    z definicji po 15 625 kontekstach (cała siatka, każdy kontekst liczony osobno; referencja wektorowa testu, bo
    `pair_strength` na 15 625 kontekstach przekracza limit czasu pliku). Domeny liczbowe: reguła komórki nie działa,
    więc mianownik jest jednoznaczny."""
    import numpy as np
    from p3net.v006.graph import pair_strength
    table = _nb_table(NB_NUM, 20261130)
    arr = np.array([table[v] for v in itertools.product(range(5), repeat=6)])
    ctx = np.array(list(itertools.product(range(5), repeat=6)))
    assert ctx.shape == (15625, 6)
    weights = np.array([5 ** (5 - k) for k in range(6)])

    def directed(a, b):
        base = (ctx * weights).sum(axis=1) - ctx[:, a] * weights[a] - ctx[:, b] * weights[b]
        val = np.stack([[arr[base + u * weights[a] + v * weights[b]] for v in range(5)] for u in range(5)])
        fr = []
        for u, w in itertools.combinations(range(5), 2):
            s = np.sign(val[u] - val[w])
            fr.append(np.mean([s[x] != s[y] for x, y in itertools.combinations(range(5), 2)]))
        return float(np.mean(fr))

    got = pair_strength(lambda g: table[tuple(g.values)], NB_NUM, i, j, _pc(NB_NUM, i, j))
    assert close(got, max(directed(i, j), directed(j, i)), tol=1e-9)


def test_W_D26_repeated_settings_do_not_change_d_with_cell_rule():
    """W-D26 na nazwach operacji (reguła komórki G0-6 działa): para (0, 3); `pair_contexts` oraz te same konteksty
    powtórzone z innym ustawieniem zmiennych 0 i 3 dają to samo D."""
    from p3net.v006.graph import pair_strength
    table = _nb_table(NB_OPS, 20261130)
    f = lambda g: table[tuple(g.values)]
    base = _pc(NB_OPS, 0, 3)
    other = [g.with_values(indices=[0, 3], new_values=[OPS[4], OPS[2]]) for g in base]
    a = pair_strength(f, NB_OPS, 0, 3, base)
    assert a > 0
    assert close(a, pair_strength(f, NB_OPS, 0, 3, base + other), tol=1e-12)


# ---------------------------------------------------------------------------
# W-D27 — measure_source z listą albo mapą kontekstów; I-D34 — rdzeń
# ---------------------------------------------------------------------------

SP3 = _space(3, 2, 4)
PAIRS3 = all_pairs(3)


class _Sub:
    """Atrapa substratu z `query(genotype) -> (f1, f2)` (§13.9)."""

    def __init__(self, *fs):
        self.fs, self.calls = fs, 0

    def query(self, g):
        self.calls += 1
        return tuple(f(g) for f in self.fs)


class _Untouchable:
    def __getattr__(self, name):
        raise AssertionError(f"substrat użyty przed odmową: {name}")


def _tables():
    """Repliki 1 i 2 obu celów: replika 2 = replika 1 + mały szum nieaddytywny (σ > 0)."""
    f = [random_table_function(SP3, seed=s) for s in (21, 22)]
    n = [random_table_function(SP3, seed=s) for s in (31, 32)]
    rep2 = [lambda g, k=k: f[k](g) + 0.1 * n[k](g) for k in (0, 1)]
    return f, rep2


def _subs():
    f, rep2 = _tables()
    return _Sub(*f), _Sub(*rep2)


_SEED_BY_FORM = object()


def _measure(contexts, *, c=None, subs=None, instance=SRC, target=TARGET, space=SP3, context_seed=_SEED_BY_FORM):
    """Wywołanie `measure_source`; domyślnie przy mapie `context_seed=None` (Q1-73 (ii), 2026-11-30), przy liście seed
    losowania."""
    from p3net.v006.measure_base import measure_source
    s1, s2 = subs or _subs()
    if context_seed is _SEED_BY_FORM:
        context_seed = None if isinstance(contexts, dict) else 6061
    return measure_source(s1, s2, space, contexts, c={0: 0.5, 1: 1.0} if c is None else c, instance=instance,
                          target=target, replicas=(777, 888), context_seed=context_seed)


def _same_results(a, b):
    assert a["D"] == b["D"]
    assert a["N"] == b["N"]
    for k in (0, 1):
        assert close(a["sigma"][k], b["sigma"][k], tol=1e-12), k


def _full_map():
    return {p: _pc(SP3, *p) for p in PAIRS3}


def _distinct_map():
    """Inna lista dla każdej pary (różne długości 1, 2, 3)."""
    ctx = _grid(SP3)
    return {p: ctx[5 * n:5 * n + n + 1] for n, p in enumerate(PAIRS3)}


def test_W_D27_list_and_map_same_contexts_same_output():
    """W-D27 (§13.22 I-D33: „mapa i lista dają to samo przy tych samych kontekstach”): D, N i σ z listy = z mapy, w której
    każda para ma tę listę. Manifest różni się tylko polami kontekstów (osobne testy)."""
    ctx = _grid(SP3)[::5]
    _same_results(_measure(ctx), _measure({p: ctx for p in PAIRS3}))


@pytest.mark.parametrize("contexts", ["full", "distinct"])
def test_W_D27_map_uses_contexts_of_each_pair(contexts):
    """W-D27 (§13.22 I-D33: mapa `{(i, j): lista}`): D_k pary = D_rank z definicji (replika 1, c[k], σ_k z wyniku) na
    kontekstach tej pary; N ma te same pary co D."""
    m = _full_map() if contexts == "full" else _distinct_map()
    out = _measure(m)
    f, _ = _tables()
    for k, c in ((0, 0.5), (1, 1.0)):
        assert set(out["D"][k]) == set(out["N"][k]) == set(PAIRS3)
        for p in PAIRS3:
            ref = d_rank_reference(f[k], SP3, *p, m[p], c=c, sigma=out["sigma"][k])
            assert close(out["D"][k][p], ref, tol=1e-9), (k, p)


def test_W_D27_map_key_order_does_not_matter():
    """W-D27: kolejność kluczy mapy nie zmienia wyniku (klucze = wszystkie pary)."""
    m = _distinct_map()
    _same_results(_measure(m), _measure(dict(reversed(list(m.items())))))


@pytest.mark.parametrize("edit", ["missing", "empty_map", "foreign_index", "reversed_pair", "diagonal"])
def test_W_D27_map_keys_other_than_all_pairs_raise_before_query(edit):
    """W-D27 (§13.22 I-D33: klucze = wszystkie pary; „brak pary albo obca para → `ValueError` przed zapytaniem”).
    Obca para = klucz spoza {(i, j): i < j < n}, dołożony do kompletu."""
    m = _distinct_map()
    if edit == "missing":
        del m[(1, 2)]
    elif edit == "empty_map":
        m = {}
    else:
        m[{"foreign_index": (0, 3), "reversed_pair": (1, 0), "diagonal": (1, 1)}[edit]] = [_g(0, 0, 0)]
    with pytest.raises(ValueError):
        _measure(m, subs=(_Untouchable(), _Untouchable()))


@pytest.mark.parametrize("empty", [(0, 1), (0, 2), (1, 2), "all"])
def test_W_D27_map_with_empty_list_raises_before_query(empty):
    """W-D27 / I1-18 (b) (§13.22, decyzja autora 2026-11-30): mapa z pustą listą dla którejkolwiek pary → `ValueError`
    przed pierwszym zapytaniem (obie repliki: 0 zapytań). Kontrola: ta sama mapa z niepustymi listami przechodzi."""
    full = _distinct_map()
    m = {p: [] if empty in (p, "all") else lst for p, lst in full.items()}
    subs = _subs()
    with pytest.raises(ValueError):
        _measure(m, subs=subs)
    assert [s.calls for s in subs] == [0, 0]
    assert _measure(full)["D"]


@pytest.mark.parametrize("form", ["list", "map"])
@pytest.mark.parametrize("instance", [TARGET, "NB201/cifar10", "NB201/no-such-set"])
def test_W_D27_target_refused_before_first_query(form, instance):
    """W-D27 (§13.22 I-D33 / W-D27: „odmowa celu przed pierwszym zapytaniem”; `SOURCE_ONLY_GUARD`, I-S7): instancja =
    cel, „Wykluczone wszędzie” i nazwa spoza listy, dla listy i dla mapy kontekstów. Kontrola: to samo wywołanie ze
    źródłem przechodzi (odmowa nie wynika z postaci kontekstów)."""
    ctx = _distinct_map() if form == "map" else _grid(SP3)[:3]
    with pytest.raises(ValueError):
        _measure(ctx, subs=(_Untouchable(), _Untouchable()), instance=instance)
    assert _measure(ctx)["D"]


@pytest.mark.parametrize("changed", [0, 1])
def test_W_D27_c_k_filters_only_d_k_with_map(changed):
    """W-D27 / W-D22 (§13.22: „`c[k]` filtruje tylko D_k (W-D22)”) przy mapie kontekstów: c celu z 0 na 1000 zmienia D
    tylko tego celu."""
    other = 1 - changed
    lo = _measure(_full_map(), c={0: 0.0, 1: 0.0})
    hi = _measure(_full_map(), c={changed: 1000.0, other: 0.0})
    assert hi["D"][other] == lo["D"][other]
    assert hi["D"][changed] != lo["D"][changed]


@pytest.mark.parametrize("bad_c", [1.0, {0: 1.0}, {1: 1.0}])
def test_W_D27_c_must_be_map_with_map_contexts(bad_c):
    """W-D27 (§13.22 I-D33: `c` pozostaje mapą `{0: c_0, 1: c_1}`, R9-G): liczba albo brak klucza → `ValueError` także
    przy mapie kontekstów. Kontrola: `{0: 1.0, 1: 1.0}` przyjęte."""
    with pytest.raises(ValueError):
        _measure(_distinct_map(), c=bad_c)
    assert _measure(_distinct_map(), c={0: 1.0, 1: 1.0})["manifest"]["c"] == {0: 1.0, 1: 1.0}


@pytest.mark.parametrize("form", ["list", "map"])
def test_W_D27_measure_source_does_not_calibrate(form, monkeypatch):
    """W-D27 (§13.22 I-D33, R11-D: c „nie jest liczone w `measure_source`”): podmiana `calibrate_c_quantile` (w `graph`
    i, jeśli tam zaimportowana, w `measure_base`) na funkcję rzucającą wyjątek nie zmienia wyniku; manifest ma podane c."""
    import p3net.v006.graph as graph_mod
    import p3net.v006.measure_base as mb
    ctx = _distinct_map() if form == "map" else _grid(SP3)[::5]
    ref = _measure(ctx)

    def boom(*a, **k):
        raise AssertionError("kalibracja wywołana w measure_source")

    monkeypatch.setattr(graph_mod, "calibrate_c_quantile", boom)
    monkeypatch.setattr(mb, "calibrate_c_quantile", boom, raising=False)
    got = _measure(ctx)
    _same_results(got, ref)
    assert got["manifest"]["c"] == {0: 0.5, 1: 1.0}


def test_W_D27_manifest_list_n_contexts():
    """W-D27 (§13.22 I-D33: manifest `"n_contexts"` (liczba albo mapa par)): lista → liczba kontekstów."""
    assert _measure(_grid(SP3)[:7])["manifest"]["n_contexts"] == 7


@pytest.mark.parametrize("form,mode", [("list", "sampled"), ("map", "all")])
def test_W_D27_manifest_context_mode(form, mode):
    """W-D27 (§13.22 I-D33; Q1-73 (i) (a), 2026-11-30: `context_mode` z postaci): lista → "sampled" (JAHS, NHB), mapa →
    "all" (tablice)."""
    out = _measure(_full_map() if form == "map" else _grid(SP3)[:7])
    assert out["manifest"]["context_mode"] == mode


def test_W_D27_manifest_context_mode_present():
    """W-D27 (§13.22 I-D33): pole `context_mode` ma jedną z dwóch wartości „all” / „sampled”, dla listy i dla mapy."""
    for ctx in (_grid(SP3)[:7], _full_map()):
        assert _measure(ctx)["manifest"]["context_mode"] in {"all", "sampled"}


def test_W_D27_manifest_map_context_seed_none():
    """W-D27 (Q1-73 (ii), 2026-11-30): przy mapie kontekstów manifest ma `context_seed` = `None` (pole obecne)."""
    man = _measure(_full_map())["manifest"]
    assert "context_seed" in man and man["context_seed"] is None


@pytest.mark.parametrize("seed", [6061, 0])
def test_W_D27_map_with_numeric_context_seed_raises_before_query(seed):
    """W-D27 (Q1-76 (i), 2026-11-30): mapa kontekstów i `context_seed` = liczba (także 0) → `ValueError` przed pierwszym
    zapytaniem (obie repliki: 0 zapytań). Kontrola: ta sama mapa z `None` przechodzi i pyta obie repliki."""
    subs = _subs()
    with pytest.raises(ValueError):
        _measure(_distinct_map(), subs=subs, context_seed=seed)
    assert [s.calls for s in subs] == [0, 0]
    _measure(_distinct_map(), subs=subs, context_seed=None)
    assert all(s.calls > 0 for s in subs)


def test_W_D27_list_with_none_context_seed_raises_before_query():
    """W-D27 (Q1-76 (i), 2026-11-30): lista kontekstów i `context_seed=None` → `ValueError` przed pierwszym zapytaniem
    (obie repliki: 0 zapytań). Kontrola: ta sama lista z seedem przechodzi i pyta obie repliki."""
    subs = _subs()
    with pytest.raises(ValueError):
        _measure(_grid(SP3)[:7], subs=subs, context_seed=None)
    assert [s.calls for s in subs] == [0, 0]
    _measure(_grid(SP3)[:7], subs=subs, context_seed=6061)
    assert all(s.calls > 0 for s in subs)


def test_W_D27_manifest_map_context_generator_none():
    """W-D27 (Q1-76 (ii), 2026-11-30): przy mapie kontekstów manifest ma `context_generator` = `None` (pole obecne)."""
    man = _measure(_full_map())["manifest"]
    assert "context_generator" in man and man["context_generator"] is None


def test_W_D27_manifest_map_n_contexts():
    """W-D27 (Q1-74 (c), 2026-11-30): przy mapie `n_contexts` = lista `[[i, j, liczba], ...]` posortowana po (i, j), także
    gdy klucze mapy są w odwrotnej kolejności. Liczby ręcznie: pary (0, 1), (0, 2), (1, 2) mają 1, 2, 3 konteksty."""
    m = _distinct_map()
    expected = [[0, 1, 1], [0, 2, 2], [1, 2, 3]]
    assert _measure(m)["manifest"]["n_contexts"] == expected
    assert _measure(dict(reversed(list(m.items()))))["manifest"]["n_contexts"] == expected


# ---------------------------------------------------------------------------
# I-D34 — wspólny rdzeń
# ---------------------------------------------------------------------------

def test_I_D34_core_signature_has_no_guard_inputs():
    """I-D34 (§13.22, R11-J: `_measure_core(rep1, rep2, space, contexts, c)` bez strażnika): pięć parametrów, bez
    instancji i celu, więc rdzeń nie ma czego sprawdzać strażnikiem."""
    from p3net.v006.measure_base import _measure_core
    assert list(inspect.signature(_measure_core).parameters) == ["rep1", "rep2", "space", "contexts", "c"]


@pytest.mark.parametrize("form", ["list", "map"])
def test_I_D34_core_equals_measure_source(form):
    """I-D34 (§13.22: `measure_source` = `SOURCE_ONLY_GUARD` + rdzeń + manifest): przy tych samych wejściach te same D, N
    i σ. Rdzeń w `measure_base`, wynik = mapa z kluczami "D", "N", "sigma" (Q1-75 (a), 2026-11-30)."""
    from p3net.v006.measure_base import _measure_core
    ctx = _distinct_map() if form == "map" else _grid(SP3)[::5]
    s1, s2 = _subs()
    core = _measure_core(s1, s2, SP3, ctx, {0: 0.5, 1: 1.0})
    assert set(core) == {"D", "N", "sigma"}
    _same_results(core, _measure(ctx))


def test_I_D34_core_does_not_call_guard(monkeypatch):
    """I-D34 („bez strażnika”): podmiana `SOURCE_ONLY_GUARD` (w `analysis` i, jeśli zaimportowany, w `measure_base`) na
    funkcję rzucającą wyjątek nie przeszkadza rdzeniowi."""
    import p3net.v006.analysis as analysis_mod
    import p3net.v006.measure_base as mb

    def boom(*a, **k):
        raise AssertionError("strażnik wywołany w rdzeniu")

    monkeypatch.setattr(analysis_mod, "SOURCE_ONLY_GUARD", boom)
    monkeypatch.setattr(mb, "SOURCE_ONLY_GUARD", boom, raising=False)
    s1, s2 = _subs()
    mb._measure_core(s1, s2, SP3, _grid(SP3)[:3], {0: 0.5, 1: 1.0})
    assert s1.calls > 0 and s2.calls > 0


# ---------------------------------------------------------------------------
# Stałe §13.22 i usunięcia R11-E
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("name,value", [
    ("C_QUANTILE", 0.99), ("C_STEP", 0.25), ("N_CONTEXT_JAHS", 64), ("JAHS_CONTEXT_SEED", 6061),
    ("NHB_CONTEXT_SEED", 6062), ("N_BUD_MIN", 4)])
def test_R11_constants(name, value):
    """§13.22 „Stałe (`p3net.v006.measure_base`)”: R11-A (kwantyl, krok), R11-H (JAHS 64, seedy), R11-B (n_bud ≥ 4)."""
    import p3net.v006.measure_base as mb
    assert getattr(mb, name) == value


def test_R11_calibrate_defaults_equal_constants():
    """§13.22: domyślne `quantile` i `step` w `calibrate_c_quantile` = `C_QUANTILE`, `C_STEP`; parametry po `contexts`
    tylko nazwane, `sigma` bez wartości domyślnej."""
    import p3net.v006.measure_base as mb
    from p3net.v006.graph import calibrate_c_quantile
    p = inspect.signature(calibrate_c_quantile).parameters
    assert list(p) == ["f_rep1", "f_rep2", "space", "contexts", "sigma", "quantile", "step"]
    assert all(p[n].kind is inspect.Parameter.KEYWORD_ONLY for n in ("sigma", "quantile", "step"))
    assert p["sigma"].default is inspect.Parameter.empty
    assert (p["quantile"].default, p["step"].default) == (mb.C_QUANTILE, mb.C_STEP)


@pytest.mark.parametrize("name", ["N_GRID_KAL", "C_GRID", "JACCARD_MIN", "N_CONTEXT_LIST", "BASE_CONTEXT_SEED",
                                  "CALIBRATION_ALPHA"])
def test_R11_E_removed_constants_absent(name):
    """§13.22 („Usunięte z kodu (R11-E)”): stałej nie ma w `measure_base` ani w `graph`."""
    import p3net.v006.graph as graph_mod
    import p3net.v006.measure_base as mb
    assert not hasattr(mb, name) and not hasattr(graph_mod, name)


def _package_files():
    spec = importlib.util.find_spec("p3net.v006")
    return sorted(p for root in spec.submodule_search_locations for p in Path(root).rglob("*.py"))


def _code_names(path):
    """Nazwy w kodzie (definicje, odwołania, importy) — bez docstringów i komentarzy."""
    names = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        elif isinstance(node, ast.Name):
            names.add(node.id)
        elif isinstance(node, ast.Attribute):
            names.add(node.attr)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for a in node.names:
                names |= {a.name.split(".")[-1], a.asname or ""}
    return names


@pytest.mark.parametrize("name", ["calibrate_c", "calibrate_from_replicas", "calibrate_n"])
def test_R11_E_removed_functions_absent_from_package(name):
    """R11-E (§13.22 „Stary kod”): funkcji nie ma w żadnym pliku pakietu `p3net.v006` (definicja, odwołanie, import;
    AST bez docstringów). Pełne nazwy: `calibrate_c_quantile` nie jest trafieniem."""
    files = _package_files()
    assert any(p.name == "graph.py" for p in files) and any(p.name == "measure_base.py" for p in files)
    assert [str(p.name) for p in files if name in _code_names(p)] == []


@pytest.mark.parametrize("name", ["noise_strength", "noise_level", "sigma_estimate", "reference_graph"])
def test_R11_E_kept_functions_defined(name):
    """R11-E (§13.22: „`noise_strength`, `noise_level`, `sigma_estimate`, `calibration_plan`, `reference_graph` zostają”):
    nazwa nadal w kodzie pakietu (kontrola, że usunięcie nie poszło za daleko; `calibration_plan` ma testy
    w `test_arms.py` i `test_g4d_graph.py`)."""
    assert any(name in _code_names(p) for p in _package_files())
