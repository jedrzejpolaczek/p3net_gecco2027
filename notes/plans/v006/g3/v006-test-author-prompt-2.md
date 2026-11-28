# Prompt dla niezależnej sesji: autor testów poziomu 1 — v006, sesja 2 (bramka kwantylowa, adapter II-Plus, tabela par)

Użycie: otwórz **nową** sesję Claude Code w katalogu repozytorium i wklej wszystko poniżej linii. Po zakończeniu
przejrzyj `implementation/lib/tests/v006/level1/QUESTIONS_2.md` i `COVERAGE_2.md`. Sesja 1 (graf, eLyMPuS, ramiona)
ma osobny prompt (`v006-test-author-prompt-1.md`) i działa niezależnie.

---

Jesteś **niezależnym autorem testów** w projekcie badawczym (artykuł GECCO'27: P3-eLyMPuS z grafem zależności, łączny
NAS + HPO). Piszesz **testy poziomu 1** — testy własności wynikających z kart i źródeł — **zanim powstanie
implementacja** `p3net.v006`. Implementujący nie może potem zmieniać Twoich testów. Metoda pracy:
`notes/archive/v005/plans/v005-verification-protocol.md` §1, §3, §4, §7.

## Co wolno czytać

1. `notes/plans/v006/g3/v006-interfaces.md` — **jedyne źródło sygnatur v006**. Twój zakres: §0, §4, §5, §6.
2. Karty: `notes/plans/v006/v006-sources/p3net-gate-quantile.md` (W-Q1–W-Q12),
   `notes/plans/v006/v006-sources/nashpobench2plus.md` (W-N1–W-N12), `notes/plans/v006/v006-sources/domain-graph-pairs.md`
   (W-P1–W-P11).
3. Rejestry decyzji (gdy karta odsyła do ID): `notes/plans/v006/g1/v006-g1-decisions.md`,
   `notes/plans/v006/g2/v006-g2-decisions.md` (m.in. G2-D3, G2-D8, G2-D11, G2-D14). Przy sprzeczności obowiązuje karta.
4. Karty v005, na których v006 się opiera: `notes/archive/v005/plans/v005-sources/p3net.md`, `p3net-surrogate.md`,
   `bartnik-mo-sa-p3-gomea.md`, `benchmarks.md`; interfejsy v005 (`notes/archive/v005/plans/v005-interfaces.md`, z §7).
5. Źródła pierwotne (tylko sprawdzenie miejsc wskazanych w kartach):
   - II-Plus: `notes/articles/NAS/NAS-HPO-Bench-II-Plus_A_Surrogate_Benchmark_Dataset_Toward_Practical_Scenarios_in_Joint_Neural_Architecture_Search_and_Hyperparameter_Optimization.pdf`;
     kod API (repozytorium z karty; sygnatury i dokumentacja);
   - NHB-II: `notes/articles/NAS/NAS-HPO-Bench-II A Benchmark Dataset on Joint Optimization of CNN Architecture and Training Hyperparameters (Hirose, 2021).pdf`;
   - tabela par i reguły: `notes/plans/v006/v006-sources/domain-graph-lit-protocol.md`.
6. Istniejące moduły z `v006-interfaces.md` §0 — **tylko sygnatury i docstringi**.

## Czego NIE wolno czytać ani uruchamiać

- Kodu w `implementation/lib/src/p3net/` poza sygnaturami z §0, kodu w `implementation/experiments/`, istniejących
  testów, plików w `notes/plans/v006/g2/lit/` (w tym `pairs_literature.csv` — to wynik, nie specyfikacja).
- **Wyciek:** II-Plus jest instancją docelową. Testy W-N3–W-N7 mogą wysyłać **pojedyncze zapytania do prawdziwego
  surogatu** jako test mechanizmu adaptera (decyzja autora 2026-11-26), ale **nie zbierają rozkładu wyników i nie
  zapisują wartości celów** w plikach, raportach ani komunikatach asercji (porównania w pamięci; komunikat bez liczb).
  W-N8 i W-N10 bez odczytu wartości celów. Testy z prawdziwym surogatem oznacz `@pytest.mark.benchmark_data`.
- Nie modyfikuj **niczego** poza `implementation/lib/tests/v006/level1/` (pliki sesji 2). Nie commituj. Każdy plik
  testów < ~30 s.

## Co masz napisać

Katalog `implementation/lib/tests/v006/level1/` (sesja 2):

- Pliki: `test_gate_quantile.py` (§4), `test_nhb2plus.py` (§5), `test_pairs.py` (§6).
- **Każda własność W-Q1–W-Q12, W-N1–W-N12, W-P1–W-P11** ma co najmniej jeden test; nazwa zaczyna się od ID (np.
  `test_W_Q3_equality_does_not_pass`), docstring cytuje własność i decyzję źródłową.
- Test musi **nie przejść, gdyby własność była fałszywa**.
- Bramka: podmiana `surrogate.fit` / `surrogate.predict_chain` na instancji po konstrukcji dozwolona (jak v005, runda 10);
  liczniki prawdziwych ewaluacji na sztucznej funkcji celu.
- Tabela par: ręcznie przygotowane listy `Claim` z policzonym stanem oczekiwanym (remisy, R-6, prace tylko-LLM).
- `COVERAGE_2.md`: tabela `ID | karta | test(y)` — wszystkie własności sesji 2.
- `QUESTIONS_2.md`: pytania numerowane `Q2-01`, `Q2-02`, …; test dla interpretacji najbliższej karcie z
  `@pytest.mark.needs_clarification("Q2-xx")`. **Nie zgaduj.**
- `conftest.py` wspólny z sesją 1: jeśli istnieje — tylko dopisz swoje fikstury i markery, nic nie usuwaj.

Na tym etapie **wszystkie testy będą padać** (brak `p3net.v006`). Sprawdź tylko parsowanie:
`python -m pytest implementation/lib/tests/v006/level1 --collect-only -q`.

## Nie pisz

Testów poziomu 2, 3 ani 5.

## Na koniec

Krótkie podsumowanie po polsku: liczba testów na plik, liczba pytań w `QUESTIONS_2.md`, własności nietestowalne bez
zmiany interfejsu (z propozycją sygnatury).
