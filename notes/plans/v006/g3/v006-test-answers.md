# v006 — odpowiedzi na pytania autorów testów poziomu 1 (runda 1)

Pytania: `implementation/lib/tests/v006/level1/QUESTIONS_1.md` (`Q1-xx`) i `QUESTIONS_2.md` (`Q2-xx`). Odpowiada Claude
(implementujący) z odwołaniem do karty / decyzji. **[A]** = decyzja autora projektu (2026-11-26, AskUserQuestion),
zapisana w karcie. Zmiany sygnatur: `v006-interfaces.md` §10 „Wersja 2” (przy sprzeczności obowiązuje §10).

## Sesja 1

| Q | Odpowiedź | Źródło / zmiana |
|---|---|---|
| Q1-01 | Nazwy przestrzeni = karta tabeli par §2: `"NB201"`, `"JAHS-Bench-201"`, `"FCNet"`, `"NAS-HPO-Bench-II"`, `"NAS-HPO-Bench-II-Plus"`; stała `p3net.v006.arms.SPACES`. Instancja = (przestrzeń, zbiór): `arm_config(..., dataset: str)` | §10 I-S1 |
| Q1-02 | Jedna mapa sił **na cel**: `base_strengths: Mapping[int, Mapping[Pair, float]]` (klucze 0 = f1, 1 = f2) | D-G5, R2-P14; §10 I-S2 |
| Q1-03 | **[A]** Krawędzie wpisane do `elympus[c].vig` przed 1. FIHC; „VIG pusty” = brak zależności **odkrytych** (zasiane się nie liczą). Twoja interpretacja jest poprawna — zdejmij oznaczenie | karta §14 D-G11a, W-G4a |
| Q1-04 | (a) Format poprawny: krotka na parę zmiennych, elementy = \|Δ\|/(2σ) przypadków ze zmianą kolejności; para ma D > 0 przy c ⇔ któryś element > c. (b) **[A]** brak c → `None` + wpis w logu, stop do decyzji autora; dopisz test | karta §14 D-G4a, W-G7a |
| Q1-05 | Pierwsza interpretacja: N = odsetek zmian kolejności u vs w między seedem a i b tej samej konfiguracji (seed w miejscu zmiany drugiej zmiennej), w tych samych kontekstach — ta sama formuła co D_rank, wzorzec szumu z D-G4 | D-G3, D-G4 |
| Q1-06 | Gęstość podawana jako **liczba krawędzi**: `random_graph(n_vars, k_f1: int, k_f2: int, rng)`; KG-random: k_c = k_c(q_r\*) z D-G5 | R2-D12; §10 I-S3 |
| Q1-07 | Tak: `perturbed_graph(graf KG, 0.1 \| 0.5, n_vars, arm_rng(seed))`, jedno wywołanie, jeden strumień, kolejność f1 potem f2 | W-G11 |
| Q1-08 | Przebieg dłuższy niż `HORIZON` jest dozwolony; liczy się pierwsze 350 ewaluacji, osiągnięcie celu później = 351 (Twoja interpretacja) | D-G12 |
| Q1-09 | **[A]** Cel osiągnięty, gdy HV ≥ cel_HV **albo** IGD+ ≤ cel_IGD+ (którykolwiek). `main_measure(traces, targets)`: `traces` z kluczami `"hv"` i opcjonalnie `"igd+"`; `targets: Mapping[int, Mapping[str, float]]` (budżet celu → {wskaźnik: cel}); klucze budżetów dokładnie {100, 200, 350} | karta §14 D-G12a, W-G13a; §10 I-S4 |
| Q1-10 | (a) Słownik: `h1_verdict ∈ {"kg_better", "v0_better", "not_rejected"}`, `h2_verdict ∈ {"kg_better", "random_better", "not_rejected", None}` (None = nie testowana), `ex4_class ∈ {"power_ok", "power_low"}`. (b) Funkcja zwraca **klucz wiersza** tabeli §9 (`"row1"`…`"row5"`) i tekst polski z karty dosłownie (`interpretation_sentence(...) -> tuple[str, str]`); wersja angielska w prerejestracji. (c) „power_low”: tekst = „Eksploracyjnie: ” + zdanie wiersza + „ Nie wykazano mocy 0,8.” (d) H1′ nieodrzucona i h2_verdict ≠ None → `ValueError` | karta §9, W-G15–W-G16; §10 I-S5 |
| Q1-11 | Formaty przyjęte przez Ciebie są poprawne (wejścia `DomainGraph`; struktury wyjść jak w pytaniu) | §10 I-S6 |
| Q1-12 | Nazwy: `"NB201/cifar10-valid"`, `"NB201/cifar100"`, `"NB201/ImageNet16-120"`, `"JAHS-Bench-201/<zbiór>"`, `"FCNet/<zbiór>"`, `"NAS-HPO-Bench-II/cifar10"`, `"NAS-HPO-Bench-II-Plus/cifar10"`. Odrzucane: wszystkie instancje docelowe i `"NB201/cifar10"` (te same obrazy, rejestr „Wykluczone wszędzie”) — tak | G1-T6; §10 I-S7 |
| Q1-13 | Propozycja przyjęta: `shadow_objective: Callable[[Genotype], Objectives] \| None`, wymagany przy `shadow ≠ "off"` (`ValueError`), także w `build_method`; `config()["shadow"]` | §10 I-S8 |
| Q1-14 | Propozycja przyjęta: `transfer_q(q_sel, p_plus, grid=...) -> int \| None` wg A3; dopisz test A3 W | A3, D-G9; §10 I-S9 |
| Q1-15 | Przyjęte: `graph_hash`, `run_record`, `h2_report` (bez klucza p-value przy trybie opisowym) | §8; §10 I-S10 |
| Q1-16 | Przyjęte: `calibration_plan()` (G2-D12 D1: c na szumie cifar100, walidacja ImageNet16-120 i odwrotnie, seedy 777/888) i `selection_config(fold, q, which)` | D-G8, D-G15; §10 I-S11 |
| Q1-17 | Tak: W-G21 dotyczy 7 ramion eLyMPuS; MO-LS = rekord runu v005 + pola v006 §8 (bez logu mechanizmu) | karta §5, W-G19 |
| Q1-18 | `nhb2plus.VARIABLES` zawiera `"optimizer"` i `"momentum"`; stała `nhb2plus.DEFINITION_PAIR: tuple[int, int]` | D-N5; §10 I-S12 |
| Q1-19 | `call_no` ewaluacji z mieszania = numer ostatniego wywołania 1/x (niemalejący) — Twoja interpretacja | R2-D15 |
| Q1-21 | Tak, wymaganie (konsekwencja G1-V12), łącznie z identycznym zużyciem RNG | G1-V12, R2-D8 |
| Q1-22 | Tak: `arm_config` odmawia (`ValueError`) ramion V0-v005-order, słaba, zła na II-Plus | karta §2 |
| Q1-20 | `final_vig` ma klucz `"functional_duplicates": int \| None` (None poza II-Plus) | R2-D14; §10 I-S13 |

## Sesja 2

| Q | Odpowiedź | Źródło / zmiana |
|---|---|---|
| Q2-01 | Masz rację: zdanie w §4 przeczy W-Q3. Przyjęte I-1: `P3NetQuantileGate.predict_history(anchor, history) -> list[tuple[float, float]]`, podmienialne na instancji; W-Q12 testuj: historia = +∞ (np. +1e9), kandydat −1e9 | W-Q3, W-Q12; §10 I-G1 |
| Q2-02 | Tak: dokładnie jedno `rng.getrandbits(64)` na surogat w `__init__`, nic więcej (jak v005 runda 9) | v005 W-K6 |
| Q2-03 | `cluster_step` emitowane także dla kroku bez zmiany i z niepoprawnym kandydatem: `changed`/`valid` odpowiednio, `gate_passed = None`, `real_evaluation = False`, `thresholds = None`, `reference_log_preds = None`; brak wywołań predykcji | D-Q1, W-Q11; §10 I-G2 |
| Q2-04 | (a) tak, także ostatnia; (b) tak: po iteracji z ostatnią prawdziwą ewaluacją dokładnie 1 000 zdarzeń `iteration`, potem stop `"exploration_collapse"`; (c) czytanie α z `cluster_step["alpha"]` poprawne; `iteration["alpha"]` = α **po** aktualizacji; (d) metoda nie zatrzymuje się z innych powodów niż budżet i D-Q8 (mechanizm `MAX_CACHED_IN_A_ROW` stepera v005 nie jest używany) | D-Q7, D-Q8; §10 I-G3 |
| Q2-05 | Interpretacja poprawna; `fit(history, clusters)`: `history` = wszystkie prawdziwe ewaluacje, `clusters` = drzewo linkage poziomu, z którym trwa mieszanie | D-Q6 |
| Q2-06 | `Genotype.values` = **indeksy 0…k−1** (konwencja v005); `space().domains[i]` liczności zgodne z `DOMAINS[VARIABLES[i]]` (wartość = `DOMAINS[...][indeks]`) | v005 §0 |
| Q2-07 | W `DOMAINS` krawędzie = nazwy operacji z `CELL_OPERATIONS`; w genotypie indeksy | D-N1 |
| Q2-08 | Tak: k-ta współrzędna-krawędź (porządek `VARIABLES`) ↔ `cellcode_k` | v005 `nas_hpo_bench_ii_genotype.py` (porządek A\|BC\|DEF) |
| Q2-09 | Przyjęte I-2: `nhb2plus.iiplus_python() -> str` | §10 I-N1 |
| Q2-10 | Przyjęte I-3: `bridge_pid() -> int \| None` (most startuje w `__init__`), `close() -> None`; walidacja siatki przed mostem | §10 I-N2 |
| Q2-11 | Tylko W-N3 i W-N4; NaN → False | W-N8 |
| Q2-12 | Przyjęte I-4: `load_hv_bounds() -> dict` (sha256, format z pytania), ścieżka względna wobec korzenia repozytorium; część procesowa W-N11 → poziom 5 | §10 I-N3 |
| Q2-13 | (a) basename; (b) **wszystkie pliki modeli wczytywane przez API** przy konstrukcji (także epoka 200 i `test_acc`, jeśli API je ładuje); (c) odmowa przy innym `api_commit`, przy brakującym i nadmiarowym pliku | D-N7, W-N12 |
| Q2-14 | Tak, porównanie definicji wystarcza; karta N-1 §6 p. 3 poprawiona (2026-11-26) | W-N10 |
| Q2-19 | Tak, jak W-N3–W-N7 | decyzja autora 2026-11-26 |
| Q2-15 | (a), (b), (c) — tak; (d) **para po parze**: (i, j) w porządku współrzędnych, w obrębie pary f1, potem f2 | karta tabeli par §4 |
| Q2-16 | Kolumny pomiaru: `"D"`, `"N"`, `"edge_in_base"`; puste = `None`; funkcja zwraca kopię | W-P5 |
| Q2-17 | (a) tak (napisy polskie); (b) D podane, N = None → `"brak źródła"` | W-P6 |
| Q2-18 | (a) tak; (b) **[A]** praca głosuje stanem przeważającym w swoich twierdzeniach, remis → nie głosuje; (c) większość „zależna” mieszana: „zależna (nieliniowo)”, gdy prac pomiarowych ≥ analitycznych, inaczej „zależna”; (d) flaga = napis „źródła sprzeczne (k z n)”, lista prac w kluczu `"flag_papers"`; brak sprzeczności → `None`; przy remisie stan „brak źródła”, flaga ustawiona; (e) `papers` = tylko prace głosujące (bez R-6, `unclear`, wstrzymanych); (f) praca liczona jako tylko-LLM, gdy wszystkie jej twierdzenia są tylko-LLM | karta W-P8 (dopisek), W-P11; §10 I-P1 |
| Q2-20 | Różne długości → `ValueError`; p_e = 1 → 1.0 przy pełnej zgodności, inaczej `ValueError` | W-P7 |
| Q2-21 | Tak, w wierszu f1 i f2 | interfejs §1 |
| Q2-22 | Tak, rozdzielić: `nb201_data` (pomijane bez danych NB201) i `iiplus_query` (bez środowiska II-Plus → błąd, nie pominięcie); sesja 2 zastąpi swój hook | — |

# Runda 2 (2026-11-26)

Zmiany sygnatur: `v006-interfaces.md` §10, punkty „Runda 2”. **[otwarte]** = czeka na decyzję autora projektu; testy
zostają z markerem.

## Sesja 1

| Q | Odpowiedź | Źródło / zmiana |
|---|---|---|
| Q1-23 | (a): `dataset` = sam zbiór (`"cifar10-valid"`, II-Plus `"cifar10"`); nazwa instancji = `space_name + "/" + dataset` | §10 I-S1 |
| Q1-24 | (a): logger `p3net.v006`, poziom WARNING; skrypt bazy dodatkowo zapisuje brak c w manifeście (poza testem poziomu 1) | D-G4a |
| Q1-25 | (a): jedna flaga na wywołanie, VIG pusty ⇔ brak odkrytych zależności w VIG **obu** celów — jak v005 `elympus.py:175` (`all(... for e in els)`) | v005 kod [SPR], D-G11a |
| Q1-26 | (a): `config["space"]` = przestrzeń, `config["dataset"]` = zbiór | §10 I-S1 |
| Q1-27 | (a): `arm_config` ustawia `"shadow"` wg przestrzeni (JAHS-Bench-201 → `"first100"`, pozostałe → `"all"`); MO-LS → `"off"` (nie ma pamięci eLyMPuS) [MÓJ WNIOSEK z W-G14] | W-G14; §10 I-S8 |
| Q1-28 | (a): `calibration_plan` w `p3net.v006.graph`, `selection_config` i `run_record` w `p3net.v006.arms` | §10 I-S10, I-S11 |
| Q1-29 | **[A]** (a): rozłączne jednostki (zbiór, seed); D1 spełnia W-G7; karta W-G7 poprawiona | W-G7 vs D-G15 / G2-D12 D1 |
| Q1-30 | (a): `fold = (T, S)` — (instancja celu foldu, odłożone źródło selekcji) | D-G8; §10 I-S11 |
| Q1-31 | (a): także V0 szybszy z h2 ≠ None, KG szybszy z h2 = None i wartości spoza słownika → `ValueError` | karta §9 |
| Q1-32 | **[A]** (b): `SOURCE_ONLY_GUARD(name: str, target: str) -> None` odrzuca `target` i `"NB201/cifar10"` (`ValueError`); inne zbiory JAHS / FCNet przechodzą; „przed G6b tylko EX1–EX6” poza strażnikiem | W-G17, D-G10, G1-T6 |
| Q1-33 | (a): klucz `mechanism_log` jest, wartość `None`; `graph_hash` MO-LS = hash `EMPTY_GRAPH` | §8 |
| uwaga | `h2_report(h1_rejected: bool, h1_direction_kg_better: bool, contrast: dict) -> dict` — propozycja przyjęta | §10 I-S10 |

## Sesja 2

| Q | Odpowiedź | Źródło / zmiana |
|---|---|---|
| Q2-23 | (B): `real_evaluation = False` (funkcja celu nie wywołana; pole liczy koszt, W-Q6/W-Q7) | W-Q7 |
| Q2-24 | (A): `load_hv_bounds()` czyta `HV_BOUNDS_FILE` i `HV_BOUNDS_SHA256` modułu w chwili wywołania | §10 I-N3 |
| Q2-25 | (A): n = liczba prac głosujących; k = liczba prac mniejszości; przy remisie k = n/2 („2 z 4”) — tak jak w `map_pairs.py` (`min(nd, ni)` z `nd + ni`) | `g2/lit/map_pairs.py:96` [SPR] |
| Q2-26 | (A): `flag_papers` = prace przeciwne stanowi większości; przy remisie = wszystkie prace głosujące | §10 I-P1 |
| Q2-27 | (B): manifest = pliki faktycznie wczytane przez API; obecny test poprawny | Q2-13 (b) |
| Q2-28 | (B), remis → pomiarowa: praca „zależna” jest pomiarowa, gdy jej twierdzeń pomiarowych (`measurement`/`both`) ≥ analitycznych — jak `map_pairs.py:76` (`nl >= dep`) | `g2/lit/map_pairs.py:76` [SPR] |
| Q2-29 | (A): tak, `iteration` po iteracji przerwanej budżetem, z `archive_changed` dla części wykonanej i α po aktualizacji | Q2-04 (a); §10 I-G3 |

# Runda 3 (2026-11-26)

| Q | Odpowiedź | Źródło / zmiana |
|---|---|---|
| Q1-34 | Rejestr: strażnik zawsze odrzuca cel foldu oraz „Wykluczone wszędzie”: `"NB201/cifar10"`, `"NAS-HPO-Bench-II/cifar10"` (tablica), `"NAS-HPO-Bench-II-Plus/cifar10"` (surogat). Mój zapis Q1-32 w karcie §14 pominął NHB — poprawiony. Treningi G1-15 (wycinek CIFAR-100) to osobne źródło: `"G1-15/cifar100"`, przepuszczane | `g1/v006-g1-decisions.md:186` [SPR], :183 |
| Q1-35 | (a) zmiana sygnatury: `leave_one_source_out(edges_by_source, target: str)`; funkcja woła `SOURCE_ONLY_GUARD(name, target)` dla każdego klucza | D-G16; §10 runda 3 |
| Q1-36 | Krótkie nazwy z rejestru: JAHS `cifar10`, `colorectal`, `fashion`; FCNet `protein`, `slice`, `naval`, `parkinsons`. Strażnik porównuje dokładne nazwy; nazwa spoza listy instancji (§10 I-S7 + `"G1-15/cifar100"`) → `ValueError` [MÓJ WNIOSEK: odmowa domyślna] | `g1/v006-g1-decisions.md:178-182` [SPR] |
| Q1-37 | `contrast` = słownik wyniku testu KG vs KG-random: `"delta"` (δ Cliffa), `"raw_diff"` (różnica median, ewaluacje), `"iqr_kg"`, `"iqr_random"`, `"n_runs"`, `"n_ok"`, `"p_value"`. Tryb potwierdzający: wszystko zostaje (także `"p_value"`); opisowy: bez `"p_value"`, reszta bez zmian; wynik ma `"mode"` | W-G15; `CLAUDE.md` §2 (rozrzut, runy, surowa różnica) |
| Q2-30 | (A): typ pracy liczony tylko z jej twierdzeń „zależna” — jak `map_pairs.py:76` (`nl >= dep`, bez `indep`) | `g2/lit/map_pairs.py:76` [SPR] |

# Runda 4 (2026-11-26)

| Q | Odpowiedź | Źródło / zmiana |
|---|---|---|
| Q1-38 | **[A]** Tak: odmowa nazwy spoza listy to decyzja autora, dopisana do karty §14; test bez zmian | karta §14 Q1-38 |

Sesja 2, runda 4: brak pytań. **G3 zamknięte 2026-11-26** (warunek: `v006-plan.md`, wiersz G3).
