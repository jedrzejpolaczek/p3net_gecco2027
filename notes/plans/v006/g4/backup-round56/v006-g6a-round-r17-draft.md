# §13.29 (R17) — SZKIC: bazy FCNet i JAHS, selekcja q, walidacje, czas FCNet

Szkic 2026-12-01 (na polecenie autora, R13-O); niezatwierdzony, nie w `v006-interfaces.md`. Skrypty S1, S2, S6, S16 ze spisu `v006-g6a-scripts.md`;
kod przed G6a, uruchomienie w G6.5 (S16: po EX1, przed G6b). Wzór: `scripts/v006_measure_nb201_base.py` (strażniki `-dirty`, `check_base_measurement`, atomowy zapis).

## S1. Baza FCNet (I-D68)

- `scripts/v006_measure_fcnet.py`, `measure_fcnet(*, substrates=None, g6a_hash_at, out_dir=BASE_DIR, repo=REPO_ROOT) -> list[Path]`.
- **Repliki (G1-V6 (v), D-G4b):** połówka A = średnia seedów 0 i 1, połówka B = średnia seedów 2 i 3; D na A, N = A vs B; σ z obu. Dzisiejszy substrat `fcnet` uśrednia 4 seedy
  [SPR `substrates/fcnet.py:28-29`], więc potrzebny nowy odczyt per seed (nowy plik, v005 bez zmian).
- **Konteksty:** wszystkie na parę (`pair_contexts`, D-G10a). **c:** `calibrate_c_quantile` na szumie A vs B **wg `calibration_plan` (D-G4b / D-G4e):** dla celu T c z pierwszego
  źródła (kolejność protein, slice, naval, parkinsons bez T), dla foldu (T, S) z pierwszego źródła w zbiorze źródła \ {S, T}; c filtruje D wszystkich źródeł tej bazy.
- **Pliki:** główny T (średnia D z 3 źródeł, `combine_sources`) i 12 plików foldów (T, S) (średnia z 2 źródeł), `q_star = q_r_star = None` (przed EX1); pomiar surowy na (źródło, c) zapisany osobno,
  żeby foldy nie powtarzały liczenia.
- **W-D56:** odmowa przed G6a; D na małej przestrzeni = siła brutalna; plik foldu nie zawiera S ani T wśród źródeł; c z właściwego źródła dla każdego z 16 wpisów planu FCNet (4 + 12); ten sam (źródło, c) liczony raz.
- **Koszt NIESPRAWDZONY:** FCNet ma 62 208 konfiguracji na zadanie; liczba filtrowań ≤ 36 (źródło × c), zależnie od powtórzeń c.

## S2. Baza JAHS (I-D69)

- `scripts/v006_measure_jahs.py`, jw.; 64 konteksty (`context_lists`, seed 6061), surogat deterministyczny, więc N = 0, σ = 0, c = 0 (Q1-41: brak wpisu kalibracji; D-G4b: „filtr nie zmienia D”).
- Repliki: ten sam surogat dwa razy; D_1 = D_2. Plik jak I-D35. **W-D57:** D z σ = 0 = D bez filtra; odmowa przed G6a; konteksty dokładnie `context_lists(space, 64, seed=6061)`.

## Składanie (S5, uzupełnienie I-D54a; I-D70)

`build_target_files` rozszerzone z NB201 na JAHS (źródła \ {T}), FCNet, oraz (przez S4) NHB-II i II-Plus; dla foldów (T, S). **W-D58:** plik T nie zawiera T; plik (T, S) nie zawiera T ani S; średnia D ze
źródeł (R11 D-G6) siłą brutalną; zamrożony katalog → odmowa.

## EX1: plan bez powtórzeń i q\* (S6; I-D71, I-D72; R13-C)

- **I-D71 — plan EX1:** dla foldu (T, S) ramię KG przy q i q′ z identycznym grafem (hash grafu): run tylko raz (mniejsze q), drugi plik = kopia rekordu z `copied_from_q` i nową metryczką `q`; liczba plików = 7 200
  jak dotąd (strażnik liczby i plan YAML bez zmian liczb), liczba uruchomionych ≤ 7 200. KG-losowy: bez deduplikacji między q (losowanie ze strumienia zależy od seedu i k; równość k → identyczny graf, ten sam hash → także kopia).
  **W-D59:** grafy równe → jeden run i kopia; grafy różne → dwa runy; kopia różni się od oryginału tylko metryczką; kopie wchodzą do selekcji jak runy.
- **I-D72 — `scripts/v006_select_q.py`** (G1-V4, R2-D2, D-G7, D-G8, A11 EX1): q\*(T) = argmin po q ∈ SELECTION_GRID **średniej po foldach (T, S) z mediany po 30 seedach** miary D-G12 (3 cele @100 / @200 / @350,
  brak = 351); remis → mniejsze q; brak grafu w żadnym foldzie → q\* nie istnieje (ramię = kontrola q = 0); q_r\* tak samo na KG-losowym; NHB-II i II-Plus: `transfer_q` z NB201 (D-G9). Na wyjściu **wyłącznie** q\*, q_r\*,
  liczba awarii (zamknięty log `closed_report("EX1", …)`); miary i wartości per q nigdzie poza logiem. **W-D60:** kontrast z brutalną selekcją na atrapie; remis; foldy bez grafu; brak runu → odmowa;
  wartości nie na stdout / stderr; raport 3 pola.

## S16. Walidacje D-G15, D-G16 (I-D73; po EX1, przed G6b, opisowo)

`analysis_v006/graph_validation.py`: `filter_validation` (krawędzie top q\* z filtrem i bez wobec wzorca z replik rozłącznych, D-G15a) i `leave_one_source_out` (D-G16) per cel; NHB bez wzorca z trzeciego seeda (bez D-G15, do ujawnienia).
Wynik opisowy, bez p-value i bez stopu. Kappa: `cohen_kappa` na plikach kodowania (R13-G prowadzi autor). **W-D61:** wartości z atrapy siłą brutalną; nigdy nie zmienia pliku bazy ani q.

## Czas bazy FCNet, przed G6a (I-D74; R13-O (5), R11-H)

`scripts/v006_fcnet_timing.py`: ta sama procedura pomiaru D i c co S1 na **sztucznej tablicy** w przestrzeni FCNet (62 208 wpisów, losowe f1, f2 i dwie repliki; `default_rng(6069)`), 1 źródło, 1 c; raport: sekundy na źródło i
prognoza ≤ 36 filtrowań. Żadna tablica FCNet nie jest otwierana. **W-D62:** atrapa małej przestrzeni; raport tylko czas i liczba wpisów.

## Reguły „stop” dla G6.5 (do decyzji przed G6a; dziś [otwarte] w R13-K)

Proponuję: (1) n_bud < 4 lub brak udanych treningów A5 → NHB-II i II-Plus bez ramion z grafem, główny test na 8 warstwach, raport NHB i II-Plus jako niewykonane;
(2) FCNet > 3 h na źródło → baza z 2 048 losowych kontekstów na parę (seed 6070) zamiast wszystkich; (3) koniec kontekstów zapasowych → n_bud zmniejszone do liczby kompletnych kontekstów, minimum 4, inaczej jak (1).
Każda jest **propozycją bez źródła** [MÓJ WNIOSEK]; główny test na 8 warstwach wymaga powtórzenia S15 / S21 lub jawnego oznaczenia jako odstępstwo w mocy.

## Pytania do autora (R17)

1. FCNet c wg D-G4b / D-G4e (c z innego źródła niż mierzone) czy, po R13-N, c **własne** per źródło, jak NB201 i NHB? D-G4b i D-G4e ustalono przed R13-N, a ich powód („c to parametr metody, bez wartości z instancji docelowej”)
   dotyczy zakazu celu, nie własnego źródła. Przy c własnym: jedno c na źródło, 4 pomiary zamiast ≤ 36.
2. Reguły „stop” (wyżej).
3. EX1: kopie rekordów mają własne pliki (jak zapisano) czy wpis w manifeście?
