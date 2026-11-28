# Prompt: implementujący v006 — sesja 2, G4d (2026-11-28)

Sumy kontrolne SHA-256 testów przed implementacją: `g4/tests-v006-sha256-before-g4d-impl.txt`. Źródło: `g4/v006-g4d-prompts.md` (2026-11-28).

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
