# v006 G6a — prompty rundy R9 (2026-11-29)

Kolejność: T1 (runda R9-1) ∥ T3 (runda R9-1) → sumy kontrolne SHA-256 testów
(`g4/tests-v006-sha256-before-r9-impl-1.txt`, autor kart) → prompty I1 / I2 (piszę po raportach testerów).
Interfejs: `g3/v006-interfaces.md` §13.19. Te same karty co dotąd (sesje 1 i 3).

## T1

```
Runda R9, sesja 1, runda 1. Przeczytaj §13.19 w notes/plans/v006/g3/v006-interfaces.md oraz źródła:
rejestr notes/plans/v006/g1/v006-g1-decisions.md, sekcje „R9” (R9-A–R9-F), „SP2”, G1-V15 (wiersz tabeli), A8-I;
karta notes/plans/v006/v006-sources/elympus-domain-graph.md, wiersze D-G3, D-G4, D-G4a, D-G5.

Zakres (testy poziomu 1 w implementation/lib/tests/v006/level1/, nowy plik test_r9_calibration.py; własności
W-D21, W-D22 i część lib W-D24):
1. I-D25 / W-D22: measure_source z c jako mapą {0: c_0, 1: c_1}; c[k] filtruje tylko D_k (zmiana c_1 nie zmienia
   D_0 i odwrotnie); c liczbowe albo brak klucza 0 / 1 → ValueError; manifest zawiera "c". Zaktualizuj istniejące
   testy, które podają c jako liczbę (wyłącznie zmiana formy c; opisz każdą zmianę w COVERAGE_1.md).
2. I-D24 / W-D21: calibrate_n na atrapach dwóch replik (szum i struktura par znane z konstrukcji):
   (a) n_kal = najmniejsze n spełniające warunek przy wszystkich (źródło, cel, q); przypadek, w którym mniejsze n
       przechodzi tylko na części porównań;
   (b) konteksty m są prefiksem jednej listy (contexts[:m]); len(contexts) < 2·max(n_grid) → ValueError;
   (c) puste P⁺ przy n lub 2n → J = None i n nie przechodzi, także gdy oba zbiory puste (nie 1,0);
   (d) brak c (żadne c z siatki nie spełnia kalibracji) przy n → n nie przechodzi, kalibracja idzie dalej;
       brak przechodzącego n → n_kal = None i WARNING w loggerze p3net.v006;
   (e) SOURCE_ONLY_GUARD: instancja docelowa jako źródło → odmowa przed jakimkolwiek zapytaniem atrapy;
   (f) determinizm: dwa wywołania → identyczne wyjście; pola wyjścia i manifestu jak w §13.19.
3. Stałe: N_GRID_KAL, C_GRID (33 punkty, 0–8 co 0,25), JACCARD_MIN, BASE_CONTEXT_SEED, N_CONTEXT_LIST,
   NB201_TARGET_SEEDS, NB201_GRAPH_REPLICA — wartości jak w §13.19.
4. I-D27 część lib / W-D24: targets_from_traces z seeds=NB201_TARGET_SEEDS (182–211) — mediany z atrapy śladów;
   inny zbiór seedów → ValueError z oczekiwanym zakresem; domyślne seeds = dotychczasowe zachowanie (62–91).
5. Jak dotąd: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji v006; niejasności →
   QUESTIONS_1.md (runda R9-1) i marker mark.needs_clarification; zaktualizuj COVERAGE_1.md.

Na koniec: liczba nowych i zmienionych testów, które padają przed implementacją (oczekiwane), pozostałe markery,
pytania.
```

## T3

```
Runda R9, sesja 3, runda 1. Przeczytaj §13.19 w notes/plans/v006/g3/v006-interfaces.md oraz źródła:
rejestr notes/plans/v006/g1/v006-g1-decisions.md, sekcje „R9” (R9-A–R9-F), A4, A8-I, R7-A; §13.11 (strażnik
frontów) i §13.6 (pozycje A11a) tego samego pliku interfejsów.

Zakres (testy w implementation/experiments/tests/v006/, nowy plik test_v006_r9.py; własności W-D23 i część potoku
W-D24):
1. I-D26 / W-D23, skrypt scripts/v006_measure_nb201_base.py (substraty NB201 zastąpione atrapą):
   (a) przed pierwszym zapytaniem wywołanie stages.check_base_measurement z oboma źródłami NB201; instancja spoza
       źródeł → odmowa bez zapytań;
   (b) drzewo z niezatwierdzonymi zmianami (source_commit z "-dirty") → odmowa;
   (c) calibrate zapisuje results/v006/base/n_kal__NB201.json z "source_commit"; n_kal = None → plik zapisany,
       kod wyjścia ≠ 0;
   (d) measure bez pliku n_kal, z plikiem innego commitu albo z n_kal = None → odmowa;
   (e) measure: c w pomiarze = c z pliku kalibracji przy m = n_kal; plik bazy pilotażowej NB201/cifar100 zawiera
       D ImageNet16-120 (sources = ["NB201/ImageNet16-120"], q_star = q_r_star = None) i odwrotnie;
       load_base_strengths obu plików przechodzi; konteksty = context_lists(space, 64, seed=6060)[:n_kal].
2. I-D27 część potoku / W-D24:
   (a) stages.check_targets_manifest przyjmuje wyłącznie metodę v005_p3_canonical, oba źródła NB201, seedy
       182–211, b = 350; każde odstępstwo (metoda, instancja, seed, b) → ValueError;
   (b) configs/pipeline/v006-nb201-targets.yaml i przestrzenie v006_tgt__*: 60 runów, item TGT, source_seed null,
       run root <commit>-TGT;
   (c) stages.ITEMS bez pozycji TGT (tabela A11a bez zmian);
   (d) scripts/v006_nb201_targets.py na atrapie 60 runów: check_front_for_hash przed odczytem śladów; plik celów
       z "sha256", "seeds", "source_commit", "front_sha256"; brakujący run albo duplikat (przestrzeń, seed) →
       ValueError z nazwą.
3. Jak dotąd: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; niejasności →
   QUESTIONS_3.md (runda R9-1) i marker mark.needs_clarification; zaktualizuj COVERAGE_3.md.

Na koniec: liczba nowych testów, które padają przed implementacją (oczekiwane), pozostałe markery, pytania.
```
