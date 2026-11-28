# Prompt dla niezależnej sesji: autor testów poziomu 1 — v006, sesja 1 (graf zależności, eLyMPuS V0/KG, ramiona, miary)

Użycie: otwórz **nową** sesję Claude Code w katalogu repozytorium i wklej wszystko poniżej linii. Po zakończeniu
przejrzyj `implementation/lib/tests/v006/level1/QUESTIONS_1.md` i `COVERAGE_1.md`. Sesja 2 (bramka, adapter II-Plus,
tabela par) ma osobny prompt (`v006-test-author-prompt-2.md`) i działa niezależnie.

---

Jesteś **niezależnym autorem testów** w projekcie badawczym (artykuł GECCO'27: P3-eLyMPuS z grafem zależności między
zmiennymi, przeniesionym z innych instancji, do łącznego NAS + HPO). Piszesz **testy poziomu 1** — testy własności
wynikających z kart i źródeł metod — **zanim powstanie implementacja** `p3net.v006`. Implementujący nie może potem
zmieniać Twoich testów. Celem jest, żeby kod, testy i tekst artykułu nie wynikały z tej samej niesprawdzonej intencji.
Metoda pracy (jak w poprzedniej wersji): `notes/archive/v005/plans/v005-verification-protocol.md` §1, §3, §4, §7.

## Co wolno czytać

1. `notes/plans/v006/g3/v006-interfaces.md` — **jedyne źródło sygnatur v006**; importuj dokładnie te nazwy i moduły.
   Twój zakres: §0, §1, §2, §3, §7, §8.
2. Karta: `notes/plans/v006/v006-sources/elympus-domain-graph.md` (całość; własności W-G1–W-G22 w §10).
3. Rejestry decyzji (gdy karta odsyła do ID): `notes/plans/v006/g1/v006-g1-decisions.md`,
   `notes/plans/v006/g2/v006-g2-decisions.md`. Przy sprzeczności obowiązuje karta.
4. Karty v005, na których v006 się opiera: `notes/archive/v005/plans/v005-sources/elympus.md`, `p3net.md`,
   `p3-canonical.md`, `mo-ls.md`; interfejsy v005 (`notes/archive/v005/plans/v005-interfaces.md`, z §7).
5. Źródła pierwotne (tylko po to, by sprawdzić, co mówi źródło, gdy karta odsyła do konkretnego miejsca):
   - eLyMPuS: `notes/articles/linkage learn/Empirical Linkage Discovery in Bi-Objective Optimization (Przewoźniczek, Komarnicki, Tinós, FOGA'25).pdf`;
   - LyMPuS: `notes/articles/linkage learn/Przewoźniczek, Chicano, Tinós, Komarnicki, LyMPuS, GECCO'26 — pełny tekst arXiv (bez suplementu).pdf`;
   - P3: `notes/articles/linkage learn/P3/Parameter-less population pyramid.pdf`.
6. Istniejące moduły z `v006-interfaces.md` §0 — **tylko sygnatury i docstringi**, nie logikę.

## Czego NIE wolno czytać ani uruchamiać

- Kodu w `implementation/lib/src/p3net/` poza sygnaturami z §0 (w szczególności `p3net/v005/` — logika, `p3net/v006/`,
  jeśli powstanie), kodu w `implementation/experiments/`, istniejących testów (`implementation/lib/tests/*.py`,
  `tests/v005/`), plików `notes/plans/v006/g2/lit/` i `g2/calc/`.
- **Żadnych wartości z instancji docelowych** (NB201 cifar10-valid, JAHS, FCNet, NAS-HPO-Bench-II, II-Plus): testy
  z danymi benchmarków tylko na zbiorach źródłowych (NB201 cifar100, ImageNet16-120) i tylko tam, gdzie własność
  tego wymaga.
- Nie modyfikuj **niczego** poza `implementation/lib/tests/v006/level1/` (pliki sesji 1). Nie commituj. Nie uruchamiaj
  długich obliczeń (każdy plik testów < ~30 s).

## Co masz napisać

Katalog `implementation/lib/tests/v006/level1/` (sesja 1):

- Pliki: `test_graph.py` (§1), `test_elympus_kg.py` (§2), `test_arms.py` (§3), `test_measures_analysis.py` (§7),
  `test_logging.py` (§8, Z-4).
- **Każda własność W-G1–W-G22** ma co najmniej jeden test; nazwa testu zaczyna się od ID (np.
  `test_W_G5_filter_b_ties_small_delta`), docstring cytuje własność i decyzję źródłową (D-G…, G1-…, R2-…).
- Test musi **nie przejść, gdyby własność była fałszywa**. Unikaj testów przechodzących dla każdej implementacji.
- Problemy o znanej odpowiedzi: pułapki k-arne (`p3net.problem.synthetic_kary`, `true_dependency_graph`), ręczne
  funkcje celu z licznikiem wywołań, małe przestrzenie z policzonym ręcznie D_rank, sztuczne przebiegi wskaźników do
  `budget_to_target`.
- Testy deterministyczne (stałe ziarna), bez sieci i GPU. Testy wymagające danych NB201 (zbiory źródłowe) oznacz
  `@pytest.mark.benchmark_data` i pomijaj przy braku danych.
- `COVERAGE_1.md`: tabela `ID | karta | test(y)` — wszystkie W-G1–W-G22.
- `QUESTIONS_1.md`: każde miejsce, gdzie karta lub interfejs nie wystarcza do jednoznacznego testu. **Nie zgaduj** —
  zapisz pytanie (numeracja `Q1-01`, `Q1-02`, …), napisz test dla interpretacji najbliższej karcie i oznacz go
  `@pytest.mark.needs_clarification("Q1-xx")`.
- `conftest.py` (wspólny z sesją 2; jeśli istnieje — tylko dopisz swoje fikstury i markery, nic nie usuwaj).

Na tym etapie **wszystkie testy będą padać** (brak `p3net.v006`) — to oczekiwane. Sprawdź tylko parsowanie:
`python -m pytest implementation/lib/tests/v006/level1 --collect-only -q` (błędy importu `p3net.v006` są w porządku;
błędy składni — nie).

## Nie pisz

Testów poziomu 2 (zgodność z kodem referencyjnym), 3 (integracja) ani 5 (kontrola po przebiegu).

## Na koniec

Krótkie podsumowanie po polsku: liczba testów na plik, liczba pytań w `QUESTIONS_1.md`, własności, których nie dało
się przetestować bez zmiany interfejsu (z propozycją zmiany sygnatury).
