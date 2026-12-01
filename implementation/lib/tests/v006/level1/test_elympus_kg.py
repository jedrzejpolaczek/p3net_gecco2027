"""Testy poziomu 1 — `p3net.v006.elympus.P3ELyMPuSV6` (interfejs §2; karta grafu D-G11, §4, §5).

Własności: W-G1, W-G2, W-G3, W-G4, W-G8, W-G14 oraz W z rejestru, na których stoi V0
(G1-V10 leniwa dominacja, G1-V12 / R2-D8 porządek wartości).
Problemy o znanej odpowiedzi: pułapka k-arna (`p3net.problem.synthetic_kary`, prawdziwy VIG z
`true_dependency_graph`) i liniowy konflikt f1 = Σx, f2 = −Σx (brak zależności, FIHC bez ruchów).
Autor: niezależny autor testów (sesja 1), bez wglądu w implementację.
"""

from __future__ import annotations

import ast
import importlib.util
import random

import pytest

from _v006_s1_support import (
    CountingObjective,
    Recorder,
    all_pairs,
    history_key,
    linear_conflict_problem,
    normalize_vig,
    run,
    trap_problem,
)
from p3net.problem.genotype import CategoricalDomain, SearchSpace
from p3net.v005.common import cardinalities
from p3net.v005.elympus import OneOverX, vig_known
from p3net.v005.p3.linkage import FrequencyTable, cluster_distance
from p3net.v006.elympus import P3ELyMPuSV6
from p3net.v006.graph import EMPTY_GRAPH, DomainGraph

BUDGET = 350  # b = 350 we wszystkich ramionach (karta §2)


def _g(e1, e2=None, d=()):
    e1 = frozenset(e1)
    return DomainGraph(edges_f1=e1, edges_f2=frozenset(e1 if e2 is None else e2), definition_edges=frozenset(d))


def _run_v6(space, objective, seed, budget=BUDGET, **kw):
    rec = Recorder()
    m = P3ELyMPuSV6(space, budget, random.Random(seed), observer=rec, **kw)
    state = run(m, objective, budget)
    return m, state, rec


def _log_without_final(m):
    return [e for e in m.mechanism_log if e.get("event") != "final_vig"]


# ---------------------------------------------------------------------------
# W-G1 — graf pusty ⇒ historia KG = historia V0
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("seed", [1, 2, 3])
def test_W_G1_empty_graph_history_equals_v0(seed):
    """W-G1 (D-G5: q = 0 ⇒ k = 0 ⇒ graf pusty; karta §2: V0 = pusty graf): KG z grafem pustym
    (świeżo zbudowany `DomainGraph` bez krawędzi i `EMPTY_GRAPH`) ma tę samą historię i ten sam
    log mechanizmu co V0 (`graph=None`) przy tym samym seedzie."""
    space, f, _ = trap_problem()
    m_v0, s_v0, _ = _run_v6(space, f, seed)
    for graph in (EMPTY_GRAPH, _g(set(), set())):
        m_kg, s_kg, _ = _run_v6(space, f, seed, graph=graph)
        assert history_key(s_kg) == history_key(s_v0)
        assert s_kg.evaluations_used == s_v0.evaluations_used
        assert m_kg.mechanism_log == m_v0.mechanism_log


def test_W_G1_nonempty_graph_is_not_v0():
    """W-G1 (kontrola czułości testu): niepusty graf zmienia przebieg — co najmniej log mechanizmu
    (reguła „VIG pusty” wyłączona od 3. wywołania, W-G4), więc test W-G1 nie przechodzi
    trywialnie dla implementacji ignorującej `graph`."""
    space, f, true_pairs = trap_problem()
    m_v0, s_v0, _ = _run_v6(space, f, 1)
    m_kg, s_kg, _ = _run_v6(space, f, 1, graph=_g(true_pairs))
    assert m_kg.mechanism_log != m_v0.mechanism_log or history_key(s_kg) != history_key(s_v0)


# ---------------------------------------------------------------------------
# W-G2 — krawędzie w vig_known przed 1. FIHC; reszta par z karą +1
# ---------------------------------------------------------------------------

def test_W_G2_known_pairs_at_construction_are_graph_edges():
    """W-G2 (D-G11, G1-T1 (a)): przed 1. wywołaniem FIHC (po konstrukcji) para jest „znana”
    w linkage piramidy dokładnie wtedy, gdy jest krawędzią grafu (dowolnego celu lub z definicji);
    VIG odkrytych zależności jest wtedy pusty (W-E1). V0: żadna para nie jest znana."""
    space, _, _ = trap_problem()
    e1 = {(0, 1), (3, 4)}
    e2 = {(1, 2)}
    d = {(2, 5)}
    m = P3ELyMPuSV6(space, BUDGET, random.Random(5), graph=_g(e1, e2, d))
    union = e1 | e2 | d
    for i, j in all_pairs(space.n):
        assert bool(m.pyramid.known(i, j)) == ((i, j) in union), (i, j)
        assert bool(m.pyramid.known(j, i)) == ((i, j) in union), (j, i)
    m0 = P3ELyMPuSV6(space, BUDGET, random.Random(5))
    assert not any(m0.pyramid.known(i, j) for i, j in all_pairs(space.n))


def test_W_G2_unknown_pairs_get_plus_one_linkage_penalty():
    """W-G2 (D-G11, droga iii; v005 E-4): pary spoza grafu mają odległość w linkage + 1, krawędzie
    grafu bez kary — sprawdzone przez `cluster_distance(..., known=pyramid.known)` z v005."""
    space, f, _ = trap_problem()
    e1 = {(0, 1), (3, 4)}
    m = P3ELyMPuSV6(space, BUDGET, random.Random(5), graph=_g(e1, set()))
    table = FrequencyTable(cardinalities(space))
    rng = random.Random(3)
    for _ in range(25):
        table.add(space.sample_uniform(rng))
    for i, j in all_pairs(space.n):
        diff = (cluster_distance(table, (i,), (j,), known=m.pyramid.known)
                - cluster_distance(table, (i,), (j,)))
        expected = 0.0 if (i, j) in e1 else 1.0
        assert abs(diff - expected) < 1e-9, (i, j, diff)


def test_W_G2_graph_edges_known_at_first_fihc_call():
    """W-G2: w chwili 1. wywołania 1/x (start 1. FIHC) wszystkie krawędzie grafu są znane
    (`pyramid.known`) — odczyt w obserwatorze przy zdarzeniu `oneoverx_call` z call_no = 1."""
    space, f, true_pairs = trap_problem()
    seen = {}
    holder = {}

    def hook(event, payload):
        if event == "oneoverx_call" and payload.get("call_no") == 1 and "known" not in seen:
            m = holder["m"]
            seen["known"] = {p for p in all_pairs(space.n) if m.pyramid.known(*p)}

    rec = Recorder(hook)
    graph = _g(true_pairs)
    m = P3ELyMPuSV6(space, BUDGET, random.Random(2), graph=graph, observer=rec)
    holder["m"] = m
    run(m, f, BUDGET)
    assert "known" in seen
    assert set(true_pairs) <= seen["known"]


def test_W_G2_edges_seeded_into_per_objective_vig():
    """W-G2 / D-G11 („krawędzie bazy w `vig_known` od startu”; G1-2 „graf zasiany”; LyMPuS Tw. 1 —
    fałszywa krawędź kosztuje tylko trafienia; karta §14 D-G11a, odpowiedź Q1-03): krawędzie celu c (w tym
    definition_edges) są wpisane do VIG eLyMPuS tego celu (`elympus[c].vig`, oba kierunki) przed
    1. FIHC; krawędź tylko celu f2 nie trafia do VIG f1."""
    space, _, _ = trap_problem()
    e1, e2, d = {(0, 1)}, {(3, 5)}, {(2, 4)}
    m = P3ELyMPuSV6(space, BUDGET, random.Random(5), graph=_g(e1, e2, d))
    assert normalize_vig(m.elympus[0].vig) == frozenset(e1 | d)
    assert normalize_vig(m.elympus[1].vig) == frozenset(e2 | d)
    for a, b in e1:
        assert b in m.elympus[0].vig[a] and a in m.elympus[0].vig[b]
    known = vig_known(m.elympus)
    for i, j in all_pairs(space.n):
        assert bool(known(i, j)) == ((i, j) in e1 | e2 | d)


# ---------------------------------------------------------------------------
# W-G3 — 1/x identyczne poza regułą „VIG pusty”
# ---------------------------------------------------------------------------

def _replay_one_over_x(rec, vig_sizes):
    """Odtwarza harmonogram v005 `OneOverX` z wejść zalogowanych w zdarzeniach `oneoverx_call`:
    start_call(vig_empty ∧ empty_rule_active); end_call(found = VIG urósł do następnego wywołania,
    repeated_optimum = False). Zwraca listę (oczekiwane, zalogowane) decyzji weryfikacji."""
    calls = rec.of("oneoverx_call")
    oracle = OneOverX()
    out = []
    for idx, p in enumerate(calls):
        expected = oracle.start_call(bool(p["vig_empty"]) and bool(p["empty_rule_active"]))
        out.append((expected, bool(p["verify"])))
        grown = idx + 1 < len(vig_sizes) and vig_sizes[idx + 1] > vig_sizes[idx]
        oracle.end_call(found_dependency=grown, repeated_optimum=False)
    return out


def _run_with_vig_sizes(space, f, seed, **kw):
    sizes = []
    holder = {}

    def hook(event, payload):
        if event == "oneoverx_call":
            m = holder["m"]
            sizes.append(len(normalize_vig(m.elympus[0].vig)) + len(normalize_vig(m.elympus[1].vig)))

    rec = Recorder(hook)
    m = P3ELyMPuSV6(space, BUDGET, random.Random(seed), observer=rec, **kw)
    holder["m"] = m
    state = run(m, f, BUDGET)
    return m, state, rec, sizes


@pytest.mark.parametrize("seed", [1, 2])
def test_W_G3_one_over_x_schedule_same_as_v005_except_empty_rule(seed):
    """W-G3 (D-G11: „weryfikacja 1/x bez zmian jak w publikacji, we wszystkich ramionach”; G1-2):
    na problemie bez zależności (f1 = Σx, f2 = −Σx; 12 zmiennych, 4¹² ≈ 1,7·10⁷ genotypów, więc
    powtórzone optimum lokalne praktycznie niemożliwe) decyzja weryfikacji w każdym wywołaniu =
    decyzja v005 `OneOverX` przy wejściu „VIG pusty ∧ reguła aktywna”. Sprawdzone dla V0 i KG
    (graf z fałszywymi krawędziami); różnica ramion wynika wyłącznie z `empty_rule_active`."""
    space, f = linear_conflict_problem()
    for kw in ({}, {"graph": _g({(0, 1), (2, 3), (5, 9)})}):
        m, state, rec, sizes = _run_with_vig_sizes(space, f, seed, **kw)
        pairs = _replay_one_over_x(rec, sizes)
        assert len(pairs) >= 3
        assert [e for e, _ in pairs] == [v for _, v in pairs], kw


def test_W_G3_v0_rule_always_active_and_verifies_when_vig_empty():
    """W-G3 / W-G4 (v005 Z-E3 reguła 1): w V0 reguła „VIG pusty” jest aktywna w każdym wywołaniu;
    przy pustym VIG każde wywołanie weryfikuje."""
    space, f = linear_conflict_problem()
    m, state, rec = _run_v6(space, f, 3)
    calls = rec.of("oneoverx_call")
    assert len(calls) >= 3
    for p in calls:
        assert p["empty_rule_active"] is True
        if p["vig_empty"]:
            assert p["verify"] is True


def test_W_G3_rll_discovers_only_true_dependencies_with_graph():
    """W-G3 (RLL bez zmian; v005 W-E4): w KG z niepełnym, ale prawdziwym grafem każda krawędź VIG na
    końcu runu jest prawdziwą zależnością pułapki (krawędzie z grafu ∪ odkryte przez RLL)."""
    space, f, true_pairs = trap_problem()
    partial = set(sorted(true_pairs)[:2])
    m, state, rec = _run_v6(space, f, 4, graph=_g(partial))
    final = [e for e in m.mechanism_log if e.get("event") == "final_vig"]
    assert len(final) == 1
    for key in ("vig_f1", "vig_f2"):
        assert normalize_vig(final[0][key]) <= true_pairs


# ---------------------------------------------------------------------------
# W-G4 — reguła „VIG pusty” od 3. wywołania tylko przy niepustym grafie
# ---------------------------------------------------------------------------

def test_W_G4_empty_vig_rule_active_method():
    """W-G4 (D-G11, R2-D15): `empty_vig_rule_active(call_no)` — przy niepustym grafie True dla
    wywołań 1 i 2, False od 3.; przy grafie pustym (V0) zawsze True."""
    space, _, _ = trap_problem()
    kg = P3ELyMPuSV6(space, BUDGET, random.Random(1), graph=_g({(0, 1)}))
    v0 = P3ELyMPuSV6(space, BUDGET, random.Random(1))
    v0e = P3ELyMPuSV6(space, BUDGET, random.Random(1), graph=EMPTY_GRAPH)
    assert kg.empty_vig_rule_active(1) is True
    assert kg.empty_vig_rule_active(2) is True
    for c in (3, 4, 10, 1000):
        assert kg.empty_vig_rule_active(c) is False
    for c in (1, 2, 3, 4, 10, 1000):
        assert v0.empty_vig_rule_active(c) is True
        assert v0e.empty_vig_rule_active(c) is True


def test_W_G4_definition_edge_only_graph_counts_as_nonempty():
    """W-G4 + W-G18: graf z samą krawędzią z definicji (II-Plus) jest niepusty (`is_empty` False),
    więc reguła „VIG pusty” jest wyłączona od 3. wywołania."""
    space, _, _ = trap_problem()
    m = P3ELyMPuSV6(space, BUDGET, random.Random(1), graph=_g(set(), set(), {(0, 5)}))
    assert m.empty_vig_rule_active(2) is True
    assert m.empty_vig_rule_active(3) is False


def test_W_G4_logged_rule_state_matches_call_number():
    """W-G4 (log numeru wywołania): w zdarzeniach `oneoverx_call` numery wywołań to 1, 2, …, N
    bez luk; `empty_rule_active` = `empty_vig_rule_active(call_no)` (KG: False od 3.)."""
    space, f = linear_conflict_problem()
    m, state, rec = _run_v6(space, f, 2, graph=_g({(0, 1)}))
    calls = rec.of("oneoverx_call")
    assert [p["call_no"] for p in calls] == list(range(1, len(calls) + 1))
    assert len(calls) >= 3
    for p in calls:
        assert p["empty_rule_active"] == m.empty_vig_rule_active(p["call_no"])
        assert p["empty_rule_active"] == (p["call_no"] <= 2)


def test_W_G4a_seeded_edges_do_not_count_as_nonempty_vig():
    """W-G4a (karta §14 D-G11a): „VIG pusty” patrzy tylko na zależności odkryte — na problemie bez
    zależności (f1 = Σx, f2 = −Σx) KG z zasianym grafem ma w każdym `oneoverx_call` vig_empty = True,
    choć `elympus[c].vig` zawiera zasiane krawędzie."""
    space, f = linear_conflict_problem()
    graph = _g({(0, 1), (4, 7)})
    m, state, rec = _run_v6(space, f, 2, graph=graph)
    calls = rec.of("oneoverx_call")
    assert len(calls) >= 3
    assert all(p["vig_empty"] is True for p in calls)
    assert normalize_vig(m.elympus[0].vig) >= {(0, 1), (4, 7)}


@pytest.mark.parametrize("seed", [2, 3])
def test_W_G4a_first_two_kg_calls_decide_like_v0(seed):
    """W-G4a (D-G11a, W-G4): w wywołaniach 1–2 decyzja KG o weryfikacji = decyzja V0 przy tych samych
    zależnościach odkrytych. Na problemie bez zależności odkrytych nie ma w żadnym ramieniu, więc
    decyzje wywołań 1–2 KG i V0 są równe (obie: weryfikuj, reguła „VIG pusty” aktywna)."""
    space, f = linear_conflict_problem()
    _, _, rec_v0 = _run_v6(space, f, seed)
    _, _, rec_kg = _run_v6(space, f, seed, graph=_g({(0, 1), (4, 7)}))
    v0 = rec_v0.of("oneoverx_call")[:2]
    kg = rec_kg.of("oneoverx_call")[:2]
    assert [p["verify"] for p in kg] == [p["verify"] for p in v0] == [True, True]
    assert all(p["empty_rule_active"] for p in kg)


def test_W_G4a_vig_empty_flag_equals_no_discovered_dependency():
    """W-G4a (D-G11a): na pułapce z częściowym prawdziwym grafem (RLL odkrywa resztę) flaga vig_empty
    w `oneoverx_call` = brak zależności odkrytych, czyli VIG minus krawędzie zasiane. Odpowiedź Q1-25 (a): jedna flaga dla runu = brak odkrytych zależności w VIG **obu** celów."""
    space, f, true_pairs = trap_problem()
    graph = _g(set(sorted(true_pairs)[:2]))
    discovered = []
    holder = {}

    def hook(event, payload):
        if event == "oneoverx_call":
            m = holder["m"]
            d0 = normalize_vig(m.elympus[0].vig) - graph.edges(0)
            d1 = normalize_vig(m.elympus[1].vig) - graph.edges(1)
            discovered.append(len(d0) + len(d1))

    rec = Recorder(hook)
    m = P3ELyMPuSV6(space, BUDGET, random.Random(4), graph=graph, observer=rec)
    holder["m"] = m
    run(m, f, BUDGET)
    calls = rec.of("oneoverx_call")
    assert len(calls) == len(discovered) >= 3
    for p, n in zip(calls, discovered):
        assert p["vig_empty"] == (n == 0)


# ---------------------------------------------------------------------------
# W-G8 — filtr B poza biegiem metody
# ---------------------------------------------------------------------------

_FILTER_NAMES = {"filter_b_counts", "calibrate_c_quantile", "pair_strength", "noise_level"}


def _referenced_names(module: str) -> set[str]:
    spec = importlib.util.find_spec(module)
    assert spec is not None and spec.origin, module
    with open(spec.origin, encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            names.add(node.id)
        elif isinstance(node, ast.Attribute):
            names.add(node.attr)
        elif isinstance(node, (ast.ImportFrom, ast.Import)):
            for a in node.names:
                names.add(a.name.split(".")[-1])
                if a.asname:
                    names.add(a.asname)
    return names


def test_W_G8_run_code_does_not_reference_filter():
    """W-G8 (D-G4: „działa tylko w pomiarze bazy (ewaluacja w biegu deterministyczna)”; U-4 (3)):
    kod biegu (`p3net.v006.elympus`) nie importuje ani nie odwołuje się do filtra B ani do
    pomiaru siły par (`filter_b_counts`, `calibrate_c_quantile`, `pair_strength`, `noise_level`; R11-E)."""
    assert not (_referenced_names("p3net.v006.elympus") & _FILTER_NAMES)


def test_W_G8_run_does_not_call_filter(monkeypatch):
    """W-G8: bieg KG (graf niepusty) i V0 nie wywołuje funkcji filtra ani pomiaru — podmiana ich
    w `p3net.v006.graph` na funkcje rzucające wyjątek nie zmienia przebiegu."""
    import p3net.v006.graph as graph_mod

    def boom(*a, **k):
        raise AssertionError("filtr B / pomiar D wywołany w biegu metody")

    space, f, true_pairs = trap_problem()
    _, ref, _ = _run_v6(space, f, 6, graph=_g(true_pairs))
    for name in _FILTER_NAMES:
        monkeypatch.setattr(graph_mod, name, boom)
    _, got, _ = _run_v6(space, f, 6, graph=_g(true_pairs))
    _run_v6(space, f, 6)
    assert history_key(got) == history_key(ref)


# ---------------------------------------------------------------------------
# W-G14 — pomiar cieniowy
# ---------------------------------------------------------------------------
# Interfejs §10 I-S8 (odpowiedź Q1-13): prawdziwa wartość z `shadow_objective`, wymaganego przy shadow ≠ "off".

def _run_shadow(space, f, seed, shadow, graph):
    rec = Recorder()
    shadow_f = CountingObjective(f)
    kw = {} if shadow == "off" else {"shadow": shadow, "shadow_objective": shadow_f}
    m = P3ELyMPuSV6(space, BUDGET, random.Random(seed), graph=graph, observer=rec, **kw)
    main_f = CountingObjective(f)
    state = run(m, main_f, BUDGET)
    return m, state, rec, main_f, shadow_f


@pytest.mark.parametrize("shadow", ["all", "first100"])
def test_W_G14_shadow_does_not_change_history(shadow):
    """W-G14 (R2-D11 W: „historia z pomiarem = historia bez niego”): pomiar cieniowy poza budżetem
    i cache — ta sama historia, ta sama liczba ewaluacji i ta sama liczba wywołań funkcji celu
    przez Runner co przy shadow = "off"; wywołania cieniowe idą tylko do osobnej funkcji."""
    space, f = linear_conflict_problem()
    graph = _g({(0, 1), (2, 3)})
    _, s_off, _, main_off, _ = _run_shadow(space, f, 7, "off", graph)
    m, s_on, rec, main_on, shadow_f = _run_shadow(space, f, 7, shadow, graph)
    assert history_key(s_on) == history_key(s_off)
    assert s_on.evaluations_used == s_off.evaluations_used
    assert main_on.calls == main_off.calls
    checks = rec.of("shadow_check")
    assert len(checks) > 0
    assert shadow_f.calls >= 1


def test_W_G14_first100_scope_and_all_scope():
    """W-G14 (R2-D11 po b-1: JAHS — ewaluacje 1–100; tablice i II-Plus — cały run): w trybie
    "first100" każde `shadow_check` pada, zanim zalogowano > 100 ewaluacji; w trybie "all" są też
    sprawdzenia po 100. ewaluacji (KG na problemie liniowym odpowiada z pamięci przez cały run)."""
    space, f = linear_conflict_problem()
    graph = _g({(0, 1), (2, 3)})

    def evals_before_each_check(m):
        n, out = 0, []
        for e in m.mechanism_log:
            if e.get("event") == "evaluation":
                n += 1
            elif e.get("event") == "shadow_check":
                out.append(n)
        return out

    m100, *_ = _run_shadow(space, f, 8, "first100", graph)
    mall, *_ = _run_shadow(space, f, 8, "all", graph)
    b100 = evals_before_each_check(m100)
    ball = evals_before_each_check(mall)
    assert b100 and max(b100) <= 100
    assert ball and max(ball) > 100


def test_W_G14_shadow_answers_correct_under_full_true_graph():
    """W-G14 + LyMPuS Tw. 1 (v005 E5): przy grafie ⊇ prawdziwy VIG (pułapka, oba cele na tych
    samych blokach) każda odpowiedź z pamięci bez weryfikacji jest poprawna:
    `answer_from_memory == true_answer` we wszystkich `shadow_check`."""
    space, f, true_pairs = trap_problem()
    m, state, rec, *_ = _run_shadow(space, f, 9, "all", _g(true_pairs))
    checks = rec.of("shadow_check")
    assert checks
    for p in checks:
        assert set(p) >= {"genotype", "answer_from_memory", "true_answer"}
        assert p["answer_from_memory"] == p["true_answer"]


def test_W_G14_shadow_flag_in_config():
    """W-G14 („zakres JAHS 1–100 z flagą”; interfejs §8: rekord runu ma pole `shadow`): tryb
    pomiaru cieniowego jest w `config()` metody (klucz "shadow")."""
    space, f = linear_conflict_problem()
    for mode in ("off", "all", "first100"):
        kw = {} if mode == "off" else {"shadow_objective": f}
        m = P3ELyMPuSV6(space, BUDGET, random.Random(1), shadow=mode, **kw)
        assert m.config()["shadow"] == mode


@pytest.mark.parametrize("mode", ["all", "first100"])
def test_W_G14_shadow_requires_shadow_objective(mode):
    """W-G14 (interfejs §10 I-S8): shadow ≠ "off" bez `shadow_objective` → ValueError (pomiar nie może
    po cichu iść przez budżet ani zostać pominięty)."""
    space, f = linear_conflict_problem()
    with pytest.raises(ValueError):
        P3ELyMPuSV6(space, BUDGET, random.Random(1), shadow=mode)


# ---------------------------------------------------------------------------
# V0: leniwa dominacja (G1-V10, R2-D7) i porządek wartości (G1-V12, R2-D8)
# ---------------------------------------------------------------------------

def test_G1_V10_lazy_skip_only_in_unverified_calls():
    """G1-V10 / karta §4 („f1 pomijane tylko, gdy odpowiedź o f2 z pamięci bez weryfikacji”): każde
    zdarzenie `lazy_skip` występuje w wywołaniu FIHC, którego `oneoverx_call` miało verify = False."""
    space, f = linear_conflict_problem()
    for kw in ({}, {"graph": _g({(0, 1), (2, 3)})}):
        m, state, rec = _run_v6(space, f, 10, **kw)
        current_verify = None
        for event, payload in rec.events:
            if event == "oneoverx_call":
                current_verify = payload["verify"]
            elif event == "lazy_skip":
                assert current_verify is False


@pytest.mark.parametrize("seed", [1, 2])
def test_G1_V12_value_order_irrelevant_for_binary_variables(seed):
    """G1-V12 / R2-D8 (v005 W-E7b: dla k = 2 zachowanie jak w kodzie binarnym): przy zmiennych
    binarnych pełny porządek par wartości i porządek v005 (odniesienie = pierwsza wartość poprawna)
    to to samo porównanie, więc V0 i V0-v005-order mają tę samą historię (odpowiedź Q1-21: wymaganie,
    łącznie z identycznym zużyciem RNG)."""
    space = SearchSpace(domains=tuple(CategoricalDomain(values=(0, 1)) for _ in range(8)))

    def f(g):
        x = g.values
        # dwie pułapki rzędu 4 (f1) i suma ważona (f2)
        def trap(b):
            u = sum(b)
            return 4.0 if u == 4 else 3.0 - u
        return (-(trap(x[:4]) + trap(x[4:])), float(sum((i + 1) * v for i, v in enumerate(x))))

    _, a, _ = _run_v6(space, f, seed, value_order="full")
    _, b, _ = _run_v6(space, f, seed, value_order="v005")
    assert history_key(a) == history_key(b)
