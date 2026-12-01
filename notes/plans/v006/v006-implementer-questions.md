# v006 — pytania implementującego (G4)

Format: ID, karta / interfejs i wiersz, obie interpretacje, wdrożona interpretacja (znacznik `# OPEN` w kodzie),
testy, których dotyczy. Sesja 1 dopisuje `I1-…`, sesja 2 `I2-…`. Odpowiada autor kart / projektu.

## Sesja 1 (2026-11-26; moduły `graph`, `elympus`, `arms`, `measures`, `analysis`)

### I1-01 — `build_method` bez `shadow_objective` przy `shadow ≠ "off"`
- **Źródło:** `g3/v006-test-answers.md` Q1-13 („`shadow_objective` … wymagany przy `shadow ≠ "off"` (`ValueError`),
  także w `build_method`”); Q1-27 / §10 I-S8 runda 2: `arm_config` ustawia `"shadow"` = `"all"` (poza JAHS i MO-LS).
- **Konflikt:** testy budują ramiona eLyMPuS NB201 (`shadow = "all"`) przez `build_method(cfg, space, rng)` bez
  `shadow_objective` i oczekują działającej metody.
- **(a)** `ValueError` (dosłownie Q1-13) — **wdrożone** (`elympus.py`, konstruktor; `arms.py` `build_method`,
  `# OPEN I1-01`). **(b)** bez `shadow_objective` metoda biegnie bez pomiaru cieniowego (`shadow` → `"off"`) albo
  `build_method` ignoruje tryb z konfiguracji. Historia jest taka sama w obu (W-G14).
- **Testy czerwone przy (a), 13:** `test_arms.py::test_W_G22_built_method_equals_direct_construction` (7),
  `test_W_G1_kg_without_positive_pairs_equals_v0`, `test_W_G12_q_r_star_equal_q_star_same_config_as_kg`;
  `test_logging.py::test_W_G21_every_elympus_arm_logs_via_build_method`,
  `test_Z4_run_record_v006_fields_elympus_arms` (3). Sprawdzone w scratchpadzie na kopii testów: przy (b) wszystkie 13
  przechodzą (repo bez zmian).

### I1-02 — pula losowania KG-losowego na II-Plus
- **Źródło:** karta grafu D-G9, W-G18 („poza P⁺, k, losowaniem”); R2-D12 („losowa = |E| krawędzi jednostajnie ze
  wszystkich par”); R2-P20 / D-G9 („38 par z nowymi HP „nieznana”).
- **(a)** wszystkie pary 12 zmiennych poza krawędzią z definicji (65) — **wdrożone** (`arms.py`, `# OPEN I1-02`).
  **(b)** tylko 28 par wspólnych z NHB-II (te, z których liczone jest k).
- **Testy:** `test_arms.py::test_W_G18_definition_edge_outside_random_draw` (spełniony przy obu).

### I1-03 — porządek v005 (V0-v005-order) przy wpisach z brakami
- **Źródło:** G1-V12 („wpisy o różnych zbiorach wartości poprawnych porównywane na części wspólnej”), R2-D8
  („odniesienie = pierwsza wartość poprawna”).
- **(a)** odniesienie = pierwsza wartość poprawna **w obu** porównywanych wpisach (część wspólna) — **wdrożone**
  (`elympus.py` `orders_equal`, `# OPEN I1-03`). **(b)** każdy wpis ma własne odniesienie (pierwsza poprawna w nim).
- **Testy:** brak (przestrzenie testowe nie mają komórek niepoprawnych); `test_G1_V12_value_order_irrelevant_for_binary_variables` nie rozróżnia.

### I1-04 — `source` i `verified` w zdarzeniu `evaluation`
- **Źródło:** interfejs §2 (`"source": "fihc"|"rll"|"mixing"`, `"verified": bool`, bez definicji); karta §5.
- Losowy start (P1) i ewaluacja wyniku FIHC (E-3 a) nie są ani FIHC-em, ani RLL, ani mieszaniem w ścisłym sensie.
- **Wdrożone** (`elympus.py` `update`, `# OPEN I1-04`): oba = `"fihc"`, `verified = False`, `call_no` = ostatnie
  wywołanie 1/x (losowy start przed pierwszym FIHC: 0); `verified = True` ⇔ ewaluacja w porównaniu częściowym z
  weryfikacją (w tym CheckCircuits i RLL, które ono wywołało). **Alternatywy:** osobne źródło `"init"` dla startu;
  `verified` = flaga wywołania 1/x dla wszystkich ewaluacji FIHC.
- **Testy:** `test_logging.py::test_W_G21_evaluation_events_match_history`, `test_W_G4_every_evaluation_has_call_number`
  (spełnione przy wdrożonej wersji).

### I1-05 — licznik duplikatów funkcjonalnych II-Plus w `final_vig`
- **Źródło:** R2-D14, I-S13 (`"functional_duplicates": int | None`).
- Metoda nie dostaje przestrzeni ani klucza funkcjonalnego (momentum przy Adamie), a sygnatura §2 / §10 I-S8 nie ma
  takiego parametru. **(a)** licznik w adapterze / rekordzie runu, w logu metody zawsze `None` — **wdrożone**
  (`# OPEN I1-05`). **(b)** nowy parametr metody (np. `functional_key: Callable[[Genotype], Hashable] | None`) —
  zmiana sygnatury, wymaga nowej wersji interfejsu.
- **Testy:** `test_logging.py::test_I_S13_final_vig_functional_duplicates_none_outside_iiplus` (spełniony).

### I1-06 — granica zakresu „ewaluacje 1–100” w pomiarze cieniowym JAHS
- **Źródło:** R2-D11 po b-1, W-G14.
- **(a)** sprawdzane odpowiedzi z pamięci udzielone, gdy wykonano < 100 prawdziwych ewaluacji — **wdrożone**
  (`# OPEN I1-06`). **(b)** ≤ 100 (także odpowiedzi po 100. ewaluacji, przed 101.).
- **Testy:** `test_elympus_kg.py::test_W_G14_first100_scope_and_all_scope` (spełniony przy obu).

### I1-07 — plan kalibracji c poza NB201
- **Źródło:** W-G7, D-G15, G2-D12 D1 (tylko NB201 cifar100 ↔ ImageNet16-120, seedy 777 / 888); G1-V6 (v)
  (FCNet: D na seedach 0, 1; wycinek NHB: D seed 1, N = 1 vs 2; JAHS N = 0).
- `calibration_plan()` zwraca tylko dwa wpisy NB201 (`graph.py`, `# OPEN I1-07`). Karta nie mówi, na których
  jednostkach (zbiór, seed) kalibrować i walidować c dla FCNet i wycinka G1-15 (NHB, II-Plus), ani czy filtr B ma tam
  działać. **Alternatywy:** (a) bez kalibracji poza NB201 (c z NB201); (b) osobny plan na seedach FCNet 2–3 / G1-15.
- **Testy:** `test_arms.py::test_W_G7_calibration_plan_cross_validation_nb201`, `test_W_G7_calibration_units_disjoint_in_every_entry` (spełnione).

### I1-08 — przypadki brzegowe walidacji D-G15 / D-G16
- **Źródło:** D-G15, D-G16, Q1-11.
- **Wdrożone** (`analysis.py`, `# OPEN I1-08`): Jaccard dwóch pustych zbiorów = 1,0; odsetek w leave-one-source-out
  przy |E_A| = 0 = `None`. **Alternatywy:** `None` / 0,0 w obu albo `ValueError`.
- **Testy:** brak.

### I1-09 — wpis z brakiem potrzebnej wartości w wywołaniu bez weryfikacji
- **Źródło:** G1-O3 („wpis z brakiem przy potrzebnej wartości = „nie trafia” (ewaluacja prawdziwa)”).
- Po ewaluacji prawdziwej: **(a)** traktować jak brak wpisu — bez porównania porządku i bez RecursiveLL — **wdrożone**
  (`elympus.py` `_pc_gen`, `# OPEN I1-09`; jak v005, gdzie RLL startuje tylko w porównaniu z weryfikacją).
  **(b)** porównać świeży porządek ze znalezionym wpisem na części wspólnej i przy różnicy uruchomić RecursiveLL.
- **Testy:** brak (przestrzenie testowe bez komórek niepoprawnych).

### I1-10 — które pominięcia trafiają do zdarzenia `lazy_skip`
- **Źródło:** interfejs §2 („`lazy_skip` (pominięcie f1)”); R2-D7 („zdarzenie licznika = pominięcie f1 dla kandydata
  bez trafienia f1”).
- **(a)** każde pominięcie f1 jest zdarzeniem, z polem `f1_hit` i `estimated_saving` (0 przy trafieniu f1) —
  **wdrożone** (`# OPEN I1-10`). **(b)** zdarzenie tylko dla pominięć bez trafienia f1.
- **Testy:** `test_elympus_kg.py::test_G1_V10_lazy_skip_only_in_unverified_calls` (spełniony przy obu).

### Sesja 1, runda 3 (2026-11-27)

### I1-11 — `run_record(...)["final_vig"]` dla MO-LS
- **Źródło:** Q1-40 / §11.5 I-L2 (`run_record(...)["final_vig"]["functional_duplicates"]`); Q1-33 (MO-LS:
  `mechanism_log = None`); R2-D14 („raport po G7 ich odsetek per metoda”).
- MO-LS nie ma VIG ani wpisu `final_vig` w logu. **(a)** `rec["final_vig"] = {"functional_duplicates": n | None}`
  (sam licznik, liczony tak samo z historii) — **wdrożone** (`arms.py` `run_record`, `# OPEN I1-11`).
  **(b)** `rec["final_vig"] = None`, a licznik duplikatów MO-LS w osobnym kluczu rekordu (np. `"functional_duplicates"`).
- **Testy:** brak (testy I-L2 dotyczą ramienia KG).

### Sesja 1, korekta D-G4b (2026-11-28)

### I1-12 — zapis połówek A / B w `calibration_plan()["seeds"]` dla FCNet
- **Źródło:** karta grafu §14 D-G4b (poprawka 2026-11-28: szum A = seedy (0, 1) vs B = (2, 3)); §11.4 I-L3 (klucz
  `seeds` bez formatu); NB201: `seeds = (777, 888)` — dwa elementy porównywane ze sobą.
- **(a)** `seeds = ((0, 1), (2, 3))` — jeden element na połówkę, jak dwa seedy NB201 — **wdrożone** (`graph.py`
  `FCNET_NOISE_SEEDS`, `# OPEN I1-12`). **(b)** płaska lista `(0, 1, 2, 3)` z osobnym kluczem opisującym podział na
  połówki.
- **Testy:** `test_arms.py::test_D_G4b_calibration_plan_fcnet_per_fold` (spełniony przy obu),
  `test_D_G4b_calibration_plan_fcnet_seed_halves_format` (marker Q1-43; spełniony przy (a)). To samo pytanie co Q1-43
  autora testów.

## Sesja 2 (2026-11-26; moduły `gate`, `benchmarks.nhb2plus`, `pairs`)

### I2-01 — klucz `seed` w `P3NetQuantileGate.config()`
- **Źródło:** interfejsy §0 („`.config() -> dict` (z kluczem `seed`)”) vs §4 (`__init__(space, budget, rng, *, observer=None)`,
  bez seeda).
- **(a)** `"seed": None` (metoda nie zna seeda; seed zapisuje rekord runu) — **wdrożone** (`gate.py` `config`, `# OPEN I2-01`).
  **(b)** dodać argument `seed` do konstruktora (zmiana sygnatury §4 → nowa wersja interfejsów).
- **Testy:** brak.

### I2-02 — strażniki „test byłby pusty” w testach bramki przy budżecie 60–70
- **Źródło:** karta bramki §3 („wszystko jak P3Net-gate v005”); `test_gate_quantile.py:379, 414, 440, 488`.
- **Fakt (scratchpad, repo bez zmian):** na `int_space(6, 3)` przy budżecie 60 pierwszy i drugi FIHC zużywają 51–56
  ewaluacji; poziom 0 ma wtedy 2–3 rozwiązania i 2–4 klastry, więc w przebiegu są 1–4 kroki zmieniające. Liczba kroków
  `cluster_step` i zmieniających jest **identyczna** z `p3net.v005.methods.P3NetGate` przy tych samych seedach
  (seed 11: 2 / 1; 12: 6 / 4; 13: 2 / 1). Przy budżecie × 5 (funkcje testowe wywołane z podmienionym `run_gate`)
  wszystkie asercje treści przechodzą: W-Q5 [11, 12], W-Q4 w metodzie [11, 13], W-Q6 [5, 6], W-Q7 [(7, 8)], W-Q9 [41, 42].
- **(a)** kod zgodny z kartą; parametry testów (budżet / przestrzeń) za małe — do decyzji autora testów. **(b)** karta
  oczekuje więcej kroków bramki niż daje silnik P3 v005 (wtedy brakuje decyzji w karcie). Wdrożone: silnik v005 bez zmian.
- **Testy czerwone (7):** `test_W_Q5_reference_predictions_use_candidate_anchor[11]`, `[12]`;
  `test_W_Q4_method_thresholds_and_decision_from_reference_predictions[11]`, `[13]`;
  `test_W_Q6_rejected_step_costs_nothing_and_keeps_solution[5]`, `[6]`;
  `test_W_Q7_passed_step_one_real_evaluation_and_mogomea_on_true_values[seeds0]`.

### I2-03 — W-Q11: brak niepoprawnego kandydata mieszania w `cell_space`
- **Źródło:** W-Q11, I-G2; `test_gate_quantile.py:707` („brak kroków z niepoprawnym kandydatem, test byłby pusty”).
- **Fakt (scratchpad):** seedy 61 i 63, `pred_split`: budżet 60 → 2 kroki, 0 niepoprawnych; budżet 300 → 92–94 kroki,
  10 bez zmiany, **0 niepoprawnych**. Pole `valid` i pominięcie bramki dla niepoprawnych są w kodzie (`gate.py`
  `_gate_step`), ale ten układ ich nie wywołuje.
- **(a)** kod poprawny, test wymaga układu, w którym mieszanie tworzy komórkę bez ścieżki. **(b)** —. Wdrożone: (a).
- **Testy czerwone (2):** `test_W_Q11_unchanged_or_invalid_steps_skip_gate_in_events[61]`, `[63]`.

### I2-04 — nazwy współrzędnych-krawędzi
- **Źródło:** karta tabeli par §3 („nazwy zmiennych jak w genotypie”), W-P2, W-N2. Genotypy v005 krawędzi nie nazywają
  (`nas_genotype.py`, `nas_hpo_bench_ii_genotype.py`: krotki indeksów); protokół §2 mówi „6 krawędzi”.
- **(a)** `"edge_0"…"edge_5"` (k ↔ `CELL_EDGES[k]` ↔ `cellcode_k`, Q2-08) — **wdrożone** (`nhb2plus.EDGE_NAMES`,
  `# OPEN I2-04`; używane też w `pairs` dla NB201, JAHS, NHB-II). **(b)** nazwy z węzłów komórki (np. `"edge_0_1"`).
- **Testy:** W-N2, W-P2 (spełnione przy obu).

### I2-05 — plik granic HV II-Plus (D-N8, W-N11)
- **Źródło:** D-N8 („f2 w zakresie czasu treningu z opublikowanych danych treningowych (Zenodo) … granice zapisane
  z hashem przed pierwszym runem”); prompt rundy: bez sieci, bez otwierania danych II-Plus (instancja docelowa).
- Pliku nie da się utworzyć w tej rundzie. **Wdrożone:** `HV_BOUNDS_FILE =
  "implementation/experiments/results/benchmark_tables/nhb2plus_hv_bounds.json"` (format I-N3), `HV_BOUNDS_SHA256 = ""`,
  `load_hv_bounds` odmawia (`ValueError`) — `# OPEN I2-05`.
- **Pytanie:** kto i w którym kroku tworzy plik (odczyt zakresu f2 z danych Zenodo = spojrzenie na dane instancji
  docelowej, `CLAUDE.md` §3) i gdzie ma leżeć. **(a)** osobny krok przed G7 z decyzją autora; **(b)** inaczej.
- **Testy czerwone (3):** `test_W_N11_hv_bounds_file_matches_recorded_hash`, `test_W_N11_load_hv_bounds_format`,
  `test_W_N11_load_hv_bounds_rejects_other_hash`.

### I2-06 — które pliki trafiają do manifestu (W-N12, Q2-13 (b), Q2-27 (B))
- **Źródło:** „manifest = pliki faktycznie wczytane przez API”. Klonu API w repozytorium nie ma (karta §1: przeczytany
  2026-11-24 poza repo), więc kod API nie był czytany w tej rundzie.
- **Wdrożone** (`_nhb2plus_server.py` `load_api`, `# OPEN I2-06`): pliki `*.pt`, `*.json`, `*.parquet` otwarte przez
  Pythona podczas `API(...)` (hak audytu `open`) + `xgboost_total_time_epoch{12,200}.json` z tego samego katalogu
  (XGBoost wczytuje model w C, poza hakiem); `api_commit` z `direct_url.json` (PEP 610) zainstalowanego pakietu.
  **(b)** stała lista plików z `api.py:282-342` (wymaga przeczytania kodu API).
- **Testy:** `test_W_N12_manifest_pins_card_commit_and_model_hashes` (`iiplus_env`, bez środowiska błąd).

### I2-07 — zbiory w `pair_rows`
- **Źródło:** karta tabeli par §2 (NB201 × 1, JAHS × 3, FCNet × 4, NHB-II × 1, II-Plus × 1), test W-P1 (`N_DATASETS`).
  Karta nie nazywa zbiorów; liczności = instancje docelowe rejestru (G1-T6; nazwy Q1-12, Q1-36).
- **(a)** wiersze kluczowane instancjami docelowymi (`NB201/cifar10-valid`, JAHS `cifar10`/`colorectal`/`fashion`, FCNet
  `protein`/`slice`/`naval`/`parkinsons`, NHB-II i II-Plus `cifar10`); D, N per źródło w kolumnach — **wdrożone**
  (`pairs.SPACE_DATASETS`, `# OPEN I2-07`). **(b)** wiersze kluczowane zbiorami źródłowymi.
- **Testy:** W-P1, W-P2 (spełnione przy (a)); W-P5 (`mark_target_rows`, niezależny od wyboru).

### I2-08 — `test_W_N1_space_matches_domains` woła `space.n()`
- **Źródło:** `p3net/problem/genotype.py:80-82`: `SearchSpace.n` to `@property` (int); `test_nhb2plus.py:236`:
  `assert space.n() == 12` → `TypeError` także w środowisku II-Plus. Interfejsy §0: `SearchSpace` bez zmian.
- **(a)** błąd testu (`space.n`). **(b)** —. Kodu pod test nie zmieniam (zakaz obchodzenia).
- **Testy:** `test_W_N1_space_matches_domains` (dziś błąd z braku środowiska; po instalacji padnie na `TypeError`).

### I2-09 — położenie środowiska II-Plus
- **Źródło:** D-N7 („osobne środowisko Pythona z mostem procesowym, jak JAHS w v005”), I-N1; nazwa katalogu nie jest
  ustalona.
- **Wdrożone:** `implementation/experiments/vendor/nashpobench2plus-env/.venv` (jak `vendor/jahsbench-env/.venv`),
  serwer mostu = `p3net/v006/benchmarks/_nhb2plus_server.py` uruchamiany z `-I` (`# OPEN I2-09`). Środowiska nie
  instalowałem (prompt rundy).
- **Testy:** wszystkie `iiplus_env` / `iiplus_query` i `test_W_N1_out_of_grid_rejected_before_surrogate_call`,
  `test_W_N9_bridge_starts_in_init_and_close`, `test_W_N9_bridge_failure_raises_bridge_error`.

### Sesja 2, runda 2 (2026-11-27)

Wdrożone odpowiedzi I2-01–I2-11 (`g4/v006-g4-answers.md`): rozstrzygnięte znaczniki `# OPEN I2-01, -04, -05, -06,
-07, -09` zastąpione odwołaniem do odpowiedzi; I2-10 — manifest = stała lista plików `API._load_models`
(`api.py:276-343`) z `api.model_dir`; I2-11 — f1 = 100 − `valid_acc`. Dopisane `nhb2plus.functional_key` (I-L2).

### I2-12 — co zawiera plik bazy dla ramion KG-random, weak, bad
- **Źródło:** §11.2 („graf czytany z pliku bazy”), §11.4 I-C1 (`config()` = `arm_config(...)`), I-B4 / I-B5 (plik =
  `DomainGraph` + manifest). `arm_config` buduje graf ramienia z `base_strengths` i q\* / q_r\* (KG-random: k(q_r\*) z P⁺;
  weak / bad: zamiany na grafie KG) — tych danych w pliku bazy nie ma.
- **(a)** plik bazy = graf, którego **to ramię** używa (zbudowany wcześniej przez `arm_config` i zapisany
  `save_base_graph`); most: konfiguracja V0 z `arm` i `graph` z pliku (W-G22) — **wdrożone**
  (`methods/v006_adapter.py`, `# OPEN I2-12`). **(b)** plik = graf KG; most sam liczy weak / bad (`perturbed_graph`,
  `arm_rng(seed)`), a KG-random wymaga dodatkowo q_r\* i P⁺ (nowe pola pliku albo parametry).
- **Testy:** W-C1 sprawdza tylko KG / V0 (spełnione przy obu).

### I2-13 — `shadow_objective` w moście potoku
- **Źródło:** I1-01 (a) („`ValueError` bez `shadow_objective` przy `shadow ≠ "off"`”, także w `build_method`); §11.4
  I-C1 (`build_v006_method(kind, params, *, search_space, budget, seed, instance, base_graph_file)` — bez funkcji celu);
  `arm_config` ustawia `shadow = "all"` na NB201.
- **Konflikt:** `test_v006_pipeline.py` buduje KG i V0 na NB201 bez funkcji celu i oczekuje działającej metody.
- **Wdrożone:** opcjonalny argument `shadow_objective=None` (funkcja na wartościach domen, jak cel harnessu; most
  przekłada indeksy na wartości); bez niego `build_method` odmawia wg I1-01 (a) (`# OPEN I2-13`). Sprawdzone w
  scratchpadzie (repo bez zmian): z `shadow_objective` wszystkie asercje trzech testów przechodzą.
- **(a)** jak wdrożone + **→ T3:** testy podają `shadow_objective`; **(b)** most bez pomiaru cieniowego (sprzeczne
  z I1-01 (a)).
- **Testy czerwone (3):** `test_W_C1_config_from_arm_config_and_graph_hash_from_file`, `test_W_C1_seed_passed_through`,
  `test_W_C2_correct_base_file_accepted`.

### I2-14 — połączenie v006 z harnessem (`scripts/run_experiment.py`)
- **Źródło:** §11.2–§11.3 (konsument `scripts/run_pipeline.py` bez zmian). `run_experiment.py:205-208` rozpoznaje tylko
  rodzaje `V005_METHODS`; harness nie przekazuje `instance`, `base_graph_file` ani `shadow_objective`; nie ma
  substratu ani modułu genotypu II-Plus w `experiments/substrates`, `search_spaces` (prompt rundy pozwala dodać tylko
  most i pliki `configs/`).
- **Wdrożone:** most, pliki konfiguracji i plan (`nas_hpo_bench_ii_plus_v006.yaml`: `substrate: nhb2plus`,
  `search_space: nhb2plus_genotype`, `# OPEN I2-14`). Plan jest poprawny dla parsera YAML (W-C4–W-C7), ale potok go
  dziś **nie wykona**.
- **Pytanie:** czy dopisanie rejestracji v006 w `run_experiment.py` (nowy rodzaj metody, przekazanie `instance`, pliku
  bazy per ramię × instancja, funkcji celu do pomiaru cieniowego) i substratu II-Plus w `experiments/substrates/` jest
  osobnym krokiem przed G6 — i gdzie leżą pliki bazy (ścieżka per ramię × instancja).
- **Testy:** brak (plan sprawdzany parserem).

### Sesja 2, runda G4c (2026-11-27)

Nowe pliki: `experiments/substrates/v006_substrates.py`, `scripts/run_experiment_v006.py`, `scripts/run_pipeline_v006.py`;
`# OPEN I2-14` usunięty z `configs/search_spaces/nas_hpo_bench_ii_plus_v006.yaml` (plik nieśledzony, mój).

### I2-15 — konwencja genotypu II-Plus na poziomie harnessu (wartości czy indeksy)
- **Źródło:** §12.1 („`build_search_space_v006`: II-Plus: `nhb2plus.space()` + walidność”) — domeny = `DOMAINS`
  (nazwy operacji, wartości HP); harness trzyma **wartości** domen (`v005_adapter._Codec`), adapter II-Plus przyjmuje
  **indeksy** (Q2-06). Reguła komórki niepoprawnej (G0-6) w metodach rozpoznaje komórkę po `"none"` w wartościach
  domen (`p3net/v005/common.py:131-134`), więc przestrzeń harnessu musi mieć nazwy.
- **Konflikt:** `test_v006_harness.py` zakłada indeksy w harnessie: `test_W_H5_iiplus_wrapper…` podaje nakładce
  `Genotype(i % 3)` i oczekuje przekazania bez zmian; `test_W_H2_iiplus_functional_duplicates…` woła
  `nhb2plus.functional_key` na genotypach historii runu (wartości) → `ValueError`.
- **(a)** jak wdrożone: harness = wartości, nakładka tłumaczy wartości → indeksy (`NHB2PlusHarnessSubstrate.to_indices`,
  `# OPEN I2-15`), `v006_record` liczy `functional_key` na indeksach (kodek metody). **→ T3:** testy z genotypem
  wartości (W-H5) i z `functional_key` na `codec.to_indices` (W-H2). **(b)** harness = indeksy (przestrzeń
  `range(k)`): metody tracą regułę komórki niepoprawnej na II-Plus.
- **Testy czerwone (2):** `test_W_H5_iiplus_wrapper_single_fidelity_and_closed_by_pipeline`,
  `test_W_H2_iiplus_functional_duplicates_from_functional_key`.

### I2-16 — pola konfiguracji przestrzeni źródłowej NB201 (`substrate: nb201_source`)
- **Źródło:** §12.1 (`V006_SUBSTRATES = {"nb201_source": …}`), §11.1 (`NB201SourceSubstrate(dataset, *, seed=None)`).
  Plików `configs/search_spaces/*` dla źródeł jeszcze nie ma (runy selekcji, `v006-selection.yaml`, przed G6a).
- **Wdrożone:** pola `dataset` i `source_seed` (brak = średnia po seedach, §11.1) (`# OPEN I2-16`). Do ustalenia
  razem z `v006-selection.yaml`.
- **Testy:** brak.

### I2-17 — ramiona v005 (MO-LS) na przestrzeni tylko-v006 (II-Plus)
- **Źródło:** W-H1 („każdy inny `kind` → `run_experiment.run_single` bez zmian”); plan `v006.yaml`: MO-LS na II-Plus.
  `run_experiment.run_single` buduje przestrzeń i substrat z zamkniętych rejestrów (`:157-172`), które nie znają
  `nhb2plus_genotype` / `nhb2plus` → `ValueError`.
- **Wdrożone:** na przestrzeniach v005 — `run_experiment.run_single` wprost (W-H1 spełnione); na przestrzeni v006 —
  ta sama budowa metody (`run_experiment.build_method`) i ta sama pętla (`_execute`, kopia przebiegu `run_single`:
  `ResourceMeter`, `TimedSubstrate`, `Runner` z `BudgetOrExplorationCollapse`, poziom 4, metryki ewaluacji)
  z budowniczymi v006 (`# OPEN I2-17`). **(b)** inaczej (np. MO-LS na II-Plus poza planem `v006.yaml`).
- **Testy:** brak (W-H1 sprawdza przestrzeń NB201).

### I2-18 — W-H4 na atrapie: zero ewaluacji cieniowych; znaczenie `true_answer`
- **Fakt (scratchpad, repo bez zmian):** V0, NB201 cifar10-valid, b = 350, `FakeSubstrate` testu: seed 122 i seedy
  1–20 → **0** zdarzeń `shadow_check` (`_memory_answer` nie wywołane; 350 ewaluacji, 10 wywołań 1/x). Most i
  `shadow_objective` działają (ramię ma `shadow = "all"`, funkcja przekazana), ale na tym problemie nie ma odpowiedzi
  z pamięci, więc strażnik Q3-25 pada, a dwa testy W-H4 przechodzą przy zerze.
- **Dodatkowo:** `elympus.py:230-233` zapisuje `true_answer = _sign(f(x)[k] − f(cand)[k])` (−1 / 0 / 1), a test
  `test_W_H4_shadow_answers_come_from_same_substrate` traktuje `true_answer` jak krotkę celów substratu.
  Interfejs §2 (`{"genotype", "answer_from_memory", "true_answer"}`) tego nie rozstrzyga.
- **Liczenie (wdrożone):** `shadow_objective(g)` = cele z ewaluacji tego runu, gdy `g` był oceniony; inaczej jedno
  zapytanie substratu poza budżetem i historią (`_execute`, `objective_of`). `_memory_answer` woła funkcję dla `x`
  (bieżące rozwiązanie, oceniony) i dla kandydata — przy tym zapytań substratu = zdarzeń [MÓJ WNIOSEK, niesprawdzone
  na atrapie z powodu zera zdarzeń]. `"v006"["shadow_evaluations"]` = liczba zdarzeń `shadow_check`;
  `resources["shadow_substrate_queries"]` = liczba zapytań cieniowych.
- **Pytanie:** (1) **→ T3:** problem z odpowiedziami z pamięci (np. nieseparowalna atrapa albo ramię z grafem);
  (2) `true_answer` = znak (jak kod sesji 1) czy cele — do I1 / T3.
- **Testy czerwone (1):** `test_W_H4_shadow_actually_runs_on_separable_problem`.

### I2-19 — etap `checks` planu v006
- **Źródło:** `run_pipeline.py:820-823` (`NOTES_PLANS` = archiwum v005; `cards: true` sprawdza karty i claimy v005);
  determinizm (`checks`) uruchamia każdą metodę planu, także ramiona grafowe, które czytają plik sił
  `results/v006/base/NAS-HPO-Bench-II__cifar10.json` — dziś go nie ma.
- **Pytanie:** (a) `cards: true` dla v006 wymaga nowej lokalizacji kart / claimów v006 (nowy plik, bo `run_pipeline.py`
  bez zmian) albo `cards: false` w `v006.yaml` do czasu tabeli claimów; (b) pliki sił w `results/v006/base` powstają
  przed etapem `checks` (G6a). Do tego czasu potok v006 zatrzyma się w `checks` (poprawne zachowanie: odmowa przed
  ewaluacją, W-H3).
- **Testy:** brak.

### Sesja 2, runda G4c-2 (2026-11-27)

I2-19 (1) wdrożone w `scripts/run_pipeline_v006.py`: `main` podmienia na czas wywołania także
`run_pipeline.cards_and_claims` → `cards_and_claims_v006` (karty v006 + tabela claimów v006, reguła jak v005
`run_pipeline.py:819-838`). `# OPEN I2-15`, `I2-17` zastąpione odwołaniem do §12.4 I-H5, I-H6.

### I2-20 — które pliki `v006-sources/` są kartami; tabela claimów v006
- **Źródło:** I2-19 (1) („`checks` z `cards: true` sprawdza karty v006, `notes/plans/v006/v006-sources/`”); v005 sprawdzał
  każdy `*.md` katalogu kart i `v005-claims.md` (`run_pipeline.py:819-838`). W `v006-sources/` są też dokumenty robocze:
  `domain-graph-lit-candidates.md` (status „lista robocza”), `domain-graph-lit-report.md` (bez linii `Status:`),
  `domain-graph-lit-protocol.md` („ZATWIERDZONY”, rodzaj męski). `notes/plans/v006/v006-claims.md` nie istnieje.
- **Wdrożone** (`# OPEN I2-20`): sprawdzane 4 karty źródeł własności W (`v006-interfaces.md:10-11`:
  `elympus-domain-graph`, `p3net-gate-quantile`, `nashpobench2plus`, `domain-graph-pairs`), wszystkie dziś
  „ZATWIERDZONA”; tabela `v006-claims.md` **wymagana** (jak v005) → dziś `checks` zgłasza „v006-claims.md missing”.
- **(a)** jak wdrożone; **(b)** wszystkie `*.md` katalogu (wtedy dokumenty robocze muszą mieć status albo wyjść
  z katalogu); **(c)** bez tabeli claimów do jej powstania (G8–G9).
- **Testy:** brak.

### I2-21 — Q3-27 (a) a `test_W_H4_shadow_outside_budget_and_counted`
- **Wdrożone Q3-27 (a)** (`scripts/run_experiment_v006.py` `v006_record`): `"v006"["shadow_evaluations"]` = liczba zapytań
  substratu wykonanych przez pomiar cieniowy; nowe pole `"shadow_checks"` = liczba zdarzeń `shadow_check`.
- **Wyjaśnienie 48 zapytań (574 vs 350 + 176):** pochodzą z cienia — `resources["shadow_substrate_queries"]` = 224
  = 176 + 48, a 350 + 224 = 574 (dokładnie). Jedno sprawdzenie (`elympus.py:229-231`) potrzebuje f(x) i f(kandydat);
  wartość już ocenionego genotypu bierzemy z ewaluacji runu (bez zapytania), więc sprawdzenie kosztuje 0–2 zapytania;
  48 nadwyżkowych = sprawdzenia, w których bieżące `x` nie było ocenione naprawdę (przyjęte z odpowiedzi z pamięci).
  Błędu nie ma, nic nie jest ukryte w liczniku.
- **Konflikt:** `test_W_H4_shadow_outside_budget_and_counted` (`test_v006_harness.py:413`) nadal wymaga
  `shadow_evaluations == len(shadow_check)` (definicja sprzed Q3-27) → 224 ≠ 176. **→ T3:** porównać
  `shadow_checks` z liczbą zdarzeń. `test_W_H4_substrate_queries_fully_accounted` przechodzi.

## G4d (2026-11-28)

### Sesja 1 (moduły `graph`, `arms`, `measures`, `stats`, `measure_base`, `analysis_v006.traces`)

### I1-13 — `prefix_record`: pola spoza listy Q1-49 (b) / Q1-60
- **Karta / wiersz:** §13.8 (Q1-49 (b)) i §13.10 (Q1-60) wymieniają: `"history"[:100]`, `budget` i `evaluations_used`
  (najwyższy poziom i `"v006"`), `mechanism_log`, `final_vig` / `stop_reason` / `diagnostics` = `None`, `prefix_of`.
  Plik runu ma też pola zależne od końca runu spoza tej listy: najwyższy poziom `"diagnostics"` (`duplication_rate`,
  `run_experiment.py` `_diagnostics`), `"resources"`, `"evaluation_metrics"`; w `"v006"` liczniki `"shadow_evaluations"`
  i `"shadow_checks"` (§12.5) dla całego runu b = 350.
- **(a) wdrożone** (`arms.py` `prefix_record`, `# OPEN I1-13`): te pola bez zmian (jak w runie b = 350).
  **(b)** `None` (jak `final_vig`); **(c)** `shadow_checks` przeliczone z przyciętego logu, reszta `None`.
- **Testy:** żaden test sesji 1 tych pól nie sprawdza.

### I1-14 — `test_b`: id kontrastu w strumieniu permutacji
- **Karta / wiersz:** A1 krok 6: strumień `default_rng([20261122, id kontrastu])`; §13.5 / §13.8: sygnatura
  `test_b(runs_by_stratum, *, alpha, two_sided=True, seed)` bez id kontrastu; `CONTRAST_IDS` istnieje (Q1-52 (iii)).
- **(a) wdrożone** (`stats.py` `test_b`, `# OPEN I1-14`): dodatkowy argument nazwany `contrast: str | None = None`;
  podany → `default_rng([seed, CONTRAST_IDS[contrast]])`, `None` → `default_rng([seed])`. **(b)** `contrast`
  obowiązkowy (zmiana sygnatury, testy W-D15 wołają bez niego). **(c)** `seed` rozumiany jako gotowa entropia, a skrypt
  analizy podaje `[20261122, id]`.
- **Testy:** W-D15 `test_b` przechodzą w (a) i (c); w (b) padają.

### I1-15 — `measure_source`: co liczy `"N"`
- **Karta / wiersz:** §13.9 (Q1-57 (b)): wynik `"N": {0: int, 1: int}`; I-D13: „D per para i cel, N, σ”. Karta nie
  definiuje N jako liczby całkowitej (D-G3: N = poziom szumu, liczba z [0, 1] na parę, tylko raportowany, W-G9).
- **(a) wdrożone** (`measure_base.py`, `# OPEN I1-15`): N_k = liczba par z D(e) > 0 przy podanym (c, σ_k) — szum na
  strukturze D (I-D4), wielkość sprawdzana kalibracją. **(b)** N_k = liczba konfiguracji ocenionych w obu replikach
  (podstawa σ). **(c)** N per para (float, D-G3) — wtedy typ z Q1-57 do poprawki.
- **Testy:** `test_W_D13_measure_source_output_keys_and_objective_keys` sprawdza tylko typ `int` — przechodzi w (a)
  i (b).

### I1-16 — `test_W_D15_tost_default_seed_is_tost_seed_v006`: dane testu nie rozróżniają seedów
- **Test:** `test_g4d_stats.py:280` wymaga, by któryś z seedów 1, 2, 3 dał inne `"ci"` niż seed 20261122 na 10
  warstwach `[(0, 10), (10, 0)]`.
- **Rachunek [MÓJ RACHUNEK]:** na tych danych δ\*_k ∈ {−1, 0, 1} z p = ¼, ½, ¼, więc T\* = (B − 10)/10, B ~ Bin(20, ½);
  P(B ≤ 5) = 0,0207, P(B ≤ 6) = 0,0577. Kwantyl 0,05 z 4 000 prób (`np.quantile`, pozycja 199,95) = −0,4, chyba że
  liczba prób z B ≤ 6 < 201: P ≈ 0,019 (rozkład dwumianowy); symetrycznie dla 0,95. Przy poprawnej implementacji
  CI = (−0,4; 0,4) dla seeda z P ≈ 0,96, więc test pada z P ≈ 0,9 niezależnie od kodu.
- **Sprawdzenie implementacji:** te same seedy na danych losowych (10 warstw × 15 par) dają cztery różne CI — strumień
  `default_rng([seed, 3])` działa.
- **Stan:** test zostawiony czerwony (zakaz obchodzenia). **→ T1:** dane z ciągłym rozkładem T\* (np. różne sumy w
  parach) albo porównanie całego wyniku zamiast `"ci"`.

### Sesja 2 (strażniki etapów, plany pilotaży, konfiguracje, S23, fronty źródeł NB201)

### I2-22 — wartość `source_seed` w konfiguracjach źródeł NB201 poza runami selekcji
- **Karta / wiersz:** §11.1: „seed=None → średnia po seedach (is_random=False) — tylko dla runów selekcji; seed ∈
  SOURCE_SEEDS → wynik tego seeda — dla pomiaru D (777) i N (777 vs 888)”; R6-C / I-D23: front budowany z
  `source_seed` „konfiguracji przestrzeni źródłowej runów”. Karta nie ustala seeda dla pilotaży EX2 / EX4 / EX5 ani
  dla runów kanonicznego P3 na źródłach (cele NB201, A8-I), które czytają ten sam front (`indicator_traces`).
- **Wdrożone** (`# OPEN I2-22`): `source_seed: null` (średnia) we wszystkich konfiguracjach źródeł:
  `nb201_source_cifar100_v006.yaml`, `nb201_source_imagenet16_120_v006.yaml` (wejście skryptu frontów),
  `v006_ex1__*` (tu null wynika z §11.1), `v006_ex2__*`, `v006_ex4__*`, `v006_ex5__*`. Pole jest teraz wymagane
  (`run_experiment_v006._nb201_source`; zamyka I2-16 co do pól).
- **(a)** null wszędzie: jeden front na źródło, cele runów zgodne z selekcją. **(b)** 777 dla pilotaży (jak graf D) —
  wtedy front i cele dla pilotaży z innego substratu niż selekcja (dwa fronty na źródło albo niespójny IGD+).
- **Testy:** testy frontów przekazują seed z konfiguracji (777 / 3, atrapa); żaden test nie sprawdza wartości w plikach.

### I2-23 — jak q trafia do runów selekcji (EX1) i pilotaży (EX2, EX4)
- **Karta / wiersz:** A11a: EX1 = 6 q × KG / KG-losowy; EX2 / EX4: KG i KG-losowy „przy q ∈ {10, 30}, bez selekcji”.
  Interfejs (§11.6, §13.2) daje q wyłącznie przez `q_star` / `q_r_star` pliku sił; `arms.selection_config` zwraca
  `"q"`, ale most go nie przyjmuje. Jeden plik sił na (instancję, fold) nie pomieści 6 wartości q.
- **Wdrożone** (`# OPEN I2-23`): `params.q` w pliku metody zastępuje q\* (KG) albo q_r\* (KG-losowy) z pliku sił
  (`methods/v006_adapter.py` `Q_PARAM_OF`); `params.q` dozwolone tylko w EX1, EX2, EX4 (`run_experiment_v006.run_item`)
  i tylko dla KG / KG-losowy. 12 plików `configs/methods/v006q_{kg,kg_random}_q{05..75}.yaml`; nazwy celowo nie
  `v006_*.yaml` (testy `_method_cfg_for` wymagają jednego pliku `v006_*.yaml` na ramię).
- **(a)** jak wdrożone. **(b)** q w konfiguracji przestrzeni (20 × 6 plików przestrzeni dla EX1). **(c)** osobny plik
  sił per q.
- **Testy:** plany (W-D17) przechodzą przy (a); żaden test nie sprawdza `params.q`.

### I2-24 — EX2 przy b = 100 a most „tylko b = 350” (G1-V3)
- **Karta / wiersz:** A11a EX2: b = 100 (W-D17: etap `ex2` z b = 100); most `_arm_and_config` odmawia b ≠ 350
  (G1-V3, §11.4), `arm_config` zapisuje `budget = 350`.
- **Wdrożone** (`# OPEN I2-24`, `run_single_v006`): pozycja z b < 350 buduje ramię przy b = 350, a Runner zatrzymuje
  run przy b = 100 — run = prefiks 100 runu b = 350 (G1-V3). Rekord ma `budget` = 350 w `config()` i 100 w pliku runu.
- **(a)** jak wdrożone. **(b)** ramię budowane z b = 100 (zmiana `arm_config` / mostu — zakres sesji 1).
  **(c)** EX2 jako runy b = 350 przycięte `prefix_record` (sprzeczne z A11a b = 100 i z kosztem).
- **Testy:** brak testu uruchamiającego EX2.

### I2-25 — ścieżka pliku bazy oracle-KG
- **ZAMKNIĘTE 2026-11-30 / 12-01** (§13.23 I-D38, I-D39, Q3-62, Q3-63): osobny plik `oracle__<przestrzeń>__<zbiór>.json`
  w `results/v006/oracle`; wdrożone w R13 (`run_experiment_v006.py`, `v006_adapter.py`), `# OPEN I2-25` zdjęte. Komentarz w nagłówku
  `configs/pipeline/v006-pilots.yaml` (ex5) nadal mówi „OPEN I2-25” (istniejących konfiguracji nie zmieniam).
- **Karta / wiersz:** I-D2, I-H8, Q3-28: oracle-KG wymaga pliku z `"oracle": true` (moduł `p3net.v006.oracle`, R5-B,
  osobna runda); §12.1 definiuje jedną ścieżkę `base_strengths_path(instance)`, wspólną z KG.
- **Wdrożone** (`# OPEN I2-25`): oracle-KG czyta `base_strengths_path(instance)` i wymaga flagi; KG i reszta odmawiają
  pliku z flagą. Skutek: na jednej instancji nie mogą równocześnie biec KG i oracle-KG (EX5, runy główne), bo dzielą
  plik — do rozstrzygnięcia w rundzie modułu oracle (np. `<przestrzeń>__<zbiór>__oracle.json`).
- **Testy:** W-D2 przechodzą przy obu interpretacjach (testy kładą plik pod `base_strengths_path`).

### I2-26 — lista metod planu N-5 (`v006-nhb2plus-baselines.yaml`)
- **Karta / wiersz:** plan N-5: „te same ramiona, budżety (GP b = 50/100, Vizier osobno), seedy 62–91 … ~3 000+
  runów”; A8-II: baseline'y N-5 i Q-3 na II-Plus.
- **Wdrożone** (`# OPEN I2-26` w nagłówku pliku): etapy v005 `main` (18 metod × 4 budżety), `gp` (2 × {50, 100}),
  `elympus` (`v005_p3_elympus`) → 2 400 runów [MÓJ RACHUNEK]; bez toru mf (nakładka II-Plus ma jedną wierność, W-H5),
  bez Vizier (osobny plan), bez Q-3 (brak konfiguracji ramienia z bramką). Plan musi być zacommitowany przed N-4
  (S14) — więc lista jest do zatwierdzenia przed commitem.
- **(a)** jak wdrożone. **(b)** + tor mf (≈ 3 000, liczba z planu) — wymaga wierności II-Plus w harnessie. **(c)** + Q-3.
- **Testy:** W-D17 (`test_W_D17_nhb2plus_baselines_plan`) przechodzi przy (a)–(c).

### I2-27 — wycinek G1-15 w strażniku A4 (`stages.check_base_measurement`)
- **Karta / wiersz:** A4 / I-D10: przed G6a tylko NB201 cifar100 i ImageNet16-120; odmowa JAHS / FCNet przed hashem
  G6a; Q3-31: domyślna odmowa nieznanej, instancja docelowa zawsze. Baza NHB / II-Plus = `G1-15/cifar100` (D-G10) —
  karta nie mówi, kiedy wolno ją mierzyć.
- **Wdrożone** (`# OPEN I2-27`, `MEASURE_AFTER_G6A`): G1-15/cifar100 jak JAHS / FCNet (tylko po hashu G6a). Zawsze
  odmowa: NB201 cifar10-valid, NB201 cifar10, NHB, II-Plus i każda nazwa spoza listy.
- **(a)** jak wdrożone. **(b)** G1-15 przed G6a (źródło, nie cel). **(c)** G1-15 zawsze odmowa w tym strażniku.
- **Testy:** W-D10 nie sprawdzają G1-15.

### Sesja 2, runda 2 (po §13.13)

### I2-28 — `"v006"["q"]` w runach bez `params.q`
- **Karta / wiersz:** §13.13 I2-23 (a): „wartość zapisana w rekordzie runu (`"v006"["q"]`)”. Karta nie mówi, co jest
  w polu, gdy run nie ma `params.q` (runy główne, V0 w EX2 / EX4, EX5, EX6, run odniesienia Q3-46).
- **Wdrożone** (`# OPEN I2-28`, `run_experiment_v006.v006_record`): klucz `"q"` tylko przy `params.q`; bez niego
  klucza nie ma (q\* / q_r\* runu głównego są w polach konfiguracji ramienia z `arm_config`).
- **(a)** jak wdrożone. **(b)** `"q": null` zawsze, gdy brak `params.q`. **(c)** `"q"` = q użyte przez ramię w każdym
  runie (także q\* z pliku sił).
- **Testy:** `test_v006_g4d_r17.py` sprawdza tylko runy z `params.q`; przechodzą przy (a)–(c).

### Sesja 1, runda 3 (po §13.16, §13.17; 2026-11-29)

### I1-17 — kodowanie genotypów w `is_valid` v005 podczas runów (R8-E, §13.17 „Runy”)
- **Karta / wiersz:** R8-E / §13.17: „I1 sprawdza, w jakim kodowaniu genotypy trafiają do `is_valid` v005 w runach
  NB201 i II-Plus, i zgłasza wynik”. Wynik sprawdzenia poniżej; pytanie: czy stan runów wymaga zmiany.
- **Fakty [SPR, kod]:**
  - `is_valid` v005 czyta **indeksy**: `space.domains[i].values[g.values[i]] != 'none'` (`lib/src/p3net/v005/common.py:40`).
  - Metody v006 trzymają **indeksy**: start z `random_genotype` (indeksy, `common.py:59-66`); FIHC i leniwa dominacja
    budują kandydatów z `range(self.domains[i])` (`v006/elympus.py:245-247`, `:290-293`); `valid` przekazany do
    eLyMPuS (`elympus.py:157`) i `is_valid` w bramce (`gate.py:159`) dostają te same genotypy indeksowe.
  - Adapter: harness trzyma **wartości**, metoda indeksy; `_Codec.to_values` przy `propose`, `to_indices` przy
    `update` (`experiments/methods/v005_adapter.py:62-70`, `:123-133`), ten sam kodek w `v006_adapter.py:43`, `:152`
    (także `shadow_objective`). II-Plus: substrat dostaje wartości, adapter II-Plus przechodzi na indeksy
    `nhb2plus.DOMAINS` (§12.4 I-H5, `test_v006_harness.py:147-151`).
  - Wniosek [MÓJ WNIOSEK z kodu]: w runach kodowanie jest spójne (indeksy w metodzie i w `is_valid`, wartości
    w harnessie i substracie). Błąd R8-E dotyczył tylko pomiaru bazy (wartości z `context_lists` czytane przez
    `is_valid` jako indeksy); naprawiony w `graph.cell_valid` / `_with` (§13.17). Pliki sił są kluczowane parami
    indeksów zmiennych, nie wartościami, więc przejście pomiar → run nie zależy od kodowania wartości.
- **Sprawdzenie [SPR, uruchomienie atrapy, 2026-11-29]:** skrypt w scratchpadzie (`check_encoding_runs.py`, poza
  repozytorium): `run_experiment_v006.run_single_v006`, prawdziwe konfiguracje przestrzeni `*_v006.yaml`, atrapa
  substratu `FakeSubstrate` z `test_v006_harness.py`, plik sił atrapy `STRENGTHS`, b = 350, seed 122 (deweloperski
  zbiór testów harnessu; bez danych benchmarków). Każde zapytanie do substratu sprawdzane regułą komórki na wartościach.

  | Instancja | Ramię | Wynik | Zapytania (unikalne) | Komórki bez ścieżki zapytane |
  |---|---|---|---|---|
  | NB201/cifar10-valid | V0 | przechodzi | 574 (432) | 0 |
  | NB201/cifar10-valid | KG | przechodzi | 580 (453) | 0 |
  | NB201/cifar10-valid | KG-random | przechodzi | 399 (372) | 0 |
  | NAS-HPO-Bench-II-Plus/cifar10 | V0 | przechodzi | 350 (350) | 0 |
  | NAS-HPO-Bench-II-Plus/cifar10 | KG | przechodzi | 350 (350) | 0 |
  | NAS-HPO-Bench-II-Plus/cifar10 | KG-random | przechodzi | 350 (350) | 0 |

  Zapytania > 350 na NB201: prawdopodobnie ewaluacje cieni (shadow) — NIESPRAWDZONE w `mechanism_log`.
- **Wdrożone:** nic w kodzie runów (zakaz zmian v005; §13.17 każe zgłosić, nie obchodzić).
- **(a)** bez zmian: runy na indeksach, pomiar bazy na wartościach; granica = kodek adaptera. **(b)** jedno kodowanie
  w całym v006 (runy przez `graph.cell_valid` na wartościach, metoda na wartościach) — zmiana `elympus` / `gate` /
  adaptera i ponowne testy runów. **(c)** (a) + test poziomu 1: run na prawdziwej przestrzeni NB201 nie zapytuje komórki
  bez ścieżki (jak sprawdzenie wyżej).
- **Testy:** `test_v006_harness.py` ma run V0 na NB201 z atrapą (przechodzi); żaden test nie sprawdza, że do substratu
  nie trafia komórka bez ścieżki.

### Runda R9, sesja 2, runda 1 (I-D26, część potoku I-D27)

### I2-29 — test r17 `test_I2_22_nb201_source_configs_enumerated` sprzeczny z §13.19 (pliki `v006_tgt__*`)
- **ZAMKNIĘTE 2026-11-30** (§13.21; `g4/v006-g4-answers.md` runda 35): 12 plików (10 + dwa `v006_tgt__*`); luka karty, test r17 uzupełnił autor testów 3.
- **Karta / wiersz:** §13.19 I-D27: nowe przestrzenie `v006_tgt__NB201-cifar100`, `v006_tgt__NB201-ImageNet16-120`
  (kopie `nb201_source_*_v006.yaml` z `item: TGT`); W-D24 (`test_W_D24_tgt_spaces_copy_source_config_with_item_tgt`)
  ich wymaga. Test r17 (`test_v006_g4d_r17.py:73-80`) wymaga dokładnie 10 konfiguracji źródeł NB201 (bez `tgt`)
  i żadnej innej konfiguracji z instancją źródła NB201.
- **Wdrożone:** pliki `v006_tgt__*` dodane wg §13.19; test r17 zostaje czerwony (nie obchodzę go).
- **Propozycja:** autor testów 3 dopisuje `tgt` do listy w `_nb201_source_cfg_files` (12 plików); `source_seed: null`
  w plikach TGT już jest (R7-A).

### I2-30 — strażnik pojedynczego runu TGT w `run_item`
- **ZAMKNIĘTE 2026-11-30** (§13.21; `g4/v006-g4-answers.md` runda 35): (a); `# OPEN I2-30` zdjęte z `run_experiment_v006.py`. Odmowy mają testy.
- **Karta / wiersz:** §13.19 I-D27 definiuje strażnik manifestu (`check_targets_manifest`); o runie z `item: TGT`
  karta nie mówi, a `run_item` (Q3-29, Q3-31) odmawia każdej pozycji spoza A11a — bez zmiany runy TGT nie ruszą.
- **Wdrożone** (~~`# OPEN I2-30`~~, `run_experiment_v006.run_item`): `item: TGT` przyjęte, gdy metoda =
  `v005_p3_canonical`, instancja ∈ źródła NB201, seed ∈ 182–211, b = 350, bez `fold`; inaczej `ValueError`.
- **(a)** jak wdrożone. **(b)** TGT bez sprawdzeń w `run_item` (tylko manifest). **(c)** inna reguła.
- **Testy:** `tgt_world` (W-D24) wymaga, żeby run TGT przechodził; odmów nie sprawdza żaden test.

### I2-31 — które pliki `*.json` w run roocie są runami celów
- **ZAMKNIĘTE 2026-11-30** (§13.21; `g4/v006-g4-answers.md` runda 35): (a), `quarantine/` bezpośrednio pod run rootem pominięte; `# OPEN I2-31` zdjęte z `v006_nb201_targets.py`.
- **Karta / wiersz:** §13.19 I-D27: „brakujący run albo duplikat (przestrzeń, seed) → `ValueError`”. Potok pisze runy do
  `<run root>/raw/`, a podmienione przenosi do `<run root>/quarantine/` (`run_pipeline.py:496, 542`); test duplikatu
  kładzie kopię w podkatalogu przestrzeni.
- **Wdrożone** (~~`# OPEN I2-31`~~, `v006_nb201_targets._run_files`): wszystkie `*.json` pod run rootem z `search_space`
  ∈ `v006_tgt__*`, z pominięciem katalogu `quarantine/`; plik TGT z inną metodą / b albo seedem spoza 182–211 →
  `ValueError`; pozostałe pliki JSON (manifest, checks) ignorowane.
- **(a)** jak wdrożone. **(b)** tylko `raw/`. **(c)** `quarantine/` też (kopie → duplikat).

### I2-32 — `test_W_D24_targets_file_fields`: oba fronty atrapy identyczne
- **ZAMKNIĘTE 2026-11-30** (§13.21; `g4/v006-g4-answers.md` runda 35): błąd testu (poprawiony przez autora testów 3); `front_sha256` = mapa `{instancja: sha256}`, kod bez zmian.
- **Karta / wiersz:** W-D24 / I-D27: `"front_sha256"` obu frontów. Test buduje oba fronty tą samą `FrontAtrapa`
  (`fake_objectives`, niezależnie od zbioru), więc oba `sha256` są równe i `len(want) == 2` (`test_v006_r9.py:684`)
  nie może przejść przy żadnej implementacji [SPR: wynik `got == want`, `len(want) == 1`].
- **Wdrożone:** `"front_sha256": {instancja: sha256}` dla obu źródeł; test zostaje czerwony.
- **Propozycja:** autor testów 3 różnicuje atrapę frontu per zbiór albo sprawdza klucze mapy zamiast liczby wartości.

### I2-33 — szczegóły wybrane bez karty (do zatwierdzenia albo zmiany)
- **ZAMKNIĘTE 2026-11-30** (§13.21; `g4/v006-g4-answers.md` runda 35): pkt 1, 2, 3, 5 przyjęte; pkt 4 zmieniony: `build_nb201_targets` odmawia (`ValueError`) przy `-dirty` przed odczytem
  frontów i runów — wdrożone.
1. Plik `measure__NB201__<dataset>.json`: D i N jako `{"0": [[i, j, v], …], "1": …}` (forma list
   `save_base_strengths`), oraz `instance`, `n_kal`, `sigma`, `c`, `manifest`, `source_commit`.
2. Przestrzeń kalibracji i pomiaru z `nb201_source_cifar100_v006.yaml` dla obu źródeł (ta sama przestrzeń
   genotypów; jedna lista kontekstów, R9-H).
3. Kolejność strażników sterownika: klucze `substrates` → `-dirty` → (measure) plik kalibracji →
   `check_base_measurement` → budowa substratów; prawdziwe substraty powstają dopiero po wszystkich strażnikach.
4. ~~Skrypt celów zapisuje `source_commit` bez odmowy przy `-dirty` (karta nie każe odmawiać).~~ → odmowa (§13.21).
5. Plan `v006-nb201-targets.yaml`: `workers: 6` (jak pilotaże), bez etapu `checks`.

### I2-34 — `test_W_H9_no_tracked_file_in_experiments_modified` czerwony po commicie `f39a5b191`
- **ZAMKNIĘTE 2026-11-30** (§13.21; `g4/v006-g4-answers.md` runda 35): decyzja autora R9-I: porównanie z `f6925d70b`; pliki nowsze nie podlegają. Kod bez zmian.
- **Karta / wiersz:** W-H9 (decyzja I2-14: „wyłącznie nowe pliki”) — `git diff` plików śledzonych w
  `implementation/experiments/` ma być pusty. Commit `f39a5b191` objął `scripts/run_experiment_v006.py`, więc każda
  zmiana tego pliku (tu: strażnik TGT, I2-30) czyni W-H9 czerwonym; przed commitem plik był nieśledzony i test
  przechodził.
- **Stan:** test zostawiony czerwony (jedyny plik w diffie: `run_experiment_v006.py`, +16/−1).
- **(a)** W-H9 dotyczy plików v005 (zawęzić test do plików śledzonych sprzed v006, np. AST `c674c91e`) — decyzja
  autora testów. **(b)** autor commituje zmianę
  przed testem (W-H9 zielony do następnej zmiany).

### Sesja 1, runda R11 (po §13.22; 2026-11-30)

### I1-18 — mapa kontekstów z pustą listą dla pary
- **Karta / wiersz:** I-D31, I-D33, Q1-71: odmowa dotyczy brakującej albo obcej pary; karta nie mówi o parze z pustą listą
  kontekstów.
- **(a) wdrożone** (`graph.py` `contexts_by_pair`, `# OPEN I1-18`): pusta lista przyjęta; para nie ma przypadków, więc D = N = 0
  i nie wnosi nic do c. Wszystkie pary puste → `ValueError` z `sigma_estimate` (brak konfiguracji), `calibrate_c_quantile` → 0.0.
- **(b)** pusta lista dla którejkolwiek pary → `ValueError` przed zapytaniem.
- **Testy:** nie rozróżniają (a) i (b); `pair_contexts` nigdy nie daje pustej listy.
- **ZAMKNIĘTE 2026-11-30** (decyzja autora, koniec §13.22): (b); wdrożone w R13 (`graph.py` `contexts_by_pair`),
  `# OPEN I1-18` zdjęte.

### Sesja 2, runda R11 (po §13.22; 2026-11-30)

### I2-35 — pole `n_kal` w `measure__NB201__<dataset>.json`
- **Karta / wiersz:** I-D35 („pliki `measure__NB201__<dataset>.json` jak w I-D26; plik zyskuje `"c_quantile"`”) wobec formatu
  przyjętego w §13.21 (I2-33 pkt 1), który ma pole `n_kal`. §13.22 nie mówi, czy pole znika; n_kal już nie istnieje (R11-B, R11-E).
- **(a) wdrożone** (`v006_measure_nb201_base.py` `measure_nb201`, `# OPEN I2-35`): pola `n_kal` nie ma; pozostałe pola jak w I2-33.
- **(b)** `"n_kal": null`.
- **Testy:** nie rozróżniają (a) i (b).
- **ZAMKNIĘTE 2026-12-01** (§13.24 „Doprecyzowania R13”, R12-E): (a), pola nie ma; `# OPEN I2-35` zdjęte.

### Sesja 1, runda R13 (po §13.23; 2026-12-01)

### I1-19 — oracle na II-Plus: 28 par wobec rdzenia mierzącego wszystkie pary
- **Karta / wiersz:** A7 („oracle KG na 28 parach”; W: „zbiór par oracle = zbiór par KG na II-Plus”) i R12-C („II-Plus 28 par, 64
  konteksty”) wobec I-D33 / I-D34 / I-D37: `_measure_core` mierzy wszystkie pary `space`, a mapa bez pary → `ValueError`.
  `measure_oracle` nie ma parametru par.
- **(a) wdrożone** (`oracle.py` `measure_oracle`, `# OPEN I1-19`): sygnatura i rdzeń jak w I-D37, bez listy par. Na pełnej przestrzeni
  II-Plus plik miałby siły wszystkich par; przy budowie grafu `arms._eligible` zostawia 28 wspólnych, więc graf i P⁺ są liczone
  z 28, ale pomiar kosztuje więcej zapytań niż 28 par, a σ i c obejmują też przypadki pozostałych par.
- **(b)** wywołujący podaje podprzestrzeń 8 zmiennych wspólnych i opakowuje `query` (pozostałe zmienne ustalone na wartościach,
  których karta nie podaje). **(c)** nowy parametr par w `_measure_core` / `measure_oracle`.
- **Testy:** nie rozróżniają (a), (b), (c) (atrapa z 3 zmiennymi). Do rozstrzygnięcia przed sterownikiem oracle II-Plus (po G6b);
  EX5 (źródła NB201) nie zależy.

### Sesja 2, runda R13 (po §13.23–13.24; 2026-12-01)

### I2-36 — zdarzenia bramki w rekordzie runu
- **ZAMKNIĘTE 2026-12-01** (decyzja autora, koniec §13.24; R12-F): (b); wdrożone w R13-3 (`GateEvents`), `# OPEN I2-36` zdjęte.
- **Karta / wiersz:** §8 (Z-4): „Każda miara z kart musi być w rekordzie runu od pierwszego runu: … zdarzenia bramki (§4)” wobec
  I-D44 (§13.24): rekord ma `stop_reason`, liczbę ewaluacji i przeuczeń surogatu. Zdarzenie `cluster_step` z §4 zawiera
  `reference_log_preds` (para liczb dla każdej pozycji H_t, do 350) przy każdym kroku bramki; rozmiar pełnego logu NIESPRAWDZONY.
- **(a) wdrożone** (`methods/v006_gate_adapter.py` `gate_record`, `# OPEN I2-36`): pola I-D44 oraz pola rekordu v005 (`class`,
  `config`, `diagnostics`, `events` = liczniki zdarzeń jak w v005), `seed` (I2-01 (a)), `budget`. Zdarzeń per krok nie ma, więc
  z rekordu nie da się odczytać liczby kandydatów przepuszczonych i odrzuconych przez bramkę ani przebiegu α.
- **(b)** dodatkowo liczniki `gate_passed` / odrzuconych / `real_evaluation` i α per iteracja. **(c)** zdarzenia §4 bez
  `reference_log_preds`. **(d)** pełne zdarzenia §4.
- **Testy:** nie rozróżniają (a)–(d). Do rozstrzygnięcia przed pierwszym runem bramki (Q3COST).

### I2-37 — `test_W_D36_run_item_refused[instance_*]` czerwony z powodu budowy testu
- **ZAMKNIĘTE 2026-12-01:** test poprawiony przez autora testów 3 (R13-3).
- **Miejsce:** `test_v006_r13.py:678` — `_q3c_cfg(**{"instance": …})`; pierwszy parametr `_q3c_cfg` nazywa się `instance` (wiersz 642),
  więc nadpisanie trafia w wybór pliku (`_q3cost_files()[instance]`) i daje `KeyError` w teście, przed wywołaniem kodu.
  Przypadki `instance_target`, `instance_jahs`, `instance_iiplus` × (`run_item`, `run_single_v006`) = 6.
- **Stan:** testy zostawione czerwone; zielone byłyby tylko z konfiguracjami `q3cost__*` dla tych instancji (sprzeczne z I-D43).
- **Kod sprawdzony doraźnie:** te same trzy instancje wpisane w konfigurację `q3cost__NB201-cifar100` → `ValueError` z `run_item`
  i z `run_single_v006`, bez zapytań.
- **Propozycja:** autor testów 3 zmienia nazwę parametru albo podaje `instance` przez osobny słownik.

### Sesja 2, runda R13, implementacja 2 (po I2-36 (b); 2026-12-01)

### I2-38 — krok bramki, którego ewaluacja wyczerpała budżet
- **Karta / wiersz:** I2-36 (b): liczniki kroków bramki ze zdarzeń `cluster_step`. `gate.py` emituje `cluster_step` dopiero po
  wznowieniu kroku z wynikiem ewaluacji, a pętla harnessu (`Runner.run`) po wyczerpaniu budżetu metody już nie pyta.
- **(a) wdrożone** (`methods/v006_gate_adapter.py` `update`, `# OPEN I2-38`): kroku, którego ewaluacja była ostatnią w budżecie, nie ma
  w licznikach: `gate_passed` i `gate_real_evaluations` są wtedy o 1 mniejsze (najwyżej o 1 na run zakończony budżetem). Iterację
  przerwaną budżetem zamyka adapter przez `_end_iteration` i `_stop("budget")` metody, więc `alpha_trace` ją zawiera.
- **(b)** wznowić metodę przez `propose` po wyczerpaniu budżetu: krok zostałby policzony, ale metoda mogłaby liczyć dalej bez
  ewaluacji (kolejne kroki bramki i przeuczenia po końcu runu, w skrajności `exploration_collapse` przy pełnym budżecie).
- **Testy:** liczniki porównywane ze zdarzeniami, więc (a) przechodzi.

### I2-39 — 5 testów W-D37 (I2-36 (b)) czerwonych przez strażniki atrapy
- **Testy:** `test_W_D37_gate_fields_in_full_and_short_record[*-collapsed]` (3) i `test_W_D37_gate_counts_on_known_gate[full]`, `[collapsed]`
  (2); zostawione czerwone. Padają strażniki „test byłby próżny” przed sprawdzeniem pól rekordu.
- **Przyczyna 1 (3 testy):** run skrócony po 20 ewaluacjach kończy się w pierwszym FIHC, a `gate.py` nie emituje przed jego końcem
  żadnego zdarzenia (`fihc_end` jest pierwsze); lista zdarzeń jest pusta na wszystkich trzech przestrzeniach.
- **Przyczyna 2 (2 testy):** atrapa nie daje kandydatów nieparzystych; seed 62: run pełny (b = 250) 30 kroków z bramką z 48, wszystkie 30
  parzyste; skrócony (150) 7 z 12, wszystkie 7 parzyste i 0 prawdziwych ewaluacji. Pozostałe asercje z tych testów (`_check_gate_fields`)
  przechodzą na obu runach (sprawdzone doraźnie).
- **Propozycja:** autor testów 3 podnosi `COLLAPSE_AT` ponad długość pierwszego FIHC i dobiera atrapę z obiema decyzjami.

### Sesja 1, runda R14 (po §13.25 i odpowiedziach Q1-81–Q1-86; 2026-12-01)

### I1-20 — `a10_interval`: pola `theta`, `L`, `U`, `n_clipped` przy `undetermined`
- **Karta / wiersz:** I-D45 podaje klucze wyjścia, Q1-86 rozstrzyga tylko `valid_share` (wypełniane, gdy policzone; inaczej `None`).
  Wartości `theta`, `L`, `U` przy `undetermined` i `n_clipped`, gdy nie liczono obcięcia, nie są ustalone.
- **(a) wdrożone** (`pilot_stats.py` `a10_interval`, `# OPEN I1-20`): `theta = L = U = None` przy każdym `undetermined` (aneks 3, X3.2:
  „θ nie jest określone”); `n_clipped` = liczba, gdy krok 7 był liczony (`ok` i `undetermined` z kroku 8), inaczej `None` (kroki 1, 2, 4, 6),
  analogicznie do `valid_share`.
- **(b)** `theta` = θ̂ z kroku 3 także przy `undetermined` z kroków 6 i 8 (np. 0 dla „ρ = +1 i ρ = −1”), `L`, `U` = `None`; **(c)** `n_clipped = 0`
  zamiast `None`.
- **Testy:** nie rozróżniają (strefa wynika ze statusu; `n_clipped` sprawdzany tylko przy `ok`). Dotyczy treści zamkniętego logu EX2 (I-D48).

### I1-21 — `f2_agreement`: Jaccard przy obu zbiorach pustych
- **Karta / wiersz:** I-D52 (Jaccard = |A ∩ B| / |A ∪ B|) nie określa przypadku A = B = ∅ (q dowolne, P⁺ puste w obu źródłach); pytanie
  Q1-84 (iii) o ten przypadek zostało bez odpowiedzi.
- **(a) wdrożone** (`pilot_stats.py` `f2_agreement`, `# OPEN I1-21`): 1,0, jak I-L4 (`filter_validation`: Jaccard(∅, ∅) = 1,0).
- **(b)** „undefined”, jak Kuncheva przy k = 0.
- **Testy:** nie sprawdzają Jaccarda w przypadku k = 0 (`test_W_D43_kuncheva_undefined_at_k_zero_or_n` sprawdza rozmiary i Kunchevę).

### Sesja 2, runda R14 (po §13.25 i odpowiedziach Q3-69–Q3-74; 2026-12-01)

### I2-40 — losowanie indeksów bootstrapu A10
- **ZAMKNIĘTE 2026-12-01 (decyzja autora, R13-L):** (a).
- **Karta / wiersz:** I-D47 i R13-A ustalają strumień `default_rng([20261122, 730, id])`, losowanie w obrębie źródła i kolejność źródeł, ale nie
  wywołanie numpy; od niego zależą wartości L, U w logu, a przez nie strefy P / N / W.
- **(a) wdrożone** (`analysis_v006/ex2_report.py` `boot_indices`, `# OPEN I2-40`): jeden generator na (kontrast, q); dla każdego źródła po kolei
  `rng.integers(0, n_S, size=(4000, n_S))`.
- **(b)** `rng.choice` albo losowanie wiersz po wierszu na przemian między źródłami (inne indeksy).
- **Testy:** nie rozróżniają (strefy w atrapach nie zależą od indeksów).

### I2-41 — h w logu EX2: dla których kontrastów
- **ZAMKNIĘTE 2026-12-01 (decyzja autora, R13-L):** (a) + awarie na trójkę (kontrast, źródło, q) w logu, jak aneks 2 §8.
- **Karta / wiersz:** I-D48: „per kontrast, źródło i q: ρ̂, s, h, liczba par”; aneks 2 §8 Y8.1: „dla KG–V0 także h”. Y8.1 ma też „liczbę awarii”
  na trójkę, której I-D48 nie wymienia.
- **(a) wdrożone** (`ex2_report.py`, `# OPEN I2-41`): h tylko dla KG-V0; historia wg aneksu 1 (uporządkowana lista genotypów do b = 100, SHA-256
  kanonicznego JSON-u); bez liczby awarii na trójkę (awarie tylko łącznie).
- **(b)** h dla obu kontrastów; **(c)** także liczba awarii na trójkę.
- **Testy:** nie rozróżniają.

### I2-42 — nieczytelny plik w `quarantine/`
- **ZAMKNIĘTE 2026-12-01 (decyzja autora, R13-L):** (a).
- **Karta / wiersz:** Q3-71: `failures` = pliki runów pozycji w `quarantine/`. Potok przenosi tam pliki niepoprawne, także nieczytelne
  (`run_pipeline.py` `validate_run_file`: „unreadable”), czyli bez pola `search_space`.
- **(a) wdrożone** (`ex2_report.py` `count_quarantine`, `# OPEN I2-42`): plik czytelny przypisany po `search_space`; plik bez tego pola lub
  nieczytelny po nazwie (`__<przestrzeń>__`).
- **(b)** nieczytelnych nie liczyć (zaniża awarie); **(c)** `ValueError`.
- **Testy:** nie sprawdzają plików nieczytelnych.

### I2-43 — run krótszy niż b
- **ZAMKNIĘTE 2026-12-01 (decyzja autora, R13-L):** (a) + liczba takich runów w zamkniętym logu.
- **Karta / wiersz:** I-D48 / I-D51 podają b = 100 / 350; nie mówią, co z runem o `evaluations_used` < b, który potok uznaje za poprawny
  (`validate_run_file`: 0 < `evaluations_used` ≤ b).
- **(a) wdrożone** (`ex2_report.py` `_identify`, `# OPEN I2-43`): run wchodzi; cel nieosiągnięty = h + 1; w raporcie bez osobnej liczby.
- **(b)** `ValueError` (raport nie powstaje).
- **Testy:** nie rozróżniają.

### I2-44 — `manifest.json` w run roocie EX4: dwa różne manifesty w tej samej ścieżce
- **ZAMKNIĘTE 2026-12-01 (decyzja autora, R13-L):** (b): `manifest_a11.json`, sprawdzany przed startem runów.
- **Karta / wiersz:** Q3-73: `b_class` z `run_root/manifest.json` przez `check_manifest` (pola A11: `item`, `arms`, `instances`, `seeds`, `b`,
  `stage`, `code_hash`, `b_class`, `b_class_recorded_at`, `created_at`). Potok zapisuje w tej samej ścieżce własny manifest
  (`run_pipeline.py` `build_manifest`: `plan`, `plan_hash`, `git`, `config_hashes`, `python`, `created_at`), więc na prawdziwym run roocie
  `check_manifest` odmówi („manifest item None …”) i raport EX4 nie powstanie [MÓJ WNIOSEK z kodu; nieuruchamiane].
- **(a) wdrożone** (`ex4_report.py` `_read_manifest`, `# OPEN I2-44`): dosłownie Q3-73, czyli `run_root/manifest.json`.
- **(b)** manifest A11 w osobnym pliku (np. `<run_root>/manifest_a11.json`) i argument albo stała ścieżka; **(c)** potok dopisuje pola A11 do
  swojego manifestu.
- **Testy:** wymagają (a).

### I2-45 — `build_v005_targets`: prawdziwy `raw/` z innymi metodami v005
- **ZAMKNIĘTE 2026-12-01 (decyzja autora, R13-L):** (b): odmowa tylko obcych plików kanonicznego P3, inne metody nieotwierane.
- **Karta / wiersz:** Q3-74: plik `raw/v005_*.json` spoza zamkniętej listy → `ValueError`. Plan `configs/pipeline/v005.yaml` ma też inne metody o nazwach
  `v005_*` (`v005_p3net`, `v005_nsga3`, …), więc run root `c674c91e` z pełnym planem zostanie odrzucony w całości (zawartości
  katalogu nie sprawdzałem: NIESPRAWDZONE).
- **(a) wdrożone** (`scripts/v006_targets_v005.py`, `# OPEN I2-45`): dosłownie Q3-74; `records_root` musi zawierać dokładnie 1 080 plików
  (kopia samej listy do osobnego katalogu).
- **(b)** odmowa tylko plików `v005_p3_canonical__*` spoza listy, pozostałe metody pomijane bez otwierania.
- **Testy:** `test_W_D44_record_outside_list_refused_unread[other_method]` wymaga (a).
