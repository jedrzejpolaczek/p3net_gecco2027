# v006 G6a — specyfikacja jobów pomocniczych S15, S21, D-G4c (2026-11-28)

Zapis na polecenie autora „zapisz” (2026-11-28). Decyzje: rejestr G1 R8 (R8-A–R8-D), S15, S21, D-G4c, R5-C.
Wszystkie joby: **wyłącznie modele syntetyczne**, bez danych żadnej instancji; start tylko na „uruchom” autora, po
podaniu kosztu z pomiaru czasu. Wyniki nie wchodzą do testów potwierdzających; S15 / S21 → prerejestracja (MDE, FWER),
D-G4c → wybór siatki c (R8-B) i prerejestracja.

## 1. D-G4c — kalibracja c na funkcji syntetycznej (R8-B, R8-D, R5-C)

- **Cel.** Sprawdzić, czy reguła kalibracji (D-G4, W-G7: najmniejsze c, przy którym odsetek par z D > 0 na samym
  szumie ≤ 0,05; I-D4: funkcja szumu e = (f_rep1 − f_rep2)/√2 w procedurze D) daje odsetek par z D > 0 ≤ 5 % **na
  replice grafu**, gdy prawdziwe D = 0; i jak c rośnie z szumem.
- **Przestrzeń.** Układ jak NB201: 6 zmiennych × 5 wartości (`SearchSpace` NB201, bez danych benchmarku).
- **Funkcja.** f_true(g) = Σ_i w_i[g_i], w_i[v] ~ N(0, 1) losowane raz na replikację (czysto addytywna → D = 0 dla
  każdej pary). Repliki: f_rep k(g) = f_true(g) + σ_ε·sd(w)·ε_k(g), ε_k(g) ~ N(0, 1) iid po konfiguracjach i replikach
  (założenie R5-C: szum niezależny między konfiguracjami), deterministyczne z (seed replikacji, k, g).
- **Poziomy szumu.** σ_ε ∈ {0,1; 0,5; 1,0} (R8-D).
- **Replikacja r (r = 0…299 na poziom).** σ = `sigma_estimate(rep1, rep2, configs)` (I-D3); c = `calibrate_from_replicas(rep1,
  rep2, space, contexts, sigma=σ, grid=C_GRID_DG4C)`; D_ij = `pair_strength(rep1, space, i, j, contexts, c=c, sigma=σ)`
  dla 15 par; wynik replikacji: odsetek par z D > 0 (z 15) oraz c (albo „brak c”, D-G4a).
- **Siatka.** `C_GRID_DG4C` = 0; 0,25; …; 8 (33 punkty, R8-B).
- **Konteksty.** `context_lists(space, n, seed=…)`, n = n_kal NB201 [NIESPRAWDZONE: wartość n_kal do potwierdzenia
  z rejestru przed napisaniem skryptu; `g1/v006-g1-decisions.md:900` podaje n_kal = 8 w przykładzie].
- **Seedy.** `default_rng([20261122, 4040, poziom, r])` dla w i ε; konteksty: seed = 4040·1000 + r [MÓJ WYBÓR, jawny;
  rozłączny ze strumieniami G2-D13 (2012–2014)].
- **Reguła wyniku (ustalona przed runem, R8-D).** Na każdym poziomie szumu osobno: „przechodzi” ⇔ górna granica 95 %
  przedziału bootstrapu percentylowego (B = 10 000 losowań replikacji ze zwracaniem, seed [20261122, 4041, poziom])
  średniego odsetka par z D > 0 ≤ 0,05. Replikacja „brak c” liczona jako odsetek 1 (najostrożniej) i raportowana osobno.
  Interpretacja: wszystkie trzy poziomy przechodzą → reguła kalibracji działa na funkcji addytywnej; któryś nie
  przechodzi → stop do decyzji autora przed kalibracją NB201 (karta D-G4c).
- **Raport.** Na poziom: średnia, mediana i IQR odsetka; liczba replikacji z wynikiem i „brak c”; rozkład c (mediana,
  IQR, min, max); granica bootstrapu. Siatka prawdziwej kalibracji: [otwarte] — autor po wyniku (R8-B).
- **Koszt.** NIESPRAWDZONY; pomiar czasu 3 replikacji na poziom przed „uruchom” pełnego joba.
- **Wykonanie (zapis 2026-11-29).** n kontekstów: ~~n = n_kal~~ → n ∈ {8, 16, 32} (decyzja autora 2026-11-29; n_kal
  jeszcze nie istnieje). Pomiar czasu [SPR, `calc/dg4c_timing.log`]: 19,06 / 40,23 / 83,83 s na replikację (n = 8 / 16 /
  32; replikacje r = 0–2 obejrzane w pomiarze i wchodzą do pełnego przebiegu — reguła ustalona wcześniej). Pełny przebieg
  od 2026-11-29 08:31, commit `f39a5b191`, skrypt sha256 `9c3880b6…bcae39` [SPR, `calc/dg4c_run.log`]. Mój szacunek
  zegara (18 min dla n = 8) był błędny: 4 683 s (×4,3; przyczyna NIESPRAWDZONA).
- **Wynik n = 8 i n = 16** [SPR, `calc/dg4c_result_n8.json`, `calc/dg4c_result_n16.json`; 300 replikacji na poziom,
  „brak c” 0 na każdym poziomie]:

  | n | σ_ε | średni odsetek (mediana; IQR) | górna granica bootstrapu | przechodzi | c: mediana [IQR], min–max |
  |---|---|---|---|---|---|
  | 8 | 0,1 | 0,017 (0; [0; 0]) | 0,023 | tak | 4,0 [4,0; 4,25], 3,5–5,0 |
  | 8 | 0,5 | 0,035 (0; [0; 0,067]) | 0,042 | tak | 4,125 [4,0; 4,25], 3,5–5,5 |
  | 8 | 1,0 | 0,041 (0; [0; 0,067]) | 0,049 | tak | 4,0 [4,0; 4,25], 3,5–5,25 |
  | 16 | 0,1 | 0,013 (0; [0; 0]) | 0,017 | tak | 4,25 [4,0; 4,5], 3,75–5,25 |
  | 16 | 0,5 | 0,039 (0; [0; 0,067]) | 0,045 | tak | 4,25 [4,0; 4,5], 3,75–5,5 |
  | 16 | 1,0 | 0,040 (0; [0; 0,067]) | 0,048 | tak | 4,25 [4,0; 4,5], 3,75–5,25 |

  | 32 | 0,1 | 0,015 (0; [0; 0]) | 0,020 | tak | 4,5 [4,25; 4,75], 4,0–5,5 |
  | 32 | 0,5 | 0,035 (0; [0; 0,067]) | 0,042 | tak | 4,5 [4,25; 4,5], 4,0–5,5 |
  | 32 | 1,0 | 0,042 (0; [0; 0,067]) | 0,049 | tak | 4,5 [4,25; 4,5], 3,75–5,25 |

  Czas: n = 8 4 683 s, n = 16 9 511 s, ~~n = 32: w toku [otwarte]~~ n = 32 18 986 s; koniec 2026-11-29 17:44, kod
  wyjścia 0 [SPR, `calc/dg4c_run.log`, `calc/dg4c_result_n32.json`; zapis 2026-11-29]. Siatka prawdziwej kalibracji:
  rejestr R9-A (0–8 co 0,25, warunek c ≥ 7 przy n = 32). **Warunek R9-A nie zachodzi:** max c przy n = 32 = 5,5 < 7;
  siatka zostaje. [MÓJ WNIOSEK] Mediana c rośnie z n (4,0 → 4,25 → 4,5), prawie nie zależy od σ_ε; σ_ε = 1,0 ma
  najmniejszy zapas do 0,05 (granica 0,049 / 0,048 / 0,049) — do ujawnienia w prerejestracji.

## 2. S15 — MDE H1′ na modelu trzech celów (R8-C)

- **Model runu.** L ~ kopuła gaussowska na seed (wspólne Z dla ramion, ρ; jak G2-D13); dla b ∈ {100, 200, 350}:
  log T_b = log b + s·L + τ·ε_b, ε_b ~ N(0, 1); T_b := max(T_b, T_{b′}) dla b′ < b (monotoniczność: trudniejszy cel nie
  wcześniej); ⌈T_b⌉ obcięte do 351 (brak celu). V0 = referencja (mediana T_b ≈ b, bo cel = mediana referencji @b).
  KG: L_KG = σ_KG·L − u, przesunięcie u dobrane tak, by populacyjne δ Cliffa sumy (KG vs V0) = δ (numerycznie,
  Monte Carlo 10⁶ par, seed [20261122, 1515, punkt]).
- **Miara.** Suma trzech T_b (R8-A; 3 × miara główna), liczba całkowita.
- **Siatka.** s ∈ {0,5; 1,0}; τ = 0,3; ρ ∈ {0; 0,5; 0,7; 0,85; 0,95}; σ_KG ∈ {1, 2}; δ ∈ {0,02; 0,03; 0,045; 0,06;
  0,08; 0,10}; K = 10 warstw, n = 60 par; R = 1 000 na punkt (120 punktów).
- **Test.** `p3net.v006.stats.test_b(..., alpha=0.05, contrast="H1'")` (import, bez kopii; seed testu = stały
  `PERMUTATION_SEED`, dane z `default_rng([20261122, 1516, punkt, r])`) [uwaga: przy stałym seedzie permutacji
  i różnych danych strumień permutacji jest ten sam dla każdego r — dopuszczalne, bo dane są niezależne; MÓJ WNIOSEK].
- **MDE.** δ przy mocy 0,8, interpolacja liniowa jak G2-D13; raport: MDE na punkt (s, ρ, σ_KG), zakres po s,
  przełożenie na surową różnicę sumy i średniej (ewaluacje) przy u odpowiadającym MDE.
- **Ujawnienie.** s, τ = założenia, nie oszacowania (R8-C) → Limitations; MDE zastępuje G2-D13 (CENS = 0,108, h = 100).

## 3. S21 — FWER testu (B) przy różnym σ w warstwach (S21, R8-C)

- **Model.** Jak S15, globalne H0 (u = 0, σ_KG = 1), s_k różne w warstwach: s_k = 0,5 + 0,5·k/9 (k = 0…9), ρ = 0,7,
  τ = 0,3 [MÓJ WYBÓR: jedna konfiguracja, jak w S21].
- **Test.** jak S15; R = 10 000; FWER = odsetek odrzuceń; błąd MC ±0,0022 przy 0,05.
- **Interpretacja.** Raport liczby i błędu MC; bez zdania „kontroluje FWER na 0,05 we wszystkich układach” (A1).

## 4. Kolejność i koszt

1. D-G4c: ~~skrypt `g6a/calc/dg4c_synthetic.py` → pomiar czasu → koszt → „uruchom”~~ → po poprawce R8-E (kodowanie genotypu w pomiarze bazy; T1 runda 10, I1 runda 3): skrypt → pomiar czasu → koszt → „uruchom” (2026-11-28).
2. S15 / S21: po rundzie R8-A (`test_b` bez obcinania; T1 runda 9, I1 runda 3) → skrypt `g6a/calc/s15_s21_power.py` →
   pomiar czasu ~20 testów → koszt → „uruchom”. Odniesienie: G2-D13 (podobny rozmiar, z wczesnym stopem permutacji)
   trwał ~5 h zegara; `test_b` v006 bez wczesnego stopu, siatka 2× większa → [SZACUNEK: kilka do kilkunastu godzin;
   do zastąpienia pomiarem].
   Stan 2026-11-29: skrypt `calc/s15_s21_power.py` napisany (sprawdzone tylko funkcje pomocnicze: miara 650 przy L = 0,
   monotoniczność, obcięcie do [1, 351], pierwiastek u); pomiar czasu (`time`) na „uruchom”, po D-G4c (zajęte rdzenie
   zafałszowałyby pomiar). Wybory skryptu spoza specyfikacji, jawne: T_b ≥ 1 ewaluacja; strumień u per (s, σ_KG), nie
   per punkt (u nie zależy od ρ); seed danych S21 `[20261122, 2121, r]`.
   Pomiar czasu (`time`) uruchomiony na polecenie autora „uruchom pomiar czasu S15/S21” (2026-11-29), po zakończeniu
   D-G4c; log `calc/s15_s21_timing.log`. Wynik pomiaru — nie wchodzi do analiz.
   **Wynik pomiaru** [SPR, `calc/s15_s21_timing.log`; 2026-11-29 18:18–18:19, commit `f39a5b191`, skrypt sha256
   `47a19e71…773299`; zapis 2026-11-29]: punkt najcięższy (s = 1,0, σ_KG = 2); 0,92 s / test S15, 1,20 s / test S21,
   2,6 s / pierwiastek u. Koszt: S15 120 000 testów = 30,6 worker-h; S21 10 000 testów = 3,3 worker-h; u 24 × 2,6 s =
   0,02 worker-h; razem ≈ 34 worker-h. Zegar na `Pool()` = 16 procesów [SZACUNEK]: ~2,1 h przy idealnym skalowaniu,
   ~9 h przy wydajności z D-G4c (~3,7 rdzenia efektywnie); NIESPRAWDZONE, który koniec. Ryzyko: brak zapisu stanu —
   uśpienie / restart maszyny = start od zera. ~~Pełny run (`all`) na „uruchom” [otwarte].~~
   **Awaria (infrastruktura), 1 raz:** pełny run z 2026-11-29 18:23 przerwany przez awarię systemu ok. 22:35, bez wyników
   (`calc/s15_s21_run.log` = sam nagłówek). Powtórka całości od zera.
   **Wersja 2 skryptu** (decyzja autora 2026-11-30): zapis częściowy po każdej porcji 50 testów (`s15_partial.jsonl`,
   `s21_partial.jsonl`), wznawianie tą samą komendą, odmowa przy innym skrypcie / `stats.py` / liście porcji,
   `PROCESSES = 8`; sha256 `be3852c7…666825`; funkcje modelu i seedy bez zmian (porównanie AST). Wznawianie sprawdzone na
   atrapie funkcji porcji; na prawdziwych porcjach NIESPRAWDZONE. Pole `seconds` = tylko ostatnia sesja.
   Pełny run wersji 2 uruchomiony na polecenie autora 2026-11-30, log `calc/s15_s21_run2.log`; ~~zegar ~4–9 h [SZACUNEK]~~ → 7 h 08 min (S15 6 h 36 min, S21 31 min).

## 5. Wyniki S15 / S21 (zapis na polecenie autora 2026-11-30)

Run wersji 2: 2026-11-30 01:24:38 – 08:32:29, exit 0, HEAD `f39a5b191`, porcje S15 2400 / 2400, S21 200 / 200; sumy
kontrolne SHA-256 skryptu (`be3852c7…666825`) i `stats.py` (`c67eb0d2…1e53c`) na końcu równe startowym [SPR,
`calc/s15_s21_run2.log`]. Wyniki: `calc/s15_mde.json` (`0023e0ef…`), `calc/s15_power_grid.json` (`bf3cb7a8…`),
`calc/s21_fwer.json` (`81c6e15d…`). W tle run biegł równolegle z pełnym pytest T3 (01:37–02:40 [RACHUNEK]).

**S15: MDE H1′ (δ Cliffa przy mocy 0,8; K = 10, n = 60 par, α = 0,05, R = 1 000, 120 punktów, τ = 0,3):**

| ρ | s = 0,5, σ_KG = 1 | s = 1,0, σ_KG = 1 | s = 0,5, σ_KG = 2 | s = 1,0, σ_KG = 2 |
|---|---|---|---|---|
| 0 | 0,097 | 0,094 | 0,100 | 0,098 |
| 0,5 | 0,074 | 0,072 | 0,078 | 0,077 |
| 0,7 | 0,061 | 0,057 | 0,071 | 0,069 |
| 0,85 | 0,052 | 0,043 | 0,064 | 0,059 |
| 0,95 | 0,042 | 0,030 | 0,056 | 0,052 |

- **Dokładność.** Błąd MC każdego MDE ok. 0,0003–0,0021 [SZACUNEK: √(0,16 / 1000) / nachylenie odcinka interpolacji].
  Wszystkie MDE wewnątrz siatki δ; moc rośnie monotonicznie z δ w każdym wierszu [SPR, `calc/s15_power_grid.json`].
- **Względem G2-D13** (K = 9; 0,099–0,025 przy σ = 1; 0,102–0,054 przy σ = 2): przy ρ ≤ 0,5 różnica ≤ ok. 0,005; przy
  ρ = 0,95 i σ = 1 nowe MDE wyższe (0,030–0,042 wobec 0,025). Modele różnią się też K i miarą; przyczyny NIESPRAWDZONE.
- **Ograniczenie.** s, τ = założenia (R8-C) → Limitations.
- **Brak w wyniku:** przełożenie MDE na surową różnicę sumy i średniej w ewaluacjach (§2; R4 S15) — skrypt tego nie liczy
  (przeoczenie autora kart, niewykryte przed startem). Wymaga osobnego skryptu na tym samym modelu, bez powtarzania
  testów, < 2 min [SZACUNEK]; ~~nienapisany~~ → napisany 2026-11-30: `calc/s15_mde_raw.py` (sha256
  `b51e47f9…3832674`; ~~nieuruchomiony, na „uruchom”~~ → uruchomiony na polecenie autora 2026-11-30, wynik niżej). ~~Główna
  różnica = różnica median (propozycja autora kart [otwarte]); obok różnica średnich.~~ → obie, bez głównej (R8-G). Koszt ok. 1,5 min, jeden proces
  [SZACUNEK: 20 × (2,6 s pierwiastek u, pomiar z 2026-11-29 na punkcie najcięższym, + ok. 2 s statystyk)].

**S21: odsetek odrzuceń testu (B) przy globalnym H0 i różnym s w warstwach (ρ = 0,7, τ = 0,3, σ_KG = 1, s_k od 0,5 do
1,0):** 480 / 10 000 = **0,0480**, błąd MC 0,0021, 95 % CI [0,0439; 0,0524] (Clopper–Pearson) [SPR / MÓJ RACHUNEK].

- 0,05 leży w przedziale; inflacji w tym układzie nie widać. Wniosek tylko o tym układzie; bez zdania „kontroluje FWER na
  0,05 we wszystkich układach” (A1).
- **Nazwa [MÓJ WNIOSEK z kodu skryptu]:** jeden test jednego kontrastu na zbiór, więc zmierzono rozmiar testu (błąd I
  rodzaju), nie FWER rodziny hipotez; ~~do prerejestracji propozycja nazwy „rozmiar” [otwarte].~~ →
  nazwa „rozmiar testu (B)” (decyzja autora 2026-11-30, rejestr R8-F).

**MDE H1′ w ewaluacjach** [SPR, `calc/s15_mde_raw.json` (`875ea9c9…`), log `calc/s15_mde_raw_run.log`; 2026-11-30
13:49:51–13:50:50, 55 s, exit 0, HEAD `f39a5b191`]: V0 − KG (dodatnie = KG potrzebuje mniej ewaluacji) na średniej trzech
celów (suma / 3), populacja 10⁶ losowań na ramię, u z δ = MDE (δ przy u zgodne z MDE do 4 miejsc w 20 / 20 wierszy).
Różnica median (różnica średnich); raportujemy obie, bez głównej (R8-G). Suma = 3 × wartość.

| ρ | s = 0,5, σ_KG = 1 | s = 1,0, σ_KG = 1 | s = 0,5, σ_KG = 2 | s = 1,0, σ_KG = 2 |
|---|---|---|---|---|
| 0 | 13,3 (11,8) | 24,7 (16,8) | 19,7 (17,3) | 35,3 (22,4) |
| 0,5 | 10,0 (9,0) | 18,7 (12,8) | 15,0 (14,2) | 25,7 (18,6) |
| 0,7 | 8,3 (7,4) | 14,7 (10,2) | 13,3 (13,1) | 22,3 (17,2) |
| 0,85 | 7,0 (6,3) | 11,3 (7,7) | 12,0 (12,1) | 18,0 (15,3) |
| 0,95 | 5,7 (5,1) | 7,7 (5,3) | 10,3 (11,1) | 15,3 (14,2) |

- **Rozrzut (średnia trzech celów):** V0: mediana 211, IQR 106 (s = 0,5) / 182 (s = 1,0); IQR KG 107–299. Błąd MC różnicy średnich 0,10–0,17
  ewaluacji; różnicy median nie policzono.
- **Cel @350 nieosiągnięty** (T = 351): V0 51 %, KG 44–49 %; dla V0 skutek definicji celu (mediana referencji) [MÓJ WNIOSEK].
- **Zastrzeżenia.** s, τ = założenia; populacja dwóch niezależnych ramion, ρ wpływa tylko przez MDE; różnica median
  zależy od s mocniej niż różnica średnich. Pole `main` w JSON i docstring skryptu zawierają dawną propozycję (różnica
  median); zastępuje ją R8-G.

## 6. D-G4c po decyzji R11 (zapis 2026-11-30)

- **Zmiana reguły wyniku:** rejestr R11-C (górna granica 95 % bootstrapu średniego D par ≤ 0,01). Reguła §1 (R8-D) i jej
  wyniki n = 8 / 16 / 32 zostają jako wynik **dawnej** reguły. Powtórka D-G4c z nową kalibracją c: po zmianie kodu, na
  „uruchom”, koszt podany wcześniej (n = 8: 4 683 s, n = 32: 18 986 s dla dawnej reguły; nowa NIESPRAWDZONE).
- **Symulacja sprawdzająca wyprowadzenie (2026-11-30, bez danych benchmarku, 40 replikacji na wiersz):** średnie D pary przy
  c zaokrąglonym do siatki: szum normalny 0,0025–0,0039, t₃ 0,0050–0,0055; najgorsza pojedyncza replikacja 0,0121 (t₃, n = 8).
  Seed zależał od `hash()` Pythona, więc **liczby nieodtwarzalne**; do artykułu nie wchodzą, powtórka ze stałym seedem
  w skrypcie D-G4c.
- **Skrypt nowej wersji** (2026-11-30): `calc/dg4c_synthetic_v2.py` (sha256 `4f47d14c…e69a083e`), wszystkie konteksty (`pair_contexts`), zapis częściowy,
  reguła R11-C (0,975 kwantyl bootstrapu średniego D par ≤ 0,01); nieuruchomiony; koszt ok. 0,5–1 h zegara na 6 procesach [SZACUNEK; `time`
  poda pomiar]; uruchomić po zmianie `graph.py` z I1-18 (b).

**Wynik D-G4c v2 (R11-C)** [SPR, `calc/dg4c_v2_result.json` (`7013e2be…7e7437`), log `calc/dg4c_v2_run.log`; zapis na polecenie autora 2026-12-01]:
run 2026-12-01 01:38–02:22, commit `c19ff4e27` (wyeksportowany `git archive`, katalog `C:\Workspace\Uczelnia\_p3net_runs\dg4c_c19ff4e27`; skrypt z gita
różni się od roboczego tylko końcami linii), 900 / 900 replikacji, 2 384 s na 6 procesach, exit 0. Wszystkie konteksty na parę, seedy danych jak w dawnym D-G4c.

| Poziom szumu | Średnie D par (mediana [IQR]) | Górna granica bootstrapu 95 % | Najgorsza replikacja | c (wszystkie replikacje) | przechodzi (≤ 0,01) |
|---|---|---|---|---|---|
| 0,1 | 0,0006 (0,0006 [0,0005; 0,0008]) | 0,0007 | 0,0014 | 3,0 | tak |
| 0,5 | 0,0022 (0,0022 [0,0020; 0,0023]) | 0,0022 | 0,0027 | 3,0 | tak |
| 1,0 | 0,0026 (0,0026 [0,0025; 0,0028]) | 0,0027 | 0,0032 | 3,0 | tak |

- Przechodzi na wszystkich poziomach z zapasem ok. 4×; kontrola mechanizmu, nie test jakości grafu. Odsetek par z D > 0: 0,999 / 1,0 / 1,0 (tak jak w dawnej
  regule, która dlatego była nieadekwatna). Na prawdziwym NB201 przy 64 kontekstach c = 3,5 / 3,25; przy pełnych kontekstach nieliczone.
- **Ujawnienie:** przed runem obejrzano jedną replikację (poziom 0,5, r = 0: c = 3,0, średnie D = 0,0022) jako próbę środowiska; reguła R11-C ustalona
  wcześniej. Run na kodzie przed I1-18 (b) (odmowa pustej listy kontekstów; D-G4c jej nie używa) [MÓJ WNIOSEK].
