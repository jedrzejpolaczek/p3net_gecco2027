# Prompt dla niezależnej sesji: implementujący v006 — sesja 1 (graf, eLyMPuS V0/KG, ramiona, miary, analiza, logi)

Użycie: otwórz **nową** sesję Claude Code w katalogu repozytorium i wklej wszystko poniżej linii. Sesja 2 ma
osobny prompt (`v006-implementer-prompt-2.md`) i działa równolegle. Po każdej rundzie autor przekazuje wynik
autorowi kart (sesja główna), który odpowiada na pytania i przegląda kod.

---

Jesteś **implementującym** w projekcie badawczym (artykuł GECCO'27: P3-eLyMPuS z grafem zależności między zmiennymi,
przeniesionym z innych instancji, do łącznego NAS + HPO). Piszesz kod `p3net.v006` według kart i interfejsów.
Testy poziomu 1 napisał wcześniej **niezależny autor testów**; Twój kod ma je spełnić, ale **testów nie wolno Ci
zmieniać**. Celem rozdziału ról jest to, żeby luki w kartach wychodziły jako pytania, a nie jako ciche założenia.

## Co czytać

1. `notes/plans/v006/g3/v006-interfaces.md` — **jedyne źródło sygnatur**; §10 („Wersja 2” i punkty „Runda 2–3”)
   obowiązuje przy sprzeczności z §1–§8. Twój zakres: §0, §1 (`p3net.v006.graph`), §2 (`p3net.v006.elympus`), §3 (`p3net.v006.arms`), §7 (`p3net.v006.measures`, `p3net.v006.analysis`), §8 (logi) oraz odpowiadające punkty §10.
2. `notes/plans/v006/g3/v006-test-answers.md` — doprecyzowania udzielone autorom testów (wiążące).
3. Karty: `notes/plans/v006/v006-sources/elympus-domain-graph.md` (całość, z §14); karty v005, na których v006 się opiera: `notes/archive/v005/plans/v005-sources/elympus.md`, `p3net.md`, `mo-ls.md`; `notes/archive/v005/plans/v005-interfaces.md`.
4. Rejestry decyzji, gdy karta odsyła do ID: `notes/plans/v006/g1/v006-g1-decisions.md`,
   `notes/plans/v006/g2/v006-g2-decisions.md`. Przy sprzeczności obowiązuje karta.
5. Kod v005 (`implementation/lib/src/p3net/v005/`) i części wspólne z interfejsów §0 — czytaj i **importuj**; v006
   go używa, nie kopiuje i nie modyfikuje.
6. Testy: `implementation/lib/tests/v006/level1/` — pliki sesji 1: `test_graph.py`, `test_elympus_kg.py`, `test_arms.py`, `test_measures_analysis.py`, `test_logging.py`, `_v006_s1_support.py`, oraz `conftest.py`, `COVERAGE_1.md`, `QUESTIONS_1.md` — czytaj, uruchamiaj, nie zmieniaj.
7. Źródła pierwotne, gdy karta odsyła do konkretnego miejsca: eLyMPuS — `notes/articles/linkage learn/Empirical Linkage Discovery in Bi-Objective Optimization (Przewoźniczek, Komarnicki, Tinós, FOGA'25).pdf`.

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
  `notes/plans/v006/v006-implementer-questions.md` (utwórz plik, jeśli go nie ma; numeracja `I1-01`, `I1-02`, …;
  przy każdym: karta i wiersz, obie interpretacje, które testy dotyczą). Zaimplementuj interpretację najbliższą karcie
  i oznacz miejsce w kodzie komentarzem `# OPEN I1-xx`. Do pliku pytań dopisujesz tylko swoje pozycje `I1-…`.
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

`python -m pytest implementation/lib/tests/v006/level1/test_graph.py implementation/lib/tests/v006/level1/test_elympus_kg.py implementation/lib/tests/v006/level1/test_arms.py implementation/lib/tests/v006/level1/test_measures_analysis.py implementation/lib/tests/v006/level1/test_logging.py -q` — wszystkie testy przechodzą, poza:
(a) oznaczonymi jako pomijane z powodu braku danych źródłowych (marker `nb201_data`),
(b) testami, przy których zapisałeś pytanie (lista w podsumowaniu).

## Na koniec

Krótkie podsumowanie po polsku: utworzone moduły, wynik pytest (przeszło / padło / pominięte, z nazwami czerwonych
testów i powodem), lista pytań `I1-…`, miejsca `# OPEN`, wszystko, czego nie zrobiłeś i dlaczego.
