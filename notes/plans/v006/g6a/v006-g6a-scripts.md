# v006 — spis skryptów do G6a, G6b i G7 (propozycja autora kart, 2026-11-30)

Zapis na polecenie autora „zapisz” (2026-11-30). Interfejsy i własności W: osobne paragrafy przed rundami testów. „Istnieje” = funkcje
w `p3net.v006`; „nowe” = nie znalazłem funkcji (sprawdzone grep na `def` w `graph`, `stats`, `analysis`, `pairs`, `measure_base`).

| # | Skrypt | Wejście → wyjście | Istnieje | Potrzebny przed |
|---|---|---|---|---|
| S1 | baza FCNet | tablice A / B → D, N, c per fold i główna | `measure_source`, `calibration_plan` | po G6a (A4), przed EX1 |
| S2 | baza JAHS | surogat → D (64 konteksty, seed 6061) | `measure_source` | jw. |
| S3 | treningi GPU (A5, G1-15) | konteksty NHB → czasy i wyniki per trening | nowe (torch, RunPod) | ~~A5 (przed G6a)~~ → kod przed G6a, uruchomienie w G6.5 (R13-K) |
| S4 | baza NHB z treningów | wyniki S3 → D, N, bootstrap grafu po kontekstach | `n_contexts_nhb` | po S3 |
| S5 | składanie baz i foldów | D źródeł → pliki (T, S) i główne | `combine_sources`, `save_base_strengths` | EX1, EX2 |
| S6 | wybór q\* i q_r\* | runy EX1 → q\*, q_r\*, awarie | `select_q`, `transfer_q`, `closed_report` | po EX1, przed G6b |
| S7 | raport EX2 (strefy A10) | runy EX2 → strefa per kontrast | pola raportu (`closed_report`); θ, SE\*, strefy: nowe | G6a |
| S8 | EX3: Y | V0 z EX2 → Y | `y_pilot`; sterownik nowy | G6a |
| S9 | EX4: moc | runy EX4 → klasa mocy | `power_class`; e_i, D_i, s: nowe | G6a |
| S10 | zgodność f2 (R2-D18) | D f2 obu źródeł → zgodność | `leave_one_source_out` | G6a |
| S11 | cele z rekordów v005 (S16) | rekordy `c674c91e` → cele | `targets_from_v005`; sterownik nowy | G6a |
| S12 | EX5: pass / fail skryptów analiz | runy EX5 → `status`, `missing` | nowe | G6a (hash) |
| S13 | analizy główne (H1′, H2′, TOST, HV / IGD+ z P3, PAR) | runy G7 → werdykty, tabele | `test_b`, `tost`, `h2_report`, `interpretation_sentence` | G6a (hash) |
| S14 | hash G6a i G6b | pliki → manifest | nowe | G6a |
| S15 | N-4, EX6, R3-Q3: koszt i awarie | runy → raport | `closed_report`, `check_n4_start` | N-4, G6b |
| S16 | D-G15, D-G16, kappa | grafy, kodowanie → raport | `filter_validation`, `leave_one_source_out`, `cohen_kappa` | G6b |
| S17 | S23 (A+): komórki równoważne II-Plus | surogat po G7 → miara | nowe (algorytm Hirose 2021 s. 5–6, kontrola 1 011 klas) | po G7 |

**Proponowane rundy** (ok. 1 dnia każda [SZACUNEK]): R13 = R10 + Q-3 · R14 = S5, S7–S11 · R15 = S12–S15 · R16 = S3, S4 · R17 = S1, S2, S6, S16. S17: skrypt
i test przed G7. Krytyczne dla punktu kontrolnego 7.12 (propozycja): R13 i R14; R16 równolegle, bo A5 czeka na S3. S7 ma algorytm w rejestrze
(A10), ale jest najtrudniejszy.

**Uzupełnienie 2026-12-01 (R13-K, etap G6.5):** S1, S2, S3, S4, S5 (bazy główne i foldy poza EX2 / EX4) i S6 mają kod i testy gotowe i objęte hashem G6a; uruchamiane w G6.5.

**Uzupełnienie 2026-12-01 (R13-O):** R15 + sztuczna baza i przebieg EX6′ (przed G6a), test W-D52, smoke adaptera (I-D66); R17 + pomiar czasu bazy FCNet na sztucznej tablicy.
