# v006 — pytania autora testów poziomu 1, sesja 1 (karta grafu, interfejs §1–§3, §7, §8)

Stan 2026-11-26. Każde pytanie: gdzie karta lub interfejs nie wystarcza do jednoznacznego testu, jaką
interpretację przyjąłem (najbliższą karcie) i które testy są oznaczone `@pytest.mark.needs_clarification("Q1-xx")`.
Po odpowiedzi: stałe i adapter w `_v006_s1_support.py` (Q1-01, Q1-02, Q1-10) albo treść oznaczonych testów
zmienia autor testów w kolejnej rundzie, nie implementujący.

Źródła: karta `notes/plans/v006/v006-sources/elympus-domain-graph.md` (`karta`), interfejs
`notes/plans/v006/g3/v006-interfaces.md` (`int`), rejestry `../g1/v006-g1-decisions.md` (`rej`),
`../g2/v006-g2-decisions.md` (`g2`).

## A. Brakujące wartości w interfejsie (testy napisane, oznaczone)

### Q1-01. Nazwy przestrzeni w `arm_config(arm, space_name, ...)`

`int` §3 nie podaje, jakie napisy przyjmuje `space_name` (NB201 cifar10-valid, II-Plus itd.). Przyjąłem robocze
`"NB201"` (6 współrzędnych, 15 par) i `"NHB-II-Plus"` — stałe `NB201_SPACE_NAME`, `IIPLUS_SPACE_NAME`.
Pytanie: lista nazw (albo stała w `p3net.v006.arms`, np. `SPACES: tuple[str, ...]`).
Testy: wszystkie wywołujące `arm_config` (`test_arms.py` poza `test_W_G20_arms_list_has_no_nkg` i
`test_W_G20_guard_refuses_nkg_any_spelling`; `test_logging.py::test_W_G21_every_elympus_arm_logs_via_build_method`).

### Q1-02. Format `base_strengths`

`int` §3: `base_strengths: Mapping[Pair, float] | None` — jedna mapa. Karta D-G5 i R2-P14: ranking **osobno dla
f1 i f2**, więc baza ma dwie mapy sił. Przyjąłem literalnie sygnaturę (jedna mapa, stosowana do obu celów) i w
testach podaję identyczne siły dla f1 i f2, więc wynik nie zależy od wariantu. Pytanie: jedna mapa na cel (np.
`Mapping[int, Mapping[Pair, float]]` z kluczami 0/1) czy jedna wspólna? Adapter: `base_strengths()` w
`_v006_s1_support.py`. Testy: jak Q1-01.

### Q1-03. Czy krawędzie grafu trafiają do VIG eLyMPuS, i co znaczy `vig_empty`

- Karta D-G11: „krawędzie bazy w `vig_known` od startu”; G1-2: „graf zasiany”; karta §1: LyMPuS Tw. 1 („fałszywa
  krawędź kosztuje tylko trafienia”) — to ma sens tylko wtedy, gdy krawędź jest w VIG używanym jako kontekst w
  PartialComparison.
- `int` §2: `Pyramid.known = vig_known(self.elympus) ∪ krawędzie grafu` — sugeruje, że krawędzie są **dodawane
  obok** VIG (tylko linkage), a nie wpisane do `elympus[c].vig`.
- Od tego zależy też znaczenie `vig_empty` w zdarzeniu `oneoverx_call`: przy krawędziach w VIG VIG nigdy nie jest
  pusty i reguła „VIG pusty” w wywołaniach 1–2 KG nic nie robi; karta (W-G4) zakłada, że w wywołaniach 1–2 reguła
  działa.

Przyjąłem (najbliżej karty): krawędzie celu c (z `definition_edges`) są wpisane do `elympus[c].vig` przed 1. FIHC;
`vig_empty` dotyczy zależności **odkrytych** (bez zasianych). Testy oznaczone: `test_W_G2_edges_seeded_into_per_objective_vig`,
`test_W_G4_first_two_kg_calls_verify_like_v0`. Testy W-G2 na `pyramid.known` i test W-G3 (odtworzenie `OneOverX`
z zalogowanych `vig_empty ∧ empty_rule_active`) nie zależą od odpowiedzi.

### Q1-04. Format `calibrate_c(noise_pairs, grid, alpha)`

`int` §1: `noise_pairs: Sequence[tuple[float, ...]]` bez opisu elementów; brak σ w sygnaturze. Przyjąłem: jedna krotka
na parę zmiennych z samego szumu (dwa seedy tej samej konfiguracji), elementy = |Δ| / (2σ) przypadków ze zmianą
kolejności; para ma D > 0 przy c ⇔ któryś element > c (ściśle, jak W-G5). Pytania: (a) czy to ten format;
(b) co zwraca funkcja, gdy żadne c z siatki nie spełnia warunku (ValueError? stop do decyzji autora?) — bez testu.
Testy: `test_W_G7_*` (3).

### Q1-05. Formuła N w `noise_level(f_seed_a, f_seed_b, ...)`

Karta D-G3: „N liczone tą samą formułą tylko jako opis szumu źródła”; G1-V6 (v): N = 777 vs 888. Nie jest jasne, czy N to
odsetek zmian kolejności u vs w **między seedami** (seed w miejscu zmiany kontekstu), czy np. D_rank liczony na
każdym seedzie osobno i porównany. Testy na identycznych seedach i przesunięciu o stałą (N = 0) przechodzą przy
każdej z tych interpretacji (bez oznaczenia); test `test_W_G9_noise_level_positive_for_order_flipping_noise`
(f_b = −f_a ⇒ N > 0) zakłada pierwszą interpretację.

### Q1-06. Gęstość KG-losowego i `random_graph`

R2-D12: „Losowa: |E| krawędzi jednostajnie ze wszystkich par”; `int` §1: `random_graph(n_vars, density_f1, density_f2, rng)`
(gęstość jako float). Pytania: (a) gęstość = |E| / liczba wszystkich par, a |E| = round(gęstość · liczba par)?
(jakie zaokrąglenie przy wartościach niecałkowitych); (b) czy w `arm_config("KG-random")` gęstość per cel to
k_c(q_r\*) / liczba par i graf = `random_graph(n_vars, k_f1/|pary|, k_f2/|pary|, arm_rng(seed))`?
Testy bez oznaczenia używają tylko gęstości dających całkowite |E|. Oznaczony:
`test_W_G12_random_arm_reproducible_from_public_functions`.

### Q1-07. Słaba / zła w `arm_config` a `perturbed_graph`

Czy graf słabej / złej = `perturbed_graph(graf KG, 0.1 | 0.5, n_vars, arm_rng(seed))` — jedno wywołanie, jeden
strumień dla obu celów (kolejność f1, potem f2 wewnątrz)? Testy własności (gęstość, liczba zamian, determinizm) nie
zależą od odpowiedzi. Oznaczony: `test_W_G11_weak_bad_reproducible_from_public_functions`.

### Q1-08. `budget_to_target` dla przebiegu dłuższego niż horyzont

Karta D-G12: horyzont 350, brak celu = 351. Przyjąłem: osiągnięcie celu po 350. ewaluacji = 351. Pytanie: czy funkcja
ma obcinać przebieg do `HORIZON`, czy odrzucać przebieg dłuższy (ValueError)? Test:
`test_W_G13_hit_after_horizon_counts_as_missing`.

### Q1-09. Klucze `traces` w `main_measure(traces, targets)`

`int` §7: `traces: Mapping[str, Sequence[float]]`, „HV ≥ cel albo IGD+ ≤ cel”. Nie wiadomo, jakie klucze (przyjąłem
`"hv"`, `"igd+"`), skąd funkcja wie, którego wskaźnika użyć (jeden klucz w mapie? zależnie od przestrzeni, R2-D6:
NB201 IGD+ z frontu tablicy?) i czy `targets` musi mieć dokładnie klucze {100, 200, 350}. Testy:
`test_W_G13_main_measure_mean_of_three_budgets_hv`, `..._igd`.

### Q1-10. Słownik werdyktów i tekst `interpretation_sentence`

`int` §7 nie podaje wartości `h1_verdict`, `h2_verdict`, `ex4_class` ani języka zdania. Przyjąłem stałe w
`_v006_s1_support.py` (`"rejected_kg_faster"`, `"not_rejected"`, `"rejected_v0_faster"`, `"rejected_random_faster"`,
`None` dla „nie testowana”; `"power>=0.8"`, `"power<0.8"`) i zdania dosłownie z tabeli karty §9 (po polsku);
dla EX4 „moc < 0,8”: początek „Eksploracyjnie:” i fragment „nie wykazano mocy 0,8”. Pytania: (a) słownik werdyktów;
(b) język i dokładne brzmienie (prerejestracja będzie po angielsku?); (c) dokładne złożenie przy „moc < 0,8”;
(d) co przy H1′ nieodrzuconej, a podanym h2_verdict ≠ None (ValueError?). Testy: `test_W_G16_*` poza testem sygnatury.

### Q1-11. Formaty `filter_validation` i `leave_one_source_out`

`int` §7 nie opisuje typów wejść ani struktury wyjścia („per cel”, „bez p-value”). Przyjąłem: wejścia = `DomainGraph`;
`filter_validation` → `{"f1": {"with_b": {"jaccard", "false", "missing"}, "without_b": {...}}, "f2": ...}`;
`leave_one_source_out({nazwa: DomainGraph})` → `{"f1": {(źródło, odłożone): {"fraction", "n_edges"}}, "f2": ...}`.
Sprawdzenie „bez p-value” (rekurencyjnie brak kluczy p / p_value / pvalue) nie zależy od struktury, ale wymaga
poprawnego wywołania. Testy: `test_W_G17_filter_validation_values_and_no_p_value`,
`test_W_G17_leave_one_source_out_values_and_no_p_value`, `test_W_G17_leave_one_source_out_refuses_target_source`.

### Q1-12. Nazwy instancji w `SOURCE_ONLY_GUARD`

Jakie napisy oznaczają instancje docelowe i źródła (np. `"cifar10-valid"` czy `"NB201/cifar10-valid"`; JAHS, FCNet,
NHB-II, II-Plus)? Przyjąłem nazwy zbiorów NATS-Bench (`cifar10-valid`, `cifar100`, `ImageNet16-120`) i robocze nazwy
pozostałych. Czy `cifar10` (te same obrazy co cel, `rej` „Wykluczone wszędzie”) też ma być odrzucane? Przyjąłem: tak.
Testy: `test_W_G17_source_only_guard_*`.

### Q1-17. Log mechanizmu dla MO-LS

W-G21: „log mechanizmu obecny od pierwszego runu **każdego** ramienia”; log z karty §5 dotyczy eLyMPuS, a MO-LS to kod
v005 bez zmian (W-G19, R2-D17), bez zdarzeń 1/x i VIG. Przyjąłem: W-G21 obejmuje 7 ramion eLyMPuS; dla MO-LS
wystarcza rekord runu v005. Czy tak? Test: `test_W_G21_every_elympus_arm_logs_via_build_method`.

### Q1-18. Nazwy zmiennych momentum i optymalizatora w `nhb2plus.VARIABLES`

Test W-G18 znajduje indeksy pary z definicji przez nazwy zawierające „momentum” i „optim” (`int` §5 nie podaje nazw).
Pytanie: dokładne nazwy albo stała z parą indeksów (np. `DEFINITION_PAIR: tuple[int, int]` w `nhb2plus`).
Testy: `test_W_G18_*` w `test_arms.py`.

### Q1-19. `call_no` ewaluacji z mieszania

`int` §2: zdarzenie `evaluation` ma `call_no`; R2-D15: „numer wywołania każdej ewaluacji”. Dla ewaluacji FIHC / RLL to
numer bieżącego wywołania 1/x; dla mieszania nie wiadomo (numer ostatniego wywołania FIHC? 0? None?). Przyjąłem:
int, numer ostatniego wywołania (numery nie maleją). Test: `test_W_G4_every_evaluation_has_call_number`.

### Q1-21. Porządek wartości przy zmiennych binarnych

Wyprowadzenie własne [MÓJ WNIOSEK]: przy k = 2 jedyna para wartości (0, 1) i odniesienie „pierwsza wartość poprawna”
dają to samo porównanie, więc V0 i V0-v005-order powinny mieć identyczną historię (analogicznie do v005 W-E7b). R2-D8
W mówi tylko o zgodności z `elympus.py:85-87` przy braku komórek niepoprawnych. Czy to wymaganie (także co do
zużycia RNG)? Test: `test_G1_V12_value_order_irrelevant_for_binary_variables`.

### Q1-22. Ramiona spoza II-Plus

Karta §2: V0-v005-order, słaba i zła — 9 przestrzeni (bez II-Plus). Czy `arm_config` ma odmawiać (ValueError) tych
ramion dla II-Plus? Przyjąłem: tak. Test: `test_W_G18_arms_not_run_on_iiplus_refused`.

## B. Własności nietestowalne bez zmiany interfejsu (bez testu albo test z proponowaną sygnaturą)

### Q1-13. Pomiar cieniowy: skąd prawdziwa wartość (W-G14)

`P3ELyMPuSV6(..., shadow="all" | "first100")` ma sprawdzać odpowiedzi z pamięci „poza budżetem i cache”, ale metoda
(protokół `Method`: `propose` / `update`) nie ma dostępu do funkcji celu — każda ewaluacja przez `Runner` zużywa
budżet. **Propozycja:** `P3ELyMPuSV6.__init__(..., shadow_objective: Callable[[Genotype], Objectives] | None = None)`
(wymagany przy `shadow ≠ "off"`, `ValueError` w przeciwnym razie) i `build_method(config, space, rng, *,
shadow_objective=None)`; tryb w `config()["shadow"]` (flaga zakresu, W-G14) i w rekordzie runu (§8).
Testy `test_W_G14_*` (4) już używają `shadow_objective=` i są oznaczone.

### Q1-14. `transfer_q` a reguła A3 (D-G9)

`int` §1: `transfer_q(scores_by_q: Mapping[int, float]) -> int`. Reguła A3 (`rej` A3), na którą powołuje się D-G9,
potrzebuje q° (q\* albo q_r\*) i liczności |P⁺| per źródło selekcji i cel; Plateau = {q : para (k_f1(q), k_f2(q)) dla
każdego źródła = para dla q°}; wynik = max(Plateau). Ze słownika „q → wynik” tego nie da się policzyć. Testu nie
napisałem (to nie jest W-G, ale A3 W: „q° ∈ Plateau, q_transfer ≥ q°, niezależność od kolejności źródeł,
arytmetyka całkowita, czytane są tylko liczności”). **Propozycja:**
`transfer_q(q_sel: int, p_plus: Mapping[tuple[str, int], int], grid: Sequence[int] = (5, 10, 20, 30, 50, 75)) -> int | None`
(klucz = (źródło, cel); None = „brak grafu”, krok 2 A3).

### Q1-15. Rekord runu, `graph_hash`, raport H2′ (§8, W-G15)

`int` §8: rekord runu v006 = pola v005 + `arm`, `graph_hash`, `mechanism_log`, `shadow`, ale żadna funkcja w interfejsie
go nie tworzy, a `graph_hash` nie ma definicji. W-G15 („inaczej opisowo bez p-value”) wymaga funkcji raportu H2′.
**Propozycja:** `p3net.v006.arms.graph_hash(g: DomainGraph | None) -> str` (SHA-256 kanonicznej postaci; ten sam
graf → ten sam hash, pusty = hash `EMPTY_GRAPH`) i `run_record(config: dict, method, state: RunState) -> dict`;
w `analysis`: `h2_report(...) -> dict`, bez klucza p-value przy `h2_mode == "descriptive"`.

### Q1-16. Seedy kalibracji i selekcji (W-G7, W-G10)

W-G7: „seedy kalibracji rozłączne z seedami walidacji D-G15” (G2-D12 D1: c na szumie cifar100, walidacja na
ImageNet16-120 i odwrotnie); W-G10: „selekcja q\* na KG przy b = 350, q_r\* na KG-losowym; seedy 1–30; wejście bez
wartości z celu foldu”. `calibrate_c` i `select_q` nie widzą seedów, ramion ani budżetów. **Propozycja:**
`calibration_plan() -> list[dict]` (`{"calibrate_on", "validate_on", "seeds"}`) i
`selection_config(fold, q: int, which: Literal["q_star", "q_r_star"]) -> dict` (z kluczami `arm`, `budget`, `seeds`,
`sources`), żeby test sprawdził: ramię KG / KG-random, b = 350, seedy 1–30, źródła = źródła \ {S, T}, cel foldu poza
źródłami.

### Q1-20. Licznik duplikatów funkcjonalnych (II-Plus, R2-D14)

`int` §2: „na końcu runu … licznik duplikatów funkcjonalnych (II-Plus, R2-D14)” — bez nazwy klucza i warunku (tylko
II-Plus?). Bez testu. **Propozycja:** w wpisie `final_vig` klucz `"functional_duplicates": int | None` (None poza
II-Plus) albo osobny wpis `{"event": "functional_duplicates", "count"}`.

## C. Uwagi (bez wpływu na testy)

- Ścieżka interfejsu: prompt sesji wskazuje raz `notes/plans/v006/g3/v006-interfaces.md`, raz
  `notes/plans/v006/v006-interfaces.md`; istnieje tylko pierwsza — tej użyłem.
- `test_W_G12_q_r_star_equal_q_star_same_config_as_kg` porównuje konfiguracje bez klucza `arm`, więc przechodzi
  zarówno przy `arm` = „KG-random”, jak i przy kanonizacji do „KG”.
- Testy uruchamiają P3ELyMPuSV6 z b = 350 na małych problemach (6 i 12 zmiennych); czas plików nie był mierzony
  (brak implementacji) — jeśli któryś plik przekroczy ~30 s, do zmniejszenia liczba seedów w parametryzacji.


---

# Runda 2 (2026-11-26)

**Stan rundy 1:** odpowiedzi na Q1-01–Q1-22 są w `notes/plans/v006/g3/v006-test-answers.md`, a interfejs w wersji 2 w
`v006-interfaces.md` §10. Wszystkie markery z rundy 1 zdjąłem, a testy dostosowałem do odpowiedzi. Q1-21 to dawne
Q1-22 z wcześniejszej wersji pliku, a numer Q1-21 nie był pominięty.

Skróty: `karta` = `notes/plans/v006/v006-sources/elympus-domain-graph.md`, `int` = `notes/plans/v006/g3/v006-interfaces.md`,
`odp` = `notes/plans/v006/g3/v006-test-answers.md`. Przy każdym pytaniu: miejsce, interpretacje (a) i (b),
interpretacja użyta w teście oznaczonym `needs_clarification`. Żadnej z nich nie uważam za rozstrzygniętą.

### Q1-23. Wartość argumentu `dataset` w `arm_config`

- **Miejsce:** `int:226` (I-S1: `arm_config(arm, space_name, *, dataset: str, ...)`); `odp:11` (Q1-01: „Instancja =
  (przestrzeń, zbiór)”); `odp:22` (Q1-12: nazwy instancji `"NB201/cifar10-valid"`).
- **(a)** `dataset` to sam zbiór, np. `"cifar10-valid"` (II-Plus: `"cifar10"`), a nazwa instancji powstaje jako
  `space_name + "/" + dataset`.
- **(b)** `dataset` to pełna nazwa instancji, np. `"NB201/cifar10-valid"`.
- **W testach:** (a), przez jedną stałą `NB201_DATASET` / `IIPLUS_DATASET` w `_v006_s1_support.py`. Od tej stałej
  zależą wszystkie testy wołające `arm_config`. Nie oznaczyłem ich osobno, bo po odpowiedzi zmienia się tylko stała.

### Q1-24. Gdzie trafia „wpis w logu” przy braku c (W-G7a)

- **Miejsce:** `karta:190` (D-G4a: „`calibrate_c` zwraca brak wyniku, wpis w logu”), `karta:196` (W-G7a); `int:248`
  (`calibrate_c(...) -> float | None`). Sygnatura nie przyjmuje żadnego logu.
- **(a)** Rekord modułu `logging` z loggera pakietu `p3net.v006`, poziom ≥ WARNING.
- **(b)** Wpis w logu skryptu budowy bazy (manifest, plik objęty hashem), a nie w `calibrate_c`. Funkcja tylko
  zwraca None, a log pisze wywołujący.
- **W teście:** (a), `test_graph.py::test_W_G7a_no_c_writes_log_entry`. Test zwracania None
  (`test_W_G7a_no_c_meeting_alpha_returns_none`) nie zależy od odpowiedzi.

### Q1-25. „VIG pusty” przy dwóch celach (W-G4a)

- **Miejsce:** `karta:189` (D-G11a: „reguła »VIG pusty« patrzy tylko na zależności odkryte”). Karta nie mówi, czy
  chodzi o VIG obu celów razem, czy o każdy cel osobno. v005 ma jeden harmonogram 1/x na run (karta v005 Z-E3:
  „licznik globalny na przebieg”).
- **(a)** Jedna flaga na wywołanie: VIG pusty ⇔ brak zależności odkrytych w VIG **obu** celów.
- **(b)** Flaga per cel, np. pusty, gdy brak odkryć w którymkolwiek celu (wtedy zdarzenie `oneoverx_call` musiałoby
  mieć dwie flagi).
- **W teście:** (a), `test_elympus_kg.py::test_W_G4a_vig_empty_flag_equals_no_discovered_dependency`. Testy W-G4a na
  problemie bez zależności nie zależą od odpowiedzi.

### Q1-26. Klucze `space` / `dataset` w konfiguracji ramienia

- **Miejsce:** `int:103` (§3: klucze `"arm", "method", "graph", "value_order", "seed", "space", "budget"`); `int:226`
  (I-S1 dodaje argument `dataset`, ale nie mówi, jak zapisuje się go w konfiguracji).
- **(a)** `config["space"]` to nazwa przestrzeni, a zbiór jest w osobnym kluczu `config["dataset"]`.
- **(b)** `config["space"]` to nazwa instancji `"<przestrzeń>/<zbiór>"`, bez osobnego klucza.
- **W teście:** (a), `test_arms.py::test_Z4_arm_config_records_space_and_dataset`. Z testu kluczy konfiguracji
  usunąłem porównanie `config["space"]`.

### Q1-27. Skąd konfiguracja ramienia bierze tryb pomiaru cieniowego

- **Miejsce:** `karta:75` i `karta:152` (W-G14: JAHS 1–100, tablice i II-Plus cały run); `int:237` (I-S8:
  `build_method(..., shadow_objective=None)`, `config()["shadow"]`). `arm_config` nie ma argumentu `shadow`.
- **(a)** `arm_config` ustawia `"shadow"` według przestrzeni: JAHS-Bench-201 → `"first100"`, pozostałe →
  `"all"`. `build_method` przekazuje `shadow_objective`.
- **(b)** `arm_config` nie zna trybu (`"off"` albo brak klucza), a tryb ustawia skrypt runu przy `build_method`.
  Wtedy brakuje argumentu `shadow` w `build_method`.
- **W teście:** (a), `test_arms.py::test_W_G14_arm_shadow_mode_by_space`. Otwarte zostaje też to, jaki tryb dostaje
  MO-LS (bez pamięci eLyMPuS, więc chyba `"off"`).

### Q1-28. Moduł `calibration_plan` i `selection_config`

- **Miejsce:** `int:244` (I-S11). W przeciwieństwie do `graph_hash` (`int:241`, „`p3net.v006.arms.graph_hash`”)
  modułu nie podano. To samo dotyczy `run_record` (`int:241`), który przyjąłem w `p3net.v006.arms`, bo stoi w tym
  samym punkcie co `arms.graph_hash`.
- **(a)** `calibration_plan` w `p3net.v006.graph` (obok `calibrate_c`), a `selection_config` w `p3net.v006.arms`
  (obok konfiguracji ramion).
- **(b)** Obie funkcje w jednym module, np. `p3net.v006.arms`, albo w nowym module.
- **W testach:** (a), `test_arms.py::test_W_G7_calibration_plan_cross_validation_nb201` i
  `test_W_G10_selection_config`.

### Q1-29. „Seedy kalibracji rozłączne z seedami walidacji” przy walidacji krzyżowej (W-G7)

- **Miejsce:** `karta:145` (W-G7: „seedy kalibracji rozłączne z seedami walidacji D-G15”); `karta:92` (D-G15:
  „NB201 bez trzeciego seeda: walidacja krzyżowa cifar100 ↔ ImageNet16-120”); `odp:26` (Q1-16: seedy 777/888 po obu
  stronach). Przy planie G2-D12 D1 kalibracja i walidacja mają **te same numery** seedów na różnych zbiorach, więc
  literalnie warunek W-G7 jest niespełniony.
- **(a)** Rozłączność jednostek (zbiór, seed): kalibracja na (cifar100, 777/888), walidacja na
  (ImageNet16-120, 777/888). Własność jest spełniona.
- **(b)** Rozłączność samych numerów seedów. Wtedy W-G7 przeczy D-G15 / G2-D12 D1, a kartę trzeba poprawić
  (np. W-G7: „rozłączne zbiory lub seedy”).
- **W teście:** (a), `test_arms.py::test_W_G7_calibration_plan_cross_validation_nb201`. Plan dla FCNet i NHB
  (seedy 0/1 i 1/2) testuję tylko co do obecności wpisów NB201, bo `odp:26` mówi tylko o NB201.

### Q1-30. Postać argumentu `fold` w `selection_config`

- **Miejsce:** `int:244` (I-S11: `selection_config(fold, q, which)`, bez typu `fold`); `karta` D-G8 (foldy
  zagnieżdżone, źródła \ {S, T}); rejestr G1-V5.
- **(a)** `fold = (T, S)`: para nazw instancji (cel foldu, odłożone źródło selekcji). Dla NB201
  `("NB201/cifar10-valid", "NB201/cifar100")` źródła bazy to `["NB201/ImageNet16-120"]`.
- **(b)** `fold` to identyfikator (np. int albo nazwa) z listy foldów zwracanej przez osobną funkcję, której
  interfejs nie ma.
- **W teście:** (a), `test_arms.py::test_W_G10_selection_config`.

### Q1-31. Które wejścia `interpretation_sentence` są „niespójne”

- **Miejsce:** `int:233` (I-S5: „niespójne wejście → `ValueError`”); `odp:20` (Q1-10 (d) wymienia tylko H1′
  nieodrzuconą z h2 ≠ None); `karta` §9 (wiersz 5: V0 szybszy, H2′ „nie testowana”; wiersze 1–3: H2′ ma werdykt).
- **(a)** Niespójne są też: V0 szybszy z h2 ≠ None, KG szybszy z h2 = None oraz wartości spoza słownika Q1-10.
  Wszystkie dają ValueError.
- **(b)** ValueError tylko w przypadku z Q1-10 (d). Pozostałe układy zwracają wiersz według H1′ (np. V0 szybszy →
  wiersz 5 niezależnie od h2).
- **W teście:** (a), `test_measures_analysis.py::test_W_G16_other_inconsistent_inputs_raise` (4 przypadki). Przypadek
  z Q1-10 (d) testuję bez oznaczenia.

### Q1-32. `SOURCE_ONLY_GUARD` dla JAHS i FCNet

- **Miejsce:** `int:236` (I-S7: „odrzuca instancje docelowe”); `karta:57` (D-G10: „JAHS, FCNet ← pozostałe zbiory”);
  rejestr G1-10 (rotacja). W JAHS i FCNet każdy zbiór jest celem w swoim foldzie i źródłem w innych. Strażnik z
  jednym argumentem (nazwą) nie zna foldu.
- **(a)** Strażnik odrzuca każdą instancję JAHS i FCNet. Walidacje D-G15 / D-G16 dla tych rodzin wymagają wtedy
  innej ścieżki.
- **(b)** Strażnik dla JAHS i FCNet potrzebuje kontekstu foldu (np. `SOURCE_ONLY_GUARD(name, target=...)`), czyli
  zmiany sygnatury. Bez tego przepuszcza je jako źródła.
- **W teście:** (a), `test_measures_analysis.py::test_W_G17_source_only_guard_rotation_spaces`. Nazwy zbiorów JAHS i
  FCNet (`"cifar10"`, `"protein_structure"`) są robocze, bo `odp:22` podaje tylko `"<zbiór>"`.

### Q1-33. Pole `mechanism_log` w rekordzie runu MO-LS

- **Miejsce:** `odp:27` (Q1-17: „MO-LS = rekord runu v005 + pola v006 §8 (bez logu mechanizmu)”); `int` §8 (pola v006:
  `arm`, `graph_hash`, `mechanism_log`, `shadow`).
- **(a)** Klucz `mechanism_log` jest w rekordzie z wartością None (stały schemat rekordu).
- **(b)** Klucza `mechanism_log` w rekordzie MO-LS nie ma.
- **W teście:** (a), `test_logging.py::test_Z4_run_record_mols_without_mechanism_log`. W tym teście przyjąłem też
  `graph_hash` = hash grafu pustego (MO-LS nie ma grafu). To wynika z `odp` Q1-15 („pusty = hash `EMPTY_GRAPH`”),
  ale dotyczyło V0, a nie MO-LS.

## Uwagi rundy 2 (bez wpływu na testy)

- **`h2_report`** (`int:241`, I-S10: „bez p-value w trybie opisowym”): sygnatura `h2_report(...)` nie ma argumentów,
  więc testu nie napisałem. Proponuję
  `h2_report(h1_rejected: bool, h1_direction_kg_better: bool, contrast: dict) -> dict`, żeby test sprawdził brak
  kluczy p-value przy `h2_mode == "descriptive"`.
- **v005-owe pola rekordu runu** (`run_record`) nie są wymienione w interfejsie v006. Testuję tylko pola v006 z §8.
- Zmiany w karcie tabeli par (W-P8) i karcie II-Plus (§6) dotyczą sesji 2 i nie zmieniają testów sesji 1.


---

# Runda 3 (2026-11-26)

**Stan rundy 2:** odpowiedzi na Q1-23–Q1-33 są w `odp` „Runda 2”, w `int` §10 „Runda 2” i w `karta:198-199`
(Q1-29, Q1-32). Wszystkie markery rundy 2 zdjąłem, a testy dostosowałem do odpowiedzi. Dopisałem `h2_report`,
strażnik `SOURCE_ONLY_GUARD(name, target)` i W-G7 jako rozłączność jednostek (zbiór, seed). Dodatkowe pliki:
`rej` = `notes/plans/v006/g1/v006-g1-decisions.md`.

### Q1-34. Czy strażnik odrzuca NHB-II i II-Plus przy każdym celu foldu

- **Miejsce:** `karta:199` (Q1-32: „`SOURCE_ONLY_GUARD(name, target)` odrzuca cel foldu i `"NB201/cifar10"`,
  pozostałe zbiory JAHS / FCNet przepuszcza”); `odp:79`; `int:285` (I-S7 runda 2). Natomiast `rej:186`, wiersz
  „Wykluczone wszędzie”: „sam cel; NB201 `cifar10`; **tablica NHB-II i surogat II-Plus**”. Karta mówi tylko o JAHS i
  FCNet, a o NHB-II i II-Plus jako źródle dla innego celu milczy.
- **(a)** Odrzucane są tylko `target` i `"NB201/cifar10"`, więc np. `("NAS-HPO-Bench-II/cifar10",
  target="NB201/cifar10-valid")` przechodzi.
- **(b)** Jak `rej:186`: `"NAS-HPO-Bench-II/cifar10"` i `"NAS-HPO-Bench-II-Plus/cifar10"` są odrzucane przy każdym
  `target`.
- **W teście:** (b), `test_measures_analysis.py::test_W_G17_source_only_guard_nhb_excluded_everywhere`. To, że
  strażnik odrzuca cel własnego foldu, testuję bez oznaczenia.

### Q1-35. Skąd `leave_one_source_out` zna cel foldu

- **Miejsce:** `int:202` (`leave_one_source_out(edges_by_source) -> dict`, bez `target`); `int:285` (strażnik
  wymaga teraz `target`); W-G17 (`karta:155`: walidacje „czytają tylko źródła, nigdy instancji docelowej”).
- **(a)** Sygnatura dostaje cel: `leave_one_source_out(edges_by_source, target: str)`, a każdy klucz przechodzi
  przez `SOURCE_ONLY_GUARD(klucz, target)`.
- **(b)** Sygnatura bez zmian. Funkcja odrzuca tylko instancje, które nigdy nie są źródłem: NB201/cifar10-valid,
  NB201/cifar10, a przy (b) z Q1-34 także NHB-II i II-Plus. Dla JAHS i FCNet nie ma wtedy kontroli w funkcji.
- **W teście:** (b), `test_W_G17_leave_one_source_out_refuses_target_source`. To samo pytanie dotyczy
  `filter_validation` (wejścia bez nazw), ale tam testu na odrzucenie nie piszę.

### Q1-36. Napisy zbiorów JAHS i FCNet w nazwach instancji

- **Miejsce:** `odp:22` (Q1-12: `"JAHS-Bench-201/<zbiór>"`, `"FCNet/<zbiór>"` bez listy zbiorów); `rej:179-182`
  (krótkie nazwy: cifar10, colorectal, fashion; protein, slice, naval, parkinsons).
- **(a)** Krótkie nazwy z `rej:179-182` (`"JAHS-Bench-201/fashion"`, `"FCNet/protein"`), a strażnik porównuje tylko
  z `target` i listą odrzucanych, bez walidacji nazw.
- **(b)** Nazwy jak w pakietach benchmarków (np. `fashion_mnist`, `colorectal_histology`, `protein_structure`)
  i strażnik odrzuca nazwy spoza listy znanych instancji (wtedy literówka kończy się ValueError, a nie
  przepuszczeniem).
- **W teście:** (a), `test_W_G17_source_only_guard_rotation_jahs_fcnet` (4 przypadki). Pełne nazwy pakietów w (b)
  piszę z pamięci (NIESPRAWDZONE), tylko jako przykład.

### Q1-37. Zawartość `contrast` w `h2_report` i tryb potwierdzający

- **Miejsce:** `int:275` (`h2_report(h1_rejected, h1_direction_kg_better, contrast: dict) -> dict`, bez opisu kluczy
  `contrast` ani wyjścia); W-G15 (`karta:153`: „inaczej opisowo bez p-value”).
- **(a)** `contrast` to słownik miar kontrastu z kluczem `"p_value"` (obok δ, surowej różnicy, CI, IQR, liczby runów).
  W trybie opisowym raport nie ma żadnego klucza p-value, a w potwierdzającym go zachowuje.
- **(b)** `contrast` to surowe dane (np. pary wyników per warstwa), a `h2_report` sam liczy test tylko w trybie
  potwierdzającym. Wtedy wejście testu musi mieć inną postać.
- **W testach:** (a), `test_W_G15_h2_report_descriptive_has_no_p_value` (3 układy) i
  `test_W_G15_h2_report_confirmatory_keeps_p_value`. Drugi test zakłada, że w trybie potwierdzającym p-value jest
  w raporcie. Karta mówi tylko o braku p-value w trybie opisowym.


---

# Runda 4 (2026-11-26)

**Stan rundy 3:** odpowiedzi na Q1-34–Q1-37 są w `odp:95-102` („Runda 3”) i w `int` §10 „Runda 3”. Karta `karta:199`
ma poprawiony zapis Q1-32: „Wykluczone wszędzie” z `rej:186`. Markery zdjąłem, a testy dostosowałem do odpowiedzi.
W plikach sesji 1 nie ma żadnego `needs_clarification`.

**Nowych niejasności, od których zależy wynik testu, nie ma.** Zostaje jedno pytanie o pochodzenie decyzji (Q1-38).
Test jest napisany według §10 i nie ma markera, bo §10 przy sprzeczności obowiązuje.

### Q1-38. Pochodzenie reguły „nazwa spoza listy instancji → ValueError” (bez markera)

- **Miejsce:** `int` §10 „Runda 3”, I-S7 („odrzuca … i nazwy spoza listy instancji”); `odp:101` (Q1-36: „nazwa
  spoza listy instancji → `ValueError` [MÓJ WNIOSEK: odmowa domyślna]”). Karta (`karta:155` W-G17, `karta:199`) i
  rejestr (`rej:178-186`) mówią tylko o odrzucaniu celu foldu i „Wykluczonych wszędzie”. O nazwach nieznanych nie
  mówią nic.
- **(a)** Odmowa domyślna: każda nazwa spoza listy (instancje z I-S7 + `"G1-15/cifar100"`) → ValueError. Tak
  zapisano w §10.
- **(b)** Odrzucane są tylko cel foldu i „Wykluczone wszędzie”, a inne napisy przechodzą.
- **Stan:** test `test_measures_analysis.py::test_W_G17_source_only_guard_refuses_unknown_names` (7 przypadków)
  sprawdza (a), bez markera. Pytanie do autora projektu: czy (a) to decyzja autora? Jeśli tak, warto ją dopisać
  do karty §14 jako źródło własności (`CLAUDE.md` §4: „implementujący nie rozstrzyga sam”).

### Uwaga (bez pytania, bez testu)

- `int` §10 nie mówi, co robi strażnik, gdy nieznany jest sam `target`. Żaden test od tego nie zależy, a cele
  w testach są zawsze z listy I-S7.


---

# Runda 5 (2026-11-27, po pierwszej rundzie implementacji)

**Źródła:** `notes/plans/v006/g4/v006-g4-answers.md` (`g4odp`), wiersze „→ T1” (I1-01) oraz I1-04, I1-05, I1-07, które
zmieniają interfejs testowany w sesji 1; `int` §11.4 (`int:395-405`: I-B4, I-L1, I-L2, I-L3); `karta:201` (D-G4b).

**Wykonane:** I1-01 — 13 testów budujących ramiona eLyMPuS przez `build_method` przy shadow ≠ "off" podaje
`shadow_objective`. Test `ValueError` bez `shadow_objective` (`test_W_G14_shadow_requires_shadow_objective`) został
bez zmian. Testy I-L1, I-L2, I-L3 i I-B4 są dopisane. Niżej trzy nowe niejasności.

### Q1-40. Definicja i miejsce licznika duplikatów funkcjonalnych w `run_record`

- **Miejsce:** `int:403` (I-L2: „`final_vig["functional_duplicates"]` liczy `run_record` (w logu metody `None`)”);
  `g4odp:20` (I1-05); rejestr R2-D14 W („log zawiera liczbę duplikatów, a raport po G7 ich odsetek per metoda”).
  Nie wiadomo, **co** jest liczone ani **gdzie** w rekordzie leży wynik.
- **Definicja, (a):** liczba ewaluacji, których klucz funkcjonalny wystąpił już wcześniej w historii
  (= len(historia) − liczba różnych kluczy). **(b):** liczba kluczy, które mają ≥ 2 genotypy w historii.
- **Miejsce, (a):** w kopii wpisu `final_vig` w `rec["mechanism_log"][-1]`, a log metody zostaje bez zmian.
  **(b):** osobne pole rekordu, np. `rec["functional_duplicates"]`.
- **W teście:** (a) + (a), `test_logging.py::test_I_L2_run_record_counts_functional_duplicates`. Testy z
  `functional_key=None` (licznik None) i log metody z None nie mają markera.

### Q1-41. Wpis JAHS w planie kalibracji

- **Miejsce:** `karta:201` (D-G4b: „**JAHS:** N = 0 (G1-V6 (v)), filtr nie zmienia D”); `int:405` (I-L3 wymienia NB201,
  FCNet, NHB-II, II-Plus, JAHS nie).
- **(a)** Plan nie ma wpisów dla celów JAHS.
- **(b)** Plan ma wpisy JAHS bez kalibracji, np. `{"target": "JAHS-Bench-201/<zbiór>", "c": None}` albo
  `c_from`, żeby każdy fold miał wpis.
- **W teście:** (a), `test_arms.py::test_D_G4b_calibration_plan_has_no_jahs_entry`. Test ogólny
  (`test_W_G7_calibration_units_disjoint_in_every_entry`) wymaga, żeby każdy wpis był dokładnie jednego z dwóch
  rodzajów: (jednostki) albo (`c_from`). Wpis z (b) o innej postaci też by go oblał.

### Q1-42. Format pliku grafu bazy (test niezgodnego hasha)

- **Miejsce:** `int:395` (I-B4: `save_base_graph(g, path, *, target, sources) -> dict`; `load_base_graph` → ValueError
  „przy … niezgodnym hashu”). Nie wiadomo, jak plik jest zbudowany, więc test nie umie zmienić grafu bez
  zmiany hasha.
- **(a)** Jeden plik JSON z manifestem (`target`, `sources`, `graph_hash`) i krawędziami. Krawędzie f1 leżą pod
  kluczem `"edges_f1"` jako lista par.
- **(b)** Inny format albo manifest w osobnym pliku obok, np. `path` + `.manifest.json`. Wtedy test zmienia
  plik grafu, a manifest zostawia.
- **W teście:** (a), `test_graph.py::test_I_B4_load_refuses_tampered_graph`. Pozostałe testy I-B4 (odczyt po
  zapisie, inny cel, źródło = cel / wykluczone) od formatu nie zależą.

### Uwagi (bez pytania)

- `test_I_B4_source_equal_target_or_excluded_refused` przechodzi, gdy ValueError pada przy zapisie albo przy
  odczycie. I-B4 wymaga go przy odczycie i nie mówi nic o zapisie.
- I1-08 (Jaccard(∅, ∅) = 1,0; odsetek przy |E_A| = 0 → None) ma w `g4odp` oznaczenie [MÓJ WNIOSEK] i nie trafił do
  §11.4 ani do karty. Testu nie napisałem. Jeśli ma być własnością, trzeba go wpisać do karty.


---

# Runda 6 (2026-11-27)

**Źródła:** `notes/plans/v006/g4/v006-g4-answers.md` „Runda 2” (Q1-40–Q1-42, I1-08); `int` §11.5 (I-B5, I-L2, I-L4).

- Q1-40 → (a): licznik w `run_record(...)["final_vig"]["functional_duplicates"]`. Dwa testy I-L2 odczytują teraz to
  miejsce, a nie `rec["mechanism_log"][-1]`. Marker zdjęty.
- Q1-41 → (a): JAHS bez wpisu. Marker zdjęty.
- Q1-42 → format z §11.5 I-B5. Marker zdjęty i dopisany test formatu pliku (`test_I_B5_base_graph_file_format`).
- I1-08 → §11.5 I-L4. Dopisane 3 testy konwencji.

**Nowych pytań nie ma.** W plikach sesji 1 nie ma żadnego `needs_clarification`. Q1-38 (pochodzenie reguły „nazwa
spoza listy instancji → ValueError”) czeka na odpowiedź autora projektu; test nie ma markera.


---

# Runda 7 (2026-11-27)

**Źródła:** `notes/plans/v006/g4/v006-g4-answers.md` „Runda 3” (Q1-38); `karta:200` (Q1-38, decyzja autora
2026-11-26); `int` §11.6 (I-B6).

- **Q1-38 zamknięte:** odmowa nazwy spoza listy znanych instancji to decyzja autora, dopisana do karty §14.
  `test_W_G17_source_only_guard_refuses_unknown_names` bez zmian.
- **I-B6:** dopisane testy `save_base_strengths` / `load_base_strengths` (format, odczyt = zapis, odmowy jak I-B4).

**Nowych pytań nie ma.** Nie testuję, z czego liczony jest `strengths_hash` ani czy obejmuje q\* / q_r\* (§11.6 tego
nie mówi). Test niezgodnego hasha zmienia tylko siłę D, którą hash na pewno obejmuje.


---

# Korekta D-G4b (2026-11-28)

**Źródła:** `notes/plans/v006/g4/v006-g4-answers.md` „Runda 10” (D-G4b → T1); `karta:201` (D-G4b, poprawka 2026-11-28,
decyzja autora: c kalibrowane na szumie połówek A (seedy 0, 1) vs B (seedy 2, 3), jak G1-V6 (v); kalibracja na 1. źródle
foldu, walidacja na 2.).

**Zmieniony test:** `test_arms.py::test_D_G4b_calibration_plan_fcnet_per_fold`. Wymaga teraz, żeby wpis FCNet używał
wszystkich czterech seedów (obu połówek), a nie samych (2, 3). Porządek źródeł bez zmian. Ta część nie zależy od
formatu pola `seeds` i nie ma markera.

### Q1-43. Postać pola `seeds` dla połówek FCNet

- **Miejsce:** `karta:201` (D-G4b: „szum A vs B”); `int:405` (I-L3: klucz `seeds` bez opisu postaci). Dla NB201
  `seeds = (777, 888)` to dwie porównywane repliki. Dla FCNet replika to połówka (średnia z dwóch seedów).
- **(a)** `seeds = ((0, 1), (2, 3))`: dwie połówki porównywane jak dwa seedy NB201, pierwsza A, druga B.
- **(b)** Płaska krotka `seeds = (0, 1, 2, 3)` i podział na połówki zapisany osobno (np. klucz `halves`) albo
  ustalony w kodzie.
- **W teście:** (a), `test_arms.py::test_D_G4b_calibration_plan_fcnet_seed_halves_format`. Test
  `test_W_G7_calibration_units_disjoint_in_every_entry` działa przy obu postaciach, bo element `seeds` może być
  krotką.

**Rozstrzygnięcie (2026-11-28):** Q1-43 → (a), `seeds = ((0, 1), (2, 3))`, każdy element to jedna porównywana replika
(połówka), jak `(777, 888)` w NB201 (`notes/plans/v006/g4/v006-g4-answers.md` „Runda 11”). Marker zdjęty z
`test_D_G4b_calibration_plan_fcnet_seed_halves_format`. W plikach sesji 1 nie ma otwartych pytań ani markerów.


---

# Runda G4d (2026-11-28)

**Źródła:** `int` §13 (zatwierdzony 2026-11-28); rejestr G1 (`rej` = `notes/plans/v006/g1/v006-g1-decisions.md`):
R2-D20a, R2-D20b, A11a, R4, A1, TOST, R2-D10 (Y), EX4; karta grafu §14 (D-G4c, D-G4d, D-G4e, D-G13a, D-G15a, D-G15b,
KG-f1 / KG-f2) i W-G12 (poprawione). Reguła TOST: rejestr odsyła do aneksu 2 §2.1
(`v006-g1-validation-fixes-4-addendum-2.md`), skąd wziąłem werdykt bazowy i definicję c_k / B̄.

**Zmienione testy (2):**
- `test_W_G12_q_r_star_equal_q_star_same_config_as_kg` → `test_W_D1_W_G12_kg_random_at_q_r_star_equal_q_star_is_random_not_kg`
  (R2-D20a, I-D1): k(q_r\*) krawędzi, graf = `random_graph(n, k, k, arm_rng(seed))`, ≠ KG przy seedzie 122.
- `test_D_G4b_calibration_plan_nhb_from_nb201` → `test_W_D5_calibration_plan_nhb_takes_c_A` (D-G4d, I-D5):
  `c_from = ("NB201", "cifar100")`.

**Dodane markery na istniejących testach (bez zmiany treści):** `test_W_G20_arms_list_has_no_nkg` (Q1-47),
`test_W_G7_calibration_plan_cross_validation_nb201`, `test_D_G4b_calibration_plan_fcnet_per_fold`,
`test_D_G4b_calibration_plan_fcnet_seed_halves_format` (Q1-45).

### Q1-44. Moduł i sygnatury I-D3 / I-D4 (σ, szum, kalibracja z replik)

- **Miejsce:** `int:528-529` (I-D3, I-D4: bez modułu; `noise_strength = pair_strength(e, …)` bez sygnatury; brak
  funkcji „kalibracja z replik”); `karta:202` (D-G4c: „C(kb, 2) par wartości zmiennej kontekstu, **z repliką
  zamiast zmiany kontekstu**”).
- **(i) Moduł.** (a) `p3net.v006.graph` (tam są `pair_strength`, `calibrate_c`); (b) inny.
- **(ii) Szum.** (a) `noise_strength(f_rep1, f_rep2, space, i, j, contexts, *, c=None, sigma=0.0) -> float` =
  `pair_strength(e, …)` z e = (f_rep1 − f_rep2)/√2 (dosłownie I-D4); (b) konstrukcja z karty: przypadek = para (u, w)
  × para (b, b′), ale zamiast zmiany b → b′ porównanie repliki 1 z repliką 2. (a) i (b) dają różne D szumu.
- **(iii) Kalibracja z replik (W-D4, druga część).** (a) `calibrate_from_replicas(f_rep1, f_rep2, space, contexts, *,
  grid, alpha=0.05) -> float | None` (wszystkie pary, σ z I-D3); (b) brak osobnej funkcji: kalibrację składa
  wywołujący z `noise_strength` i `calibrate_c` — wtedy jaki format `noise_pairs`?
- **W testach:** (i) (a), (ii) (a), (iii) (a); `test_g4d_graph.py` — 3 testy W-D3 i 3 testy W-D4.

### Q1-45. Format wpisów `calibration_plan()` po I-D5

- **Miejsce:** `int:530` (I-D5); `karta:205-206` (D-G4d, D-G4e).
- **(i) FCNet per (T, S).** Klucz foldu i kolejność: (a) `"fold": (T, S)`, `target = T`, z dwóch źródeł \ {S, T} w
  kolejności protein, slice, naval, parkinsons pierwsze = `calibrate_on`, drugie = `validate_on` (jak D-G4b);
  (b) inny klucz albo inna reguła wyboru.
- **(ii) Czy zostają wpisy FCNet per T z D-G4b** (baza runów głównych z trzech źródeł)? D-G4e zastępuje D-G4b tylko
  „dla runów selekcji”. (a) tak, 4 wpisy per T + 12 per (T, S); (b) tylko 12 per (T, S).
- **(iii) NB201 w foldzie (T, S).** (a) wpis `{"target": T, "fold": (T, S), "c_from": ("NB201", <zbiór S>),
  "from_selection_source": True}`; (b) inna postać.
- **(iv) NB201 c_A / c_B.** (a) zbiór `calibrate_on` = zbiór, którego D filtruje to c (bez nowego klucza); (b)
  osobny klucz.
- **W testach:** (a) we wszystkich czterech; `test_g4d_graph.py` — 4 testy W-D5; markery na 3 testach w `test_arms.py`
  (dwa testy FCNet per T zależą od (ii), test NB201 z `len(nb) == 2` od (iii)).

### Q1-46. Sygnatura `reference_graph` (I-D6)

- **Miejsce:** `int:531` („`reference_graph(...)` z jawnym argumentem repliki”).
- **(a)** `reference_graph(strengths_by_replica: Mapping[replika, Mapping[int, Mapping[Pair, float]]], q, *,
  graph_replica) -> DomainGraph` = top q par repliki ≠ `graph_replica`, per cel; brak repliki rozłącznej →
  `ValueError`. **(b)** Wzorzec liczony z funkcji / substratów repliki (D od nowa w środku).
- **W testach:** (a); 2 testy W-D6.

### Q1-47. KG-f1 / KG-f2: `ARMS`, odmowa poza NB201, `v006.yaml`

- **Miejsce:** `int:532` (I-D7); `int:586` (W-D7); `test_arms.py::test_W_G20_arms_list_has_no_nkg` sprawdza
  dokładną krotkę 8 ramion.
- **(i)** (a) `ARMS` rozszerzone o `"KG-f1", "KG-f2"` (na końcu?); (b) osobna stała, `ARMS` bez zmian. Test listy ma
  marker do odpowiedzi.
- **(ii)** „Tylko NB201/cifar10-valid”: (a) `arm_config` rzuca `ValueError` na innej instancji; (b) ograniczenie tylko w
  `v006.yaml`. W teście: (a).
- **(iii)** „120 runów w `v006.yaml`”: nie mogę czytać `implementation/experiments/` (zakaz promptu rundy 1), więc nie
  znam schematu pliku. (a) ta część przechodzi do autora testów 3 (potok, §13.6); (b) podajcie schemat pliku
  (bez wartości).

### Q1-48. Plik sił per fold (I-D8)

- **Miejsce:** `int:536-538`.
- **(i) Nazwa pliku.** Instancje mają „/” (`"FCNet/protein"`). (a) „/” → „_”:
  `"FCNet_protein__FCNet_slice__fold.json"`; (b) inna postać.
- **(ii) Argument `instance`** przy `fold = (T, S)`: (a) S (instancja runu selekcji), `load_base_strengths(…,
  target=S, fold=(T, S))`; (b) T.
- **(iii) Zapis.** §13.2 nie zmienia sygnatury `save_base_strengths`. (a) `save_base_strengths(..., fold=(T, S))`
  zapisuje `"fold_target": T` i odmawia, gdy T ∈ `sources`; (b) inaczej.
- **(iv) „Run selekcji nie podał `fold`”.** (a) plik z `fold_target` odczytany bez `fold` → `ValueError`; (b) inne
  rozpoznanie runu selekcji (np. pozycja manifestu EX1).
- **W testach:** (a) we wszystkich; 3 testy W-D8. Test z `fold_target` dopisanym do `sources` po zapisie zakłada, że
  `strengths_hash` nie obejmuje `sources` (tak mówi §11.6).

### Q1-49. `prefix_record` (I-D12): moduł i zakres równości

- **Miejsce:** `int:552` („`prefix_record(run_record, b=100)`”), `int:599` (W-D12: „= run przy b = 100”).
- **(i) Moduł:** (a) `p3net.v006.arms` (tam jest `run_record`); (b) inny.
- **(ii) Równość:** (a) cały rekord = `run_record` runu przy b = 100 (także `final_vig`, budżet w konfiguracji);
  (b) tylko historia i zdarzenia `evaluation` (oraz pola miary); które pola?
- **W testach:** (i) (a); `test_W_D12_prefix_record_equals_run_at_b100` — (ii) (a);
  `test_W_D12_prefix_record_evaluations_are_first_100` — część wspólna obu interpretacji.

### Q1-50. `measure_source` (I-D13): nazwa instancji i seed listy

- **Miejsce:** `int:557-559`. Sygnatura `measure_source(substrate_rep1, substrate_rep2, space, contexts, *, c)` nie ma
  nazwy instancji ani seeda listy, a W-D13 każe odmówić instancji docelowej i zapisać seed w manifeście.
- **(a)** Substrat ma atrybut z nazwą instancji (jaki?), a seed listy jest dodatkowym argumentem; **(b)** inaczej.
- **W testach:** brak testu `measure_source` do odpowiedzi. `context_lists` ma 2 testy bez markera.

### Q1-51. `targets_from_v005` (I-D14): format rekordów

- **Miejsce:** `int:560-561`; `karta:207` (D-G13a).
- Test potrzebuje syntetycznych rekordów w formacie v005. Nie wolno mi czytać kodu v005 ani rekordów `c674c91e` (to
  wartości instancji docelowych). **Prośba:** schemat rekordu (pola z nazwą metody „kanoniczne P3”, seedem, śladem
  wskaźnika) albo funkcja budująca rekord syntetyczny; postać wyjścia (`{przestrzeń: {budżet: cel}}`?) i nazwa pola
  sha256.
- **W testach:** brak testu W-D14 do odpowiedzi.

### Q1-52. `test_b` (I-D16, A1): wejście, wyjście, seed, n_k < 2

- **Miejsce:** `int:566`; `rej` A1.
- **(i) Wejście:** (a) `{warstwa: [(a_i, b_i), …]}`, wartości = sumy trzech budżetów (3m) już policzone; (b) inna.
- **(ii) Wyjście:** (a) klucze `"T"`, `"SE"`, `"z"`, `"p"`; (b) inne.
- **(iii) `seed`:** (a) id kontrastu w `default_rng([20261122, seed])`; (b) pełny seed strumienia.
- **(iv) n_k < 2** („kontrast bez wyniku”): (a) `ValueError`; (b) wynik z `p = None`. Bez testu do odpowiedzi.
- **W testach:** (i)–(iii) (a); 4 testy (T, SE, z ręcznie; p = 1 w dwóch przypadkach; z = ∞ dwustronnie, p ≈ 0,5;
  determinizm).

### Q1-53. `tost` (I-D16, TOST): sygnatura, wyjście, h_k i s_k

- **Miejsce:** `int:567` (`tost(...)`); `rej` TOST; aneks 2 §2.1.
- **(i)** (a) `tost(runs_by_stratum, *, margin=0.147, n_boot=4000, seed)` z wejściem jak Q1-52 (a), wyjście z kluczami
  `"verdict"` (`"equivalent"` / `"different"` / `"inconclusive"`), `"label"` (None poza „equivalent”), `"B_bar"`
  (`Fraction`); (b) inne.
- **(ii)** Rejestr nie definiuje h_k ani s_k (raport i W „h_k ≤ s_k”). Czy s_k = c_k / n_k, a h_k = …? Bez definicji
  nie testuję h_k, s_k ani |δ̂_k| ≤ B_k.
- **W testach:** (i) (a); 3 testy (etykiety przy c = 51, 56, 40 z B̄ w ułamkach dokładnych; „different” i
  „inconclusive” bez etykiety; determinizm).

### Q1-54. `power_class` (I-D16, EX4): wejście i wyjście

- **Miejsce:** `int:567`; `rej` EX4.
- **(a)** `power_class({q: {"T": T_q, "V": (V_S1, V_S2), "s": s albo None}}) -> "power_ok" | "power_low"` (słownik
  Q1-10); **(b)** inne wejście (np. surowe runy V0 / KG) albo inne etykiety.
- **W testach:** (a); 2 testy (Moc ręcznie przy T = 0,50 i 0,45; SE_d = 0 i s = None → low).

### Q1-55. `y_pilot` (I-D16, R2-D10): sygnatura i modele cenzury

- **Miejsce:** `int:567` (`y_pilot(...)`); `rej` R2-D10 („A: skrócenie całej miary, B: skrócenie tylko osiągniętych
  celów”; „przekształć miarę V0” dla r co 1 pp).
- Nie wiem, jak dokładnie wygląda przekształcenie: mnożenie przez (1 − r)? zaokrąglenie do ewaluacji? co z 101
  w modelu B? Nie znam też sygnatury ani wyjścia.
- **(a)** Podajcie wzór obu modeli i sygnaturę; **(b)** test tylko W R2-D10 (δ = 0 przy r = 0, δ niemalejące z r) na
  wyjściu `{"delta_by_r": …}`.
- **W testach:** brak do odpowiedzi.


---

# Runda G4d-2 (2026-11-28)

**Źródła:** `notes/plans/v006/g4/v006-g4-answers.md` „Runda 12” (tabela „Autor testów 1”, „Rozstrzygnięcia
sprzeczności” R5-A–R5-C); `int` §13.8; `rej` R5, A11a, A10, R2-D10, EX4 (po poprawce); aneks 1 (tabela raportu TOST:
h_k, s_k, B_k).

**Rozstrzygnięte i odznaczone:** Q1-44 (6 testów), Q1-45 (7), Q1-46 (2), Q1-47 (2), Q1-48 (3), Q1-52 (4), Q1-53 (3),
Q1-54 (2). Q1-49: dwa testy z markerem zastąpione testami wg (b). Q1-50, Q1-51, Q1-55: dopisane testy.
- Q1-45: wpisy NB201 i FCNet per T liczone bez klucza `"fold"`; nowy test „22 wpisy”.
- Q1-47: `EXPLORATORY_ARMS`, `ARMS` bez zmian (nowy test).
- Q1-48: nazwa pliku (`base_strengths_path`) należy do skryptu potoku (T3), więc test nazwy wypadł; test
  `fold_target` zostaje bez ścieżki.
- Q1-54 / R5-A: `n_pilot = 15`, przykłady przeliczone (T = 0,45 → Moc ≈ 0,904; T = 0,40 → ≈ 0,620); nowy test:
  ten sam wynik zmienia klasę przy n_pilot = 30.
- I-D17a: dwa testy `main_measure(horizon=100)`.

### Q1-56. `prefix_record`: gdzie w rekordzie są historia i ślady wskaźników

- **Miejsce:** odpowiedź Q1-49 (b): „Gdzie rekord trzyma historię i czy zdarzenia mają indeks ewaluacji —
  NIESPRAWDZONE”; `int` §13.8.
- **(a)** klucze `"history"` (genotypy, cele) i `"traces"` (ślady HV / IGD+) w rekordzie runu, równe w prefiksie i w
  runie b = 100; **(b)** inne klucze — jakie?
- **W testach:** (a) w `test_W_D12_prefix_record_history_and_traces_equal_run_at_b100` (marker). Testy zdarzeń
  `evaluation` i pól `budget`, `evaluations_used`, `prefix_of`, pól końca runu — bez markera.

### Q1-57. `measure_source`: protokół substratu i postać wyniku

- **Miejsce:** odpowiedź Q1-50 (b): sygnatura z `instance`, `target`, `replicas`, `context_seed`; manifest z sześcioma
  polami. Nie wiem, czym jest substrat (wywoływalny genotyp → (f1, f2)? obiekt z metodą — jaką?) ani gdzie w wyniku jest
  manifest i jak nazywają się D, N, σ.
- **(a)** substrat = wywoływalny `genotyp → (f1, f2)`; wynik z kluczem `"manifest"`; **(b)** inaczej.
- **W testach:** odmowa instancji docelowej (5 przypadków) bez markera — substrat-atrapa rzuca błąd przy pierwszym
  użyciu, więc test wymaga strażnika przed ewaluacją; test manifestu z markerem (a). D, N, σ bez testu do odpowiedzi.

### Q1-58. TOST: postać `histories_by_stratum` i `per_stratum`; parametr `seed`

- **Miejsce:** odpowiedź Q1-53 (i)–(ii) (`histories_by_stratum` = SHA-256 historii per seed i ramię; wyjście
  `"per_stratum"` bez nazw pól); strumień `default_rng([TOST_SEED_V006, CONTRAST_IDS["TOST"]])`.
- **(i)** (a) `{warstwa: [(hist_KG, hist_V0), …]}` w kolejności par `runs_by_stratum`; (b) inaczej.
- **(ii)** (a) `per_stratum = {warstwa: {"h_k", "s_k", "B_k", "delta_k", …}}`; (b) inne nazwy.
- **(iii)** Czy `tost` nadal przyjmuje `seed` (Q1-53 (i) (a)), skoro strumień jest ustalony stałymi? Testy wołają
  `tost(…, seed=20261122)`.
- **W testach:** (i)–(ii) (a) w `test_W_D15_tost_per_stratum_h_s_b` (marker). N_B i B̄ (klucze z §13.8) bez markera.

### Q1-59. Cele v005: moduł, układ rekordów, wynik a plik, `cell_check`

- **Miejsce:** `int:560-561` (I-D14 bez modułu), §13.8, odpowiedź Q1-51.
- **(i) Moduł** `targets_from_traces` / `targets_from_v005`: (a) `p3net.v006.measure_base` (§13.4); (b) inny.
- **(ii) Rekordy:** (a) pliki JSON w dowolnym podkatalogu `records_root`; (b) ustalony układ (jaki?).
- **(iii) Wynik:** (a) `targets_from_v005` zwraca słownik = zawartość pliku, z budżetami jako `int` (jak
  `targets_from_traces`); (b) słownik po odczycie JSON (klucze `"50"`…) albo ścieżka pliku.
- **(iv) sha256:** (a) kanonizacja jak `strengths_hash` §11.6 (`sort_keys=True`, `separators=(",", ":")`); (b) inna.
- **(v) `cell_check`:** „zgodność z komórkami b ∈ {50, 100, 200}” — z jakimi komórkami (tabele wyników v005?) i
  z jaką tolerancją? Bez tego testuję tylko postać `{przestrzeń: {b: bool}}`.
- **W testach:** (i)–(iv) (a); 5 testów z markerem.


---

# Runda G4d-3 (2026-11-28)

**Źródła:** `notes/plans/v006/g4/v006-g4-answers.md` „Runda 13” (tabela „Autor testów 1”); `int` §13.9; `rej` R6
(R6-A, R6-B, R6-C).

**Rozstrzygnięte i odznaczone:** Q1-56 (1 test), Q1-57 (1), Q1-58 (1), Q1-59 (2: filtr rekordów, brak seeda).
Pozostałe trzy testy z Q1-59 mają teraz markery nowych pytań Q1-62 i Q1-63. Dopasowanie:
- Q1-56 (b): testy W-D12 budują plik runu `{"history": […], "v006": run_record(…)}` z `RunState.history`; log
  przycięty przed 101. zdarzeniem `evaluation` (nowy test); brak klucza `"traces"`; warunek „liczba zdarzeń
  `evaluation` = `evaluations_used`” sprawdzany w teście zdarzeń.
- Q1-57 (b): atrapa substratu z samym `query` (bez `__call__`); nowy test kluczy `D`, `N`, `sigma`, `manifest` i
  kluczy celów 0 / 1.
- Q1-58: `per_stratum` z `c_k`, `n_k`; nowy test: `tost(x) == tost(x, seed=20261122)` (`TOST_SEED_V006`,
  `rej:571`).
- Q1-59: `raw/v005_*.json` (wabiki poza `raw/` i bez prefiksu `v005_`); nowe testy: `indicator` obowiązkowy
  (`TypeError`), `cell_check` True przy prefiksach i False po zmianie celu jednego seeda o 1e-12.
- R6: nowy plik `test_g4d_traces.py` (5 funkcji, 21 przypadków).

### Q1-60. `prefix_record`: wejście i miejsce `prefix_of`

- **Miejsce:** `int` §13.9 („`prefix_record` przycina `"history"` … `mechanism_log` …”) vs I-D12
  („`prefix_record(run_record, b=100)`”); Q1-49 (b) („`"prefix_of": 350`”).
- Przyjąłem z §13.9 (runda 13 ma pierwszeństwo): wejście i wyjście = cały plik runu `{"history", "v006"}`, pola
  `budget`, `evaluations_used`, pola końca runu w `"v006"` — bez markera.
- **Otwarte:** gdzie jest `prefix_of`? **(a)** `pre["v006"]["prefix_of"]`; **(b)** najwyższy poziom pliku.
- **W testach:** (a) w `test_W_D12_prefix_record_prefix_of_field` (marker).

### Q1-61. `indicator_traces`: import, nazwy przestrzeni, podstawienie frontu, definicja śladu

- **Miejsce:** `int` §13.9, `rej` R6 W. Nie czytam `experiments/`, więc nie znam API `analysis_v005`. Nazwy funkcji
  biorę ze skryptu `g1/v006-g1-review-1.md:380-389` (źródło wtórne).
- **(i) Import:** **(a)** `from analysis_v006.traces import indicator_traces` z `implementation/experiments` na
  `sys.path`; (b) inaczej.
- **(ii) Nazwy przestrzeni:** **(a)** instancje `"<przestrzeń>/<zbiór>"` jak w `SOURCE_ONLY_GUARD` (`"FCNet/protein"`,
  `"JAHS-Bench-201/cifar10"`, `"NAS-HPO-Bench-II-Plus/cifar10"`, …); (b) nazwy v005 z `analysis_v005.spec.SPACES`
  albo nazwy configów v006 — jakie? Rekordy v005 mają `search_space` w nazewnictwie v005.
- **(iii) Atrapa frontu i granic:** testy nie mogą czytać prawdziwych frontów (NB201 cifar10-valid, FCNet, NHB-II to
  instancje docelowe). **(a)** front przez `analysis_v005.fronts.load_oracle`, granice przez `load_jahs_bounds`,
  podstawiane `monkeypatch`; metryki `metrics.IGDPlus(front)(punkty)` i `metrics.hv_jahs(punkty, granice,
  spec.HV_REF)`; (b) parametr / inny punkt podstawienia (jaki?). Strażnik w testach przerywa każdy odczyt pliku
  innego niż `.py` w trakcie wywołania. Jeśli podstawienie się nie uda, test pada, ale nie czyta danych.
- **(iv) Ślad:** **(a)** ślad[t] = wskaźnik punktów `history[:t+1]`, długość = len(history), `"hv"` bez zmiany
  znaku (skrypt R4 używał `-hv_jahs` jako „mniej = lepiej”); (b) inaczej.
- **(v) Granice JAHS:** **(a)** `load_jahs_bounds()[przestrzeń]` = ((f1_min, f1_max), (f2_min, f2_max)); (b) jaki
  format?
- **W testach:** (a) we wszystkich czterech testach `test_g4d_traces.py` (marker). Źródeł NB201 (front I-D23 jeszcze
  nie istnieje) i II-Plus w teście równości nie ma: II-Plus nie jest przestrzenią v005.

### Q1-62. Cele v005 a jeden wskaźnik na przestrzeń (R6-B)

- **Miejsce:** odpowiedź Q1-51 (runda 12): `traces = {space: {seed: {"hv", "igd+"}}}`, cele z oboma kluczami; R6-B i
  §13.9: `indicator_traces` zwraca jeden klucz.
- **(i)** **(a)** `targets_from_traces` przyjmuje i zwraca jeden klucz wskaźnika na przestrzeń, ten z śladów; (b)
  wymaga obu kluczy (wtedy sprzeczność z R6-B).
- **(ii) Sygnatura `indicator`:** Q1-51 podawało `indicator(rec)`, §13.9 mówi, że skrypt podaje
  `indicator_traces(history, space)`. Atrapa w testach przyjmuje obie formy, więc testy od tego nie zależą. Która
  obowiązuje (do karty)?
- **(iii) `cell_check` przy braku rekordu komórki** (np. brak b = 100 dla seeda): (a) False; (b) `ValueError`;
  (c) brak klucza b.
- **W testach:** (i) (a) w dwóch testach `targets_from_traces` (marker); (iii) bez testu.

### Q1-63. sha256 celów: klucze `int` w pamięci a klucze tekstowe w pliku

- **Miejsce:** §13.9 („wynik w pamięci z budżetami `int` (zapis / odczyt pliku zamienia klucze); sha256 jak
  `strengths_hash`”).
- **Fakt [SPR, Python]:** `json.dumps({50: 1, 100: 2}, sort_keys=True)` → `{"50": 1, "100": 2}` (sortowanie po
  `int`), a po odczycie z pliku → `{"100": 2, "50": 1}`. Hash obiektu w pamięci ≠ hash po odczycie pliku, więc
  weryfikacja „sha256 w pliku” z samego pliku się nie powiedzie. `strengths_hash` tego problemu nie ma (siły są
  listami `[i, j, D]`).
- **(a)** hash z obiektu w pamięci (klucze `int`); weryfikacja pliku wymaga zamiany kluczy na `int`; **(b)** hash
  z postaci tekstowej (klucze `str`, jak w pliku); **(c)** inna kanonizacja (np. lista par).
- **W testach:** (a) w `test_W_D14_targets_from_v005_sha256_and_fields` (marker).


---

# Runda G4d-4 (2026-11-28)

**Źródła:** `notes/plans/v006/g4/v006-g4-answers.md` „Runda 14” (tabela „Autor testów 1”, Q3-42); `int` §13.10.

**Rozstrzygnięte i odznaczone (wszystkie markery):** Q1-60 (1 test), Q1-61 (4), Q1-62 (2), Q1-63 (1).
- Q1-60: `pre["v006"]["prefix_of"] = 350`; plik runu w testach ma `budget` i `evaluations_used` najwyższego poziomu,
  test pól sprawdza w obu miejscach 100.
- Q1-61: `space` = nazwa instancji v006; atrapy przez `front=` / `bounds=` (bez monkeypatch); granice
  `{"f1": [lo, hi], "f2": [lo, hi]}`; nowy test `V005_KEY` (9 przestrzeni, przykład `"FCNet/protein"`); klucz v005 jako
  `space` → `ValueError`; II-Plus w testach jednego klucza i równości HV z podanymi `bounds`.
- Q1-62: jeden klucz; `indicator(history, space)`; brak rekordu komórki → `ValueError` (nowy test, b ∈ {50, 100,
  200}). Testy `targets_from_v005` używają tylko `"FCNet/protein"` z kluczem `"fcnet_protein_structure_v005"`
  (jedyny przykład w §13.10), żeby nie zgadywać innych kluczy v005.
- Q1-63: sha256 z kluczami `str`; nowy test: zapis do JSON → odczyt → przeliczony hash = zapisany.
- W-D20 (Q3-42): `indicator_traces` dla `NB201/cifar100` i `NB201/ImageNet16-120` czyta plik atrapy I-D23
  z `front_dir = tmp_path` (różne fronty dla obu zbiorów); pusty `front_dir` → wyjątek.

### Q1-64. `V005_KEY` w `targets_from_v005`, nazwa dla `indicator`, brak pliku frontu

- **Miejsce:** §13.10 („`spaces` = nazwy instancji v006, rekordy wybierane po `search_space == V005_KEY[space]`”;
  `V005_KEY` opisane przy `indicator_traces` w `experiments/analysis_v006/traces.py`).
- **(i)** `targets_from_v005` jest w `p3net.v006.measure_base` (lib), a `V005_KEY` przy `indicator_traces`
  (experiments). Skąd lib bierze mapę: (a) kopia stałej w `measure_base`, zgodność sprawdzana testem; (b) parametr;
  (c) import z `experiments`. Od tego zależy, czy test może sprawdzić `V005_KEY` dla wszystkich 9 przestrzeni
  w `targets_from_v005`.
- **(ii)** Jaką nazwę dostaje `indicator` w `targets_from_v005`: (a) nazwę instancji v006 (`space` z `spaces`);
  (b) klucz v005 z rekordu. Atrapa przyjmuje obie, więc testy od tego nie zależą.
- **(iii)** Brak pliku I-D23 w `front_dir`: (a) `FileNotFoundError`; (b) `ValueError`. Test wymaga dziś tylko
  wyjątku (bez AssertionError strażnika).
- **(iv)** Czy `indicator_traces` sprawdza przy odczycie pliku I-D23 `sha256` frontu albo pole `search_space`? Bez
  testu do odpowiedzi.
- **W testach:** brak markerów.


---

# Runda G4d-5 (2026-11-28)

**Źródła:** `notes/plans/v006/g4/v006-g4-answers.md` „Runda 15”; `int` §13.11.

**Rozstrzygnięte:** Q1-64 (i)–(iv), bez markerów do zdjęcia.
- (i) `V005_KEY` importowane z `p3net.v006.measure_base` (także w `test_g4d_traces.py`); nowy test pełnej tabeli
  9 przestrzeni; nowy test `targets_from_v005` na rekordach syntetycznych dla wszystkich 9 kluczy (ślady przesunięte
  per przestrzeń, więc pomylenie przestrzeni zmienia cele).
- (ii) atrapa `indicator` przyjmuje już tylko nazwę instancji v006; klucz v005 kończy test błędem.
- (iii) brak pliku I-D23 → `FileNotFoundError` (także przy obecnym pliku drugiego zbioru).
- (iv) `search_space != space` → `ValueError`; sha256 `front` ≠ zapisanemu → `ValueError` (front zmieniony o 1e-9
  albo zmieniony hash).

**Nowe pytania:** brak.


---

# Runda G4d-7 (2026-11-28)

**Źródła:** `notes/plans/v006/g4/v006-g4-answers.md` „Runda 17” (I1-13–I1-16); `int` §13.13.

**Dopasowane:**
- I1-16: `test_W_D15_tost_default_seed_is_tost_seed_v006` na danych prawie ciągłych: 10 warstw × 30 par, sumy 0–300.
  Seedy 1, 2, 3 muszą każdy dać inne `"ci"` niż 20261122. Rachunek referencyjny jest w `_v006_s1_i1_16_reference.py`
  (bootstrap mój, nie implementacji): 2 954 różne T*, 0 z 10 seedów z tym samym CI.
- I1-15: `"N"` = `{0: {pair: float}, 1: {pair: float}}`. Przy identycznych replikach N = 0 dla każdej pary. Nowy test:
  replika 2 z szumem nieaddytywnym daje σ > 0 i N ≠ 0.
- I1-13: `None` na najwyższym poziomie dla `diagnostics`, `resources`, `evaluation_metrics` (w atrapie pliku b = 350
  mają wartości ≠ None), a w `"v006"` także dla `shadow_evaluations` i `shadow_checks`.
- I1-14: nowy test `test_b(..., contrast=…)`: p zależy od strumienia (`"H1'"` ≠ `None`, `"H1'"` ≠ `"H2'"`,
  `"H2'"` ≠ `"TOST"` dla co najmniej jednego z seedów 1–5); T, SE i z od strumienia nie zależą.

### Q1-65. `measure_source`: pary N a pary D

- **Miejsce:** §13.13 („N = `noise_level` (D-G3: ta sama formuła co D …)”). Nie podano, dla jakich par liczone jest N.
- **(a)** te same pary co D (te same konteksty), więc klucze N = klucze D; **(b)** inny zbiór par, jaki?
- **W testach:** (a) w `test_W_D13_measure_source_noise_has_same_pairs_as_d` (marker). Pozostałe testy N wymagają
  tylko par ⊆ pary przestrzeni.


---

# Runda G4d-8 (2026-11-28)

**Źródła:** `notes/plans/v006/g4/v006-g4-answers.md` „Runda 18”; `int` §13.14.

**Rozstrzygnięte i odznaczone:** Q1-65. Z `test_W_D13_measure_source_noise_has_same_pairs_as_d` zdjąłem marker.
W odpowiedzi zbiór par N jest oznaczony jako [MÓJ WNIOSEK] autora kart („karta nie mówi wprost”), więc ten test
sprawdza interpretację z §13.14, a nie zapis karty. Do ewentualnego dopisania w karcie D-G3.

**Nowe pytania:** brak.


---

# Runda G4d-9 (2026-11-28)

**Źródła:** `int` §13.16; `rej` R8-A (`g1/v006-g1-decisions.md:664`).

**Nowe testy (6 funkcji, 14 przypadków) w `test_g4d_stats.py`:**
- przykład regresji z R8-A daje `ValueError` w `test_b` i w `tost`;
- wartości niecałkowite (117,33; 351,5; 0,1; −2,25) w jednej warstwie dają `ValueError` z nazwą warstwy;
- `float` o wartości całkowitej daje wynik równy wejściu `int` (w `test_b` także z `contrast`, w `tost` cały wynik);
- `main_measure_sum`: wartości 521, 191, 1 053 i 303 dla h = 350 i h = 100, typ `int`,
  `main_measure = suma / 3`, a dla IGD+ 51 + 191 + 351 = 593.

### Q1-66. Komunikat `ValueError`: indeks pary

- **Miejsce:** §13.16 („`ValueError` z nazwą warstwy i indeksem pary”).
- Nie podano, czy indeks pary jest liczony od 0 (pozycja w liście), czy od 1, ani w jakiej postaci trafia do
  komunikatu.
- **(a)** od 0, np. `"warstwa_zla[4]"` albo `"pair 4"`; **(b)** od 1.
- **W testach:** sprawdzana jest tylko nazwa warstwy (`match="warstwa_zla"`), bez markera; indeks dopiszę
  po odpowiedzi.


---

# Runda G4d-10 (2026-11-29)

**Źródła:** `int` §13.16 (Q1-66), §13.17; `rej` R8-E (`g1/v006-g1-decisions.md:683`).

**Rozstrzygnięte:** Q1-66. `test_R8_A_non_integer_value_raises_with_stratum_name` (8 przypadków) sprawdza teraz
„pair 4” (zła para na pozycji 4, licząc od 0) i brak „pair 5”.

**Nowy plik `test_g4d_nb201_encoding.py`** (10 funkcji) ma dwie atrapy: funkcję celu i substrat, które przyjmują
wyłącznie genotypy z nazwami operacji, a każdy inny kończą błędem. Pokrycie wg punktów zadania:
- (a), (b): `context_lists`, `pair_strength` (15 par), `noise_level`, `noise_strength`, `sigma_estimate`,
  `calibrate_from_replicas`, `measure_source`;
- (c): żaden genotyp bez ścieżki 0 → 3 nie trafia do f ani do `query`, z warunkiem wstępnym, że taka komórka
  występuje w siatce przypadków;
- (d): przy f addytywnym D = 0 dla każdej pary, także w `measure_source`;
- (e): wynik na nazwach operacji = wynik na domenach 0–4, dla par bez krawędzi 3 i kontekstów z krawędzią
  (0,3) ≠ `'none'`. Tylko tam reguła komórki nie zmienia zbioru przypadków [MÓJ WNIOSEK z G0-6].

### Q1-67. Skąd pomiar wie, że przestrzeń ma komórkę NB201 (G0-6), i kolejność krawędzi

- **Miejsce:** §13.17 („reguła NB201 … stosowana do genotypu w kodowaniu wartości; przestrzenie bez komórki — bez
  ograniczenia”); `int:44-47` (`pair_strength`: „Komórki niepoprawne pomijane (G0-6)”). Sygnatury nie mają parametru
  poprawności.
- **(i)** Jak rozpoznawana jest przestrzeń z komórką:
  - **(a)** po domenach (6 zmiennych, każda z domeną `("none", "skip_connect", "nor_conv_1x1", "nor_conv_3x3",
    "avg_pool_3x3")`), czyli przestrzeń zbudowana w teście z `SearchSpace(domains=…)` działa jak NB201;
  - (b) po obiekcie przestrzeni v005 albo jego atrybucie (jakim? jak test ma go zbudować bez danych?);
  - (c) po parametrze (jakim?).
- **(ii)** Kolejność krawędzi: testy przyjmują (0,1), (0,2), (1,2), (0,3), (1,3), (2,3), za
  `g0/v006-g0-checks/nb201_dep.py:3-4` (źródło wtórne o v005 `benchmarks`). Czy reguła v006 używa tej kolejności?
- **W testach:** (i) (a) i (ii) w dwóch testach (c) (marker Q1-67). Testy (a), (b), (d), (e) od tego nie zależą:
  w (e) są wyłącznie komórki z bezpośrednią krawędzią 0 → 3.


---

# Runda G4d-11 (2026-11-29)

**Źródła:** `notes/plans/v006/g4/v006-g4-answers.md` „Runda 25”; `int` §13.17 (uzupełnienie Q1-67).

**Rozstrzygnięte i odznaczone:** Q1-67.
- Z obu testów (c) w `test_g4d_nb201_encoding.py` zdjąłem markery: komórka jest rozpoznawana po domenach, jak
  `_is_cell_space` v005.
- Źródłem kolejności krawędzi w docstringu i w COVERAGE_1.md jest teraz
  `implementation/lib/src/p3net/v005/common.py:22` (`CELL_EDGES`), [SPR autora kart] wg §13.17; kodu nie czytałem.
  Wcześniejsze źródło wtórne (`nb201_dep.py`) usunięte.

**Nowe pytania:** brak.


---

# Runda R9-1 (2026-11-29)

**Źródła:** `int` §13.19; rejestr G1 R9 (R9-A–R9-F), SP2, G1-V15, A8-I; karta grafu D-G3, D-G4, D-G4a, D-G5; szkic
`g6a/v006-g6a-round-r9-draft.md` (tylko jako źródło wartości `SELECTION_GRID`, `:39`).

**Markery:** brak — żaden test nie zależy od pytań poniżej (sprawdzane są tylko klucze albo przypadek jest pominięty).

## Q1-68 — wartości manifestu `calibrate_n`

`calibrate_n(substrates, space, *, target, contexts, n_grid, c_grid, q_grid)` nie przyjmuje seeda kontekstów ani
numeru repliki, a manifest ma mieć `context_seed`, `context_generator`, `n_contexts_list`, `graph_replica` (§13.19
„Wyjście”).
- (i) `context_seed` / `graph_replica`: (a) stałe `BASE_CONTEXT_SEED` / `NB201_GRAPH_REPLICA` niezależnie od wejścia;
  (b) nowe parametry wywołania (jakie?); (c) inaczej.
- (ii) `n_contexts_list`: (a) `len(contexts)`; (b) stała `N_CONTEXT_LIST`.
- **W testach:** `test_W_D21_output_and_manifest_fields` sprawdza tylko obecność tych kluczy, bez wartości.

## Q1-69 — `p_plus` i `edges` przy braku c

§13.19 krok 3: „c_k = `None` → (źródło, m, k) „brak c”, bez D”. Jakie są wtedy `per_source[src][m]["p_plus"][k]`
i `["edges"][k]`: (a) `None`; (b) brak klucza k; (c) 0 i `{}`; (d) inaczej? Czy `sigma[k]` jest raportowane?
- **W testach:** `test_W_D21_no_c_at_every_m_fails_all_n_and_continues` sprawdza `c[k] is None` i J = `None`, nie
  sprawdza `p_plus`, `edges`, `sigma` celu bez c.

## Q1-70 — `targets_from_traces(seeds=…)` z innym zbiorem niż dwa nazwane

§13.19 I-D27 opisuje `seeds=V005_SEEDS` (domyślne) i `seeds=NB201_TARGET_SEEDS`. Czy inny zbiór w parametrze
(np. `range(1, 31)`) jest (a) odrzucany `ValueError` niezależnie od śladów; (b) dozwolony, a wymaganie dotyczy
zgodności śladów z parametrem?
- **W testach:** sprawdzam tylko niezgodność śladów z `seeds=NB201_TARGET_SEEDS` (4 przypadki) i zachowanie domyślne.

## Uwagi bez pytania

- `SELECTION_GRID`: §13.19 nie podaje modułu stałej; testy nie importują jej, sprawdzają klucze q wyjścia =
  (5, 10, 20, 30, 50, 75) wg szkicu R9 (`g6a/v006-g6a-round-r9-draft.md:39`) i domyślnej siatki `select_q`
  (`int:62`).
- W-D21 (d): przypadku „brak c tylko przy małym n, większe n przechodzi” nie skonstruowałem. Na atrapie, w której
  szum dotyka tylko kontekstów z początku listy, D szumu > 0 utrzymuje się przy każdym większym m, a σ maleje,
  więc brak c przy małym m pociąga brak c przy 2m [MÓJ RACHUNEK]. Test (d) sprawdza brak c przy każdym m jednego
  (źródło, cel): kalibracja nie przerywa się, wszystkie m obu źródeł są w `per_source`, żadne n nie przechodzi.
- W-D21 (b), (e): „przed jakimkolwiek zapytaniem” przy za krótkiej liście kontekstów to mój wniosek z numeracji
  kroków 1 → 2 → 3 §13.19 (przy strażniku celu jest to zapis wprost).


---

# Runda R9-2 (2026-11-29)

**Źródła:** `int` §13.20; `g4/v006-g4-answers.md` runda 33 (Q1-68–Q1-70).

**Rozstrzygnięte:** Q1-68 (wymagane `context_seed`, `graph_replica`; manifest z argumentów, `len(contexts)`,
`CONTEXT_GENERATOR`), Q1-69 (brak c: `c`, `p_plus`, `edges` = None, `sigma` policzone), Q1-70 (zamknięta lista seedów).
Testy w `test_r9_calibration.py` (opis w COVERAGE_1.md, stan R9-2).

**Założenie bez pytania:** `CONTEXT_GENERATOR` i `V005_SEEDS` importuję z `p3net.v006.measure_base` (odpowiedź
Q1-68 wskazuje `measure_base.py:117`; moduł `V005_SEEDS` wynika z sygnatury `targets_from_traces` w tym module).
Manifest sprawdzam dodatkowo przez równość z polem `measure_source`, które nie zależy od miejsca stałej.

**Nowe pytania:** brak.


---

# Runda R11-1 (2026-11-30)

**Źródła:** `int` §13.22; rejestr R11 (R11-A–R11-J), R9-G; karta D-G3, D-G4, D-G4a–D-G4f, D-G10a.

## Q1-71 — odmowa mapy z brakującą / obcą parą w `calibrate_c_quantile`

I-D31: „`contexts` = lista albo mapa `{(i, j): lista}` jak w I-D33”. I-D33 wymaga `ValueError` przed zapytaniem przy
braku pary albo obcej parze. Czy dotyczy to także kalibracji?
- (a) tak, ta sama kontrola; (b) nie — liczone są pary z mapy; (c) inaczej.
- **W testach:** (a) w `test_W_D25_map_with_missing_or_foreign_pair_raises` (2 przypadki, marker).

## Q1-72 — „porządek leksykograficzny” w `pair_contexts`

Na nazwach operacji kolejność domeny ≠ kolejność alfabetyczna.
- (a) po pozycji wartości w domenie (iloczyn kartezjański domen, ostatnia zmienna najszybciej); (b) po samej wartości.
- **W testach:** (a) w `test_W_D26_lexicographic_order_follows_domain_order` (marker). Pozostałe testy W-D26 używają
  domen rosnących, gdzie oba porządki są tożsame. Kolejność nie wpływa na D, wpływa na powtarzalność pliku.

## Q1-73 — reguła `context_mode` i `context_seed` przy mapie

- (i) `"context_mode"`: (a) wynika z postaci: lista → "sampled", mapa → "all"; (b) osobny parametr (jaki?).
- (ii) `context_seed` w wywołaniu z mapą wszystkich kontekstów (nie ma losowania): (a) nadal wymagany `int`;
  (b) `None` dozwolone. Co wtedy w manifeście (`context_seed`, `context_generator`)?
- **W testach:** (i) (a) w `test_W_D27_manifest_context_mode` (2 przypadki, marker). (ii): testy zawsze podają `int`
  i nie sprawdzają manifestu `context_seed` / `context_generator` przy mapie.

## Q1-74 — `n_contexts` w manifeście przy mapie

„liczba albo mapa par”: (a) `{(i, j): liczba}` w pamięci; (b) klucze tekstowe (jakie?), bo manifest trafia do JSON;
(c) lista `[i, j, liczba]`.
- **W testach:** (a) w `test_W_D27_manifest_map_n_contexts` (marker).

## Q1-75 — wynik i moduł `_measure_core`

I-D34 podaje sygnaturę `_measure_core(rep1, rep2, space, contexts, c)`, bez modułu i postaci wyniku.
- (a) `p3net.v006.measure_base`, wynik = mapa z kluczami "D", "N", "sigma" jak w `measure_source`; (b) inaczej.
- **W testach:** (a) w `test_I_D34_core_equals_measure_source` (2 przypadki, marker). Moduł `measure_base` przyjęty też
  w dwóch testach bez markera (sygnatura, brak strażnika): `measure_source` z tego modułu = strażnik + rdzeń.

## Uwagi bez pytania

- **W-D26, 15 625 ustawień:** `pair_strength` na 15 625 kontekstach to 12,5 mln obliczeń f na parę i kierunki razem
  [MÓJ RACHUNEK: 15 625 · 10 · 10 · 4 · 2], za długo na test poziomu 1. Cała siatka policzona referencją wektorową testu
  (3 pary); `pair_strength` na obu listach porównany na przestrzeni (3, 2, 4, 2).
- **σ przy mapie:** nie sprawdzam wzoru, tylko zgodność lista ↔ mapa ↔ rdzeń (§13.22 nie zmienia σ z I-D25).
- **`pair_contexts(space, j, i)` i i = j:** nieopisane, bez testu.


---

# Runda R11-2 (2026-11-30)

**Źródła:** odpowiedzi autora 2026-11-30 na Q1-71–Q1-75 (treść z polecenia rundy R11-2; pierwszeństwo przed `int` §13.22).

**Rozstrzygnięte i odznaczone (markerów `needs_clarification` w testach sesji 1: 0):**
- **Q1-71 (a):** `calibrate_c_quantile` odmawia mapy z brakującą albo obcą parą jak `measure_source`.
- **Q1-72 (a):** porządek w `pair_contexts` po pozycji wartości w domenie.
- **Q1-73:** (i) (a) `context_mode` wynika z postaci (lista → "sampled", mapa → "all"); (ii) przy mapie
  `context_seed` = `None`.
- **Q1-74 (c):** `n_contexts` przy mapie = lista `[[i, j, liczba], ...]` posortowana po (i, j).
- **Q1-75 (a):** `_measure_core` w `measure_base`, wynik = mapa z kluczami "D", "N", "sigma".

## Q1-76 — liczba w `context_seed` przy mapie i `context_generator`

Odpowiedź Q1-73 (ii) „przy mapie `context_seed` = `None`” czytam: wywołujący podaje `None`, manifest ma `None`
[MÓJ WNIOSEK].
- (i) Wywołanie z mapą i `context_seed` = liczba: (a) `ValueError`; (b) przyjęte, w manifeście `None`;
  (c) przyjęte, w manifeście podana liczba. A lista z `context_seed=None`: (a) `ValueError`; (b) przyjęte?
- (ii) `context_generator` w manifeście przy mapie (nic nie jest losowane): (a) bez zmian; (b) `None`.
- **W testach:** przy mapie zawsze `None`, przy liście zawsze liczba; (i) i (ii) bez testu i bez markera.


---

# Runda R11-3 (2026-11-30)

**Źródło:** odpowiedź autora 2026-11-30 na Q1-76 (treść z polecenia rundy R11-3).

**Rozstrzygnięte:** Q1-76 zamknięte.
- (i) (a) mapa i `context_seed` = liczba → `ValueError` przed pierwszym zapytaniem; lista i `context_seed=None` →
  `ValueError` przed pierwszym zapytaniem.
- (ii) (b) przy mapie `context_generator` w manifeście = `None`.

Testy w `test_r11_calibration.py` (opis w COVERAGE_1.md, stan R11-3).

**Nowe pytania:** brak.


---

# Runda R13-1 (2026-11-30)

**Źródła:** interfejs §13.22 (I1-18 (b)) i §13.23 (I-D37–I-D40, W-D30, W-D31, R12-C); rejestr R5-B, G1-O10, A7, R12-A, R12-C;
karta D-G4f, D-G10a. Testy w `test_r13_oracle.py` i `test_r11_calibration.py` (opis w COVERAGE_1.md, stan R13-1).

## Q1-77 — sygnatury i postać pliku `save_oracle_strengths` / `load_oracle_strengths`

I-D38 podaje nazwy funkcji, katalog i pola, bez sygnatur, wyniku i zapisu `<instancja>` w nazwie.
- (i) Zapis: (a) `save_oracle_strengths(base_strengths, *, root, target, q_star, manifest)`, nazwa pliku tworzona w funkcji;
  (b) `save_oracle_strengths(base_strengths, path, *, target, q_star, manifest)` jak `save_base_strengths`;
  (c) argument = cały wynik `measure_oracle`.
- (ii) Odczyt: (a) `load_oracle_strengths(path, *, target)` → mapa z `"base_strengths"`, `"q_star"` (I-B6 bez `q_r_star`);
  (b) `load_oracle_strengths(target, *, root)`.
- (iii) `<instancja>` = `<przestrzeń>__<zbiór>` (jak §12.1), `strengths` = `{"f1": [[i, j, D], …], "f2": …}` (jak I-B6),
  manifest pod kluczem `"manifest"`: tak?
- **W testach:** (i) (a), (ii) (a), (iii) tak, w dwóch adapterach `_save`, `_load` (zmiana odpowiedzi = zmiana w jednym
  miejscu); (i) (a), bo polecenie R13 mówi „katalog … jest parametrem (root)”. Marker: 22 przypadki W-D31 / I-D40.

## Q1-78 — suma pliku oracle i rodzaj odmowy w `load_base_strengths`

- (i) Co obejmuje `strengths_hash`: (a) `{"strengths", "q_star"}`; (b) `{"strengths", "q_star", "q_r_star"}` jak I-B6; (c) tylko
  `strengths`; (d) także `target` / `manifest`. Skutek praktyczny: przy (c) podmiana `q_star` w pliku nie jest wykrywana.
- (ii) `load_base_strengths` jest „bez zmian”, a plik oracle nie ma `sources` ani `q_r_star`: czy odmowa ma być `ValueError`
  (wtedy może wymagać zmiany kodu), czy wystarczy dowolny wyjątek?
- (iii) Czy `load_base_strengths` ma odrzucać plik I-B6 z dopisanym `"oracle": true` (tak oznaczają plik testy sesji 3,
  `test_v006_g4d.py::_with_oracle_flag`), a `load_oracle_strengths` taki plik przyjmować? Po I-D39 plik oracle powstaje
  tylko przez `save_oracle_strengths`.
- **W testach:** (i) (a) albo (b): zmiana `q_star` → `ValueError` (1 przypadek z markerem); dokładna formuła sumy bez testu.
  (ii) `ValueError` albo `KeyError` (przypadek ma marker Q1-77, zależy też od Q1-78 (ii)). (iii) bez testu.

## Q1-79 — NHB-II i II-Plus a `EXCLUDED_EVERYWHERE`

I-D37 (1) odrzuca zawsze nazwy z `EXCLUDED_EVERYWHERE`. Według I-S7 (runda 3) i `rej:186` „Wykluczone wszędzie” zawiera
`NAS-HPO-Bench-II/cifar10` i `NAS-HPO-Bench-II-Plus/cifar10`, a te cele mają mieć oracle (A7, R12-C; `rej:186`: „wyjątek: oracle”).
- (a) W oracle zawsze odrzucane jest tylko `NB201/cifar10`; NHB-II i II-Plus podlegają (3); (b) literalnie (1), czyli oracle
  na NHB-II i II-Plus niemożliwy; (c) inna zawartość stałej (której treści nie widzę).
- **W testach:** (a) w `test_W_D30_nhb_targets_accepted_after_g6b` (2 przypadki, marker). Odmowa tych nazw bez hasha G6b
  obowiązuje w każdym wariancie (bez markera).

## Q1-80 — odmowy kontekstów i manifest w `measure_oracle`

- (i) Czy odmowy `measure_source` (brak / obca para, pusta lista, mapa z liczbowym seedem, lista z `None`) obowiązują też
  `measure_oracle`: (a) tak, przed pierwszym zapytaniem; (b) tylko te z rdzenia (które?).
- (ii) Manifest oracle: czy zawiera `target`, `measured_at`, `g6b_hash_at`?
- (iii) „bez drugiej repliki” (R12-C): co podaje wywołujący jako `rep2`: (a) ten sam obiekt co `rep1`; (b) `None`?
- **W testach:** (i) (a) w `test_W_D30_context_errors_refused_before_query` (5 przypadków, marker). (ii) bez testu. (iii) (a) bez
  markera: ten sam obiekt jako obie repliki daje σ = 0 z definicji σ; wywołanie z `rep2=None` bez testu.

## Uwagi bez pytania

- **Pusta lista zamiast mapy** (`contexts=[]`): I1-18 (b) mówi o mapie; bez testu.
- **σ = 0 i pusta lista pary w `calibrate_c_quantile`:** czytam I1-18 (b) bezwarunkowo, więc `ValueError`, nie 0,0.
- **Czas bez strefy, przyrostek „Z”:** reguła `stages._time` nie jest opisana; testy używają ISO 8601 ze strefą i zakładają
  porównanie chwil, nie napisów [MÓJ WNIOSEK].
- **Nadpisanie istniejącego pliku oracle, brak katalogu `root`, instancja wykluczona w `save_oracle_strengths`:** nieopisane, bez testu.


---

# Runda R13-2 (2026-12-01)

**Źródło:** odpowiedzi autora 2026-11-30 / 2026-12-01 na Q1-77–Q1-80 (treść z polecenia rundy R13-2, przekazana przez
koordynatora; pierwszeństwo przed §13.23).

**Rozstrzygnięte i odznaczone (markerów `needs_clarification` w testach sesji 1: 0):**
- **Q1-77:** `save_oracle_strengths(base_strengths, path, *, target, q_star, manifest)`, `load_oracle_strengths(path, *, target)`
  → `{"base_strengths", "q_star"}`; `path` = plik `oracle__<przestrzeń>__<zbiór>.json`, katalog i nazwę wybiera wywołujący.
- **Q1-78:** `strengths_hash` jak w bazie, obejmuje `q_star`; `load_base_strengths` na pliku oracle → `ValueError`; plik bazy
  z dopisanym `"oracle": true` → `ValueError` w `load_oracle_strengths` (zła suma).
- **Q1-79:** zawsze odrzucane tylko `NB201/cifar10` i nazwy spoza znanych; NHB-II i II-Plus jak pozostałe cele.
- **Q1-80:** odmowy kontekstów i `context_seed` jak w `measure_source`; manifest oracle zawiera `target`, `measured_at`,
  `g6b_hash_at`; bez drugiej repliki rep2 = rep1 (σ = 0).

**Uwagi bez pytania:**
- Odmowa pliku bazy z flagą „przez sumę” wymaga, żeby suma oracle różniła się od sumy bazy także przy `q_r_star = null`
  (np. `{"strengths", "q_star"}` bez `q_r_star`) [MÓJ WNIOSEK]. Dokładna formuła bez testu.
- `target` w manifeście oracle sprawdzany jako równy instancji mierzonej [MÓJ WNIOSEK z G1-O10].

**Nowe pytania:** brak.
