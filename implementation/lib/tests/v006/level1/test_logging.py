"""Testy poziomu 1 — logi i miary obiecane w kartach (interfejs §2 „Zdarzenia obserwatora”, §8; Z-4).

Własności: W-G21 (log mechanizmu od pierwszego runu każdego ramienia), W-G4 (numer wywołania
każdej ewaluacji), karta §5 „Log mechanizmu” (G1-T7, G1-V19, R2-D15, G1-O8) oraz Z-4 / `CLAUDE.md` §3
(„miary obiecane w karcie logowane od pierwszego runu”).
Autor: niezależny autor testów (sesja 1), bez wglądu w implementację.
"""

from __future__ import annotations

import random

import pytest

from _v006_s1_support import (
    NB201_DATASET,
    NB201_SPACE_NAME,
    Recorder,
    base_strengths,
    all_pairs,
    history_key,
    linear_conflict_problem,
    normalize_vig,
    run,
    trap_problem,
    NB201_N_VARS,
)
from p3net.v006.elympus import P3ELyMPuSV6
from p3net.v006.graph import DomainGraph

BUDGET = 350
_KNOWN_EVENTS = {"evaluation", "oneoverx_call", "lazy_skip", "shadow_check", "final_vig"}


def _g(e1, e2=None):
    e1 = frozenset(e1)
    return DomainGraph(edges_f1=e1, edges_f2=frozenset(e1 if e2 is None else e2))


def _run(space, f, seed, **kw):
    rec = Recorder()
    m = P3ELyMPuSV6(space, BUDGET, random.Random(seed), observer=rec, **kw)
    state = run(m, f, BUDGET)
    return m, state, rec


def _variants():
    space, f, true_pairs = trap_problem()
    return [("V0", space, f, {}), ("V0-v005-order", space, f, {"value_order": "v005"}),
            ("KG", space, f, {"graph": _g(true_pairs)}),
            ("KG-false-edges", space, f, {"graph": _g({(0, 3), (2, 5)})})]


# ---------------------------------------------------------------------------
# W-G21 — log mechanizmu od pierwszego runu
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("name,space,f,kw", _variants(), ids=lambda v: v if isinstance(v, str) else "")
def test_W_G21_mechanism_log_present_from_first_run(name, space, f, kw):
    """W-G21 (karta §5: log mechanizmu od pierwszego runu; G1-T7, R2-D15): już w pierwszym runie
    instancji metody `mechanism_log` zawiera zdarzenia `evaluation` i `oneoverx_call`, a ostatni wpis to
    `{"event": "final_vig", "vig_f1", "vig_f2"}` (G1-O8)."""
    m, state, rec = _run(space, f, 1, **kw)
    log = m.mechanism_log
    assert isinstance(log, list) and log
    names = [e["event"] for e in log]
    assert "evaluation" in names and "oneoverx_call" in names
    assert set(names) <= _KNOWN_EVENTS, set(names) - _KNOWN_EVENTS
    assert names[-1] == "final_vig" and names.count("final_vig") == 1
    assert {"vig_f1", "vig_f2"} <= set(log[-1])


@pytest.mark.parametrize("name,space,f,kw", _variants(), ids=lambda v: v if isinstance(v, str) else "")
def test_W_G21_log_equals_observer_stream(name, space, f, kw):
    """W-G21 / interfejs §2 („`mechanism_log` = te same zdarzenia w kolejności”): log bez końcowego
    `final_vig` = strumień zdarzeń v006 obserwatora (nazwa + ładunek), w tej samej kolejności."""
    m, state, rec = _run(space, f, 2, **kw)
    stream = [(e, p) for e, p in rec.events if e in _KNOWN_EVENTS - {"final_vig"}]
    log = [e for e in m.mechanism_log if e["event"] != "final_vig"]
    assert len(log) == len(stream)
    for entry, (event, payload) in zip(log, stream):
        assert entry["event"] == event
        for key, value in payload.items():
            assert entry[key] == value, (event, key)


@pytest.mark.parametrize("name,space,f,kw", _variants(), ids=lambda v: v if isinstance(v, str) else "")
def test_W_G21_evaluation_events_match_history(name, space, f, kw):
    """W-G21 (karta §5: źródło każdej ewaluacji FIHC / RLL / mixing; interfejs §2: `evaluation` po każdej
    prawdziwej ewaluacji): liczba zdarzeń `evaluation` = liczba ewaluacji runu, genotypy i cele
    w kolejności historii; source ∈ {init, fihc, rll, mixing} (§11.4 I-L1); `verified` typu bool."""
    m, state, rec = _run(space, f, 3, **kw)
    evals = [e for e in m.mechanism_log if e["event"] == "evaluation"]
    assert len(evals) == state.evaluations_used == len(state.history)
    for e, obs in zip(evals, state.history):
        assert tuple(e["genotype"].values) == tuple(obs.genotype.values)
        assert tuple(e["objectives"]) == tuple(obs.objectives)
        assert e["source"] in {"init", "fihc", "rll", "mixing"}  # I-L1 (§11.4)
        assert isinstance(e["verified"], bool)
    assert {e["source"] for e in evals} >= {"fihc", "mixing"}


def test_W_G21_rll_evaluations_logged_on_trap():
    """W-G21 (karta §5: liczba ewaluacji RLL): na pułapce bez grafu V0 odkrywa zależności (RecursiveLL),
    więc w logu są ewaluacje ze źródłem "rll", a końcowy VIG (final_vig) jest niepusty i ⊆ prawdziwy VIG
    (v005 W-E4)."""
    space, f, true_pairs = trap_problem()
    found = False
    for seed in (1, 2, 3, 4, 5):
        m, state, rec = _run(space, f, seed)
        final = m.mechanism_log[-1]
        vig = normalize_vig(final["vig_f1"]) | normalize_vig(final["vig_f2"])
        assert vig <= true_pairs
        if vig and any(e["event"] == "evaluation" and e["source"] == "rll" for e in m.mechanism_log):
            found = True
    assert found


def test_W_G21_final_vig_matches_method_state():
    """W-G21 / G1-O8 (końcowy VIG logowany w runach): `final_vig` = VIG obu instancji eLyMPuS po runie
    (`elympus[0].vig` dla f1, `elympus[1].vig` dla f2)."""
    space, f, true_pairs = trap_problem()
    m, state, rec = _run(space, f, 4, graph=_g(set(sorted(true_pairs)[:2])))
    final = m.mechanism_log[-1]
    assert normalize_vig(final["vig_f1"]) == normalize_vig(m.elympus[0].vig)
    assert normalize_vig(final["vig_f2"]) == normalize_vig(m.elympus[1].vig)


# ---------------------------------------------------------------------------
# W-G4 — numer wywołania każdej ewaluacji
# ---------------------------------------------------------------------------

def test_W_G4_every_evaluation_has_call_number():
    """W-G4 / R2-D15 W („log zawiera numer wywołania każdej ewaluacji”): każda ewaluacja ma `call_no`
    (int); dla FIHC i RLL = numer bieżącego wywołania 1/x (ostatnie `oneoverx_call` przed nią);
    numery nie maleją (odpowiedź Q1-19: ewaluacja mieszania dostaje numer ostatniego wywołania 1/x)."""
    space, f, true_pairs = trap_problem()
    m, state, rec = _run(space, f, 5, graph=_g(set(sorted(true_pairs)[:2])))
    current = 0
    last = 0
    for e in m.mechanism_log:
        if e["event"] == "oneoverx_call":
            current = e["call_no"]
        elif e["event"] == "evaluation":
            assert isinstance(e["call_no"], int)
            if e["source"] == "init":       # I-L1: losowy start, call_no = 0 (poza ciągiem niemalejącym)
                assert e["call_no"] == 0
                continue
            assert e["call_no"] >= last
            last = e["call_no"]
            if e["source"] in {"fihc", "rll"}:
                assert e["call_no"] == current


# ---------------------------------------------------------------------------
# Z-4 — log nie zmienia przebiegu; konfiguracja z seedem
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("seed", [1, 2])
def test_Z4_observer_does_not_change_history(seed):
    """Z-4 / v005 Q-02 (obserwator synchronicznie po rozstrzygnięciu kroku) i A2 W („log nie zmienia
    historii, wpisów, VIG, RLL, budżetu ani stanu RNG”): run z obserwatorem = run bez obserwatora
    (historia, VIG, log mechanizmu)."""
    space, f, true_pairs = trap_problem()
    graph = _g(set(sorted(true_pairs)[:3]))
    a = P3ELyMPuSV6(space, BUDGET, random.Random(seed), graph=graph)
    sa = run(a, f, BUDGET)
    b, sb, _ = _run(space, f, seed, graph=graph)
    assert history_key(sa) == history_key(sb)
    assert a.mechanism_log == b.mechanism_log
    assert normalize_vig(a.elympus[0].vig) == normalize_vig(b.elympus[0].vig)
    assert normalize_vig(a.elympus[1].vig) == normalize_vig(b.elympus[1].vig)


def test_Z4_method_config_has_seed():
    """Interfejs §0 (metody v006: `.config() -> dict` z kluczem `seed`)."""
    space, f = linear_conflict_problem()
    for kw in ({}, {"graph": _g({(0, 1)})}, {"value_order": "v005"}):
        cfg = P3ELyMPuSV6(space, BUDGET, random.Random(3), **kw).config()
        assert isinstance(cfg, dict) and "seed" in cfg


def test_W_G21_every_elympus_arm_logs_via_build_method():
    """W-G21 („log mechanizmu obecny od pierwszego runu każdego ramienia”): każda metoda zbudowana
    przez `build_method` dla ramion eLyMPuS ma niepusty `mechanism_log` z końcowym `final_vig` po
    pierwszym runie (odpowiedź Q1-17: W-G21 dotyczy 7 ramion eLyMPuS; MO-LS bez logu mechanizmu)."""
    from p3net.v006.arms import arm_config, build_method
    space, f, _ = trap_problem()
    base = {p: 0.9 - 0.07 * r for r, p in enumerate(all_pairs(NB201_N_VARS)[:10])}
    for arm in ("V0", "V0-v005-order", "KG", "KG-random", "weak", "bad", "oracle-KG"):
        cfg = arm_config(arm, NB201_SPACE_NAME, dataset=NB201_DATASET, q_star=50, q_r_star=20, seed=122,
                         base_strengths=base_strengths(base))
        m = build_method(cfg, space, random.Random(122), shadow_objective=f)  # I1-01 (→ T1): ramię eLyMPuS z shadow ≠ "off" wymaga shadow_objective
        run(m, f, BUDGET)
        assert m.mechanism_log and m.mechanism_log[-1]["event"] == "final_vig", arm


# ---------------------------------------------------------------------------
# final_vig: licznik duplikatów funkcjonalnych (I-S13, R2-D14)
# ---------------------------------------------------------------------------

def test_I_S13_final_vig_functional_duplicates_none_outside_iiplus():
    """I-S13 (odpowiedź Q1-20): wpis `final_vig` ma klucz "functional_duplicates"; poza II-Plus = None."""
    space, f, _ = trap_problem()
    for kw in ({}, {"graph": _g({(0, 1)})}):
        m, state, rec = _run(space, f, 1, **kw)
        final = m.mechanism_log[-1]
        assert "functional_duplicates" in final
        assert final["functional_duplicates"] is None


# ---------------------------------------------------------------------------
# Rekord runu v006 (§8; I-S10)
# ---------------------------------------------------------------------------

def _arm_cfg(arm, seed=122):
    from p3net.v006.arms import arm_config
    base = {p: 0.9 - 0.07 * r for r, p in enumerate(all_pairs(NB201_N_VARS)[:10])}
    return arm_config(arm, NB201_SPACE_NAME, dataset=NB201_DATASET, q_star=50, q_r_star=20, seed=seed,
                      base_strengths=base_strengths(base))


@pytest.mark.parametrize("arm", ["V0", "KG", "weak"])
def test_Z4_run_record_v006_fields_elympus_arms(arm):
    """§8 (Z-4) + I-S10: rekord runu ramienia eLyMPuS ma pola v006 od pierwszego runu: `arm` = nazwa
    ramienia, `graph_hash` = `graph_hash(config["graph"])`, `mechanism_log` = log metody."""
    from p3net.v006.arms import build_method, graph_hash, run_record
    space, f, _ = trap_problem()
    cfg = _arm_cfg(arm)
    m = build_method(cfg, space, random.Random(122), shadow_objective=f)  # I1-01 (→ T1): ramię eLyMPuS z shadow ≠ "off" wymaga shadow_objective
    state = run(m, f, BUDGET)
    rec = run_record(cfg, m, state)
    assert rec["arm"] == arm
    assert rec["graph_hash"] == graph_hash(cfg["graph"])
    assert rec["mechanism_log"] == m.mechanism_log


def test_Z4_run_record_shadow_field_when_enabled():
    """§8: rekord runu zawiera `shadow` (tryb), gdy pomiar cieniowy jest włączony (I-S8)."""
    from p3net.v006.arms import run_record
    space, f = linear_conflict_problem()
    m = P3ELyMPuSV6(space, BUDGET, random.Random(1), graph=_g({(0, 1)}), shadow="all", shadow_objective=f)
    state = run(m, f, BUDGET)
    rec = run_record({"arm": "KG", "graph": _g({(0, 1)}), "seed": 1, "space": "NB201", "budget": BUDGET},
                     m, state)
    assert rec["shadow"] == "all"


def test_Z4_run_record_mols_without_mechanism_log():
    """Odpowiedź Q1-17: MO-LS = rekord runu v005 + pola v006 §8, bez logu mechanizmu. Odpowiedź Q1-33 (a): klucz `mechanism_log` = None (pole jest, wartość pusta); `arm` = "MO-LS",
    `graph_hash` = hash grafu pustego."""
    from p3net.v006.arms import build_method, graph_hash, run_record
    space, f, _ = trap_problem()
    cfg = _arm_cfg("MO-LS")
    m = build_method(cfg, space, random.Random(122))
    state = run(m, f, BUDGET)
    rec = run_record(cfg, m, state)
    assert rec["arm"] == "MO-LS"
    assert rec["mechanism_log"] is None
    assert rec["graph_hash"] == graph_hash(None)


# ---------------------------------------------------------------------------
# I-L1 — źródło "init" (losowy start), §11.4
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("graph", [None, frozenset({(0, 1)})])
def test_I_L1_random_start_logged_as_init(graph):
    """§11.4 I-L1 (odpowiedź I1-04; G1-T7: źródło każdej ewaluacji): ewaluacja losowego startu ma
    `source = "init"`, `call_no = 0`, `verified = False`. Pierwsza ewaluacja runu to start; w runie są
    zarówno starty, jak i ewaluacje FIHC (start nie jest liczony jako FIHC)."""
    space, f, _ = trap_problem()
    kw = {} if graph is None else {"graph": _g(graph)}
    m, state, rec = _run(space, f, 6, **kw)
    evals = [e for e in m.mechanism_log if e["event"] == "evaluation"]
    assert evals[0]["source"] == "init"
    inits = [e for e in evals if e["source"] == "init"]
    assert inits
    for e in inits:
        assert e["call_no"] == 0
        assert e["verified"] is False
    assert {e["source"] for e in evals} >= {"init", "fihc"}


# ---------------------------------------------------------------------------
# I-L2 — functional_key w run_record (R2-D14, I-S13), §11.4
# ---------------------------------------------------------------------------

def _drop_last(g):
    """Klucz funkcjonalny testu: genotypy różniące się tylko ostatnią współrzędną są „tą samą funkcją”."""
    return tuple(g.values[:-1])


def test_I_L2_method_log_functional_duplicates_none():
    """§11.4 I-L2: w logu metody `final_vig["functional_duplicates"]` jest None — licznik liczy `run_record`."""
    space, f, _ = trap_problem()
    m, state, rec = _run(space, f, 2, graph=_g({(0, 1)}))
    assert m.mechanism_log[-1]["functional_duplicates"] is None


def test_I_L2_run_record_without_functional_key_none():
    """§11.4 I-L2: `run_record(..., functional_key=None)` — licznik duplikatów = None (poza II-Plus)."""
    from p3net.v006.arms import run_record
    space, f, _ = trap_problem()
    cfg = _arm_cfg("KG")
    from p3net.v006.arms import build_method
    m = build_method(cfg, space, random.Random(122), shadow_objective=f)
    state = run(m, f, BUDGET)
    rec = run_record(cfg, m, state)
    assert rec["final_vig"]["functional_duplicates"] is None   # miejsce: odpowiedź Q1-40, §11.5 I-L2


def test_I_L2_run_record_counts_functional_duplicates():
    """§11.4 I-L2 / §11.5 I-L2 / R2-D14 („log zawiera liczbę duplikatów”; odpowiedź Q1-40 (a)): licznik = liczba
    ewaluacji, których klucz funkcjonalny wystąpił już wcześniej w historii runu (= len(historia) − liczba różnych
    kluczy), w `run_record(...)["final_vig"]["functional_duplicates"]`; log metody bez zmian (None). Klucz testowy
    `_drop_last` jest syntetyczny — `run_record` przyjmuje dowolny `functional_key`."""
    from p3net.v006.arms import build_method, run_record
    space, f, _ = trap_problem()
    cfg = _arm_cfg("KG")
    m = build_method(cfg, space, random.Random(122), shadow_objective=f)
    state = run(m, f, BUDGET)
    keys = [_drop_last(o.genotype) for o in state.history]
    expected = len(keys) - len(set(keys))
    assert expected > 0      # kontrola: przy 6 zmiennych o 5 wartościach i 350 ewaluacjach duplikaty występują
    rec = run_record(cfg, m, state, functional_key=_drop_last)
    assert rec["final_vig"]["functional_duplicates"] == expected
    assert m.mechanism_log[-1]["functional_duplicates"] is None
