"""Testy poziomu 1: W-H10 z §13.18 (I1-17, sesja 3, runda G4d-12, 2026-11-29).

Źródła: `notes/plans/v006/g3/v006-interfaces.md` §13.18 (W-H10: run `run_single_v006` na prawdziwej przestrzeni NB201
i II-Plus z atrapą substratu; (a) substrat nie dostaje komórki bez ścieżki wejście–wyjście (NB201, G0-6); (b) liczba
zapytań substratu = `evaluations_used` + `"v006"["shadow_evaluations"]`; ramiona V0, KG, KG-losowy; tryb cieni wg
konfiguracji przestrzeni), `g4/v006-g4-answers.md` „Runda 26” (I1-17 (c)); §12.4 I-H5 (harness i substrat na
wartościach domen); I-S8 (`shadow` = `"all"` poza JAHS); §12.5 / W-H4 (zapytanie = `query_f1`, `base.py:41-45`).
Krawędzie komórki: `p3net.v005.common.CELL_EDGES` (`implementation/lib/src/p3net/v005/common.py:22`; współrzędna i
= krawędź `CELL_EDGES[i]`, komentarz `common.py:19-20`); poprawność ścieżki liczona niezależnie w teście.

Identyfikator: W-H10 (§13.18 po poprawce, runda 27, Q3-49); W-H9 = pliki v005 bez zmian od `f6925d70b` (R9-I, testy `test_W_H9_*`
w `test_v006_harness.py`). Q3-50 (a), runda 27: na II-Plus atrapa nie daje ewaluacji cieniowych — (b) sprawdza tam
tylko brak zapytań spoza rozliczenia; ścieżka cienia sprawdzona na NB201.

Dane: wyłącznie atrapa substratu (syntetyczne cele `fake_objectives` z `test_v006_harness.py`); konfiguracje
przestrzeni v006 (tylko pliki YAML) i przestrzeń genotypów z `build_search_space_v006` (bez danych benchmarków).
Plik sił: atrapa jak w testach KG (`STRENGTHS`, q* = 20, q_r* = 30) w katalogu tymczasowym.
"""

from __future__ import annotations

import pytest

import test_v006_harness as H

INSTANCES = {"NB201": H.NB201_TARGET, "IIPLUS": H.IIPLUS}
EPOCHS = {"NB201": 200, "IIPLUS": 12}
SOURCES = {"NB201": H.NB201_SOURCES, "IIPLUS": ("G1-15/cifar100",)}  # źródło NHB (§11.3 I-S7, runda 3)
ARMS = ("V0", "KG", "KG-random")
SEED = H.SEED  # 122, pula testowa 122–181
NONE = "none"


def _space(space_cfg):
    from scripts.run_experiment_v006 import build_search_space_v006

    sp = build_search_space_v006(space_cfg)
    return sp[0] if isinstance(sp, tuple) else sp


def _cell_edges():
    from p3net.v005.common import CELL_EDGES

    return CELL_EDGES


def has_io_path(values, edges) -> bool:
    """Niezależnie od implementacji: czy istnieje ścieżka węzeł 0 → węzeł 3 przez krawędzie `edges[i]`, których
    operacja `values[i]` ≠ `'none'` (G0-6, #33). Krawędzie skierowane od mniejszego węzła do większego."""
    out_node = max(v for e in edges for v in e)
    reach = {0}
    for i, (a, b) in sorted(enumerate(edges), key=lambda t: t[1]):
        if values[i] != NONE and a in reach:
            reach.add(b)
    return out_node in reach


class DomainCheckingSubstrate(H.FakeSubstrate):
    """`FakeSubstrate` (cele syntetyczne, licznik `query_f1` = jednostka kosztu) + rejestr każdego genotypu, który
    dociera do substratu, i lista naruszeń: wartość spoza domeny, zła długość, komórka NB201 bez ścieżki."""

    def __init__(self, epochs, domains, edges=None):
        super().__init__(epochs)
        self.domains = domains
        self.edges = edges
        self.seen = 0
        self.bad_value = []
        self.no_path = []

    def _check(self, genotype):
        vals = tuple(genotype.values)
        self.seen += 1
        if len(vals) != len(self.domains) or any(v not in d for v, d in zip(vals, self.domains)):
            self.bad_value.append(vals)
        elif self.edges is not None and not has_io_path(vals, self.edges):
            self.no_path.append(vals)

    def query_f1(self, genotype, fidelity):
        self._check(genotype)
        return super().query_f1(genotype, fidelity)

    def analytic_f2(self, genotype):
        self._check(genotype)
        return super().analytic_f2(genotype)

    def training_seconds(self, genotype, epochs):
        self._check(genotype)
        return None

    def full_fidelity_metrics(self, genotype):
        self._check(genotype)
        return {}


@pytest.fixture(scope="module")
def runs(tmp_path_factory):
    """6 runów (NB201 cifar10-valid, II-Plus) × (V0, KG, KG-random), b = 350, seed 122; plik sił-atrapa pod
    `base_strengths_path(instance)` w katalogu tymczasowym; każdy run utrwalony przez `persist_run_v006`."""
    out = {}
    for key, instance in INSTANCES.items():
        space_cfg = H._space_cfg_for(instance)
        space = _space(space_cfg)
        domains = [tuple(d.values) for d in space.domains]
        for arm in ARMS:
            tmp = tmp_path_factory.mktemp(f"{key}_{arm}")
            base = tmp / "base"
            H._save_strengths(H._strengths_path(base, instance), target=instance, sources=SOURCES[key])
            sub = DomainCheckingSubstrate(EPOCHS[key], domains, _cell_edges() if key == "NB201" else None)
            result = H._run(H._method_cfg_for(arm), space_cfg, H.BUDGET, SEED, sub, base)
            rec = H._persist(result, tmp / "raw", f"v006_{arm}", f"{key}_v006")
            out[(key, arm)] = {"result": result, "record": rec, "sub": sub, "domains": domains}
    return out


CASES = [(k, a) for k in INSTANCES for a in ARMS]


def test_W_H10_nb201_space_is_a_cell_and_checker_works():
    """Kontrola testu (a): przestrzeń NB201 z konfiguracji v006 ma `'none'` w domenach 6 pierwszych współrzędnych
    (inaczej (a) byłoby puste), `CELL_EDGES` = 6 krawędzi 4 węzłów, a niezależny sprawdzacz ścieżki odróżnia
    komórkę bez ścieżki (same `'none'`; tylko 0→1 i 2→3) od komórki ze ścieżką (0→3; 0→1→3)."""
    edges = _cell_edges()
    assert edges == ((0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3))
    space = _space(H._space_cfg_for(H.NB201_TARGET))
    assert all(NONE in tuple(space.domains[i].values) for i in range(len(edges)))
    op = next(v for v in space.domains[0].values if v != NONE)

    def cell(*on):
        return tuple(op if i in on else NONE for i in range(len(edges)))

    assert not has_io_path(cell(), edges)
    assert not has_io_path(cell(0, 5), edges)  # 0→1 i 2→3: brak połączenia
    assert has_io_path(cell(3), edges)  # 0→3
    assert has_io_path(cell(0, 4), edges)  # 0→1→3
    assert has_io_path(cell(1, 5), edges)  # 0→2→3
    assert has_io_path(cell(0, 2, 5), edges)  # 0→1→2→3


@pytest.mark.parametrize("key,arm", CASES)
def test_W_H10_run_reaches_substrate_with_shadow_all(key, arm, runs):
    """Strażnik: run doszedł do b = 350 ewaluacji na atrapie (testy (a), (b) nie są puste); tryb cieni wg
    konfiguracji przestrzeni (I-S8: NB201 i II-Plus → `"all"`); ramię w rekordzie = ramię konfiguracji."""
    r = runs[(key, arm)]
    v = r["record"]["v006"]
    assert v["arm"] == arm
    assert v["shadow"] == "all"
    assert r["result"].state.evaluations_used == H.BUDGET
    assert r["sub"].f1_calls >= H.BUDGET and r["sub"].seen >= H.BUDGET


@pytest.mark.parametrize("key,arm", CASES)
def test_W_H10_substrate_gets_only_domain_values(key, arm, runs):
    """§12.4 I-H5 / §13.18: substrat dostaje wyłącznie genotypy w wartościach domen przestrzeni (długość = n,
    każda współrzędna z domeny) — także w zapytaniach cieni; indeksy adaptera nie docierają do substratu."""
    sub = runs[(key, arm)]["sub"]
    assert sub.bad_value == [], f"{len(sub.bad_value)} genotypów spoza domen, np. {sub.bad_value[:3]}"


@pytest.mark.parametrize("arm", ARMS)
def test_W_H10_nb201_substrate_never_gets_cell_without_path(arm, runs):
    """W-H10 (a) (§13.18, G0-6): na NB201 cifar10-valid żaden genotyp, który dotarł do substratu (ewaluacje runu
    i zapytania cieni), nie jest komórką bez ścieżki wejście–wyjście przez krawędzie ≠ `'none'`."""
    sub = runs[("NB201", arm)]["sub"]
    assert sub.no_path == [], f"{len(sub.no_path)} komórek bez ścieżki, np. {sub.no_path[:3]}"


@pytest.mark.parametrize("key,arm", CASES)
def test_W_H10_queries_equal_evaluations_plus_shadow(key, arm, runs):
    """W-H10 (b) (§13.18, W-H4): liczba zapytań atrapy (`query_f1`, jednostka kosztu `base.py:41-45`) =
    `evaluations_used` + `"v006"["shadow_evaluations"]` z pliku runu; `evaluations_used` z pliku = ze stanu."""
    r = runs[(key, arm)]
    rec, sub = r["record"], r["sub"]
    used = r["result"].state.evaluations_used
    v_used = rec["v006"].get("evaluations_used", used)
    assert v_used == used
    shadow = rec["v006"]["shadow_evaluations"]
    assert isinstance(shadow, int) and not isinstance(shadow, bool)
    assert sub.f1_calls == used + shadow, (sub.f1_calls, used, shadow)
