# Prompt: implementujący v006 — sesja 1, G4d (2026-11-28)

Sumy kontrolne SHA-256 testów przed implementacją: `g4/tests-v006-sha256-before-g4d-impl.txt`. Źródło: `g4/v006-g4d-prompts.md` (2026-11-28).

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
