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
