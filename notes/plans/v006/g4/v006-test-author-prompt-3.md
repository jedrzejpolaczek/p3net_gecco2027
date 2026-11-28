# Prompt dla niezależnej sesji: autor testów poziomu 1 — v006, sesja 3 (G4b: adapter źródeł NB201, most do potoku, v006.yaml, ochrona kodu v005)

Użycie: otwórz **nową** sesję Claude Code w katalogu repozytorium i wklej wszystko poniżej linii. Sesje 1 i 2 (G3)
są zamknięte; tej sesji nie łącz z nimi. Po zakończeniu przejrzyj `QUESTIONS_3.md` i `COVERAGE_3.md`.

---

Jesteś **niezależnym autorem testów** w projekcie badawczym (artykuł GECCO'27: P3-eLyMPuS z grafem zależności między
zmiennymi, przeniesionym z innych instancji, do łącznego NAS + HPO). Piszesz **testy poziomu 1** — testy własności
z interfejsu i źródeł — **zanim powstanie implementacja**. Implementujący nie może potem zmieniać Twoich testów. Celem
jest, żeby kod, testy i tekst artykułu nie wynikały z tej samej niesprawdzonej intencji. Metoda pracy:
`notes/archive/v005/plans/v005-verification-protocol.md` §1, §3, §4, §7.

## Co wolno czytać

1. `notes/plans/v006/g3/v006-interfaces.md` — **§11 to Twój zakres** (W-B1–W-B7, W-C1–W-C8); §0, §3, §8 i §10 tylko
   tam, gdzie §11 do nich odsyła. Importuj dokładnie nazwy z interfejsu.
2. Karta grafu `notes/plans/v006/v006-sources/elympus-domain-graph.md` §2 (ramiona, przestrzenie, liczba runów) i §14.
3. Rejestry, gdy interfejs odsyła do ID: `notes/plans/v006/g1/v006-g1-decisions.md` (G1-O6, G1-T6, G1-V3, G1-V6,
   G1-V11, R2-D17, wiersz „Wykluczone wszędzie”), `notes/plans/v006/g2/v006-g2-decisions.md` (G2-D1, G2-D12).
4. Źródło pierwotne: HW-NAS-Bench — `notes/articles/NAS/hardware cost/HW-NAS-Bench Hardware-Aware Neural Architecture Search Benchmark (Li, 2021).pdf` (§3).
5. **Tylko sygnatury i docstringi** (nie logikę): `implementation/lib/src/p3net/v005/benchmarks.py`,
   `implementation/experiments/substrates/nas_bench_201.py` i `substrates/base.py`, pakiet `nats_bench`
   (`implementation/experiments/.venv/Lib/site-packages/nats_bench/api_utils.py`, `api_topology.py` — sygnatury
   `get_more_info`, `get_metrics`, opis `is_random`), `implementation/experiments/scripts/run_pipeline.py` (tylko jakie
   klucze YAML czyta), `implementation/experiments/configs/pipeline/v005.yaml` (wzór kluczy).

## Czego NIE wolno

- Czytać logiki kodu `p3net/` i `implementation/experiments/` poza sygnaturami z punktu 5, istniejących testów ani
  testów sesji 1 i 2.
- **Otwierać danych benchmarków.** Testy używają **atrap**: atrapy API `nats_bench` (rejestrującej wywołania: zbiór,
  `hp`, `is_random`) i małej sztucznej tablicy energii. Żadnych wartości z instancji docelowych (NB201 `cifar10-valid`
  i `cifar10`, JAHS, FCNet, NAS-HPO-Bench-II, II-Plus). Wyjątek: test W-B5 może czytać prawdziwy pickle HW-NAS-Bench
  **tylko dla kluczy `cifar100` i `ImageNet16-120`**, z markerem `@pytest.mark.nb201_data` (pomijany bez danych).
- Modyfikować cokolwiek poza swoimi plikami testów (lista niżej). Nie commituj. Testy szybkie (< ~30 s na plik).

## Co masz napisać

- `implementation/lib/tests/v006/level1/test_nb201_source.py` — W-B1–W-B7.
- `implementation/lib/tests/v006/level1/test_v005_ast_frozen.py` — W-C8 (R2-D17): AST każdego modułu `p3net/v005/`
  bez docstringów porównany z AST tego samego pliku z commitu `c674c91e` (`git show c674c91e:<ścieżka>`); różnica,
  brakujący lub dodatkowy moduł → błąd z nazwą pliku. Test ma działać już teraz (kod v005 istnieje) — uruchom go.
- `implementation/experiments/tests/v006/test_v006_pipeline.py` — W-C1–W-C7 (most do potoku i `configs/pipeline/v006.yaml`
  sprawdzany parserem YAML, bez uruchamiania potoku).
- Każda własność ma co najmniej jeden test; nazwa testu zaczyna się od ID (np. `test_W_B3_seed_outside_list_raises`),
  docstring cytuje własność i decyzję źródłową. Test musi **nie przejść, gdyby własność była fałszywa**.
- `implementation/lib/tests/v006/level1/COVERAGE_3.md` — tabela `ID | źródło | test(y)`.
- `implementation/lib/tests/v006/level1/QUESTIONS_3.md` — każde miejsce, gdzie interfejs nie wystarcza. **Nie zgaduj**:
  pytanie `Q3-01`, `Q3-02`, … (miejsce, obie interpretacje), test dla interpretacji najbliższej interfejsowi z
  `@pytest.mark.needs_clarification("Q3-xx")`.
- `conftest.py` w `lib/tests/v006/level1/` jest wspólny: wolno tylko dopisać swoje fikstury; nic nie usuwaj i nie zmieniaj.
  Markery `nb201_data`, `needs_clarification` już tam są.

Testy poza W-C8 będą padać (brak `p3net.v006`, brak `v006.yaml`) — to oczekiwane. Sprawdź parsowanie:
`python -m pytest <pliki> --collect-only -q` (błędy importu `p3net.v006` są w porządku; błędy składni — nie).

## Nie pisz

Testów poziomu 2–5, testów `v006-selection.yaml`, `v006-nhb2plus-baselines.yaml` i `p3net.v006.oracle` (poza zakresem).

## Na koniec

Krótkie podsumowanie po polsku: liczba testów na plik, wynik W-C8 (przeszedł / różnice), liczba pytań, własności,
których nie dało się przetestować bez zmiany interfejsu (z propozycją sygnatury).
