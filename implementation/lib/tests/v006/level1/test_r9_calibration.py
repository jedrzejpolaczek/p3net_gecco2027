"""Testy poziomu 1 — runda R9, sesja 1, runda 1: kalibracja n, c per cel, cele NB201 (interfejs §13.19; rejestr G1
R9-A–R9-F, SP2, G1-V15, A8-I; karta grafu D-G3, D-G4, D-G4a, D-G5).

Runda R9-2: §13.20 (odpowiedzi Q1-68–Q1-70, `g4/v006-g4-answers.md` runda 33) ma pierwszeństwo przed §13.19.

Własności: W-D21 (I-D24, `calibrate_n`), W-D22 (I-D25, `measure_source` z `c` per cel), część lib W-D24 (I-D27,
`targets_from_traces(..., seeds=...)`), stałe §13.19.

Autor: niezależny autor testów (sesja 1), bez wglądu w implementację v006. Dane: wyłącznie atrapy (funkcje
wielomianowe na zmiennych binarnych wymyślone w teście i ręcznie budowane listy kontekstów); żadnej tablicy NB201,
żadnej instancji docelowej.

Konstrukcja atrap kalibracji (identyczne repliki, chyba że test mówi inaczej): przy identycznych replikach σ_k = 0
(W-D3), więc kalibracja c daje najmniejsze c siatki (W-D4: „identyczne repliki → najmniejsze c”; C_GRID zaczyna się
od 0), a filtr B przy c = 0, σ = 0 liczy zmianę kolejności przy |Δ| > 0 (W-G5). D_k(m) jest wtedy zwykłym D_rank
(D-G3) na `contexts[:m]` i można je policzyć z definicji (`d_rank_reference`). Zbiór top-k liczę z D-G5
(`_top_k_reference`), Jaccard i reguły przejścia z §13.19 kroki 4–5. Wartości oczekiwane są dodatkowo wyprowadzone
ręcznie z konstrukcji (komentarze przy funkcjach), a test sprawdza zgodność referencji z wyprowadzeniem
(precondition), zanim porówna wynik `calibrate_n`.

Funkcje na 6 zmiennych binarnych, wagi główne 1, składnik −3·x_a·x_b (· x_g): dla pary (i, j) różnica
f(x_i = 1) − f(x_i = 0) = 1 − 3·(iloczyn pozostałych zmiennych składnika); zmiana kolejności ⇔ ten iloczyn zmienia się
z 0 na 1 przy zmianie x_j. [MÓJ RACHUNEK]
"""

from __future__ import annotations

import logging
import math
import random
import re

import pytest

from _v006_s1_support import all_pairs, d_rank_reference, k_reference, trap_problem
from p3net.problem.genotype import CategoricalDomain, Genotype, SearchSpace

N_VARS = 6
BIN_SPACE = SearchSpace(domains=tuple(CategoricalDomain(values=(0, 1)) for _ in range(N_VARS)))
PAIRS = all_pairs(N_VARS)
#: §13.19 (R9-B); wartość powtórzona w teście stałych.
N_GRID = (2, 4, 8, 16, 32)
M_ALL = (2, 4, 8, 16, 32, 64)
#: `SELECTION_GRID` = (5, 10, 20, 30, 50, 75) [SPR `g6a/v006-g6a-round-r9-draft.md:39`; = domyślna siatka `select_q`,
#: `v006-interfaces.md:62`]; moduł stałej nie jest podany w §13.19 — test sprawdza ją tylko przez klucze wyjścia.
SELECTION_GRID = (5, 10, 20, 30, 50, 75)
SRC_A = "NB201/cifar100"
SRC_B = "NB201/ImageNet16-120"
TARGET = "NB201/cifar10-valid"
#: §13.20 (Q1-68): `calibrate_n(..., context_seed: int, graph_replica: int, ...)` — wymagane; manifest z argumentów.
#: Wartości atrapy (nie stałe sterownika), żeby manifest pokazał, że pochodzi z argumentów.
_PROV = {"context_seed": 20261129, "graph_replica": 777}


# ---------------------------------------------------------------------------
# Funkcje celu (deterministyczne, bez danych)
# ---------------------------------------------------------------------------

def _f_const_a(g):
    """Σx − 3·x0·x1 − 3·x2·x3: P⁺ = {(0,1), (2,3)}, D = 1 w każdym kontekście (niezależne od kontekstu)."""
    x = g.values
    return float(sum(x) - 3 * x[0] * x[1] - 3 * x[2] * x[3])


def _f_const_b(g):
    """Σx − 3·x1·x2 − 3·x3·x5: P⁺ = {(1,2), (3,5)}, D = 1 w każdym kontekście."""
    x = g.values
    return float(sum(x) - 3 * x[1] * x[2] - 3 * x[3] * x[5])


def _f_gated(g):
    """Σx − 3·x2·x3 − 3·x0·x4·x5: (2,3) zawsze; (4,5) bramkowane x0 = 1, (0,4) bramkowane x5 = 1, (0,5) bramkowane
    x4 = 1 w kontekście. W kontekstach z x0 = x4 = x5 trzy pary bramkowane mają to samo D."""
    x = g.values
    return float(sum(x) - 3 * x[2] * x[3] - 3 * x[0] * x[4] * x[5])


def _f_gated_only(g):
    """Σx − 3·x0·x4·x5: tylko trzy pary bramkowane; P⁺ = ∅ na kontekstach z x0 = x4 = x5 = 0."""
    x = g.values
    return float(sum(x) - 3 * x[0] * x[4] * x[5])


def _f_additive(g):
    """Σ (i + 1)·x_i: addytywna → D = 0 dla każdej pary w każdym kontekście (P⁺ = ∅ przy każdym m)."""
    return float(sum((i + 1) * v for i, v in enumerate(g.values)))


def _noise(g):
    """Szum nieaddytywny zależny od całego genotypu (deterministyczny)."""
    return random.Random("r9" + repr(tuple(g.values))).random()


class _Rep:
    """Atrapa repliki: obiekt z `query(genotype) -> (f1, f2)` (§13.19 I-D24); zapisuje zapytania; odmawia genotypów
    spoza domen przestrzeni."""

    def __init__(self, f0, f1, *, noise1=0.0, space=BIN_SPACE):
        self.f0, self.f1, self.noise1, self.space = f0, f1, noise1, space
        self.seen = []

    def query(self, g):
        vals = tuple(g.values)
        assert len(vals) == self.space.n and all(v in d.values for v, d in zip(vals, self.space.domains)), vals
        self.seen.append(vals)
        b = self.f1(g) + (self.noise1 * _noise(g) if self.noise1 else 0.0)
        return self.f0(g), b


class _Untouchable:
    """Substrat, którego nie wolno dotknąć (także `query`) — strażnik przed pierwszym zapytaniem."""

    def __getattr__(self, name):
        raise AssertionError(f"substrat użyty przed strażnikiem: {name}")


# ---------------------------------------------------------------------------
# Listy kontekstów (budowane ręcznie; prefiks steruje D)
# ---------------------------------------------------------------------------

def _g(x0, x1, x2, x3, x4, x5):
    return Genotype(values=(x0, x1, x2, x3, x4, x5))


def _t_default(idx):
    return 0 if idx < 2 else 1 if idx < 4 else (idx % 2)


def _contexts_gated(length=64, seed=20261129, t_of=_t_default):
    """Konteksty 0–1: x0 = x4 = x5 = 0; konteksty 2–3: x0 = x4 = x5 = 1; dalej x0 = x4 = x5 = t, t na zmianę 1, 0
    (`t_of` zmienia wzór). x1, x2, x3 losowe (seed testu). Dla `_f_gated`: przy m = 2 P⁺ = {(2,3)}, od m = 4
    P⁺ = 4 pary, trzy bramkowane zawsze z równym D. [MÓJ RACHUNEK]"""
    r = random.Random(seed)
    out = []
    for idx in range(length):
        t = t_of(idx)
        out.append(_g(t, r.randint(0, 1), r.randint(0, 1), r.randint(0, 1), t, t))
    return out


# ---------------------------------------------------------------------------
# Referencja §13.19 kroki 3–5 przy identycznych replikach (σ = 0, c = 0)
# ---------------------------------------------------------------------------

def _top_k_reference(strength, q):
    """D-G5 wprost: ranking tylko par z D > 0 (P⁺); k z R2-D21 (`k_reference`); remis na progu → wszystkie pary
    z D ≥ D_progu."""
    pos = sorted((v for v in strength.values() if v > 0), reverse=True)
    k = k_reference(q, len(pos))
    if k == 0:
        return frozenset()
    thr = pos[k - 1]
    return frozenset(p for p, v in strength.items() if v > 0 and v >= thr)


def _jaccard_or_none(p_n, p_2n, e_n, e_2n):
    """§13.19 krok 4 / R9-D: puste P⁺ przy n lub 2n → None; inaczej |∩| / |∪|."""
    if p_n == 0 or p_2n == 0:
        return None
    return len(e_n & e_2n) / len(e_n | e_2n)


def _reference(objectives_by_source, contexts, *, n_grid=N_GRID, q_grid=SELECTION_GRID, jaccard_min=0.9):
    """Oczekiwane `jaccard`, `passes`, `n_kal`, `p_plus`, `edges` przy identycznych replikach (c = 0, σ = 0)."""
    ms = sorted({m for n in n_grid for m in (n, 2 * n)})
    strengths = {}
    for src, objs in objectives_by_source.items():
        for k, f in enumerate(objs):
            for m in ms:
                strengths[src, k, m] = {p: d_rank_reference(f, BIN_SPACE, *p, contexts[:m], c=0.0, sigma=0.0)
                                        for p in PAIRS}
    p_plus = {key: sum(v > 0 for v in s.values()) for key, s in strengths.items()}
    edges = {(src, k, m, q): _top_k_reference(strengths[src, k, m], q)
             for (src, k, m) in strengths for q in q_grid}
    jac = {src: {k: {q: {n: _jaccard_or_none(p_plus[src, k, n], p_plus[src, k, 2 * n],
                                              edges[src, k, n, q], edges[src, k, 2 * n, q])
                         for n in n_grid} for q in q_grid} for k in (0, 1)} for src in objectives_by_source}
    passes = {n: all(jac[s][k][q][n] is not None and jac[s][k][q][n] >= jaccard_min
                     for s in jac for k in (0, 1) for q in q_grid) for n in n_grid}
    ok = [n for n in sorted(n_grid) if passes[n]]
    return {"jaccard": jac, "passes": passes, "n_kal": ok[0] if ok else None, "p_plus": p_plus, "edges": edges}


def _calibrate(objectives_by_source, contexts, **kw):
    from p3net.v006.measure_base import calibrate_n
    subs = {src: (_Rep(*objs), _Rep(*objs)) for src, objs in objectives_by_source.items()}
    return calibrate_n(subs, BIN_SPACE, target=TARGET, contexts=contexts, **{**_PROV, **kw}), subs


def _edge_set(edges):
    """`edges[k][q]` = lista `[i, j]` (§13.19) → zbiór krotek."""
    return frozenset(tuple(e) for e in edges)


def _warnings(caplog):
    return [r for r in caplog.records if r.levelno == logging.WARNING and r.name.startswith("p3net.v006")]


# ---------------------------------------------------------------------------
# Stałe §13.19
# ---------------------------------------------------------------------------

def test_R9_constants_values():
    """§13.19 „Stałe (`p3net.v006.measure_base`)”: `N_GRID_KAL = (2, 4, 8, 16, 32)` (R9-B); `C_GRID = tuple(i / 4 for
    i in range(33))` (R9-A: 33 punkty 0–8 co 0,25); `JACCARD_MIN = 0.9` (G1-V15); `BASE_CONTEXT_SEED = 6060`,
    `N_CONTEXT_LIST = 64` = 2 · max `N_GRID_KAL` (R9-H); `NB201_TARGET_SEEDS = tuple(range(182, 212))` (A8-I);
    `NB201_GRAPH_REPLICA = 777` (D-G3)."""
    from p3net.v006 import measure_base as mb
    assert tuple(mb.N_GRID_KAL) == (2, 4, 8, 16, 32)
    assert tuple(mb.C_GRID) == tuple(i / 4 for i in range(33))
    assert len(mb.C_GRID) == 33 and mb.C_GRID[0] == 0 and mb.C_GRID[-1] == 8.0
    assert all(b - a == 0.25 for a, b in zip(mb.C_GRID, mb.C_GRID[1:]))
    assert mb.JACCARD_MIN == 0.9
    assert mb.BASE_CONTEXT_SEED == 6060
    assert mb.N_CONTEXT_LIST == 64 == 2 * max(mb.N_GRID_KAL)
    assert tuple(mb.NB201_TARGET_SEEDS) == tuple(range(182, 212)) and len(mb.NB201_TARGET_SEEDS) == 30
    assert mb.NB201_GRAPH_REPLICA == 777


# ---------------------------------------------------------------------------
# W-D21 (a) — n_kal = najmniejsze n przechodzące we wszystkich porównaniach
# ---------------------------------------------------------------------------

_OBJ_A = {SRC_A: (_f_const_a, _f_const_b), SRC_B: (_f_const_a, _f_gated)}


def test_W_D21_reference_construction_preconditions():
    """Precondition testów (a)–(b) [MÓJ RACHUNEK, sprawdzany referencją z definicji D-G3 / D-G5]: dla `_f_gated` na
    `_contexts_gated` P⁺(m = 2) = {(2,3)}, P⁺(m ≥ 4) = {(2,3), (4,5), (0,4), (0,5)}; top-k przy m = 2 = {(2,3)},
    przy m ≥ 4 = 4 pary dla każdego q siatki (remis na progu) → J(n = 2) = 1/4, J(n ≥ 4) = 1. Funkcje stałe → J = 1
    przy każdym n. Wynik: n = 2 przechodzi na 18 z 24 porównań, n_kal = 4."""
    ref = _reference(_OBJ_A, _contexts_gated())
    assert ref["edges"][SRC_B, 1, 2, 5] == frozenset({(2, 3)})
    for m in M_ALL[1:]:
        for q in SELECTION_GRID:
            assert ref["edges"][SRC_B, 1, m, q] == frozenset({(2, 3), (4, 5), (0, 4), (0, 5)}), (m, q)
    jac = ref["jaccard"]
    assert all(jac[SRC_B][1][q][2] == 0.25 for q in SELECTION_GRID)
    n2 = [jac[s][k][q][2] for s in jac for k in (0, 1) for q in SELECTION_GRID]
    assert len(n2) == 24 and sum(j == 1.0 for j in n2) == 18
    assert ref["passes"] == {2: False, 4: True, 8: True, 16: True, 32: True}
    assert ref["n_kal"] == 4


def test_W_D21_n_kal_smallest_n_passing_all_comparisons():
    """W-D21 (a) (§13.19 I-D24 kroki 4–5; R9-B: „n_kal = najmniejsze n siatki, przy którym przechodzą wszystkie
    porównania (2 źródła NB201 × 2 cele × 6 q)”): przy n = 2 źródło A i cel f1 źródła B przechodzą (J = 1), cel f2
    źródła B nie (J = 1/4 przy każdym q) → n = 2 nie przechodzi mimo 18 z 24 przejść; n_kal = 4. Domyślne siatki
    (n, c, q). Wartości J i `passes` = referencja z definicji."""
    out, _ = _calibrate(_OBJ_A, _contexts_gated())
    ref = _reference(_OBJ_A, _contexts_gated())
    assert out["n_kal"] == 4
    assert {int(n): v for n, v in out["passes"].items()} == ref["passes"]
    for s in (SRC_A, SRC_B):
        for k in (0, 1):
            for q in SELECTION_GRID:
                for n in N_GRID:
                    assert out["jaccard"][s][k][q][n] == pytest.approx(ref["jaccard"][s][k][q][n]), (s, k, q, n)


def test_W_D21_default_grids_in_output():
    """§13.19 I-D24 (sygnatura: `n_grid=N_GRID_KAL, c_grid=C_GRID, q_grid=SELECTION_GRID`; R9-A W: „siatka c w kodzie
    kalibracji = 33 punkty 0–8”): bez podania siatek wyjście ma `n_grid` = (2, 4, 8, 16, 32), `c_grid` = 33 punkty
    0–8 co 0,25, `jaccard_min` = 0,9, klucze q w `jaccard` = (5, 10, 20, 30, 50, 75) (24 porównania na n dla 2 źródeł),
    klucze n w `passes` = siatka n."""
    out, _ = _calibrate(_OBJ_A, _contexts_gated())
    assert tuple(out["n_grid"]) == N_GRID
    assert tuple(out["c_grid"]) == tuple(i / 4 for i in range(33))
    assert out["jaccard_min"] == 0.9
    assert set(out["passes"]) == set(N_GRID)
    for s in (SRC_A, SRC_B):
        assert set(out["jaccard"][s]) == {0, 1}
        for k in (0, 1):
            assert set(out["jaccard"][s][k]) == set(SELECTION_GRID), (s, k)
            for q in SELECTION_GRID:
                assert set(out["jaccard"][s][k][q]) == set(N_GRID), (s, k, q)


def test_W_D21_per_source_c_sigma_p_plus_edges():
    """W-D21 / §13.19 krok 3: `per_source[src][m]` dla m ∈ {n, 2n} = {2, …, 64}; identyczne repliki → σ_k = 0
    (W-D3) i c_k = najmniejsze c siatki = 0 (W-D4); `p_plus[k]` = |P⁺_k(m)|; `edges[k][q]` = top-k z D-G5 na D_k(m)
    (referencja z definicji). Ręcznie: źródło B cel 1 — |P⁺| = 1 przy m = 2, 4 przy m ≥ 4."""
    out, _ = _calibrate(_OBJ_A, _contexts_gated())
    ref = _reference(_OBJ_A, _contexts_gated())
    for s in (SRC_A, SRC_B):
        assert set(out["per_source"][s]) == set(M_ALL), s
        for m in M_ALL:
            ps = out["per_source"][s][m]
            for k in (0, 1):
                assert ps["c"][k] == 0.0, (s, m, k)
                assert ps["sigma"][k] == 0, (s, m, k)
                assert ps["p_plus"][k] == ref["p_plus"][s, k, m], (s, m, k)
                for q in SELECTION_GRID:
                    assert _edge_set(ps["edges"][k][q]) == ref["edges"][s, k, m, q], (s, m, k, q)
    assert out["per_source"][SRC_B][2]["p_plus"][1] == 1
    assert all(out["per_source"][SRC_B][m]["p_plus"][1] == 4 for m in M_ALL[1:])


def test_W_D21_jaccard_threshold_inclusive_at_0_9():
    """W-D21 (a) (§13.19 krok 4: „J ≥ `JACCARD_MIN`”; G1-V15: „Jaccard … ≥ 0,9”): J = 9/10 dokładnie przechodzi.
    Konstrukcja [MÓJ RACHUNEK]: 2-way −3·x_i·x_j na 9 parach zmiennych {0, 1, 2, 3, 5} bez (0,1) plus −3·x0·x1·x4;
    konteksty 0–1 = same zera → P⁺ = 9 par; konteksty 2–3 = tylko x4 = 1 → dochodzi (0,1), P⁺ = 10 par. q = 100 →
    top-k = P⁺, więc J(n = 2) = 9/10 = 0,9. n_grid = (2,) (m ∈ {2, 4}, wymagane 4 konteksty)."""
    out, ref = _threshold_case(drop_one=False)
    assert ref["jaccard"][SRC_A][0][100][2] == 0.9
    assert out["jaccard"][SRC_A][0][100][2] == pytest.approx(0.9)
    assert out["passes"][2] is True
    assert out["n_kal"] == 2


def test_W_D21_jaccard_below_threshold_fails():
    """W-D21 (a), kontrola progu: ta sama konstrukcja bez jednej pary 2-way → J = 8/9 < 0,9 → n = 2 nie przechodzi,
    n_kal = None (siatka n = (2,))."""
    out, ref = _threshold_case(drop_one=True)
    assert ref["jaccard"][SRC_A][0][100][2] == pytest.approx(8 / 9)
    assert out["jaccard"][SRC_A][0][100][2] == pytest.approx(8 / 9)
    assert out["passes"][2] is False
    assert out["n_kal"] is None


def _threshold_case(*, drop_one):
    base = [(i, j) for i, j in all_pairs(N_VARS) if 4 not in (i, j) and (i, j) != (0, 1)]
    assert len(base) == 9
    two_way = base[1:] if drop_one else base

    def f(g):
        x = g.values
        return float(sum(x) - 3 * sum(x[i] * x[j] for i, j in two_way) - 3 * x[0] * x[1] * x[4])

    ctx = [_g(0, 0, 0, 0, 0, 0), _g(0, 0, 0, 0, 0, 0), _g(0, 0, 0, 0, 1, 0), _g(0, 0, 0, 0, 1, 0)]
    objs = {SRC_A: (f, f)}
    ref = _reference(objs, ctx, n_grid=(2,), q_grid=(100,))
    assert ref["p_plus"][SRC_A, 0, 2] == len(two_way) and ref["p_plus"][SRC_A, 0, 4] == len(two_way) + 1
    out, _ = _calibrate(objs, ctx, n_grid=(2,), q_grid=(100,))
    return out, ref


# ---------------------------------------------------------------------------
# W-D21 (b) — konteksty m są prefiksem jednej listy; za krótka lista → ValueError
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("t_of,m,p_plus", [
    (lambda idx: 0 if idx < 2 else 1, 2, 1),               # tylko konteksty 0–1 mają t = 0
    (lambda idx: 1 if idx in (2, 3) else 0, 4, 4),         # tylko konteksty 2–3 mają t = 1
    (lambda idx: 1 if idx in (2, 3) else 0, 2, 1),
    (lambda idx: 1 if 4 <= idx < 8 else 0, 4, 1),          # t = 1 dopiero od kontekstu 4
    (lambda idx: 1 if 4 <= idx < 8 else 0, 8, 4),
])
def test_W_D21_contexts_m_are_prefix_of_list(t_of, m, p_plus):
    """W-D21 (b) (§13.19 krok 2: „konteksty = `contexts[:m]` (prefiks jednej listy, SP2)”; R9-B: „konteksty n =
    pierwsze n z listy 2n”): cel f2 źródła B = `_f_gated`; |P⁺| = 1, gdy wszystkie użyte konteksty mają
    x0 = x4 = x5 = 0, a 4, gdy choć jeden ma x0 = x4 = x5 = 1 [MÓJ RACHUNEK]. Listy zbudowane tak, że |P⁺| przy danym m
    zgadza się z oczekiwanym tylko dla prefiksu `contexts[:m]` (inny wybór m kontekstów z listy dałby drugą wartość)."""
    out, _ = _calibrate(_OBJ_A, _contexts_gated(t_of=t_of))
    assert out["per_source"][SRC_B][m]["p_plus"][1] == p_plus


def test_W_D21_contexts_beyond_2_max_n_never_queried():
    """W-D21 (b) (§13.19 krok 2: m ∈ {n, 2n : n ∈ n_grid}, konteksty `contexts[:m]`): przy n_grid = (2,) pomiar używa
    wyłącznie kontekstów 0–3. Przestrzeń 3-wartościowa: konteksty 0–3 mają wartości {0, 1}, konteksty od 4 — same 2;
    każdy genotyp z otoczenia kontekstu (zmieniona para (i, j)) ma co najwyżej 2 współrzędne różne od kontekstu, więc
    zapytanie z ogona miałoby ≥ 4 dwójki. Żadne zapytanie obu replik nie ma więcej niż 2 dwójek."""
    from p3net.v006.measure_base import calibrate_n
    space3 = SearchSpace(domains=tuple(CategoricalDomain(values=(0, 1, 2)) for _ in range(N_VARS)))
    r = random.Random(7)
    ctx = [Genotype(values=tuple(r.randint(0, 1) for _ in range(N_VARS))) for _ in range(4)]
    ctx += [Genotype(values=(2,) * N_VARS) for _ in range(16)]
    reps = (_Rep(_f_const_a, _f_gated, space=space3), _Rep(_f_const_a, _f_gated, space=space3))
    calibrate_n({SRC_A: reps}, space3, target=TARGET, contexts=ctx, **_PROV, n_grid=(2,), q_grid=(5,))
    for rep in reps:
        assert rep.seen
        assert max(sum(v == 2 for v in vals) for vals in rep.seen) <= 2


@pytest.mark.parametrize("n_grid,length", [(None, 63), (None, 32), ((2, 4), 7), ((2,), 3)])
def test_W_D21_contexts_shorter_than_twice_max_n_raise_before_query(n_grid, length):
    """W-D21 (b) (§13.19 krok 2: „`len(contexts) < 2 · max(n_grid)` → `ValueError`”): za krótka lista → `ValueError`;
    kolejność kroków 1 → 2 → 3 (krok 3 = pierwsze zapytania) [MÓJ WNIOSEK z numeracji kroków] → żadne zapytanie
    replik. None = domyślna siatka (2 · 32 = 64)."""
    from p3net.v006.measure_base import calibrate_n
    reps = (_Rep(_f_const_a, _f_gated), _Rep(_f_const_a, _f_gated))
    kw = {} if n_grid is None else {"n_grid": n_grid}
    with pytest.raises(ValueError):
        calibrate_n({SRC_A: reps}, BIN_SPACE, target=TARGET, contexts=_contexts_gated(length), **_PROV, **kw)
    assert not reps[0].seen and not reps[1].seen


@pytest.mark.parametrize("n_grid,length", [((2, 4), 8), ((2,), 4)])
def test_W_D21_contexts_exactly_twice_max_n_accepted(n_grid, length):
    """W-D21 (b), kontrola granicy: `len(contexts) = 2 · max(n_grid)` przyjęte (warunek błędu to „<”)."""
    out, _ = _calibrate(_OBJ_A, _contexts_gated(length), n_grid=n_grid, q_grid=(5,))
    assert set(out["passes"]) == set(n_grid)


# ---------------------------------------------------------------------------
# W-D21 (c) — puste P⁺ przy n lub 2n → J = None, n nie przechodzi
# ---------------------------------------------------------------------------

def test_W_D21_empty_p_plus_both_sides_is_none_not_one():
    """W-D21 (c) (§13.19 krok 4: „Przy pustym P⁺ … J = `None`, porównanie nie przechodzi (R9-D; konwencji I1-08 tu nie
    używamy)”; R9-D: Jaccard(∅, ∅) = 1,0 dałby trywialne przejście): cel f2 źródła B addytywny → |P⁺| = 0 przy każdym m
    → J = None (nie 1,0) przy każdym (q, n); żadne n nie przechodzi; n_kal = None. §13.20 (Q1-69): c istnieje, więc
    `p_plus[1] = 0`, `edges[1][q] = []` (nie None)."""
    objs = {SRC_A: (_f_const_a, _f_const_b), SRC_B: (_f_const_a, _f_additive)}
    out, _ = _calibrate(objs, _contexts_gated())
    for q in SELECTION_GRID:
        for n in N_GRID:
            assert out["jaccard"][SRC_B][1][q][n] is None, (q, n)
            assert out["jaccard"][SRC_B][0][q][n] == pytest.approx(1.0), (q, n)
    assert all(out["per_source"][SRC_B][m]["p_plus"][1] == 0 for m in M_ALL)
    # §13.20 (Q1-69): 0 i [] = „D policzone, wszystkie pary zerowe” (nie None jak przy braku c)
    for m in M_ALL:
        edges = out["per_source"][SRC_B][m]["edges"][1]
        assert edges is not None and all(len(edges[q]) == 0 for q in SELECTION_GRID), m
    assert {int(n): v for n, v in out["passes"].items()} == {n: False for n in N_GRID}
    assert out["n_kal"] is None


def test_W_D21_empty_p_plus_at_n_only_fails_that_n():
    """W-D21 (c) (§13.19 krok 4: „|P⁺_k(n)| > 0, |P⁺_k(2n)| > 0”): cel f2 źródła B = `_f_gated_only`; przy m = 2
    (konteksty z x0 = x4 = x5 = 0) P⁺ = ∅, od m = 4 P⁺ = 3 pary bramkowane z równym D → J(n = 2) = None, J(n ≥ 4) = 1;
    n = 2 nie przechodzi, n_kal = 4 [MÓJ RACHUNEK, sprawdzany referencją]."""
    objs = {SRC_A: (_f_const_a, _f_const_b), SRC_B: (_f_const_a, _f_gated_only)}
    ref = _reference(objs, _contexts_gated())
    assert ref["p_plus"][SRC_B, 1, 2] == 0 and ref["p_plus"][SRC_B, 1, 4] == 3 and ref["n_kal"] == 4
    out, _ = _calibrate(objs, _contexts_gated())
    for q in SELECTION_GRID:
        assert out["jaccard"][SRC_B][1][q][2] is None, q
        for n in N_GRID[1:]:
            assert out["jaccard"][SRC_B][1][q][n] == pytest.approx(1.0), (q, n)
    assert out["per_source"][SRC_B][2]["p_plus"][1] == 0
    assert out["passes"][2] is False and out["passes"][4] is True
    assert out["n_kal"] == 4


# ---------------------------------------------------------------------------
# W-D21 (d) — brak c przy n → n nie przechodzi, kalibracja idzie dalej; brak n → None + WARNING
# ---------------------------------------------------------------------------

def _noise_pairs_positive(f_a, f_b, contexts):
    """Liczba par z D > 0 na samym szumie e = (f_a − f_b)/√2 przy c = 0 (|Δ| > 0) — z definicji (I-D4, D-G4)."""
    def e(g):
        return (f_a(g) - f_b(g)) / math.sqrt(2)
    return sum(d_rank_reference(e, BIN_SPACE, *p, contexts, c=0.0, sigma=1.0) > 0 for p in PAIRS)


def test_W_D21_no_c_at_every_m_fails_all_n_and_continues(caplog):
    """W-D21 (d) (§13.19 krok 3: „c_k = `None` → (źródło, m, k) „brak c”, bez D”; krok 4: brak c → J = `None`, nie
    przechodzi; R9-E: „brak c dla danego n i źródła = to n nie przechodzi; stop tylko, gdy żadne n siatki nie
    przechodzi; brak c raportowany per n i źródło”; krok 5: brak n → `n_kal = None` i WARNING w loggerze `p3net.v006`).
    Konstrukcja: c_grid = (0.0,); replika 2 źródła B ma w celu f2 szum nieaddytywny → przy c = 0 na samym szumie
    co najmniej 1 z 15 par ma D > 0 (> α = 0,05; precondition z definicji przy każdym m) → brak c przy każdym m dla
    (B, f2); cel f1 i źródło A mają identyczne repliki → c = 0. §13.20 (Q1-69): dla (B, f2) `c[1] = None`,
    `sigma[1]` = σ_1 policzone (szum → σ_1 > 0), `p_plus[1] = None`, `edges[1] = None`. Kalibracja nie przerywa się: `per_source` ma wszystkie
    m obu źródeł, J celu f1 źródła B policzone przy każdym n (= 1), J celu f2 = None; żadne n nie przechodzi."""
    from p3net.v006.measure_base import calibrate_n
    ctx = _contexts_gated()
    noisy = _Rep(_f_const_a, _f_gated, noise1=0.5)
    clean = _Rep(_f_const_a, _f_gated)
    for m in M_ALL:
        assert _noise_pairs_positive(lambda g: clean.f1(g), lambda g: noisy.query(g)[1], ctx[:m]) >= 1, m
    subs = {SRC_A: (_Rep(_f_const_a, _f_const_b), _Rep(_f_const_a, _f_const_b)), SRC_B: (clean, noisy)}
    caplog.set_level(logging.WARNING, logger="p3net.v006")
    out = calibrate_n(subs, BIN_SPACE, target=TARGET, contexts=ctx, **_PROV, c_grid=(0.0,))
    for s in (SRC_A, SRC_B):
        assert set(out["per_source"][s]) == set(M_ALL), s
    for m in M_ALL:
        ps = out["per_source"][SRC_B][m]
        assert ps["c"][1] is None, m
        assert ps["c"][0] == 0.0, m
        # §13.20 (Q1-69): brak c → sigma[k] = σ_k (liczba), p_plus[k] = None, edges[k] = None
        assert isinstance(ps["sigma"][1], (int, float)) and math.isfinite(ps["sigma"][1]) and ps["sigma"][1] > 0, m
        assert ps["p_plus"][1] is None, m
        assert ps["edges"][1] is None, m
        assert ps["p_plus"][0] is not None and ps["edges"][0] is not None, m
        assert out["per_source"][SRC_A][m]["c"] == {0: 0.0, 1: 0.0}, m
    for q in SELECTION_GRID:
        for n in N_GRID:
            assert out["jaccard"][SRC_B][1][q][n] is None, (q, n)
            assert out["jaccard"][SRC_B][0][q][n] == pytest.approx(1.0), (q, n)
    assert {int(n): v for n, v in out["passes"].items()} == {n: False for n in N_GRID}
    assert out["n_kal"] is None
    assert _warnings(caplog), "brak WARNING w loggerze p3net.v006"


def test_W_D21_no_passing_n_warns_and_returns_none(caplog):
    """W-D21 (d) (§13.19 krok 5: „Brak → `n_kal = None` i WARNING w loggerze `p3net.v006` (stop do decyzji autora,
    R9-B)”): przyczyna inna niż brak c — puste P⁺ (cel addytywny); wynik zwrócony (bez wyjątku), `n_kal = None`,
    WARNING. (Brak WARNING przy przechodzącym n nie jest w §13.19 wymagany — nie sprawdzam.)"""
    caplog.set_level(logging.WARNING, logger="p3net.v006")
    out, _ = _calibrate({SRC_A: (_f_const_a, _f_additive)}, _contexts_gated())
    assert out["n_kal"] is None
    assert _warnings(caplog)


# ---------------------------------------------------------------------------
# W-D21 (e) — SOURCE_ONLY_GUARD przed jakimkolwiek zapytaniem
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("bad,position", [
    (TARGET, 0), (TARGET, 1),                            # instancja = cel
    ("NB201/cifar10", 1),                                 # „Wykluczone wszędzie” (I-S7)
    ("NB201/no-such-set", 1),                             # nazwa spoza listy (I-S7, runda 3)
])
def test_W_D21_target_as_source_refused_before_any_query(bad, position):
    """W-D21 (e) (§13.19 krok 1: „`SOURCE_ONLY_GUARD(instance, target)` dla każdego źródła, zanim padnie jakiekolwiek
    zapytanie”): niedozwolone źródło na pozycji 0 albo 1 mapy → `ValueError`; ani substrat niedozwolony (atrapa
    nietykalna), ani poprawne źródło stojące przed nim nie dostały żadnego zapytania."""
    from p3net.v006.measure_base import calibrate_n
    good = (_Rep(_f_const_a, _f_gated), _Rep(_f_const_a, _f_gated))
    items = [(SRC_A, good)]
    items.insert(position, (bad, (_Untouchable(), _Untouchable())))
    with pytest.raises(ValueError):
        calibrate_n(dict(items), BIN_SPACE, target=TARGET, contexts=_contexts_gated(), **_PROV)
    assert not good[0].seen and not good[1].seen


# ---------------------------------------------------------------------------
# W-D21 (f) — determinizm, pola wyjścia i manifestu
# ---------------------------------------------------------------------------

def test_W_D21_deterministic_identical_output():
    """W-D21 (f) (§13.19: „Determinizm: te same wejścia → identyczne wyjście”): dwa wywołania na tych samych
    wejściach (także z szumem między replikami, σ > 0, pełna siatka c) → wyjścia równe (`==`)."""
    from p3net.v006.measure_base import calibrate_n

    def subs():
        return {SRC_A: (_Rep(_f_const_a, _f_gated), _Rep(_f_const_a, _f_gated, noise1=0.05)),
                SRC_B: (_Rep(_f_const_b, _f_gated_only), _Rep(_f_const_b, _f_gated_only, noise1=0.05))}
    ctx = _contexts_gated()
    a = calibrate_n(subs(), BIN_SPACE, target=TARGET, contexts=ctx, **_PROV)
    b = calibrate_n(subs(), BIN_SPACE, target=TARGET, contexts=ctx, **_PROV)
    assert a == b


def test_W_D21_output_and_manifest_fields():
    """W-D21 (f) (§13.19 „Wyjście”): klucze najwyższego poziomu `n_kal`, `n_grid`, `c_grid`, `jaccard_min`, `passes`,
    `jaccard`, `per_source`, `manifest`; `per_source[src][m]` = `c`, `sigma`, `p_plus`, `edges`; manifest =
    `target`, `sources`, `context_seed`, `context_generator`, `n_contexts_list`, `graph_replica`; `target` = cel
    wywołania, `sources` = źródła w kolejności mapy (§13.19: „kolejność źródeł = kolejność mapy”); klucze n / m / q / k
    to `int`; krawędzie = pary [i, j], i < j. §13.20 (Q1-68): `context_seed`, `graph_replica` = argumenty wywołania
    (wartości różne od stałych sterownika), `n_contexts_list = len(contexts)` (lista 70 > 64), `context_generator =
    CONTEXT_GENERATOR` = to samo pole manifestu `measure_source`."""
    from p3net.v006.measure_base import CONTEXT_GENERATOR
    objs = {SRC_B: (_f_const_a, _f_gated), SRC_A: (_f_const_a, _f_const_b)}   # kolejność B, A
    out, _ = _calibrate(objs, _contexts_gated(70), context_seed=4242, graph_replica=555)
    assert set(out) == {"n_kal", "n_grid", "c_grid", "jaccard_min", "passes", "jaccard", "per_source", "manifest"}
    man = out["manifest"]
    assert set(man) == {"target", "sources", "context_seed", "context_generator", "n_contexts_list",
                        "graph_replica"}
    assert man["target"] == TARGET
    assert list(man["sources"]) == [SRC_B, SRC_A]
    assert man["context_seed"] == 4242
    assert man["graph_replica"] == 555
    assert man["n_contexts_list"] == 70
    assert man["context_generator"] == CONTEXT_GENERATOR
    assert man["context_generator"] == _measure_c({0: 0.0, 1: 0.0}, n=3)["manifest"]["context_generator"]
    assert all(type(n) is int for n in out["passes"])
    for s in (SRC_A, SRC_B):
        assert all(type(m) is int for m in out["per_source"][s])
        assert all(type(k) is int for k in out["jaccard"][s])
        for k in (0, 1):
            assert all(type(q) is int for q in out["jaccard"][s][k])
            assert all(type(n) is int for q in SELECTION_GRID for n in out["jaccard"][s][k][q])
        for m in M_ALL:
            ps = out["per_source"][s][m]
            assert set(ps) == {"c", "sigma", "p_plus", "edges"}, (s, m)
            for key in ("c", "sigma", "p_plus", "edges"):
                assert set(ps[key]) == {0, 1}, (s, m, key)
            for k in (0, 1):
                assert all(type(q) is int for q in ps["edges"][k])
                for e in (e for q in ps["edges"][k] for e in ps["edges"][k][q]):
                    assert len(e) == 2 and 0 <= e[0] < e[1] < N_VARS, e


@pytest.mark.parametrize("missing", ["context_seed", "graph_replica"])
def test_W_D21_context_seed_and_graph_replica_required(missing):
    """§13.20 (Q1-68): `context_seed: int` i `graph_replica: int` w sygnaturze bez wartości domyślnej — wywołanie bez
    jednego z nich → `TypeError` (brak argumentu słownikowego); żadne zapytanie replik."""
    from p3net.v006.measure_base import calibrate_n
    reps = (_Rep(_f_const_a, _f_gated), _Rep(_f_const_a, _f_gated))
    prov = {k: v for k, v in _PROV.items() if k != missing}
    with pytest.raises(TypeError):
        calibrate_n({SRC_A: reps}, BIN_SPACE, target=TARGET, contexts=_contexts_gated(), **prov)
    assert not reps[0].seen and not reps[1].seen


# ---------------------------------------------------------------------------
# W-D22 — measure_source z c per cel (I-D25, R9-G)
# ---------------------------------------------------------------------------

class _Substrate:
    """Atrapa substratu z `query` (§13.9), jak w `test_g4d_arms.py`."""

    def __init__(self, f):
        self._f = f

    def query(self, genotype):
        return self._f(genotype)


def _perturbed(f):
    def g(genotype):
        r = random.Random(repr(tuple(genotype.values)))
        a, b = f(genotype)
        return (a + r.random(), b + r.random())
    return g


def _measure_c(c, n=8, seed=20261129):
    from p3net.v006.measure_base import context_lists, measure_source
    space, f, _ = trap_problem()
    ctx = context_lists(space, n, seed=seed)
    return measure_source(_Substrate(f), _Substrate(_perturbed(f)), space, ctx, c=c, instance=SRC_A,
                          target=TARGET, replicas=(777, 888), context_seed=seed)


@pytest.mark.parametrize("changed", [0, 1])
def test_W_D22_c_k_filters_only_d_k(changed):
    """W-D22 (§13.19 I-D25: „`c[k]` filtruje wyłącznie D_k (k ∈ {0, 1}), tak jak σ_k”; W-D22: „zmiana c_1 nie zmienia
    D_0”): repliki różne (σ_k > 0); zmiana c tylko jednego celu z 0 na 1000 (|Δ| > 2000·σ — filtr zeruje D) zmienia
    D tego celu i nie zmienia D drugiego. Kontrola: D zmienionego celu naprawdę się różni."""
    other = 1 - changed
    lo = _measure_c({0: 0.0, 1: 0.0})
    hi = _measure_c({changed: 1000.0, other: 0.0})
    assert lo["sigma"][changed] > 0
    assert hi["D"][other] == lo["D"][other]
    assert hi["D"][changed] != lo["D"][changed]


@pytest.mark.parametrize("bad_c", [1.0, 0, {0: 1.0}, {1: 1.0}, {}])
def test_W_D22_c_scalar_or_missing_key_raises(bad_c):
    """W-D22 (§13.19 I-D25: „`c` jako liczba (nie mapa) albo brak klucza 0 / 1 → `ValueError` („c per objective,
    R9-G”)”)."""
    with pytest.raises(ValueError):
        _measure_c(bad_c, n=3)


def test_W_D22_manifest_records_c_per_objective():
    """W-D22 (§13.19 I-D25: „Manifest wyniku: dodatkowo `"c": {0: c_0, 1: c_1}`”)."""
    out = _measure_c({0: 0.5, 1: 2.25}, n=3)
    assert out["manifest"]["c"] == {0: 0.5, 1: 2.25}


# ---------------------------------------------------------------------------
# W-D24 (część lib) — targets_from_traces(..., seeds=NB201_TARGET_SEEDS) (I-D27, A8-I)
# ---------------------------------------------------------------------------

NB201_SEEDS = range(182, 212)
NB201_SOURCES = ("NB201/cifar100", "NB201/ImageNet16-120")
BUDGETS = (50, 75, 100, 200, 350)


def _igd_trace(seed, offset):
    """Ślad IGD+ atrapy: 1000 − (seed − offset)² − i/1000 (mediana ≠ średnia; wartość @b = ślad[b − 1])."""
    return [1000.0 - (seed - offset) ** 2 - i / 1000 for i in range(350)]


def _nb201_traces(seeds=NB201_SEEDS, offset=181, spaces=NB201_SOURCES):
    return {sp: {s: {"igd+": _igd_trace(s, offset)} for s in seeds} for sp in spaces}


def test_W_D24_targets_from_traces_nb201_seeds_medians():
    """W-D24 (§13.19 I-D27 lib: `targets_from_traces(traces, *, budgets=TARGET_BUDGETS, seeds=V005_SEEDS)`;
    `seeds=NB201_TARGET_SEEDS` wymaga dokładnie seedów 182–211; W-D24: „cele … na atrapie równe medianom policzonym
    ręcznie”): IGD+ @b = 1000 − mediana (s − 181)² − (b − 1)/1000; mediana (s − 181)² po s = 182…211 = (15² + 16²)/2
    = 240,5 [MÓJ RACHUNEK] → 759,5 − (b − 1)/1000."""
    from p3net.v006.measure_base import NB201_TARGET_SEEDS, targets_from_traces
    out = targets_from_traces(_nb201_traces(), seeds=NB201_TARGET_SEEDS)
    assert set(out) == set(NB201_SOURCES)
    for sp in NB201_SOURCES:
        assert set(out[sp]) == set(BUDGETS)
        for b in BUDGETS:
            assert set(out[sp][b]) == {"igd+"}
            assert out[sp][b]["igd+"] == pytest.approx(759.5 - (b - 1) / 1000, abs=1e-9), (sp, b)


@pytest.mark.parametrize("seeds", [
    range(62, 92),        # seedy v005 przy seeds = NB201_TARGET_SEEDS
    range(181, 211),      # przesunięte
    range(182, 211),      # 29 seedów
    range(182, 213),      # seed 212 nadmiarowy
])
def test_W_D24_nb201_seeds_mismatch_raises_with_expected_range(seeds):
    """W-D24 (§13.19 I-D27: „`seeds=NB201_TARGET_SEEDS` wymaga dokładnie seedów 182–211; komunikat błędu podaje
    oczekiwany zakres”): inny zbiór seedów w śladach → `ValueError`, w komunikacie liczby 182 i 211 (postać zakresu
    nie jest podana — sprawdzam tylko obie granice)."""
    from p3net.v006.measure_base import NB201_TARGET_SEEDS, targets_from_traces
    with pytest.raises(ValueError) as exc:
        targets_from_traces(_nb201_traces(seeds=seeds), seeds=NB201_TARGET_SEEDS)
    msg = str(exc.value)
    assert re.search(r"\b182\b", msg) and re.search(r"\b211\b", msg), msg


@pytest.mark.parametrize("seeds", [range(1, 31), range(122, 152), range(182, 211), (182,)])
def test_W_D24_seeds_outside_closed_list_raise(seeds):
    """§13.20 (Q1-70): `seeds` = zamknięta lista `V005_SEEDS` albo `NB201_TARGET_SEEDS`; inna wartość → `ValueError`,
    także gdy ślady mają dokładnie te seedy (błąd z parametru, nie z niezgodności śladów)."""
    from p3net.v006.measure_base import targets_from_traces
    with pytest.raises(ValueError):
        targets_from_traces(_nb201_traces(seeds=seeds), seeds=seeds)


def test_W_D24_explicit_v005_seeds_with_nb201_traces_raise():
    """§13.20 (Q1-70: „seedy śladów = dokładnie ten zbiór”): `seeds=V005_SEEDS` podane wprost, ślady z 182–211 →
    `ValueError`; kontrola: `seeds=V005_SEEDS` ze śladami 62–91 → mediany jak domyślnie."""
    from p3net.v006.measure_base import V005_SEEDS, targets_from_traces
    with pytest.raises(ValueError):
        targets_from_traces(_nb201_traces(), seeds=V005_SEEDS)
    out = targets_from_traces(_nb201_traces(seeds=range(62, 92), offset=61), seeds=V005_SEEDS)
    assert out == targets_from_traces(_nb201_traces(seeds=range(62, 92), offset=61))


def test_W_D24_default_seeds_unchanged_v005():
    """W-D24 (§13.19 I-D27: „domyślne zachowanie bez zmian (62–91; istniejące testy W-D14 zielone)”): bez `seeds`
    ślady z seedów 62–91 dają medianę jak dotąd (759,5 − (b − 1)/1000), a ślady z seedów 182–211 → `ValueError`
    (domyślnie nadal 62–91)."""
    from p3net.v006.measure_base import targets_from_traces
    out = targets_from_traces(_nb201_traces(seeds=range(62, 92), offset=61))
    for sp in NB201_SOURCES:
        for b in BUDGETS:
            assert out[sp][b]["igd+"] == pytest.approx(759.5 - (b - 1) / 1000, abs=1e-9), (sp, b)
    with pytest.raises(ValueError):
        targets_from_traces(_nb201_traces())
