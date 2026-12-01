"""Testy poziomu 1 — runda R9, sesja 1, po R11: c per cel i cele NB201 (interfejs §13.19, §13.20, §13.22; rejestr G1
R9-G, A8-I).

Własności: W-D22 (I-D25, `measure_source` z `c` per cel), część lib W-D24 (I-D27, `targets_from_traces(..., seeds=...)`),
stałe §13.19, które zostają. Testy W-D21 (`calibrate_n`) usunięte: R11-E, §13.22 (lista w COVERAGE_1.md).

Autor: niezależny autor testów (sesja 1), bez wglądu w implementację v006. Dane: wyłącznie atrapy; żadnej tablicy
NB201, żadnej instancji docelowej.
"""

from __future__ import annotations

import random
import re

import pytest

from _v006_s1_support import trap_problem

SRC_A = "NB201/cifar100"
TARGET = "NB201/cifar10-valid"


def test_R9_constants_values():
    """§13.19 stałe, których §13.22 nie usuwa: `NB201_TARGET_SEEDS = tuple(range(182, 212))` (A8-I);
    `NB201_GRAPH_REPLICA = 777` (D-G3). Stałe usunięte (R11-E) — `test_r11_calibration.py`."""
    from p3net.v006 import measure_base as mb
    assert tuple(mb.NB201_TARGET_SEEDS) == tuple(range(182, 212)) and len(mb.NB201_TARGET_SEEDS) == 30
    assert mb.NB201_GRAPH_REPLICA == 777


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
