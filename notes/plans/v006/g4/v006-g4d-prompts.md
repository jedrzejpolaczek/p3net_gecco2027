# G4d — prompty (2026-11-28)

Kolejność: najpierw **T1 i T3** (równolegle, w tych samych zakładkach co wcześniej); po ich zakończeniu autor kart
zapisuje sumy kontrolne SHA-256 testów; dopiero potem prompty I1 i I2 (dostaniesz je wtedy).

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

# G4d — prompty implementujących (2026-11-28)

Sumy kontrolne SHA-256 testów przed implementacją: `g4/tests-v006-sha256-before-g4d-impl.txt` (28 plików, 0 markerów
`needs_clarification`). I1 i I2 mogą pracować równolegle; zakresy są rozłączne.

## I1 — implementujący, sesja 1 (G4d)

```
Runda G4d, implementujący sesja 1. Zakres: poprawki po recenzji 3 i przygotowanie G6a w modułach biblioteki oraz
nowy moduł śladów wskaźników.

Co czytać:
1. notes/plans/v006/g3/v006-interfaces.md — jedyne źródło sygnatur: §13 (13.1–13.12); przy sprzeczności obowiązuje
   punkt późniejszy (13.12 > 13.11 > … > 13.1 > §10 > §1–§8).
2. notes/plans/v006/g4/v006-g4-answers.md — rundy 12–16 (odpowiedzi dla autorów testów, wiążące).
3. notes/plans/v006/g1/v006-g1-decisions.md — wpisy R5 (R5-A, R5-B, R5-C), R6 (R6-A, R6-B, R6-C), A1, A10, A11a,
   EX4, R2-D10, TOST; karta notes/plans/v006/v006-sources/elympus-domain-graph.md (D-G4c, D-G12, D-G12a, D-G13a).
4. Kod: implementation/lib/src/p3net/v006/ (graph, arms, measures, analysis), experiments/analysis_v005/
   (metrics.py, fronts.py, spec.py — tylko import).

Twój zakres (moduły):
- p3net.v006.graph: sigma_estimate, noise_strength, calibrate_from_replicas, plan kalibracji (22 wpisy),
  reference_graph, plik sił per fold (§13.8).
- p3net.v006.arms: EXPLORATORY_ARMS, prefix_record (§13.8, §13.10).
- p3net.v006.measures: main_measure(..., horizon=HORIZON) (I-D17a).
- p3net.v006.analysis: CONTRAST_IDS, test_b, tost (h_k, s_k, B_k, N_B, per_stratum, seed), power_class(n_pilot),
  y_pilot (§13.8, §13.9).
- p3net.v006.measure_base (nowy): measure_source, targets_from_traces, targets_from_v005, V005_KEY (§13.4, §13.8–§13.11).
- implementation/experiments/analysis_v006/traces.py (nowy, z __init__.py): indicator_traces (§13.9–§13.11, R6-A,
  R6-B); importuje V005_KEY z measure_base i funkcje analysis_v005 bez zmian.
Nowe pliki wolno dodawać tylko w lib/src/p3net/v006/ i experiments/analysis_v006/.

Do sprawdzenia i zgłoszenia (NIESPRAWDZONE w rundach 12–13): czy każda ewaluacja daje zdarzenie "evaluation"
w mechanism_log (liczba zdarzeń = evaluations_used; elympus.py:216) — jeśli nie, pytanie I1-…, nie obchodź.

Testy sesji 1: implementation/lib/tests/v006/level1/ (test_g4d_graph.py, test_g4d_arms.py, test_g4d_stats.py,
test_g4d_targets.py, test_g4d_traces.py oraz wcześniejsze pliki sesji 1) — czytaj, uruchamiaj, nie zmieniaj.

Zakazy (jak w G4a–G4c):
- Nie zmieniaj niczego w implementation/lib/tests/ ani implementation/experiments/tests/ (także conftest.py,
  COVERAGE_*, QUESTIONS_*). Autor kart sprawdza to plikiem notes/plans/v006/g4/tests-v006-sha256-before-g4d-impl.txt.
- Nie zmieniaj kodu v005 (lib/src/p3net/v005/, experiments/analysis_v005/, run_experiment.py i inne pliki v005:
  AST = c674c91e, R2-D17) ani istniejących plików w implementation/experiments/configs/ spoza plików *v006*.
  Kod v005 czytaj i importuj, nie kopiuj.
- Bez wycieku: nie otwieraj i nie odpytuj danych instancji docelowych (NB201 cifar10-valid i cifar10, JAHS, FCNet,
  NAS-HPO-Bench-II, NAS-HPO-Bench-II-Plus) ani prawdziwych frontów i granic w results/reference_fronts/. Testy działają
  na atrapach.
- Niejasność karty lub interfejsu: nie rozstrzygaj sam. Dopisz pytanie do notes/plans/v006/v006-implementer-questions.md
  (sekcja „G4d”, numeracja I1-…, dalej od ostatniego numeru; karta / wiersz, obie interpretacje, testy). Zaimplementuj
  interpretację najbliższą karcie, oznacz `# OPEN I1-xx`. Testu sprzecznego z kartą nie obchodź — zostaw czerwony.
- Nie commituj. Nie uruchamiaj jobów, benchmarków ani skryptów obliczeniowych (S15/S21, S23, fronty, D-G4c) — tylko
  testy. Bez sieci i GPU.

Wymagania wobec kodu: docstring z ID decyzji i własności (D-…, I-D…, W-…, R5-…, R6-…); determinizm tylko z jawnych
seedów i strumieni z interfejsu; stałe implementacji jako nazwane stałe z ID decyzji — nie wymyślaj stałych, których
nie ma w karcie; styl jak p3net/v005; ruff bez uwag poza długością linii.

Testy uruchamiaj w implementation/experiments/.venv z P3NET_NB201_DATA=implementation/experiments/data/cache.

Kryterium końca: python -m pytest implementation/lib/tests/v006/level1 -q — wszystkie testy sesji 1 przechodzą poza
pomijanymi z braku danych (marker nb201_data) i testami z zapisanym pytaniem (lista w podsumowaniu); testy sesji 2
i 3 nie mogą zacząć padać.

Na koniec: lista plików nowych i zmienionych; wynik pytest (liczby passed / failed / skipped / error); nowe pytania
I1-…; wynik sprawdzenia zdarzeń "evaluation".
```

## I2 — implementujący, sesja 2 (G4d; potok, strażniki, skrypty)

```
Runda G4d, implementujący sesja 2. Zakres: potok v006 — strażniki etapów, plany pilotaży, konfiguracje, skrypt S23
i skrypt frontów źródeł NB201.

Co czytać:
1. notes/plans/v006/g3/v006-interfaces.md — §13 (13.1–13.12, punkt późniejszy ma pierwszeństwo), §12.1 (pliki
   i nazwy), §11.1 (źródła NB201).
2. notes/plans/v006/g4/v006-g4-answers.md — rundy 12–16 (tabele „Autor testów 3”).
3. notes/plans/v006/g1/v006-g1-decisions.md — R5-A (EX2 seedy 31–45, 150 runów; EX3 0 runów z EX2; EX4 seedy 46–60,
   150 runów), R5-B, R6-C, A10, A11a, N-4 / N-5; notes/plans/v006/v006-sources/nashpobench2plus.md (N-1, S23).
4. Kod: implementation/experiments/scripts/run_experiment_v006.py, experiments/methods/v006_adapter.py,
   experiments/substrates/v006_substrates.py, lib/src/p3net/v006/benchmarks/nb201_source.py,
   experiments/analysis_v005/fronts.py (tylko import: nondominated, FRONT_DIR).

Twój zakres:
- p3net.v006.stages (nowy): check_manifest(..., g6a_hash_at=None), check_base_measurement, closed_report (pola A10),
  check_n4_start(manifest, plan_path, *, repo), freeze_base_dir + G6B_FROZEN.json, check_front_for_hash (§13.8,
  §13.11, §13.12); run_root_for(*, commit, item).
- Strażniki w moście / run_single_v006: flaga "oracle" (Q3-28), item + fold (fold tylko przy EX1), nieznana instancja,
  EX3 bez manifestu runu; base_strengths_path z fold wg §12.1.
- Konfiguracje (tylko pliki *v006*): KG-f1 i KG-f2 w configs/pipeline/v006.yaml (EXPLORATORY_ARMS, tylko
  NB201/cifar10-valid), plany pilotaży / selekcji / N-5 (W-D17: EX2 150, EX4 150, EX5 160, EX6 42; item "EX1"
  w selekcji), konfiguracje przestrzeni źródłowych NB201 cifar100 i ImageNet16-120 z polami dataset i source_seed
  (zamyka OPEN I2-16; wartość source_seed wg §11.1 — jeśli karta jej nie ustala, pytanie I2-…, nie wybieraj sam).
- scripts/v006_s23_cellcodes.py: count_distinct_cellcodes(paths) — schemat wyłącznie pyarrow.parquet.read_schema,
  potem pd.read_parquet(..., columns=[cellcode_*]) (§13.8, §13.9).
- scripts/v006_build_source_fronts.py: build_source_front(dataset, *, space_config, substrate=None, space=None,
  out_dir=FRONT_DIR, overwrite=False, repo=REPO_ROOT), source_commit(repo) (I-D23, W-D20, §13.10–§13.12).
Nowe pliki wolno dodawać w lib/src/p3net/v006/, experiments/scripts/ (pliki v006_*), experiments/configs/ (pliki *v006*).
Moduły sesji 1 (graph, arms, measures, analysis, measure_base, analysis_v006) powstają równolegle — nie pisz ich;
typy bierz z interfejsu.

Testy sesji 3: implementation/experiments/tests/v006/ (test_v006_g4d.py, test_v006_source_fronts.py,
test_v006_pipeline.py, test_v006_harness.py, conftest.py) — czytaj, uruchamiaj, nie zmieniaj. Testy, które wymagają
modułów sesji 1, mogą padać do końca jej rundy — wypisz je osobno.

Zakazy (jak w G4a–G4c):
- Nie zmieniaj niczego w implementation/lib/tests/ ani implementation/experiments/tests/ (także conftest.py,
  COVERAGE_*, QUESTIONS_*). Autor kart sprawdza to plikiem notes/plans/v006/g4/tests-v006-sha256-before-g4d-impl.txt.
- Nie zmieniaj kodu v005 (lib/src/p3net/v005/, experiments/analysis_v005/, run_experiment.py i inne pliki v005:
  AST = c674c91e, R2-D17) ani istniejących plików w implementation/experiments/configs/ spoza plików *v006*.
  Kod v005 czytaj i importuj, nie kopiuj.
- Bez wycieku: nie otwieraj i nie odpytuj danych instancji docelowych (NB201 cifar10-valid i cifar10, JAHS, FCNet,
  NAS-HPO-Bench-II, NAS-HPO-Bench-II-Plus) ani prawdziwych frontów i granic w results/reference_fronts/. Testy działają
  na atrapach.
- Niejasność karty lub interfejsu: nie rozstrzygaj sam. Dopisz pytanie do notes/plans/v006/v006-implementer-questions.md
  (sekcja „G4d”, numeracja I2-…, dalej od ostatniego numeru; karta / wiersz, obie interpretacje, testy). Zaimplementuj
  interpretację najbliższą karcie, oznacz `# OPEN I2-xx`. Testu sprzecznego z kartą nie obchodź — zostaw czerwony.
- Nie commituj. Nie uruchamiaj jobów, benchmarków ani skryptów obliczeniowych (S15/S21, S23, fronty, D-G4c) — tylko
  testy. Bez sieci i GPU.

Wymagania wobec kodu: docstring z ID decyzji i własności (D-…, I-D…, W-…, R5-…, R6-…); determinizm tylko z jawnych
seedów i strumieni z interfejsu; stałe implementacji jako nazwane stałe z ID decyzji — nie wymyślaj stałych, których
nie ma w karcie; styl jak p3net/v005; ruff bez uwag poza długością linii.

Testy uruchamiaj w implementation/experiments/.venv z P3NET_NB201_DATA=implementation/experiments/data/cache.

Kryterium końca: python -m pytest implementation/experiments/tests/v006 -q — wszystkie testy przechodzą poza
pomijanymi z braku danych lub środowiska II-Plus (wypisz osobno), testami zależnymi od modułów sesji 1 (wypisz)
i testami z zapisanym pytaniem.

Na koniec: lista plików nowych i zmienionych; wynik pytest (liczby); nowe pytania I2-…; wartość source_seed
w konfiguracjach źródeł i jej źródło w karcie.
```

# G4d, runda 7 testerów i runda 2 implementujących (2026-11-28)

Kolejność: T1 i T3 (runda 7) → nowe sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-g4d-impl-2.txt`, autor kart) → I1 i I2
(runda 2, te same zakładki implementujących).

## T1

```
Runda G4d, sesja 1, runda 7. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 17” i §13.13
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. I1-16: test_W_D15_tost_default_seed_is_tost_seed_v006 — dane, przy których przedział bootstrapu zależy od seeda
   (np. różne sumy w parach, ciągły rozkład T*); policz w teście lub w komentarzu, że seedy 1, 2, 3 dają inne "ci"
   niż 20261122 z prawdopodobieństwem bliskim 1. Domyślny seed = 20261122 bez zmian.
2. I1-15: measure_source — "N" = {0: {pair: float}, 1: {pair: float}}, N = noise_level replik 1 i 2 (D-G3); test typu
   int zastąp testem kształtu i wartości na atrapie (identyczne repliki → N = 0).
3. I1-13: prefix_record — pola końca runu None: diagnostics, resources, evaluation_metrics (najwyższy poziom),
   "v006" shadow_evaluations, shadow_checks.
4. I1-14: test_b z contrast="…" daje strumień default_rng([seed, CONTRAST_IDS[contrast]]) (inny wynik niż contrast=None
   na danych, gdzie permutacja ma znaczenie).
5. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_1.md
   (runda G4d-7); zaktualizuj COVERAGE_1.md.

Na koniec: liczba nowych i zmienionych testów, pozostałe markery, pytania.
```

## T3

```
Runda G4d, sesja 3, runda 7. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 17” i §13.13
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. I2-22: wszystkie konfiguracje źródeł NB201 (nb201_source_*_v006.yaml, v006_ex{1,2,4,5}__* na źródłach NB201) mają
   source_seed: null.
2. I2-23: params.q zapisane w rekordzie runu ("v006"["q"]); strażnik odrzuca params.q poza EX1 / EX2 / EX4, poza KG /
   KG-losowy, wartości spoza siatki (5, 10, 20, 30, 50, 75) w EX1 i spoza {10, 30} w EX2 / EX4 → ValueError.
3. I2-24: run EX2 (b = 100) na atrapie: plik runu z budget = evaluations_used = 100, "v006"["prefix_of"] = 350, pola
   końca runu None; historia = prefiks 100 runu b = 350 tego samego seeda.
4. I2-26: plan N-5 ma dokładnie 2 400 pozycji (main 18 × 4, gp 2 × {50, 100}, elympus), bez Q-3 i toru mf.
5. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_3.md
   (runda G4d-7); zaktualizuj COVERAGE_3.md.

Na koniec: liczba nowych i zmienionych testów, pozostałe markery, pytania.
```

## I1 (runda 2, po nowych sumach kontrolnych SHA-256)

```
Runda G4d, implementujący sesja 1, runda 2. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 17” i §13.13
w notes/plans/v006/g3/v006-interfaces.md. Sumy kontrolne SHA-256 testów: notes/plans/v006/g4/tests-v006-sha256-before-g4d-impl-2.txt.

Zadania:
1. I1-13 (b): prefix_record — wszystkie pola końca runu None (lista w §13.13); zdejmij # OPEN I1-13.
2. I1-14 (a): zostaje; zdejmij # OPEN I1-14, docstring: skrypty analiz potwierdzających podają contrast.
3. I1-15 (c): measure_source — "N" per para (float, noise_level replik 1 i 2); replika 1 i jej seed w manifeście;
   zdejmij # OPEN I1-15.
4. I1-16: bez zmian w kodzie; test poprawił autor testów 1.
Zakazy, wymagania wobec kodu i środowisko testów jak w g4/v006-implementer-prompt-g4d-1.md.

Kryterium końca: python -m pytest implementation/lib/tests/v006/level1 -q — wszystko zielone; testy sesji 3 bez nowych
porażek. Na koniec: pliki zmienione, wynik pytest, nowe pytania I1-….
```

## I2 (runda 2, po nowych sumach kontrolnych SHA-256)

```
Runda G4d, implementujący sesja 2, runda 2. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 17” i §13.13
w notes/plans/v006/g3/v006-interfaces.md, rejestr R7 w notes/plans/v006/g1/v006-g1-decisions.md. Sumy kontrolne SHA-256 testów:
notes/plans/v006/g4/tests-v006-sha256-before-g4d-impl-2.txt.

Zadania:
1. I2-22 (R7-A): source_seed: null zostaje; zdejmij # OPEN I2-22, w konfiguracjach komentarz z R7-A.
2. I2-23 (a): params.q zapisane w "v006"["q"]; strażnik siatki (EX1: 5, 10, 20, 30, 50, 75; EX2 / EX4: 10, 30);
   zdejmij # OPEN I2-23.
3. I2-24 (a): plik runu EX2 jak prefix_record — "v006"["prefix_of"] = 350, budget = evaluations_used = 100, pola końca
   runu None (§13.13); zdejmij # OPEN I2-24.
4. I2-25: bez zmian, # OPEN I2-25 zostaje (runda modułu oracle).
5. I2-26 (R7-B): plan N-5 zostaje (2 400 runów); nagłówek pliku: odwołanie do R7-B zamiast # OPEN I2-26; Q-3 nie
   dopisuj (osobna runda).
6. I2-27 (a): zostaje; zdejmij # OPEN I2-27, docstring z A4.
Zakazy, wymagania wobec kodu i środowisko testów jak w g4/v006-implementer-prompt-g4d-2.md.

Kryterium końca: python -m pytest implementation/experiments/tests/v006 -q — wszystko zielone poza pominiętymi z braku
danych lub środowiska. Na koniec: pliki zmienione, wynik pytest, nowe pytania I2-….
```

# G4d, runda 8 testerów (2026-11-28)

Kolejność: T1 i T3 (runda 8) → nowe sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-g4d-impl-2.txt`, autor
kart) → I1 i I2 (runda 2, prompty wyżej).

## T1

```
Runda G4d, sesja 1, runda 8. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 18” i §13.14
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. Q1-65: N liczone dla tych samych par co D — zdejmij marker z test_W_D13_measure_source_noise_has_same_pairs_as_d.
2. Nadal: bez czytania kodu implementacji; nowe niejasności → QUESTIONS_1.md (runda G4d-8); zaktualizuj COVERAGE_1.md.

Na koniec: pozostałe markery, pytania.
```

## T3

```
Runda G4d, sesja 3, runda 8. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 18” i §13.14
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. Q3-46: odniesienie jak w Twoich testach (konfiguracja źródła bez item, q* = params.q w pliku sił) — zdejmij markery
   z test_I2_24_ex2_history_is_prefix_of_b350_run.
2. Q3-47: w teście pliku runu EX2 dopisz "v006"["budget"] = 100 i "v006"["evaluations_used"] = 100.
3. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_3.md
   (runda G4d-8); zaktualizuj COVERAGE_3.md.

Na koniec: liczba zmienionych testów, pozostałe markery, pytania.
```

# G4d, runda 9 testera T3 i runda 3 implementującego I2 (2026-11-28)

Kolejność: T3 (runda 9) → nowe sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-g4d-impl-3.txt`, autor kart)
→ I2 (runda 3). T1 i I1 bez zadań.

## T3

```
Runda G4d, sesja 3, runda 9. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 19” i §13.15
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. I2-28 (c): na atrapie, bez params.q: klucz "v006"["q"] obecny w każdym pliku runu; KG = q* z pliku sił, KG-losowy
   = q_r* z pliku sił, V0 / weak / bad / V0-v005-order → None; z params.q (EX1, EX2, EX4) = params.q.
2. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_3.md
   (runda G4d-9); zaktualizuj COVERAGE_3.md.

Na koniec: liczba nowych i zmienionych testów, pozostałe markery, pytania.
```

## I2 (runda 3, po nowych sumach kontrolnych SHA-256)

```
Runda G4d, implementujący sesja 2, runda 3. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 19” i „Runda 20” oraz §13.15
w notes/plans/v006/g3/v006-interfaces.md. Sumy kontrolne SHA-256 testów:
notes/plans/v006/g4/tests-v006-sha256-before-g4d-impl-3.txt.

Zadania:
1. I2-28 (c): "v006"["q"] w każdym pliku runu = q użyte przez ramię (params.q albo q* / q_r* z pliku sił); None dla
   ramion v006 bez q; MO-LS bez rekordu "v006" (W-H1); zdejmij # OPEN I2-28.
2. # OPEN I2-25 zostaje (runda modułu oracle).
Zakazy, wymagania wobec kodu i środowisko testów jak w g4/v006-implementer-prompt-g4d-2.md.

Kryterium końca: python -m pytest implementation/experiments/tests/v006 -q oraz implementation/lib/tests/v006/level1 -q
— wszystko zielone poza pominiętymi z braku danych lub środowiska. Na koniec: pliki zmienione, wynik pytest, nowe
pytania I2-….
```

# G4d, runda 10 testera T3 (2026-11-28)

Kolejność: T3 (runda 10) → sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-g4d-impl-3.txt`, autor kart) →
I2 (runda 3, prompt wyżej, bez zmian).

## T3

```
Runda G4d, sesja 3, runda 10. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 20” i poprawkę §13.15
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. Q3-48: test MO-LS — plik runu MO-LS nie ma klucza "v006" (W-H1); zdejmij marker.
2. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_3.md
   (runda G4d-10); zaktualizuj COVERAGE_3.md.

Na koniec: liczba zmienionych testów, pozostałe markery, pytania.
```

# G4d, runda 11 testera T3 i runda 4 implementującego I2 (2026-11-28)

Kolejność: T3 (runda 11) → sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-g4d-impl-4.txt`, autor kart) →
I2 (runda 4).

## T3

```
Runda G4d, sesja 3, runda 11. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 21” i poprawkę §13.15
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. weak i bad: "v006"["q"] = q* z pliku sił (nie None) — na obu plikach sił z testów KG ((20, 30) i (5, 75)); None
   zostaje tylko dla V0 i V0-v005-order.
2. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_3.md
   (runda G4d-11); zaktualizuj COVERAGE_3.md.

Na koniec: liczba zmienionych testów, pozostałe markery, pytania.
```

## I2 (runda 4, po nowych sumach kontrolnych SHA-256)

```
Runda G4d, implementujący sesja 2, runda 4. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 21” i poprawkę
§13.15 w notes/plans/v006/g3/v006-interfaces.md. Sumy kontrolne SHA-256 testów:
notes/plans/v006/g4/tests-v006-sha256-before-g4d-impl-4.txt.

Zadania:
1. Q_USED_OF: weak i bad → q* (graf = perturbed_graph grafu KG z q*); None tylko V0 i V0-v005-order.
2. # OPEN I2-25 zostaje.
Zakazy, wymagania wobec kodu i środowisko testów jak w g4/v006-implementer-prompt-g4d-2.md.

Kryterium końca: python -m pytest implementation/experiments/tests/v006 -q oraz implementation/lib/tests/v006/level1 -q
(z P3NET_NB201_DATA) — wszystko zielone. Na koniec: pliki zmienione, wynik pytest, nowe pytania I2-….
```

# G4d, runda 9 testera T1 i runda 3 implementującego I1 (2026-11-28) — wejście testu (B) i TOST

Kolejność: T1 (runda 9) → sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-g4d-impl-5.txt`, autor kart) →
I1 (runda 3).

## T1

```
Runda G4d, sesja 1, runda 9. Przeczytaj notes/plans/v006/g3/v006-interfaces.md §13.16 i rejestr R8-A
w notes/plans/v006/g1/v006-g1-decisions.md.

Zadania:
1. test_b i tost: wartość niecałkowita w parze (np. 117.33) → ValueError; float o wartości całkowitej (351.0) przyjęty
   i daje wynik równy wejściu int.
2. Przykład regresji: pary (100.4, 100.6), (117.33, 117.67), (120.67, 119.33) ×3 → ValueError (dziś są po cichu obcinane).
3. measures.main_measure_sum: suma tych samych trzech budżetów co main_measure (h = 350 i h = 100); main_measure ==
   main_measure_sum / 3; wynik int; brak celu liczony jako h + 1.
4. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_1.md
   (runda G4d-9); zaktualizuj COVERAGE_1.md.

Na koniec: liczba nowych i zmienionych testów, pozostałe markery, pytania.
```

## ~~I1 (runda 3, po nowych sumach kontrolnych SHA-256)~~ → zastąpiony rozszerzoną wersją niżej (R8-E, 2026-11-28); nie wklejać

```
Runda G4d, implementujący sesja 1, runda 3. Przeczytaj notes/plans/v006/g3/v006-interfaces.md §13.16 i rejestr R8-A
w notes/plans/v006/g1/v006-g1-decisions.md. Sumy kontrolne SHA-256 testów:
notes/plans/v006/g4/tests-v006-sha256-before-g4d-impl-5.txt.

Zadania:
1. stats._pairs (test_b, tost): bez obcinania; wartość niecałkowita → ValueError (warstwa, indeks pary).
2. measures.main_measure_sum (nowa funkcja, §13.16); main_measure bez zmiany wyniku.
Zakazy, wymagania wobec kodu i środowisko testów jak w g4/v006-implementer-prompt-g4d-1.md.

Kryterium końca: python -m pytest implementation/lib/tests/v006/level1 -q oraz implementation/experiments/tests/v006 -q
(z P3NET_NB201_DATA) — wszystko zielone. Na koniec: pliki zmienione, wynik pytest, nowe pytania I1-….
```

# G4d, runda 10 testera T1 i runda 3 (rozszerzona) implementującego I1 (2026-11-28) — R8-A, R8-E

Kolejność: T1 (runda 10) → sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-g4d-impl-5.txt`, autor kart) →
I1 (runda 3, rozszerzona).

## T1

```
Runda G4d, sesja 1, runda 10. Przeczytaj notes/plans/v006/g3/v006-interfaces.md §13.16 (Q1-66) i §13.17 oraz rejestr
R8-E w notes/plans/v006/g1/v006-g1-decisions.md.

Zadania:
1. Q1-66: komunikat ValueError zawiera nazwę warstwy i indeks pary od 0 (kolejność wejścia) — dopisz sprawdzenie indeksu.
2. R8-E: testy pair_strength, noise_level, calibrate_from_replicas, sigma_estimate i measure_source na prawdziwym układzie
   NB201 — przestrzeń z 6 zmiennymi o domenach ("none", "skip_connect", "nor_conv_1x1", "nor_conv_3x3", "avg_pool_3x3"),
   konteksty z context_lists, atrapa substratu przyjmująca wyłącznie genotypy z nazwami operacji (inne → błąd w atrapie):
   (a) brak wyjątku; (b) każdy genotyp przekazany do f / query ma wszystkie wartości z domen; (c) komórki bez ścieżki
   wejście–wyjście (G0-6) pomijane — f nie jest wołane na żadnym genotypie bez ścieżki; (d) wynik na atrapie addytywnej
   bez szumu: D = 0 dla każdej pary; (e) ten sam wynik co na atrapie z domenami liczbowymi po przetłumaczeniu wartości.
3. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_1.md
   (runda G4d-10); zaktualizuj COVERAGE_1.md.

Na koniec: liczba nowych i zmienionych testów, pozostałe markery, pytania.
```

## I1 (runda 3, rozszerzona; po nowych sumach kontrolnych SHA-256)

```
Runda G4d, implementujący sesja 1, runda 3. Przeczytaj notes/plans/v006/g3/v006-interfaces.md §13.16 i §13.17 oraz
rejestr R8-A i R8-E w notes/plans/v006/g1/v006-g1-decisions.md. Sumy kontrolne SHA-256 testów:
notes/plans/v006/g4/tests-v006-sha256-before-g4d-impl-5.txt.

Zadania:
1. R8-A: stats._pairs (test_b, tost) bez obcinania; wartość niecałkowita → ValueError (warstwa, indeks pary od 0);
   measures.main_measure_sum (§13.16).
2. R8-E: pomiar bazy (graph: pair_strength, noise_level, noise_strength, calibrate_from_replicas; measure_base) w
   kodowaniu przestrzeni (wartości), §13.17; poprawność komórki na wartościach. Kodu v005 nie zmieniaj (is_valid v005
   zostaje) — nowa funkcja w p3net.v006.
3. Sprawdź i zgłoś (pytanie I1-…, nie obchodź): w jakim kodowaniu genotypy trafiają do is_valid v005 w elympus.py
   (:157, :247, :293), gate.py (:159) i w adapterze podczas runów NB201 i II-Plus; czy run na prawdziwej przestrzeni
   NB201 (atrapa substratu) przechodzi.
Zakazy, wymagania wobec kodu i środowisko testów jak w g4/v006-implementer-prompt-g4d-1.md.

Kryterium końca: python -m pytest implementation/lib/tests/v006/level1 -q oraz implementation/experiments/tests/v006 -q
(z P3NET_NB201_DATA) — wszystko zielone. Na koniec: pliki zmienione, wynik pytest, nowe pytania I1-…, wynik
sprawdzenia z zadania 3.
```

# G4d, runda 11 testera T1 (2026-11-29)

Kolejność: T1 (runda 11) → sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-g4d-impl-5.txt`, autor kart) →
I1 (runda 3, rozszerzona, prompt wyżej, bez zmian).

## T1

```
Runda G4d, sesja 1, runda 11. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 25” i uzupełnienie §13.17
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. Q1-67: zdejmij oba markery z testów (c) w test_g4d_nb201_encoding.py (rozpoznanie komórki po domenach, jak
   _is_cell_space v005).
2. Kolejność krawędzi: w docstringu i w COVERAGE_1.md źródło = implementation/lib/src/p3net/v005/common.py:22
   (CELL_EDGES) zamiast g0/v006-g0-checks/nb201_dep.py.
3. Nadal: bez czytania kodu implementacji v006; nowe niejasności → QUESTIONS_1.md (runda G4d-11).

Na koniec: pozostałe markery, pytania.
```

# G4d, runda 12 testera T3 (2026-11-29) — W-H9

Kolejność: T3 (runda 12) → sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-g4d-impl-6.txt`, autor kart) →
przebieg autora kart; runda I2 tylko, jeśli W-H9 jest czerwone.

## T3

```
Runda G4d, sesja 3, runda 12. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 26” i §13.18
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. W-H9: run_single_v006 na prawdziwych konfiguracjach przestrzeni v006 (NB201/cifar10-valid i
   NAS-HPO-Bench-II-Plus/cifar10) z atrapą substratu (przyjmuje wyłącznie genotypy w wartościach domen, liczy zapytania);
   ramiona V0, KG, KG-losowy; b = 350, seed z puli testów.
   (a) atrapa NB201 nie dostaje żadnej komórki bez ścieżki wejście–wyjście (krawędzie CELL_EDGES z
       implementation/lib/src/p3net/v005/common.py:22; ścieżka przez krawędzie różne od 'none');
   (b) liczba zapytań atrapy = evaluations_used + "v006"["shadow_evaluations"] z pliku runu.
   Plik bazy / sił: atrapa jak w istniejących testach KG.
2. Nadal: atrapy, bez danych instancji docelowych, bez czytania kodu implementacji; nowe niejasności → QUESTIONS_3.md
   (runda G4d-12); zaktualizuj COVERAGE_3.md.

Na koniec: liczba nowych testów, wynik (przechodzą / padają), pozostałe markery, pytania.
```

# G4d, runda 13 testera T3 (2026-11-29)

Kolejność: T3 (runda 13) → sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-g4d-impl-6.txt`, autor kart) →
przebieg autora kart.

## T3

```
Runda G4d, sesja 3, runda 13. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md „Runda 27” i poprawkę §13.18
w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. Q3-49: nazwy testów test_W_H9r26_* → test_W_H10_* (własność W-H10); docstringi i COVERAGE_3.md jak wyżej.
2. Q3-50 (a): równość zostaje; w COVERAGE_3.md dopisek: na II-Plus ścieżka cienia niesprawdzona (0 cieni na atrapie),
   rozliczenie cieni sprawdzone na NB201.
3. Nadal: bez czytania kodu implementacji; nowe niejasności → QUESTIONS_3.md (runda G4d-13).

Na koniec: liczba zmienionych testów, pozostałe markery, pytania.
```
