"""Testy poziomu 1 — runda G4d-10, kodowanie genotypu w pomiarze bazy na układzie NB201 (interfejs §13.17; rejestr G1
R8-E; G0-6).

Własność R8-E W / §13.17: `pair_strength`, `noise_level`, `noise_strength`, `calibrate_c_quantile` (R11),
`sigma_estimate`, `measure_source` przyjmują i tworzą genotypy w kodowaniu przestrzeni (`g.values[i] ∈
space.domains[i].values`); komórki bez ścieżki wejście–wyjście przez krawędzie ≠ `'none'` (G0-6) pomijane; domeny
liczbowe — jak dotąd (wartość = indeks).

Błąd, który testy mają wykrywać (R8-E [SPR autora kart, uruchomienie]): `pair_strength` na przestrzeni z nazwami
operacji → `TypeError: tuple indices must be integers or slices, not str` (pomiar wstawiał indeksy zamiast wartości).
Testy na atrapach z domenami liczbowymi tego nie wykrywały.

Autor: niezależny autor testów (sesja 1), bez wglądu w implementację. Dane: wyłącznie atrapy (funkcje wymyślone
w teście); żadnej tablicy NB201.

Układ NB201: 6 zmiennych = krawędzie komórki; krawędź i łączy `CELL_EDGES[i]` = (0,1), (0,2), (1,2), (0,3), (1,3),
(2,3) [SPR autora kart: `implementation/lib/src/p3net/v005/common.py:22` (`CELL_EDGES`), §13.17 Q1-67 (ii); kodu nie
czytałem]. Operacje `OPS` = domeny z polecenia rundy G4d-10 (R8-E). Ścieżka wejście (węzeł 0) → wyjście (węzeł 3)
przez krawędzie ≠ `'none'` — reguła G0-6 (§13.17).

Rozpoznanie komórki (§13.17, Q1-67 (i)): po domenach, jak `p3net.v005.common._is_cell_space` — `space.n ≥ 6` i każda
z pierwszych 6 domen zawiera `'none'` [SPR autora kart: `common.py:26-29`]; przestrzeń budowana w teście z
`SearchSpace(domains=…)` spełnia ten warunek, przestrzeń z domenami 0–4 — nie (`'none'` brak), więc na niej reguła
komórki nie działa (test (e)).
"""

from __future__ import annotations

import math
import random

import pytest

from _v006_s1_support import all_pairs
from p3net.problem.genotype import CategoricalDomain, Genotype, SearchSpace

OPS = ("none", "skip_connect", "nor_conv_1x1", "nor_conv_3x3", "avg_pool_3x3")
EDGES = ((0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3))
CTX_SEED = 20261129
N_CTX = 8

OPS_SPACE = SearchSpace(domains=tuple(CategoricalDomain(values=OPS) for _ in range(6)))
NUM_SPACE = SearchSpace(domains=tuple(CategoricalDomain(values=tuple(range(5))) for _ in range(6)))


def has_path(values) -> bool:
    """G0-6: istnieje ścieżka 0 → 3 po krawędziach z operacją ≠ 'none' (referencja testu)."""
    adj = {n: [] for n in range(4)}
    for (a, b), op in zip(EDGES, values):
        if op != "none":
            adj[a].append(b)
    seen, stack = {0}, [0]
    while stack:
        for m in adj[stack.pop()]:
            if m not in seen:
                seen.add(m)
                stack.append(m)
    return 3 in seen


# ---------------------------------------------------------------------------
# Atrapy przyjmujące wyłącznie nazwy operacji
# ---------------------------------------------------------------------------

def _check_ops(g) -> tuple:
    vals = tuple(g.values)
    if len(vals) != 6 or not all(isinstance(v, str) and v in OPS for v in vals):
        raise AssertionError(f"atrapa dostała genotyp spoza kodowania przestrzeni: {vals!r}")
    return vals


def _table(vals) -> float:
    """Wartość nieaddytywna zależna od całego genotypu (deterministyczna, bez danych)."""
    return random.Random("t" + repr(vals)).random()


_W = {e: {op: random.Random(f"w{e}{op}").random() for op in OPS} for e in range(6)}


def _additive(vals) -> float:
    return sum(_W[e][op] for e, op in enumerate(vals))


class OpsF:
    """Funkcja celu f(genotyp) → float; odmawia genotypów spoza `OPS`; zapisuje każdy genotyp."""

    def __init__(self, kind="table", salt=""):
        self.kind, self.salt, self.seen = kind, salt, []

    def __call__(self, g):
        vals = _check_ops(g)
        self.seen.append(vals)
        base = _additive(vals) if self.kind == "additive" else _table(vals)
        return base + (random.Random(self.salt + repr(vals)).random() if self.salt else 0.0)


class OpsSubstrate:
    """Substrat z `query(genotype) -> (f1, f2)` (§13.9); odmawia genotypów spoza `OPS`; zapisuje zapytania."""

    def __init__(self, kind="table", salt=""):
        self.f1, self.f2 = OpsF(kind, salt), OpsF(kind, salt + "2" if salt else "")
        self.seen = []

    def query(self, g):
        vals = _check_ops(g)
        self.seen.append(vals)
        a = self.f1(g)
        b = (_additive(vals) * 2.0 if self.f1.kind == "additive" else _table(("f2",) + vals))
        return a, b


def _num(f):
    """Ta sama funkcja na domenach liczbowych: indeks u ↔ OPS[u]."""
    return lambda g: f(Genotype(values=tuple(OPS[v] for v in g.values)))


def _contexts():
    from p3net.v006.measure_base import context_lists
    return context_lists(OPS_SPACE, N_CTX, seed=CTX_SEED)


def _contexts_num(ctx):
    return [Genotype(values=tuple(OPS.index(v) for v in g.values)) for g in ctx]


def _all_values_in_domains(seen):
    return all(len(v) == 6 and all(x in OPS for x in v) for v in seen)


# ---------------------------------------------------------------------------
# (a) brak wyjątku, (b) genotypy w kodowaniu przestrzeni
# ---------------------------------------------------------------------------

def test_R8_E_context_lists_in_space_encoding():
    """§13.17 („jak `SearchSpace.sample_uniform`, `context_lists`”): konteksty na przestrzeni NB201 mają wartości z
    domen (nazwy operacji)."""
    ctx = _contexts()
    assert len(ctx) == N_CTX
    assert _all_values_in_domains([tuple(g.values) for g in ctx])


def test_R8_E_pair_strength_runs_on_op_names():
    """R8-E (a), (b): `pair_strength` na przestrzeni z nazwami operacji — bez wyjątku (dawniej `TypeError`) dla każdej
    z 15 par; każdy genotyp przekazany do f ma wszystkie wartości z domen; wynik w [0, 1]."""
    from p3net.v006.graph import pair_strength
    f, ctx = OpsF(), _contexts()
    for i, j in all_pairs(6):
        d = pair_strength(f, OPS_SPACE, i, j, ctx)
        assert 0.0 <= d <= 1.0 and math.isfinite(d), (i, j)
    assert f.seen and _all_values_in_domains(f.seen)


def test_R8_E_noise_functions_run_on_op_names():
    """R8-E (a), (b): `noise_level`, `noise_strength`, `sigma_estimate` na przestrzeni z nazwami operacji — bez
    wyjątku; obie repliki dostają wyłącznie genotypy w kodowaniu przestrzeni. (`calibrate_from_replicas` usunięte, R11-E;
    `calibrate_c_quantile` — osobny test niżej.)"""
    from p3net.v006.graph import noise_level, noise_strength, sigma_estimate
    r1, r2, ctx = OpsF(), OpsF(salt="rep2"), _contexts()
    sigma = sigma_estimate(r1, r2, ctx)
    assert sigma > 0
    for i, j in ((0, 1), (2, 5), (3, 4)):
        assert math.isfinite(noise_level(r1, r2, OPS_SPACE, i, j, ctx))
        assert math.isfinite(noise_strength(r1, r2, OPS_SPACE, i, j, ctx, c=1.0, sigma=sigma))
    assert r1.seen and r2.seen
    assert _all_values_in_domains(r1.seen) and _all_values_in_domains(r2.seen)


def test_R8_E_W_D25_calibrate_c_quantile_op_names_and_no_cells_without_path():
    """R8-E (a)–(c) dla `calibrate_c_quantile` (§13.22 I-D31 pkt 2: „przypadek z niepoprawną komórką pominięty (jak
    D)”): na nazwach operacji bez wyjątku, wynik skończony i > 0; repliki dostają wyłącznie genotypy w kodowaniu
    przestrzeni i żadnej komórki bez ścieżki 0 → 3. Precondition: komórka bez ścieżki występuje w siatce przypadków."""
    from p3net.v006.graph import calibrate_c_quantile
    r1, r2, ctx = OpsF(), OpsF(salt="rep2"), _contexts()
    assert any(_invalid_case_exists(ctx, i, j) for i, j in all_pairs(6))
    c = calibrate_c_quantile(r1, r2, OPS_SPACE, ctx, sigma=0.1)
    assert math.isfinite(c) and c > 0
    for seen in (r1.seen, r2.seen):
        assert seen and _all_values_in_domains(seen)
        assert not [v for v in seen if not has_path(v)]


def test_R8_E_measure_source_runs_on_op_names():
    """R8-E (a), (b): `measure_source` na przestrzeni NB201 z substratami przyjmującymi wyłącznie nazwy operacji —
    bez wyjątku; każde zapytanie `query` w kodowaniu przestrzeni; wynik z kluczami D, N, sigma, manifest."""
    from p3net.v006.measure_base import measure_source
    s1, s2, ctx = OpsSubstrate(), OpsSubstrate(salt="rep2"), _contexts()
    out = measure_source(s1, s2, OPS_SPACE, ctx, c={0: 1.0, 1: 1.0}, instance="NB201/cifar100", target="NB201/cifar10-valid",
                         replicas=(777, 888), context_seed=CTX_SEED)
    assert set(out) == {"D", "N", "sigma", "manifest"}
    assert s1.seen and s2.seen
    assert _all_values_in_domains(s1.seen) and _all_values_in_domains(s2.seen)


# ---------------------------------------------------------------------------
# (c) komórki bez ścieżki pomijane (G0-6)
# ---------------------------------------------------------------------------

def _invalid_case_exists(ctx, i, j):
    """Precondition testu (c): w siatce (u, w) × (b, b′) × kontekst pojawia się co najmniej jedna komórka bez ścieżki,
    więc pomijanie jest w ogóle sprawdzane."""
    for g in ctx:
        for u in OPS:
            for b in OPS:
                vals = list(g.values)
                vals[i], vals[j] = u, b
                if not has_path(vals):
                    return True
    return False


def test_R8_E_pair_strength_never_evaluates_cells_without_path():
    """R8-E (c), §13.17 / G0-6 („komórki niepoprawne pomijane”, reguła w kodowaniu wartości): f nie jest wołane na
    żadnym genotypie bez ścieżki 0 → 3, dla każdej z 15 par. Precondition: dla par z krawędzią (0,3) (indeks 3)
    i kontekstami z `none` na innych krawędziach komórka bez ścieżki występuje w siatce przypadków."""
    from p3net.v006.graph import pair_strength
    f, ctx = OpsF(), _contexts()
    assert any(_invalid_case_exists(ctx, i, j) for i, j in all_pairs(6))
    for i, j in all_pairs(6):
        pair_strength(f, OPS_SPACE, i, j, ctx)
    bad = [v for v in f.seen if not has_path(v)]
    assert not bad, bad[:3]


def test_R8_E_noise_and_measure_never_evaluate_cells_without_path():
    """R8-E (c) dla funkcji szumu i `measure_source`: repliki i substraty nie dostają komórki bez ścieżki
    (`sigma_estimate` liczy na podanych konfiguracjach — konteksty bez ścieżki usunięte, żeby test dotyczył wyłącznie
    genotypów tworzonych przez pomiar)."""
    from p3net.v006.graph import noise_level, noise_strength
    from p3net.v006.measure_base import measure_source
    ctx = [g for g in _contexts() if has_path(g.values)]
    assert ctx
    r1, r2 = OpsF(), OpsF(salt="rep2")
    for i, j in all_pairs(6):
        noise_level(r1, r2, OPS_SPACE, i, j, ctx)
        noise_strength(r1, r2, OPS_SPACE, i, j, ctx, c=1.0, sigma=0.1)
    s1, s2 = OpsSubstrate(), OpsSubstrate(salt="rep2")
    measure_source(s1, s2, OPS_SPACE, ctx, c={0: 1.0, 1: 1.0}, instance="NB201/cifar100", target="NB201/cifar10-valid",
                   replicas=(777, 888), context_seed=CTX_SEED)
    for seen in (r1.seen, r2.seen, s1.seen, s2.seen):
        assert seen and not [v for v in seen if not has_path(v)]


# ---------------------------------------------------------------------------
# (d) atrapa addytywna bez szumu → D = 0
# ---------------------------------------------------------------------------

def test_R8_E_additive_function_gives_zero_strength():
    """R8-E (d) (D-G3: D_rank = odsetek przypadków ze zmianą kolejności u vs w; przy f addytywnym kolejność u vs w
    na zmiennej i nie zależy od wartości zmiennej j): D = 0 dla każdej pary na przestrzeni NB201, także przy
    pomijaniu komórek bez ścieżki (pominięcie przypadku nie tworzy zmiany kolejności)."""
    from p3net.v006.graph import pair_strength
    f, ctx = OpsF("additive"), _contexts()
    for i, j in all_pairs(6):
        assert pair_strength(f, OPS_SPACE, i, j, ctx) == 0, (i, j)


def test_R8_E_measure_source_additive_gives_zero_d():
    """R8-E (d) w `measure_source`: substrat addytywny w obu celach, repliki identyczne → D = 0 i N = 0 dla każdej
    pary obu celów."""
    from p3net.v006.measure_base import measure_source
    s1, s2, ctx = OpsSubstrate("additive"), OpsSubstrate("additive"), _contexts()
    out = measure_source(s1, s2, OPS_SPACE, ctx, c={0: 1.0, 1: 1.0}, instance="NB201/cifar100", target="NB201/cifar10-valid",
                         replicas=(777, 888), context_seed=CTX_SEED)
    for obj in (0, 1):
        assert out["D"][obj] and all(v == 0 for v in out["D"][obj].values()), obj
        assert all(v == 0 for v in out["N"][obj].values()), obj


# ---------------------------------------------------------------------------
# (e) ten sam wynik co na domenach liczbowych po przetłumaczeniu wartości
# ---------------------------------------------------------------------------
# Na domenach liczbowych reguła komórki nie działa (§13.17: „przestrzenie bez komórki — bez ograniczenia”), więc
# wyniki są porównywalne tylko tam, gdzie żadna komórka nie traci ścieżki: konteksty z krawędzią (0,3) ≠ 'none'
# i pary bez krawędzi 3 — bezpośrednia krawędź wejście → wyjście zawsze istnieje [MÓJ WNIOSEK z reguły G0-6].

_PAIRS_NO_3 = [p for p in all_pairs(6) if 3 not in p]


def _ctx_with_direct_edge():
    ctx = [g for g in _contexts() if g.values[3] != "none"]
    if len(ctx) < 3:
        ctx = [Genotype(values=tuple(g.values[:3]) + ("nor_conv_3x3",) + tuple(g.values[4:])) for g in _contexts()]
    return ctx


def test_R8_E_pair_strength_equals_numeric_encoding():
    """R8-E (e): na parach bez krawędzi 3 i kontekstach z krawędzią (0,3) ≠ 'none' `pair_strength` na przestrzeni
    z nazwami operacji = `pair_strength` na przestrzeni z domenami 0–4 dla tej samej funkcji po tłumaczeniu
    (u ↔ OPS[u]), dokładnie; także z filtrem (c, σ)."""
    from p3net.v006.graph import pair_strength
    ctx = _ctx_with_direct_edge()
    ctx_n = _contexts_num(ctx)
    f = OpsF()
    for i, j in _PAIRS_NO_3:
        for kw in ({}, {"c": 1.0, "sigma": 0.05}):
            a = pair_strength(f, OPS_SPACE, i, j, ctx, **kw)
            b = pair_strength(_num(f), NUM_SPACE, i, j, ctx_n, **kw)
            assert a == b, (i, j, kw, a, b)


def test_R8_E_noise_functions_equal_numeric_encoding():
    """R8-E (e) dla `noise_level`, `noise_strength`, `sigma_estimate`: te same wartości na obu kodowaniach (warunki
    jak wyżej). `calibrate_c_quantile` bez porównania: liczy po wszystkich parach, także z krawędzią 3, gdzie
    kodowania różnią się regułą komórki."""
    from p3net.v006.graph import noise_level, noise_strength, sigma_estimate
    ctx = _ctx_with_direct_edge()
    ctx_n = _contexts_num(ctx)
    r1, r2 = OpsF(), OpsF(salt="rep2")
    s_ops = sigma_estimate(r1, r2, ctx)
    assert s_ops == sigma_estimate(_num(r1), _num(r2), ctx_n)
    for i, j in _PAIRS_NO_3:
        assert noise_level(r1, r2, OPS_SPACE, i, j, ctx) == noise_level(_num(r1), _num(r2), NUM_SPACE, i, j, ctx_n)
        assert noise_strength(r1, r2, OPS_SPACE, i, j, ctx, c=1.0, sigma=s_ops) == \
            noise_strength(_num(r1), _num(r2), NUM_SPACE, i, j, ctx_n, c=1.0, sigma=s_ops)
