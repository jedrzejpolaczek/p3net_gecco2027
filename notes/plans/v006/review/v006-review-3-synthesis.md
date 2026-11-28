# v006 — synteza recenzji 3 (A, B, C) — 2026-11-28

Źródła: `v006-review-3A.md` (literatura), `-3B.md` (zależności), `-3C.md` (wyciek, foldy, kolejność). Synteza: Claude
(autor kart). **Weryfikacja:** [SPR-C] = sprawdzone przeze mnie w pliku / kodzie; [R] = tylko według recenzenta.
**Partia** = kolejność decyzji autora: 1 — błędy w etapach zamkniętych; 2 — przed pierwszym jobem G6a; 3 — przed G6b;
4 — opis / ujawnienia (prerejestracja, G9). Stan „[otwarte]” = brak decyzji autora.

## Partia 1 — błędy w etapach zamkniętych (G2–G5)

| # | Znalezisko | Rec. | Weryfikacja | Etap błędu | Propozycja | Stan |
|---|---|---|---|---|---|---|
| S1 | KG-losowy = KG przy q_r\* = q\*; źródło mówi o „dwóch ramionach **losowych**”, rejestr skrócił, karta W-G12 (moja) przyjęła skrót; kod `arms.py:137`, test `test_arms.py:238`, claim C-V17 | B R3B-01 (K) | [SPR-C] fixes-4 alg. (a), `g1:569`, `karta:150`, `arms.py:137`, `test_arms.py:238-246` | G2 karta → G3 test → G4 kod → G5 claim | Nowy wpis zastępujący R2-D20 w tej części: KG-losowy **zawsze** losuje k(q_r\*) krawędzi; „liczone raz” bez przedmiotu po b-1. Poprawki: W-G12, interfejs, test (T1), kod (I1), C-V17 ❌ do poprawki | **[A] 2026-11-28:** tak — wpis R2-D20a, W-G12, interfejs §12.6, C-V17 ❌; → T1 test, I1 kod |
| S2 | oracle KG czyta plik bazy KG → oracle = KG bez błędu | B R3B-05, C C-02 | [SPR-C] `v006.yaml` ma ramię, adapter bez obsługi oracle | G4 | Strażnik teraz: ramię oracle bez pliku z `p3net.v006.oracle` → `ValueError` (test T3, kod I2) | **[A] 2026-11-28:** strażnik teraz — I-H8 (§12.6); → T3 test, I2 kod |
| S3 | plik sił wybierany po instancji runu, nie po foldzie: run selekcji na S przyjmie bazę główną S zawierającą T (JAHS, FCNet: 18 / 20 konfiguracji EX1) | C C-01 | [R] (skrypt recenzenta); zgodne z moją wcześniejszą notatką „na później” (`g4` Runda 10) | G4 | Plik per fold (T, S), `fold_target` w manifeście, loader odmawia, gdy `fold_target ∈ sources` lub brak foldu w runie selekcji — w rundzie G4d (partia 2) | **[A] 2026-11-28:** przyjęte — runda G4d (przed EX1) |
| S4 | tabela A11 (EX1–EX6) nieprzepisana po b-1 (EX1: NKG, b = 100) | B R3B-04, C C-04 | [SPR-C] `g1:356` | G1 (po b-1) | Nowy wpis zastępujący tabelę A11 (ramiona, b, seedy, liczby runów) — projekt napiszę do zatwierdzenia | **[A] 2026-11-28:** zatwierdzone — wpis A11a w rejestrze G1 (tabela A11 przekreślona, R2-D4 pkt 7 przekreślony) |
| S5 | karta N-1: „jedyne ujawnione spojrzenie” (D-N8a) — nieprawda; spojrzeń na II-Plus ≥ 6 (m.in. mój odczyt `output_range`, schematu i liczności NaN) | A F6, C C-10 | [SPR-C] | G4 (moje zdanie) | Poprawić zdanie; jedna lista „spojrzenia na II-Plus przed G6b” | **[A] 2026-11-28:** przyjęte — karta N-1: przekreślone „jedyne”, lista spojrzeń |
| S6 | karta N-1 §5: „nie korzystamy z interpolacji surogatu” — sprzeczne z artykułem (dane ≈ 1,4 % ustawień HP na architekturę) | A F4 | [SPR-C] zdanie `nashpobench2plus.md:118`; rachunek recenzenta [R] | G2 | Poprawić zdanie (propozycja recenzenta P7) + Limitations | **[A] 2026-11-28:** przyjęte — karta N-1 §5 poprawiona |

~~Zaległość porządkowa~~ → przekreślone 2026-11-28 (S26). Zaległość porządkowa (znaleziona przy syntezie): karta grafu `:126` ma „[otwarte, A9]”, a §13 tej samej karty (`:176-178`) zapisuje rozstrzygnięcie 2026-11-24 („zakaz z A9 … przyjęte”) — wpis do przekreślenia.

## Partia 2 — przed pierwszym jobem G6a

| # | Znalezisko | Rec. | Weryfikacja | Propozycja | Stan |
|---|---|---|---|---|---|
| S7 | estymator σ nie jest zdefiniowany; kalibracja c liczy szum na `kb` przypadkach, a D na C(kb, 2) — próg 5 % nie przenosi się na D | A F1 (P1, P2) | [SPR-C] `graph.py:126, 153` | Decyzja: estymator σ (jedna stała na źródło i cel?) i kalibracja na tej samej strukturze przypadków co D; ew. tani syntetyk | **[A] 2026-11-28:** jedna σ na (źródło, cel) + szum na strukturze D; syntetyk przed NB201 — karta D-G4c |
| S8 | NB201 ma dwa c; które filtruje D którego źródła; które dostaje NHB / II-Plus (`c_from`) | C C-09 (P-3) | [R] | Decyzja razem z S7 | **[A] 2026-11-28:** każde źródło swoje c; NHB-II / II-Plus: c_A — karta D-G4d |
| S9 | c w foldzie (T, S) bywa liczone na szumie S (FCNet 4 / 12; NB201 z konstrukcji) — moja obserwacja bez decyzji | C C-08 (P-2) | [SPR-C] moja notatka `g4` Runda 10 | Decyzja: c ze źródeł \ {S, T} tam, gdzie się da, inaczej ujawnić | **[A] 2026-11-28:** c ze źródeł \ {S, T}, gdzie się da; NB201 ujawnić — karta D-G4e |
| S10 | wzorzec walidacji D-G15 zawiera tę samą replikę co badany graf (777; połówka A) → Jaccard zawyżony | A F2 (P3), C C-13 | [SPR-C] `karta:92`, `g2:48` | Wzorzec z repliki rozłącznej (NB201: 888; FCNet: B) albo ujawnienie | **[A] 2026-11-28:** wzorzec z repliki rozłącznej — karta D-G15a |
| S11 | D-G15 / D-G16 stoją przed G6a, a mierzą krawędzie top q\*, które powstają w EX1 | C C-05 (P-1) | [R] | Decyzja: po EX1, przed G6b (interpretacja zapisana w G6a) albo przed G6a przy q ∈ {10, 30} | **[A] 2026-11-28:** po EX1, przed G6b — karta D-G15b |
| S12 | brak w kodzie: strażników etapów (A4, manifest i strażnik A11), zamknięcia logów EX2 / EX4, raportów SP2 / N-4 / A5, skryptów pomiaru D / N, list kontekstów, celów; brak kodu testu (B), TOST, Y, mocy EX4, miary h = 100 | B R3B-03, C C-03 | [R] | Runda **G4d**: interfejsy §13 → testy niezależne → implementacja, przed pierwszym jobem | **[A] 2026-11-28:** jedna runda G4d (z S1, S2, S3, S7, S10, S14) |
| S13 | liczba warstw H2′ (9 czy 10); R2-D20 „Na II-Plus H2 nie obowiązuje” vs plan (b-1) z KG-losowym na II-Plus | B R3B-06 (P2) | [SPR-C] `g1:569` | Decyzja K dla H2′; nowy wpis | **[A] 2026-11-28:** K = 10 — rejestr R2-D20b |
| S14 | N-4 (przed G6a) potrzebuje zamrożonej siatki N-5, odroczonej do G6b / G7 | C C-06 | [R] | Spisać plan N-5 przed N-4 | **[A] 2026-11-28:** w rundzie G4d (plan N-5 przed N-4) |

## Partia 3 — przed G6b

| # | Znalezisko | Rec. | Propozycja | Stan |
|---|---|---|---|---|
| S15 | MDE H1′ liczone przy cenzurze 10,8 % z horyzontu 100; przy D-G12 składnik @350 ocenzurowany w ok. 47–89 % runów (model recenzenta) | B R3B-02 (P4) | Przeliczyć MDE na modelu z trzema celami (CPU, rząd godzin, na „uruchom”); MDE też w ewaluacjach | **[A] 2026-11-28:** rejestr R4 S15 |
| S16 | cele z rekordów v005 (9 przestrzeni, @50–@350, także dla S w EX1) poza hashem G6a / G6b i poza D-G13 | B R3B-08, C C-07 | Dopisać do G6a z hashem; poprawić P11 (2), D-G13 | **[A] 2026-11-28:** rejestr R4 S16 |
| S17 | EX2, EX3 = prefiksy EX4 (te same seedy 31–60) | C C-12 (P-5) | Decyzja: liczyć z prefiksów EX4 albo rozdzielić seedy | **[A] 2026-11-28:** rejestr R4 S17 |
| S18 | porównanie z kanonicznym P3 miarą D-G12, gdy cele = mediany tych samych runów P3 | C C-14 (P-6) | Decyzja: miara porównania z P3 | **[A] 2026-11-28:** rejestr R4 S18 |
| S19 | Q-3 na seedach 62–91 nie jest w wyjątkach „Bieżąca wersja” `CLAUDE.md` | C C-18 (P-7) | Dopisać jawny wyjątek | **[A] 2026-11-28:** rejestr R4 S19 |
| S20 | seed list kontekstów niezapisany; c (i σ) poza hashem; konwencja run rootów i ochrona `results/v006/base/` | C C-15, C-16, C-17 | Dopisać do G6a / G6b | **[A] 2026-11-28:** rejestr R4 S20 |
| S21 | FWER testu (B) sprawdzony tylko przy wspólnym σ w warstwach | B R3B-10 | Syntetyk z różnym σ albo Limitations | **[A] 2026-11-28:** rejestr R4 S21 |

## Partia 4 — opis, ujawnienia (prerejestracja, G9)

| # | Znalezisko | Rec. | Propozycja | Stan |
|---|---|---|---|---|
| S22 | f2 na NB201 (energia HW-NAS-Bench) to funkcja architektury, prawie wspólna dla zbiorów → transfer f2 bliski oracle; nieujawnione | A F3 (P6) | Ujawnić w prerejestracji i tekście; ew. H1′ osobno dla f1 i f2 eksploracyjnie | **[A]** opcja C — R4 S22 (ramiona KG-f1, KG-f2 na NB201; G4d) |
| S23 | komórki równoważne II-Plus: czy surogat daje im równe wartości (NIESPRAWDZONE) | A F5 (P4) | Decyzja: sprawdzić (wymaga odczytu `cellcode_*` z danych = spojrzenie) czy pytać autorów benchmarku | **[A]** odczyt `cellcode_*` na „uruchom” — R4 S23 |
| S24 | źródła przeciwne: Pushak, Hoos 2022 („benign”, m.in. FCNet); Thierens, Bosman 2012 (linkage zadany bywa gorszy) | A §3a (P8) | Related Work / Limitations; lista przed przeszukaniem Scholar/DBLP | **[A]** Related Work / Limitations — R4 S24 |
| S25 | G1-13: cytaty o wartościach optymalnych, nie o strukturze zależności (także Hirose §4.3, HGK) | A F7 | Uzupełnić zastrzeżenie G1-13 | **[A]** zastrzeżenie w G1-13 — R4 S25 |
| S26 | opisy do poprawy: „Tw. 1” = wniosek z twierdzenia (F8); reguła „VIG pusty” z kodu, nie z publikacji (F9); JAHS „bez szumu” → „szumu nie da się zmierzyć” (F10); NATS-Bench PDF brak (F11); D-Q6 odstępstwo także od Dushatskiy (F12); „analiza wrażliwości Kitchenham” = adaptacja nazwy (F13); numery linii `api.py` (F14); „poza rodziną Holma” (F15); §9 „ta sama gęstość” (R3B-07); EX4 jako ekstrapolacja z NB201 (R3B-09); P11 bez literatury NHB / FCNet z G1-13 i F-6 (C-11) | A, B, C | Poprawki opisowe w kartach / prerejestracji | **[A]** wprowadzone 2026-11-28 — R4 S26 |
