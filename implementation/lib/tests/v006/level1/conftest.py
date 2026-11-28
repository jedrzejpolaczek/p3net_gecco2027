"""Wspólny conftest testów poziomu 1 v006 (sesja 1 i sesja 2).

Sesja 1 (karta grafu): marker `needs_clarification`, pomijanie testów z danymi NB201 przy ich braku
(marker `nb201_data`), fikstury problemów o znanej odpowiedzi. Sesja 2: markery `iiplus_query`, `iiplus_env`.
Rozdział markerów `benchmark_data` → `nb201_data` / `iiplus_query`: odpowiedź Q2-22 (`v006-test-answers.md`).
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

_HERE = Path(__file__).resolve().parent

# --- sesja 1 ----------------------------------------------------------------------------------------


def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "needs_clarification(*qids): test napisany dla interpretacji najbliższej karcie; otwarte pytanie "
        "w QUESTIONS_1.md / QUESTIONS_2.md (np. 'Q1-03')",
    )
    config.addinivalue_line(
        "markers",
        "nb201_data: wymaga danych NB201 zbiorów źródłowych (cifar100, ImageNet16-120); pomijany, "
        "gdy dane są niedostępne (zmienna środowiskowa P3NET_NB201_DATA)",
    )


def _nb201_source_data_available() -> bool:
    path = os.environ.get("P3NET_NB201_DATA")
    return bool(path) and Path(path).exists()


def pytest_collection_modifyitems(config, items):
    if _nb201_source_data_available():
        return
    skip = pytest.mark.skip(reason="brak danych NB201 (ustaw P3NET_NB201_DATA)")
    for item in items:
        try:
            inside = _HERE in Path(str(item.fspath)).resolve().parents
        except (OSError, ValueError):
            inside = False
        if inside and "nb201_data" in item.keywords:
            item.add_marker(skip)


@pytest.fixture
def trap():
    """Pułapka k-arna 2 × 3 zmienne, alfabet 5 (jak NB201: 6 współrzędnych, 5 operacji):
    (space, objective, prawdziwe pary VIG)."""
    from _v006_s1_support import trap_problem
    return trap_problem()


@pytest.fixture
def linear_conflict():
    """f1 = Σx, f2 = −Σx na 12 zmiennych o 4 wartościach: (space, objective)."""
    from _v006_s1_support import linear_conflict_problem
    return linear_conflict_problem()

# --- sesja 2 ----------------------------------------------------------------------------------------

@pytest.hookimpl(specname="pytest_configure")
def pytest_configure_session2(config):
    config.addinivalue_line(
        "markers",
        "iiplus_query: pojedyncze zapytania do prawdziwego surogatu II-Plus (W-N3–W-N7, W-N9; decyzja autora "
        "2026-11-26); bez środowiska II-Plus test pada, nie jest pomijany (Q2-22)",
    )
    config.addinivalue_line(
        "markers",
        "iiplus_env: wymaga środowiska NAS-HPO-Bench-II-Plus (most procesowy), bez odczytu wartości celów",
    )
