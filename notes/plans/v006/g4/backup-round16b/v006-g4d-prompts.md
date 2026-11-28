# G4d — prompty (2026-11-28)

Kolejność: najpierw **T1 i T3** (równolegle, w tych samych zakładkach co wcześniej); po ich zakończeniu autor kart
zapisuje odciski testów; dopiero potem prompty I1 i I2 (dostaniesz je wtedy).

---

## T1 — autor testów, sesja 1 (G4d)

```
Runda G4d, sesja 1. Przeczytaj §13 w notes/plans/v006/g3/v006-interfaces.md (zatwierdzony 2026-11-28) i źródła, do
których odsyła: w notes/plans/v006/g1/v006-g1-decisions.md wpisy R2-D20a, R2-D20b, A11a, R4 oraz A1, TOST, EX3/Y, EX4
(algorytmy — rejestr jest wiążący); w notes/plans/v006/v006-sources/elympus-domain-graph.md koniec §14 (D-G4c, D-G4d,
D-G4e, D-G13a, D-G15a, D-G15b, ramiona KG-f1/KG-f2) i poprawiony W-G12.

Zadania:
1. Popraw test_W_G12_q_r_star_equal_q_star_same_config_as_kg: R2-D20a — KG-losowy przy q_r* = q* NIE jest KG
   (k(q_r*) krawędzi, strumień seed + 10⁶, graf ≠ KG przy ustalonym seedzie). Zmień nazwę i docstring.
2. Napisz testy własności W-D1, W-D3–W-D7, W-D8 (część graph/arms), W-D12–W-D16 (13.1 bez I-D2, 13.2, 13.4, 13.5).
   Test (B), TOST, Y i klasę mocy sprawdzaj na przykładach policzonych ręcznie z definicji w rejestrze.
3. Pliki: dopisz do istniejących plików sesji 1 albo nowe test_g4d_*.py w implementation/lib/tests/v006/level1/.
4. Niejasności → QUESTIONS_1.md, runda G4d (numeracja dalej), z markerem needs_clarification. Nie czytaj kodu
   implementacji. Zaktualizuj COVERAGE_1.md.

Na koniec: liczba nowych i zmienionych testów, pytania.
```

---

## T3 — autor testów, sesja 3 (G4d)

```
Runda G4d, sesja 3. Przeczytaj §13 w notes/plans/v006/g3/v006-interfaces.md (zatwierdzony 2026-11-28) oraz w
notes/plans/v006/g1/v006-g1-decisions.md wpisy A11 i A11a (zamknięta lista EX1–EX6), A4, A10, EX4, N-4, R4.

Zadania:
1. Napisz testy własności W-D2 (oracle bez pliku → odmowa przed pierwszą ewaluacją), W-D8 (część potoku: run
   selekcji bez fold → odmowa), W-D9–W-D11 (check_manifest wg A11a, A4, logi A10/EX4), W-D17 (plany
   v006-selection.yaml, v006-pilots.yaml, v006-nhb2plus-baselines.yaml; liczby runów; N-5 przed N-4), W-D18, W-D19.
   Także: v006.yaml z ramionami KG-f1/KG-f2 (W-D7: 120 runów, łącznie 4 740) — zaktualizuj test W-C6, który dziś
   oczekuje 4 620.
2. Pliki: implementation/experiments/tests/v006/test_v006_g4d.py (+ istniejące pliki sesji 3, gdy zmiana dotyczy
   ich testów). Na atrapach; bez danych instancji docelowych; W-D19 bez otwierania danych (test na atrapie czytnika).
3. Niejasności → QUESTIONS_3.md, runda G4d, z markerem needs_clarification. Nie czytaj kodu implementacji.
   Zaktualizuj COVERAGE_3.md.

Na koniec: liczba nowych i zmienionych testów, pytania.
```

---

# G4d, runda 2 testerów — po odpowiedziach (runda 12, 2026-11-28)

## T1 — autor testów, sesja 1 (G4d, runda 2)

```
Runda G4d, sesja 1, runda 2. Przeczytaj odpowiedzi na Twoje pytania: notes/plans/v006/g4/v006-g4-answers.md, „Runda 12”
(tabela „Autor testów 1” i sekcja „Rozstrzygnięcia sprzeczności”), §13.8 w notes/plans/v006/g3/v006-interfaces.md oraz
wpis R5 i poprawione A11a, A10, R2-D10, EX4 w notes/plans/v006/g1/v006-g1-decisions.md.

Zadania:
1. Zdejmij markery needs_clarification Q1-44–Q1-55 tam, gdzie odpowiedź rozstrzyga; testy dopasuj do odpowiedzi
   (m.in. Q1-45: liczenie wpisów NB201 bez klucza "fold"; Q1-47: EXPLORATORY_ARMS, ARMS bez zmian; Q1-49: równość
   pól wg (b); Q1-52 (iv): status "no_result"; Q1-54: power_class z n_pilot = 15 — przelicz przykłady ręczne).
2. Dopisz testy dotąd pominięte: y_pilot (Q1-55: przykład ręczny obu modeli, δ(0) = 0, δ niemalejące, Y = None przy
   braku r), targets_from_traces i targets_from_v005 z atrapą indicator i syntetycznymi rekordami wg podanego schematu
   (Q1-51), measure_source (Q1-50: odmowa instancji docelowej, seed i pochodzenie w manifeście), TOST z h_k / s_k / B_k /
   N_B (Q1-53), main_measure(horizon=100) — cele {50, 75, 100}, brak = 101 (I-D17a).
3. Nadal: nie czytaj kodu implementacji; nowe niejasności → QUESTIONS_1.md (runda G4d-2); zaktualizuj COVERAGE_1.md.

Na koniec: liczba nowych, zmienionych i odznaczonych testów, pozostałe markery, pytania.
```

## T3 — autor testów, sesja 3 (G4d, runda 2)

```
Runda G4d, sesja 3, runda 2. Przeczytaj odpowiedzi na Twoje pytania: notes/plans/v006/g4/v006-g4-answers.md, „Runda 12”
(tabela „Autor testów 3” i sekcja „Rozstrzygnięcia sprzeczności”), §13.8 w notes/plans/v006/g3/v006-interfaces.md oraz
wpis R5 i poprawione A11a, EX4 w notes/plans/v006/g1/v006-g1-decisions.md.

Zadania:
1. Zdejmij markery needs_clarification Q3-28–Q3-36 tam, gdzie odpowiedź rozstrzyga; testy dopasuj do odpowiedzi
   (m.in. Q3-28: odmowa symetryczna — zwykłe ramię z plikiem "oracle": true; Q3-29: fold tylko przy item EX1;
   Q3-30: check_manifest(..., g6a_hash_at=...); Q3-32: raport A10 z polami item, zones, B_bar_star, runs, failures;
   Q3-35: znacznik G6B_FROZEN.json; Q3-36: atrapa pandas.read_parquet i odczytu schematu).
2. R5-A: ITEMS i plany po zmianie — EX2 seedy 31–45, 150 runów; EX3 bez runów ("from": "EX2"), manifest runu z
   item EX3 odrzucany; EX4 seedy 46–60, 150 runów; W-D17: v006-pilots.yaml EX2 150, EX4 150, EX5 160, EX6 42.
3. Q3-34: test na prawdziwym results/** zastąp testem stages.check_n4_start na tymczasowym repo git (plan w commicie
   starszym niż manifest N-4, zgodny sha256 — przechodzi; brak commitu albo inny sha256 — odmowa).
4. W-D8: nazwa pliku sił per fold wg kodowania §12.1 (FCNet__protein__FCNet__slice__fold.json).
5. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_3.md
   (runda G4d-2); zaktualizuj COVERAGE_3.md.

Na koniec: liczba nowych, zmienionych i odznaczonych testów, pozostałe markery, pytania.
```

# G4d, runda 3 testerów (2026-11-28)

## T1

```
Runda G4d, sesja 1, runda 3. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 13” (Autor testów 1),
§13.9 w notes/plans/v006/g3/v006-interfaces.md i wpis R6 w notes/plans/v006/g1/v006-g1-decisions.md.

Zadania:
1. Zdejmij markery Q1-56–Q1-59 tam, gdzie odpowiedź rozstrzyga; testy dopasuj (Q1-56: historia pod "history"
   najwyższego poziomu pliku runu, rekord v006 pod "v006", śladów nie ma w pliku; Q1-57: substrat z query(genotype)
   -> (f1, f2), wynik z kluczami D, N, sigma, manifest; Q1-58: per_stratum z h_k, s_k, B_k, delta_k, c_k, n_k;
   Q1-59: indicator obowiązkowy, rekordy raw/v005_*.json, cell_check = równość historii).
2. Nowe testy indicator_traces (R6-A, R6-B): jeden klucz wg przestrzeni; przestrzeń spoza tabeli → ValueError;
   na syntetycznej historii wynik równy wartości funkcji analysis_v005 (atrapa frontu i granic, bez prawdziwych danych).
3. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_1.md
   (runda G4d-3); zaktualizuj COVERAGE_1.md.

Na koniec: liczba nowych, zmienionych i odznaczonych testów, pozostałe markery, pytania.
```

## T3

```
Runda G4d, sesja 3, runda 3. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 13” (Autor testów 3)
i §13.9 w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. Zdejmij markery Q3-37 (odmowa: treść z commitu starszego niż created_at == n5_plan_sha256 == bieżący plik)
   i Q3-38 (jedyne API schematu: pyarrow.parquet.read_schema; atrapa tylko tej drogi, każda inna = błąd testu).
2. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_3.md
   (runda G4d-3); zaktualizuj COVERAGE_3.md.

Na koniec: liczba nowych, zmienionych i odznaczonych testów, pozostałe markery, pytania.
```

## T3 — dopisek do rundy 3 (2026-11-28, fronty źródeł NB201)

```
Dopisek do rundy G4d, sesja 3, runda 3. Przeczytaj w notes/plans/v006/g3/v006-interfaces.md §13.9 punkty I-D23
i W-D20 oraz wpis R6-C w notes/plans/v006/g1/v006-g1-decisions.md.

Zadanie: testy W-D20 dla scripts/v006_build_source_fronts.py (build_source_front) — wyłącznie na atrapie substratu
z query(genotype) -> (f1, f2) i małej atrapie przestrzeni; bez danych NATS i HW-NAS-Bench; out_dir w tmp_path.
Sprawdź: odmowę zbioru spoza (cifar100, ImageNet16-120) przed dostępem do danych; source_seed tylko z space_config
(brak pola → ValueError); front = zbiór niezdominowany policzony niezależnie w teście (remisy, duplikaty, komórki
niepoprawne); n_enumerated, n_valid; pola pliku i sha256; odmowę nadpisania bez overwrite=True.
Nowe niejasności → QUESTIONS_3.md (runda G4d-3); zaktualizuj COVERAGE_3.md.

Na koniec: liczba nowych testów, markery, pytania.
```

# G4d, runda 4 testerów (2026-11-28)

## T1

```
Runda G4d, sesja 1, runda 4. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 14” (Autor testów 1)
i §13.10 w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. Zdejmij markery Q1-60–Q1-63 tam, gdzie odpowiedź rozstrzyga; testy dopasuj (Q1-60: prefix_of w "v006", budget
   i evaluations_used najwyższego poziomu = 100; Q1-61: space = nazwa instancji v006, front / bounds / front_dir
   jako parametry zamiast monkeypatch, granice {"f1": [lo, hi], "f2": [lo, hi]}; Q1-62: jeden klucz, indicator(history,
   space), brak rekordu komórki → ValueError; Q1-63: hash z kluczami budżetów jako str, sprawdzalny z samego pliku).
2. Nowe testy: indicator_traces dla NB201/cifar100 i NB201/ImageNet16-120 czyta plik w formacie I-D23 z front_dir
   (tmp_path) i daje IGD+ równe liczonemu w teście; II-Plus z podanymi bounds daje HV; cell_check przy braku
   rekordu komórki → ValueError.
3. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_1.md
   (runda G4d-4); zaktualizuj COVERAGE_1.md.

Na koniec: liczba nowych, zmienionych i odznaczonych testów, pozostałe markery, pytania.
```

## T3

```
Runda G4d, sesja 3, runda 4. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 14” (Autor testów 3)
i §13.10 w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. Zdejmij markery Q3-39 i Q3-40; testy dopasuj: atrapa przestrzeni przez parametr space=(SearchSpace, validity)
   zamiast podmiany nazw w modułach; odmowa nadpisania = FileExistsError przed pierwszym zapytaniem, overwrite
   jako argument nazwany.
2. Nowy test Q3-41: dataset != space_config["dataset"] → ValueError przed dostępem do danych (nic nie zbudowane,
   nic nie zapisane). Pola pliku: search_space = "NB201/<dataset>", substrate = "NB201SourceSubstrate", objectives
   = opis z §13.10.
3. Odczyt pliku frontu przez indicator_traces testuje autor testów 1 — nie dopisuj go.
4. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_3.md
   (runda G4d-4); zaktualizuj COVERAGE_3.md.

Na koniec: liczba nowych, zmienionych i odznaczonych testów, pozostałe markery, pytania.
```

# G4d, runda 5 testerów (2026-11-28)

## T1

```
Runda G4d, sesja 1, runda 5. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 15” i §13.11
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. V005_KEY: import z p3net.v006.measure_base; test pełnej tabeli 9 przestrzeni z §13.11; targets_from_v005
   na syntetycznych rekordach dla wszystkich 9 kluczy (indicator dostaje nazwę instancji v006).
2. indicator_traces i plik I-D23: brak pliku → FileNotFoundError; search_space ≠ space → ValueError;
   sha256 frontu ≠ zapisanemu → ValueError.
3. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_1.md
   (runda G4d-5); zaktualizuj COVERAGE_1.md.

Na koniec: liczba nowych i zmienionych testów, pozostałe markery, pytania.
```

## T3

```
Runda G4d, sesja 3, runda 5. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 15” i §13.11
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. source_commit (W-D20): na tymczasowym repo git — czyste drzewo → 40 znaków hex; zmiana w pliku śledzonym
   albo nowy nieśledzony plik w jednym z katalogów z §13.11 → przyrostek -dirty; zmiana poza tymi katalogami → bez
   przyrostka.
2. stages.check_front_for_hash(front_file): odmowa (ValueError) przy -dirty, przy złym formacie source_commit
   i przy niezgodnym sha256 frontu; poprawny plik przechodzi.
3. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_3.md
   (runda G4d-5); zaktualizuj COVERAGE_3.md.

Na koniec: liczba nowych i zmienionych testów, pozostałe markery, pytania.
```

# G4d, runda 6 testerów (2026-11-28) — tylko T3

## T3

```
Runda G4d, sesja 3, runda 6. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 16” i §13.12
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. Zdejmij marker Q3-44 (repo=REPO_ROOT jako argument nazwany build_source_front); test sygnatury uzupełnij o repo.
2. Q3-45: (i) zostaje jak w teście (library_notes poza lib); (ii) nowe testy: brak source_commit albo sha256 →
   ValueError w check_front_for_hash; (iii) nowy test: wielkie litery hex → ValueError.
3. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_3.md
   (runda G4d-6); zaktualizuj COVERAGE_3.md.

Na koniec: liczba nowych i zmienionych testów, pozostałe markery, pytania.
```
