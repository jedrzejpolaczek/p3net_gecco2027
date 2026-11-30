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

## T1 — runda R9-2

```
Runda R9, sesja 1, runda 2. Przeczytaj §13.20 w notes/plans/v006/g3/v006-interfaces.md oraz odpowiedzi
Q1-68–Q1-70 w notes/plans/v006/g4/v006-g4-answers.md (runda 33). Przy sprzeczności z §13.19 obowiązuje §13.20.

Zakres (test_r9_calibration.py, COVERAGE_1.md):
1. Q1-68: wywołania calibrate_n z context_seed i graph_replica; manifest — wartości z argumentów,
   n_contexts_list = len(contexts), context_generator = ta sama stała co w manifeście measure_source.
2. Q1-69: przy braku c dla (źródło, m, k): c[k] = None, sigma[k] liczbą, p_plus[k] = None, edges[k] = None.
3. Q1-70: seeds spoza {V005_SEEDS, NB201_TARGET_SEEDS} → ValueError; seedy śladów różne od wybranego zbioru →
   ValueError.
4. Odnotuj w COVERAGE_1.md, że test_R8_E_measure_source_additive_gives_zero_d nie sprawdza formy c (uwaga §13.20).
5. Jak dotąd: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji v006; niejasności →
   QUESTIONS_1.md (runda R9-2) i marker mark.needs_clarification.

Na koniec: liczba nowych i zmienionych testów, które padają przed implementacją (oczekiwane), pozostałe markery,
pytania.
```

## T3 — runda R9-2

```
Runda R9, sesja 3, runda 2. Przeczytaj §13.20 w notes/plans/v006/g3/v006-interfaces.md oraz odpowiedzi
Q3-51–Q3-55 w notes/plans/v006/g4/v006-g4-answers.md (runda 33). Przy sprzeczności z §13.19 obowiązuje §13.20.

Zakres (test_v006_r9.py, COVERAGE_3.md, QUESTIONS_3.md):
1. Q3-51 (b): testy skryptu pomiaru bazy przez calibrate_nb201(*, substrates, out_dir, repo) i
   measure_nb201(*, substrates, out_dir, repo); main(argv) — jeden test na tryb (kod wyjścia, w tym ≠ 0 przy
   n_kal = None); żaden zapis poza out_dir (także bazy pilotażowe).
2. Q3-52 (a), Q3-54 (a): bez zmiany wyboru; zdejmij markery.
3. Q3-53: run root <commit>-tgt (małe litery), "tgt" w RUN_ROOT_ITEMS, item: TGT w konfiguracjach przestrzeni.
4. Q3-55 (a): -dirty tylko dla zmian w 4 katalogach §13.11; dodaj przypadek: zmiana poza nimi → brak odmowy.
5. Czas: odniesienie calibrate_n liczone raz (fixture o zasięgu modułu); przekroczenie ~30 s dopuszczalne.
6. Jak dotąd: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; niejasności →
   QUESTIONS_3.md (runda R9-2) i marker mark.needs_clarification; zaktualizuj COVERAGE_3.md.

Na koniec: liczba testów, które padają przed implementacją (oczekiwane), pozostałe markery, pytania.
```

## T3 — runda R9-3

```
Runda R9, sesja 3, runda 3. Odpowiedź na Q3-56: wariant (a) — notes/plans/v006/g4/v006-g4-answers.md runda 34,
dopisek w §13.20 notes/plans/v006/g3/v006-interfaces.md. Zdejmij markery Q3-56 z 2 testów (bez zmiany treści
testów), oznacz Q3-56 jako rozstrzygnięte w QUESTIONS_3.md i COVERAGE_3.md. Nic poza tym.

Na koniec: liczba testów, które padają przed implementacją, pozostałe markery, pytania.
```

# Implementacja R9 (po sumach kontrolnych SHA-256 testów, 2026-11-29)

Sumy kontrolne SHA-256 testów: `g4/tests-v006-sha256-before-r9-impl-1.txt` (34 pliki, liczone z `implementation/`
2026-11-29 po rundzie T3 R9-3). Kolejność: I1 → I2 (testy I2 wołają `calibrate_n` z części I1).

## I1 (runda R9-1)

```
Runda R9, implementujący sesja 1, runda 1. Przeczytaj notes/plans/v006/g3/v006-interfaces.md §13.19 i §13.20
(przy sprzeczności obowiązuje §13.20), rejestr R9 (R9-A–R9-H) w notes/plans/v006/g1/v006-g1-decisions.md oraz
odpowiedzi w notes/plans/v006/g4/v006-g4-answers.md, rundy 33 i 34. Sumy kontrolne SHA-256 testów:
notes/plans/v006/g4/tests-v006-sha256-before-r9-impl-1.txt.

Zadania (p3net.v006.measure_base, część lib):
1. Stałe §13.19: N_GRID_KAL, C_GRID, JACCARD_MIN, BASE_CONTEXT_SEED, N_CONTEXT_LIST, NB201_TARGET_SEEDS,
   NB201_GRAPH_REPLICA.
2. I-D25: measure_source z c jako mapą {0: c_0, 1: c_1}; c[k] filtruje tylko D_k; liczba albo brak klucza →
   ValueError; "c" w manifeście.
3. I-D24: calibrate_n według kroków 1–5 §13.19 i sygnatury §13.20 (context_seed, graph_replica); brak c →
   c / p_plus / edges = None, sigma liczbą; puste P⁺ albo brak c → J = None, n nie przechodzi; brak n → None
   i WARNING w loggerze p3net.v006.
4. I-D27 część lib: targets_from_traces(..., seeds=V005_SEEDS); zamknięta lista V005_SEEDS / NB201_TARGET_SEEDS.
Zakazy, wymagania wobec kodu i środowisko testów jak w g4/v006-implementer-prompt-g4d-1.md; testów nie zmieniaj
(niezgodność testu z kartą → pytanie I1-…).

Kryterium końca: python -m pytest implementation/lib/tests/v006/level1 -q (z P3NET_NB201_DATA) — wszystko zielone;
w implementation/experiments/tests/v006 bez nowych czerwonych poza test_v006_r9.py (część I2). Na koniec: pliki
zmienione, wynik pytest, nowe pytania I1-….
```

## I2 (runda R9-1, po I1)

```
Runda R9, implementujący sesja 2, runda 1. Przeczytaj notes/plans/v006/g3/v006-interfaces.md §13.19 i §13.20
(przy sprzeczności obowiązuje §13.20), rejestr R9 (R9-A–R9-H) w notes/plans/v006/g1/v006-g1-decisions.md oraz
odpowiedzi w notes/plans/v006/g4/v006-g4-answers.md, rundy 33 i 34. Sumy kontrolne SHA-256 testów:
notes/plans/v006/g4/tests-v006-sha256-before-r9-impl-1.txt. Część lib (calibrate_n, measure_source z c-mapą,
stałe, targets_from_traces z seeds) zrobił implementujący 1 — używaj, nie zmieniaj.

Zadania:
1. I-D26: experiments/scripts/v006_measure_nb201_base.py — calibrate_nb201 / measure_nb201(*, substrates=None,
   out_dir=BASE_DIR, repo=REPO_ROOT) i cienki main(argv); klucze substrates dokładnie {cifar100, ImageNet16-120}
   (Q3-56); check_base_measurement przed pierwszym zapytaniem; -dirty wg FRONT_CODE_DIRS i source_commit(repo);
   bazy pilotażowe krzyżowo przez base_strengths_path(..., root=out_dir); żadnego zapisu poza out_dir.
2. I-D27 część potoku: stages.check_targets_manifest; "tgt" w RUN_ROOT_ITEMS (run root <commit>-tgt); ITEMS bez
   zmian; nowe pliki configs/pipeline/v006-nb201-targets.yaml i configs/search_spaces/v006_tgt__*.yaml (item: TGT,
   source_seed: null) — istniejących plików w configs/ nie zmieniaj; scripts/v006_nb201_targets.py z
   build_nb201_targets(run_root, *, front_dir, out_dir, repo) -> Path i main(argv).
3. Niczego nie uruchamiaj na prawdziwych danych (kalibracja, pomiar, cele — dopiero na polecenie autora po commicie).
Zakazy, wymagania wobec kodu i środowisko testów jak w g4/v006-implementer-prompt-g4d-1.md; testów nie zmieniaj
(niezgodność testu z kartą → pytanie I2-…). # OPEN I2-25 zostaje (runda R10, oracle).

Kryterium końca: python -m pytest implementation/lib/tests/v006/level1 -q oraz implementation/experiments/tests/v006 -q
(z P3NET_NB201_DATA) — wszystko zielone. Na koniec: pliki zmienione, wynik pytest, nowe pytania I2-….
```

# Poprawki po raporcie I2 (2026-11-30)

Kolejność: T3 (runda R9-4) → sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-r9-impl-2.txt`, autor kart) →
I2 (runda R9-2).

## T3 — runda R9-4

```
Runda R9, sesja 3, runda 4. Przeczytaj §13.21 w notes/plans/v006/g3/v006-interfaces.md, rejestr R9-I
w notes/plans/v006/g1/v006-g1-decisions.md i rundę 35 w notes/plans/v006/g4/v006-g4-answers.md. Przy sprzeczności
z §13.19 i §13.20 obowiązuje §13.21.

Zakres (implementation/experiments/tests/v006/):
1. I2-29: test_v006_g4d_r17.py — konfiguracje źródeł NB201 to 12 plików (dochodzą v006_tgt__*); pozostałe asercje
   bez zmian, także dla nowych plików.
2. I2-30: testy odmów run_item dla item: TGT (zła metoda, instancja, seed, b; obecny fold) + przypadek przyjęty.
3. I2-31: plik w quarantine/ pominięty; plik TGT ze złą metodą, b albo seedem → ValueError; inny JSON ignorowany.
4. I2-32: test_W_D24_targets_file_fields — różne fronty atrapy per zbiór; front_sha256 = mapa {instancja: sha256}.
5. I2-33 pkt 4: build_nb201_targets przy repo z "-dirty" → ValueError przed odczytem frontów i śladów, bez pliku celów.
6. I2-34 / R9-I: W-H9 w test_v006_harness.py według §13.21; dodaj kontrolę negatywną (zmieniony i usunięty plik
   z f6925d70b w tymczasowym repo → wykryte, także po commicie; zmiana nowszego pliku → nie).
7. Jak dotąd: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; niejasności → QUESTIONS_3.md
   (runda R9-4) i marker mark.needs_clarification; zaktualizuj COVERAGE_3.md, opisz każdy zmieniony test.

Na koniec: które testy padają i dlaczego (przed I2 oczekiwany tylko punkt 5), pozostałe markery, pytania; czas trzech
najdłuższych testów (--durations=3).
```

## I2 — runda R9-2 (po T3 i nowych sumach kontrolnych SHA-256)

```
Runda R9, implementujący sesja 2, runda 2. Przeczytaj §13.21 w notes/plans/v006/g3/v006-interfaces.md i rundę 35
w notes/plans/v006/g4/v006-g4-answers.md. Sumy kontrolne SHA-256 testów:
notes/plans/v006/g4/tests-v006-sha256-before-r9-impl-2.txt.

Zadania:
1. I2-33 pkt 4: build_nb201_targets odmawia (ValueError) przy source_commit(repo) z "-dirty", przed odczytem frontów
   i śladów; pliku celów nie zapisuje.
2. Zdejmij # OPEN I2-29–I2-34 w kodzie i pliku pytań (odpowiedzi: runda 35). # OPEN I2-25 zostaje.
3. Zmierz i zgłoś, skąd ~48 min testu test_W_D23_calibrate_file_equals_calibrate_n_plus_source_commit (profil na
   atrapie, bez zmiany kodu calibrate_n; bez prawdziwych danych).
Zakazy, wymagania wobec kodu i środowisko testów jak w g4/v006-implementer-prompt-g4d-1.md; testów nie zmieniaj
(niezgodność testu z kartą → pytanie I2-…). Niczego nie uruchamiaj na prawdziwych danych.

Kryterium końca: python -m pytest implementation/lib/tests/v006/level1 -q oraz implementation/experiments/tests/v006 -q
(z P3NET_NB201_DATA) — wszystko zielone. Na koniec: pliki zmienione, wynik pytest, wynik zadania 3, nowe pytania I2-….
```
