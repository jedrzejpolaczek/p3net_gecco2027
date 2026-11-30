"""Testy poziomu 1 — runda G4d, ramiona i rekordy (interfejs §13.1 I-D7, §13.3 I-D12, §13.4 I-D13; rejestr G1 R4 S17,
S20, S22; karta grafu §14 „Ramiona eksploracyjne KG-f1, KG-f2”).

Własności: W-D7 (część arms), W-D12, W-D13 (listy kontekstów, measure_source).
Autor: niezależny autor testów (sesja 1), bez wglądu w implementację. Dane: wyłącznie problemy syntetyczne.
"""

from __future__ import annotations

import random

import pytest

from _v006_s1_support import (
    NB201_DATASET,
    NB201_N_VARS,
    NB201_SPACE_NAME,
    all_pairs,
    base_strengths,
    run,
    trap_problem,
)
from p3net.v006.arms import arm_config, build_method, run_record
from p3net.v006.graph import top_k_edges

SEED = 122
Q_STAR = 50


def _bases():
    """Siły f1 i f2 różne (różne top-k), |P⁺| = 10 na cel."""
    pairs = all_pairs(NB201_N_VARS)
    f1 = {p: v for p, v in zip(pairs, [0.9 - 0.07 * r for r in range(10)] + [0.0] * 5)}
    f2 = {p: v for p, v in zip(reversed(pairs), [0.9 - 0.07 * r for r in range(10)] + [0.0] * 5)}
    return f1, f2


def _cfg(arm, *, space=NB201_SPACE_NAME, dataset=NB201_DATASET, seed=SEED):
    f1, f2 = _bases()
    return arm_config(arm, space, dataset=dataset, q_star=Q_STAR, q_r_star=20, seed=seed,
                      base_strengths=base_strengths(f1, f2))


# ---------------------------------------------------------------------------
# W-D7 — KG-f1 / KG-f2
# ---------------------------------------------------------------------------

def test_W_D7_exploratory_arms_constant_and_arms_unchanged():
    """W-D7 (odpowiedź Q1-47 (i) (b), §13.8): `EXPLORATORY_ARMS = ("KG-f1", "KG-f2")`; `ARMS` bez zmian (8 ramion,
    bez KG-f1 / KG-f2 — poza rodzinami H1′ / H2′)."""
    from p3net.v006.arms import ARMS, EXPLORATORY_ARMS
    assert tuple(EXPLORATORY_ARMS) == ("KG-f1", "KG-f2")
    assert tuple(ARMS) == ("V0", "V0-v005-order", "KG", "KG-random", "weak", "bad", "oracle-KG", "MO-LS")
    assert not set(EXPLORATORY_ARMS) & set(ARMS)


def test_W_D7_kg_f1_graph_only_for_f1():
    """W-D7 — R4 S22 (decyzja autora 2026-11-28), I-D7: „KG-f1”: graf KG tylko dla f1, drugi cel pusty (jak V0).
    Krawędzie f1 = top q* sił f1 (= krawędzie f1 ramienia KG), krawędzie f2 = ∅."""
    f1, _ = _bases()
    g = _cfg("KG-f1")["graph"]
    assert g.edges_f1 == top_k_edges(f1, Q_STAR) == _cfg("KG")["graph"].edges_f1
    assert g.edges_f2 == frozenset()
    assert g.edges(1) == frozenset()


def test_W_D7_kg_f2_graph_only_for_f2():
    """W-D7 (I-D7): „KG-f2”: krawędzie f2 = krawędzie f2 ramienia KG (top q* sił f2), krawędzie f1 = ∅."""
    _, f2 = _bases()
    g = _cfg("KG-f2")["graph"]
    assert g.edges_f2 == top_k_edges(f2, Q_STAR) == _cfg("KG")["graph"].edges_f2
    assert g.edges_f1 == frozenset()
    assert g.edges(0) == frozenset()


@pytest.mark.parametrize("arm", ["KG-f1", "KG-f2"])
def test_W_D7_single_objective_arms_differ_from_kg_only_in_graph(arm):
    """W-D7 (karta §14: „KG z grafem tylko dla jednego celu”): konfiguracja różni się od KG wyłącznie kluczem
    "graph" (poza nazwą ramienia) — ten sam budżet 350, seed, porządek wartości, tryb cienia."""
    kg, cfg = _cfg("KG"), _cfg(arm)
    diff = {k for k in set(kg) | set(cfg) if kg.get(k, object()) != cfg.get(k, object())}
    assert diff - {"arm"} == {"graph"}
    assert cfg["arm"] == arm and cfg["budget"] == 350


@pytest.mark.parametrize("arm", ["KG-f1", "KG-f2"])
@pytest.mark.parametrize("space,dataset", [
    ("NB201", "cifar100"), ("NB201", "ImageNet16-120"), ("JAHS-Bench-201", "cifar10"),
    ("FCNet", "protein"), ("NAS-HPO-Bench-II", "cifar10"), ("NAS-HPO-Bench-II-Plus", "cifar10")])
def test_W_D7_single_objective_arms_only_on_nb201_cifar10_valid(arm, space, dataset):
    """W-D7 („tylko NB201/cifar10-valid”, R4 S22; odpowiedź Q1-47 (ii) (a)): `arm_config` odmawia (`ValueError`)
    KG-f1 / KG-f2 na każdej innej instancji; kontrola: NB201/cifar10-valid przyjęte."""
    with pytest.raises(ValueError):
        _cfg(arm, space=space, dataset=dataset)
    assert _cfg(arm)["dataset"] == NB201_DATASET


# ---------------------------------------------------------------------------
# W-D12 — prefix_record(b = 100) = run przy b = 100 (I-D12, G1-V3; odpowiedzi Q1-49 (b), Q1-56 (b), §13.9)
# ---------------------------------------------------------------------------
# Plik runu (§13.9, Q1-56 (b); §13.10, Q1-60): {"history": [{"genotype", "objectives"}, …], "budget",
# "evaluations_used", "v006": run_record(...)}; pola `budget` / `evaluations_used` najwyższego poziomu jak w pliku v005
# (`run_experiment.py:564-566` wg §13.10); śladów wskaźników w pliku nie ma. Plik budujemy sami z `RunState.history`
# — `prefix_record` tylko przycina. Pola końca runu najwyższego poziomu (§13.13, I1-13 (b): `diagnostics`, `resources`,
# `evaluation_metrics`) dostają w atrapie wartości ≠ None, żeby test ich wyzerowania coś sprawdzał.

def _run_file(cfg, method, state):
    history = [{"genotype": list(o.genotype.values), "objectives": list(o.objectives)} for o in state.history]
    return {"history": history, "budget": cfg["budget"], "evaluations_used": len(history),
            "diagnostics": {"x": 1}, "resources": {"seconds": 1.0}, "evaluation_metrics": {"hv": 0.5},
            "v006": run_record(cfg, method, state)}


def _records(arm):
    from p3net.v006.arms import prefix_record
    space, f, _ = trap_problem()
    cfg = _cfg(arm)
    m350 = build_method(cfg, space, random.Random(SEED), shadow_objective=f)
    file350 = _run_file(cfg, m350, run(m350, f, 350))
    cfg100 = dict(cfg, budget=100)
    m100 = build_method(cfg100, space, random.Random(SEED), shadow_objective=f)
    file100 = _run_file(cfg100, m100, run(m100, f, 100))
    return file350, prefix_record(file350, b=100), file100


def _evaluations(rec):
    return [e for e in rec["v006"]["mechanism_log"] if e.get("event") == "evaluation"]


@pytest.mark.parametrize("arm", ["V0", "KG", "KG-random"])
def test_W_D12_prefix_record_evaluations_equal_run_at_b100(arm):
    """W-D12 (I-D12; własność prefiksu G1-V3; odpowiedź Q1-49 (b), §13.9): zdarzenia `evaluation` rekordu prefiksu
    = pierwsze 100 zdarzeń runu b = 350 = zdarzenia `evaluation` runu tego samego ramienia i seeda przy b = 100.
    Warunek §13.9 (NIESPRAWDZONE w odpowiedzi, „I1 sprawdza”): liczba zdarzeń `evaluation` = `evaluations_used`."""
    file350, pre, file100 = _records(arm)
    assert len(_evaluations(file350)) == file350["v006"]["evaluations_used"] == 350
    assert len(_evaluations(pre)) == 100
    assert _evaluations(pre) == _evaluations(file350)[:100] == _evaluations(file100)


def test_W_D12_prefix_record_log_cut_before_101st_evaluation():
    """W-D12 (§13.9: `mechanism_log` przycięty „do zdarzenia przed 101. zdarzeniem `evaluation`”): log prefiksu =
    log runu b = 350 do indeksu 101. zdarzenia `evaluation` (wyłącznie), razem ze zdarzeniami innymi niż `evaluation`
    sprzed niego."""
    file350, pre, _ = _records("KG")
    log = file350["v006"]["mechanism_log"]
    idx = [n for n, e in enumerate(log) if e.get("event") == "evaluation"][100]
    assert pre["v006"]["mechanism_log"] == log[:idx]


def test_W_D12_prefix_record_history_equal_run_at_b100_and_no_traces():
    """W-D12 (Q1-49 (b) + Q1-56 (b): `"history"` najwyższego poziomu przycięta do 100; śladów w pliku nie ma):
    historia prefiksu = `history[:100]` runu b = 350 = historia runu b = 100; brak klucza `"traces"`; wejście bez
    zmian (nadal 350 wpisów)."""
    file350, pre, file100 = _records("KG")
    assert pre["history"] == file350["history"][:100] == file100["history"]
    assert len(file350["history"]) == 350
    assert "traces" not in pre and "traces" not in pre["v006"]


def test_W_D12_prefix_record_budget_fields_and_end_of_run_fields():
    """W-D12 (Q1-49 (b); §13.9: pola rekordu v006 pod `"v006"`; §13.10, Q1-60: także `budget` i `evaluations_used`
    najwyższego poziomu = 100; §13.13, I1-13 (b): wszystkie pola końca runu `None`): `budget = 100`,
    `evaluations_used = 100` w obu miejscach; `None` na najwyższym poziomie: `diagnostics`, `resources`,
    `evaluation_metrics`; w `"v006"`: `final_vig`, `stop_reason`, `diagnostics`, `shadow_evaluations`,
    `shadow_checks`. Kontrola: w rekordzie b = 350 pola najwyższego poziomu nie są `None` (atrapa)."""
    file350, pre, _ = _records("KG")
    assert pre["budget"] == 100
    assert pre["evaluations_used"] == 100
    for key in ("diagnostics", "resources", "evaluation_metrics"):
        assert file350[key] is not None, key
        assert pre[key] is None, key
    rec = pre["v006"]
    assert rec["budget"] == 100
    assert rec["evaluations_used"] == 100
    for key in ("final_vig", "stop_reason", "diagnostics", "shadow_evaluations", "shadow_checks"):
        assert key in rec and rec[key] is None, key


def test_W_D12_prefix_record_prefix_of_field():
    """W-D12 (Q1-49 (b): `"prefix_of": 350`; Q1-60 (a), §13.10: `pre["v006"]["prefix_of"] = 350`)."""
    _, pre, _ = _records("KG")
    assert pre["v006"]["prefix_of"] == 350


# ---------------------------------------------------------------------------
# W-D13 — listy kontekstów (I-D13, R4 S20)
# ---------------------------------------------------------------------------

def test_W_D13_context_lists_deterministic_at_seed():
    """W-D13 (I-D13: `context_lists(space, n, *, seed)`; R4 S20: seed i generator list zapisane w G6a): ten sam
    seed → ta sama lista; n elementów; każdy genotyp w dziedzinach przestrzeni."""
    from p3net.v006.measure_base import context_lists
    space, _, _ = trap_problem()
    a = context_lists(space, 25, seed=20261128)
    assert len(a) == 25
    assert [tuple(g.values) for g in a] == [tuple(g.values) for g in context_lists(space, 25, seed=20261128)]
    for g in a:
        assert len(g.values) == space.n
        for v, dom in zip(g.values, space.domains):
            assert v in dom.values


def test_W_D13_context_lists_depend_on_seed():
    """W-D13: lista zależy od seeda (co najmniej jeden z seedów 1–5 daje inną listę niż seed 0) — seed w manifeście
    ma znaczenie."""
    from p3net.v006.measure_base import context_lists
    space, _, _ = trap_problem()
    ref = [tuple(g.values) for g in context_lists(space, 25, seed=0)]
    assert any([tuple(g.values) for g in context_lists(space, 25, seed=s)] != ref for s in range(1, 6))


# ---------------------------------------------------------------------------
# W-D13 — measure_source (I-D13; odpowiedź Q1-50 (b))
# ---------------------------------------------------------------------------

class _Untouchable:
    """Substrat, którego nie wolno dotknąć (także `query`): strażnik ma zadziałać przed pierwszą ewaluacją."""

    def __getattr__(self, name):
        raise AssertionError(f"substrat użyty przed strażnikiem: {name}")

    def __call__(self, *a, **k):
        raise AssertionError("substrat wywołany przed strażnikiem")


@pytest.mark.parametrize("instance,target", [
    ("NB201/cifar10-valid", "NB201/cifar10-valid"),     # instancja = cel foldu
    ("NB201/cifar10", "NB201/cifar10-valid"),           # „Wykluczone wszędzie”
    ("NAS-HPO-Bench-II-Plus/cifar10", "NB201/cifar10-valid"),
    ("FCNet/protein", "FCNet/protein"),
    ("NB201/no-such-set", "NB201/cifar10-valid"),       # nazwa spoza listy (Q1-38)
])
def test_W_D13_measure_source_refuses_target_before_any_evaluation(instance, target):
    """W-D13 („pomiar odmawia instancji docelowej”; odpowiedź Q1-50 (b): najpierw `SOURCE_ONLY_GUARD(instance,
    target)`): `ValueError` dla instancji = cel, instancji „Wykluczone wszędzie” i nazwy spoza listy — zanim substrat
    zostanie użyty."""
    from p3net.v006.measure_base import context_lists, measure_source
    space, _, _ = trap_problem()
    ctx = context_lists(space, 3, seed=1)
    with pytest.raises(ValueError):
        measure_source(_Untouchable(), _Untouchable(), space, ctx, c={0: 1.0, 1: 1.0}, instance=instance, target=target,
                       replicas=(777, 888), context_seed=1)


class _Substrate:
    """Atrapa substratu (Q1-57 (b), §13.9: obiekt z `query(genotype) -> (f1, f2)`, jak `NB201SourceSubstrate`); nie
    jest wywoływalny, więc pomiar musi użyć `query`. Liczy zapytania."""

    def __init__(self, f):
        self._f = f
        self.calls = 0

    def query(self, genotype):
        self.calls += 1
        return self._f(genotype)


def _perturbed(f):
    """Replika 2 ≠ replika 1: f + szum nieaddytywny zależny od całego genotypu (deterministyczny, bez danych)."""
    def g(genotype):
        r = random.Random(repr(tuple(genotype.values)))
        a, b = f(genotype)
        return (a + r.random(), b + r.random())
    return g


def _measure(seed=20261128, n=4, rep2=None):
    from p3net.v006.measure_base import context_lists, measure_source
    space, f, _ = trap_problem()
    ctx = context_lists(space, n, seed=seed)
    s1, s2 = _Substrate(f), _Substrate(rep2(f) if rep2 else f)
    out = measure_source(s1, s2, space, ctx, c={0: 1.0, 1: 1.0}, instance="NB201/cifar100", target="NB201/cifar10-valid",
                         replicas=(777, 888), context_seed=seed)
    return space, out, s1, s2


def test_W_D13_measure_source_manifest_records_seed_and_provenance():
    """W-D13 (R4 S20: seed listy kontekstów w manifeście; I-D13: pochodzenie; Q1-50 (b): manifest `instance`,
    `target`, `replicas`, `context_seed`, `context_generator`, `n_contexts`; Q1-57 (b): wynik z kluczem
    `"manifest"`)."""
    _, out, _, _ = _measure()
    man = out["manifest"]
    assert man["instance"] == "NB201/cifar100"
    assert man["target"] == "NB201/cifar10-valid"
    assert tuple(man["replicas"]) == (777, 888)
    assert man["context_seed"] == 20261128
    assert man["n_contexts"] == 4
    assert man["context_generator"]


def test_W_D13_measure_source_output_keys_and_objective_keys():
    """W-D13 (Q1-57 (b), §13.9: wynik `{"D", "N", "sigma", "manifest"}`, klucze celów 0 / 1; §13.13, I1-15 (c):
    ~~`"N": {0: int, 1: int}`~~ → `"N": {0: {pair: float}, 1: {pair: float}}`, N = `noise_level` replik 1 i 2, ta
    sama formuła co D (D-G3)): dokładnie cztery klucze; D, N, σ z kluczami celów {0, 1}; pary D to pary (i, j),
    i < j, zmiennych przestrzeni; pary N ⊆ pary przestrzeni, wartości float; substraty odpytywane przez `query`. Identyczne repliki → σ = 0 i N = 0 dla każdej pary obu celów (szum
    e = (f_rep1 − f_rep2)/√2 ≡ 0)."""
    from _v006_s1_support import all_pairs
    space, out, s1, s2 = _measure()
    assert set(out) == {"D", "N", "sigma", "manifest"}
    for key in ("D", "N", "sigma"):
        assert set(out[key]) == {0, 1}, key
    pairs = set(all_pairs(space.n))
    for obj in (0, 1):
        assert out["D"][obj] and set(out["D"][obj]) <= pairs
        assert out["N"][obj] and set(out["N"][obj]) <= pairs, obj
        assert all(isinstance(v, float) for v in out["N"][obj].values()), obj
        assert all(v == 0 for v in out["N"][obj].values()), obj
        assert out["sigma"][obj] == 0
    assert s1.calls > 0 and s2.calls > 0


def test_W_D13_measure_source_noise_nonzero_for_differing_replicas():
    """W-D13 / D-G3 (§13.13, I1-15 (c): N = `noise_level` replik 1 i 2): replika 2 = replika 1 + szum nieaddytywny
    zależny od całego genotypu → σ > 0 i N ≠ 0 dla co najmniej jednej pary każdego celu (kontrola testu „identyczne
    repliki → N = 0”: N naprawdę zależy od replik)."""
    _, out, _, _ = _measure(n=8, rep2=_perturbed)
    for obj in (0, 1):
        assert out["sigma"][obj] > 0, obj
        assert any(v != 0 for v in out["N"][obj].values()), obj


def test_W_D13_measure_source_noise_has_same_pairs_as_d():
    """W-D13 / D-G3 (§13.13: N „ta sama formuła co D”; §13.14, Q1-65: N dla tych samych par co D — w odpowiedzi
    oznaczone [MÓJ WNIOSEK autora kart: karta nie mówi wprost o zbiorze par; N nie wchodzi do decyzji ramienia, W-G9]):
    klucze N = klucze D dla obu celów."""
    _, out, _, _ = _measure()
    for obj in (0, 1):
        assert set(out["N"][obj]) == set(out["D"][obj]), obj
