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

# Runda 12 (2026-11-28) — G4d, pytania autorów testów 1 i 3

Decyzje autora 2026-11-28 (AskUserQuestion): **Y bez zaokrąglenia** (Q1-55), **N-5 przed N-4: hash + commit** (Q3-34),
**cele v005 z prefiksu runów b = 350 + sprawdzenie komórek** (Q1-51). Reszta: odpowiedzi z rejestru, karty i kodu
(źródło w kolumnie); propozycje interfejsu oznaczone [MÓJ WNIOSEK] — wiążą po zatwierdzeniu rundy.

## Autor testów 1

| ID | Odpowiedź | Źródło |
|---|---|---|
| Q1-44 | (i) (a) `p3net.v006.graph`. (ii) **(a) — obowiązuje I-D4** (zatwierdzony algorytm): `noise_strength(f_rep1, f_rep2, space, i, j, contexts, *, c=None, sigma) -> float` = `pair_strength(e, …)` z e(x) = (f_rep1(x) − f_rep2(x)) / √2, te same konteksty i pary (u, w) × (b, b′) co D; tylko konfiguracje ocenione w obu replikach. Zdanie karty D-G4c „z repliką zamiast zmiany kontekstu” to nieprecyzyjny opis — poprawka opisowa karty (niżej, „Do kart”). (iii) (a) `calibrate_from_replicas(f_rep1, f_rep2, space, contexts, *, sigma, grid, alpha=0.05) -> float \| None` po `all_pairs(n_vars)`; **`sigma` jawnym argumentem** (jedna stała z `sigma_estimate`, ta sama filtruje D). σ = 0 (repliki identyczne): e ≡ 0 → brak zmiany znaku → udział 0 → `min(grid)` (W-D4), bez dzielenia przez σ [MÓJ WNIOSEK] | I-D3, I-D4; `graph.py:141-188` |
| Q1-45 | (i) (a): `{"target": T, "fold": (T, S), "calibrate_on", "validate_on", "seeds": FCNET_NOISE_SEEDS}`, źródła \ {S, T} w kolejności protein, slice, naval, parkinsons. (ii) **(a)**: zostają 4 wpisy per T (runy główne, D-G4b) + 12 per (T, S) — D-G4e zastępuje D-G4b tylko „dla runów selekcji”. (iii) (a). (iv) (a). Plan = 22 wpisy: NB201 2 + NB201 foldy 2 + FCNet per T 4 + FCNet per (T, S) 12 + NHB 2 [MÓJ RACHUNEK]. **→ T1:** testy z markerem Q1-45 — liczyć wpisy NB201 **bez** klucza `"fold"` (`len == 2`); zdjąć markery | D-G4b, D-G4d, D-G4e |
| Q1-46 | (a); wzorzec = `top_k_edges(strength, q)` per cel z repliki ≠ `graph_replica` (ta sama procedura co graf KG); brak repliki rozłącznej albo `graph_replica` spoza mapy → `ValueError` | D-G15a |
| Q1-47 | (i) **(b)** [MÓJ WNIOSEK]: `ARMS` bez zmian (8 ramion — rodziny H1′ / H2′ i listy testów na niej stoją); nowa stała `EXPLORATORY_ARMS = ("KG-f1", "KG-f2")`; `arm_config` przyjmuje `ARMS + EXPLORATORY_ARMS`. KG-f1 = krawędzie KG f1, f2 = ∅; KG-f2 odwrotnie; q = q\*. Marker na `test_W_G20_arms_list_has_no_nkg` zdjąć. (ii) (a) `ValueError` poza `NB201/cifar10-valid`. (iii) (a) — autor testów 3 już to zrobił (W-D7 w `test_v006_g4d.py`) | R4 S22, I-D7 |
| Q1-48 | (i) Nazwa pliku to `base_strengths_path` w `experiments/scripts/run_experiment_v006.py:117` — zakres autora testów 3; kodowanie jak §12.1 (każda instancja jako `<space>__<dataset>`): `FCNet__protein__FCNet__slice__fold.json`. (ii) (a) S: `target=S, fold=(T, S)` (run selekcji biegnie na S, baza = źródła(T) \ {S}; `arms.py:229-242`). (iii) (a). (iv) (a) po stronie biblioteki; po stronie potoku run EX1 musi podać `fold` (Q3-29). `strengths_hash` obejmuje tylko strengths, q\*, q_r\* (§11.6) — sprawdzenia `fold_target` są jawne, nie przez hash | I-D8; `run_experiment_v006.py:117-122` |
| Q1-49 | (i) (a) `p3net.v006.arms`. (ii) **(b)**: równe = historia pierwszych 100 ewaluacji (genotypy, cele), ślady wskaźników do 100, zdarzenia logu mechanizmu z indeksem ewaluacji ≤ 100, `budget = 100`, `evaluations_used = 100`; pola zależne od końca runu (`final_vig`, `stop_reason`, `diagnostics`) → `None` + `"prefix_of": 350`. Gdzie rekord trzyma historię i czy zdarzenia mają indeks ewaluacji — NIESPRAWDZONE (nie w `run_record`, `arms.py:200`); implementujący 1 zgłasza, jeśli inaczej. **→ T1:** `test_W_D12_prefix_record_equals_run_at_b100` porównuje pola z (b) | G1-V3, I-D12 |
| Q1-50 | (b): `measure_source(substrate_rep1, substrate_rep2, space, contexts, *, c, instance: str, target: str, replicas: tuple, context_seed: int) -> dict`; najpierw `SOURCE_ONLY_GUARD(instance, target)`; σ liczone w środku (`sigma_estimate` po ocenionych konfiguracjach), potem D z filtrem; manifest: `instance`, `target`, `replicas`, `context_seed`, `context_generator`, `n_contexts`. Strażnik A4 jest w `stages` (Q3-31), wywołuje go skrypt pomiaru, nie `measure_source` | I-D13, Q1-32, Q1-38 |
| Q1-51 | Decyzja autora: **prefiks runów b = 350 + sprawdzenie**. Dwie warstwy: `targets_from_traces(traces, *, budgets=(50, 75, 100, 200, 350)) -> {space: {b: {"hv": med, "igd+": med}}}`, `traces = {space: {seed: {"hv": [...], "igd+": [...]}}}`, wartość @b = `trace[b − 1]`, mediana = `statistics.median` (30 seedów → średnia 15. i 16.); seedy ≠ 62–91 albo ślad < 350 → `ValueError`. `targets_from_v005(records_root, spaces, *, indicator=None)`: czyta rekordy `method == "v005_p3_canonical"`, `budget == 350`, seedy 62–91; `indicator(rec) -> {"hv": [...], "igd+": [...]}` (domyślnie liczony jak miara v006; w teście atrapa); `"cell_check": {space: {b: bool}}` = zgodność z komórkami b ∈ {50, 100, 200} (tylko pass / fail). Plik: `{"targets", "seeds", "source_commit": "c674c91e", "cell_check", "sha256"}`, sha256 kanonicznego JSON `targets`. **Schemat rekordu v005** do atrap: JSON z kluczami `method`, `search_space`, `budget`, `seed`, `history: [{"objectives": [f1, f2]}, …]` [SPR `analysis_v005/per_run.py:20-30`, `secondary.py:72`]. Ryzyko: normalizacja HV / IGD+ v006 = v005 — NIESPRAWDZONE, implementujący 1 sprawdza i zgłasza | D-G13a; R4 S16 |
| Q1-52 | (i) (a) `{warstwa: [(a_i, b_i), …]}`, wartości całkowite = sumy 3 budżetów (3m), a = pierwsze ramię kontrastu (KG), b = drugie. (ii) (a) + `"direction"`, `"delta_by_stratum"`, `"n_by_stratum"`, `"status"`, `"reject"` (= p ≤ alpha). (iii) (a); `CONTRAST_IDS = {"H1'": 1, "H2'": 2, "TOST": 3}` [MÓJ WNIOSEK — rejestr nie nadaje id]. (iv) **(b)**: którakolwiek n_k < 2 → `{"status": "no_result", T / SE / z / p = None}` (rejestr: „kontrast bez wyniku”, nie przerwanie analizy). `two_sided=False` → `ValueError` (R2-D9: tylko dwustronnie) | A1, R2-D9 |
| Q1-53 | (i) (a) + `histories_by_stratum=None` (SHA-256 historii do b = 100 per seed i ramię; `None` → h_k = `None`); strumień `default_rng([TOST_SEED_V006, CONTRAST_IDS["TOST"]])`; bootstrap wspólny: w każdej warstwie te same indeksy seedów dla obu ramion, T\* = średnia δ_k\*, CI = `np.quantile(·, [0.05, 0.95])` (metoda domyślna, jak v005 `tests.py:62`). Wyjście dodatkowo `"ci"`, `"T"`, `"sensitivity_verdict"` (T ± 1,645·SE), `"per_stratum"`, `"N_B"`. (ii) **h_k** = odsetek seedów z identyczną historią KG i V0; **s_k = c_k / n_k**; **B_k = 1 − s_k²** — definicje w aneksie 1 (`v006-g1-validation-fixes-4-addendum.md:149-151`) i aneksie 2 §2.4 Y2.1 [SPR]; N_B = #{k : B_k < 0,147} (M1) | TOST, M1, R2-D13 |
| Q1-54 | (a): `power_class({q: {"T": T_q, "V": (V_S1, V_S2), "s": s \| None}}) -> "power_ok" \| "power_low"`; SE_p = √(V_S1 + V_S2) / 2, SE_d = √(średnia V · (30/60) / 10), Moc = Φ((T_q − 1,282·SE_p) / SE_d − 1,96); `"power_ok"` ⇔ Moc ≥ 0,8 dla obu q; SE_d = 0 albo s = None → `"power_low"` | EX4; `analysis.py:81` |
| Q1-55 | Decyzja autora: **bez zaokrąglenia**. `y_pilot(measures_by_stratum, *, margin=Fraction(147, 1000)) -> dict`, wejście `{warstwa: [(m_1, m_2, m_3), …]}` (budżety do celów @50 / @75 / @100, h = 100, 101 = brak). Dla k = 0…100: model A m′_j = (100 − k)/100 · m_j dla każdego j; model B tak samo tylko dla m_j ≤ 100, m_j = 101 bez zmian; `Fraction`, bez zaokrąglenia. δ(k) = średnia po 2 warstwach δ_k = C / n_k² (A1 krok 1–2) z a = suma przekształcona, b = suma oryginalna. Y_model = najmniejsze k z δ ≥ margin (porównanie dokładne); brak → `None` („nieokreślone”). Wyjście: `{"Y_A", "Y_B", "delta_by_r": {"A": {k: δ}, "B": {k: δ}}}`. Deterministyczne — seed 20261122 z rejestru zapisany, strumień nieużywany [MÓJ WNIOSEK]. W: δ(0) = 0, δ niemalejące z k. **Skutek decyzji:** Y wychodzi nieco mniejsze niż przy zaokrągleniu w górę (przekształcone wartości nie remisują z oryginałem) — do prerejestracji jako reguła | R2-D10 |
| — | **Luka §13 [MÓJ WNIOSEK]:** miara przy h = 100 potrzebuje celów @50 / @75 / @100, a `main_measure` przyjmuje tylko {100, 200, 350} (`measures.py:46-51`). Dopisać **I-D17a**: `main_measure(traces, targets, *, horizon=HORIZON)` — h = 100 → cele {50, 75, 100}, brak = 101; h = 350 bez zmian. **→ T1:** test W-D16 rozszerzyć o `main_measure(horizon=100)` | G1-V2, I-D17 |

## Autor testów 3

| ID | Odpowiedź | Źródło |
|---|---|---|
| Q3-28 | (a) + symetrycznie: dla `oracle-KG` most i `run_single_v006` wymagają `"oracle": true` w pliku; pozostałe ramiona odmawiają pliku z `"oracle": true` | Q-G4b-2 (`v006-interfaces.md:378`) |
| Q3-29 | (a): pola `item` i `fold: [T, S]` w konfiguracji przestrzeni; `item == "EX1"` wymaga `fold`, inne pozycje go nie przyjmują (`ValueError` przed 1. ewaluacją) | I-D8; `arms.py:229` |
| Q3-30 | (a) w całości: EX1, EX6 `between_G6a_G6b`; EX2–EX4 `pre_G6a`; EX5 `G6a`; EX5 = 8 ramion, EX6 = 7. EX4: `check_manifest(manifest, stage, *, g6a_hash_at=None)`; wymaga `b_class == "b-1"`, `b_class_recorded_at` < `created_at` manifestu i, gdy `g6a_hash_at` nie jest `None`, < `g6a_hash_at`. `g6a_hash_at` wpisuje skrypt z pliku rekordu hasha G6a | A11, A11a, EX4 |
| Q3-31 | (a); domyślna odmowa nieznanej instancji (jak Q1-38); instancja docelowa — zawsze odmowa | A4, Q1-38 |
| Q3-32 | (a). **Pola A10 po b-1** (karta grafu §13 pyt. 2, zatwierdzone 2026-11-24: kontrasty KG–V0 i KG–KG-losowy): `item`, `zones` = `{"KG-V0": strefa, "KG-KG-random": strefa}` (strefa ∈ `W`, `P`, `N`, `A`, `undetermined`, najgorsza po q), `B_bar_star` (ułamek jako tekst, min po q dla KG–V0, bez etykiety q), `runs`, `failures` | A10; karta §13 |
| Q3-33 | (a) | A11a |
| Q3-34 | Decyzja autora: **hash + commit**. `stages.check_n4_start(manifest, plan_path, *, repo)`: odmowa, gdy plan nie jest w commicie starszym niż `created_at` manifestu N-4 albo gdy `sha256(plan) != manifest["n5_plan_sha256"]`. **→ T3:** test na tymczasowym repo git (atrapa); test na prawdziwym `results/**` usunąć | I-D20, S14 |
| Q3-35 | (a) + plik znacznika: `freeze_base_dir` zapisuje `G6B_FROZEN.json` z `g6b_hash`; `save_base_strengths` odmawia zapisu do katalogu ze znacznikiem | I-D21 |
| Q3-36 | (a) z czytnikiem **parquet**: dane = 32 pliki parquet (Zenodo 20721374, karta N-1 D-N8a [SPR]). `count_distinct_cellcodes(paths) -> int`: najpierw sam schemat (nazwy kolumn), odmowa bez kolumn `cellcode_*`, potem `pd.read_parquet(p, columns=[...])` tylko tych kolumn; nigdy `read_pickle` ani pełny odczyt. Nazwy `cellcode_0..5` z API (`api.py:14-19`), w parquet NIESPRAWDZONE → filtr po prefiksie. **→ T3:** atrapa `pandas.read_parquet` i odczytu schematu | I-D22, R4 S23 |
| W-D8 (nazwa) | **→ T3:** sprawdzić, że test oczekuje kodowania §12.1 (`FCNet__protein__FCNet__slice__fold.json`) | Q1-48 (i) |

## Rozstrzygnięcia sprzeczności (decyzje autora 2026-11-28)

| ID | Sprzeczność | Decyzja | Skutki |
|---|---|---|---|
| R5-A | A11a (EX2 300, EX3 60 runów) i EX4 („Runów EX2 ani EX3 nie używamy ponownie”) vs R4 S17 (prefiksy EX4) | **Osobne seedy, 15 / 15** — zastępuje R4 S17. EX2: V0; KG i KG-losowy przy q ∈ {10, 30}, seedy **31–45**, b = 100, 5 × 2 × 15 = **150** runów. EX3 (Y): **z runów V0 EX2**, 0 nowych (te same seedy i konfiguracja → identyczne historie). EX4: te same ramiona, seedy **46–60**, b = 350, **150** runów | EX4: SE_d = √(średnia V · (**n_EX4 / 60**) / 10), n_EX4 = 15; SE_p ≈ √2 × większe → wyższa szansa „moc < 0,8” (KG eksploracyjny) [MÓJ RACHUNEK: SE ∝ 1/√n]. A10: n_S = 15, szersze przedziały ρ. R2-D10: Y na 15 seedach V0 na źródło. Zdanie EX4 i zdanie A10 o SHA-256 zostają (teraz spójne). I-D12 zostaje — cel: TOST / H1′ przy h = 100 z prefiksu runów głównych b = 350 |
| R5-B | A11a: `oracle-KG` w EX5 (G6a) vs Q-G4b-2: moduł oracle po G6b; I-D2 odrzuca oracle-KG bez pliku oracle | **Moduł `p3net.v006.oracle` przed EX5.** Przed hashem G6b przyjmuje wyłącznie instancje nie-docelowe; instancje docelowe dopiero po G6b. Plik oracle w EX5 = D instancji runu (NB201 cifar100 / ImageNet16-120), już zmierzone jako baza innego foldu | Zastępuje termin z Q-G4b-2 („pomiar po G6b”) tylko dla instancji nie-docelowych; uzasadnienie Q-G4b-2 (spojrzenie na cel) bez zmian. Dodatkowa runda interfejs → testy → implementacja przed G6a. Plan: wiersz G4 („oracle przed G6b / G7”) i G4d |
| R5-C | Karta D-G4c („z repliką zamiast zmiany kontekstu” = dawne kb przypadków) vs I-D4 (funkcja szumu e w procedurze D) | **Karta wg I-D4** (poprawka opisowa) | Syntetyk D-G4c (na „uruchom”) sprawdza: udział par z D > 0 ≤ 5 % na addytywnej funkcji z szumem i wzrost c względem potrzeby. Założenie: szum niezależny między konfiguracjami |

**Zmiany odpowiedzi rundy wynikające z R5-A:**
- **Q1-54:** `power_class(by_q, *, n_pilot)`; SE_d = √(średnia V · (n_pilot / 60) / 10). **→ T1:** przykłady ręczne z jawnym `n_pilot` (wartość z rejestru: 15).
- **Q1-55:** wejście `y_pilot` = runy V0 z EX2 (seedy 31–45, 15 na warstwę).
- **Q3-30:** `ITEMS["EX2"]`: seedy 31–45, b = 100, runy 150; `ITEMS["EX3"]`: runy 0, `"from": "EX2"` (strażnik odrzuca manifest runu z `item == "EX3"`); `ITEMS["EX4"]`: seedy 46–60, runy 150. **→ T3:** W-D9, W-D17 (`v006-pilots.yaml`: EX2 150, EX4 150, EX5 160, EX6 42).

## Do kart i rejestru (po „zapisz”, przekreślenie zamiast usunięcia)

1. Karta grafu D-G4c: „z repliką zamiast zmiany kontekstu” → „funkcja szumu e = (f_rep1 − f_rep2)/√2 w procedurze D (I-D4)”; poprawka opisowa 2026-11-28 (R5-C). Karta §5 l. 102 („pilotaże 31–60”) → podział z R5-A.
2. Rejestr: nowy wpis **R5** (R5-A, R5-B, R5-C); R4 S17 przekreślone z odesłaniem do R5-A; A11a: wiersze EX2, EX3, EX4 (seedy, runy) przekreślone i zastąpione; A10, R2-D10, EX4: seedy i wzór SE_d (n_EX4 / 60) z odesłaniem do R5-A.
3. Interfejs: §13.8 „Runda 12” — I-D17a, `EXPLORATORY_ARMS`, `CONTRAST_IDS`, sygnatury z tej rundy, R5-A w I-D12 (nowy cel) i W-D17 (EX2 150, EX4 150); R5-B: moduł oracle do §13 jako zapowiedź osobnej rundy.
4. Rejestr R2-D10: reguła przekształcenia (bez zaokrąglenia, `Fraction`), Y = `None` przy braku r.
5. Karta grafu Q-G4b-2 / plan (wiersze G4, G4d): termin modułu oracle wg R5-B.

# Runda 13 (2026-11-28) — G4d-2

Decyzje autora 2026-11-28 (AskUserQuestion): **ślady HV / IGD+ z importu v005** (Q1-56, R6-A), **jeden wskaźnik na
przestrzeń** (D-G12a, R6-B). Reszta: z kodu i rejestru.

## Autor testów 1

| Pytanie | Odpowiedź | Źródło |
|---|---|---|
| Q1-56 | **(b)**: historia = `"history"` najwyższego poziomu pliku runu (`{"genotype", "objectives"}`), rekord v006 = `"v006"`; śladów w pliku nie ma — liczy je `indicator_traces(history, space)` (`experiments/analysis_v006/traces.py`, import v005, R6-A), jeden wskaźnik na przestrzeń (R6-B). `prefix_record`: `"history"[:100]`, `mechanism_log` do zdarzenia przed 101. `"evaluation"`; zdarzenia nie mają indeksu ewaluacji; czy każda ewaluacja daje zdarzenie `"evaluation"` — NIESPRAWDZONE (`elympus.py:216`), I1 sprawdza | [SPR] `run_experiment.py:457-458, 567`; `run_experiment_v006.py:254-261`; `arms.py:200-226`; `elympus.py:216-220` |
| Q1-57 | **(b)**: substrat z `query(genotype) -> (f1, f2)`; wynik `{"D", "N", "sigma", "manifest"}`, klucze celów 0 / 1 | [SPR] `nb201_source.py:127`; `graph.py:141`; `int:430` |
| Q1-58 | (i) (a); (ii) (a) + `c_k`, `n_k`; (iii) `seed` zostaje, domyślnie `TOST_SEED_V006`, strumień `default_rng([seed, CONTRAST_IDS["TOST"]])` | Q1-53, §13.8 |
| Q1-59 | (i) (a) `measure_base`, `indicator` obowiązkowy; (ii) (b) `records_root/raw/v005_*.json`; (iii) (a); (iv) (a); (v) historia komórki b == `history[:b]` rekordu b = 350, dla każdego seeda, porównanie dokładne [MÓJ WNIOSEK z G1-V3] | [SPR] `per_run.py:20-23`; `int:430` |

## Autor testów 3

| Pytanie | Odpowiedź | Źródło |
|---|---|---|
| Q3-37 | **(a)** odmowa: treść z commitu starszego niż `created_at` == `n5_plan_sha256` == bieżący plik | N-4 W |
| Q3-38 | **(a)**, jedyne API: `pyarrow.parquet.read_schema(path)` | [SPR] pyarrow 25.0.1 w `experiments/.venv` |

## Do kart i rejestru (zapisane 2026-11-28)

1. Rejestr: nowy wpis **R6** (R6-A, R6-B).
2. Karta grafu D-G12a: doprecyzowanie „policzalne” (R6-B).
3. Interfejs: §13.9 „Runda 13”.
4. Do prerejestracji: jeden wskaźnik na przestrzeń (R6-B); fronty K1 dla źródeł NB201 cifar100 i ImageNet16-120 do zbudowania (koszt przed „uruchom”).

# Runda 14 (2026-11-28) — G4d-3

Odpowiedzi z kodu i rejestru, bez nowych decyzji autora; zapis na polecenie autora „zapisz” (2026-11-28). Fakty [SPR]:
`analysis_v005/metrics.py:16-34, 48` (IGD+ `IGDPlus(front)(punkty)`, normalizacja do zakresu frontu; HV
`hv_jahs(punkty, granice, ref)`, `spec.HV_REF = 1.1`; granice `{"f1": [lo, hi], "f2": [lo, hi]}`); `fronts.py:93-94`;
`int:263` (`load_hv_bounds`); `run_experiment.py:564-566`; `run_experiment_v006.py:102`.

## Autor testów 1

| Pytanie | Odpowiedź |
|---|---|
| Q1-60 | (a) `pre["v006"]["prefix_of"] = 350`; także `budget`, `evaluations_used` najwyższego poziomu = 100 |
| Q1-61 | (i) (a); (ii) nazwy instancji v006 + stała `V005_KEY`, do tego źródła NB201 (plik I-D23) i II-Plus (`load_hv_bounds`); (iii) (b) parametry `front=None`, `bounds=None`, `front_dir=FRONT_DIR`; (iv) (a); (v) (b) `{"f1": [lo, hi], "f2": [lo, hi]}` |
| Q1-62 | (i) (a) jeden klucz; (ii) `indicator(history, space)` z `rec["history"]`; (iii) `ValueError` (w v005 każda komórka ma 270 rekordów) |
| Q1-63 | (b) hash z kluczami budżetów jako `str` |

## Autor testów 3

| Pytanie | Odpowiedź |
|---|---|
| Q3-39 | (b) `space=None` → `build_search_space_v006(space_config)` |
| Q3-40 | (a) `FileExistsError` przed pierwszym zapytaniem; `overwrite: bool = False` w sygnaturze |
| Q3-41 | (a) `ValueError` przed dostępem do danych; test dopisuje T3 |
| Q3-42 | (a) `front_dir` w `indicator_traces`; test odczytu pliku I-D23 = autor testów 1 |
| Uwaga (pola) | `search_space = "NB201/<dataset>"`; `objectives` = opis `NB201SourceSubstrate.query`; `substrate = "NB201SourceSubstrate"` |

## Do kart i rejestru (zapisane 2026-11-28)

1. Interfejs: §13.10 „Runda 14”; W-D20 — odczyt pliku przez `indicator_traces` testuje autor testów 1.

# Runda 15 (2026-11-28) — G4d-4

Odpowiedzi z kodu i reguł, bez nowych decyzji autora; zapis na polecenie autora „zapisz” (2026-11-28).

| Pytanie | Odpowiedź |
|---|---|
| Q1-64 (i) | `V005_KEY` w `p3net.v006.measure_base`; `traces.py` importuje z `lib`; pełna tabela 9 przestrzeni w §13.11 [SPR configi v006 + `spec.py:25-35`] |
| Q1-64 (ii) | nazwa instancji v006 |
| Q1-64 (iii) | `FileNotFoundError` |
| Q1-64 (iv) | tak: `search_space` i sha256 `front` sprawdzane, niezgodność → `ValueError` |
| Q3-43 | pełny sha HEAD + `-dirty` przy zmianach (także nieśledzonych) w kodzie frontu; `stages.check_front_for_hash` odrzuca `-dirty` w kroku hashu G6a [MÓJ WNIOSEK: uzasadnienie w §13.11] |

## Do kart i rejestru (zapisane 2026-11-28)

1. Interfejs: §13.11 „Runda 15”.

# Runda 16 (2026-11-28) — G4d-5

Odpowiedzi z kodu i reguł, bez nowych decyzji autora; zapis na polecenie autora „zapisz” (2026-11-28). Autor testów 1:
runda G4d-5 bez pytań i bez markerów.

| Pytanie | Odpowiedź |
|---|---|
| Q3-44 | argument nazwany `repo=REPO_ROOT` w `build_source_front` (jak `check_n4_start`); pomocnik `source_commit(repo)` |
| Q3-45 (i) | tak: prefiks ścieżki po składnikach; `implementation/library_notes` poza `implementation/lib` |
| Q3-45 (ii) | tak: brak `source_commit` albo `sha256` → `ValueError` |
| Q3-45 (iii) | tak: wielkie litery hex → `ValueError`; format dokładnie `[0-9a-f]{40}(-dirty)?` |

## Do kart i rejestru (zapisane 2026-11-28)

1. Interfejs: §13.12 „Runda 16”.

# Runda 17 (2026-11-28) — raporty implementujących G4d

Zapis na polecenie autora „zapisz” (2026-11-28). Decyzje autora (AskUserQuestion 2026-11-28): I2-22, I2-26 → rejestr R7.
Weryfikacja autora kart [SPR]: sumy kontrolne SHA-256 28 / 28 testów zgodne z `g4/tests-v006-sha256-before-g4d-impl.txt`; `git diff`
śledzonych plików w `implementation/lib` i `implementation/experiments` pusty; przebieg autora kart:
`lib/tests/v006/level1` 676 passed, 1 failed (I1-16), 162 s; `experiments/tests/v006` 226 passed, 556 s.

## Implementujący 1

| Pytanie | Odpowiedź |
|---|---|
| I1-13 | **(b)**: wszystkie pola końca runu `None` (zasada Q1-49), także `shadow_*` i pola najwyższego poziomu |
| I1-14 | **(a)**: `contrast: str \| None = None`; skrypty analiz potwierdzających zawsze podają `contrast` (A1 krok 6) |
| I1-15 | **(c)**: N per para, float, `noise_level` (D-G3 [SPR `elympus-domain-graph.md:50`, `v006-interfaces.md:52`]); `int` w §13.9 = mój błąd; test poprawia T1 |
| I1-16 | wada testu [SPR, MÓJ RACHUNEK: na danych testu 195 / 200 seedów (1–200) daje ten sam `"ci"` co 20261122]; poprawia T1 |
| wybory bez pytania | przyjęte: `reference_graph` odmawia przy > 1 replice rozłącznej; D na replice 1 = 777 (D-G3), zapis w manifeście |
| `stats` zamiast `analysis` | słusznie: interfejs §13.5 ma pierwszeństwo; błąd w prompcie I1 (mój) |
| zdarzenia "evaluation" | liczba = `evaluations_used` (raport I1, test W-D12); NIESPRAWDZONE w §13.9 → zamknięte |

## Implementujący 2

| Pytanie | Odpowiedź |
|---|---|
| I2-22 | **decyzja autora (R7-A):** `source_seed: null` wszędzie |
| I2-23 | **(a)** + `"v006"["q"]` w rekordzie; strażnik: siatka D-G7 w EX1, {10, 30} w EX2 / EX4 |
| I2-24 | **(a)** (G1-V3) + plik runu jak `prefix_record`: `"v006"["prefix_of"] = 350` |
| I2-25 | bez zmian; rozstrzyga runda modułu oracle (R5-B), zostaje `# OPEN I2-25` |
| I2-26 | **decyzja autora (R7-B):** 2 400 runów; Q-3 na II-Plus w osobnym planie przed N-4 |
| I2-27 | **(a)**: A4 [SPR `g1/v006-g1-decisions.md:273`] |

## Do kart i rejestru (zapisane 2026-11-28)

1. Interfejs §13.13 „Runda 17”. 2. Rejestr R7 (R7-A, R7-B). 3. Plan N-5 (liczba runów). 4. Claims: C-V17 ✅, C-V39
(4 740). 5. Prompty: T1 i T3 runda 7, potem nowe sumy kontrolne SHA-256 testów, potem I1 i I2 runda 2.

# Runda 18 (2026-11-28) — G4d-7

Odpowiedzi z karty i reguł, bez nowych decyzji autora; zapis na polecenie autora „zapisz” (2026-11-28). Terminologia
(uwaga autora 2026-11-28): ~~„odciski”~~ → „sumy kontrolne SHA-256” w notatkach i promptach v006.

| Pytanie | Odpowiedź |
|---|---|
| Q1-65 | te same pary co D [SPR `v006-interfaces.md:52`, `elympus-domain-graph.md:50`; MÓJ WNIOSEK co do zbioru par; W-G9]; marker zdjąć |
| Q3-46 | przyjęte: konfiguracja źródła bez `item`, q\* = `params.q` w pliku sił; EX2 z b = 350 sprzeczne z A11a; marker zdjąć |
| Q3-47 | 100 na obu poziomach (jak `prefix_record`); test dopisuje T3 |

## Do kart i rejestru (zapisane 2026-11-28)

1. Interfejs §13.14 „Runda 18”. 2. Prompty T1 i T3 runda 8; potem nowe sumy kontrolne SHA-256 testów, potem I1 i I2
runda 2.

# Runda 19 (2026-11-28) — raporty implementujących G4d, runda 2

Odpowiedź z reguł, bez nowej decyzji z rejestru (format rekordu); zapis na polecenie autora „zapisz” (2026-11-28).
Weryfikacja autora kart [SPR]: sumy kontrolne SHA-256 30 / 30 zgodne z `g4/tests-v006-sha256-before-g4d-impl-2.txt`;
`git diff` śledzonych plików w `implementation/lib` i `implementation/experiments` pusty; w kodzie v006 zostały
wyłącznie `OPEN I2-25` (2 miejsca) i `OPEN I2-28` (1). Porażki z pierwszego przebiegu I1 (34 = testy czekające na rundę 2
I2) [MÓJ WNIOSEK: przebieg w trakcie zmian I2; NIESPRAWDZONE].

| Pytanie | Odpowiedź |
|---|---|
| I2-28 | **(c)**: `"v006"["q"]` w każdym runie = q użyte przez ramię (`params.q` albo q\* / q_r\* z pliku sił); `None` dla ramion bez q; test dopisuje T3 |

## Do kart i rejestru (zapisane 2026-11-28)

1. Interfejs §13.15 „Runda 19”. 2. Prompty: T3 runda 9 → nowe sumy kontrolne SHA-256 testów
(`g4/tests-v006-sha256-before-g4d-impl-3.txt`) → I2 runda 3.

# Runda 20 (2026-11-28) — G4d-9

Odpowiedź z reguł, bez nowej decyzji autora; zapis na polecenie autora „zapisz” (2026-11-28).

| Pytanie | Odpowiedź |
|---|---|
| Q3-48 | MO-LS bez rekordu `"v006"` — W-H1 [SPR `v006-interfaces.md:472`]: `kind` spoza `V006_METHODS` → `run_experiment.run_single` bez zmian, wynik identyczny; „MO-LS” w liście `None` §13.15 = mój błąd (przekreślone); test: brak klucza `"v006"`, marker zdjąć |

## Do kart i rejestru (zapisane 2026-11-28)

1. Interfejs §13.15 (poprawka MO-LS). 2. Prompt T3 runda 10 → sumy kontrolne SHA-256 testów
(`g4/tests-v006-sha256-before-g4d-impl-3.txt`) → I2 runda 3 (prompt bez zmian).

# Runda 21 (2026-11-28) — raport I2, runda 3

Odpowiedź z reguł (zasada §13.15 „q faktycznie użyte przez ramię”), bez nowej decyzji autora; zapis na polecenie autora
„zapisz” (2026-11-28). Weryfikacja autora kart [SPR]: sumy kontrolne SHA-256 30 / 30 zgodne z
`g4/tests-v006-sha256-before-g4d-impl-3.txt`; `git diff` śledzonych plików pusty; w kodzie wyłącznie `OPEN I2-25` (2).

| Kwestia | Odpowiedź |
|---|---|
| weak, bad: `"v006"["q"]` | **q\***: oba ramiona zaburzają graf KG zbudowany z q\* (`perturbed_graph(kg, SWAP_FRACTION[arm], …)`) [SPR `implementation/lib/src/p3net/v006/arms.py:144-158`]; `None` w liście §13.15 = mój błąd (przekreślone); `None` tylko V0, V0-v005-order |

## Do kart i rejestru (zapisane 2026-11-28)

1. Interfejs §13.15 (weak, bad → q\*). 2. Prompty: T3 runda 11 → sumy kontrolne SHA-256 testów
(`g4/tests-v006-sha256-before-g4d-impl-4.txt`) → I2 runda 4.

# Runda 22 (2026-11-28) — zamknięcie implementacji G4d

Zapis na polecenie autora „zapisz” (2026-11-28), warunkowo po zielonym przebiegu autora kart. Weryfikacja autora kart
[SPR]: sumy kontrolne SHA-256 30 / 30 zgodne z `g4/tests-v006-sha256-before-g4d-impl-4.txt`; `git diff` śledzonych plików
w `implementation/lib` i `implementation/experiments` pusty (nieśledzone spoza v006: wyłącznie 3 pliki
`results/benchmark_tables/` z 2026-11-27); przebieg autora kart z `P3NET_NB201_DATA`: `lib/tests/v006/level1`
**680 passed** (130 s), `experiments/tests/v006` **316 passed** (520 s), 0 failed, 0 skipped. Markery `needs_clarification`
w testach: 0. Znaczniki w kodzie: wyłącznie `OPEN I2-25` (2 miejsca) → runda modułu oracle (R5-B, przed EX5).

Implementacja G4d zamknięta. Otwarte po G4d (bez zmian): specyfikacje i skrypty S15 / S21 (import `test_b` v006,
`contrast` podawany) i syntetyku D-G4c (liczba replikacji — decyzja autora); odnalezienie lub ponowne pobranie parquetów
II-Plus (S23); runda modułu oracle (R5-B, I2-25); runda ramienia i planu Q-3 na II-Plus (R7-B, przed N-4); joby (fronty
źródeł, S23, D-G4c, S15 / S21) wyłącznie na „uruchom”, z kosztem przed startem.

# Runda 23 (2026-11-28) — wejście testu (B) / TOST, joby pomocnicze

Zapis na polecenie autora „zapisz” (2026-11-28); decyzje autora (AskUserQuestion 2026-11-28) → rejestr R8 (R8-A–R8-D).
Błąd G4d znaleziony przez autora kart przy specyfikacji S15: `stats._pairs` obcina ułamki (R8-A). Specyfikacja jobów
pomocniczych: `g6a/v006-g6a-helper-jobs-spec.md`. Parquety II-Plus (S23): `implementation/experiments/data/cache/nhb2plus-data/`
(32 pliki, md5 32 / 32 zgodne z Zenodo 20721374 [SPR]; katalog poza gitem, `experiments/.gitignore:25`).

## Do kart i rejestru (zapisane 2026-11-28)

1. Rejestr R8. 2. Interfejs §13.16. 3. Specyfikacja `g6a/v006-g6a-helper-jobs-spec.md`. 4. Prompty: T1 runda 9 → sumy
kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-g4d-impl-5.txt`) → I1 runda 3.

# Runda 24 (2026-11-28) — G4d-9 (T1) i błąd kodowania genotypu

Zapis na polecenie autora „zapisz” (2026-11-28). Autor testów 1, runda G4d-9: 6 nowych funkcji (14 przypadków), 0
markerów, pytanie Q1-66.

| Pytanie / kwestia | Odpowiedź |
|---|---|
| Q1-66 | indeks pary **od 0** (kolejność wejścia); komunikat zawiera nazwę warstwy i indeks, np. `stratum 'k3', pair 5: non-integer value 117.33`; test może sprawdzić oba (§13.16) |
| R8-E | błąd kodowania genotypu w pomiarze bazy (znaleziony przez autora kart przy skrypcie D-G4c) → §13.17, T1 runda 10, I1 runda 3 (rozszerzona) |

## Do kart i rejestru (zapisane 2026-11-28)

1. Rejestr R8-E. 2. Interfejs §13.16 (Q1-66), §13.17. 3. Specyfikacja jobów: D-G4c po R8-E. 4. Prompty: T1 runda 10 →
sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-g4d-impl-5.txt`) → I1 runda 3 (rozszerzona; poprzednia
wersja promptu przekreślona).

# Runda 25 (2026-11-29) — G4d-10 (T1)

Odpowiedzi z kodu v005, bez nowej decyzji autora; zapis na polecenie autora „zapisz”. Autor testów 1, runda G4d-10:
10 nowych testów (`test_g4d_nb201_encoding.py`), 1 zmieniony, 2 markery Q1-67.

| Pytanie | Odpowiedź |
|---|---|
| Q1-67 (i) | po domenach, jak `_is_cell_space` v005 (`n ≥ 6`, `'none'` w każdej z 6 pierwszych domen) [SPR `common.py:26-29`]; założenie T1 poprawne; markery zdjąć |
| Q1-67 (ii) | `CELL_EDGES` = (0,1), (0,2), (1,2), (0,3), (1,3), (2,3) [SPR `common.py:22`, `_cell_graph.py`]; w docstringu i COVERAGE zamienić źródło wtórne (`nb201_dep.py`) na kod |
| uwaga T1 (e) | zgodna z kodem: na domenach liczbowych reguła komórki nie działa (`_is_cell_space` = False) [SPR] |

## Do kart i rejestru (zapisane 2026-11-29)

1. Interfejs §13.17 (Q1-67). 2. Prompt T1 runda 11 → sumy kontrolne SHA-256 testów
(`g4/tests-v006-sha256-before-g4d-impl-5.txt`) → I1 runda 3 (rozszerzona, prompt bez zmian).

# Runda 26 (2026-11-29) — raport I1, runda 3

Odpowiedź z kodu i reguł, bez nowej decyzji autora; zapis na polecenie autora „zapisz”. Weryfikacja autora kart [SPR]:
sumy kontrolne SHA-256 31 / 31 zgodne z `g4/tests-v006-sha256-before-g4d-impl-5.txt`; `git diff` śledzonych plików pusty;
w kodzie wyłącznie `OPEN I2-25` (2); kodek adaptera `v005_adapter.py:61-70` zgodny z opisem I1.

| Pytanie | Odpowiedź |
|---|---|
| I1-17 | **(c)** + rozliczenie zapytań: bez zmiany kodowania w runach; nowa własność W-H9 (§13.18): brak komórek bez ścieżki w zapytaniach substratu i liczba zapytań = `evaluations_used` + `shadow_evaluations` (skrypt kontrolny I1: 399–580 zapytań przy b = 350, NIESPRAWDZONE, czy to cienie); test pisze T3 |

## Do kart i rejestru (zapisane 2026-11-29)

1. Interfejs §13.18 (W-H9). 2. Prompt T3 runda 12 → sumy kontrolne SHA-256 testów
(`g4/tests-v006-sha256-before-g4d-impl-6.txt`) → przebieg autora kart; I2 tylko przy czerwonym W-H9.

# Runda 27 (2026-11-29) — G4d-12 (T3)

Odpowiedzi z kodu i reguł, bez nowej decyzji autora; zapis na polecenie autora „zapisz”. Autor testów 3, runda G4d-12:
22 nowe testy (`test_v006_g4d_r26.py`), wszystkie przechodzą; zapytania = 350 + cienie na każdym z 6 runów atrapy
(NB201: 224 / 230 / 49 cieni; II-Plus: 0). Runda I2 niepotrzebna (W-H10 zielone).

| Pytanie | Odpowiedź |
|---|---|
| Q3-49 | numer zajęty (W-H9 = `git diff` pusty, I2-14) [SPR `v006-interfaces.md:480`]; nowa własność = **W-H10**, testy `test_W_H10_*`; mój błąd |
| Q3-50 | **(a)**: cień tylko przy odpowiedzi z pamięci (`elympus.py:223-233`) [SPR], rozliczenie tym samym kodem na obu przestrzeniach, sprawdzone na NB201 z cieniami; przyczyna braku cieni na II-Plus NIESPRAWDZONA [MÓJ WNIOSEK: rzadkie trafienia w pamięć przy dużej przestrzeni; możliwy wpływ atrapy]; dopisek w COVERAGE_3 |

## Do kart i rejestru (zapisane 2026-11-29)

1. Interfejs §13.18 (W-H9 → W-H10, uwaga Q3-50). 2. Prompt T3 runda 13 → sumy kontrolne SHA-256 testów
(`g4/tests-v006-sha256-before-g4d-impl-6.txt`) → przebieg autora kart → skrypt D-G4c.

# Runda 28 (2026-11-29) — zamknięcie poprawek R8-A, R8-E, W-H10; wynik S23

Zapis na polecenie autora (2026-11-29: „zapisał efekt drugiego przebiegu testów”). Weryfikacja autora kart [SPR]: sumy
kontrolne SHA-256 32 / 32 = `g4/tests-v006-sha256-before-g4d-impl-6.txt`; markery 0; przebieg autora kart z
`P3NET_NB201_DATA`: `lib/tests/v006/level1` **704 passed** (180 s), `experiments/tests/v006` **338 passed** (516 s; 316 +
22 W-H10), 0 failed, 0 skipped. Kod po commicie autora `f39a5b191` (katalogi `source_commit` czyste). Poprawki R8-A
(`test_b` / `tost` bez obcinania, `main_measure_sum`), R8-E (pomiar bazy w kodowaniu wartości, `cell_valid`), W-H10
zamknięte; runda I2 niepotrzebna. Otwarte bez zmian: `OPEN I2-25` (runda oracle).

**S23 (start na polecenie autora 2026-11-29) [SPR, `g6a/calc/s23_run.log`]:** dane uczące II-Plus (Zenodo 20721374,
32 pliki, `data/cache/nhb2plus-data/`) zawierają **4 096** różnych kodów komórek (`count_distinct_cellcodes`, wyłącznie
kolumny `cellcode_*`), commit `f39a5b191`, 155 s. Interpretacja wyniku nie była ustalona przed odczytem (rejestr S23
`g1/v006-g1-decisions.md:621` formułuje tylko pytanie 4 096 vs 1 011) — odstępstwo od `CLAUDE.md` §3, jawne;
interpretacja i skutek dla adaptera / karty N-1 **[otwarte] — decyzja autora**. Siódme ujawnione spojrzenie na II-Plus
(lista w karcie N-1).

# Runda 29 (2026-11-29) — fronty NB201, D-G4c n = 8 / 16, siatka c, kalibracja n, rundy R9 / R10

Zapis na polecenie autora „zapisz” (2026-11-29). Kopie przed edycją: `g4/backup-round29/` (SHA256SUMS).

- **Fronty źródeł NB201 (start na polecenie autora 2026-11-29)** [SPR, `g6a/calc/fronts_run.log`]: commit
  `f39a5b191`; cifar100 517 s, ImageNet16-120 319 s, exit 0; `results/reference_fronts/oracle__nb201_cifar100_v006.json`
  (35 punktów), `oracle__nb201_ImageNet16-120_v006.json` (44 punkty); oba przechodzą `stages.check_front_for_hash`.
  Do przebudowy po każdym późniejszym commicie kodu (R9, R10).
- **D-G4c** (start na polecenie autora 2026-11-29, n ∈ {8, 16, 32}): n = 8 i 16 przechodzą na wszystkich poziomach,
  „brak c” 0 / 1 800; tabela w `g6a/v006-g6a-helper-jobs-spec.md` §1 „Wynik”. n = 32 w toku [otwarte].
- **Rejestr R9** (`g1/v006-g1-decisions.md`, przed R2-D21): R9-A siatka c 0–8 co 0,25 z warunkiem c ≥ 7 przy n = 32;
  R9-B siatka n {2, 4, 8, 16, 32}; R9-C D z filtrem, c per n; R9-D puste P⁺ nie przechodzi; R9-E brak c = n nie
  przechodzi; R9-F dwie rundy (R9: kalibracja n, sterownik bazy, cele NB201 182–211; R10: oracle). R8-B odsyła do R9-A.
- **S15 / S21:** skrypt `g6a/calc/s15_s21_power.py` napisany; pomiar czasu na „uruchom” (specyfikacja §4 pkt 2).

## Następne kroki

1. Wynik D-G4c n = 32 → sprawdzenie warunku R9-A. 2. Interfejs §13.19 (runda R9) z `g6a/v006-g6a-round-r9-draft.md`
→ prompty T1 / T3. 3. Pomiar czasu S15 / S21 → koszt → „uruchom”.

# Runda 30 (2026-11-29) — interfejs §13.19 i prompty R9

Zapis na polecenie autora „zapisz” (2026-11-29). Kopie: `g4/backup-round30/` (interfejsy), `g4/backup-round31/`
(rejestr, odpowiedzi); SHA256SUMS w obu.

- Interfejs `g3/v006-interfaces.md` §13.19 (I-D24 kalibracja n, I-D25 c per cel, I-D26 sterownik pomiaru bazy NB201,
  I-D27 cele NB201 182–211; W-D21–W-D24).
- Rejestr R9-G (c per cel) i R9-H (jedna lista kontekstów, seed 6060, długość 64) — decyzje autora z AskUserQuestion
  2026-11-29.
- Prompty T1 / T3 rundy R9-1: `g6a/v006-g6a-r9-prompts.md`; następnie sumy kontrolne SHA-256 testów
  (`g4/tests-v006-sha256-before-r9-impl-1.txt`) → prompty I1 / I2.
- Mój błąd (runda 29): kontrola końców linii przez `grep $''` w Git Bash nie wykrywa CR; 20 linii rundy 29 miało LF
  w pliku CRLF; poprawione (568 / 568 CRLF), kontrola teraz w Pythonie.

# Runda 31 (2026-11-29) — wynik D-G4c n = 32, start pomiaru czasu S15 / S21

Zapis na polecenie autora „zapisz i uruchom pomiar czasu S15/S21” (2026-11-29). Kopia: `g4/backup-round32/`
(specyfikacja, odpowiedzi); SHA256SUMS.

- **D-G4c n = 32:** 3 / 3 poziomy przechodzą, „brak c” 0 / 900; granica bootstrapu 0,020 / 0,042 / 0,049; c mediana
  4,5, zakres 3,75–5,5; 18 986 s. Tabela: `g6a/v006-g6a-helper-jobs-spec.md` §1. Cały job zakończony 17:44, kod 0.
- **Warunek R9-A** (c ≥ 7 przy n = 32) nie zachodzi (max 5,5); siatka c 0–8 co 0,25 zostaje, prompty R9 bez zmian.
- **S15 / S21:** pomiar czasu (`time`) uruchomiony; koszt pełnego runu podam po pomiarze, start pełnego runu na „uruchom”.

# Runda 32 (2026-11-29) — pomiar czasu S15 / S21

Zapis na polecenie autora „zapisz” (2026-11-29). Kopia: `g4/backup-round33/` (specyfikacja, odpowiedzi); SHA256SUMS.

- **Pomiar czasu S15 / S21** (`calc/s15_s21_timing.log`, kod 0, 33 s): 0,92 s / test S15, 1,20 s / test S21; koszt pełnego
  runu ≈ 34 worker-h (S15 30,6; S21 3,3); zegar [SZACUNEK] 2–9 h na 16 procesach. Szczegóły: `g6a/v006-g6a-helper-jobs-spec.md`
  §4 pkt 2. Pełny run na „uruchom” [otwarte].

# Runda 33 (2026-11-29) — R9-1, pytania autorów testów 1 i 3

Odpowiedzi z kodu i kart; propozycje [MÓJ WNIOSEK] zatwierdzone przez autora („zapisz”, 2026-11-29). Kopia:
`g4/backup-round34/` (interfejsy, odpowiedzi, prompty R9); SHA256SUMS. Interfejs: `g3/v006-interfaces.md` §13.20.
Raporty: T1 — 43 nowe testy (41 pada, oczekiwane), 12 zmienionych (tylko forma c), 0 markerów; T3 — 51 nowych testów
(50 pada, oczekiwane), 47 z markerami Q3-51–Q3-54.

## Autor testów 1

| ID | Odpowiedź | Źródło |
|---|---|---|
| Q1-68 | wymagane `context_seed: int`, `graph_replica: int` w `calibrate_n`; `n_contexts_list = len(contexts)`; `context_generator = CONTEXT_GENERATOR` | `measure_base.py:117`; [MÓJ WNIOSEK] |
| Q1-69 | brak c: `c[k] = None`, `sigma[k]` = σ_k, `p_plus[k] = None`, `edges[k] = None` | R9-E; [MÓJ WNIOSEK] |
| Q1-70 | zamknięta lista `V005_SEEDS` / `NB201_TARGET_SEEDS`; inne → `ValueError` | A8-I; CLAUDE.md §3 |
| uwaga | `test_R8_E_measure_source_additive_gives_zero_d` przechodzi niezależnie od formy c: filtr tylko przy zmianie znaku [SPR `graph.py:178`] | — |

## Autor testów 3

| ID | Odpowiedź | Źródło |
|---|---|---|
| Q3-51 | **(b)** (zmiana wyboru autora testów): `calibrate_nb201(*, substrates=None, out_dir=BASE_DIR, repo=REPO_ROOT)`, `measure_nb201(...)`, cienki `main(argv)`; bazy pilotażowe `base_strengths_path(..., root=out_dir)`; przeróbka 19 testów | `run_experiment_v006.py:140`, `v006_build_source_fronts.py:119`, Q3-44 |
| Q3-52 | (a) `method`, `instances`, `seeds`, `b` | §13.19 I-D27 |
| Q3-53 | `<commit>-tgt` (małe litery), `RUN_ROOT_ITEMS` + `"tgt"`, `item: TGT` w konfiguracji; mój nieprecyzyjny zapis w §13.19 | `stages.py:322` |
| Q3-54 | (a) `build_nb201_targets(run_root, *, front_dir, out_dir, repo) -> Path` + `main(argv)` | jak Q3-51 |
| Q3-55 | (a) tylko `FRONT_CODE_DIRS`, pomocnik `source_commit(repo)`; mój nieprecyzyjny zapis „`implementation/`” w §13.19 | `v006_build_source_fronts.py:50-53`; §13.11 |
| czas | przekroczenie ~30 s dopuszczalne; odniesienie `calibrate_n` w fixture modułu | [MÓJ WNIOSEK] |

## Następne kroki

1. Prompty T1 / T3 runda R9-2 (`g6a/v006-g6a-r9-prompts.md`). 2. Po raportach: sumy kontrolne SHA-256 testów
(`g4/tests-v006-sha256-before-r9-impl-1.txt`) → prompty I1 / I2.

# Runda 34 (2026-11-29) — R9-2, raporty autorów testów 1 i 3

Zapis na polecenie autora „zapisz” (2026-11-29). Kopia: `g4/backup-round35/` (interfejsy, odpowiedzi, prompty R9);
SHA256SUMS. Interfejs: `g3/v006-interfaces.md` §13.20 (dopisek Q3-56).
Raporty: T1 — 7 nowych testów, plik 48 failed / 2 passed (oczekiwane), 0 markerów, bez pytań; T3 — 70 testów,
69 pada (oczekiwane), markery Q3-56 na 2 testach. Czas plików (T1 176 s, T3 ~124 s) zmierzony podczas runu S15 / S21
na 16 rdzeniach — [MÓJ WNIOSEK] obciążenie maszyny; przyczyna NIESPRAWDZONA, pomiar powtórzyć po runie.

| ID | Odpowiedź | Źródło |
|---|---|---|
| Q3-56 | **(a)**: klucze `substrates` dokładnie {`cifar100`, `ImageNet16-120`}; inny albo brakujący → `ValueError` przed zapytaniem; markery zdjąć, testy bez zmian | W-D23 (a), §13.19; [MÓJ WNIOSEK] |

## Następne kroki

1. Prompt T3 runda R9-3 (zdjęcie markerów Q3-56). 2. Sumy kontrolne SHA-256 testów
(`g4/tests-v006-sha256-before-r9-impl-1.txt`) → prompty I1 / I2.

# Runda 35 (2026-11-30) — raporty I1 i I2 (R9-1), awaria systemu

Zapis na polecenie autora „zapisz” (2026-11-30). Kopia: `g4/backup-round36/`; SHA256SUMS. Interfejs: §13.21; rejestr R9-I.

Raporty (liczby implementujących, niepowtórzone przez autora kart): level1 754 / 754; `experiments/tests/v006` 405
przechodzi, 3 nie. Pliki testów zgodne z `tests-v006-sha256-before-r9-impl-1.txt` [SPR 2026-11-30]. I1: bez pytań.

| ID | Odpowiedź | Źródło |
|---|---|---|
| I2-29 | 12 plików zamiast 10; luka karty (§13.19 nie wskazało testu r17); T3 dopisuje `tgt` | `test_v006_g4d_r17.py:66-80` |
| I2-30 | (a); T3 dopisuje testy odmów | [MÓJ WNIOSEK] |
| I2-31 | (a), `quarantine/` pominięte | `run_pipeline.py:496, 542` |
| I2-32 | błąd testu: T3 różnicuje atrapę frontu per zbiór; `front_sha256` = mapa | `test_v006_r9.py:684` |
| I2-33 | pkt 1, 2, 3, 5 przyjęte (konfiguracje źródeł różnią się tylko instancją i datasetem [SPR]); **pkt 4: odmowa przy `-dirty`** | [MÓJ WNIOSEK] |
| I2-34 | decyzja autora: porównanie z `f6925d70b` | R9-I |

- **Awaria systemu 2026-11-29 ok. 22:35** (zdarzenia 41 i 6008, BugcheckCode 270; przyczyna NIESPRAWDZONA): run S15 / S21 od
  18:23 przerwany bez wyników (najwyżej 4 h 12 min); żadna porcja nie została zapisana ani obejrzana. Pozostałe pliki bez
  uszkodzeń (63 pliki bez bajtów NUL, kopie rund 28–35 zgodne).
- **Skrypt S15 / S21:** zapis częściowy i wznawianie, 8 procesów (decyzja autora 2026-11-30, AskUserQuestion); funkcje modelu
  bez zmian (AST); powtórka pełnego runu uruchomiona na polecenie autora 2026-11-30 (`calc/s15_s21_run2.log`).
- **Sprostowanie:** §13.19 nie miało przekreśleń `<commit>-TGT` i „`implementation/`” (były tylko cytaty w §13.20);
  poprawione. Czas 48 min testu kalibracji niewyjaśniony — szacunek 20–40 min prawdziwej kalibracji niepotwierdzony.

## Następne kroki

1. T3 runda R9-4 → sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-r9-impl-2.txt`) → I2 runda R9-2.

# Runda 36 (2026-11-30) — raport T3 (R9-4) i sprostowania autora testów 3

Zapis na polecenie autora „zapisz” (2026-11-30). Kopia: `g4/backup-round37/`; SHA256SUMS. Testy **niezamrożone**: pełny
przebieg `experiments/tests/v006` autora testów 3 w toku; sumy kontrolne SHA-256
(`g4/tests-v006-sha256-before-r9-impl-2.txt`) po jego wyniku.

- **Raport (liczby autora testów 3, niepowtórzone przez autora kart):** nowe testy: I2-30 34, I2-31 12, I2-33 pkt 4 3,
  W-H9 44; przed I2 padają 2 (`-dirty`, oczekiwane); markery 0, pytania 0. Zmienione pliki [SPR]: `test_v006_r9.py`,
  `test_v006_harness.py`, `test_v006_g4d_r17.py`, `test_v006_g4d_r26.py` (tylko docstring; brak w raporcie, jest
  w COVERAGE_3), `COVERAGE_3.md`, `QUESTIONS_3.md`; kod źródłowy v006 bez zmian (daty plików).
- **Odczytania przyjęte** [MÓJ WNIOSEK]: „przed odczytem śladów” (I2-33 pkt 4) = żaden plik runu ani frontu nie jest
  otwarty; `quarantine/` (I2-31) = bezpośrednio pod run rootem (`run_pipeline.py:496`).

## Niezależność testów (do Limitations, „niezależność częściowa”)

1. **G4d-12:** autor testów 3 wyświetlił `v005/common.py:15-35` (raport mówił: tylko `:19-22`), w tym `_is_cell_space`
   i początek docstringu `is_valid`; sprawdzacz ścieżki w teście W-H10 napisał po tym odczycie. Algorytm ścieżki `is_valid`
   zaczyna się po l. 35 [SPR]. To zamrożony kod v005; linię 22 wskazał prompt, odczyt wykraczał poza prompt.
2. **G4d-12:** zablokowane polecenie obejmowało też ciało `build_search_space_v006` i wypisanie domen; według autora
   testów 3 nie zostało wykonane (NIESPRAWDZONE).
3. **R9-1:** wzorcowa suma SHA-256 `ITEMS` pochodzi z importu implementacji: test wykrywa zmianę od 2026-11-29, nie
   zgodność z kartą. Zgodność z A11a sprawdza `test_W_D9_items_equal_a11a_table` (`test_v006_g4d.py:247`); pochodzenie
   jego stałych wzorcowych NIESPRAWDZONE.
4. **R9-4:** autor testów 3 czytał I2-30–I2-34 w `v006-implementer-questions.md` (opis wdrożenia). Autor kart przepisał
   z tego samego opisu reguły I2-30 i I2-31 do §13.21, więc testy I2-30 i I2-31 sprawdzają regułę powstałą z kodu.

Testów nie powtarzamy z tego powodu (propozycja autora kart, zatwierdzona „zapisz”).

## Następne kroki

1. Wynik pełnego przebiegu T3 → sumy kontrolne SHA-256 testów → I2 runda R9-2.

# Runda 37 (2026-11-30) — pełny przebieg T3, sumy kontrolne przed R9-2, wyniki S15 / S21

Zapis na polecenie autora „zapisz wyni S15/S21 i rundę 37” (2026-11-30). Kopia: `g4/backup-round38/`; SHA256SUMS.

- **Pełny przebieg T3** (`experiments/tests/v006`, liczby autora testów 3, niepowtórzone przez autora kart): 501 przeszło,
  2 padły (`test_W_D24_targets_dirty_repo_refused_before_reading[tracked]`, `[untracked]`; oczekiwane przed I2), 0
  pominiętych, 1 h 02 min 24 s; markery 0, pytań 0. Zgodność liczby [MÓJ RACHUNEK]: 408 + 93 nowe + 2 przypadki
  parametryzowanego testu r17 (konfiguracje `v006_tgt__*`) = 503.
- **Testy zamrożone przed I2 R9-2:** `g4/tests-v006-sha256-before-r9-impl-2.txt` (34 pliki, `sha256sum -c` zgodne)
  [SPR]. Ostatnia zmiana pliku z testami 01:36:23, start przebiegu 01:37:16; po starcie zmieniły się tylko
  `COVERAGE_3.md` i `QUESTIONS_3.md` (01:37:47). Względem `…-before-r9-impl-1.txt` różni się 6 plików z rundy 36. Markerów
  `needs_clarification` w obu katalogach testów brak. Kod źródłowy v006 bez zmian od 2026-11-29 (daty plików).
- **Czas testu kalibracji** (`test_W_D23_calibrate_file_equals_calibrate_n_plus_source_commit`): setup 1242,7 s + call
  1183,4 s = 2426,1 s (40,4 min; 65 % przebiegu) w warunkach obciążenia: S15 / S21 liczyło przez cały przebieg [SPR,
  `s15_s21_run2.log`]. Przyczyna długiego czasu NIESPRAWDZONA; zadanie 3 I2 R9-2 zostaje, pomiar bez S15 / S21.
- **S15 / S21 zakończone** (08:32:29, exit 0): wyniki i braki w `g6a/v006-g6a-helper-jobs-spec.md` §5.

## Następne kroki

1. I2 runda R9-2 (prompt: `g6a/v006-g6a-r9-prompts.md`; testów nie zmienia).
2. Skrypt przeliczenia MDE na ewaluacje (§5 specyfikacji) — na „napisz”, potem „uruchom”.

# Runda 38 (2026-11-30) — raport I2 (R9-2), czas testu kalibracji, nazwa S21

Zapis na polecenie autora „zapisz” (2026-11-30). Kopia: `g4/backup-round39/`; SHA256SUMS.

- **I2 R9-2 domknięte** (zmiany plików 08:27; pytest 08:39–09:07 wg I2; raport wklejony później). Prompt I2 przekazany
  autorowi drugi raz był zbędny: autor kart nie sprawdził stanu plików.
- **Sprawdzone przez autora kart [SPR]:** sumy testów 34 / 34 (`tests-v006-sha256-before-r9-impl-2.txt`), 34 pliki;
  `v006_nb201_targets.py`: odmowa przy `-dirty` pierwszym krokiem `build_nb201_targets`; `OPEN` w kodzie i konfiguracjach
  v006 tylko I2-25 (`run_experiment_v006.py:286`, komentarz w `v006-pilots.yaml:12`); I2-29–I2-34 zamknięte
  w `v006-implementer-questions.md`; istniejące pliki v005 bez zmian względem `f6925d70b` (6 katalogów `experiments/` + `p3net/v005/`).
- **Liczby implementującego I2, niepowtórzone przez autora kart:** `experiments/tests/v006` 503 / 503,
  `lib/tests/v006/level1` 754 / 754; pytań brak.
- **Czas testu kalibracji (zadanie 3), przebiegi jednokrotne, bez rozrzutu:** 1053 s bez S15 / S21 wobec 2426 s (T3) i 2906 s
  (I2, 2026-11-29) przy S15 / S21. Dwa przebiegi pod obciążeniem i jeden bez zgodne z konkurencją o CPU; przyczyna
  niedowiedziona (taktowania nie sprawdzono, przebiegi różniły się też innymi warunkami) [MÓJ WNIOSEK]. Test liczy pełne
  `calibrate_n` dwa razy, wg I2 ok. 526 s na wywołanie; udział `calibrate_from_replicas` 93 % z profilu, w którym ok. 3 min
  biegło jeszcze S15 / S21 (sprostowanie I2).
- **Prawdziwa kalibracja:** ok. 9 min, najwyżej ok. 18 min przy 33 krokach siatki [SZACUNEK I2], bez wczytania danych
  i kosztu prawdziwych zapytań (NIESPRAWDZONE). Zastępuje szacunek 20–40 min, też niepotwierdzony.
- **Nazwa S21:** „rozmiar testu (B)” (rejestr R8-F). Wyniki S15 / S21: `g6a/v006-g6a-helper-jobs-spec.md` §5; skrypt
  `g6a/calc/s15_mde_raw.py` napisany, nieuruchomiony.

## Następne kroki

1. `s15_mde_raw.py` na „uruchom”.
2. Decyzja autora o kolejności: rundy kodu (R10, Q-3, brakujące skrypty) przed jobami NB201 czy odwrotnie [otwarte].

# Runda 39 (2026-11-30) — MDE H1′ w ewaluacjach

Zapis na polecenie autora „zapisz, raportujemy obie bez wyróżniania głównej” (2026-11-30). Kopia: `g4/backup-round40/`;
SHA256SUMS.

- `g6a/calc/s15_mde_raw.py` uruchomiony na polecenie autora „uruchom” (55 s, exit 0); wynik i tabela:
  `g6a/v006-g6a-helper-jobs-spec.md` §5; decyzja R8-G (różnica median i różnica średnich, bez głównej).
- S15 / S21 zamknięte: MDE (δ i ewaluacje), rozmiar testu (B). Do prerejestracji: założenia s, τ; nazwa „rozmiar”
  (R8-F); zakres MDE po s.

## Następne kroki

1. Decyzja autora o kolejności: rundy kodu (R10, Q-3, brakujące skrypty) przed jobami NB201 czy odwrotnie [otwarte].

# Runda 40 (2026-11-30) — fronty i kalibracja na `3568b9627`, decyzja S23

Zapis na polecenie autora „zapisz” (2026-11-30). Kopia: `g4/backup-round41/`; SHA256SUMS.

- **Commit autora `3568b9627`** (13:57:41); drzewo czyste; sumy testów zgodne z `tests-v006-sha256-before-r9-impl-2.txt` [SPR].
- **Fronty NB201 przebudowane** (cifar100 446 s, ImageNet16-120 302 s, exit 0, `g6a/calc/fronts_run2.log`); `sha256` obu
  frontów równe wersji z `f39a5b191` [SPR]. Sprostowanie: strażnik `check_front_for_hash` nie odrzuca frontu ze starszego
  czystego commitu (`stages.py:397`); zdania R9-F „fronty do przebudowy po każdym (strażnik)” kod nie egzekwuje.
- **Kalibracja** (`g6a/calc/nb201_calibrate_run.log`; 14:12:06–14:39:32, 1 646 s, exit 1 = brak n_kal; mój szacunek
  9–18 min był za niski). Wynik: `results/v006/base/n_kal__NB201.json`, sha256 `f9df22a0…8c54c4`. **`n_kal = None` → stop
  (R9-B).** Dwie niezależne przyczyny [SPR, plik wyniku]:

  | | cifar100 | ImageNet16-120 |
  |---|---|---|
  | c dla f1 przy m = 2 / 4 / 8 | 6,75 / 7,25 / 7,5 | 5 / 5 / 8 |
  | c dla f1 przy m = 16, 32, 64 | brak (siatka do 8) | brak |
  | c dla f2 (σ = 0) | 0 | 0 |
  | Jaccard f2 przy n = 32, q = 5 / 10 / 20 / 30 / 50 / 75 | 1 / 1 / 1 / 0,67 / 0,78 / 1 | 1 / 1 / 1 / 1 / 0,78 / 1 |

  1. f1: c rośnie z liczbą kontekstów ponad siatkę (para szumu „dodatnia”, gdy choć jeden przypadek przekracza próg,
     [MÓJ WNIOSEK z `graph.py`]); D-G4c (szum normalny) dawał najwyżej 5,5. Cięższe ogony lub niejednorodny szum:
     hipoteza, NIESPRAWDZONE.
  2. f2: próg Jaccarda 0,9 przy 15 parach oznacza identyczne zbiory: jedna zamiana krawędzi daje 0,67 / 0,78 / 0,85 przy
     k = 5 / 8 / 12 [MÓJ RACHUNEK: (k − 1) / (k + 1)]. Sama szersza siatka c nie wystarczy.

  Wstrzymane: `measure`, EX2, EX4, EX5, SP2 po A5. Niewstrzymane: cele NB201 (TGT), interfejs R10, Q-3.
- **S23: A+** (rejestr R4, S23-A+). Rekomendacja autora kart zmieniała się w rozmowie (A+ → B → „1 + 2” → T → B); decyzja
  autora: A+. Konfrontacja z literaturą po pytaniu autora (wcześniej tylko Hirose 2021, 2026):
  - NAS-Bench-201 s. 13: „we train and evaluate every architecture without considering isomorphism”; równoważne komórki
    „might have different outputs”. Na NB201 różnice pochodzą z osobnych treningów, na II-Plus z surogatu [MÓJ WNIOSEK].
  - NAS-Bench-101 s. 11: duplikaty usuwane przy zbieraniu danych; BANANAS s. 26: „isomorphism-removing subroutine”, bez
    niej algorytmy „may perform significantly worse” (kontrargument za kanonizacją).
  - Nosek i in. 2018 s. 6–7: test na istniejących danych zależy od tego, „whether decisions about the analysis plan are
    blind to the data” (przeciw C).
  - Hirose 2026 s. 10: „inherent estimation errors”; s. 11: średni τ 0,940; wartości dla naszych dwóch celów w tabeli-
    obrazku, nieodczytane. NAS-Bench-301 (Siems i in.): PDF brak, `refs.bib` brak.
- **Nieskonfrontowane z literaturą:** rekomendacja diagnozy kalibracji, propozycje R10 i Q-3 (tylko rejestr i kod).

## Następne kroki

1. Kalibracja: przegląd literatury (stabilność zbiorów, próg dla maksimum szumu), skrypt diagnozy na „napisz”, potem
   decyzja autora o c i o n osobno.
2. Cele NB201 (TGT, 60 runów) na „uruchom”, z kosztem.
3. Propozycje R10 i Q-3 omówione na czacie; nie są zapisane.

# Runda 41 (2026-11-30) — diagnoza kalibracji, literatura, decyzje R11

Zapis na polecenie autora „zapisz” (2026-11-30). Kopia: `g4/backup-round42/`; SHA256SUMS.

- **Skrypt diagnozy** `g6a/calc/nb201_noise_diag.py` (sha256 `4bba04f3…c25cd`; reguły odczytu w docstringu przed runem, progi =
  wybór autora kart); run 15:18:51–15:35:09 na polecenie autora „uruchom”, commit `3568b9627`, `table` 871 s, `run` 27 s,
  exit 0. Źródła NB201 (777 / 888), bez instancji docelowej. Log `nb201_noise_diag_run.log`, tablica
  `nb201_sources_table.npz`, wynik `nb201_noise_diag.json`. Postęp `table` nie drukował się (indeksy podzielne przez 1 000 to
  komórki niepoprawne), bez wpływu na wynik.
- **Kontrola:** σ i c przy m = 2, 4, 8 identyczne jak w kalibracji (6,75 / 7,25 / 7,5; 5 / 5 / 8) [SPR].
- **Odczyt (reguły sprzed runu):** Q1 wymagane c m = 8 → 64: 7,5 → 8,5 (cifar100), 8 → 17,75 (ImageNet16-120); „wzrost
  strukturalny” spełniony tylko na ImageNet16-120. Q2 rozrzut kwintyli 1,49 / 1,92 (próg 2: nie); maksimum ze skalą lokalną
  0,93 / 0,70 (≤ 0,75: tylko ImageNet16-120); kurtoza nadmiarowa 6 / 73. Q3 obserwowane maksimum poniżej kwantyla 0,95 przy
  losowych znakach (oba). Q4 grafy 777 vs 888, wszystkie konteksty, f1: bez filtra najniższy Jaccard 0,67 / 0,5; c = 4:
  0,78 (q = 50), poza tym 1; c = 8: 1 wszędzie; „żadne n nie przejdzie” = tak (oba). Q5 D f2 prawie remisowe
  (0,259 / 0,245 / 0,196 / 0,195 / 0,189…).
- **n_bud** ok. 4–10 [MÓJ RACHUNEK: 168 GPU-h / (417 × 2 × 0,02–0,0475 GPU-h); czas treningu to szacunek z A5].
- **Literatura (przegląd celowany, nie systematyczny):**
  - [W, pobrane i przeczytane, PDF-u w repo brak] Nichols i Hayasaka 2003, s. 4–5: próg FWE = kwantyl rozkładu maksimum;
    s. 16: permutacja wymaga wymienności. Kuncheva 2007, s. 2: I_C = (rN − k²) / (k(N − k)). Nogueira i in. 2018, s. 45–46:
    Jaccard bez poprawki na przypadek; s. 14–15: przedziały ufności. „Heed the Noise”, s. 2.
  - [L] wdVIG GECCO'25, s. 1: „it may be hard to decide what threshold shall we use”; SLL GECCO'26, s. 1: „the weighted
    non-monotonicity check is not available”, s. 7: test niemonotoniczności „much less sensitive to noise”.
  - Źródło wtórne: DG2 (próg z błędu zaokrągleń). Do cytowania w tekście: wymaga PDF-u i `refs.bib`.
- **Karta decyzji (c i n) omówiona na czacie; decyzje: C2, N1 → rejestr R11.** Sprostowanie w rozmowie: reguła wyniku D-G4c
  (R8-D) przy C2 prawie na pewno nie przejdzie (każda para ma ponad tysiąc przypadków), stąd R11-C.

## Następne kroki

1. Interfejs §13.22 (zmiana kalibracji i pomiaru bazy) i własności W — propozycja do zatwierdzenia, potem rundy testów.
2. Cele NB201 (TGT) na „uruchom”. 3. D-G4c z nową regułą po zmianie kodu. 4. R10, Q-3: bez zmian (niezapisane).

# Runda 42 (2026-11-30) — cele NB201, §13.22, decyzje R11-D–R11-J i R12

Zapis na polecenie autora „zapisz wszystko” (2026-11-30). Kopia: `g4/backup-round43/`; SHA256SUMS.

- **Cele NB201 (TGT)** uruchomione na polecenie autora „uruchom”; commit `3568b9627`, drzewo czyste; run root
  `results/runs/3568b962-tgt`; 60 / 60 runów (30 na źródło, seedy 182–211, b = 350, 350 wykorzystanych ewaluacji), kwarantanna
  pusta, 176 s, exit 0 (`g6a/calc/nb201_tgt_run.log`); skrypt celów 11 s, exit 0 (`nb201_tgt_targets.log`). Plik
  `results/v006/targets/targets__NB201_sources.json`, sha256 pliku `735cb073…2babb`, sha256 celów `587a7a7f…bf4cb` [SPR]. Mediany IGD+
  maleją z budżetem (cifar100 0,123 → 0,024; ImageNet16-120 0,118 → 0,027). Runy i cele są nieśledzone w gicie.
- **§13.22** w interfejsach; decyzje autora R11-D–R11-J; R10 = O1, Q-3 = P1 (R12). Usunięto z propozycji błędną kalibrację c wewnątrz
  `measure_source` (R11-D).
- **Niezmienione, do zmiany razem z testami i kodem:** claim C-V03, W-G7 / W-G7a w testach, skrypt D-G4c (nowa wersja z R11-C),
  opis D-G15.

## Następne kroki

1. Prompty T1 / T3 dla §13.22 — na „napisz prompty”. 2. §13.23 (R10) i §13.24 (Q-3): propozycje do zatwierdzenia.
3. Po implementacji: D-G4c, baza NB201, EX2 / EX4.

# Runda 43 (2026-11-30) — R11-1 i R11-2: raporty testerów, odpowiedzi, agenci

Zapis na decyzję autora „Zapisz i uruchom I1 i I2” (AskUserQuestion 2026-11-30). Kopia: `g4/backup-round44/`; SHA256SUMS.

- **R11-1 (sesje ręczne T1, T3; liczby autorów testów, niepowtórzone):** T1: 49 nowych testów (93 przypadki), 6 zmienionych, 24 usunięte
  (36 przypadków), 84 padające przed implementacją, 5 markerów (Q1-71–Q1-75); T3: 48 nowych przypadków (W-D28, W-D29), W-D23
  przepisane, 6 usuniętych, 4 markery (Q3-57–Q3-60). Kod źródłowy w trakcie rundy niezmieniony [SPR, `git diff HEAD`].
- **Odpowiedzi Q1-71–Q1-76, Q3-57–Q3-61:** decyzje autora 2026-11-30, w §13.22 („Doprecyzowania”).
- **R11-2 (agenci bez kontekstu, uruchomieni przez autora kart na ustalenie autora z 2026-11-30; pracowali w katalogu bez `p3net/v006`):**
  T1 zdjął 5 markerów, zmienił 2 testy, dodał 1; T3 zdjął 3 markery, usunął `test_W_D28_file_n_noise_cases`, dodał 1. Zmienione tylko
  pliki dozwolone [SPR, porównanie z sumami sprzed rundy], końce linii zachowane. Po scaleniu: 141 przypadków w nowych plikach, 10
  przechodzi, 131 pada albo kończy się błędem fixture (przed implementacją), markerów `needs_clarification` 0; zbieranie `level1`
  i `experiments/tests/v006`: 1 349 testów bez błędów.
- **Niezależność testów (do Limitations):** (a) T3 (R11-1) wypisał sygnatury implementacji (`grep '^def'`) i linie 185–200
  `v006_measure_nb201_base.py` do `/dev/null`: wyjście poza zakaz czytania kodu, treści nie widział. (b) Od R11-2 testerzy
  i implementujący to agenci tego samego modelu co autor kart (autor kart pisze prompty i pierwszy widzi raporty); kod źródłowy
  jest poza katalogiem agenta, zakaz czytania poza nim jest tylko w prompcie. (c) Agent T1 utworzył i usunął poza katalogiem pracy
  katalog z kopiami własnych plików.
- **Uzupełnienie R11-2 → R11-3:** test na Q1-76 (T1, agent) przed zamrożeniem.

## Następne kroki

1. Sumy kontrolne SHA-256 testów (`g4/tests-v006-sha256-before-r11-impl-1.txt`). 2. I1, potem I2 (agenci). 3. Weryfikacja autora kart.

# Runda 44 (2026-11-30) — §13.23, §13.24, implementacja I1 (R11), przygotowanie rundy R13

Zapis na polecenie autora „zapisz” (2026-11-30). Kopia: `g4/backup-round45/`; SHA256SUMS.

- **R11-3 (T1, agent):** 3 testy (4 przypadki) na Q1-76; testy zamrożone: `g4/tests-v006-sha256-before-r11-impl-1.txt` (36 plików, markerów 0,
  145 przypadków w nowych plikach; 132 padały, 10 przechodziło, 3 błędy fixture przed implementacją) [SPR].
- **I1 (R11, agent):** zmienione `graph.py`, `measure_base.py`, `v006-implementer-questions.md` (I1-18). Raport: `level1` 816 passed
  (106,6 s). Weryfikacja autora kart [SPR]: sumy testów zgodne, `pair_strength` i `noise_level` stare i nowe na funkcji sztucznej (dwie
  przestrzenie, 600 porównań) 0 różnic. Pozostałe liczby z raportu niepowtórzone. I2: w toku.
- **§13.23 (R10) i §13.24 (Q-3)** zapisane; decyzje R12-C, R12-D, I1-18 (b).
- **Sprawdzone przez autora kart [SPR]:** `arms.py` `_kg_graph` przy `q = None` → pusty graf; `test_v006_r9.py:367` wymaga `q_star is None`
  (do zmiany w R13); API NHB-II przyjmuje seed i klucz tabeli zawiera seed oraz `hashv` [SPR, `nashpobench2api/api.py:122-165`]; że kody równoważnych komórek mają ten
  sam wynik w NHB-II: [MÓJ WNIOSEK, hash architektury]; wartości nieczytane.

## Następne kroki

1. Raport I2 i pełne pytesty. 2. Runda R13: T1 i T3 (agenci) dla I1-18 (b), §13.23, §13.24; decyzja autora „uruchom T1 i T3 po I2” (2026-11-30).

# Runda 45 (2026-11-30) — raport I2 (R11), weryfikacja, przygotowanie R13

Zapis na polecenie autora „zapisz” (2026-11-30). Kopia: `g4/backup-round46/`; SHA256SUMS.

- **I2 (R11, agent):** `v006_measure_nb201_base.py` (I-D35), `stages.py` (I-D36), `v006-implementer-questions.md` (I2-35). Raport:
  `experiments/tests/v006` 537 / 537 (712,6 s), `level1` 816 / 816 (125 s), sumy testów zgodne. Weryfikacja autora kart [SPR]:
  zmienione tylko te pliki i pliki I1, sumy testów zgodne (36 plików), kod sterownika i `n_contexts_nhb` przeczytane; liczb pytest nie
  powtórzono.
- **Nowe pytanie I2-35:** pole `n_kal` w `measure__NB201__<dataset>.json`; wdrożone: pola nie ma. Propozycja autora kart: (a) pola nie ma
  (R11-B, R11-E) [otwarte — decyzja autora].
- **Ryzyko znalezione w weryfikacji (autor kart):** `_replicas(None)` tworzy **cztery** `NB201SourceSubstrate`, każdy z własnym API; jedna
  instancja API po przejściu tablicy trzymała 16,9 GB [SPR, pomiar przy `nb201_noise_diag.py table`; 0,6 GB wolne z 31,7 GB]. Cztery
  pełne tablice (625 kontekstów na parę) przekroczyłyby pamięć [MÓJ WNIOSEK]. Propozycja: jedna instancja API współdzielona przez cztery
  substraty (`NB201SourceSubstrate(..., api=api)`), z testem W-D28 (T3); **do zrobienia przed jobem bazy** [otwarte — decyzja autora].
- **Inne uwagi I2:** sterownik importuje prywatne `_d_configs` i `_Replica` (Q3-57); każda konfiguracja odpytywana dwa razy na replikę;
  `SOURCE_ONLY_GUARD` wołany także przed kalibracją c; `n_contexts_nhb` bez obsługi wejść ujemnych i NaN.
- **Skrypt D-G4c v2** `g6a/calc/dg4c_synthetic_v2.py` (sha256 `4f47d14c…e69a083e`; nieuruchomiony; zapis częściowy; nagłówek z sumą `graph.py`
  i `measure_base.py`, więc uruchomić po zmianie I1-18 (b)).
- **M. Przewoźniczek** wyraził zgodę na kodowanie tabeli par (podał autor 2026-11-30); **termin: [otwarte]**.
- **Spis skryptów do G6a / G6b / G7:** `g6a/v006-g6a-scripts.md` (propozycja autora kart).

## Następne kroki

1. R13: T1 i T3 (agenci, uruchamiam na polecenie „uruchom T1 i T3 po I2”). 2. Decyzje: I2-35, wspólne API (pamięć). 3. Termin kodowania.

# Runda 46 (2026-12-01) — R13-1 (T1, T3, agenci), odpowiedzi, przygotowanie R13-2 i implementacji

Zapis na polecenie autora „zapisz i uruchom I1 i I2 po T1 i T3” (2026-12-01). Kopia: `g4/backup-round47/`; SHA256SUMS.

- **T1 (R13-1):** 31 nowych testów (103 przypadki) w `test_r13_oracle.py`, 2 nowe testy I1-18 (b) (12 przypadków); 29 przypadków z markerem, pytania
  Q1-77–Q1-80. **T3 (R13-1):** `test_v006_r13.py` (36 funkcji, 123 przypadki), 71 przypadków z markerem, `test_v006_r9.py` (baza pilotażowa
  `q_star = 30`), pytania Q3-62–Q3-68. Zmienione tylko dozwolone pliki [SPR]; wyniki przeniesione do repo. Przebieg nowych plików (przed
  implementacją): 221 pada, 114 przechodzi [SPR].
- **Błąd autora kart znaleziony przez T1:** strażnik I-D37 (1) przez `EXCLUDED_EVERYWHERE` odrzuciłby oracle na NHB-II i II-Plus (poprawione).
- **Decyzje autora:** R12-E; testerzy robią R13-2 (zdjęcie markerów, zgodność sygnatur, wspólne API, I2-35).
- **R13-2:** w toku (agenci T1 i T3). **Po niej:** sumy kontrolne `g4/tests-v006-sha256-before-r13-impl-1.txt`, I1, potem I2 (agenci; polecenie autora 2026-12-01).

# Runda 47 (2026-12-01) — R13-2, implementacja I1 i I2, D-G4c v2

Zapis na polecenie autora „zapisz” (2026-12-01). Kopia: `g4/backup-round48/`; SHA256SUMS.

- **R13-2 (T1, T3, agenci):** markery 0; T1 `test_r13_oracle.py` 33 testy / 120 przypadków (Q1-77–Q1-80 zamknięte); T3 `test_v006_r13.py` 41 / 132
  (Q3-62–Q3-68 zamknięte, testy wspólnego API i I2-35, dwa stare testy zmienione). Zamrożone `g4/tests-v006-sha256-before-r13-impl-1.txt`
  (38 plików; 1 617 zebranych). Commit autora `c19ff4e27` obejmuje scalone testy.
- **I1 (agent):** `graph.py` (I1-18 (b)), `measure_base.py` (`_context_fields`), nowy `oracle.py`; raport `level1` 948 / 948; sumy testów zgodne; kod
  strażnika oracle przeczytany przez autora kart [SPR]. Pytanie I1-19 → R12-F.
- **I2 (agent):** `stages.py`, `run_experiment_v006.py`, `v006_measure_nb201_base.py` (jedno API, `PILOT_Q = 30`), `v006_adapter.py`, nowe `v006_gate_adapter.py`,
  konfiguracje Q-3 i Q3COST, plan `v006-q3cost.yaml`. Raport: `level1` 948 / 948; `experiments/tests/v006` 665 przechodzi, 6 pada (I2-37: błąd testu,
  potwierdzony przez autora kart w kodzie). Pytania I2-36 → R12-F; I2-37 → T3 (R13-3, agent). Weryfikacja autora kart [SPR]: sumy testów, brak zmian
  istniejących konfiguracji, przeczytane zmiany sterownika, `run_experiment_v006` i adaptera; liczb pytest nie powtórzono.
- **D-G4c v2:** wynik w `g6a/v006-g6a-helper-jobs-spec.md` §6 (przechodzi). Pliki wyniku skopiowane do `g6a/calc/`.
- **Baza NB201:** job czeka na wolną pamięć (wg I2 szczyt ok. 17 GB; 2026-12-01 wolne 4,4 GB, obcy proces `python` 11,7 GB, pochodzenie
  NIESPRAWDZONE).
- **Przedziały i liczby agentów:** czas i liczby testów z raportów agentów, niepowtórzone, chyba że oznaczono [SPR].

## Następne kroki

1. R13-3 (T3: I2-37, testy pól bramki) → nowe zamrożenie → I2 → pełne testy. 2. Commit autora. 3. Baza NB201 (pamięć!), EX2 / EX4.

# Runda 48 (2026-12-01) — R13-3, R13-4, I2 (R13-2), §13.25, decyzje R13-A–R13-G

Zapis na polecenie autora „zapisz” (2026-12-01). Kopia: `g4/backup-round49/`; SHA256SUMS.

- **R13-3 (T3):** `test_v006_r13.py` 142 przypadki (I2-37 naprawione, testy pól bramki), zamrożone `g4/tests-v006-sha256-before-r13-impl-2.txt`; przed implementacją 132 przechodzi, 10 pada.
- **I2 (R13-2):** tylko `v006_gate_adapter.py` (`gate_passed`, `gate_rejected`, `gate_real_evaluations`, `alpha_trace`; iteracja przerwana budżetem dostaje zdarzenie); raport: `level1` 948 / 948,
  `experiments/tests/v006` 676 przechodzi, 5 pada (I2-39: błędy atrap T3). Pytania I2-38 → R13-F; I2-39 → T3.
- **R13-4 (T3):** atrapy poprawione (bez zmian asercji merytorycznych). Sprawdzenie autora kart [SPR]: w kopii repo (`git archive b9309ee19`, `_p3net_runs/r13check`) 142 / 142 przechodzi (82 s). **Scalenie do repo po jobie bazy**
  (COVERAGE_3.md leży w katalogu strażnika `-dirty`).
- **§13.25** (R14) zapisane w interfejsach; decyzje R13-A–R13-G w rejestrze.
- **Job bazy NB201:** czeka na wolne 18 GB i koniec procesu `aviarium` (`g6a/calc/nb201_base_run.log`); start 2026-12-01 08:30, warunek sprawdzany co minutę.

## Następne kroki

1. Prompty T1 / T3 dla R14 (§13.25), agenci. 2. R15 (§13.26) i R16 (§13.27): interfejsy po odpowiedziach autora. 3. Scalenie R13-4 i pełny przebieg po bazie.

- **Uzupełnienie rundy 48:** §13.27 (R16) zapisane w interfejsach (decyzje R13-E); R13-4 — wpisy `COVERAGE_3.md` / `QUESTIONS_3.md` odtworzone przez agenta T3 po skasowaniu jego katalogu roboczego przez autora kart
  (strata dotyczyła tylko tych dwóch plików; test zachowany w kopii `r13check`). T1 i T3 (R14, §13.25) uruchomione (agenci).

- **Uzupełnienie rundy 48 (2):** R13-H (R15) w rejestrze, §13.26 w interfejsach. T1 i T3 (R14) przerwane limitem API i wznowione (praca zachowana).

# Runda 49 (2026-12-01) — R14-1 / R14-2 (testy), drzewo robocze, R16 w testach, instrukcja RunPod

Zapis na polecenie autora „zapisz” (2026-12-01). Kopia: `g4/backup-round51/`; SHA256SUMS.

- **R14 testy (agenci):** T1 `test_r14_pilot_stats.py` 113 przypadków; T3 `test_v006_r14.py` 85 przypadków; markery 0; pytania Q1-81–Q1-86, Q3-69–Q3-74 → R13-I.
- **Drzewo robocze** `C:\Workspace\Uczelnia\_p3net_runs\r14wt` (`git worktree --detach`, commit `b9309ee19`): implementacja R14 poza głównym repo, bo job bazy NB201 czeka
  na czyste drzewo; dane i środowiska podłączone połączeniami katalogów (junction) z głównego repo; testy w nim: R13-4 (142, sprawdzone 142 / 142 w kopii), R14;
  `COVERAGE_3.md` / `QUESTIONS_3.md` scalone (R13-4 wstawione przed R14-1 przez autora kart). Zamrożone `g4/tests-v006-sha256-before-r14-impl-1.txt` (40 plików).
  PYTHONPATH musi wskazywać `r14wt/implementation/lib/src` (pakiet zainstalowany z głównego repo) [SPR].
- **I1 (R14):** w toku w drzewie roboczym. **R16 testy:** T1 (`test_v006_r16_train.py`) i T3 (`test_v006_r16_base.py`) w toku.
- **Instrukcja RunPod:** `g6a/v006-runpod-instrukcja.md` (szkic; komendy wg §13.27, kod jeszcze nie istnieje).
- **Job bazy NB201:** nadal czeka na pamięć (proces `aviarium`).

- **Uzupełnienie rundy 49:** I1 (R14) w drzewie roboczym: nowe `pilot_stats.py`, `base_build.py`; raport `level1` 1 059 przechodzi, 2 padają (`test_W_N11_*`, suma granic HV II-Plus
  zależna od końców linii; w drzewie roboczym plik podmieniony na kopię CRLF z głównego repo, jak na laptopie autora, bez zmiany treści). Pytania I1-20, I1-21 i suma HV → R13-J.
  I2 (R14) uruchomiony. Liczby z raportu agenta, niepowtórzone.

# Runda 50 (2026-12-01) — etap G6.5 w planie i rejestrze

Zapis na polecenie autora („zaktualizuj rejestr prac”, 2026-12-01). Kopia: `g4/backup-round53/`; SHA256SUMS.

- Plan: wiersz **G6.5**, kolejność etapów, kamień 3; rejestr: **R13-K**, odsyłacze w A5 i R2-D4; spis skryptów: S3 i dopisek. **Niezapisane (czekają na osobne „zapisz”):** decyzje z
  2026-12-01 o R14 (I2-40–I2-45), R16 (format, A5, baza NHB) i własnym c na NHB zamiast c_A (D-G4d).
- Zależne pliki do zmiany po poleceniu: `v006-preregistration.md` (§8 poz. 6, §12), `g6a/v006-runpod-instrukcja.md`, §13.27.
- Job bazy NB201: zakończony 2026-12-01 14:27, exit 0, 1 776 s, commit `b9309ee19`; pliki w `results/v006/base/`; pamięć procesu 22,1 GB wobec szacunku 17 GB.

# Runda 51 (2026-12-01) — zapis decyzji R14, R16 i c na NHB

Zapis na polecenie autora („zapisz wszystko to co jest nie zapisane”, 2026-12-01). Kopia: `g4/backup-round54/`; SHA256SUMS.

- **R13-L** (R14: I2-40–I2-45), **R13-M** (R16: Q1-87–Q1-91, Q3-75–Q3-81), **R13-N** (c na NHB). Treść: §13.25 i §13.27 („Doprecyzowania”). Karta grafu: D-G4g. Limitations: L7, L36–L39. Prerejestracja: §6, §8, §9, §12.
  Instrukcja RunPod: nagłówek, kroki 2 i 3.
- **Raporty (agenci, testy nieuruchamiane przez T3):** T1 R16 50 przypadków, 32 / 32 sabotaży wykryte na własnym szkicu; T3 R16 35 przypadków [RACHUNEK agenta]; I2 R14: 85 / 85, 766 / 766, 1 061 / 1 061 w `r14wt`
  (liczby z raportu, niepowtórzone; zamrożone sumy 40 / 40 zgodne po przebiegu [SPR]).
- **Do ujawnienia:** T1 przed przerwą skopiował szkic do `/tmp/_bk` i go usunął; I2 uruchamiał testy z dodatkowym `PYTHONPATH` (wcześniejsze przebiegi `experiments/tests/v006` w `r14wt` z samym `lib/src` mogły testować moduły
  głównego repo).
- **Do zmiany w testach:** T1 R16 (formaty, A5, c na NHB, `calibration_plan` I-D5), T3 R16 (format, c, `g6a_hash_at`), T3 R14 (`manifest_a11.json`, cele v005, krótki run, awarie na trójkę).
- **Niezmienione, do aktualizacji:** C-V03 (opis reguły c sprzed R11) i nowe wiersze claimów po R11–R16.

# Runda 52 (2026-12-01) — poprawka G6.5, EX6′, test wszystkich ramion, R15 w interfejsach

Zapis na polecenie autora („wprowadź poprawki które zauważyłeś, zapisz, należy dodać brakujący test”, 2026-12-01). Kopia: `g4/backup-round55/`; SHA256SUMS.

- **R13-O:** EX6 przed G6a z bazą sztuczną (EX6′), zasada G6.5, test W-D52, smoke adaptera I-D66, czas FCNet w R17, D-G15 / D-G16 poza G6.5. §13.28, §13.26a (pełna treść R15 ze szkicu).
- **Uruchomione (agenci testerzy, bez jobów na danych):** T1 R16-2; T3 R16-2; T3 R14-3 (poprawki) i W-D52 / W-D53 / W-D54; T3 R15 (analizy, EX5, hash, koszty); W-D55 (T1). R17: szkic do napisania.

# Runda 53 (2026-12-01) — R17 zatwierdzony, c własne na FCNet, reguły stop G6.5

Zapis na polecenie autora („Zapisz i uruchom testy”, 2026-12-01). Kopia: `g4/backup-round56/`; SHA256SUMS.

- **R13-P**, karta D-G4h, §13.29 i doprecyzowanie `calibration_plan` (7 wpisów); prerejestracja §6; L40. T3 R17 i poprawka `calibration_plan` u T1 uruchomione (agenci, bez danych).
