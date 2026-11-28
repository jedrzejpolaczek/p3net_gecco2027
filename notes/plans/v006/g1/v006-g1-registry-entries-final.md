# v006 G1: wpisy końcowe do rejestru

Data: 2026-11-23. Wersja końcowa `v006-g1-registry-entries-proposed-2.md` z poprawkami autora: ID EX i SP oraz wpis G1-L5R. **Zapis nie zamyka G1.**

## 1. Sekcja dopisywana do rejestru

## Walidacja G1, runda 2 (2026-11-23)

Wpisy z walidacji G1, runda 2. Źródło: `v006-g1-registry-entries-final.md`, aneksy 1–6 do `v006-g1-validation-fixes-4.md`. **Ten zapis nie zamyka G1.**

**Skróty.** `rej` = ten plik, `plan` = `v006-plan.md`, `f0` = `v006-g1-validation-fixes-0.md`, `f4` = `v006-g1-validation-fixes-4.md`, `ad1`–`ad6` = kolejne aneksy do f4. **(A)** = T-δ′, **(B)** = studentyzowana permutacja. **T** = średnie δ Cliffa z warstw. **B_k = 1 − s_k²**, gdzie s_k to udział par z identyczną miarą. **N_B** = #{k : B_k < 0,147}. **Pytania a–d** = pytania do M. Przewoźniczka. **Wszystkie liczby z rachunków są syntetyczne**; wartości na benchmarkach: NIESPRAWDZONE.

### Nazwy w aneksach i ID w rejestrze

| Nazwa w aneksach | ID w rejestrze | Znaczenie |
|---|---|---|
| L1 | EX1 | selekcja q na źródłach każdego foldu |
| L2 | EX2 | pomiar A10 |
| L3 | EX3 | pilotaż Y |
| L4 | EX4 | pilotaż s, tylko przy b_class = b-1 |
| L5 | EX5 | pilotaż skryptów analiz |
| L6 | EX6 | pilotaż kosztu w układzie wewnętrznym foldu |
| K1 | SP1 | moment N-4 względem R2-D4 |
| K2 | SP2 | reguła n względem R2-D5 |
| K3 | SP3 | wyzwalacz G1-V14 a N-4 |

Stare oznaczenia L3–L6 (pomiary G0), K-1, K-2 i K2 w istniejących wierszach rejestru zachowują swoje znaczenie.

### A1. Test główny

- **Stan:** decyzja autora 2026-11-23.
- **Zastępuje:** test w G1-V1 i bootstrap w G1-V19. **Uzupełnia:** G1-V11 (porównania z rekordami v005 zostają niesparowane).
- **Treść.** Test główny H1–H3 = **(B)**: dwustronny, α z rodziny, K warstw, n_k ≥ 2 par (a_i, b_i), mniejsza miara = lepiej, znaki na całkowitej sumie trzech budżetów (3m).
  1. S_ij = sign(b_j − a_i), remis = 0. U_i = Σ_j S_ij, W_i = Σ_j S_ji, C = Σ_ij S_ij.
  2. δ_k = C / n_k². Φ_i = n_k(U_i + W_i) − 2C, φ_i = Φ_i / n_k², V_k = Σφ_i² / (n_k(n_k − 1)).
  3. T = średnia δ_k. SE = √(ΣV_k) / K. SE = 0, gdy wszystkie Φ_i = 0.
  4. z = T / SE przy SE > 0. Przy SE = 0: z = 0 dla T = 0, z = sign(T)·∞ dla T ≠ 0.
  5. SE = 0 i T = 0: p = 1.
  6. Inaczej 1 999 zamian ramion w obrębie seeda, niezależnie między seedami i warstwami, strumień `default_rng([20261122, id kontrastu])`; T\* i SE\* liczone od nowa. z\* = T\* / SE\*; przy SE\* = 0: z\* = 0 dla T\* = 0, sign(T\*)·∞ dla T\* ≠ 0.
  7. c = #{|z\*| ≥ |z|} z tolerancją względną 10⁻⁹. p = (1 + c) / 2 000.
  8. Kierunek = znak T. W analizie pełne 1 999 zamian.
  9. n_k < 2: kontrast bez wyniku, decyzja autora.

  **Odstępstwo O1.** Krok 1 reguły wyboru zmieniono po obejrzeniu częściowych wyników: komórki powyżej 0,0638 liczone ponownie (R = 10 000), próg **0,060**, nasza konwencja bez źródła. Wyniki reguł: pierwotna → (d); druga bez zmiany → nic; po O1 z progiem 0,060 → **(B)**; przy progu 0,0544 → (A). Bonferroni to wyłącznie rachunek poza regułą.

  **Analiza wrażliwości (A)** = te same T i SE, p = 2Φ_N(−|z|); przy SE = 0 i T ≠ 0 p z 1 999 zamian samej T. Niezgodność (A) i (B) jest raportowana i nie zmienia werdyktu.

  **Niepełna para:** najpierw R2-D19; jeśli para nadal niepełna, seed wypada z kontrastu w tej warstwie dla obu ramion, a raport podaje liczbę takich par i wrażliwość z m = 101.

  **MDE (B), 80 %, K = 9, n = 60, σ = 1:** 0,099 / 0,074 / 0,056 / 0,041 / 0,025 przy ρ = 0 / 0,5 / 0,7 / 0,85 / 0,95. **σ = 2:** 0,102 / 0,081 / 0,072 / 0,061 / 0,054. To poprawka pierwszego rzędu względem (A).

  **Zakres FWER.** Nie wolno pisać, że (B) kontroluje FWER na poziomie 0,05 we wszystkich układach. W sprawdzonych układach (wspólne σ ∈ {1, 2}, ρ ≤ 0,95) mieści się w tolerancji O1 (≤ 0,060). Przy σ = 2 i ρ = 0,95 ma realną inflację do **0,0580** (95 % CI [0,0548; 0,0612], R = 20 000). Odrzuceń ze złym znakiem przy δ = 0,04, σ = 1: 0 na 24 000 zbiorów. Tabele mocy transferu (`f4:250-326`) są wyznaczone dla (A).

  **Zdanie do prerejestracji:** „In the checked synthetic configurations (common σ ∈ {1, 2} across strata, ρ ≤ 0.95, K = 9, n = 60), the familywise error of the gate-and-Holm procedure with the studentized permutation test stayed within the pre-specified tolerance of deviation O1 (≤ 0.060). It is not controlled at 0.05 in all configurations: at σ = 2 and ρ = 0.95 the test shows a real inflation, 0.0580 (95% CI [0.0548, 0.0612], R = 20,000). The tolerance of 0.060 is our convention, set after inspecting synthetic results.”

  **Zdanie do Limitations:** „The studentized permutation test does not hold the nominal 5% familywise error everywhere. In synthetic checks it stayed within our tolerance of 0.060, but with unequal spread between arms (σ = 2) and very high pairing (ρ = 0.95) the error rate was 0.0580 (95% CI [0.0548, 0.0612]). We did not check strata with different σ.”
- **W:** T, SE i z zgodne z rachunkiem bezpośrednim; rozmiar (B) przy σ = 1 i σ = 2; statystyka macierzowa = liczona wprost; SE\* od nowa; zamiany niezależne i deterministyczne; przypadki SE = 0; pełne 1 999 zamian; Φ_i całkowite, znaki na 3m; n_k < 2 zatrzymuje kontrast; para niepełna usuwa seed z obu ramion; bootstrap losuje te same indeksy dla obu ramion; (A) nie zmienia werdyktu.
- **Źródło:** decyzja autora; ad2 §1, ad3 §5, ad4 §3, ad5 §6. Wzór wariancji: nasze wyprowadzenie. Konietschke i Pauly (2012), Munzel (1999): wymagają PDF-u.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy; przeprojektowanie NKG przy (b-1) zmienia ρ i σ ramion.

### A2. Zakres weryfikacji w NKG-1/x

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-V10, G1-T7.
- **Treść.** Opcja **(b)**. Flagi: v_c = `call` ∧ g ∈ U_c, gdzie U_c to zmienne z parą nieznaną dla celu c. Pominięcie f1: ¬v₁ ∧ ¬v₂, wpis f2 trafia i r2 < 0. Przy v₁ = v₂: kolejność v005. Przy v₁ ≠ v₂: cel weryfikowany przez `_pc_gen` z weryfikacją, drugi cel dostaje znak z właśnie policzonych wartości, bez RLL i bez nowego wpisu.

  **Log niezgodności** (czysty odczyt), klucz (przestrzeń, seed, ramię, cel): `reads`, `hits`, `mismatch` (znak z pamięci ≠ znak świeży), `decision` (znak z pamięci zmieniłby przyjęcie ruchu, wartość kontrfaktyczna). Raport podaje `mismatch / hits` razem z `hits`. Przy b ≤ 100 log był na syntetyku pusty z powodu harmonogramu, więc zero zdarzeń nie jest dowodem zgodności.
- **W:** świeży odczyt nie zwiększa liczby ewaluacji; drugi cel nie dostaje RLL ani wpisu; log nie zmienia historii, wpisów, VIG, RLL, budżetu ani stanu RNG; `mismatch ≤ hits ≤ reads`, `decision ≤ mismatch`; ramiona bez kroku v₁ ≠ v₂ mają `reads = 0`.
- **Źródło:** decyzja autora; f4 A2, ad1 §4. Dwucelowy zakres to nasza adaptacja.
- **Data:** 2026-11-23. **Zależność a–d:** b).

### A3. Transfer q

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-O11, G1-O13.
- **Treść.** Selekcja jak dotąd (remis → mniejsze q). Na NHB i II-Plus przenosimy **q_transfer = max(Plateau)**. Algorytm `transfer_q`: wejście Q = (5, 10, 20, 30, 50, 75), q° (q\* albo q_r\*), liczności P_{S,c} = |P⁺| dla każdego źródła selekcji S i celu c.
  1. k_{S,c}(q) = max(⌊(q·P_{S,c} + 99) / 100⌋, min(3, P_{S,c})).
  2. P = 0 dla wszystkich S i c: „brak grafu”, ramię = kontrola q = 0, log.
  3. Plateau = {q ∈ Q : dla każdego S para (k_{S,f1}(q), k_{S,f2}(q)) = para dla q°}.
  4. q_transfer = max(Plateau).

  P = 0 w jednym źródle nie zawęża plateau. Na II-Plus liczymy od P⁺ wśród 28 par.
- **W:** q° ∈ Plateau, q_transfer ≥ q°; plateau spójne na siatce; niezależność od kolejności źródeł; arytmetyka całkowita; czytane są tylko liczności; plateau i q_transfer w hashu G6b.
- **Źródło:** decyzja autora; f4 A3, ad1 §3. Sprawdzenie: 393 210 układów, 0 naruszeń. Reguła jest naszą konstrukcją, bez źródła.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy; wymaga R2-D21 (b).

### A4. Moment baz JAHS i FCNet

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** `rej:61, 98, 99, 159`, `plan:35`.
- **Treść.** Opcja **(a)**: bazy JAHS i FCNet liczone **po G6a**. Przed G6a tylko NB201 cifar100 i ImageNet16-120.
- **W:** manifest pomiaru ma czas późniejszy niż hash G6a; przed G6a skrypt odmawia odczytu JAHS i FCNet.
- **Źródło:** decyzja autora; f4 A4.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### A5. Pilotaż czasu GPU

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-O4, `plan:35`.
- **Treść.** Opcja **(a)**: jawny wyjątek przed G6a, **8 treningów** na CIFAR-100, z kontekstów z osobnego strumienia, poza listą bazy. Odczytywany jest wyłącznie czas. Na wyjściu: łączny i średni czas oraz liczba awarii. Surowy log idzie do pliku objętego hashem. Wpływ na n wyłącznie przez regułę SP2. Ujawnienie: sekcja „Pomiary projektowe przed G6a” w prerejestracji, nie P11. Koszt ≈ 0,16–0,38 GPU-h [SZACUNEK].
- **W:** konteksty pilotażu rozłączne z kontekstami bazy; plik wynikowy ma tylko pola czasu i awarii; żaden trening pilotażu nie wchodzi do bazy.
- **Źródło:** decyzja autora; f4 A5, ad3 §6, ad5 §2.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### A6. Cytaty

- **Stan:** nie jest decyzją.
- **Uzupełnia:** nic.
- **Treść.** Sprawa cytatów Noska, COCO i Bartza jest opisana w `f4:195-212`. PDF-y i wpisy w `refs.bib` trzeba dodać przed użyciem w tekście.
- **W:** brak. **Źródło:** f4 §3.2.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### A7. Oracle KG na II-Plus

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-O10.
- **Treść.** Opcja **(a)**: oracle KG na **28 parach**, tym samym zakresie wiedzy co KG. 3 336 zapytań na seed przy n = 8. Czas: NIESPRAWDZONE.
- **W:** zbiór par oracle = zbiór par KG na II-Plus; q liczone od P⁺ wśród 28 par.
- **Źródło:** decyzja autora; f4 A7.
- **Data:** 2026-11-23. **Zależność a–d:** a), b) przez R2-D3.

### A8-I. Seedy celów NB201

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-V2.
- **Treść.** Opcja **(b)**: osobna pula **182–211**, tylko dla celów kanonicznych na NB201 cifar100 i ImageNet16-120. Runy przy b = 100, koszt ≤ 0,01 worker-h. Przy (b-1) runy przy b = 350, a cele @50, @75 i @100 z prefiksu, koszt ≈ 0,04 worker-h.
- **W:** seedy celów rozłączne z 1–60, 62–121 i 122–181; hash celów w G6a; przy (b-1) cele @50–@100 z runów b = 350 są równe celom z runów b = 100.
- **Źródło:** decyzja autora; f4 A8, ad5 §5, ad6 §3.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### A8-II. Seedy N-5 na II-Plus

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-V11 (bez zmiany treści).
- **Treść.** Opcja **(a)**: baseline'y N-5 i Q-3 na NHB-II-Plus to **nowe runy na seedach 62–91** w nowym run roocie, jawny wyjątek. Nie są rekordami v005.
- **W:** manifest oznacza runy jako nowe; przed N-5 nie istnieje run root II-Plus z tymi seedami; seedy rozłączne z 1–60, 122–181 i pulą A8-I.
- **Źródło:** decyzja autora; ad1 §5.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### A9. Teza przy H1 na korzyść NKG i H3 na korzyść braku grafu

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-V20.
- **Treść.** Opcja **(a)**: rdzeń artykułu to badanie empiryczne P3, a v006 w tekście głównym jako wynik wyznaczający granicę. q = 0 vs V0 **tylko opisowo** (δ, CI). Tytuł ani abstrakt nie mogą mówić, że wiedza dziedzinowa przyspiesza P3-eLyMPuS. Zdania dla każdego wyniku H2 z `f4:979-983` idą do prerejestracji. Ostateczny tytuł: decyzja A.2 po G8.
- **W:** skrypt raportu wybiera zdanie wyłącznie z werdyktów H1–H3; dla q = 0 vs V0 nie zwraca p-value.
- **Źródło:** decyzja autora; f4 A9, ad1 §6.
- **Data:** 2026-11-23. **Zależność a–d:** a), b), c), d).

### A10. Pomiar ρ i remisów

- **Stan:** decyzja autora 2026-11-23. Budżet b = 100 to stała C5, nasz wybór bez źródła.
- **Uzupełnia:** R2-D4, R2-D5, `plan:35`. Pozycja EX2 listy A11.
- **Treść.** Po G4, przed G6a. NB201 cifar100 i ImageNet16-120, seedy 31–60, b = 100. Baza z drugiego źródła, policzona przy kalibracji G1-V15, poza bazami końcowymi. q ∈ {10, 30}, bez selekcji. Ramiona (8): V0, q = 0 oraz KG, NKG-zamknięty i graf losowy przy każdym q. 480 runów, ≈ 0,08–0,66 worker-h [SZACUNEK].

  **Estymand** θ_{c,q} = średnia z dwóch źródeł populacyjnego Spearmana miary dyskretnej dwóch ramion na tym samym seedzie, z midrangami i cenzurą. Kontrasty: H1, H2, H3, KG–V0.

  **Przedział:** tanh(atanh(θ̂) ± 1,645·SE\*), SE\* po ważnych replikacjach z 4 000, `default_rng([20261122, 730, id])`. Reguły brzegowe: n_S < 3, źródło bez wariancji, < 95 % ważnych replikacji albo SE\* = 0 dają „nieokreślone”; żadne źródło nie jest pomijane przy uśrednianiu; θ̂ = ±1 (oba źródła) daje status brzegowy, L = U = θ̂; replikacja |θ̂\*| ≥ 1 − 10⁻⁶ jest jawnie obcinana przed atanh.

  **Strefy** (najgorsza po q, A < nieokreślone < N < P < W): W: L ≥ 0,5, MDE (B) ≤ 0,080; P: L < 0,5 ≤ U, MDE (B) ≤ 0,102; N: 0 ≤ U < 0,5, MDE (B) ≤ 0,102; A: U < 0, stop do decyzji autora; nieokreślone jak N.

  **Raport dla autora:** strefa najgorsza po q dla każdego z 4 kontrastów, B̄\* = min po q z B̄(q) dla KG–V0 bez etykiety q, łączna liczba runów i awarii. Surowy log jest objęty hashem G6a i **zamknięty dla wszystkich, także dla autora, do G6b**. Pomiar niczego nie zmienia automatycznie. Ujawnienie: sekcja „Pomiary projektowe przed G6a”, nie P11.
- **W:** manifest tylko z dwóch źródeł NB201 i seedów 31–60; skrypt odmawia odczytu JAHS, FCNet, NHB i II-Plus; graf na S nie używa wartości z S; raport wg whitelisty; konfiguracja G6a bajtowo niezależna od wyniku; niezmienniczość raportu przy tych samych strefach i B̄\*; zamiana etykiet q nie zmienia raportu; przed G6b jedyną operacją na logu jest SHA-256; przypadki brzegowe θ̂ wg tabeli z ad3 §3.
- **Źródło:** decyzja autora; ad1 §2, ad2 §6–§8, ad3 §2–§3, ad5 §3.
- **Data:** 2026-11-23. **Zależność a–d:** przy (b-1) kontrasty wg planu (b-1).

### A11. Zamknięta lista wyjątków przed G6b

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** R2-D4, `plan:35`.
- **Treść.** **Żadnego ramienia G przed G6b** na prawdziwych instancjach benchmarków. Testy na krajobrazach syntetycznych nie wymagają pozycji z listy. Test uruchamiający ramię G na prawdziwej tablicy wymaga pozycji z listy, a dziś takiej nie ma. Test adaptera bez ramienia nie jest objęty zakazem. Zamknięta lista:

  | ID | Pozycja | Ramiona | Instancje | Seedy | b | Moment | Runy |
  |---|---|---|---|---|---|---|---|
  | **EX1** | selekcja q wg G1-V4, z W(v) z R2-D4 | NKG-zamknięty, graf losowy | źródła każdego foldu | 1–30 | 100 | między G6a i G6b | ≤ 7 200 |
  | **EX2** | pomiar A10 | 8 konfiguracji | NB201 cifar100, ImageNet16-120 | 31–60 | 100 | po G4, przed G6a | 480 |
  | **EX3** | pilotaż Y | V0 | NB201 cifar100, ImageNet16-120 | 31–60 | 100 | przed G6a | 60 |
  | **EX4** | pilotaż s, **tylko gdy przed G6a b_class = b-1** | V0, KG, KG-losowy | NB201 cifar100, ImageNet16-120 | 31–60 | 350 | po G4, przed G6a | 0 albo 300 |
  | **EX5** | pilotaż skryptów analiz, baza zastępcza | 12 ramion | NB201 cifar100, ImageNet16-120 | 31–40 | 350 | w G6a, przed hashem | ≤ 240 |
  | **EX6** | pilotaż kosztu, układ wewnętrzny foldu | 10 ramion, bez oracle | JAHS jako źródło foldu | 31–32 | 350 | po selekcji, przed hashem G6b | ≤ 60 |

  Manifest każdego przebiegu ma `item`, `arms`, `instances`, `seeds`, `stage`, hash kodu; dla EX1 i EX6 także `run_instance`, `base_source`, `fold_target`, a dla EX6 także `b`. Bez poprawnego `item` skrypt odmawia uruchomienia.

  **EX1:** przed G6b log tylko do pliku objętego hashem, na wyjściu wyłącznie q\*, q_r\* i liczba awarii.

  **EX5:** skrypty czytają rekordy EX5 wyłącznie po to, by zwrócić pass/fail i listę brakujących pól. Rekordy są dla ludzi zamknięte do G6b. **Zakaz otwierania logu A10 nie ma wyjątku.**

  **EX6:** run na zbiorze JAHS o indeksie i w porządku (cifar10, colorectal, fashion) używa bazy (i + 1) mod 3, a fold to (i + 2) mod 3. Graf powstaje wyłącznie z D i N bazy, q\*(T), q_r\*(T) i seeda; ramiona zepsute i losowe używają strumienia `seed + 10⁶`, kolejność f1, f2. Raport: `item`, `runs`, `failures`, `worker_seconds_total`, jedna suma czasu, 2 cyfry znaczące. Służy wyłącznie harmonogramowi G7. Koszt ≈ 0,33–1,09 worker-h [SZACUNEK].
- **W:** strażnik odmawia ramienia, instancji, seeda lub układu spoza pozycji; EX6: podmiana tablic instancji runu i celu foldu nie zmienia grafu; EX5: wyjście ma dokładnie `status` i `missing`, ścieżki poza EX5 są odrzucane, te same schematy dają bajtowo identyczne wyjście; konfiguracje G6a i G6b niezależne od wyników EX5 i EX6.
- **Źródło:** decyzja autora; ad3 §1, ad4 §1–§2 i §4.1, ad5 §3 i §5.
- **Data:** 2026-11-23. **Zależność a–d:** przy (b-1) ramiona wg planu (b-1).

### TOST

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-V19.
- **Treść.** KG vs V0, 10 warstw, m = 0,147. **Bootstrap wspólny**: 90 % przedział percentylowy, 4 000 powtórzeń, te same seedy dla obu ramion. Przedział T-δ = T ± 1,645·SE to analiza wrażliwości. Raport **R1 + R2 + R5**.

  Werdykt bazowy jak `tests.py:65-66`. Etykieta tylko przy „equivalent”, B̄ w ułamkach dokładnych: **B̄ < 0,147 → mechanically equivalent; 0,147 ≤ B̄ ≤ 0,2775 → equivalent, low information; B̄ > 0,2775 → equivalent.** Próg 0,2775 = 1 − 0,85² pochodzi z syntetyku, ustalono go po obejrzeniu wyników i nie ma źródła.

  Gdy werdykt należy do rodziny „equivalent”, a CI wyklucza 0: „The difference between KG and V0 lies within the equivalence margin (|δ| < 0.147) but is not zero: δ = {δ}, 90% CI [{lo}, {hi}], median raw difference {r} evaluations ({arm} needed fewer). This result does not show that KG has no effect.”

  Raport: n_k, h_k, s_k, B_k, δ_k, T, T′, CI, przedział T-δ, surowa różnica; zbiorczo mediana i IQR h_k i s_k, B̄, liczba warstw z h_k = 1, N_B.
- **W:** etykieta tylko przy „equivalent”; 10 warstw z c = 51/60 daje „low information”, a z c = 56/60 „mechanically equivalent”; przedział T-δ, T′ i etykieta nie zmieniają werdyktu; szablon przy CI wykluczającym 0 zawiera δ, surową różnicę i zdanie o braku wniosku; h_k ≤ s_k i |δ̂_k| ≤ B_k.
- **Źródło:** decyzja autora; ad2 §2.
- **Data:** 2026-11-23. **Zależność a–d:** przy (b-1) zostaje osobnym pytaniem przy horyzoncie 100.

### T/T′

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** A1, TOST.
- **Treść.** Werdykty na T. T′ raportowane obok, opisowo, przy każdym kontraście. D_k = średnia sign(b_i − a_i), δ′_k = (n_k·δ_k − D_k)/(n_k − 1), T′ = średnia δ′_k. T′ nie zmienia żadnego werdyktu.
- **W:** T′ = średnia po i ≠ j; usunięcie T′ nie zmienia żadnego p, CI ani werdyktu; kolumna T′ przy H1, H2, H3 i TOST.
- **Źródło:** decyzja autora; ad2 §3.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### M1

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** TOST.
- **Treść.** Etykieta wg B̄ bez zmian. Przy werdykcie z rodziny „equivalent”:
  - 0 < N_B < 10: „w N_B z 10 przestrzeni |δ| nie mogło osiągnąć marginesu, bo ramiona prawie się nie różnią; werdykt opiera się głównie na pozostałych”. EN: „In {N_B} of the 10 spaces |δ| could not reach the margin because the arms barely differ; the verdict rests mainly on the remaining spaces.”
  - N_B = 10: „w 10 z 10 przestrzeni |δ| nie mogło osiągnąć marginesu, bo ramiona prawie się nie różnią; równoważność wynika z tej konstrukcji i nie jest niezależnym dowodem neutralności wiedzy”. EN: „In 10 of the 10 spaces |δ| could not reach the margin because the arms barely differ; the equivalence follows from this construction and is not independent evidence that the knowledge is neutral.”
- **W:** N_B w ułamkach dokładnych; zdanie tylko przy rodzinie „equivalent” i N_B > 0; M1 nie zmienia etykiety, werdyktu, CI ani p; N_B = 10 implikuje B̄ < 0,147.
- **Źródło:** decyzja autora; ad3 §4, ad4 §4.2.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### N-4

- **Stan:** decyzja autora 2026-11-23 (SP1).
- **Uzupełnia:** R2-D4 krok 1, `plan:114`.
- **Treść.** N-4 biegnie **przed G6a jako jawny wyjątek**, na NHB-II-Plus, seedy 31–33, b = 350 (GP b = 100). N-4 sprawdza wykonalność siatki N-5 ustalonej przed pilotażem. Autor podaje przed pilotażem `limit_days` (propozycja: 3 dni serwera), a limit i `workers` trafiają do manifestu. F = Σ_m (T_m / c_m) · runs_m w ułamkach dokładnych. `fits_limit = (F ≤ limit_days · 86 400 000 · workers)`, remis = mieści się, metoda bez udanego runu = nie mieści się. Raport: `item`, `runs`, `failures`, `pilot_seconds`, `grid_forecast_seconds` (2 cyfry znaczące), `fits_limit`. **Przekroczenie = stop do decyzji autora, bez automatycznej zmiany siatki.**
- **W:** limit w manifeście przed pierwszym runem; seedy ⊂ 31–60 i rozłączne z 62–91; raport ma dokładnie 6 pól; zapis nie przyjmuje wartości celów; decyzja na F przed zaokrągleniem; konfiguracja N-5 bajtowo identyczna przy obu wynikach.
- **Źródło:** decyzja autora; ad4 §4.3, ad5 §1.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### SP2. Reguła n

- **Stan:** decyzja autora 2026-11-23. n_min (C1) i zakres (C2) to nasze stałe, bez źródła.
- **Uzupełnia:** R2-D5, G1-O5, G1-V15.
- **Treść.** **n = min(n_kal, n_bud)**. n może tylko zmaleć. Wejście spoza NB201: wyłącznie łączny czas T_ms i liczba udanych treningów c z A5. `budget_gpu_h` autor podaje przed pilotażem A5 i trafia on do manifestu. B_ms = `budget_gpu_h` · 3 600 000. **n_bud = ⌊B_ms · c / (417 · s_tr · T_ms)⌋**, s_tr = 2. Koszt równy budżetowi mieści się. **n_min = max(2, ⌈n_kal / 2⌉).** n_bud < n_min, c = 0 albo T_ms = 0: stop do decyzji autora. Reguła dotyczy treningów GPU (baza NHB); JAHS, FCNet i NB201 mają n_kal. Przy n < n_kal bierzemy pierwsze n kontekstów z ustalonej listy i ujawniamy, że n nie spełnia kryterium Jaccard ≥ 0,9.
- **W:** n_bud jest dokładnym maksimum; n ≤ n_kal; większy budżet nie obniża n; budżet w manifeście przed pierwszym treningiem A5; funkcja przyjmuje tylko T_ms i c; przypadki stopu bez wartości n; bazy CPU mają n_kal; raport podaje n_kal, n, n_bud i flagę.
- **Źródło:** decyzja autora; ad4 §5.2, ad5 §2.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-D1. Hipotezy (G1-V20)

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-V19. Nowy wpis G1-V20.
- **Treść.** H1: NKG-zamknięty(q\*) vs V0 = efekt **pakietu** „graf + brak weryfikacji”. Test (B), dwustronnie, α = 0,05, 9 warstw (bez II-Plus), miara G1-V2. Nieodrzucona albo odrzucona z δ < 0: STOP, H2 i H3 tylko opisowo. Po odrzuceniu na korzyść NKG: rodzina {H2 vs losowy(q_r\*), H3 vs kontrola q = 0}, Holm, α = 0,05, dwustronnie: odrzuć mniejsze p przy p ≤ 0,025, a drugie tylko wtedy, gdy p ≤ 0,05. Kierunek = znak T. Interpretacja: tabele z `f4:332-344` i A9.
- **W:** H2 i H3 nie są liczone potwierdzająco bez bramki; test Holma na danych sztucznych dla każdej z 9 komórek.
- **Źródło:** decyzja autora; f4 R2-D1, ad4 U5.1. Holm: wymaga PDF-u.
- **Data:** 2026-11-23. **Zależność a–d:** b).

### R2-D2. Selekcja bez q = 0

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-V4, G1-O1.
- **Treść.** Selekcja tylko po q ∈ {5, 10, 20, 30, 50, 75}. Jedno q\* na fold, stosowane osobno do rankingu f1 i f2, remis → mniejsze q. Cel bez par z D > 0: G = ∅ dla tego celu. |P⁺| = 0 dla obu celów: fold nie ma grafu, q\* nie istnieje, ramię = kontrola q = 0, log.
- **W:** gdy fold ma graf, q\* ∉ {0, 100}; deterministyczny wybór przy remisie.
- **Źródło:** decyzja autora; f4 R2-D2, ad4 U5.4.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-D3. NKG na II-Plus

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-V13, G1-V19.
- **Treść.** NKG-zamknięty i jego pochodne nie biegną na II-Plus. H1–H3 na 9 warstwach. Na II-Plus 4 ramiona: V0, KG, NKG-1/x, oracle KG. Przewidywanie „≈ V0” dotyczy tylko NKG-1/x. Krzywa P4 na II-Plus tylko dla KG.
- **W:** plan siatki nie zawiera ramion NKG-zamkniętego na II-Plus; przewidywanie przypisane do NKG-1/x.
- **Źródło:** decyzja autora; f4 R2-D3.
- **Data:** 2026-11-23. **Zależność a–d:** **a) i b)**; odpowiedź negatywna wymaga powrotu do tej decyzji.

### R2-D4. Kolejność G6

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-O4, kroki 3, 5, 11, `plan:35, 45`.
- **Treść.** **G6a → treningi → G6b → G7.** G6a: hash kodu, procedur, siatki, reguły q\*, seedów, analiz, n, Y i celów NB201, logu EX2 i, przy b_class = b-1, logu EX4. G6b: hash baz, q\*, q_r\* i celów II-Plus. Kolejność:
  1. Przed G6a: CPU na NB201 cifar100 i ImageNet16-120 (kalibracja n, cele NB201, EX2, EX3, przy b_class = b-1 także EX4, zgodność f2 wg R2-D18), pilotaż GPU A5 i, jako jawny wyjątek, N-4.
  2. **G6a** (w nim EX5).
  3. Treningi G1-15 → baza NHB. Bazy JAHS, FCNet i NB201.
  4. Selekcja q\* i q_r\* na źródłach (EX1).
  5. Pilotaż kosztu EX6.
  6. Kanoniczne P3 na II-Plus → cele II-Plus.
  7. Kappa na pełnej tabeli, sprawdzenie „NKG-1/x ≈ KG”.
  8. **G6b** → G7.

  Kontrola G1-V9 i tabela kappa nie zmieniają żadnej decyzji projektu. Zmiana procedury po G6a jest odstępstwem.
- **W:** hash G6b zawiera hash G6a; n w manifeście treningów = n z G6a; pierwszy run G7 jest późniejszy niż G6b; hash celów NB201 i Y jest w G6a; przed G6b skrypt selekcji zapisuje log tylko do pliku objętego hashem, a na wyjście podaje wyłącznie q\*, q_r\* i liczbę awarii.
- **Źródło:** decyzja autora; f4 R2-D4, ad4 U5.6–U5.7, ad5 §1.
- **Data:** 2026-11-23. **Zależność a–d:** treningi nie zależą; użycie bazy NKG zależy od b).

### R2-D5. Granica danych

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-T6, G1-V19.
- **Treść.** Decyzje globalne pochodzą **tylko z NB201 cifar100 i ImageNet16-120**. Selekcja q\* per fold bez zmian. Jedyny wyjątek: reguła n z SP2, przez agregat czasu z A5. Pomiary harmonogramu i wykonalności (EX6, N-4) nie zmieniają n, q, baz, ramion, budżetu ani hipotez. Liczby z `m1` i `m4` nie wchodzą do projektu.
- **W:** każdy pilotaż, którego wynik może zmienić decyzję globalną, ma w manifeście tylko dozwolone instancje; kontrola G1-V9 i tabela kappa są tylko raportowane; konfiguracje G6a i G6b są bajtowo niezależne od EX6 i N-4.
- **Źródło:** decyzja autora; f4 R2-D5, ad4 U5.10, ad5 §2.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-D6. Cele miary

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-V2, G1-T6, N-5.
- **Treść.** Źródła NB201: kanoniczne P3, seedy wg A8-I, kod metod jak `c674c91e` + nowy adapter, front IGD+ z tablicy, cele przed G6a w hashu G6a. II-Plus: kanoniczne P3 z N-5 (seedy wg A8-II) po G6a i przed G7, cele w hashu G6b.
- **W:** cele istnieją i mają hash przed pierwszym runem ramienia; seedy celów rozłączne z 1–60 i 122–181.
- **Źródło:** decyzja autora; f4 R2-D6. COCO: wymaga PDF-u.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-D7. Leniwa dominacja

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-T1, G1-V10.
- **Treść.** Reguła pominięcia z A2. Zdarzenie licznika = pominięcie f1 dla kandydata bez trafienia f1. Oszacowanie: jeśli `virtual[g]` ma rozwiązanie zgodne z x na kontekście `vig[g]`, dodaj 0; inaczej dodaj liczbę poprawnych genotypów `_compute` spoza `EvalCache` i dopisz x do `virtual[g]`. Zapis: zysk na JAHS = 0.
- **W:** 0 zdarzeń ⇒ historia identyczna jak bez leniwej dominacji; na syntetycznym f2 z wagami JAHS licznik = 0; `virtual` nie zmienia historii; testy obejmują f1 i f2 weryfikowane osobno i razem oraz wpis pełny i częściowy.
- **Źródło:** decyzja autora; f4 R2-D7. Pomysł własny, raport G0 §4.3.
- **Data:** 2026-11-23. **Zależność a–d:** b).

### R2-D8. Ramię V0-v005-order

- **Stan:** decyzja autora 2026-11-23: opcja (b).
- **Uzupełnia:** G1-T3. G1-V12 bez zmian.
- **Treść.** Ramię wrażliwości V0-v005-order (odniesienie = pierwsza wartość poprawna), 9 przestrzeni, seedy 122–181. H1 powtórzona względem niego **eksploracyjnie**. Koszt ≈ 0,74 worker-h.
- **W:** przy braku komórek niepoprawnych ramię daje porządek jak `elympus.py:85-87`.
- **Źródło:** decyzja autora; f4 R2-D8.
- **Data:** 2026-11-23. **Zależność a–d:** d).

### R2-D9. Strona testu

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-V1, G1-V19.
- **Treść.** H1 **dwustronnie**, α = 0,05. MDE (B) przy 9 warstwach i σ = 1: 0,099–0,041 dla ρ = 0–0,85.
- **W:** test zwraca znak i p dwustronne.
- **Źródło:** decyzja autora; f4 R2-D9.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-D10. Margines i Y

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-V19.
- **Treść.** m = 0,147 główne, m = 0,33 tylko w suplemencie. Y jako przedział z dwóch modeli cenzury (A: skrócenie całej miary, B: skrócenie tylko osiągniętych celów), na runach V0 z NB201 cifar100 i ImageNet16-120, seedy 31–60, przed G6a. Dla r na siatce co 1 pp: przekształć miarę V0, policz δ względem niezmienionych runów. Y = najmniejsze r z δ ≥ 0,147. Seed 20261122. Y wchodzi do hasha G6a i nie zmienia m. Tekst: „KG nie oszczędza więcej niż Y_min–Y_max %”.
- **W:** oba modele zwracają δ = 0 przy r = 0 i δ niemalejące z r.
- **Źródło:** decyzja autora; f4 R2-D10. Romano 2006: wymaga PDF-u; progi to konwencja.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-D11. Pomiar cieniowy

- **Stan:** decyzja autora 2026-11-23: opcja (b).
- **Zastępuje:** zakres JAHS w G1-V17.
- **Treść.** JAHS: każda odpowiedź bez weryfikacji w **pierwszych 100 ewaluacjach**, we wszystkich ramionach, także q = 0. Tablice: cały run. Koszt JAHS ≈ 2,7 worker-h [SZACUNEK].
- **W:** historia z pomiarem = historia bez niego; log zawiera liczbę odpowiedzi bez weryfikacji per ramię.
- **Źródło:** decyzja autora; f4 R2-D11.
- **Data:** 2026-11-23. **Zależność a–d:** c); przy (b-1) do ponownego otwarcia.

### R2-D12. Siatka q i wersje zepsute

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-O1, G1-V7.
- **Treść.** Siatka q = {0, 5, 10, 20, 30, 50, 75, 100}, selekcja na {5, 10, 20, 30, 50, 75}. Wzór k: R2-D21. Zepsucie: f ∈ {0,1; 0,5}; s_zam = min(round_half_up(f·|E|), |E|, |nie-E|), przy |E| ≥ 1 i |nie-E| ≥ 1 co najmniej 1; dla f = a/b wynik = (2·a·|E| + b) // (2·b). Losuj s_zam par z E i s_zam z nie-E strumieniem seed + 10⁶ i zamień stany. Losowa: |E| krawędzi jednostajnie ze wszystkich par. E = ∅: wersje zepsute tego celu = ∅, log. Remis na progu: wszystkie pary z D ≥ D_progu.
- **W:** k(q) niemalejące; gęstość stała; 1 ≤ s_zam ≤ min(|E|, |nie-E|); determinizm przy tym samym seedzie.
- **Źródło:** decyzja autora; f4 R2-D12. Wartości to nasz wybór.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-D13. Seedy i stałe analiz

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-O2, G1-V9, G1-V19.
- **Treść.** Selekcja: seedy **1–30**. Pilotaże: **31–60**. Krzywe P4 na celach: po G6b, seedy **122–151**, punkty q\* i q = 0 z ramion głównych, na II-Plus tylko KG. `TOST_SEED_V006 = 20261122`.
- **W:** q\* ma hash przed pierwszym runem P4; zbiory seedów rozłączne.
- **Źródło:** decyzja autora; f4 R2-D13.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-D19. Polityka awarii

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** `CLAUDE.md` §3 (awarie runów).
- **Treść.** Awaria infrastruktury → powtórka nieudanych runów, liczba w raporcie. Błąd kodu ramienia → powtórka wszystkich runów ramienia. Błąd bazy lub selekcji → powtórka foldu i wszystkich zależnych ramion, odstępstwo. Awaria treningu GPU → powtórka z tym samym seedem; po 3 próbach kontekst wymieniany na następny z listy i ujawniany. Awaria pomiaru cieniowego → run ważny, brak trafności w logu.
- **W:** raport zawiera liczbę awarii per przyczyna; żaden run nie znika.
- **Źródło:** decyzja autora; f4 R2-D19.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-D20. Graf losowy z własnym q

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-T3. G1-V7 bez zmian.
- **Treść.** Osobna selekcja **q_r\*** dla grafu losowego: ta sama siatka, reguła i foldy, 30 seedów deweloperskich, graf per run ze strumienia seed + 10⁶. Komparator H2 = ramię losowy(q_r\*). „Losowa” z G1-V7 przy q\* zostaje opisowo. Gdy q_r\* = q\*, oba ramiona są identyczne i liczone raz. NHB bierze q_r\* z NB201 wg A3. Na II-Plus H2 nie obowiązuje.
- **W:** selekcja q_r\* czyta z bazy wyłącznie |P⁺| per cel; q_r\* w hashu G6b; przy q_r\* = q\* historia ramion jest identyczna.
- **Źródło:** decyzja autora; f4 R2-D20.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-D21. Minimalny graf

- **Stan:** decyzja autora 2026-11-23: opcja (b).
- **Uzupełnia:** G1-V4, G1-O1, R2-D12.
- **Treść.** Dla q = 0: k = 0. Dla q > 0: **k = max(⌈q·|P⁺|/100⌉, min(3, |P⁺|))**. **Próg 3 to nasza stała, wybrana po obejrzeniu wyników syntetycznych, bez źródła w literaturze.** Do prerejestracji: „The minimum of three edges for q > 0 is our own constant, chosen after inspecting synthetic results only; it has no source in the literature and no benchmark value was used to set it.”
- **W:** k = 0 dla q = 0; k ≥ min(3, |P⁺|) dla każdego q > 0 z siatki selekcji; log odsetka foldów na progu.
- **Źródło:** decyzja autora; f4 R2-D21, ad4 §5.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### SP3. Wyzwalacz G1-V14 a N-4

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Zastępuje:** wyzwalacz „jeśli pilotaż N-4 pokaże duży odsetek duplikatów” i wariant (b′) w G1-V14.
- **Treść.** Reprezentacja (c) z G1-V14, dwie zmienne zgodne z benchmarkiem, zostaje na stałe. Odsetek duplikatów funkcjonalnych jest tylko raportowany po G7. N-4 raportuje wyłącznie czas i awarie i nie wpływa na reprezentację.
- **W:** kod reprezentacji nie zależy od żadnego wyniku N-4; log runów zawiera liczbę duplikatów.
- **Źródło:** decyzja autora; ad5 §3.3, ad6 §1.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy. Pytanie 6: patrz R2-D14.

### R2-D14. Momentum przy Adamie

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-V14. **Zastępuje:** kanonizację genotypu i pomijanie ruchu w G1-O14.
- **Treść.** Momentum jest **zwykłą zmienną** genotypu we wszystkich metodach, także przy Adamie. Ruch po momentum przy Adamie **kosztuje ewaluację** i żadna metoda go nie pomija. Odsetek duplikatów funkcjonalnych raportujemy po G7. Para momentum–optymalizator zostaje zależna z definicji przestrzeni.

  **Wymaganie wobec N-1 i N-2.** Genotyp ma zawsze optymalizator (3 wartości) i momentum (0,7, 0,8, 0,9). Adapter nie zmienia genotypu. Przy SGD i RMSprop podaje surogatowi wartość z genotypu. Przy Adamie podaje stan „inactive” dokładnie tak, jak koduje go oficjalny kod benchmarku, a N-1 zapisuje to kodowanie z plikiem i linią. Jeśli kod tego stanu nie definiuje: stop do decyzji autora. Cache i budżet są kluczowane pełnym genotypem (`v005/common.py:69-110`, `stepper.py:85-95`), więc genotypy różniące się tylko momentum przy Adamie to osobne ewaluacje.

  **Pytanie 6 do M. Przewoźniczka.** Mail poszedł ze starszą wersją: nieaktywna zmienna ma stałą wartość, a eLyMPuS jej nie rusza. Odpowiedź nie potwierdza automatycznie tego wpisu. Zgoda na pomijanie nie zmienia R2-D14 (równe warunki metod), a pomijanie może trafić do `v007-ideas.md`. Brak uwag również nie zmienia R2-D14 i nie jest zgodą na zwykłą zmienną. **Zastrzeżenie wobec zwykłej zmiennej oznacza powrót do R2-D14.**
- **W:** trzy genotypy różniące się tylko momentum przy Adamie mają różne klucze cache i trzy ewaluacje; adapter zwraca dla nich identyczne wartości obu celów, a test N-3 na prawdziwym surogacie zwraca wyłącznie pass/fail; niepowodzenie = stop do decyzji autora; żadna metoda nie pomija ruchu; brak stanu „inactive” kończy się odmową; log zawiera liczbę duplikatów, a raport po G7 ich odsetek per metoda; reprezentacja nie zależy od N-4.
- **Źródło:** decyzja autora; f4 R2-D14, ad6 §1 i §6. Hirose i in. 2026: s. 4 „when Adam [36] is selected, since recommended values exist for the exponential decay rates, we designed a conditional search space where the momentum becomes inactive”; s. 5, Tabela 2 i 3; s. 6 „The input features for surrogate models consist of 15 dimensions”, momentum „without any further mathematical transformations”. Kodowanie stanu „inactive”: NIESPRAWDZONE.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy. Zależy od odpowiedzi na pytanie 6 w sposób opisany wyżej.

### R2-D15. KG bez kontroli losowej w siatce głównej

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-T3.
- **Treść.** Bez nowego ramienia w siatce głównej: 12 ramion. Opis: „KG − V0 = treść grafu + wyłączenie reguły »VIG pusty« od 3. wywołania”. Log udziału ewaluacji z wywołań ≥ 3. KG-losowy biegnie tylko w EX4 i w planie (b-1), gdzie jest wymagany.
- **W:** log zawiera numer wywołania każdej ewaluacji; siatka główna nie zawiera KG-losowego przy b_class ≠ b-1.
- **Źródło:** decyzja autora; f4 R2-D15, ad6 §2.
- **Data:** 2026-11-23. **Zależność a–d:** b).

### R2-D18. Niezależność źródeł

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-O6, R2-D4 krok 1.
- **Treść.** Przed G6a: zgodność grafu f2 między NB201 cifar100 i ImageNet16-120, bez celu. Dla NHB ↔ NB201: porównanie **protokołów z PDF-ów**, bez wartości z tablicy NHB. Wynik jest opisany w prerejestracji, a wpis do Limitations powstaje dopiero po tym pomiarze. Wynik niczego nie zmienia automatycznie.
- **W:** skrypt odczytuje tylko dozwolone zbiory.
- **Źródło:** decyzja autora; f4 R2-D18. Li 2021, Hirose 2021 (PDF-y w repozytorium).
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-P7. Moment pomiarów

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** `rej:61, 98, 99`.
- **Treść.** Przy A4 (a): bazy instancji będących celem liczymy **po G6a**, a przed G6a tylko NB201 cifar100 i ImageNet16-120 (kalibracja n, R2-D18).
- **W:** jak A4.
- **Źródło:** decyzja autora; f4 §3, P7.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-P14. Jedno q\* na fold

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-V6 (iv).
- **Treść.** **Jedno q\* na fold, stosowane osobno do rankingu f1 i f2** (nie: dwa q, nie: q per cel rotacji).
- **W:** konfiguracja foldu ma jedno q\*; ranking f1 i f2 liczony osobno.
- **Źródło:** decyzja autora; f4 §3, P14.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-P20. k na II-Plus

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-O13.
- **Treść.** q na II-Plus liczone **od P⁺ wśród 28 zmierzonych par**.
- **W:** k na II-Plus = wzór z R2-D21 przy |P⁺| wśród 28 par.
- **Źródło:** decyzja autora; f4 §3, P20.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-P21. Krzywa P4 na II-Plus

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** krok 10 procedury G1-6.
- **Treść.** Krzywa P4 dla KG i NKG-zamkniętego; **na II-Plus tylko dla KG** (R2-D3).
- **W:** plan P4 nie zawiera NKG-zamkniętego na II-Plus.
- **Źródło:** decyzja autora; f4 §3, P21.
- **Data:** 2026-11-23. **Zależność a–d:** a), b) przez R2-D3.

### R2-P22. Moment kappa

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** krok 5 procedury G1-6.
- **Treść.** Kodowanie „pomiar vs literatura” i kappa na pełnej tabeli: **między G6a a G6b** (R2-D4).
- **W:** wynik kappa nie zmienia bazy, q\*, ramion ani hipotez.
- **Źródło:** decyzja autora; f4 §3, P22.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### Plan (b-1)

- **Stan:** decyzja autora 2026-11-23.
- **Zastępuje:** fragment „Otwarte (osobna decyzja)” w G1-V19 w części planu warunkowego.
- **Treść.** **Kto klasyfikuje:** autor, na podstawie dosłownego tekstu odpowiedzi na pytanie b). Claude przygotowuje cytat i przyporządkowanie, ale nie klasyfikuje. Wejściem nie jest wynik EX4 ani żaden log.

  Klasy: **tak**; **(b-1)**: pominięcie daje błędne działanie mechanizmu, gwarancja per zmienna nie obejmuje pamięci z kontekstami innych zmiennych i prowadzi to do błędnego działania, albo pominięcie psuje harmonogram lub CheckCircuits; **(b-2)**: brak gwarancji teoretycznej bez stwierdzenia błędnego działania; **niejednoznaczna**: autor zadaje jedno pytanie uzupełniające, a G6a czeka. G6a zapisuje `b_class ∈ {tak, b-1, b-2, brak odpowiedzi}`.

  **(b-1) przed G6a:** H1′ = KG vs V0, test (B), dwustronnie, α = 0,05, K = 10, n = 60; miara @100 / @200 / @350, brak celu = 351, horyzont 350; selekcja q na KG przy b = 350, q_r\* na KG-losowym. H2′ = KG vs KG-losowy po odrzuceniu H1′ na korzyść KG, α = 0,05.

  **Ramiona (7):** V0, V0-v005-order, KG, KG-losowy, słaba, zła, oracle KG. Na II-Plus: V0, KG, KG-losowy, oracle KG. Słaba i zła to wersje grafu KG wg G1-V7: zamiany 10 % i 50 %, algorytm liczby zamian z R2-D12, strumień seed + 10⁶. KG zna tylko krawędzie i pary nieznane, więc zamiana przenosi krawędź do par nieznanych, a parę nieznaną do krawędzi. Gęstość jest stała.

  **4 020 runów głównych** (7 × 9 × 60 + 4 × 60). Koszt netto ≈ +3,2 do +3,9 worker-h przed przeniesieniem EX4, a ≈ +3,4 do +4,2 względem toru bez (b-1) [SZACUNEK]. Tor G przy (b-1): ≈ 17,4–20,9 worker-h. Przy wyniku EX4 „moc < 0,8” wynik KG jest eksploracyjny.

  **Odpowiedź po G6a:** jawne odstępstwo, obydwa wyniki. EX4 nie biegnie, a wynik KG jest eksploracyjny, chyba że autor przyjmie jawne odstępstwo także dla EX4. **(b-2):** zmienia tylko opis: NKG jest wariantem empirycznym, bez powołania na gwarancję z GECCO'26 §3.1.

  **Zmieniają się przy (b-1):** G1-V2, V4, V5, V7, V9, V13, V19, G1-8, G1-T3, R2-D1, D2, D3, D6, D7, D8, D10, D11, D12, D15, D20, D21, A1, A2, A3, A7, A8-I, A9, A10, A11, TOST, M1 (zakres wg ad5 §4.4 i ad6 §4). **Nie zmieniają się:** A4, A5, SP1, SP2, A8-II, R2-D4, D5, D9, D19.
- **W:** G6a zawiera `b_class` i datowany cytat; klasyfikacja ma czas niezależny od otwarcia logów; przy (b-1) lista siedmiu ramion i miara zgodne z tym wpisem; zepsucie grafu KG zachowuje gęstość i liczbę zamian; przy (b-2) konfiguracja bajtowo bez zmian.
- **Źródło:** decyzja autora; `f0:640-683`, f4:623, ad5 §4, ad6 §4.
- **Data:** 2026-11-23. **Zależność a–d:** **b)**.

### EX4. Pilotaż s

- **Stan:** decyzja autora 2026-11-23. Reguła 90 % (C3) to nasza stała, ustalona na danych syntetycznych.
- **Zastępuje:** fragment o pilotażu s w G1-V19 („na konfiguracjach G1-V5, ≈ 1,1 worker-h”).
- **Treść.** **Biegnie tylko wtedy, gdy przed G6a b_class = b-1.** Przy tak, b-2, „brak odpowiedzi” i odpowiedzi po G6a żaden run EX4 nie startuje, a strażnik manifestu odmawia. Przy (b-1) po G6a EX4 nie biegnie, a wynik KG jest eksploracyjny, chyba że autor przyjmie jawne odstępstwo.

  NB201 cifar100 i ImageNet16-120, seedy 31–60, b = 350, po G4 i przed G6a. Ramiona: V0, KG, KG-losowy; q ∈ {10, 30}, bez selekcji; baza z drugiego źródła. **0 albo 300 runów, ≈ 0,21 worker-h w koszcie warunkowym** [SZACUNEK].

  Dla (S, q): e_i = koniec 2. wywołania FIHC w V0; D_i = max(M^V0_i − e_i, 0); **s = Σ(M^V0_i − M^KG_i) / ΣD_i**; s i s^los trafiają tylko do logu. Moc(q) = Φ((T_q − 1,282 · SE_p) / SE_d − 1,96), gdzie SE_p = √(ΣV) / 2, SE_d = √(średnia V · (30/60) / 10). SE_d = 0: „< 0,8”. **Wynik „moc ≥ 0,8”, gdy Moc(q) ≥ 0,8 dla obu q.**

  „Moc < 0,8” oznacza, że przy (b-1) wynik KG jest eksploracyjny, a w tekście: „nie wykazano mocy 0,8”. Runów EX2 ani EX3 nie używamy ponownie. Raport: `item`, `runs`, `failures`, `power_class`. Wartości per q i per źródło w logu zamkniętym dla wszystkich do G6b.
- **W:** manifest wg pozycji EX4 z datowanym b_class = b-1 wcześniejszym niż pierwszy run i hash G6a; przy innej klasie albo po G6a strażnik odmawia, poza (b-1) z zapisanym odstępstwem; graf na S bez wartości z S; skrypt nie otwiera logów A10, EX3 ani EX5; raport 4 pola; niezmienniczość przy tej samej klasie; log zamknięty do G6b; konfiguracja G6a bajtowo niezależna od klasy; s nieokreślone i SE_d = 0 dają „< 0,8”.
- **Źródło:** decyzja autora; `f0:680-683`, ad5 §5, ad6 §3.
- **Data:** 2026-11-23. **Zależność a–d:** b).

### G1-L5R. Powtórka L5 z G0

- **Stan:** decyzja autora 2026-11-23.
- **Zastępuje:** „powtórka L5” w `plan:35`. Ma pierwszeństwo przed zapisem „L5 powtórzone w G3 z tą definicją” w G1-V6 (iii), `rej:136`, oraz przed „Do powtórzenia w G3” w `v006-g0-domain-knowledge.md:508`. Oba te teksty są nieaktualne i pozostają bez zmian.
- **Treść.** Powtórka L5 **nie jest wyjątkiem przed G6**, bo czyta tablicę NHB-II, czyli dane instancji docelowej. Biegnie dopiero **po G7**, z rozłącznym odniesieniem szumu (NHB 555 vs 888), jako **analiza eksploracyjna**. Nie zmienia bazy, q, ramion ani hipotez. Wpływ pierwotnego L5 pozostaje ujawniony w P11. Nie jest pozycją listy EX1–EX6.
- **W:** manifest ma czas późniejszy niż koniec G7; odniesienie szumu używa seedów 555 i 888; wynik jest oznaczony jako eksploracyjny; hashe G6a i G6b oraz konfiguracje ramion nie zależą od tego wyniku.
- **Źródło:** decyzja autora 2026-11-23; `v006-g0-domain-knowledge.md:507-508`; G1-T6 (P11).
- **Data:** 2026-11-23. **Zależność a–d:** pośrednio d), przez definicję D w G1-V6 (i).

### Koszt toru G po wszystkich wyborach

- **Stan:** wynika z pozycji wyżej.
- **Treść.** **Bez (b-1): ≈ 14,0–16,7 worker-h**, zegar ≈ 2,3–2,8 h przy 6 workerach, 2,0–2,4 % z 701,6 h, bez awarii i bez kosztu II-Plus. 12 ramion, 6 720 runów głównych, ≤ 7 200 runów selekcji, 3 420 runów P4. **Przy (b-1): ≈ 17,4–20,9 worker-h**, zegar ≈ 2,9–3,5 h, 2,5–3,0 %, 4 020 runów głównych, bez zmiany kosztu P4 i pomiaru cieniowego. GPU 136–313 GPU-h przy n = 8 i s_tr = 2 [SZACUNEK].
- **Źródło:** ad6 §3–§4. **Data:** 2026-11-23.

### Pozycje otwarte niezależne od G1

Żadna z tych pozycji nie blokuje zamknięcia G1.

| Pozycja | Sprawa | Kiedy trzeba rozstrzygnąć |
|---|---|---|
| R2-D16 | efekt w części rodzin; rekomendacja (a), `f4:637` | przed G6 |
| R2-D17 | Z-7 i AST; rekomendacja (a), `f4:650` | **blokuje G6** |
| Pozostałe R2-Pn | poprawki porządkowe, `f4:151-178` | przy zapisie albo przed G6 |
| Kodowanie „inactive” | jak surogat II-Plus koduje momentum przy Adamie: NIESPRAWDZONE | N-1, N-2 |
| Para momentum–optymalizator | `rej:120` wymienia pary z momentum jako nieznane, `rej:122` tę parę jako zależną; czy krawędź wchodzi do P⁺ i k na II-Plus | N-6, karta G2 |
| N-3, zakresy celów | asercja czyta wartości celów II-Plus; propozycja: tylko pass/fail | przed N-3 |
| Koszt Q-3 | N-4 nie mierzy ramienia z bramką kwantylową | przed Q-3 |
| PDF-y źródeł | Holm, van Elteren, Romano, Cliff, COCO, Nosek, Bartz-Beielstein, Konietschke i Pauly, Munzel | przed użyciem w tekście |
| `limit_days`, `workers` | autor podaje przed N-4 | przed N-4 |
| `budget_gpu_h` | autor podaje przed A5 | przed A5 |
| `b_class` | klasyfikacja odpowiedzi na pytanie b) | przed G6a, jeśli odpowiedź nadejdzie |

## 2. Fragmenty do przekreślenia

Każdy fragment dostaje `~~…~~` i strzałkę do nowego wpisu.

| `rej` | Fragment do przekreślenia | Nowy wpis |
|---|---|---|
| 131 | **warstwowy test rangowy van Elterena** | A1 |
| 134 | argmin po siatce q (bez q = 100 %) | R2-D2 |
| 135 | selekcja **tylko na NKG-zamkniętym** przy b = 100 (≈ 0,8 worker-h) | R2-D2, R2-D20, A11 (EX1) |
| 139 | 9 ramion bez zmian | R2-D15: 12 ramion |
| 143 | przewidywanie „NKG ≈ V0 na II-Plus” do prerejestracji | R2-D3 |
| 147 | każda odpowiedź bez weryfikacji sprawdzana na tablicy / surogacie poza budżetem i cache | R2-D11 |
| 149 | test G1-V1 (jedyna hipoteza potwierdzająca) | R2-D1, A1 |
| 149 | 90 % warstwowy bootstrap percentylowy (4 000 powtórzeń) | TOST |
| 149 | **Otwarte (osobna decyzja):** plan warunkowy przy (b-1) przed G6 (D19 (i) z miarą @100 / @200 / @350, horyzont 350, selekcja na KG) i pilotaż s na konfiguracjach G1-V5 (≈ 1,1 worker-h) | Plan (b-1), EX4 |
| 97 | kiedy — **po G6** (zgodnie z planem: „żadnego liczenia przed G6”) | R2-D4, A5 |
| 167 | **[otwarte]** selekcja q\* przed G6 (q\* w hashu) czy po G6 (w hashu tylko reguła) | R2-D4: między G6a i G6b |
| 122 | kanonizacja w adapterze (przy Adamie momentum = stała wartość kanoniczna; **wymaganie wobec N-2**); w eLyMPuS ruch po momentum przy Adamie pomijany bez ewaluacji (jak wartość niepoprawna, G1-O3; precedens: kanoniczne FIHC, decyzja #33); | R2-D14 |
| 144 | ; jeśli pilotaż N-4 pokaże duży odsetek duplikatów → (a) jedna zmienna „optymalizator × momentum” (wtedy G1-O14 do ponownego otwarcia); (b′) tylko po zmianie Z-7 dla N-5 | SP3, R2-D14 |
| 61 | pomiar na JAHS odbywa się w G3 | R2-P7, A4: po G6a |
| 98 | tanio, CPU, w G3 | R2-P7: tanio, CPU, przed G6a |
| 99 | pomiar w G3, przed zamrożeniem | R2-P7, R2-D18: przed G6a |
| 136 | (iv) q per cel | R2-P14: (iv) jedno q\* na fold, stosowane osobno do rankingu f1 i f2 |
| 121 | **liczone od 28 zmierzonych par** | R2-P20: liczone od P⁺ wśród 28 zmierzonych par |
| 166 | krzywa P4 dla KG i NKG-zamkniętego (G1-V9) | R2-P21: na II-Plus tylko dla KG |
| 161 | przed G6 | R2-P22: między G6a a G6b |

## 4. Zmiany w planie

| `plan` | Fragment | Nowy tekst |
|---|---|---|
| 35 | D7-2 / G1-V18 pomiar bazy JAHS, powtórka L5; pilotaż s — jeśli zapadnie decyzja, G1-V19 | ~~D7-2 / G1-V18 pomiar bazy JAHS~~ → A4: po G6a, ~~powtórka L5~~ → G1-L5R: po G7, eksploracyjnie; ~~pilotaż s — jeśli zapadnie decyzja, G1-V19~~ → EX4, tylko przy b_class = b-1; cele NB201 (A8-I), EX2, EX3, EX5, A5, zgodność f2 (R2-D18) i N-4 (SP1) |
| 35 | Treningi GPU (G1-15) — po G6 (G1-O4). | Treningi GPU (G1-15) — ~~po G6~~ → po G6a, z wyjątkiem A5 (G1-O4, R2-D4). |
| 45 | Przed zamrożeniem: przegląd karta ↔ kod ↔ prerejestracja | | Przed zamrożeniem: przegląd karta ↔ kod ↔ prerejestracja. **G6 = G6a i G6b wg R2-D4 (2026-11-23)** | |
| 46 | 9 ramion × 10 przestrzeni × 60 seedów | ~~9 ramion × 10 przestrzeni × 60 seedów~~ → 12 ramion (R2-D15), 6 720 runów głównych |
| 46 | tor G ≈ ramiona 6,7 + selekcja q\* przy b = 100 0,8 + krzywe P4 przy b = 100 0,8 ≈ **8 worker-h** (≈ 1,5 h zegara przy 6 workerach, bez awarii) | ~~tor G ≈ ramiona 6,7 + selekcja q\* przy b = 100 0,8 + krzywe P4 przy b = 100 0,8 ≈ **8 worker-h** (≈ 1,5 h zegara przy 6 workerach, bez awarii)~~ → tor G ≈ 14,0–16,7 worker-h, przy (b-1) ≈ 17,4–20,9 worker-h |
| 46 | Dokładny koszt — przed startem | G6 | | Dokładny koszt — przed startem. G7 po G6b; EX6 jako pilotaż kosztu przed G6b | ~~G6~~ → G6b | |
| 112 | momentum przy Adamie kanonizowane do stałej wartości (G1-O14) | ~~momentum przy Adamie kanonizowane do stałej wartości (G1-O14)~~ → momentum jako zwykła zmienna genotypu; przy Adamie adapter podaje surogatowi stan „inactive” wg kodu benchmarku, a ruch kosztuje ewaluację (G1-V14 (c), R2-D14) |
| 113 | asercje: determinizm, zakresy celów | asercje: determinizm, zakresy celów; test równości obu celów dla trzech wartości momentum przy Adamie, wynik tylko pass/fail (R2-D14) |
| 114 | żeby podać prognozę siatki przed prerejestracją | ~~żeby podać prognozę siatki przed prerejestracją~~ → SP1: przed G6a jako jawny wyjątek, seedy 31–33; sprawdza, czy ustalona siatka N-5 mieści się w limicie czasu z manifestu; raport 6 pól; przekroczenie = stop do decyzji autora |
| 115 | dokładny z N-4 | ~~dokładny z N-4~~ → wykonalność sprawdzona w N-4; kanoniczne P3 z N-5 na II-Plus po G6a i przed G6b (R2-D6) |
| 143 | 2. G3–G6 + N-4 → zamrożenie | 2. G3–G6 + N-4 (przed G6a) → zamrożenie |
| 144 | 3. G7 + N-5 + Q-3 | 3. Część N-5 z celami II-Plus (przed G6b), potem G7 + N-5 + Q-3 |

## 5. Zmiany w `CLAUDE.md`

Wstawka po linii 127:

```text
  Cele kanoniczne na źródłach NB201: seedy 182–211. Drugi jawny wyjątek: baseline'y N-5 i Q-3 na NHB-II-Plus to nowe runy na
  seedach 62–91, w nowym run roocie (adapter = nowy kod); nie są rekordami v005 i nie były wcześniej oglądane.
- **Przed G6b:** ramiona G na prawdziwych instancjach tylko z zamkniętej listy EX1–EX6 (`notes/plans/v006/g1/v006-g1-decisions.md`, A11).
- **Test główny:** studentyzowana permutacja (B). Nie pisać, że kontroluje FWER na poziomie 0,05 we wszystkich układach (A1).
```

## 6. Automatyczna kontrola

**45 wpisów, 35 faktów liczbowych, 82 różnych ID, 74 różnych liczb, 8 cytatów, 22 nieaktualnych wartości nieobecnych, 20 fragmentów rejestru i 12 fragmentów planu znalezionych dosłownie. 0 błędów.** Kontrola sprawdza zgodność wartości z plikami, a nie poprawność merytoryczną.
