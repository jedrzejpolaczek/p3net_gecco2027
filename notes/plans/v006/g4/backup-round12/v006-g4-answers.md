# v006 G4 — odpowiedzi, runda 1 (2026-11-26)

Pytania: `notes/plans/v006/v006-implementer-questions.md` (I1-…, I2-…) i
`implementation/lib/tests/v006/level1/QUESTIONS_3.md` (Q3-…). **[A]** = decyzja autora projektu 2026-11-26, zapisana
w karcie. Zmiany sygnatur: `g3/v006-interfaces.md` §11.4 „Runda G4-1” (obowiązuje przy sprzeczności).
**→ T1 / T2 / T3** = poprawka testu dla autora testów sesji 1 / 2 / 3 (implementujący testów nie zmienia).

Stan sprawdzony przez autora kart [SPR, 2026-11-26]: 14 plików testów G3 = sumy z `tests-v006-sha256-before-g4.txt`;
`git status` pusty dla `p3net/v005/` i `experiments/configs/`; pytest `tests/v006/level1`: 403 przeszło, 28 padło,
83 błędy, 7 pominiętych (sesja 1: 13 = I1-01; sesja 2: 15 + 20 błędów środowiska; sesja 3: 63 błędy — brak modułu).

## Implementujący 1

| ID | Odpowiedź | Źródło |
|---|---|---|
| I1-01 | (a) zostaje: `ValueError` bez `shadow_objective` przy `shadow ≠ "off"` (cichy brak pomiaru cieniowego = utrata miary W-G14). Sprzeczność wynika z moich odpowiedzi Q1-13 + Q1-27, nie z kodu. **→ T1:** testy budujące ramiona eLyMPuS podają `shadow_objective` (np. tę samą funkcję celu) | Q1-13, W-G14 |
| I1-02 | (a): wszystkie pary 12 zmiennych poza krawędzią z definicji (R2-D12 „ze wszystkich par”) | R2-D12 |
| I1-03 | (a): część wspólna (G1-V12 „porównywane na części wspólnej”) | G1-V12 |
| I1-04 | Losowy start → nowe źródło `"init"` (`call_no = 0`, `verified = False`); ewaluacja wyniku FIHC → `"fihc"`; `verified` jak wdrożone. Powód: G1-T7 liczy źródło każdej ewaluacji (FIHC / RLL / mixing) — start nie jest FIHC | §11.4 I-L1 |
| I1-05 | (a): w logu metody `None`; licznik w `run_record(..., functional_key=None)`, klucz z `nhb2plus.functional_key(g)` | §11.4 I-L2 |
| I1-06 | (a) | R2-D11 |
| I1-07 | **[A]** osobno dla rodziny, per fold, tylko na źródłach: NB201 bez zmian; FCNet seedy 2 vs 3, kalibracja na 1. źródle foldu, walidacja na 2.; NHB-II / II-Plus: c z foldu NB201; JAHS: N = 0. `calibration_plan()` zwraca wpisy per fold | karta §14 D-G4b; §11.4 I-L3 |
| I1-08 | Przyjęte: Jaccard(∅, ∅) = 1,0; odsetek przy \|E_A\| = 0 → `None` | konwencja [MÓJ WNIOSEK] |
| I1-09 | (a), jak v005 (RLL tylko w porównaniu z weryfikacją) | G1-O3, v005 |
| I1-10 | (a) | R2-D7 |

## Implementujący 2

| ID | Odpowiedź | Źródło |
|---|---|---|
| I2-01 | (a): `"seed": None` w `config()` metody; seed w rekordzie runu (most potoku dostaje `seed`, §11.4 I-C1) | §0 |
| I2-02 | (a): kod zgodny z kartą (liczba kroków = P3NetGate v005 przy tych seedach — sprawdzone przez implementującego). **→ T2:** zwiększyć budżet / przestrzeń w testach W-Q4, W-Q5, W-Q6, W-Q7 tak, by strażnik „test byłby pusty” nie zadziałał | karta bramki §3 |
| I2-03 | (a). **→ T2:** układ W-Q11, w którym mieszanie tworzy komórkę niepoprawną (np. dawca z wyciętą ścieżką) | W-Q11 |
| I2-04 | (a): `"edge_0"…"edge_5"` | Q2-08 |
| I2-05 | **[A]** osobny krok przed G6b, na „uruchom”: tylko min / max f2 z Zenodo, sha256, ujawnione. Do tego czasu `load_hv_bounds` odmawia (jak wdrożone); 3 testy W-N11 czerwone jako jawny wyjątek G4 | karta N-1 D-N8a |
| I2-06 | (a) na teraz; po instalacji środowiska porównać z listą z `api.py` (kod API, nie dane) | W-N12 |
| I2-07 | (a): wiersze = instancje docelowe, D / N per źródło w kolumnach | karta tabeli par §3 |
| I2-08 | (a) błąd testu. **→ T2:** `space.n` (property) | `genotype.py:80-82` |
| I2-09 | Przyjęte: `implementation/experiments/vendor/nashpobench2plus-env/.venv` | I2-09 |

## Autor testów sesji 3

| ID | Odpowiedź | Źródło |
|---|---|---|
| Q3-01 | (b): parametr `api=None` | §11.4 I-B1 |
| Q3-02 | (a): ścieżka, czytnik v005 `NB201Energy` | §11.1 |
| Q3-03 | (a): cały moduł | W-B1 |
| Q3-04 | (b): `out_path=None` | §11.4 I-B2 |
| Q3-05 | `nats_index` **obowiązkowy** (keyword) — funkcja nie tworzy API sama; pole metadanych `"index_mismatches_vs_nats"` (nazwa jak v005, `benchmarks.py:139` [SPR]) | §11.4 I-B2 |
| Q3-06 | **Mój błąd w §11.1:** config pickla ma tylko `name`, `C`, `N`, `num_classes` [SPR, odczyt 2026-11-26]; rozdzielczości nie ma też w tekście artykułu (NIESPRAWDZONE). Metadane v006: `"input_resolution": None`. **→ T3:** test oczekuje `None` | §11.4 I-B3 |
| Q3-07 | (a): `save_base_graph` / `load_base_graph` w `p3net.v006.graph` (implementuje sesja 1) | §11.4 I-B4 |
| Q3-08 | (b): `config()` = `arm_config(...)`; most dostaje `seed: int` jak v005 `build_v005_method(..., seed)` (`methods/v005_adapter.py:172` [SPR]) | §11.4 I-C1 |
| Q3-09 | Ramię = `params.arm`; każdy plik `configs/search_spaces/*_v006.yaml` ma pole `instance: "<przestrzeń>/<zbiór>"` (I-S7) — II-Plus rozpoznawany po nim | §11.4 I-C2 |
| Q3-10 | (a): seed determinizmu z puli deweloperskiej 1–60 | `CLAUDE.md` §3 |
| Q3-11 | (a) | W-C2 |
| marker | **→ T3:** wolno dodać `implementation/experiments/tests/v006/conftest.py` z rejestracją `needs_clarification` | — |

## Po instalacji środowiska II-Plus (2026-11-27, na „uruchom” autora)

- Środowisko: `implementation/experiments/vendor/nashpobench2plus-env/.venv` (Python 3.12.10, torch 2.15.0+cpu,
  xgboost 3.4.1, pandas 3.1.1; 891 MB; `.venv` ignorowany przez `implementation/experiments/.gitignore:10`) [SPR].
- API: `nashpobench2real-api @ git+https://github.com/yoichii/nashpobench2plus-api@3aaec678…` (PEP 610 → commit
  w `direct_url.json`). Modele: 11 plików z Zenodo 20721534 do `site-packages/nashpobench2api/apidata/`
  (`api.py:85-87` — domyślny `model_dir`), 11 / 11 zgodnych z md5 z metadanych Zenodo; metadane rekordu zapisane
  w `vendor/nashpobench2plus-env/zenodo_20721534.json` [SPR]. Surogatu nie odpytywano.
- Kontrola mostu (bez zapytań): start 5,2 s, `api_commit` = `3aaec678…`, `close()` działa [SPR].
- **I2-10 (dla implementującego 2):** `manifest()["model_sha256"]` jest **pusty** (0 plików). Możliwe przyczyny
  [MÓJ WNIOSEK, nie sprawdzone]: (1) filtr `"site-packages" not in str(p)` w `_nhb2plus_server.py:64-65` odrzuca
  `apidata`, który leży w `site-packages`; (2) API ładuje modele leniwie przy pierwszym zapytaniu (`api.py:283`),
  więc przy konstrukcji nic nie jest otwierane. Odpowiedź I2-06 (b): wolno przeczytać kod API
  (`site-packages/nashpobench2api/api.py`, kod, nie dane) i oprzeć manifest na liście plików z `api.py`.

# Runda 2 (2026-11-27)

| ID | Odpowiedź | Źródło |
|---|---|---|
| I2-10 | Przyczyna (1) potwierdzona przez implementującego (`api.py:118` ładuje modele w `__init__`; filtr `site-packages`). Poprawka przyjęta: stała lista plików z `_load_models` (`api.py:276-343`), katalog z `api.model_dir`; `onnx_combined_data.parquet` poza manifestem (`need_inference_time=False`, `api.py:120-121`) | W-N12 |
| I2-11 | **[A]** f1 = 100 − `valid_acc` (D-N2 i W-N3 poprawione; mój błąd w karcie). **→ T2:** W-N3 według nowego wzoru | karta N-1 D-N2 |
| Q1-40 | (a): liczba ewaluacji, których klucz funkcjonalny wystąpił już wcześniej w historii runu (ewaluacje „zmarnowane” wg R2-D14); miejsce: `run_record(...)["final_vig"]["functional_duplicates"]` | R2-D14; §11.5 |
| Q1-41 | (a): JAHS bez wpisu | D-G4b |
| Q1-42 | Format = wdrożony (`graph.py:226-234`): jeden JSON z kluczami `target`, `sources`, `graph_hash`, `edges_f1`, `edges_f2`, `definition_edges` (posortowane listy `[i, j]`). **→ T1:** zdjąć markery Q1-40–Q1-42 | §11.5 I-B5 |
| I1-08 | Konwencje przeniesione do interfejsu (§11.5 I-L4), żeby dało się je testować. **→ T1:** testy | §11.5 |
| Q2-31 | (A): tylko warianty momentum przy Adamie (R2-D14); równoważność strukturalna komórek nie wchodzi | R2-D14 |
| Q3-12 | Tak, jak v005 | `methods/v005_adapter.py:172` |
| Q3-13 | Przyjęte | — |
| Q3-14 | Tak: test używa tylko `query_index_by_arch` (indeks z opisu architektury), bez odczytu żadnych wartości — jak v005 `build_energy_table_hwnasbench(nats_index=...)` | G1-T6 |

# Runda 3 (2026-11-27)

Stan sprawdzony [SPR]: zmienione od `tests-v006-sha256-after-g4r2-testers.txt` są tylko pliki T1 i T2 z rundy 6
(sesja 1, `test_nhb2plus.py`, QUESTIONS/COVERAGE 1–2); pliki sesji 3, `test_gate_quantile.py`, `test_pairs.py` bez
zmian. `git status`: bez zmian w istniejących plikach `v005/`, `configs/`, `scripts/`, `substrates/`. Pytest: 8
czerwonych (W-N11 ×3 — wyjątek D-N8a; W-C1 ×2 i W-C2 — I2-13; I-L2 ×2 — `KeyError: 'final_vig'`).
**Środowisko testów v006:** `implementation/experiments/.venv` (ma `nats_bench`); w `lib/.venv` testy
`test_nb201_source.py` dają 60 błędów importu `nats_bench`.

| ID | Odpowiedź | Źródło |
|---|---|---|
| I-L2 / Q1-40 | **→ I1:** `run_record(...)` ma klucz najwyższego poziomu `"final_vig"` z `"functional_duplicates"` (odpowiedź Q1-40, wydana po rundzie 2 I1) | §11.5 |
| I2-12 | Plik bazy = **siły par + q\* + q_r\*** (nie graf ramienia): KG-losowy, słaba i zła losują graf per run (R2-D20: seed + 10⁶; W-G11: `arm_rng(seed)`), więc stały graf w pliku tego nie oddaje. Most woła `arm_config(arm, space, dataset=..., q_star, q_r_star, seed, base_strengths)` — ta sama ścieżka co W-G22 [MÓJ WNIOSEK] | §11.6 I-B6 |
| I2-13 | Przyjęte: `build_v006_method(..., shadow_objective=None)`; bez niego przy `shadow ≠ "off"` → `ValueError`. **→ T3:** testy W-C1, W-C2 podają `shadow_objective` | §11.6 I-C3 |
| I2-14 | **[A]** osobny krok **G4c**: v006 w potoku wyłącznie przez nowe pliki (bez edycji istniejących skryptów); §12 interfejsów → runda autora testów 3 → implementacja; przed G6a | plan G4 |
| determinizm | Kontrola `checks` przy b = 350 na NHB-II przyjęta; [SZACUNEK] pomijalny koszt (NHB ≈ 11 s na 270 runów ramienia, `v006-plan.md:36`) | — |
| Q1-38 | **→ T1:** rozstrzygnięte 2026-11-26 decyzją autora (karta §14 Q1-38; `g3/v006-test-answers.md` runda 4) | — |

# Runda 4 (2026-11-27)

| ID | Odpowiedź | Źródło |
|---|---|---|
| Q3-12, Q3-14 | Już rozstrzygnięte w sekcji „Runda 2” tego pliku: Q3-12 tak (jak v005); Q3-14 tak (tylko indeks, bez wartości) | — |
| Q3-15 | Tak: `load_base_strengths` zwraca siły z kluczami celu `0` / `1` (I-S2); `"f1"` / `"f2"` tylko w JSON | §11.6 |
| Q3-16 | Tak: wymóg `shadow_objective` dotyczy każdego ramienia z `shadow ≠ "off"`, także V0 | I-C3 |
| `strengths_hash` | SHA-256 kanonicznego JSON-u (`sort_keys`, bez spacji) obiektu `{"strengths", "q_star", "q_r_star"}` — obejmuje q\* i q_r\* (uwaga T1) | §11.6 |

# Runda 5 (2026-11-27) — stan po rundzie 3 implementacji

Sprawdzone [SPR]: 20 / 20 plików testów = `tests-v006-sha256-before-g4r3-impl.txt` (implementujący testów nie zmienili);
`git status`: brak zmian w plikach śledzonych `implementation/`; pytest (`experiments/.venv`): `lib/tests/v006/level1`
540 przeszło, 3 padły (W-N11 — wyjątek D-N8a), 7 pominiętych (`nb201_data`); `experiments/tests/v006` 30 / 30.
Pozostałe `# OPEN`: I1-11 (`arms.py:220`), I2-14 (G4c).

| ID | Odpowiedź | Źródło |
|---|---|---|
| I1-11 | Przyjęte jak wdrożone: rekord MO-LS ma `"final_vig": {"functional_duplicates": n}` (jeden schemat rekordu dla wszystkich metod; R2-D14 raportuje odsetek per metoda). **→ I1:** zamienić `# OPEN I1-11` na odwołanie do tej odpowiedzi | R2-D14, Q1-33 |

# Kroki z danymi (2026-11-27, polecenie autora „wykonajmy wszystkie 3 zadania”)

- **Tablice energii NB201 (W-B5):** `results/benchmark_tables/nb201_energy_cifar100.json`,
  `nb201_energy_ImageNet16-120.json`; po 15 625 wpisów, 0 niezgodności indeksów z NATS [SPR]. `test_nb201_source.py`:
  73 / 73 przy `P3NET_NB201_DATA=implementation/experiments/data/cache` (bez zmiennej 7 testów W-B5 pomijanych).
- **Granice HV II-Plus (D-N8a):** `implementation/experiments/results/benchmark_tables/nhb2plus_hv_bounds.json`,
  sha256 `fc71bd285d4a98a8bb6aeaad18c72bf06c01aee121017f83a5c881554ce7079a`; reguła i jej zmiana przed odczytem
  wartości: karta N-1, D-N8a. **→ I2:** `HV_BOUNDS_SHA256` = ten hash, usunąć `# OPEN I2-05` (ścieżka pliku bez zmian).

# Runda 6 (2026-11-27) — G4c, pytania T3

Stan [z raportów; sprawdzę po rundzie G4c]: I1 307 / 307, I2 166 / 166 (W-N11 zielone po `HV_BOUNDS_SHA256`).
**Uwaga dla T3:** Q3-12, Q3-14 (sekcja „Runda 2”) i Q3-15, Q3-16 (sekcja „Runda 4”) **mają odpowiedzi w tym pliku** —
odpowiedzi są tutaj, nie w `QUESTIONS_3.md`.

| ID | Odpowiedź | Źródło / zmiana |
|---|---|---|
| Q3-17 | Tak: konstruktor nakładki = jeden argument, gotowy obiekt adaptera v006 | §12.3 I-H1 |
| Q3-18 | `run_experiment_v006.V006_METHODS` = `methods.v006_adapter.V006_METHODS` (ten sam obiekt) | §12.3 I-H2 |
| Q3-19 | Przyjęte: `run_single_v006(..., base_dir: Path \| None = None)`; `None` → `BASE_DIR` | §12.3 I-H3 |
| Q3-20 | Tak: delegacja przez `run_experiment.build_substrate` odczytywane w chwili wywołania | — |
| Q3-21 | Tak: w obrębie procesu drugi `build_substrate_v006` dla tej samej konfiguracji II-Plus zwraca substrat z tym samym `bridge_pid()`; `_close` potoku zamyka most | W-H5 |
| Q3-22 | W-H8 doprecyzowane: identyczne **historia** (kolejne genotypy i cele) i **klucz `"v006"`**; reszta pliku runu (zasoby, czasy) poza W-H8. Test oparty na liście wzorców nazw pól czasu — usunąć | §12.3 I-H4 |
| Q3-23 | Tak, dosłownie: `git diff` i `git diff --cached` dla plików śledzonych w `implementation/experiments/` puste | W-H9 |
| Q3-24 | **Nie:** `--dry-run` nie zapisuje `manifest.json` (`run_pipeline.py:1316-1318` [SPR]). W-H7 (hashe) sprawdzać przez `run_pipeline_v006` wołane bez obliczeń i funkcje `config_hashes` / `build_manifest`, nie przez plik po `--dry-run` | W-H7 |
| Q3-25 | Tak: test W-H4 dobiera budżet / problem tak, żeby wystąpiła ≥ 1 ewaluacja cieniowa (strażnik „test byłby pusty”); jeśli na atrapie się nie da — pytanie | W-H4 |

# Runda 7 (2026-11-27) — po implementacji G4c

Sprawdzone [SPR]: 21 / 21 plików testów = `tests-v006-sha256-before-g4c-impl.txt`; `git diff` i `git diff --cached`
dla `implementation/` puste; `lib/tests/v006/level1` (z `P3NET_NB201_DATA`): 550 / 550; `experiments/tests/v006`:
56 przeszło, 3 padły (W-H2 II-Plus, W-H4 strażnik, W-H5 II-Plus).

| ID | Odpowiedź | Źródło |
|---|---|---|
| I2-15 | **Wdrożone jest poprawne:** harness trzyma **wartości domen** — tak jak v005 (`search_spaces/nas_hpo_bench_ii_genotype.py:68-73`: `CategoricalDomain(values=CELL_OPERATIONS)`, `:96-97` dekoder czyta wartości [SPR]); nakładka tłumaczy wartości → indeksy adaptera (Q2-06 dotyczy poziomu adaptera). **→ T3:** W-H2 i W-H5 na II-Plus podają genotypy z wartościami domen | §12.4 I-H5 |
| I2-16 | Przyjęte roboczo (`dataset`, `source_seed`); ostatecznie przy `v006-selection.yaml` przed G6a | §12 „Poza §12” |
| I2-17 | Przyjęte: na przestrzeniach v006 (II-Plus, źródła NB201) MO-LS przez `run_experiment.build_method` i tę samą pętlę co `run_single`; na przestrzeniach v005 W-H1 bez zmian (delegacja). **→ T3:** test W-H1a: na przestrzeni v005 ścieżka „pętla v006” daje dla MO-LS wynik identyczny z `run_experiment.run_single` (ten sam seed) | §12.4 I-H6 |
| I2-18 | (1) `true_answer` ma ten sam typ co `answer_from_memory`: wynik porównania −1 / 0 / 1 (`v006-interfaces.md:88`; [MÓJ WNIOSEK]: to odpowiedź na to samo pytanie). (2) Odpowiedzi z pamięci padają tylko w wywołaniach FIHC bez weryfikacji (od 3. wywołania, 1/x), więc atrapa potrzebuje budżetu i problemu z ≥ 3 wywołaniami FIHC. **→ T3:** W-H4 porównuje znaki, nie cele; dobiera budżet (np. 350, jak runy główne) tak, by strażnik „≥ 1 ewaluacja cieniowa” był spełniony; gdy się nie da — pytanie | §12.4 I-H7 |
| I2-19 | (1) `checks` z `cards: true` w potoku v006 ma sprawdzać karty v006 (`notes/plans/v006/v006-sources/`, plan G7: „z lokalizacją kart v006 — I-3”) — **→ I2:** w nowych plikach, bez edycji istniejących. (2) Determinizm wymaga plików sił z G6a: znany stan, nie błąd G4; potoku v006 nie uruchamiamy przed G6a | plan G7, `v006-plan.md:36` |

# Runda 8 (2026-11-27)

| ID | Odpowiedź | Źródło |
|---|---|---|
| Q3-26 | Przyjęte: W-H1a przez `run_single_v006` z konfiguracją źródeł NB201 (pola robocze I2-16); bez osobnej funkcji publicznej | I-H6 |
| Q3-27 | (a): `"v006"["shadow_evaluations"]` = liczba **zapytań do celu** wykonanych przez pomiar cieniowy (W-H4: „ewaluacje cieniowe … ich liczba”); liczba sprawdzeń = liczba zdarzeń `shadow_check`. Ścisła równość: zapytania substratu = `evaluations_used` + `shadow_evaluations`. **→ I2:** licznik wg (a) i wyjaśnienie 48 niezaksięgowanych zapytań z raportu T3 (574 vs 350 + 176); jeśli nie pochodzą z cienia — błąd do znalezienia, nie do ukrycia w liczniku. **→ T3:** zdjąć marker po poprawce | W-H4 |
| I2-20 | Przyjęte: karty = 4 pliki, z których pochodzą własności W (`v006-interfaces.md:10-11`), + wymóg `v006-claims.md` jak w v005. Tabela claimów powstaje w G5, więc do G5 `checks` = czerwone (znany stan, nie błąd G4) | plan G5 |

# Runda 9 (2026-11-27)

| ID | Odpowiedź | Źródło |
|---|---|---|
| Q3-27 (wynik) | 48 zapytań = cień: sprawdzenie porównuje x i kandydata; gdy x przyjęto z odpowiedzi z pamięci (bez prawdziwej ewaluacji), cień pyta substrat o oba. 350 + 224 = 574 [MÓJ RACHUNEK na liczbach z raportu I2]. Bilans ścisły przechodzi | W-H4 |
| I2-21 | Przyjęte: `"v006"["shadow_checks"]` = liczba zdarzeń `shadow_check`; `"shadow_evaluations"` = zapytania cienia (Q3-27 (a)). **→ T3:** `test_W_H4_shadow_outside_budget_and_counted` porównuje liczbę zdarzeń z `shadow_checks` | §12.5 |
| I2-20 | Rozstrzygnięte w „Runda 8”. **→ I2:** usunąć `# OPEN I2-20` | — |

# Runda 10 (2026-11-28) — przegląd spójności rozstrzygnięć G4 (na pytanie autora)

| ID | Wynik przeglądu | Źródło |
|---|---|---|
| D-G4b (I1-07, I-L3) | **Błąd (mój wniosek):** seedy FCNet 2–3 nie są wolne — G1-V6 (v): D na połówce A (0, 1), N = A vs B (2, 3) (`g1/v006-g1-validation-fixes-0.md:267` [SPR]). **[A] 2026-11-28:** c kalibrowane na szumie A vs B (1. źródło foldu), walidacja na 2. źródle. **→ T1:** `test_D_G4b_calibration_plan_fcnet_per_fold` (seedy połówek); **→ I1:** `calibration_plan` | karta §14 D-G4b (poprawka) |
| I2-12 | Spójne z §3, W-G22, R2-D20, W-G11. Na później: plik sił **per fold (T, S)** dla runów selekcji (D-G8) → `v006-selection.yaml`; osobna ścieżka dla bazy oracle → `p3net.v006.oracle`. **[A]** zatwierdzone 2026-11-28 | — |
| I2-18 | Spójne z G1-V17 („log trafna / błędna”) i C-21. **[A]** zatwierdzone 2026-11-28 | — |
| I1-08 | Spójne z D-G15, D-G16 (odsetek niezdefiniowany przy zerze krawędzi). **[A]** zatwierdzone 2026-11-28 | — |
| obserwacja | c kalibrowane per cel, q\* wybierane w foldach (T, S): w części foldów c liczone na szumie S — tak samo w zatwierdzonym NB201 (G2-D12 D1); bez wycieku z celu; opisać w prerejestracji [MÓJ WNIOSEK] | D-G8 |

# Runda 11 (2026-11-28)

| ID | Odpowiedź | Źródło |
|---|---|---|
| Q1-43 / I1-12 | (a): `seeds = ((0, 1), (2, 3))` — element = jedna porównywana replika (połówka), jak `(777, 888)` w NB201. **→ T1:** zdjąć marker Q1-43; **→ I1:** zamienić `# OPEN I1-12` na odwołanie | D-G4b, I-L3 |
