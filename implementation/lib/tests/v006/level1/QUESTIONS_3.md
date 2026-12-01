# Pytania autora testów — sesja 3 (G4b: W-B1–W-B7, W-C1–W-C8)

Źródło zakresu: `notes/plans/v006/g3/v006-interfaces.md` §11 (wersja 2, 2026-11-26). Każde pytanie: miejsce, dwie
interpretacje, wybrana w testach (najbliższa interfejsowi), testy z `@pytest.mark.needs_clarification("Q3-xx")`.
Autor testów: sesja 3, 2026-11-26.

---

## Q3-01 — punkt wstrzyknięcia atrapy API `nats_bench` (W-B1–W-B4, W-B6, W-B7)

**Miejsce:** §11.1 `NB201SourceSubstrate.__init__(dataset, *, seed=None, data_dir=DEFAULT_DATA_DIR, energy_table=None)`
— brak parametru, przez który test poda atrapę API; W-B7 wymaga „atrapy API rejestrującej wywołania”.

- (a) Adapter tworzy API przez `nats_bench.create(...)` (publiczna fabryka pakietu); test podmienia
  `nats_bench.create` (oraz `create` / `nats_bench` w przestrzeni nazw modułu, jeśli są).
- (b) Nowy parametr, np. `NB201SourceSubstrate(..., api=None)` albo `api_factory: Callable[[], Any] | None = None`.

**W testach:** (a). Atrapa obsługuje `query_index_by_arch`, `arch`, `get_more_info(index, dataset, iepoch, hp,
is_random)`, `query_meta_info_by_index(...).get_metrics(dataset, setname, iepoch, is_random)`, `get_dataset_seeds`,
`get_compute_costs`, `get_cost_info`; każda inna metoda jest rejestrowana i rzuca `AttributeError`.
**Propozycja sygnatury:** `NB201SourceSubstrate(dataset, *, seed=None, data_dir=DEFAULT_DATA_DIR, energy_table=None, api=None)`
(`api=None` → `nats_bench.create(data_dir, "tss", fast_mode=True, verbose=False)`).

## Q3-02 — typ `energy_table` i czytnik tablicy (W-B1–W-B4, W-B6, W-B7)

**Miejsce:** §11.1 `energy_table=None` — typ nieokreślony; v005 `NASBench201Substrate.energy_table: str | Path | None`.

- (a) Ścieżka (jak v005), czytana przez v005 `NB201Energy(path)` (`.energy(g)`, `.metadata()`).
- (b) Obiekt tablicy (np. instancja `NB201Energy`) albo własny czytnik JSON w v006.

**W testach:** (a); test podmienia `p3net.v005.benchmarks.NB201Energy` (i `NB201Energy` w module v006, jeśli
zaimportowane) atrapą rejestrowaną po ścieżce. Test `energy_table=None` rejestruje w atrapie ścieżkę
`energy_table_path(dataset)` bez tworzenia pliku — implementacja sprawdzająca istnienie pliku przed czytnikiem
padnie na tym teście z powodu atrapy, nie własności.

## Q3-03 — czy W-B1 obejmuje `energy_table_path` i `build_source_energy_table`

**Miejsce:** W-B1 „Tylko `cifar100`, `ImageNet16-120`; `cifar10` i `cifar10-valid` → `ValueError` przed jakimkolwiek
odczytem danych” — w tabeli przy adapterze; komentarz przy `SOURCE_DATASETS` dotyczy całego modułu.

- (a) Dotyczy wszystkich funkcji modułu (tablica energii CIFAR-10 = f2 instancji docelowej).
- (b) Tylko `NB201SourceSubstrate`.

**W testach:** (a) — `test_W_B1_energy_functions_refuse_excluded_datasets`.

## Q3-04 — `build_source_energy_table` zapisuje do `results/` (W-B5)

**Miejsce:** §11.1 „`out = energy_table_path(dataset)`” — brak parametru ścieżki wyjścia; test nie może pisać do
`results/benchmark_tables/` (zakaz modyfikacji plików poza testami).

- (a) Test podmienia `energy_table_path` w module na ścieżkę tymczasową (działa tylko, gdy funkcja woła
  `energy_table_path` z przestrzeni nazw modułu w chwili wywołania).
- (b) Nowy parametr wyjścia.

**W testach:** (a). **Propozycja sygnatury:**
`build_source_energy_table(dataset: str, pickle_path=HWNASBENCH_FILE, *, out_path: Path | None = None, nats_index=None) -> dict`
(`out_path=None` → `energy_table_path(dataset)`).

## Q3-05 — licznik niezgodności indeksów z NATS (W-B5)

**Miejsce:** W-B5 „0 niezgodności indeksów z NATS”; v005 `build_energy_table_hwnasbench(..., nats_index=None)`
liczy niezgodności tylko przy podanym `nats_index`, a §11.1 `build_source_energy_table` nie ma tego parametru.
Nazwa pola w metadanych nie jest w interfejsie.

- (a) `build_source_energy_table` sam tworzy indeks NATS (API tss) i przekazuje `nats_index`; licznik w metadanych.
- (b) Sprawdzenie indeksów poza funkcją (osobny skrypt), W-B5 dotyczy tylko liczby wpisów i sha256.

**W testach:** (a); test szuka w metadanych pola z „mismatch” w nazwie (obecne, ≠ `None`, = 0).
**Propozycja:** parametr `nats_index` (Q3-04) i stała nazwa pola, np. `"nats_index_mismatches"`, w interfejsie.
Uwaga: (a) wymaga otwarcia archiwum NATS (tylko metadane topologii); zgodność z zakazem z G1-T6 do potwierdzenia.

## Q3-06 — oczekiwane `input_resolution` (§11.1, W-B5)

**Miejsce:** §11.1 „`input_resolution` z config pickla”; 16 dla ImageNet16-120 = „[MÓJ WNIOSEK z nazwy zbioru;
NIESPRAWDZONE w pickle]” (interfejs §11).

- (a) cifar100 → 32, ImageNet16-120 → 16.
- (b) Inne wartości z pola `config` (np. inny zapis rozdzielczości).

**W testach:** (a) w `test_W_B5_input_resolution_from_pickle_config`; niezależnie
`test_W_B5_table_has_15625_entries_and_source_metadata` wymaga tylko liczby całkowitej.

## Q3-07 — zapis i format pliku bazy grafu (W-C1, W-C2)

**Miejsce:** §11.2 `build_v006_method(..., base_graph_file: Path | None)` — „graf czytany z pliku bazy (manifest
z hashem, §8 graph_hash)”. Interfejs nie definiuje formatu pliku ani funkcji, która go zapisuje; bez niej test nie
utworzy pliku z innego foldu / innej instancji (W-C2).

- (a) Funkcja zapisu w `p3net.v006.graph` (manifest: cel, źródła, `graph_hash`).
- (b) Format JSON opisany w interfejsie; test pisze plik sam.

**W testach:** (a) z proponowaną sygnaturą:
`p3net.v006.graph.save_base_graph(g: DomainGraph, path: Path, *, target: str, sources: Sequence[str]) -> dict`
(zwraca manifest; nazwy instancji wg I-S7). Odmowa już przy zapisie (np. źródła zawierają cel) też spełnia W-C2.
Opcjonalnie: `load_base_graph(path: Path, *, target: str) -> DomainGraph` (`ValueError` przy innym celu,
niezgodnym hashu).

## Q3-08 — „bez utraty pól” w W-C1; skąd seed

**Miejsce:** W-C1 „Konfiguracja metody v006 → `arm_config` (§3) bez utraty pól”. `arm_config` przyjmuje `seed: int`,
a `build_v006_method` dostaje `rng`, nie seed.

- (a) Każde pole `params` pliku `configs/methods/v006_*.yaml` jest w `method.config()` z tą samą wartością.
- (b) `method.config()` = `arm_config(...)` dla argumentów z konfiguracji (pola wejściowe, np. `q_star`, mogą nie
  występować w wyniku).

**W testach:** (a), plus `config()["arm"]`, `config()["budget"] == 350`, `run_record(...)["graph_hash"]`. Pytanie
dodatkowe: skąd most bierze `seed` do `arm_config` (z `rng`, z rekordu potoku?) — test go nie sprawdza.

## Q3-09 — identyfikacja ramienia i II-Plus w planie (W-C1, W-C2, W-C6)

**Miejsce:** §11.2–§11.3 nie mówią, jak z pliku metody odczytać ramię ani jak rozpoznać II-Plus w planie.

- (a) Ramię = pole `arm` konfiguracji metody (`params.arm`, jak `params` w plikach metod v005; test przyjmuje też
  `arm` na najwyższym poziomie); MO-LS = metoda, której konfiguracja jest równa `v005_mo_ls.yaml` z `c674c91e`
  (W-C3); II-Plus = jedyna przestrzeń planu o tożsamości (`substrate`, `dataset`, `task`) spoza 9 przestrzeni
  `v005.yaml`, z „plus” w nazwie przestrzeni lub `substrate`.
- (b) Konwencja nazw plików (np. `v006_kg.yaml`) albo jawna lista w interfejsie.

**W testach:** (a).

## Q3-10 — seed kontroli determinizmu (W-C5 / W-C7)

**Miejsce:** etap `checks` uruchamia każdą metodę dwukrotnie na `determinism.seed` (`v005.yaml`: seed 1). W-C5 mówi
o seedach testowych 122–181, nie o etapie `checks`.

- (a) Seed determinizmu spoza 122–181 (`CLAUDE.md` §3: seedy testowe nie były wcześniej uruchamiane dla nowego
  wariantu; G1-V11).
- (b) Dowolny seed (kontrola, nie wynik).

**W testach:** (a) — `test_W_C5_determinism_check_not_on_test_seeds`.

## Q3-11 — ramię z grafem bez pliku bazy

**Miejsce:** §11.2 `base_graph_file: Path | None` — co przy `None` dla KG / KG-random / słaba / zła / oracle KG.

- (a) `ValueError` (inaczej KG po cichu = V0).
- (b) Graf pusty z ostrzeżeniem.

**W testach:** (a) — `test_W_C2_graph_arm_without_base_file_refused`.

---

## Uwagi (bez pytań)

- Marker `needs_clarification` jest zarejestrowany tylko w `lib/tests/v006/level1/conftest.py`; w
  `experiments/tests/v006/` pytest zgłasza `PytestUnknownMarkWarning` (ostrzeżenie, nie błąd). Rejestracja wymaga
  pliku spoza mojej listy (np. `experiments/tests/v006/conftest.py`) — decyzja autora.
- W-B5 z prawdziwym picklem: v005 `build_energy_table_hwnasbench` ładuje cały pickle (także klucz `cifar10`);
  test czyta wyłącznie wynik dla `cifar100` / `ImageNet16-120`.

---

# Runda 2 (2026-11-27)

Odpowiedzi na Q3-01–Q3-11: `notes/plans/v006/g4/v006-g4-answers.md` („Autor testów sesji 3”) i interfejs §11.4
(I-B1–I-B4, I-C1, I-C2). Testy dostosowane, markery `needs_clarification` zdjęte ze wszystkich testów sesji 3.
Rejestracja markera w `implementation/experiments/tests/v006/conftest.py` (odpowiedź „marker”).

Poniżej założenia rundy 2, przyjęte w testach **bez markera**, bo wynikają wprost z interfejsu albo z układu plików
v005. Do potwierdzenia albo korekty przez autora projektu.

## Q3-12 — `kind` i `params` mostu (W-C1, W-C2)

**Miejsce:** §11.4 I-C1 `build_v006_method(kind: str, params: dict, *, search_space, budget, seed, instance,
base_graph_file)`. Nie jest powiedziane, skąd potok bierze `kind` i `params`.

- (a) `kind` = pole `method`, `params` = pole `params` pliku `configs/methods/v006_*.yaml` (jak pliki metod v005:
  klucze `default_grid`, `method`, `params`); `search_space` = obiekt `SearchSpace` (jak v005
  `build_v005_method(..., search_space: SearchSpace, ...)`, `methods/v005_adapter.py:172`).
- (b) Inny podział pól.

**W testach:** (a).

## Q3-13 — pełna równość `config() == arm_config(...)` (W-C1)

**Miejsce:** odpowiedź Q3-08 (b): „`config()` = `arm_config(...)`”. Interfejs nie mówi, jak pola `params`
przechodzą na argumenty `arm_config` (`q_star`, `q_r_star`, `base_strengths` — plik bazy zawiera graf, nie siły
par).

- (a) Test sprawdza pola, które wynikają z interfejsu bez tego odwzorowania: `arm`, `seed`, `space`, `dataset`,
  `budget`, oraz `graph_hash` w `run_record`.
- (b) Test porównuje cały słownik z `arm_config(...)` — wymaga odwzorowania `params` → argumenty.

**W testach:** (a). Jeśli ma być (b): proszę o odwzorowanie w interfejsie.

## Q3-14 — prawdziwy indeks NATS w W-B5

**Miejsce:** §11.4 I-B2 `nats_index: Callable[[str], int]` obowiązkowy. Test „0 niezgodności z NATS” potrzebuje
prawdziwego indeksu.

- (a) Test tworzy API jak domyślne API adaptera (I-B1: `nats_bench.create(DEFAULT_DATA_DIR, "tss", fast_mode=True,
  verbose=False)`) i używa wyłącznie `query_index_by_arch` (metadane topologii, bez dokładności i kosztów);
  marker `nb201_data`.
- (b) Inne źródło indeksu.

**W testach:** (a). Do potwierdzenia: czy otwarcie archiwum NATS w trybie `fast_mode` tylko dla indeksów jest
zgodne z G1-T6 (archiwum zawiera też rekordy `cifar10-valid`; test ich nie czyta).

## Uwaga — brak testu niezgodnego hashu w `load_base_graph`

I-B4 wymaga `ValueError` przy niezgodnym hashu. Test wymagałby znajomości formatu pliku bazy (interfejs go nie
podaje), więc nie powstał w sesji 3. Funkcję implementuje sesja 1. Do decyzji: test w sesji 1 albo format pliku
w interfejsie.

---

# Runda 3 (2026-11-27)

Podstawa: `notes/plans/v006/g4/v006-g4-answers.md` „Runda 3” (I2-12, I2-13) i interfejs §11.6 (I-B6, I-C1 zmiana,
I-C3). W-C1 i W-C2 przepisane: plik bazy = plik sił par (`save_base_strengths` / `load_base_strengths`), argument
`base_strengths_file`, `graph_hash` w rekordzie = `graph_hash(arm_config(...)["graph"])`, testy podają
`shadow_objective`. Markerów `needs_clarification` brak.

**Q3-13 — rozstrzygnięte przez I2-12:** most woła `arm_config(arm, space, dataset=..., q_star, q_r_star, seed,
base_strengths)` z wartościami z pliku sił, więc test porównuje cały `config()` z `arm_config(...)`.

**Uwaga do rundy 2:** test niezgodnego hashu, którego brakowało w rundzie 2, powstał teraz dla pliku sił
(format JSON podany w I-B6). Dla pliku grafu (I-B4 / I-B5, raport krawędzi KG) testu nie piszę — poza zakresem W-C.

Założenia rundy 3, przyjęte bez markera (do potwierdzenia):

## Q3-15 — klucze `base_strengths` zwracanych przez `load_base_strengths`

**Miejsce:** I-B6 `load_base_strengths(...) -> {"base_strengths", "q_star", "q_r_star"}`; plik ma `"f1"` / `"f2"`,
a I-S2 mówi `Mapping[int, Mapping[Pair, float]]` (0 = f1, 1 = f2).

- (a) Klucze 0 / 1, pary jako krotki `(i, j)` — ten sam typ, który przyjmuje `arm_config(base_strengths=...)`.
- (b) Klucze `"f1"` / `"f2"`.

**W testach:** (a); `test_W_C2_correct_strengths_file_accepted` rzutuje klucz przez `int(...)`, więc (b) da błąd.

## Q3-16 — co oznacza `shadow_objective` dla V0 na NB201

**Miejsce:** I-C3 „ramię z `shadow ≠ "off"` bez niego → `ValueError`”; I-S8: na NB201 `shadow = "all"` dla
wszystkich ramion poza MO-LS — także V0.

- (a) Wymóg dotyczy każdego ramienia z `shadow ≠ "off"`, także V0.
- (b) Tylko ramion z grafem.

**W testach:** (a) — `test_W_C1_shadow_objective_required_when_shadow_on[V0]`; test najpierw sprawdza
`arm_config(...)["shadow"] != "off"`, więc przy innym ustawieniu I-S8 padnie na tej asercji, nie po cichu.

## Nadal otwarte

- **Q3-12** (`kind` = pole `method`, `params` = pole `params`, `search_space` = `SearchSpace`) — założenie bez
  odpowiedzi; używane w każdym teście W-C1 / W-C2.
- **Q3-14** (prawdziwy indeks NATS w W-B5, zgodność z G1-T6) — bez odpowiedzi.

---

# Runda 4 (2026-11-27) — G4c, `implementation/experiments/tests/v006/test_v006_harness.py` (W-H1–W-H9)

Podstawa: interfejs §12 (zatwierdzony 2026-11-27). Wzorce czytane tylko w sygnaturach (`run_pipeline.py`
`Pipeline.__init__` :469-512, `expand_stage`, `preflight`, `config_hashes`, `build_manifest`, `_close`, `--help`;
`run_experiment.py` `run_single`, `persist_run`, `build_substrate`, `build_search_space`, `RunResult`; `base.py`).
Testy z poniższymi pytaniami mają `@pytest.mark.needs_clarification("Q3-xx")`.

## Q3-17 — konstruktory nakładek (W-H5)

**Miejsce:** §12.1 `class NB201SourceHarnessSubstrate(Substrate)  # wokół … NB201SourceSubstrate`,
`class NHB2PlusHarnessSubstrate(Substrate)  # wokół … NHB2PlusSubstrate; close()` — bez sygnatur `__init__`.

- (a) Jeden argument pozycyjny: gotowy obiekt adaptera (`NB201SourceHarnessSubstrate(inner)`), więc test podaje
  atrapę adaptera.
- (b) Argumenty adaptera (`dataset`, `seed`, … / `bridge`), nakładka tworzy adapter sama.

**W testach:** (a). Propozycja: `NB201SourceHarnessSubstrate(inner: NB201SourceSubstrate)`,
`NHB2PlusHarnessSubstrate(inner: NHB2PlusSubstrate)`, a tworzenie adaptera z konfiguracji w `build_substrate_v006`.

## Q3-18 — `V006_METHODS`

**Miejsce:** §12.1 komentarz „`kind ∈ V006_METHODS`” — nazwa bez definicji w liście eksportów.

- (a) `scripts.run_experiment_v006.V006_METHODS` — zbiór `kind` (pole `method`) plików `configs/methods/v006_*.yaml`.
- (b) Inna lokalizacja albo rozpoznanie po `params.arm`.

**W testach:** (a).

## Q3-19 — przekierowanie `base_strengths_path` w testach (W-H3; pośrednio W-H1, W-H2, W-H8)

**Miejsce:** `run_single_v006` czyta plik sił z `base_strengths_path(instance)` z domyślnym `root = BASE_DIR`
(`results/v006/base`); test nie może tam pisać.

- (a) Test podmienia funkcję modułu `run_experiment_v006.base_strengths_path` (działa, gdy `run_single_v006` woła ją
  z przestrzeni nazw modułu w chwili wywołania; podmiana `BASE_DIR` nie działa, bo domyślny argument jest wiązany
  przy definicji).
- (b) Parametr `base_dir: Path | None = None` w `run_single_v006` albo zmienna środowiskowa.

**W testach:** (a). Propozycja: `run_single_v006(..., *, substrate=None, base_dir: Path | None = None)`.

## Q3-20 — delegacja `build_substrate_v006` (W-H6)

**Miejsce:** §12.1 „nieznane v006 → `run_experiment.build_substrate`”. Prawdziwe substraty v005 ładują dane (także
instancji docelowych), więc test porównuje z atrapą.

- (a) `build_substrate_v006` woła `run_experiment.build_substrate` przez atrybut modułu; test podmienia go
  rejestratorem i sprawdza tożsamość zwróconego obiektu.
- (b) Własna kopia rejestru — test musiałby budować prawdziwe substraty.

**W testach:** (a).

## Q3-21 — „jeden most na proces” (W-H5, `iiplus_env`)

**Miejsce:** §12.2 W-H5 „most II-Plus: jeden na proces wykonawcy, zamykany na końcu (`_close` potoku)”.

- (a) Kolejne `build_substrate_v006(konfiguracja II-Plus)` w tym samym procesie używają tego samego mostu (ten sam
  `bridge_pid()`); `_close` zamyka most (`bridge_pid()` = `None`).
- (b) Wykonawca buduje substrat raz na proces (wymaganie wobec `Pipeline`, nie wobec `build_substrate_v006`).

**W testach:** (a). Przy (b) test trzeba przenieść na poziom wykonawcy (np. licznik wywołań `build_substrate`).

## Q3-22 — „pola czasu” w W-H8

**Miejsce:** W-H8 „identyczny plik runu poza polami czasu” — lista pól nieznana.

- (a) Pomijane rekurencyjnie klucze z `time`, `seconds`, `duration`, `timestamp`, `date`, `wall`, `elapsed`,
  `started`, `finished`, `_at`, `cpu`, `rss`, `memory`, `resources`, `host`, `pid` w nazwie.
- (b) Jawna lista pól w interfejsie.

**W testach:** (a) w `test_W_H8_same_point_twice_identical_file`; niezależnie od pytania
`test_W_H8_same_point_twice_identical_history` porównuje historię i klucz `"v006"`. Propozycja: lista pól w §12.

## Q3-23 — punkt odniesienia `git diff` (W-H9), bez markera

W-H9 czytam dosłownie: `git diff` i `git diff --cached` dla `implementation/experiments/` puste. Nie porównuję
z `c674c91e` (pliki potoku zmieniały się w commitach zamykających v005). Jeśli punktem odniesienia ma być commit
startu G4c — proszę o jego hash.

## Q3-24 — tryb bez obliczeń i manifest (W-H7)

**Miejsce:** W-H7 „w trybie bez obliczeń (`preflight` / rozwinięcie etapów) … manifest zawiera hashe nowych plików
konfiguracji”. `run_pipeline.py --help` ma `--dry-run`; nie wiem, czy zapisuje `manifest.json` i czy `preflight`
v005 przepuszcza metody v006.

- (a) `run_pipeline_v006.main(["--plan", v006.yaml, "--run-root", tmp, "--dry-run", "--allow-dirty"]) == 0`, brak
  plików runów, `manifest.json` z `config_hashes["methods/<m>"]` / `["search_spaces/<s>"]` = sha256 bajtów pliku.
- (b) Manifest powstaje tylko przy prawdziwym starcie; test woła `config_hashes` / `build_manifest` z funkcjami
  ścieżek v006.

**W testach:** (a). Liczba 4 620 jest sprawdzana bez pytania (`load_plan` + `expand_stage`).

## Q3-25 — czy cień musi zadziałać (W-H4)

**Miejsce:** W-H4 nie mówi, że ewaluacje cieniowe wystąpią; przy zerze dwa testy W-H4 przechodzą trywialnie.

- (a) Na separowalnej atrapie (VIG pusty → odpowiedzi z pamięci) przy `shadow = "all"` i b = 350 jest ≥ 1
  ewaluacja cieniowa (kontrola mechanizmu).
- (b) Brak takiej gwarancji.

**W testach:** (a) w osobnym teście `test_W_H4_shadow_actually_runs_on_separable_problem`.

## Założenia bez markera

- Konfiguracje: przestrzeń NB201 cifar10-valid i II-Plus = pliki `configs/search_spaces/*_v006.yaml` z polem
  `instance` (I-C2); metody v006 = `configs/methods/v006_*.yaml` z `params.arm`; `method` = `kind` (Q3-12).
- `shadow_objective` liczy przez `query_f1` tego samego substratu (`base.py:41-45`: `query_f1` = jednostka kosztu),
  więc zapytania atrapy = `evaluations_used` + `shadow_evaluations`.

---

# Runda 5 (2026-11-27)

Odpowiedzi: `notes/plans/v006/g4/v006-g4-answers.md` — „Runda 6” (Q3-17–Q3-25), „Runda 2” (Q3-12, Q3-14),
„Runda 4” (Q3-15, Q3-16); zmiany interfejsu §12.3 (I-H1–I-H4). Wszystkie pytania Q3-12–Q3-25 rozstrzygnięte;
markerów `needs_clarification` w testach sesji 3 brak.

Zmiany w `test_v006_harness.py`: `base_dir=` zamiast podmiany `base_strengths_path` (I-H3, Q3-19); test
`V006_METHODS is methods.v006_adapter.V006_METHODS` (I-H2); W-H8 = identyczna historia i klucz `"v006"` (I-H4) —
test oparty na wzorcach nazw pól czasu usunięty (Q3-22); W-H7: `--dry-run` bez manifestu i bez plików runów, hashe
przez `config_hashes` / `build_manifest` (Q3-24); strażnik W-H4 bez markera (Q3-25).

Uwagi (bez pytań, do sprawdzenia po implementacji G4c):

- **Q3-25:** strażnik „≥ 1 ewaluacja cieniowa” nie został jeszcze uruchomiony — G4c nie istnieje
  (`scripts/run_experiment_v006.py` brak, 2026-11-27). Jeśli na atrapie da 0, zgłoszę pytanie zgodnie z odpowiedzią.
- **W-H7 (hashe):** test woła `run_pipeline.config_hashes` z funkcjami ścieżek `configs/methods/<m>.yaml`,
  `configs/search_spaces/<s>.yaml` (te same katalogi co wykonawca v005, `run_pipeline.py:1299-1300`). Jeśli
  `run_pipeline_v006` używa innych ścieżek konfiguracji, test trzeba dostosować.

---

# Runda 6 (2026-11-27)

Podstawa: `notes/plans/v006/g4/v006-g4-answers.md` „Runda 7” (I2-15, I2-17, I2-18) i interfejs §12.4 (I-H5–I-H7).
Zmiany w `test_v006_harness.py`: II-Plus w wartościach domen (W-H2: `functional_key` na indeksach adaptera; W-H5:
nakładka dostaje wartości, adapter — indeksy); W-H4: `true_answer` / `answer_from_memory` ∈ {−1, 0, 1}; atrapa
ze sprzężonymi parami (sonda: separowalna daje 0 ewaluacji cieniowych, sprzężona 86–224 przy b = 350, seedy
122–124); nowy W-H1a.

## Q3-26 — wejście do „pętli v006” w W-H1a

**Miejsce:** §12.4 I-H6 „W-H1a: na przestrzeni v005 ta pętla = `run_experiment.run_single`”. Interfejs nie nazywa
publicznej funkcji pętli, a `run_single_v006` na przestrzeni v005 deleguje do `run_single` (W-H1).

- (a) Test uruchamia MO-LS przez `run_single_v006` na konfiguracji przestrzeni v006 źródła NB201 (`substrate:
  "nb201_source"`, pola robocze I2-16), zbudowanej z konfiguracji v005 NB201 — ta sama przestrzeń genotypów;
  `run_experiment.run_single` podmienione na błąd (wymusza pętlę v006); wynik porównany z `run_experiment.run_single`
  na konfiguracji v005.
- (b) Publiczna funkcja pętli (np. `run_loop_v006(method, space, substrate, budget, seed)`), wołana na przestrzeni
  v005 wprost.

**W testach:** (a), `@pytest.mark.needs_clarification("Q3-26")`. Wynik 2026-11-27: przechodzi (seedy 122 i 7).

## Q3-27 — co liczy `shadow_evaluations`

**Miejsce:** W-H4 „ewaluacje cieniowe nie liczą się do budżetu ani historii; ich liczba w
`"v006"["shadow_evaluations"]`”. Pomiar 2026-11-27 (atrapa NB201, V0, b = 350, seed 122): atrapa dostała 574
zapytania `query_f1`; `evaluations_used` = 350, `shadow_evaluations` = 176 = liczba zdarzeń `shadow_check`.
48 zapytań nie jest zaksięgowanych ani w budżecie, ani w liczniku cienia.

- (a) `shadow_evaluations` = liczba zapytań do celu w pomiarze cieniowym; wtedy 176 jest zaniżone (np. jedno
  `shadow_check` ewaluuje dwa genotypy: `genotype` i `current`) — błąd licznika.
- (b) `shadow_evaluations` = liczba sprawdzeń (`shadow_check`); wtedy nadwyżka zapytań wymaga innego wyjaśnienia
  i osobnego licznika (np. `shadow_queries`), żeby koszt pomiaru cieniowego był raportowalny.

**W testach:** własność W-H4 sprawdzana nierównością, niezależnie od interpretacji (zapytania ≥ `evaluations_used`
+ `shadow_evaluations`; przy cieniu zużywającym budżet zapytań byłoby tyle co `evaluations_used`). Ścisła równość
— `test_W_H4_substrate_queries_fully_accounted`, `@pytest.mark.needs_clarification("Q3-27")`; dziś **pada**
(574 ≠ 526).

---

# Runda 7 (2026-11-27)

Odpowiedzi: `g4/v006-g4-answers.md` „Runda 8” (Q3-26 przyjęte; Q3-27 (a)) i „Runda 9” (48 zapytań = cień; I2-21),
interfejs §12.5. Markery z W-H1a i bilansu W-H4 zdjęte. `test_W_H4_shadow_outside_budget_and_counted`: liczba zdarzeń
`shadow_check` = `"shadow_checks"`; `"shadow_evaluations"` = zapytania cienia, między `shadow_checks` a 2 × `shadow_checks`
(jedno lub dwa zapytania na sprawdzenie — „Runda 9”). Bilans ścisły bez markera. Pytań otwartych sesji 3: brak.

---

# Runda G4d (2026-11-28) — `implementation/experiments/tests/v006/test_v006_g4d.py`

Podstawa: interfejs §13 (zatwierdzony 2026-11-28); rejestr G1: A11, A11a, A4, A10, EX4, N-4, R4. Kod implementacji
nie był czytany. §13 podaje sygnatury tylko części funkcji mojego zakresu; poniżej miejsca, gdzie test wymaga nazwy
albo formatu spoza interfejsu. Testy mają `@pytest.mark.needs_clarification("Q3-xx")`.

## Q3-28 — jak most rozpoznaje plik bazy oracle (W-D2)

**Miejsce:** I-D2 „ramię `oracle-KG` bez pliku bazy z `p3net.v006.oracle` → `ValueError`”; „Runda 10” I2-12: osobna
ścieżka bazy oracle; Q-G4b-2: jawna flaga `"oracle": true`.

- (a) Plik sił KG ze źródeł (bez oznaczenia oracle), podany mostowi jako `base_strengths_file` dla `oracle-KG`,
  jest odrzucany (`ValueError`) — most rozpoznaje pochodzenie z pola pliku.
- (b) Most nie rozróżnia plików; ochrona tylko przez ścieżkę w `run_single_v006`.

**W testach:** (a) w `test_W_D2_oracle_bridge_refuses_plain_kg_strengths_file`. Bez pytania:
`run_single_v006` dla `oracle-KG` przy poprawnym pliku KG pod `base_strengths_path(instance)` odmawia przed
1. ewaluacją; most przy `None` odmawia (przechodzi już dziś).

## Q3-29 — jak run selekcji dostaje `fold` (W-D8, W-D17)

**Miejsce:** I-D8 „`ValueError` … gdy run selekcji nie podał `fold`”; „Run selekcji = pozycja EX1 manifestu”. Interfejs
nie mówi, skąd `run_single_v006` wie, że to run selekcji, ani gdzie jest `fold`.

- (a) Konfiguracja przestrzeni źródła (pola robocze I2-16 + `instance`) z polem `fold: [T, S]` (S = instancja runu)
  i `item: "EX1"`; brak `fold` przy ramieniu grafowym na instancji źródłowej → `ValueError` przed 1. ewaluacją.
- (b) `fold` jako argument `run_single_v006` / pole manifestu przebiegu.

**W testach:** (a) — `test_W_D8_selection_run_without_fold_refused_before_first_evaluation`,
`test_W_D17_selection_spaces_carry_fold` (każda przestrzeń `v006-selection.yaml` ma `fold = [T, S]`, S = instancja
runu, T ≠ S, T nie jest źródłem NB201). Bez pytania: nazwa pliku `"<T>__<S>__fold.json"` (I-D8).

## Q3-30 — `ITEMS`, format manifestu i mapowanie momentów (W-D9, W-D11)

**Miejsce:** I-D9 `ITEMS` = tabela A11a „jako stała”; `check_manifest(manifest, stage)`; pola wg A11.

- (a) `ITEMS: dict[str, dict]` z kluczami `"EX1"`…`"EX6"` i polami `arms`, `instances`, `seeds`, `b`, `stage`, `runs`;
  manifest: `arms` / `instances` / `seeds` jako listy, `b` int, `stage` ∈ `STAGES`, `code_hash`; EX1 / EX6:
  `run_instance` (str), `base_source` (lista instancji), `fold_target` (str); EX4: `b_class` i
  `b_class_recorded_at` (ISO 8601). Momenty A11a → `STAGES`: EX1 i EX6 `"between_G6a_G6b"` (EX6: „po selekcji, przed
  hashem G6b”), EX2–EX4 `"pre_G6a"`, EX5 `"G6a"`. Ramiona EX5 = 8 (`ARMS` §3), EX6 = 7 (bez `oracle-KG`). Układ EX1:
  run na S, baza = źródła T \ {S}, `fold_target` = T (np. T = FCNet/protein, S = FCNet/slice); EX6 wg rotacji A11.
- (b) Inny format (np. zakres seedów `{from, to}`, `base_source` jako str) albo inne mapowanie EX6 (`"G6b"`).

**W testach:** (a). Pytanie dodatkowe: czy EX4 sprawdza też, że `b_class_recorded_at` < hash G6a — skąd strażnik zna
czas hashu G6a (pole manifestu?).

## Q3-31 — strażnik A4 (W-D10)

**Miejsce:** I-D10 „przed hashem G6a każdy odczyt JAHS / FCNet przez skrypty pomiaru bazy → `ValueError` (manifest
pomiaru z czasem późniejszym niż hash G6a)” — bez nazwy funkcji i pól manifestu.

- (a) `p3net.v006.stages.check_base_measurement(manifest: dict) -> None`, pola `instances`, `measured_at`,
  `g6a_hash_at` (ISO 8601 albo `None` przed G6a); NB201 źródła zawsze dozwolone, instancja docelowa — nigdy.
- (b) Strażnik wewnątrz `measure_base.measure_source(...)` (§13.4, zakres autora testów 1).

**W testach:** (a). Propozycja: dopisać sygnaturę (a) do §13.3.

## Q3-32 — funkcja raportu zamkniętego (W-D11)

**Miejsce:** I-D11 „wyjście funkcji raportu ma wyłącznie pola z rejestru (A10, EX4)” — bez nazwy funkcji i bez nazw
pól A10.

- (a) `p3net.v006.stages.closed_report(item: str, values: dict, *, log_path: Path) -> dict`: pełne `values` do pliku
  logu, na wyjściu wyłącznie pola rejestru: EX1 `q_star`, `q_r_star`, `failures` (A11 EX1); EX4 `item`, `runs`,
  `failures`, `power_class`; EX6 `item`, `runs`, `failures`, `worker_seconds_total`; N-4 `item`, `runs`, `failures`,
  `pilot_seconds`, `grid_forecast_seconds`, `fits_limit`.
- (b) Osobne funkcje per pozycja.

**W testach:** (a). **A10 (EX2) bez testu:** rejestr A10 opisuje raport słownie (strefa per kontrast, B̄\*, runy,
awarie), bez nazw pól — proszę o nazwy pól w §13.

## Q3-33 — nazwy etapów `v006-pilots.yaml` (W-D17)

- (a) Etapy siatki nazwane `ex4`, `ex5`, `ex6` (wielkość liter dowolna).
- (b) Inne nazwy; pozycja rozpoznawana z pola etapu (np. `item`).

**W testach:** (a).

## Q3-34 — „plan N-5 spisany przed N-4” (W-D17)

**Miejsce:** I-D20 „plan N-5 spisany przed N-4 (S14); N-4 w manifeście ma hash tego pliku”.

- (a) Plan jest w historii git (commit) przed N-4; manifest N-4 (szukany jako `results/**/n4*/manifest.json` albo
  `results/**/*-n4/manifest.json`) ma `n5_plan_sha256` = sha256 bieżącego pliku planu i `created_at` późniejsze niż
  pierwszy commit planu.
- (b) Inne pola / lokalizacja manifestu N-4; „spisany” = istnieje plik, bez commitu.

**W testach:** (a). Dziś test pada: plan N-5 nie istnieje i nie ma commitu. Uwaga: (a) wymaga commitu planu przed
N-4 — decyzja autora (`CLAUDE.md` §0: commit robi autor).

## Q3-35 — run root i zamrożenie katalogu bazy (W-D18)

**Miejsce:** I-D21 „run root `<commit>-<pozycja>`; katalog bazy z hashem G6b, po G6b tylko do odczytu (`ValueError`
przy zapisie)” — bez nazw funkcji.

- (a) `run_pipeline_v006.run_root_for(*, commit: str, item: str) -> Path` (nazwa katalogu `"<commit>-<item>"`);
  `p3net.v006.stages.freeze_base_dir(root: Path, *, g6b_hash: str) -> None`, po którym `save_base_strengths` do
  tego katalogu → `ValueError`.
- (b) Inny mechanizm (np. plik `G6B_HASH` w katalogu, sprawdzany przy zapisie).

**W testach:** (a).

## Q3-36 — skrypt S23 (W-D19)

**Miejsce:** I-D22 „skrypt S23: odczyt wyłącznie kolumn `cellcode_*` danych II-Plus → liczba różnych kodów” — bez
nazwy pliku, funkcji i formatu danych.

- (a) `scripts/v006_s23_cellcodes.py` z `count_distinct_cellcodes(path) -> int`; odczyt przez czytnik pandas z
  wyborem kolumn (`usecols` / `columns`), nigdy `read_pickle` (czyta wszystko).
- (b) Inna nazwa / inny czytnik (np. `pyarrow`, `zipfile`).

**W testach:** (a), atrapa czytnika (podmienione `pandas.read_*`), dane syntetyczne; żadnego otwarcia danych II-Plus.

---

# Runda G4d-2 (2026-11-28)

Odpowiedzi: `notes/plans/v006/g4/v006-g4-answers.md` „Runda 12” (Autor testów 3; Rozstrzygnięcia sprzeczności R5-A),
interfejs §13.8, rejestr G1 R5 i A11a po R5-A. Rozstrzygnięte i bez markera: Q3-28 (flaga `"oracle": true`, odmowa
symetryczna), Q3-29 (`item` + `fold`, `fold` tylko przy EX1), Q3-30 (`ITEMS` po R5-A, `check_manifest(...,
g6a_hash_at=None)`, daty EX4), Q3-31, Q3-32 (pola A10: `item`, `zones`, `B_bar_star`, `runs`, `failures`), Q3-33, Q3-34
(`check_n4_start` na tymczasowym repo git; test na `results/**` usunięty), Q3-35 (`G6B_FROZEN.json`), Q3-36 (parquet).
W-D8: nazwa pliku per fold wg §12.1 — test oczekiwał jej już w rundzie G4d (bez zmian).

## Q3-37 — plan N-5 zmieniony po commicie (W-D17)

**Miejsce:** Q3-34 „odmowa, gdy plan nie jest w commicie starszym niż `created_at` manifestu N-4 albo gdy
`sha256(plan) != manifest["n5_plan_sha256"]`”. Przypadek: plan zacommitowany, potem zmieniony w drzewie roboczym,
a manifest N-4 ma sha256 **bieżącego** pliku.

- (a) Odmowa: „plan w commicie” = treść pliku równa treści z commitu starszego niż `created_at` (sha256 commitu =
  sha256 manifestu).
- (b) Przyjęcie: wystarczy, że ścieżka ma jakikolwiek commit sprzed `created_at`.

**W testach:** (a) — `test_W_D17_n4_start_refuses_plan_modified_after_commit`, `needs_clarification("Q3-37")`.
Przy (b) N-5 mógłby się zmienić po commicie bez śladu w historii, wbrew N-4 W („konfiguracja N-5 bajtowo identyczna”).

## Q3-38 — którym API S23 czyta schemat parquet (W-D19)

**Miejsce:** Q3-36 „najpierw sam schemat (nazwy kolumn) … potem `pd.read_parquet(p, columns=[...])`”. Nie wiadomo,
czym czytany jest schemat.

- (a) `pyarrow.parquet.read_schema(path)` albo `pyarrow.parquet.ParquetFile(path).schema_arrow` / `.schema` (atrapa
  podmienia oba; `pq.read_table` i `ParquetFile.read` = błąd testu jako pełny odczyt).
- (b) Inna droga (np. `pyarrow.dataset`, `fastparquet`, `pd.read_parquet(columns=[])`).

**W testach:** (a) — oba testy W-D19 z `needs_clarification("Q3-38")`. Propozycja: dopisać do §13.8 jedno API schematu.

# Runda G4d-3 (2026-11-28)

Rozstrzygnięte w rundzie 13 (`g4/v006-g4-answers.md`, §13.9): Q3-37 (a), Q3-38 (a) — markery zdjęte; atrapa W-D19
obsługuje wyłącznie `pq.read_schema`, każda inna droga (`ParquetFile`, `read_metadata`, `read_table`,
`pyarrow.dataset`, `read_pickle`) = błąd testu.

## Q3-39 — skąd `build_source_front` bierze przestrzeń (W-D20)

**Miejsce:** I-D23 „wszystkie konfiguracje przestrzeni w kolejności `itertools.product`; niepoprawne odrzucone
`is_valid`”; sygnatura `build_source_front(dataset, *, space_config, substrate=None, out_dir=FRONT_DIR)` nie ma
parametru przestrzeni, a prompt każe testować na „małej atrapie przestrzeni”.

- (a) Przestrzeń i walidacja z `run_experiment_v006.build_search_space_v006(space_config)` → `(SearchSpace, validity)`,
  wyszukane w chwili wywołania (atrapa: podmiana tej funkcji, `run_experiment.build_search_space` i — jeśli
  zaimportowane po nazwie — atrybutów skryptu).
- (b) Jawny parametr, np. `space=None` (`(SearchSpace, validity)`; `None` → (a)).

**W testach:** (a) — 11 funkcji W-D20 z `needs_clarification("Q3-39")` (wszystkie używające atrapy przestrzeni).
Propozycja: (b) — wstrzyknięcie jak `substrate=None`, bez podmiany nazw w modułach.

## Q3-40 — typ odmowy nadpisania (W-D20)

**Miejsce:** I-D23 „istniejący plik → odmowa bez `overwrite=True`”; ani typ wyjątku, ani `overwrite` nie występują
w sygnaturze.

- (a) `FileExistsError`, sprawdzenie przed enumeracją (substrat bez zapytań); `overwrite: bool = False` jako argument
  nazwany.
- (b) `ValueError` (jak pozostałe odmowy v006), reszta jak (a).

**W testach:** `test_W_D20_existing_file_refused_without_overwrite` przyjmuje oba typy i wymaga sprawdzenia przed
pierwszym zapytaniem; `needs_clarification("Q3-40")`. Propozycja: (a) i dopisanie `overwrite` do sygnatury I-D23.

## Q3-41 — `dataset` argumentu vs `space_config["dataset"]` (W-D20)

**Miejsce:** I-D23 bierze `dataset` z argumentu, `source_seed` z `space_config`; konfiguracja przestrzeni źródłowej
ma też pole `dataset` (I2-16).

- (a) Niezgodność (np. argument `ImageNet16-120`, konfiguracja `cifar100`) → `ValueError` przed dostępem do danych —
  inaczej front jednego zbioru mógłby dostać seed drugiego.
- (b) Pole konfiguracji ignorowane.

**W testach:** brak (interfejs nie mówi nic; testy zawsze podają zgodne pola). Propozycja: (a), z testem po decyzji.

## Q3-42 — `indicator_traces` czyta plik frontu (W-D20, ostatnie zdanie)

**Miejsce:** W-D20 „plik czytany przez `indicator_traces` dla `NB201/<dataset>`”; `indicator_traces(history, space)`
nie ma parametru katalogu frontów, a test nie może pisać do `results/reference_fronts/`.

- (a) Parametr nazwany `front_dir=FRONT_DIR` w `indicator_traces` (test: plik z `tmp_path`, IGD+ równe liczonemu
  w teście na atrapie frontu).
- (b) Stała modułu `traces.FRONT_DIR` podmieniana w teście.

**W testach:** brak — `analysis_v006/traces.py` należy do testów sesji 1 (R6-A); do decyzji, która sesja i którym
wejściem. Propozycja: (a).

**Uwaga (pola pliku):** wartości `search_space`, `objectives`, `substrate` nie są w I-D23 określone („pola v005”) —
test sprawdza tylko ich obecność.

# Runda G4d-4 (2026-11-28)

Rozstrzygnięte w rundzie 14 (`g4/v006-g4-answers.md`, §13.10): Q3-39 (b) parametr `space`, Q3-40 (a)
`FileExistsError` przed pierwszym zapytaniem i `overwrite: bool = False`, Q3-41 (a) `ValueError`, Q3-42 (a) — test
odczytu pliku przez `indicator_traces` należy do autora testów 1. Markery zdjęte.

## Q3-43 — wartość `source_commit` w pliku frontu (W-D20)

**Miejsce:** I-D23 pole `source_commit`; ani format, ani zachowanie przy brudnym drzewie roboczym nie są określone.

- (a) Pełny sha HEAD (40 znaków hex) repo, w którym leży skrypt; brudne drzewo → bez odmowy (jak v005 K1).
- (b) Jak (a), ale brudne drzewo z plikami kodu v006 → odmowa albo przyrostek `-dirty` (front wchodzi do hashu G6a,
  I-D15).

**W testach:** tylko niepusty `str` (bez markera). Propozycja: (b) z przyrostkiem `-dirty`; po decyzji test formatu.


# Runda G4d-5 (2026-11-28)

Rozstrzygnięte w rundzie 15 (`g4/v006-g4-answers.md`, §13.11): Q3-43 — pełny sha HEAD + `-dirty` przy zmianach
(także nieśledzonych) w `implementation/lib`, `implementation/experiments/scripts`, `…/analysis_v005`,
`…/analysis_v006`; `stages.check_front_for_hash` odrzuca `-dirty`, zły format i niezgodny `sha256`.

## Q3-44 — które repo bada `build_source_front` przy liczeniu `source_commit` (W-D20)

**Miejsce:** §13.11 „`git status --porcelain` zgłasza zmiany … w `implementation/lib`, …”; sygnatura §13.10 nie ma
parametru repo, a test nie może zmieniać prawdziwego drzewa.

- (a) Argument nazwany `repo: Path = REPO_ROOT` w `build_source_front` (jak `check_n4_start(..., repo=repo)`, Q3-34);
  katalogi z §13.11 liczone względem `repo`.
- (b) Funkcja modułu, np. `source_commit(repo: Path = REPO_ROOT) -> str`, wołana przez `build_source_front`
  (test woła ją wprost i osobno sprawdza, że pole pliku = jej wynik).

**W testach:** (a) — 7 funkcji (22 testy) z `needs_clarification("Q3-44")`. Propozycja: (a).

## Q3-45 — granica katalogu i brak pola w strażniku (W-D20)

**Miejsce:** §13.11 lista katalogów; `check_front_for_hash` „nie jest 40 znakami hex”.

- (i) Katalog o wspólnym prefiksie nazwy (np. `implementation/library_notes`) **nie** należy do
  `implementation/lib` — test zakłada granicę ścieżki (bez przyrostka). Alternatywa: dopasowanie prefiksu napisu
  (wtedy `-dirty`).
- (ii) Brak pola `source_commit` albo `sha256` w pliku → `ValueError` (zakładam; jak „zły format”) czy `KeyError`?
  Bez testu.
- (iii) Wielkie litery hex (`ABCDEF…`) — git zapisuje małe; zakładam odmowę. Bez testu.

**W testach:** (i) w `test_W_D20_source_commit_clean_when_change_outside_code_dirs` (pod Q3-44); (ii), (iii) bez
testu. Propozycja: (i) granica ścieżki, (ii) `ValueError`, (iii) odmowa.


# Runda G4d-6 (2026-11-28)

Rozstrzygnięte w rundzie 16 (`g4/v006-g4-answers.md`, §13.12): Q3-44 — `repo=REPO_ROOT` argument nazwany
`build_source_front`, pomocnik `source_commit(repo) -> str`; Q3-45 (i) prefiks ścieżki po składnikach, (ii) brak pola
→ `ValueError`, (iii) wielkie litery hex → `ValueError`. Marker Q3-44 zdjęty. Nowych niejasności brak.


# Runda G4d-7 (2026-11-28)

Źródło: §13.13 „Runda 17” (I2-22–I2-26), `g4/v006-g4-answers.md` runda 17, rejestr R7.

## Q3-46 — który run b = 350 jest odniesieniem prefiksu EX2 (I2-24)

**Miejsce:** I2-24 „ramię budowane przy b = 350, run zatrzymany przy 100 (G1-V3)”; zadanie rundy: „historia =
prefiks 100 runu b = 350 tego samego seeda”. Run EX4 (b = 350, te same ramiona i instancje) nie nadaje się: strażnik
EX4 odrzuca seed 31 (`ValueError: EX4: seed 31 outside A11a 46-60`; obserwacja z przebiegu testu, kodu nie czytałem).

- (a) Odniesienie = run b = 350 tego samego ramienia na konfiguracji źródła bez `item`
  (`nb201_source_cifar100_v006.yaml`, `source_seed: null`), dla KG z q\* = `params.q` w pliku sił (I2-23: `params.q`
  zastępuje q\*).
- (b) Odniesienie = run EX2 z budżetem 350 (jeśli dopuszczalny) albo prefiks liczony w samym runie EX2 (np. pole
  w rekordzie).

**W testach:** (a) — `test_I2_24_ex2_history_is_prefix_of_b350_run` (V0, KG) z `needs_clarification("Q3-46")`;
dziś przechodzi.

## Q3-47 — `"v006"["budget"]` w pliku runu EX2 (I2-24)

**Miejsce:** I2-24 „plik runu jak wynik `prefix_record`: `budget` = `evaluations_used` = 100, `"v006"["prefix_of"] =
350`”; Q1-60 ustawia na 100 pola **najwyższego poziomu**. Rekord `"v006"` ma też `budget` (Q1-56).

- (a) `"v006"["budget"] = 100` (jak najwyższy poziom; `prefix_of` niesie 350).
- (b) `"v006"["budget"] = 350` (budżet, przy którym zbudowano ramię).

**W testach:** bez asercji `"v006"["budget"]`. Propozycja: (a), żeby jedno pole `prefix_of` mówiło o 350.

# Runda G4d-8 (2026-11-28)

Rozstrzygnięte w rundzie 18 (`g4/v006-g4-answers.md`, §13.14): Q3-46 — odniesienie prefiksu EX2 = run b = 350 na
konfiguracji źródła bez `item`, q* = `params.q` w pliku sił (marker zdjęty); Q3-47 — `"v006"["budget"]` =
`"v006"["evaluations_used"]` = 100 (asercja dopisana). Nowych niejasności brak.


# Runda G4d-9 (2026-11-28)

Źródło: §13.15 „Runda 19” (I2-28 (c)), `g4/v006-g4-answers.md` runda 19.

## Q3-48 — czy plik runu MO-LS na przestrzeni v006 ma rekord `"v006"` (I2-28)

**Miejsce:** §13.15 „klucz obecny w każdym pliku runu v006; … `None` dla ramion bez q (V0, weak, bad, V0-v005-order,
MO-LS)”. Obserwacja z przebiegu testu (kodu nie czytałem): plik MO-LS z `persist_run_v006` na `nas_bench_201_v006` nie
ma klucza `"v006"` (najwyższy poziom: `method`, `search_space`, `budget`, `seed`, …).

- (a) Plik MO-LS dostaje `"v006": {"q": None, …}` — wtedy „każdy plik runu v006” obejmuje MO-LS, a kontrola q z rekordu
  działa jednolicie dla wszystkich ramion planu v006.
- (b) MO-LS idzie ścieżką v005 (G2-D1 (i), W-H1) i jego plik nie jest „plikiem runu v006” w sensie rekordu `"v006"`;
  wpis MO-LS w §13.15 oznacza tylko „ramię bez q” — brak klucza `"v006"` jest poprawny.

**W testach:** (a) — `test_I2_28_q_none_for_mo_ls_on_v006_space` z `needs_clarification("Q3-48")`; dziś pada
(brak `"v006"`). Propozycja: (b), z poprawką brzmienia §13.15 („MO-LS: brak rekordu `"v006"`”), bo (a) zmienia plik runu
ścieżki v005, którą W-H1 wymaga identyczną z `run_experiment`.

**Uwaga:** oracle-KG bez testu `"v006"["q"]` — plik oracle czeka na rundę modułu oracle (I2-25, R5-B).

# Runda G4d-10 (2026-11-28)

Rozstrzygnięte w rundzie 20 (`g4/v006-g4-answers.md`, poprawka §13.15): Q3-48 — MO-LS bez rekordu `"v006"` (W-H1);
test odwrócony, marker zdjęty. Nowych niejasności brak.

# Runda G4d-11 (2026-11-28)

Źródło: `g4/v006-g4-answers.md` runda 21, poprawka §13.15 (weak, bad → q* z pliku sił; `None` tylko V0,
V0-v005-order). Nowych niejasności brak.

# Runda G4d-12 (2026-11-29) — W-H9 z §13.18, `implementation/experiments/tests/v006/test_v006_g4d_r26.py`

Źródło: `g4/v006-g4-answers.md` „Runda 26” (I1-17 (c)), §13.18.

## Q3-49 — identyfikator W-H9 zajęty, bez markera

**Miejsce:** tabela §12 ma już W-H9 = „`git diff` plików śledzonych w `implementation/experiments/` pusty” (I2-14;
testy `test_W_H9_*` w `test_v006_harness.py`); §13.18 nadaje W-H9 nowej własności (kodowanie i rozliczenie zapytań).

- (a) Nowa własność dostaje inny numer (np. W-H10); stara W-H9 zostaje.
- (b) §13.18 zastępuje starą W-H9 — wtedy testy `git diff` tracą własność w tabeli.

**W testach:** nazwy `test_W_H9r26_*`, żeby nie mieszać z testami `git diff`; treść testów od wyboru nie zależy.
Propozycja: (a).

## Q3-50 — (b) na II-Plus bez ewaluacji cieniowych na atrapie, bez markera

**Obserwacja z przebiegu (kodu nie czytałem):** b = 350, seed 122, atrapa `fake_objectives` (sprzężone pary
zmiennych). Zapytania `query_f1` / `evaluations_used` / `shadow_evaluations`:
NB201 V0 574 / 350 / 224, KG 580 / 350 / 230, KG-losowy 399 / 350 / 49;
II-Plus V0, KG, KG-losowy 350 / 350 / 0 (`shadow = "all"` we wszystkich sześciu).
Liczby NB201 są równe zakresowi 399–580 ze skryptu kontrolnego I1 („Runda 26”: NIESPRAWDZONE, czy to cienie) — na
atrapie nadwyżka to dokładnie `shadow_evaluations`.

- (a) Wystarczy równość dla II-Plus jak dziś: sprawdza, że poza budżetem nie ma zapytań niezaliczonych do cieni;
  przy 0 cieniach to tylko brak nadwyżki.
- (b) Dla II-Plus potrzebna atrapa, na której cień faktycznie działa (≥ 1 ewaluacja cieniowa), żeby rozliczenie
  cieni było sprawdzone także na drodze II-Plus (wartości domen → indeksy adaptera).

**W testach:** (a) — `test_W_H9r26_queries_equal_evaluations_plus_shadow` bez strażnika „> 0 cieni” dla II-Plus.
Dla (b) potrzebuję wskazania, z jakiego powodu na II-Plus nie ma odpowiedzi z pamięci (atrapa czy właściwość metody).

# Runda G4d-13 (2026-11-29)

Rozstrzygnięte w rundzie 27 (`g4/v006-g4-answers.md`, poprawka §13.18): Q3-49 — nowa własność = W-H10, testy
`test_W_H10_*`; Q3-50 — (a), równość zostaje, dopisek w COVERAGE_3.md. Nowych niejasności brak.

# Runda R9-1 (2026-11-29) — W-D23 (I-D26) i część potoku W-D24 (I-D27), `implementation/experiments/tests/v006/test_v006_r9.py`

Źródła: §13.19, §13.11, §13.3 / §13.6; rejestr G1 R9-A–R9-F, A4, A8-I, R7-A.

## Q3-51 — wywołanie sterownika pomiaru bazy `scripts/v006_measure_nb201_base.py`

**Miejsce:** §13.19 I-D26 podaje tryby `calibrate` / `measure`, wyjścia i odmowy, ale nie podaje wywołania ani
sposobu podania atrap substratów, katalogu wyjścia i repo (`source_commit`).

- (a) `main(argv) -> int`, `argv = ["calibrate"]` / `["measure"]`; atrybuty modułu czytane w chwili wywołania:
  `NB201SourceSubstrate` (fabryka `(dataset, seed=…)`), `BASE_DIR` (wszystkie wyjścia, także bazy pilotażowe
  `base_strengths_path(instance, root=BASE_DIR)`), `REPO_ROOT`; źródła z `graph.NB201_SOURCES` w chwili wywołania;
  odmowa = `ValueError` z `main`; `n_kal = None` → kod ≠ 0 (zwrot albo `SystemExit`).
- (b) Funkcje jak `build_source_front` (§13.10, §13.12): `calibrate(*, substrate=None, base_dir=BASE_DIR,
  repo=REPO_ROOT) -> Path`, `measure(*, substrate=None, base_dir=BASE_DIR, repo=REPO_ROOT) -> dict`, `main` tylko
  jako cienka nakładka z kodem wyjścia.

**W testach:** (a) — wszystkie testy sterownika (19) z `needs_clarification("Q3-51")`. Instancja spoza źródeł:
podmieniam `graph.NB201_SOURCES` (i nazwę w module skryptu, jeśli zaimportowana) na (`NB201/cifar100`,
`NB201/cifar10-valid`). Ważne dla bezpieczeństwa: w (a) testy podmieniają też `run_experiment_v006.BASE_DIR`, ale
domyślny `root` funkcji `base_strengths_path` jest związany przy definicji — skrypt, który nie poda `root=`, zapisze
bazy pilotażowe do prawdziwego `results/v006/base`. Proszę o wskazanie, którą wersję implementuje I2.

## Q3-52 — pola manifestu `stages.check_targets_manifest(m)`

**Miejsce:** §13.19 I-D27: „przyjmuje wyłącznie: metoda `v005_p3_canonical`, instancje = 2 źródła NB201, seedy
182–211, b = 350” — bez nazw pól.

- (a) `{"method": str, "instances": [2 źródła], "seeds": [182…211], "b": 350}`; brak pola → `ValueError`.
- (b) Pola manifestu A11 (`item: "TGT"`, `arms` jako lista, `instances`, `seeds`, `b`, `stage`, `code_hash`), jak
  `check_manifest`.

**W testach:** (a) — 20 testów strażnika (akceptacja, 15 odstępstw, 4 braki pól) + test zgodności planu ze strażnikiem,
z `needs_clarification("Q3-52")`. Instancje w kolejności `graph.NB201_SOURCES`, seedy rosnąco; czy inna kolejność ma
przechodzić — nie testuję.

## Q3-53 — nazwa pozycji w run roocie: `TGT` czy `tgt`

**Miejsce:** §13.19 „run root `<commit>-TGT`”, `item: TGT`. Obserwacja z przebiegu (kodu nie czytałem):
`run_root_for(commit=…, item="TGT")` → `ValueError: item 'TGT' has no run root of its own; expected one of ('ex1',
'ex2', 'ex4', 'ex5', 'ex6', 'n4', 'n5')` — pozostałe pozycje małymi literami.

- (a) Dosłownie `item="TGT"` → `<commit>-TGT`.
- (b) `item="tgt"` → `<commit>-tgt` (konwencja istniejących pozycji); `TGT` tylko w polu `item` konfiguracji.

**W testach:** (a) — `test_W_D24_targets_run_root_commit_tgt` z `needs_clarification("Q3-53")`.

## Q3-54 — wywołanie skryptu celów `scripts/v006_nb201_targets.py`

**Miejsce:** §13.19 I-D27 podaje kroki i plik wyjścia, bez wywołania, źródła plików runów i katalogu frontów.

- (a) `build_nb201_targets(run_root, *, front_dir, out_dir, repo) -> Path`; pliki runów = pliki `persist_run`
  (`*.json`, rekurencyjnie) pod `run_root` (pola `search_space`, `seed`); `front_dir` przekazywany do
  `check_front_for_hash` i `indicator_traces(…, front_dir=…)`; plik `out_dir / "targets__NB201_sources.json"`.
- (b) `main(argv)` z run rootem `<commit>-TGT` liczonym z HEAD i stałymi katalogami (`FRONT_DIR`, `results/v006/targets`).

**W testach:** (a) — 6 testów skryptu celów z `needs_clarification("Q3-54")`. `"front_sha256"`: przyjmuję mapę albo
listę dwóch sum; „ValueError z nazwą” = nazwa konfiguracji przestrzeni albo instancji w komunikacie.

## Q3-55 — zakres „niezatwierdzonych zmian w `implementation/`”, bez markera

**Miejsce:** I-D26 „Niezatwierdzone zmiany w `implementation/` → odmowa (`source_commit` bez `-dirty`, jak strażnik
frontów §13.11)”; `source_commit` z §13.11 obejmuje tylko `implementation/lib`, `experiments/scripts`, `analysis_v005`,
`analysis_v006`.

- (a) Zakres §13.11 — zmiana np. w `implementation/experiments/configs/` nie blokuje.
- (b) Cały `implementation/` — blokuje także konfiguracje i testy.

**W testach:** tylko zmiana w `implementation/lib` (odmowa w obu czytaniach); przypadku spornego nie testuję.

**Koszt testów:** test `calibrate` liczy prawdziwe `calibrate_n` dwa razy (skrypt + odniesienie) na pełnej przestrzeni
NB201 z 64 kontekstami; czasu nie da się zmierzyć przed implementacją — może przekroczyć ~30 s na plik.

# Runda R9-2 (2026-11-29) — `test_v006_r9.py` po odpowiedziach rundy 33 (§13.20)

Rozstrzygnięte w rundzie 33: Q3-51 (b) — testy przerobione na `calibrate_nb201` / `measure_nb201(*, substrates, out_dir,
repo)`, `main` po jednym teście na tryb; Q3-52 (a), Q3-54 (a) — markery zdjęte; Q3-53 — `<commit>-tgt`, `"tgt"`
w `RUN_ROOT_ITEMS`; Q3-55 (a) — `-dirty` tylko w `FRONT_CODE_DIRS`, dodany przypadek „zmiana poza nimi → brak odmowy”.

## Q3-56 — instancja spoza źródeł NB201 przy `substrates` podanym przez wywołującego

**Miejsce:** §13.19 I-D26 „zawsze oba źródła `graph.NB201_SOURCES`”, odmowa instancji spoza źródeł (W-D23); §13.20:
`substrates = {ds: (rep 777, rep 888)}` (klucz = nazwa zbioru, jak `NB201SourceSubstrate(ds, …)`). Wariant (b) Q3-51
usuwa podmianę `graph.NB201_SOURCES`; jedyną drogą „instancji spoza źródeł” w teście zostaje klucz `substrates`.

- (a) Klucze `substrates` muszą być dokładnie zbiorami `graph.NB201_SOURCES` (`cifar100`, `ImageNet16-120`); klucz
  spoza nich (np. `cifar10-valid`) albo brak źródła → `ValueError` przed pierwszym zapytaniem.
- (b) Sterownik bierze z `substrates` tylko klucze źródeł i ignoruje pozostałe; brak źródła → błąd; odmowa instancji
  spoza źródeł dotyczy wyłącznie listy `graph.NB201_SOURCES` (dziś nie do wywołania z zewnątrz).

**W testach:** (a) — `test_W_D23_instance_outside_nb201_sources_refused_without_queries` (calibrate, measure) z
`needs_clarification("Q3-56")`: `{cifar100, cifar10-valid}` → `ValueError`, 0 zapytań, brak nowych plików.

# Runda R9-3 (2026-11-29)

Rozstrzygnięte w rundzie 34 (`g4/v006-g4-answers.md`, dopisek §13.20): Q3-56 — **(a)**, klucze `substrates` dokładnie
{`cifar100`, `ImageNet16-120`}; inny albo brakujący → `ValueError` przed zapytaniem. Markery zdjęte z 2 testów, treść
testów bez zmian. Nowych niejasności brak.

# Runda R9-4 (2026-11-30) — §13.21, runda 35

Rozstrzygnięte: I2-29–I2-34 (runda 35, §13.21, rejestr R9-I). I2-32 był błędem testu autora testów 3 (jedna atrapa frontu
dla obu źródeł). R9-I zastępuje odpowiedź Q3-23 (dosłowny `git diff` względem HEAD). Nowych niejasności brak.

Dwa odczytania przyjęte bez pytania (do sprzeciwu autora kart): „przed odczytem śladów” (I2-33 pkt 4) = żaden plik runu
ani frontu nie jest otwarty; `quarantine/` (I2-31) = `<run root>/quarantine/` (tylko bezpośrednio pod run rootem).

# Runda R11-1 (2026-11-30) — §13.22, R11, runda 42

## Q3-57 — σ w `calibrate_c_quantile` sterownika NB201

**Miejsce:** §13.22 I-D31 (`sigma` jest argumentem), I-D35 (nie mówi, jakie σ podaje sterownik); I-D25 (σ_k =
`sigma_estimate` na konfiguracjach przebiegu D bez filtra) jest w części o kalibracji c zastąpione.

- (a) σ_k z tego samego przebiegu D co w `measure_source` (pole `sigma` wyniku), więc c i filtr B mają jedną skalę.
- (b) σ_k liczone osobno (np. tylko na kontekstach albo na całej siatce).

**W testach:** (a), `test_W_D28_sigma_of_c_equals_sigma_of_d` (tolerancja względna 1e-12).

## Q3-58 — `"c_quantile"` w pliku `measure__NB201__<dataset>.json`

- (a) Rząd kwantyla `C_QUANTILE` = 0,99 (liczba).
- (b) Wartość kwantyla q przed zaokrągleniem, per cel. `calibrate_c_quantile` zwraca tylko c, więc (b) wymaga osobnego
  rachunku albo zmiany sygnatury.

**W testach:** (a), `test_W_D28_file_c_quantile`.

## Q3-59 — `"n_noise_cases"`

- (a) Mapa per cel {k: liczba przypadków, które weszły do kwantyla (ze zmianą znaku, I-D31 krok 2)}.
- (b) Liczba wszystkich poprawnych przypadków szumu, także bez zmiany znaku.
- (c) Jedna liczba dla obu celów.

Dla (a) i (b): skąd sterownik bierze liczbę, skoro `calibrate_c_quantile` zwraca tylko `float`?
**W testach:** (a), `test_W_D28_file_n_noise_cases` (liczone niezależnie).

## Q3-60 — `budget_gpu_h` typu `float` w `n_contexts_nhb`

**Miejsce:** I-D36 „w ułamkach dokładnych”.

- (a) Liczba dziesiętna z manifestu: 0,3 = 3/10 (`Fraction(str(x))`); koszt równy budżetowi mieści się (SP2).
- (b) Dokładna wartość binarna `float` (`Fraction(x)`): 0,3 < 3/10, więc na progu n jest o 1 mniejsze.

**W testach:** (a), `test_W_D29_decimal_budget` (0,3; 2,3; 10,7). Pozostałe testy W-D29 mają budżety całkowite.

## Q3-61 — `context_seed` przy kontekstach `pair_contexts` (bez testu)

`measure_source` wymaga `context_seed` (§13.8, Q1-50), a `pair_contexts` nie losuje i `BASE_CONTEXT_SEED` jest usunięte.
(a) `context_seed=None`; (b) argument opcjonalny / pominięty. Dotyczy też postaci mapy `n_contexts` w JSON (klucze-pary).
Testy nie sprawdzają żadnej z tych form.

**Odczytanie przyjęte bez pytania:** odmowa `main(["calibrate"])` = wyjątek `ValueError`, `SystemExit` z kodem ≠ 0 albo
zwrócony kod ≠ 0.

# Runda R11-2 (2026-11-30) — odpowiedzi autora na Q3-57–Q3-61

Decyzje autora 2026-11-30; przy sprzeczności z §13.22 obowiązują one. Wszystkie pytania zamknięte:

- **Q3-57 — (a):** σ_k dla `calibrate_c_quantile` z tego samego przebiegu D. Marker zdjęty.
- **Q3-58 — (a):** `"c_quantile"` = 0,99. Marker zdjęty.
- **Q3-59:** pole `"n_noise_cases"` usunięte; `test_W_D28_file_n_noise_cases` usunięty.
- **Q3-60 — (a):** `budget_gpu_h` jako liczba dziesiętna (`Fraction(str(x))`). Marker zdjęty.
- **Q3-61 — (a):** przy kontekstach `pair_contexts` `context_seed = None`, `n_contexts` = lista `[[i, j, liczba], ...]`
  posortowana po (i, j). Nowy test `test_W_D28_file_context_seed_and_n_contexts`.
- Odmowa `main(["calibrate"])`: odczytanie z rundy R11-1 przyjęte.

Nowych niejasności brak. Markerów `needs_clarification` w testach sesji 3: 0.

# Runda R13-1 (2026-11-30) — §13.23, §13.24

## Q3-62 — sygnatury `save_oracle_strengths` / `load_oracle_strengths`

**Miejsce:** §13.23 I-D38 podaje nazwy i pola pliku, nie argumenty.

- (a) `save_oracle_strengths(base_strengths, path, *, target, q_star, manifest)` i `load_oracle_strengths(path, *, target)` — wzór
  I-B6; klucze sił 0 / 1.
- (b) `save_oracle_strengths(wynik measure_oracle, path, *, q_star)`.

**W testach:** (a), przez `_save_oracle` (jedno miejsce). `load_oracle_strengths` nie jest wołane wprost. Do uzgodnienia z testami
W-D31. Osobno: czy `load_oracle_strengths` odmawia pliku innego celu (testy: tak, wg W-C2)?

## Q3-63 — skąd `run_single_v006` bierze plik oracle

**Miejsce:** I-D38 (`results/v006/oracle/oracle__<instancja>.json`), I-D39 (`_strengths_file`); brak punktu podstawienia katalogu.

- (a) argument `run_single_v006(..., oracle_dir=None)` i stała `ORACLE_DIR`.
- (b) katalog `oracle` obok `base_dir` (`base_dir.parent / "oracle"`).

`<instancja>` w nazwie: kodowanie §12.1 (`oracle__NB201__cifar100.json`).
**W testach:** plik leży w `<tmp>/oracle/` obok `<tmp>/base`; `oracle_dir` podany, jeśli istnieje; `ORACLE_DIR` podmienione, jeśli
istnieje. Testy przechodzą przy (a) i (b).

## Q3-64 — dwa istniejące testy sprzeczne z §13.24 (poza listą plików tej rundy)

1. `test_v006_harness.py::test_W_H1_v006_kinds_go_through_build_v006_method`: każdy `method` z `configs/methods/v006_*.yaml` musi być
   w `V006_METHODS`; I-D41 mówi „obok `V006_METHODS`” i każe nazwać plik `v006_p3net_gate_q.yaml`.
   (a) bramka poza `V006_METHODS`; W-H1 wyłącza `v006_p3net_gate_q`. (b) bramka w `V006_METHODS`.
2. `test_v006_g4d_r17.py::test_I2_22_nb201_source_configs_enumerated`: dokładnie 12 konfiguracji źródeł NB201 i żadna inna; `q3cost__*`
   (I-D43) to dwie nowe → 14, a `_nb201_source_cfg_files` musi objąć `q3cost__*` (wtedy `test_I2_22_source_seed_null` + 2 przypadki).
   Czy `q3cost__*` są w `configs/search_spaces/` (testy: tak)?

**W testach:** (a), `test_W_D34_gate_kind_is_not_a_track_g_kind`; obu plików nie zmieniono (zlecenie wymienia tylko `test_v006_r13.py`
i `test_v006_r9.py`). Bez zmiany oba testy będą czerwone po implementacji wg (a).

## Q3-65 — nazwy przestrzeni i run root planu `v006-q3-spaces9.yaml`

- (a) `search_spaces` z `v005.yaml` (`*_v005`, jak rekordy `c674c91e`). (b) `*_v006` tych samych instancji.

Run root: I-D42 podaje `<commit>-q3` przy planie II-Plus; czy `spaces9` ma ten sam run root? `v005.yaml:9` (za §11.3): jeden plik =
jeden plan = jeden run root, więc przy wspólnym commicie kolidują manifesty.
**W testach:** (a), `test_W_D35_spaces9_are_v005_search_spaces`; run root tylko `run_root_for(item="q3")`.

## Q3-66 — Q3COST: pola manifestu, raport, `run_item`, plan

- Manifest: (a) `method`, `instances`, `seeds`, `b` jak `check_targets_manifest` (Q3-52); (b) inne nazwy.
- Raport: (a) `closed_report("Q3COST", values, log_path=…)`; (b) osobna funkcja.
- Strażnik pojedynczego runu: (a) `item: Q3COST` w `q3cost__*`, `run_item` → `("Q3COST", None)` albo `ValueError` (wzór I2-30);
  (b) tylko manifest.
- Plan potoku dla 6 runów i run root: §13.24 ich nie nazywa (bez testu).

**W testach:** wszędzie (a).

## Q3-67 — nazwa pola z liczbą przeuczeń surogatu

**Miejsce:** I-D44. `stop_reason` i `evaluations_used` testowane w `"v006"` (§13.9). (a) `"v006"["surrogate_fits"]` = liczba dopasowań w
runie (= zdarzenia `surrogate_fit`, W-Q9); (b) inna nazwa albo miejsce (`diagnostics`).
**W testach:** (a), `test_W_D37_surrogate_refits_recorded`.

## Q3-68 — gdzie liczona jest awaria runu (bez testu)

I-D44 / W-D37 „nie jest liczony jako awaria”: interfejs nie nazywa funkcji, która liczy awarie (pole `failures` raportu Q3COST, status
punktu w potoku, kwarantanna, wznowienie krótkiego runu). Testy sprawdzają: brak wyjątku, zapis przez `persist_run_v006`, format.
Proszę o nazwę funkcji albo o regułę (awaria = wyjątek / brak pliku).

**Odczytania przyjęte bez pytania (do sprzeciwu):** „każde inne ramię odmawia” = ramiona grafowe (V0, V0-v005-order i MO-LS pliku sił
nie czytają, W-H3); „plan N-5 bajtowo” = sha256 przy CRLF (kopia robocza) albo LF; II-Plus: komórka niepoprawna = reguła ścieżki
G0-6 / Validity #33 na `CELL_EDGES`; `exploration_collapse` w teście symulowany pustą propozycją i atrybutem `stop_reason`.

# Runda R13-2 (2026-12-01) — odpowiedzi autora na Q3-62–Q3-68

Wszystkie pytania zamknięte, markery zdjęte:

- **Q3-62 — (a):** `save_oracle_strengths(base_strengths, path, *, target, q_star, manifest)`; `load_oracle_strengths(path, *, target)`
  → `{"base_strengths", "q_star"}`.
- **Q3-63 — (a):** `run_single_v006(..., oracle_dir=None)` → `ORACLE_DIR` = `results/v006/oracle`. Wariant (b) usunięty z testów.
- **Q3-64:** 1 — (a), wyjątek `v006_p3net_gate_q.yaml` w teście W-H1; 2 — dokładnie 14 konfiguracji źródeł NB201.
- **Q3-65 — (a):** `*_v005`; run root `<commit>-q3s9`.
- **Q3-66:** pola manifestu i `closed_report` — (a); run root `<commit>-q3cost`.
- **Q3-67 — (a):** `"v006"["surrogate_fits"]`.
- **Q3-68:** awaria = wyjątek potoku; `exploration_collapse` nim nie jest.
- **I2-35:** pole `"n_kal"` w `measure__NB201__<dataset>.json` nie występuje.

Odczytania przyjęte bez pytania (do sprzeciwu): `item: Q3COST` i `run_item` wg wzoru I2-30 (odpowiedź Q3-66 go nie wymienia);
`ORACLE_DIR` w `scripts/run_experiment_v006.py` obok `BASE_DIR`; plan potoku dla Q3COST nadal nienazwany (bez testu).
Nowych pytań brak.

# Runda R13-3 (2026-12-01) — I2-36, I2-37

- **I2-37:** błąd testu autora testów 3: nadpisanie pola `instance` trafiało w parametr wyboru pliku. Poprawione (`_q3c_cfg(source=…)`).
- **I2-36 (b), decyzja autora 2026-12-01:** rekord bramki ma `gate_passed`, `gate_rejected`, `gate_real_evaluations`, `alpha_trace`.

Odczytania przyjęte bez pytania (do sprzeciwu): pola leżą bezpośrednio w `"v006"`; krok z bramką = `cluster_step` z
`gate_passed` ≠ `None` (I-G2); iteracja = zdarzenie `iteration` (I-G3, także przerwana budżetem). Nowych pytań brak.
