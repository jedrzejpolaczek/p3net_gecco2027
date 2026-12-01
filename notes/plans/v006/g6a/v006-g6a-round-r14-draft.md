# §13.25 (R14) — SZKIC: składanie baz i foldów (S5), raporty EX2–EX4 (S7–S9), zgodność f2 (S10), cele v005 (S11)

Szkic 2026-11-30 (na polecenie autora); niezatwierdzony, nie w `v006-interfaces.md`. Pytania na końcu. Nowe ID tylko robocze (I-D45…).

## S7. Raport EX2: strefy A10 (najtrudniejszy)

Źródło: rejestr A10 (estymand, przedział, strefy, raport), aneks 3 §3 (`g1/v006-g1-validation-fixes-4-addendum-3.md`, algorytm 1–9 i tabela 12 przypadków
brzegowych), aneks 2 §6 (miara dyskretna, midrangi), A11a / R5-A (EX2: seedy 31–45, n_S = 15).

- **I-D45 — `p3net.v006.pilot_stats.a10_interval(pairs_by_source, *, boot_indices, alpha=0.05) -> dict`** (lib, I1): wejście = dla kontrastu i q dwa źródła,
  w każdym lista par (a_i, b_i) miary (suma całkowita D-G12, horyzont EX2: b = 100); wyjście: `status` ∈ {`ok`, `boundary`, `undetermined`}, θ̂, L, U,
  `valid_share`, `n_clipped`. Algorytm dokładnie aneks 3 §3 kroki 1–9: Spearman z midrangami (dokładnie ±1 rozpoznawane z rang); średnia z dwóch źródeł, żadne nie
  pomijane; B = 4 000 replikacji, `boot_indices` = jawna macierz indeksów par w obrębie źródła z `default_rng([20261122, 730, id])` (id kontrastu × q; patrz pytanie 1);
  odrzucenie replikacji, gdy ρ̂\* nie istnieje w którymkolwiek źródle; < 95 % ważnych → `undetermined`; obcięcie |θ̂\*| ≥ 1 − 10⁻⁶ jawne; SE\* = 0 → `undetermined`;
  L, U = tanh(atanh(θ̂) ∓ 1,645·SE\*).
- **I-D46 — `a10_zone(interval) -> str` i `worst_zone(zones) -> str`:** strefa z L, U (A10: W, P, N, A; `undetermined` → „undetermined”); kolejność najgorszej strefy
  A < undetermined < N < P < W. Próg MDE w strefach (MDE (B) ≤ 0,080 / ≤ 0,102) jest własnością tabeli mocy, nie wielkością liczoną z EX2 (patrz pytanie 2).
- **I-D47 — `ex2_report(...)`** (skrypt `analysis_v006/ex2_report.py`, I2): czyta wyłącznie rekordy EX2 przez strażnik (`stages.check_manifest`, seedy 31–45, b = 100, 2 źródła);
  kontrasty `KG-V0` i `KG-KG-random` (A10 po b-1, `A10_CONTRASTS`); miara: suma trzech budżetów do celu @50 / @75 / @100 z celów NB201 (horyzont 100, brak = 101);
  B̄\* = min po q z B̄(q) dla KG–V0 (bez etykiety q). Raport przez `closed_report("EX2", …)` (pola: item, zones, B_bar_star, runs, failures); pełny log zapisany do pliku objętego
  hashem i zamkniętego do G6b (nie czytany przez ten skrypt po zapisie).
- **W:** W-D38: 12 przypadków brzegowych z aneksu 3 §3 (status i strefa) oraz równość θ̂, L, U z `r6_calc.py` na danych bez przypadków brzegowych (te same indeksy, 0 różnic);
  W-D39: kolejność stref i „najgorsza po q”; raport ma dokładnie 5 pól, bez identyfikatora q i źródła; zamiana etykiet q nie zmienia raportu; W-D40: odmowa rekordów spoza
  EX2 i zapisu poza katalogiem; log zapisany raz, atomowo, z sumą SHA-256.

## S8. EX3: Y (I2, skrypt `analysis_v006/ex3_report.py`)

- **I-D48:** wejście = runy V0 EX2 (te same pliki, R5-A), miara (m₁, m₂, m₃) = budżet do celu @50 / @75 / @100 (101 = brak) na obu źródłach; `stats.y_pilot(...)`;
  wyjście: Y_model dla modeli A i B (liczba albo `null`), w raporcie tylko te pola. Bez nowych runów. **W-D41:** tylko runy V0 EX2; inne seedy / ramiona / b → odmowa; wynik zgodny z `y_pilot` na atrapie.

## S9. EX4: moc (lib + skrypt `analysis_v006/ex4_report.py`)

- **I-D49 — `pilot_stats.ex4_row(v0_runs, kg_runs) -> dict`** (I1): dla (S, q) M^V0_i, M^KG_i = miara główna (suma D-G12, brak = 351), e_i = koniec 2. wywołania FIHC w V0
  (z `mechanism_log`, zdarzenia `fihc_end`; które zdarzenie = „2. wywołanie” — pytanie 3), D_i = max(M^V0_i − e_i, 0), s = Σ(M^V0_i − M^KG_i) / ΣD_i (None, gdy ΣD_i = 0),
  V = wariancja z A1 kroków 1–2 na n = 15 par.
- **I-D50:** `ex4_report(...)` → T_q, V, s per źródło i q → `power_class(by_q, n_pilot=15)`; `closed_report("EX4", …)` (4 pola: item, runs, failures, power_class); s i s^los tylko do logu
  zamkniętego do G6b. **W-D42:** na atrapach s i V ręcznie; `power_class` „power_low” przy SE_d = 0, braku ΣD_i albo `s = None`; raport ma 4 pola; odmowa poza EX4.

## S10. Zgodność f2 (R2-D18)

- **I-D51 — `pilot_stats.f2_agreement(d_by_source, *, q_grid) -> dict`** (I1): D f2 z `measure__NB201__*.json` obu źródeł; per q z `SELECTION_GRID`: Jaccard i Kuncheva (gdy zbiory równej
  wielkości) krawędzi top-q, liczba wspólnych krawędzi i rozmiary; opisowo, bez progu i bez stopu (R2-D18). **Nie czyta żadnej instancji docelowej** (strażnik: tylko pliki pomiaru cifar100 i ImageNet16-120). **W-D43.**

## S11. Cele z rekordów v005 (S16)

- **I-D52 — sterownik `scripts/v006_targets_v005.py`** (I2): `targets_from_v005` na 9 przestrzeniach (budżety 50, 75, 100, 200, 350; seedy 62–91; kod rekordów `c674c91e`, odczyt
  zamkniętą listą P11), wynik `results/v006/targets/targets__v005.json` z `sha256`, listą plików rekordów i ich sumami; odmowa `-dirty` i brakujących seedów. **W-D44:** wynik na atrapie
  rekordów; brak zapisów poza katalogiem wyjścia; cele nie trafiają do `stdout`.

## S5. Składanie baz i foldów (po G6a dla JAHS / FCNet / NHB; NB201 wcześniej)

- **I-D53 — `p3net.v006.base_build.build_target_files(...)`** (I1, potem sterownik I2): wejście = pliki pomiarów źródeł; `combine_sources` (średnia D, D-G6); zapis głównej bazy celu
  (`save_base_strengths`, `q_star = q_r_star = None` do EX1) i plików foldów (T, S) bez T i S (`fold=(T, S)`, I-D8); lista źródło → cel dokładnie D-G10 / rejestr „Źródło → cel”;
  NHB i II-Plus z wycinka G1-15; II-Plus z krawędzią z definicji poza P⁺ (R3-N6). **W-D45:** żadna wartość z instancji docelowej (ani `EXCLUDED_EVERYWHERE`) w pliku; 22 wpisy `calibration_plan()` pokryte; hash pliku zgadza się z zawartością; ponowne uruchomienie po zamrożeniu (G6b) → odmowa.

## Kolejność i koszt (do zatwierdzenia)

1. S5 (NB201 część), S10, S8, S9 → najprostsze. 2. S7 (największe ryzyko; testy z tabelą 12 przypadków). 3. S11. Koszt rundy ok. 1–2 dni [SZACUNEK].

## Pytania do autora (przed zapisem do interfejsów)

1. **`id` w strumieniu bootstrapu A10:** (a) jawna lista `["KG-V0", "KG-KG-random"]` × q (10, 30) → id 0–3, w kodzie; (b) skrót z nazwy kontrastu. **Rekomenduję (a)**: liczby
   odtwarzalne i czytelne; A10 podaje tylko `[20261122, 730, id]`, bez definicji id.
2. **Warunek MDE w strefie W / P / N** (MDE (B) ≤ 0,080 / ≤ 0,102): (a) stała z tabeli A1 / G2-D13, sprawdzana raz w skrypcie (dla ρ z EX2 nieliczona); (b) pominąć w kodzie i zostawić w
   tekście. **Rekomenduję (a), ale najpierw sprawdzę, czy MDE zależy od ρ z pomiaru** (A10: strefa łączy θ i tabelę mocy przy danym ρ), bo S15 zmieniło tabelę MDE (nowe wartości dla K = 10).
3. **EX4, e_i:** „koniec 2. wywołania FIHC w V0”: które zdarzenie logu to 2. wywołanie (pierwsze FIHC startowe liczone czy nie)? NIESPRAWDZONE w kodzie V0; wymaga odczytu
   `elympus.py` i testu na atrapie. Bez tego s nie jest jednoznaczne.
4. **S7, miara EX2 i cele:** @50 / @75 / @100 z celów NB201 (A8-I) z `targets__NB201_sources.json` (już policzone, b = 350, prefiksy); brak celu = 101. Potwierdź horyzont 100 (A10 „b = 100”).

## Decyzje autora (2026-12-01, AskUserQuestion) i ustalenia z rejestru

- **Pyt. 1 (id strumienia A10):** jawna lista: 0 = KG-V0 / q 10, 1 = KG-V0 / q 30, 2 = KG-KG-random / q 10, 3 = KG-KG-random / q 30; zapisana w stałej i w teście.
- **Pyt. 2 (MDE w strefach):** rozstrzygnięte tekstem rejestru (aneks 2 §6.3, Y6.2): „raport podaje dla strefy stały zakres MDE i wartość zachowawczą, a nie MDE przy zmierzonym L”; strefa wynika
  tylko z L, U. Kod nie liczy MDE; wartości zachowawcze (≤ 0,080 / ≤ 0,102) to stały tekst prerejestracji (dla K = 9; S15 podaje osobno K = 10). Nie wymaga decyzji.
- **Pyt. 3 (EX4, e_i):** e_i = liczba zdarzeń `evaluation` w `mechanism_log` przed pierwszym zdarzeniem po `oneoverx_call(call_no = 2)`, które jest `evaluation` ze źródłem `mixing` albo `init`, albo
  `oneoverx_call(call_no = 3)`; brak takiego zdarzenia → e_i = 350. Powód: mixing po FIHC 2 ma to samo `call_no` (`elympus.py:312-318`), wynik FIHC może być z pamięci (brak zdarzenia). Do I-D49.
- **Pyt. 4 (horyzont EX2):** rozstrzygnięte tekstem: A10 mówi o mierze G1-V2 (cele @50 / @75 / @100, brak = 101, horyzont 100) i b = 100 (aneks 2 §6.1). Nie wymaga decyzji.
- **q na NB201 (selekcja EX1):** identyczny graf (ten sam hash grafu) wykonujemy **raz** na run; pozostałe q dostają kopię rekordu z polem `copied_from_q` i tym samym hashem grafu. Dotyczy
  każdego foldu i ramienia (KG i KG-losowy), nie tylko NB201; liczba wykonanych runów ≤ 7 200, raport podaje osobno wykonane i skopiowane. Reguła remisu bez zmian (mniejsze q).
  **Skutek:** plan `v006-selection.yaml` i strażnik liczby runów (A11a EX1 7 200) wymagają zmiany; w rundzie R17 (S6). Ujawnić w prerejestracji (§8).
