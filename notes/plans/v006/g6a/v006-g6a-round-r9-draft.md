# v006 G6a — szkic rundy R9: pomiar bazy NB201, kalibracja n, cele NB201, moduł oracle (2026-11-29)

**SZKIC.** Decyzje autora z 2026-11-29 zapisane w rejestrze R9 (`g1/v006-g1-decisions.md`, zapis „zapisz” 2026-11-29); ~~nie decyzja~~ — pozostała treść (I-D24–I-D27, W) to propozycja do §13.19. Przygotowany na polecenie autora „przygotuj równoległe kroki 2, 3 i 6” (2026-11-29). Po
decyzjach autora (pozycje [otwarte]) i „zapisz” treść trafia do `g3/v006-interfaces.md` jako §13.19, potem prompty
T1 / T3 → sumy kontrolne SHA-256 testów → I1 / I2. Do tego czasu żaden plik interfejsów, rejestru ani kodu się nie
zmienia.

## 0. ~~Dlaczego jedna runda~~ → dwie rundy (odpowiedź autora 2026-11-29): **R9** = §1–§3 (blokuje EX2 / EX4), **R10** = §4 oracle (blokuje EX5)

- [SPR] Brak skryptu, który woła `measure_source`, `calibrate_from_replicas` i `save_base_strengths`: wywołania
  istnieją tylko w `p3net/v006/graph.py`, `measure_base.py`, `stages.py` (grep 2026-11-29 po `experiments/scripts`
  i `lib/src/p3net/v006`). Bez tego nie powstanie żadna baza, więc EX2, EX4 i EX5 (ramiona KG) nie mają pliku bazy.
- [SPR] `targets_from_traces` przyjmuje wyłącznie seedy 62–91 (`measure_base.py:139-140`), a cele NB201 mają pulę
  182–211 (A8-I, `g1:304-311`). Ścieżka celów NB201 nie istnieje.
- [SPR] W EX5 plik oracle = D instancji runu (NB201 cifar100 / ImageNet16-120), zmierzone jako baza innego foldu
  (R5-B, `g1:631`). Moduł oracle zależy więc od tego samego sterownika pomiaru.
- [SPR] G1-V15 (`g1:147`) podaje tylko kryterium (Jaccard top q % ≥ 0,9 między n a 2n dla każdego q siatki), bez
  siatki n, bez reguły filtra i bez kolejności względem c. Według `CLAUDE.md` §4 implementujący tego nie rozstrzyga.
- ~~[MÓJ WNIOSEK] Jedna runda (interfejs → testy → implementacja) zamiast trzech oszczędza dwa cykle autorów testów.~~
  → dwie rundy; skutek: dwa commity kodu, fronty NB201 przebudowane po każdym (albo raz, po R10, jeśli EX2 / EX4 nie
  potrzebują frontów — NIESPRAWDZONE).

## 1. Kalibracja n (G1-V15) — I-D24 [propozycja]

- **Wejście.** Źródła NB201 cifar100 i ImageNet16-120, replika grafu 777 (D-G3), lista kontekstów
  `context_lists(space, N_MAX_KAL, seed=…)`; dla n bierzemy **pierwsze n** kontekstów listy (spójnie z SP2: „pierwsze n
  kontekstów z ustalonej listy”).
- **Siatka n.** ~~[otwarte, pytanie A] propozycja~~ → **odpowiedź autora 2026-11-29 (AskUserQuestion; zapis w rejestrze po „zapisz”):** n ∈ {2, 4, 8, 16, 32}, porównanie n vs 2n (2n ≤ 64).
- **D w kalibracji.** ~~[otwarte, pytanie B] (a) D bez filtra B — n nie zależy od c; (b) D z filtrem przy c kalibrowanym
  osobno dla każdego n.~~ → **odpowiedź autora 2026-11-29: (b) z filtrem, c per n.** Skutki: kalibracja n czeka na siatkę c
  (R8-B, po D-G4c); dla każdego n i źródła: σ (`sigma_estimate`) i c (`calibrate_from_replicas`, 777 vs 888) na
  kontekstach n, potem D z filtrem (c_n, σ_n). Brak c dla któregoś n → ~~[otwarte]~~ **odpowiedź autora 2026-11-29: to n nie przechodzi**;
  stop tylko, gdy żadne n siatki nie przechodzi; brak c raportowany per n i źródło. ~~Remisy po filtrze (pary z D = 0) rozstrzyga `top_k_edges` — do sprawdzenia
  w kodzie przed interfejsem.~~ → [SPR, `graph.py:473-482`] `top_k_edges` rankuje tylko pary z D > 0 (P⁺),
  k = `k_edges(q, |P⁺|)`, remis na progu bierze wszystkie pary z D ≥ progu; |P⁺| = 0 → zbiór pusty. Przy I1-08
  Jaccard(∅, ∅) = 1,0 (`analysis.py:136-137`), więc **małe n, przy którym filtr zeruje wszystkie pary w n i w 2n,
  przechodzi kryterium trywialnie** [MÓJ WNIOSEK]. ~~[otwarte, pytanie C]~~ → **odpowiedź autora 2026-11-29:** porównanie przechodzi tylko przy
  |P⁺_n| > 0, |P⁺_2n| > 0 i J ≥ 0,9; raport podaje |P⁺| obok J; konwencja I1-08 zostaje tylko dla walidacji filtra.
- **Kryterium.** Dla każdego źródła, każdego celu (f1, f2) i każdego q ∈ `SELECTION_GRID` = (5, 10, 20, 30, 50, 75):
  Jaccard(`top_k_edges(D_n, q)`, `top_k_edges(D_2n, q)`) ≥ 0,9. n_kal = najmniejsze n siatki, przy którym kryterium
  zachodzi we wszystkich 2 × 2 × 6 = 24 porównaniach. Remisy: reguła `top_k_edges` (bez zmian). Brak n w siatce → stop
  do decyzji autora, bez wartości (jak D-G4a).
- **Wyjście.** `{"n_kal", "jaccard": {źródło: {cel: {q: {n: J}}}}, "grid", "context_seed", "graph_replica",
  "manifest"}`; plik objęty hashem G6a.
- **W (propozycja).** W-D21: n_kal najmniejsze spełniające; konteksty n są prefiksem listy 2n; tylko źródła NB201
  (`SOURCE_ONLY_GUARD`); brak n → brak wartości i log; determinizm przy tym samym seedzie.
- **Koszt.** [SZACUNEK] NB201 = odczyt tablicy; minuty CPU na źródło. NIESPRAWDZONE; pomiar czasu przed „uruchom”.

## 2. Sterownik pomiaru bazy — I-D25 [propozycja]

- **Kolejność dla NB201** (`calibration_plan`, D-G4d): c_A na szumie cifar100 (777 vs 888), walidacja na
  ImageNet16-120, i odwrotnie; siatka c [otwarte: R8-B, po D-G4c]; potem `measure_source` przy n = n_kal i c danego
  źródła → `save_base_strengths` (plik sił per fold, S3).
- **Zakres w tej rundzie.** Tylko źródła NB201 (potrzebne przed G6a: EX2, EX4, EX5). JAHS, FCNet, NHB: ten sam
  sterownik, uruchamiany po G6a (R2-D4 krok 3); w tej rundzie testy na substratach zastępczych.
- **W (propozycja).** W-D22: sterownik wykonuje wpisy `calibration_plan` w kolejności; brak c → brak bazy dla tego
  źródła (D-G4a) i log; manifest zawiera n, c, σ, seed kontekstów, `graph_replica`, commit.

## 3. Cele NB201 (A8-I) — I-D26 [propozycja]

- Kanoniczne P3 (kod metod = `c674c91e` co do AST, R2-D17; adapter źródeł v006) na cifar100 i ImageNet16-120,
  seedy 182–211, b = 350; cele @50, @75, @100, @200, @350 z prefiksu (A8-I przy b-1).
- Nowa funkcja (np. `targets_nb201_sources`) albo parametr seedów w `targets_from_traces` — [otwarte dla implementacji:
  bez zmiany zachowania dla 62–91; wybór w interfejsie, nie u implementującego].
- Koszt z A8-I: ≈ 0,04 worker-h [SPR, `g1:308`, SZACUNEK z rejestru].
- **W (propozycja).** W-D23: seedy dokładnie 182–211; przy (b-1) cele @50–@100 z b = 350 równe celom z prefiksu (A8-I W);
  hash celów w manifeście G6a.

## 4. Moduł `p3net.v006.oracle` (R5-B, Q-G4b-2) — I-D27 [propozycja]

- **Funkcja.** Ta sama procedura co `measure_source` (D-G3, filtr B, n, c), bez `SOURCE_ONLY_GUARD`, z własnym
  strażnikiem: przed hashem G6b przyjmuje wyłącznie instancje nie-docelowe; instancje docelowe dopiero po G6b
  (`stages`, `g6b_hash_at`). Plik z `"oracle": true` (Q3-28).
- **EX5.** Oracle dla runu na NB201 cifar100 = D cifar100; W: wartości równe pliku bazy tego źródła z §2 (ten sam kod,
  te same wejścia) [MÓJ WNIOSEK: to nie jest spojrzenie na cel, R5-B].
- **Odczyt w runie.** `run_experiment_v006` czyta plik oracle dla `oracle-KG` (zamyka `OPEN I2-25`,
  `run_experiment_v006.py:271`; I-D2 / W-D2 bez zmian).
- **Instancje docelowe** (NB201 cifar10-valid, JAHS, FCNet, II-Plus 28 par): repliki i n dla oracle — [otwarte;
  do ustalenia przed G6b, nie blokuje EX5].
- **W (propozycja).** W-D24: odmowa instancji docelowej przed G6b; flaga oracle w pliku; równość z bazą na źródle.

## 5. Skutki dla planu

- Po rundzie R9: nowy commit kodu → **przebudowa frontów NB201** (strażnik `check_front_for_hash`).
- Kolejność zadań przed G6a: D-G4c (trwa) → decyzja siatki c → runda R9 → kalibracja n → bazy NB201 → cele NB201 →
  EX2 / EX4 → EX5.
- ~~Kalibracja n nie zależy od c tylko przy wariancie (a) pytania B; przy (b) zależy od decyzji R8-B.~~ → wybrane (b):
  kalibracja n zależy od decyzji R8-B (siatka c).
