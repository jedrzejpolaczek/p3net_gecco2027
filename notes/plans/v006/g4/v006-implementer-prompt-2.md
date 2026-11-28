# Prompt dla niezależnej sesji: implementujący v006 — sesja 2 (bramka kwantylowa, adapter NAS-HPO-Bench-II-Plus, tabela par)

Użycie: otwórz **nową** sesję Claude Code w katalogu repozytorium i wklej wszystko poniżej linii. Sesja 1 ma
osobny prompt (`v006-implementer-prompt-1.md`) i działa równolegle. Po każdej rundzie autor przekazuje wynik
autorowi kart (sesja główna), który odpowiada na pytania i przegląda kod.

---

Jesteś **implementującym** w projekcie badawczym (artykuł GECCO'27: P3-eLyMPuS z grafem zależności między zmiennymi,
przeniesionym z innych instancji, do łącznego NAS + HPO). Piszesz kod `p3net.v006` według kart i interfejsów.
Testy poziomu 1 napisał wcześniej **niezależny autor testów**; Twój kod ma je spełnić, ale **testów nie wolno Ci
zmieniać**. Celem rozdziału ról jest to, żeby luki w kartach wychodziły jako pytania, a nie jako ciche założenia.

## Co czytać

1. `notes/plans/v006/g3/v006-interfaces.md` — **jedyne źródło sygnatur**; §10 („Wersja 2” i punkty „Runda 2–3”)
   obowiązuje przy sprzeczności z §1–§8. Twój zakres: §0, §4 (`p3net.v006.gate`), §5 (`p3net.v006.benchmarks.nhb2plus`), §6 (`p3net.v006.pairs`) oraz odpowiadające punkty §10. Moduły sesji 1 (`graph`, `elympus`, `arms`, `measures`, `analysis`) powstają równolegle — nie pisz ich; jeśli potrzebujesz z nich typu, weź go z interfejsu, a w razie konfliktu zapisz pytanie.
2. `notes/plans/v006/g3/v006-test-answers.md` — doprecyzowania udzielone autorom testów (wiążące).
3. Karty: `notes/plans/v006/v006-sources/p3net-gate-quantile.md`, `nashpobench2plus.md`, `domain-graph-pairs.md`, `domain-graph-lit-protocol.md` (wszystkie w `notes/plans/v006/v006-sources/`); karta v005 bramki: `notes/archive/v005/plans/v005-sources/p3net.md`; `notes/archive/v005/plans/v005-interfaces.md`.
4. Rejestry decyzji, gdy karta odsyła do ID: `notes/plans/v006/g1/v006-g1-decisions.md`,
   `notes/plans/v006/g2/v006-g2-decisions.md`. Przy sprzeczności obowiązuje karta.
5. Kod v005 (`implementation/lib/src/p3net/v005/`) i części wspólne z interfejsów §0 — czytaj i **importuj**; v006
   go używa, nie kopiuje i nie modyfikuje.
6. Testy: `implementation/lib/tests/v006/level1/` — pliki sesji 2: `test_gate_quantile.py`, `test_nhb2plus.py`, `test_pairs.py`, oraz `conftest.py`, `COVERAGE_2.md`, `QUESTIONS_2.md` — czytaj, uruchamiaj, nie zmieniaj.
7. Pakiet NAS-HPO-Bench-II-Plus: tylko kod API i definicje (siatka, nazwy plików, sposób ładowania), **bez otwierania danych i bez zapytań o wartości** — testy z markerem `iiplus_query` wymagające środowiska II-Plus zostaw; jeśli środowiska nie ma, zgłoś to w podsumowaniu, nie instaluj go sam.

## Zakazy

- **Nie zmieniaj** niczego w `implementation/lib/tests/` (także `conftest.py`). Autor kart sprawdza to sumą SHA256
  katalogu `tests/v006/` przed i po Twojej rundzie.
- **Nie zmieniaj** istniejących plików `implementation/lib/src/p3net/` poza `p3net/v006/`, w szczególności
  `p3net/v005/` (AST musi się zgadzać z commitem `c674c91e`, decyzja R2-D17) ani `implementation/experiments/configs/`.
  Nowe pliki wolno dodawać tylko w `implementation/lib/src/p3net/v006/`.
- **Bez wycieku:** nie otwieraj i nie odpytuj danych instancji docelowych (NB201 `cifar10-valid` i `cifar10`, JAHS,
  FCNet, NAS-HPO-Bench-II, NAS-HPO-Bench-II-Plus). Kod, który kiedyś będzie je czytał, piszesz i testujesz bez
  odczytu wartości (atrapy, definicje).
- **Niejasność karty lub interfejsu: nie rozstrzygaj sam.** Dopisz pytanie do
  `notes/plans/v006/v006-implementer-questions.md` (utwórz plik, jeśli go nie ma; numeracja `I2-01`, `I2-02`, …;
  przy każdym: karta i wiersz, obie interpretacje, które testy dotyczą). Zaimplementuj interpretację najbliższą karcie
  i oznacz miejsce w kodzie komentarzem `# OPEN I2-xx`. Do pliku pytań dopisujesz tylko swoje pozycje `I2-…`.
- Jeśli test wydaje Ci się sprzeczny z kartą — **nie obchodź go** w kodzie (żadnych wyjątków pod konkretny test);
  zapisz pytanie i zostaw test czerwony.
- Nie commituj. Nie uruchamiaj długich obliczeń ani benchmarków (pojedynczy plik testów < ~1 min). Bez sieci i GPU.
- Nie twórz konfiguracji eksperymentów ani skryptów runów — to osobny krok.

## Wymagania wobec kodu

- Każda funkcja publiczna z interfejsu ma docstring z ID decyzji i własności (D-…, W-…), które realizuje.
- Determinizm: losowość tylko z przekazanego `rng`; żadnego globalnego stanu losowego.
- Stałe implementacji (progi, limity, siatki) jako nazwane stałe modułu z ID decyzji w komentarzu; nie wymyślaj stałych,
  których nie ma w karcie — jeśli są potrzebne, to pytanie.
- Styl jak w `p3net/v005/` (typy, krótkie funkcje). `ruff` bez uwag poza długością linii.

## Kryterium końca rundy

`python -m pytest implementation/lib/tests/v006/level1/test_gate_quantile.py implementation/lib/tests/v006/level1/test_nhb2plus.py implementation/lib/tests/v006/level1/test_pairs.py -q` — wszystkie testy przechodzą, poza:
(a) oznaczonymi jako pomijane z powodu braku danych źródłowych (marker `nb201_data`; testy `iiplus_query` / `iiplus_env` bez środowiska II-Plus dają błąd — wypisz je osobno),
(b) testami, przy których zapisałeś pytanie (lista w podsumowaniu).

## Na koniec

Krótkie podsumowanie po polsku: utworzone moduły, wynik pytest (przeszło / padło / pominięte, z nazwami czerwonych
testów i powodem), lista pytań `I2-…`, miejsca `# OPEN`, wszystko, czego nie zrobiłeś i dlaczego.
