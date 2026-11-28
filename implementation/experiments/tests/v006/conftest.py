"""conftest testów poziomu 1 v006 w `experiments` (sesja 3): rejestracja markerów `needs_clarification`, `iiplus_env`
(odpowiedź „marker” w `notes/plans/v006/g4/v006-g4-answers.md`, „Autor testów sesji 3”)."""

from __future__ import annotations


def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "needs_clarification(*qids): test napisany dla interpretacji najbliższej interfejsowi; otwarte pytanie "
        "w implementation/lib/tests/v006/level1/QUESTIONS_3.md (np. 'Q3-12')",
    )
    config.addinivalue_line(
        "markers",
        "iiplus_env: wymaga środowiska NAS-HPO-Bench-II-Plus (most procesowy), bez odczytu wartości celów "
        "(jak w lib/tests/v006/level1/conftest.py)",
    )
