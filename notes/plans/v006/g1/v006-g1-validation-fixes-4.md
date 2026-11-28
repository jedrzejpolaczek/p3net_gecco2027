# v006 G1: propozycje naprawy po kontroli (wersja 4, 2026-11-23)

Plik jest kompletny: zawiera całą treść `v006-g1-validation-fixes-3.md` po poprawkach, więc `-3` nie trzeba czytać. **Wszystkie R2-Dn, R2-Pn i A1–A9 są [otwarte]: nic tu nie jest przyjęte, dopóki autor nie zdecyduje.** Rejestr, plan, kod oraz pliki `-0`, `-1`, `-2`, `-3` i `-3-check` pozostały bez zmian.

Wejście: `v006-g1-review-1.md` (**r1**, #1–#25, N1–N5), `v006-g1-review-2.md` (**r2**, R1–R23, N1–N8), `v006-g1-validation-fixes-3.md` (**f3**), `v006-g1-validation-fixes-3-check.md` (**kontrola**, punkty 1–12, S1–S10), `v006-g1-paired-test-comparison.md` (**porównanie**). Numeracja R2-Dn / R2-Pn pochodzi z `v006-g1-validation-fixes-1.md` (**fixes-1**); przejęcia z `v006-g1-validation-fixes-2.md` (**fixes-2**) opisuje §2.3. Poprzednia runda: `v006-g1-validation-fixes-0.md` (**fixes-0**, D1–D19, P1–P14).

Skróty: `rej:N` = `notes/plans/v006/g1/v006-g1-decisions.md`, `plan:N` = `notes/plans/v006/v006-plan.md`, `f0:N` = fixes-0, `elympus.py:N` = `implementation/lib/src/p3net/v005/elympus.py`. Oznaczenia: [SPR] · NIESPRAWDZONE · [WNIOSEK] · [SZACUNEK] · [RACHUNEK] · „źródło wtórne”.

Pojęcia używane w całym pliku:
- **P⁺** = pary z D > 0 dla danego celu. **k** = liczba krawędzi grafu. **q** = procent par z P⁺ brany do grafu.
- **Sparowanie** = dwa ramiona biegną na tym samym seedzie. **ρ** = korelacja miary między ramionami na tym samym seedzie.
- **δ** = δ Cliffa; dodatnie oznacza, że oceniane ramię jest szybsze. **MDE** = najmniejszy δ wykrywany z mocą 80 %.
- **T-δ** = studentyzowany test średniego δ na parach seedów (algorytm: A1).
- **s_zam** = liczba zamian w wersjach zepsutych, bo „s” ma już dwa inne znaczenia (seedy w 417 · n · s oraz parametr pilotażu z G1-V19).

**NIESPRAWDZONE w tej wersji:**
- Wartości ρ, remisów, różnic rozrzutu i wszystkich efektów na benchmarkach. Nowe rachunki są wyłącznie syntetyczne, a kodu v006 jeszcze nie ma.
- Strona cytatu Noska w PNAS. Cytat potwierdziłem w manuskrypcie (s. 9 PDF-u, nadrukowane 8).
- Koszt NHB-II-Plus, oracle na II-Plus i czas treningu na RTX 4090.
- Przyczyna zerowych czasów 32 z 90 runów JAHS przy b = 100, dlatego koszt jest przedziałem.
- Źródła statystyczne T-δ, Holma, van Elterena, Cliffa i Romano: żadne nie ma PDF-u w `notes/articles`.

## 1. Podsumowanie

**Stan po kontroli.** Poprawki bez wyboru (punkty 1, 2, 4–7, 9, 10b, 11 oraz S3, S4, S7, S8, S9, S10) są wprowadzone do treści propozycji. Zmiany w tekście fixes-0 są podane jako przed/po w §3.1. Do decyzji autora zostaje osiem spraw: **A1, A2, A3, A4, A5, A7, A8, A9** (§4A). Numer A6 z kontroli (cytaty) jest rozstrzygnięty poleceniem autora i opisany w §3.2.

**Dwie rekomendacje różnią się od materiałów wejściowych, z dowodem:**
- **A1.** Rekomenduję T-δ, a nie test permutacyjny (d). Reguła autora wybiera (d), ale przy różnym rozrzucie ramion (d) ma rozmiar do 0,125, a T-δ do 0,054. Strata mocy T-δ wobec (d) wynosi ≤ 0,027.
- **A2.** Rekomenduję weryfikację per (zmienna, cel) z odczytem świeżych wartości, a nie opcję „wspólnie dla obu celów” z kontroli. Tamta opcja wymusza RLL dla celu, którego pary zmiennej są znane jako niezależne.

**Najważniejsze ryzyko dla tezy.** Na syntetyku q = 0 jest lepsze od najlepszego q > 0 w 41/48 krajobrazów. Decyzja A9 ustala przed danymi, co artykuł twierdzi, jeśli H1 wyjdzie na korzyść NKG, a H3 na korzyść braku grafu. To nie jest przewidywanie wyniku na benchmarkach.

**Liczby po wdrożeniu rekomendacji.** 12 ramion, **6 720 runów głównych**, ≤ 7 200 runów selekcji, **≈ 13,6–14,7 worker-h** bez awarii i bez kosztu II-Plus, czyli 1,9–2,1 % z 701,6 h. Rekomendacje A1–A9 nie zmieniają kosztu CPU. A5 dodaje ≈ 0,16–0,38 GPU-h [SZACUNEK]. Rozliczenie i kolejność decyzji: §9.

## 2. Tabela weryfikacji

„Odtw.” = czy dowód testera odtworzono: **tak**, **logicznie** (inną metodą), **nie** (z podanego powodu).

### Raport r1

| # | Werdykt | Uzasadnienie z dowodem | Odtw. | Naprawa |
|---|---|---|---|---|
| 1 | POTWIERDZONE | H1 zmienia naraz wiedzę i weryfikację (`rej:149`, `elympus.py:92-93`). Syntetyk: graf losowy vs V0 δ = +0,161, prawdziwy +0,192 [RACHUNEK A] | tak | R2-D1 |
| 2 | POTWIERDZONE | Siatka zawiera q = 0, wykluczone jest tylko 100 %, remis → mniejsze q (`rej:94, 134`). q\* = 0 w 21/24 | tak | R2-D2 |
| 3 | POTWIERDZONE | G1-V13 daje NKG „nieznana”, a NKG-zamknięty czyta „nieznana” jako niezależną (`rej:80, 143, 183`), czyli G = ∅ | logicznie | R2-D3 |
| 4 | POTWIERDZONE | Hash bazy w G6 (`rej:167`), kappa przed G6 (`rej:161`), treningi po G6 (`rej:97, 159`) | tak | R2-D4 |
| 5 | POTWIERDZONE | Zysk leniwej dominacji na JAHS = 0: dowód z definicji f2 (R2-D7). **Pomiaru 0/91 704 nie powtórzyłem**, bo `m1` czyta f2 instancji docelowych | logicznie | R2-D7 |
| 6 | POTWIERDZONE | G1-V10 mówi o „wywołaniu weryfikowanym”, a w NKG-1/x weryfikacja jest per zmienna (`rej:10, 140`) | tak | R2-D7 |
| 7 | CZĘŚCIOWO | Brak sumy w planie: tak (`plan:46`). Górny koszt ≈ 63 h dotyczy q\* = 0 i b = 350. Przy horyzoncie H1 (b ≤ 100) i grafie niepustym ≈ 0,9 worker-h [RACHUNEK C] | tak | R2-D11 |
| 8 | CZĘŚCIOWO | Syntetyk: δ = +0,055, 2,5 ewaluacji, 35/36. Kierunek sprzyja H1. „Obciążenie” na benchmarkach: NIESPRAWDZONE | tak | R2-D8 |
| 9 | POTWIERDZONE | „Przewaga” bez strony testu (`rej:149`); v005 dwustronnie (`tests.py:42`). MDE odtworzone analitycznie; symulacji `m4` nie powtórzyłem (patrz R2-D5) | logicznie | R2-D9 |
| 10 | CZĘŚCIOWO | Zależność δ ↔ r od modelu cenzury wynika z konstrukcji: run bez żadnego celu ma miarę 101, którą model A skraca, a model B zostawia, więc przy cenzurze modele dają różne δ. Liczby z `m4` pochodzą z nowego odczytu rekordów docelowych, więc nie są podstawą projektu | nie (G1-T6) | R2-D5, D10 |
| 11 | POTWIERDZONE | `per_run.csv`: 9 przestrzeni, z NB201 tylko `nas_bench_201_v005` [SPR] | tak | R2-D6 |
| 12 | POTWIERDZONE | Rekordy v005 nie obejmują II-Plus; N-5 zależy od G6 (`plan:115`) | tak | R2-D6 |
| 13 | POTWIERDZONE | II-Plus zawiera tablicę NHB-II (`rej:113`), a P11 tego nie ujawnia (`rej:83`) | tak | R2-P12 |
| 14 | POTWIERDZONE | „7–8 punktów” bez wartości i zaokrągleń (`rej:94, 137`) | tak | R2-D12 |
| 15 | CZĘŚCIOWO | Sprzeczność zapisu z `plan:112`: tak. G1-O14 ma odsyłacz do G1-V14, więc rejestr wskazuje nowszą decyzję. Otwarte zostaje pomijanie ruchu przy Adamie | tak | R2-D14 |
| 16 | JUŻ ROZSTRZYGNIĘTE | G1-V6 (v) (`rej:136`) zastępuje f1 z G1-O6. Brakuje tylko przekreślenia | tak | R2-P6 |
| 17 | POTWIERDZONE | Seedy krzywej P4 niezapisane (`rej:139, 166`) | tak | R2-D13 |
| 18 | POTWIERDZONE | Tabela 2 × 4 jest tylko w fixes-0 (`rej:149`) | tak | R2-D1 |
| 19 | POTWIERDZONE | Nieaktualne liczby (`rej:80, 81, 95`) | tak | R2-P2–P4 |
| 20 | POTWIERDZONE | `rej:162` „z rozszerzeniem”, a rozszerzenie przekreślone w `rej:83` | tak | R2-P8 |
| 21 | JUŻ ROZSTRZYGNIĘTE | G1-V6 (iv) (`rej:136`). Zostaje opis w G1-O1 | tak | R2-P5 |
| 22 | POTWIERDZONE | v005 miał `TOST_SEED` (`spec.py:46`), v006 nie | tak | R2-D13 |
| 23 | POTWIERDZONE | PDF s. 4: „A perfect DSM is a matrix that allows recovering VIG G with the following rule: for some threshold θ if D(g,h) > θ then G(g,h) = 1 else G(g,h) = 0” | tak | R2-P10 |
| 24 | POTWIERDZONE | Kitchenham, PDF s. 28, §6.2.3 „Reliability of inclusion decisions” | tak | R2-P13 |
| 25 | POTWIERDZONE | V0 ma trzy zmiany względem v005 (`rej:63, 140, 142`) | tak | R2-P15 |
| N1 | POTWIERDZONE | D8 (i)(a) + D13 (ii)(b) dają G = ∅ (fixes-0:301, 379-382) | tak | R2-D3 |
| N2 | POTWIERDZONE | Selekcja na NKG-zamkniętym czyni kontrolę q = 0 kandydatem | tak | R2-D2 |
| N3 | POTWIERDZONE | „Oszczędność daje wiedza o niezależności” to teza przyczynowa, której H1 nie dowodzi (fixes-0:610) | tak | R2-D1 |
| N4 | POTWIERDZONE | Log liczy pominięcie, choć kolejny kandydat może wykonać ten sam `_compute` (`elympus.py:94, 200-206`) | tak | R2-D7 |
| N5 | POTWIERDZONE | Selekcja przy b = 100 ≈ 0,79 worker-h; 6,0 dotyczyło b = 350 | tak | §6 |

### Raport r2

| # | Werdykt | Uzasadnienie z dowodem | Odtw. | Naprawa |
|---|---|---|---|---|
| R1 | POTWIERDZONE | Jak #1. Odtworzone: +0,192 / +0,161 / +0,518 / prawdziwy vs losowy +0,038 | tak | R2-D1 |
| R2 | CZĘŚCIOWO | q\* = 0 i 0 krawędzi w 1 080/1 080: tak. **Dowód „cykl niemożliwy” obowiązuje dla `_find` z v005.** Przy G1-O3 odpowiedź może pochodzić z różnych wpisów, więc dowód nie przechodzi; empirycznie 0 cykli w 62 800 wywołaniach [RACHUNEK B]. Korekta (V1, fixes-2): „czysto epistatyczne” miały 38,6 % wariancji w efektach głównych; po centrowaniu q\* = 0 w 12/12 | tak | R2-D2 |
| R3 | POTWIERDZONE | Jak #11, #12 | tak | R2-D6 |
| R4 | POTWIERDZONE | Jak #3 | logicznie | R2-D3 |
| R5 | POTWIERDZONE | Jak #4 | tak | R2-D4 |
| R6 | POTWIERDZONE | Jak #18 | tak | R2-D1 |
| R7 | POTWIERDZONE | Jak #9; MDE 0,083 / 0,094 odtworzone | tak | R2-D9 |
| R8 | CZĘŚCIOWO | Jak #8. Opis V0 niepełny: tak (`rej:140`). Wielkość na benchmarkach: NIESPRAWDZONE | tak | R2-D8, P15 |
| R9 | POTWIERDZONE | Jak #6 | tak | R2-D7 |
| R10 | CZĘŚCIOWO | Flaga `vig_empty` działa (`elympus.py:160, 175-176`), ale różnicuje KG i V0 dopiero od 3. wywołania FIHC. Przy horyzoncie 100 to ≤ 1,7 % ewaluacji (fixes-0, D19) | tak | R2-D15 |
| R11 | CZĘŚCIOWO | Jak #7. 0,0305 s/ewaluację odtworzone. Zakres 9,8–59,9 h dotyczy b = 350 | tak | R2-D11 |
| R12 | POTWIERDZONE | L5 → G1-13 → G1-O11 → O13; P11 wymienia tylko część (`rej:47, 83, 109, 121`) | tak | R2-P12 |
| R13 | POTWIERDZONE | Moc 0,37 przy efekcie w 3 z 10 warstw; odtworzone | tak | R2-D16 |
| R14 | CZĘŚCIOWO | P(equivalent) odtworzone. m = 0,147 jest już główne (`rej:149`), więc zostaje miejsce raportowania m = 0,33 i Y | tak | R2-D10 |
| R15 | JUŻ ROZSTRZYGNIĘTE | D6 (iv): osobno dla f1 i f2 (fixes-0:266). Nie przeszło do rejestru | tak | R2-P14 |
| R16 | POTWIERDZONE | Brak wartości siatki, podziału seedów, seeda TOST | tak | R2-D12, D13 |
| R17 | POTWIERDZONE | Brzegi wersji zepsutych nieokreślone (`rej:137`) | tak | R2-D12 |
| R18 | POTWIERDZONE | (a) jak #23; (b) Hauschild, PDF s. 14: „the proportion Qd of dependencies at a specific distance d or a shorter one when averaging over all available models” | tak | R2-P10, P11 |
| R19 | CZĘŚCIOWO | Bajty 2 plików różne, AST 24/24 równe [SPR]. **„Manifest nie chroni kodu” jest za mocne:** `git_fingerprint` zapisuje commit oraz hash zmian dla `implementation/lib/src` (`run_pipeline.py:122, 287-307`). Dodatkowo po `c674c91e` doszedł `configs/pipeline/v005-e1.yaml` | tak | R2-D17 |
| R20 | NIEROZSTRZYGALNE Z PLIKÓW | Porównanie z celem byłoby nowym spojrzeniem. Rozstrzyga zgodność między dwoma źródłami (minuty CPU) | nie | R2-D18 |
| R21 | POTWIERDZONE | Jak #19; etykiety „w G3” (`rej:61, 98, 99`) | tak | R2-P2–P7 |
| R22 | POTWIERDZONE | `refs.bib:1` jest, PDF-u brak (wyszukanie po nazwie), `rej:132` ma [SPR] | tak | R2-P9 |
| R23 | CZĘŚCIOWO | Zasada jest w `CLAUDE.md` §3; brakuje tylko przypadków v006 | tak | R2-D19 |
| N1–N5 | POTWIERDZONE | Jak r1 N1–N4; N5 r2 = brak reguły celu w D2 (d), fixes-0:172 | tak | R2-D1–D3, D6, D7 |
| N6 | CZĘŚCIOWO | Przy G = ∅ krawędzi nie ma (jak R2). Przy G ≠ ∅ cykl jest możliwy, bo kontekst `_find` zależy od grafu | tak | R2-P16 |
| N7 | POTWIERDZONE | Opis KG w D19 pomija wyłączenie reguły „VIG pusty” | tak | R2-D15 |
| N8 | POTWIERDZONE | Opis V0 pomija pełny porządek | tak | R2-P15 |

### 2.3 Przejęcia z fixes-2, mapowanie i spory

**Mapowanie numerów.**

| fixes-2 | Ten plik | | fixes-2 | Ten plik |
|---|---|---|---|---|
| R2-D1 | R2-D1 + D9 (strona testu) | | R2-P1 | R2-P1 |
| R2-D2 | R2-D2 | | R2-P2, P3, P4 | R2-P2, P3, P4 |
| R2-D3 | R2-D3 | | R2-P5 | R2-P8 |
| R2-D4 | R2-D4 | | R2-P6, P7 | R2-P6, P7 |
| R2-D5 | R2-D6 | | R2-P8 (dwa wiersze) | R2-P5, P14 |
| R2-D6 | R2-D7 | | R2-P9 | R2-P10 |
| R2-D7 | R2-D11 | | R2-P10 | R2-P11 |
| R2-D8 | R2-D8 | | R2-P11 | R2-P13 |
| R2-D9 | R2-D10 | | R2-P12 (rej:132) | R2-P9 |
| R2-D10 | R2-D12 + D13 | | R2-P12 (rej:83) | R2-P19 |
| R2-D11 | R2-D5 + P12 | | R2-P13 | R2-P17 |
| R2-D12 | R2-D15 | | R2-P14 | R2-P18 |
| R2-D13 | R2-D16 | | R2-P15 | R2-P15 |
| R2-D14 | R2-D17 | | R2-P16 | R2-D19 |
| R2-D15 | R2-D14 | | brak | R2-P12 (treść P11), P16 |
| brak | R2-D18, D19, D20, D21 | | | |

**Weryfikacja przejęć.**

| Punkt | Wynik | Dowód |
|---|---|---|
| 1. Algorytm i licznik leniwej dominacji | **Algorytm przejęty. Licznik przejęty z poprawką (spór)** | Reguła zachowuje historię, gdy licznik = 0: 1 080/1 080 runów. Licznik z fixes-2 liczy ten sam kontekst wielokrotnie: 35,08 vs 28,12 ewaluacji na run (360 runów, G prawdziwy, f2 bez remisów) [RACHUNEK L]. Szczegóły: R2-D7 |
| 2. s_zam | **Przejęte** | Dla \|E\|, \|nie-E\| ≤ 66 wynik mieści się w [1, min(\|E\|, \|nie-E\|)], 0 naruszeń. Round_half_up liczony w liczbach całkowitych: `(2·a·|E| + b) // (2·b)` dla f = a/b; dla f = 0,1 i 0,5 zgodny z wersją float [RACHUNEK H] |
| 3. Analiza per rodzina bez testów | **Przejęte** | Zastępuje mój van Elteren „bez jednej rodziny” (R2-D16) |
| 4. Korekta V1 | **Przejęte** | Odtworzone: 38,6 % wariancji w efektach głównych; po centrowaniu q\* = 0 w 12/12, mediana miary 60,8 (q = 0) vs 75,7–80,6 |
| 5. Ujawnienie m1, m4 + G1-V20 | **G1-V20 przejęte. Tekst ujawnienia z poprawką (spór)** | „Żadna decyzja na nich nie stoi” jest prawdziwe dla liczb, ale nie dla wpływu jakościowego: #5 (m1) skierował uwagę na leniwą dominację, a #10 (m4) wprowadził dwa modele cenzury do Y. Tekst: R2-P12 |

**Spory i różnice, których nie przejąłem.**

| Sprawa | fixes-2 | Ten plik | Powód |
|---|---|---|---|
| Licznik leniwej dominacji | każde pominięcie liczone osobno | wirtualny wpis: kontekst liczony raz | po pierwszym `_compute` kolejne zapytania w tym kontekście byłyby darmowe |
| Seedy celów na źródłach NB201 | 1–30 | decyzja A8 (rekomendacja: 182–211) | rozłączność z seedami selekcji; 62–91 to tu nowe runy, poza wyjątkiem „rekordy v005” |
| Y | runy selekcji z foldów | pilotaż na NB201, przed G6a | R2-D5; Y musi być znane przed zamrożeniem marginesu |
| Pomiar cieniowy | próbka p = 0,1 | decyzja autora: 100 pierwszych ewaluacji, wszystkie ramiona | R2-D11 |

**Różnice werdyktów (nie zmieniają napraw).** Tu / w fixes-2: #14 POTW. / CZĘŚC.; #15 CZĘŚC. / POTW.; #16 JUŻ ROZSTRZ. / CZĘŚC.;
#17 POTW. / CZĘŚC.; #21 JUŻ ROZSTRZ. / CZĘŚC.; R2 CZĘŚC. / POTW. z korektą; R14 CZĘŚC. / POTW.; R16 POTW. / CZĘŚC.

## 3. Propozycje porządkowe (R2-Pn)

Nie zmieniają żadnej decyzji. Tekst nieaktualny przekreślać, nie usuwać. Daty wpisów: data zatwierdzenia.

| ID | Miejsce | Przed | Po |
|---|---|---|---|
| P1 | `rej:125` | `v006-g1-review.md` → `v006-g1-validation-fixes.md` D1–D19 | `v006-g1-review-0.md` → `v006-g1-validation-fixes-0.md` D1–D19. **Pilne:** obecna nazwa wskazuje nieistniejący plik |
| P2 | `rej:80` | Razem 9 ramion ≈ 18–45 h serwera [SZACUNEK z planu G7: 2–5 h na ramię] | ~~…~~ → koszt: `plan:46` |
| P3 | `rej:81` | ramiona G: 10 × 4 × 30 = 1 200 runów na ramię | ~~…~~ → 10 × 60 = 600, tylko b = 350 (G1-V3, V11) |
| P4 | `rej:95` | koszt ≈ 4,5 h CPU (G1-14) | ~~…~~ → selekcja przy b = 100 ≈ 0,8 worker-h (G1-14) |
| P5 | `rej:94` | q = 100 % (= θ = 0, pełny graf) | q = 100 % (= wszystkie pary z D > 0, G1-V6 (iv)) |
| P6 | `rej:99` | f1 = średnia z seedów (2–3 seedy) | ~~…~~ → D na seedzie 777, N = 777 vs 888 (G1-V6 (v)) |
| P7 | `rej:61, 98, 99` | „w G3” (pomiary) | Przy A4 (a): bazy instancji będących celem **po G6a**, a przed G6a tylko NB201 cifar100 / ImageNet16-120 (kalibracja n, R2-D18). Przy A4 (b): „po G4, przed G6a” |
| P8 | `rej:162` | G1-T6 (z rozszerzeniem) | G1-T6 (zawężone 2026-11-22) |
| P9 | `rej:132` | Bartz-Beielstein i in. 2020, s. 22 [SPR] | Bartz-Beielstein i in. 2020, arXiv 2007.03488, s. 22 [SPR: PDF poza repozytorium]: „It penalizes unsuccessful runs with a multiple of the maximum allowed budget”; wymaga PDF-u w `notes/articles` |
| P10 | `rej:41` | krawędź przez próg — `przewozniczek2026noisedpx` §2 („if DSM(i,j) > θ then VIG(i,j) = 1”) | definicja **idealnej DSM** — s. 4 („A perfect DSM is a matrix that allows recovering VIG G with the following rule: for some threshold θ if D(g,h) > θ then G(g,h) = 1 else G(g,h) = 0”); użycie progu do budowy bazy = **nasza adaptacja** |
| P11 | `rej:100` | (precedens: „averaging over all available models”, `hauschild2012previous` §4) | (analogia: Hauschild i in. uśredniają statystykę Q_d po modelach, PDF s. 14; uśrednianie siły pary między źródłami = **nasza adaptacja**) |
| P12 | `rej:83` (lista P11) | wpłynęły na G1-7 (L6) i G1-O11 (L5) | wpłynęły na G1-7 (L6), G1-13 i G1-O11 (L5), przez G1-O11 na G1-O13, a regułą odczytu „D ≤ N” słabiej na G1-O9. **L2 i L5 czytały tablicę NHB-II, będącą częścią danych surogatu NHB-II-Plus, więc ujawnienie dotyczy też tej instancji.** Raporty walidacyjne 2026-11-22 zawierają rachunki m1 (f2 JAHS) i m4 (rekordy `c674c91e`). Ich liczby nie wchodzą do żadnej decyzji v006. Wpływ jakościowy: m1 skierował uwagę na leniwą dominację (teza ma niezależny dowód z definicji f2), a m4 na zależność δ od modelu cenzury (dwa modele w Y, liczone na NB201 źródłowym) |
| P13 | `rej:161` | kappa | kappa (Kitchenham §6.2.3 dotyczy decyzji o włączeniu prac; użycie do kodowania „pomiar vs literatura” = **adaptacja**) |
| P14 | `rej:136` (iv) | q per cel | **jedno q\* na fold, stosowane osobno do rankingu f1 i f2** (nie: dwa q, nie: q per cel rotacji) |
| P15 | `rej:140` | V0 … „eLyMPuS + leniwa dominacja” | V0 = eLyMPuS v005 + pomijanie komórek niepoprawnych (G0-6) + pełny porządek (G1-V12) + leniwa dominacja (G1-V10). W prerejestracji: przesłanka Q7 dotyczy starego V0 |
| P16 | `rej:47` | (w NKG-zamkniętym tylko przez CheckCircuits — G1-T3 …) | (w NKG-zamkniętym tylko przez CheckCircuits; **przy G = ∅ nie powstaje żadna krawędź**: dowód dla `_find` v005, przy G1-O3 0 cykli w 62 800 wywołaniach syntetycznych) |
| P17 | `plan:3` | Stan: szkic do akceptacji autora. | Stan: G0 zamknięte 2026-11-21; G1 w toku (rejestr). |
| P18 | `plan:115` | **kod `c674c91e` bez zmian** (adapter benchmarku jako jedyny nowy kod) | kod metod v005 równy `c674c91e` co do AST (R2-D17); adapter w nowym commicie (`plan:118`) |
| P19 | `rej:83` | Hansen i in., COCO, arXiv 1605.03560, s. 7 [SPR]; Nosek i in. 2018, s. 9 [SPR] | Hansen i in., „COCO: Performance Assessment”, arXiv 1605.03560, s. 7 [SPR: PDF poza repozytorium], wymaga PDF-u i **osobnego wpisu** w `refs.bib` (§3.2); Nosek i in. 2018, manuskrypt, s. 9 PDF-u (nadruk 8) [SPR: PDF poza repozytorium], strona w PNAS NIESPRAWDZONA, wymaga PDF-u i wpisu w `refs.bib` |
| P20 | `rej:121` (G1-O13) | liczone od 28 zmierzonych par | liczone **od P⁺ wśród 28 zmierzonych par** |
| P21 | `rej:166` (krok 10) | krzywa P4 dla KG i NKG-zamkniętego (G1-V9) | krzywa P4 dla KG i NKG-zamkniętego; **na II-Plus tylko dla KG** (R2-D3) |
| P22 | `rej:161` (krok 5), kolumna „kiedy” | przed G6 | między G6a a G6b (R2-D4) |

### 3.1 Zmiany w tekście fixes-0 (propozycje przed/po, punkt 6 kontroli)

Fixes-0 pozostaje bez zmian. Poniższy tekst „po” ma trafić do rejestru razem z tabelą 2 × 4 (R2-D1). Zmieniam wszystkie zdania, które przypisują oszczędność konkretnemu rodzajowi wiedzy, bo żaden test nie izoluje wyłączenia weryfikacji. NKG i V0 różnią się pakietem: graf, weryfikacja, leniwa dominacja i reguła „VIG pusty”. Wiersze `f0:600, 601, 603` kontrola nie wymieniła, ale mają tę samą tezę.

| Miejsce | Przed | Po |
|---|---|---|
| `f0:600`, kol. 3 | Przy b ≤ 100 oszczędność, jeśli jest (H1), pochodzi z wiedzy o niezależności. | Przy b ≤ 100 oszczędność, jeśli jest (H1), dotyczy pakietu NKG; jej przyczyn nie rozdzielono. |
| `f0:601`, kol. 3 | Oba rodzaje wiedzy oszczędzają, przez różne mechanizmy: zależności przez RLL, niezależności przez pominiętą weryfikację. | KG jest szybszy od V0. Mechanizm RLL to hipoteza do sprawdzenia logiem. O pakiecie NKG rozstrzyga H1. |
| `f0:603`, kol. 3 | G1-5 rozstrzygnięte tylko dla wiedzy o niezależności (jak w (iv′)) | G1-5 rozstrzygnięte tylko przez H1, jako efekt pakietu NKG (jak w (iv′)) |
| `f0:610`, H1 odrzucona | Oszczędność daje wiedza o niezależności. | Pakiet NKG oszczędza; przyczyn nie rozdzielono (komórka wg tabeli H2 × H3 w R2-D1). |
| `f0:611`, H1 odrzucona | Oba rodzaje wiedzy oszczędzają, przez różne mechanizmy (RLL vs pominięta weryfikacja); | Pakiet NKG i KG są szybsze od V0; mechanizmów nie rozdzielono; |
| `f0:611`, H1 nieodrzucona | Oszczędność daje wiedza o zależnościach (przez rzadszy RLL), a wiedza o niezależności nie ma potwierdzonego efektu. | KG jest szybszy od V0 (rzadszy RLL to hipoteza do sprawdzenia logiem), a pakiet NKG nie ma potwierdzonego efektu. |
| `f0:612`, H1 odrzucona | Oszczędność daje wiedza o niezależności. | Pakiet NKG oszczędza; przyczyn nie rozdzielono. |
| `f0:613`, H1 odrzucona | Oszczędność daje wiedza o niezależności; | Pakiet NKG oszczędza; przyczyn nie rozdzielono; |

### 3.2 Cytaty (polecenie autora; dawne A6)

| Pozycja | Stan | Dosłowny cytat | Co trzeba przed użyciem w tekście |
|---|---|---|---|
| **Nosek i in. 2018** | [SPR: PDF poza repozytorium]: manuskrypt, **s. 9 PDF-u (nadrukowany numer 8)**. Strona w PNAS: NIESPRAWDZONE | „Sealing a holdout dataset and preregistering the outcomes of the discovery process before unsealing converts postdictions from the initial dataset to predictions for the holdout dataset.” | PDF w `notes/articles` i wpis w `refs.bib` (dziś brak obu). Przy cytowaniu podać stronę wersji, którą dodamy |
| **Hansen i in., COCO: Performance Assessment** | [SPR: PDF poza repozytorium]: arXiv 1605.03560, s. 7 | „Runlength-based target values are a novel way to define the target values based on a reference data set” | PDF w `notes/articles` i **osobny wpis** w `refs.bib`. `refs.bib:10-11` (`Hansen2016b`, 1603.08785) opisuje inną pracę: „COCO: A Platform…” |
| **Bartz-Beielstein i in. 2020** | [SPR: PDF poza repozytorium]: arXiv 2007.03488, s. 22 | „It penalizes unsuccessful runs with a multiple of the maximum allowed budget” | PDF w `notes/articles`; wpis w `refs.bib` jest |

Proponowany wpis (nie dodałem go do `refs.bib`; autorów sprawdziłem na s. 1 PDF-u, a roku i dokładnego zapisu nazwisk nie):

```bibtex
@article{Hansen2016performance,
  author  = {Hansen, Nikolaus and Auger, Anne and Brockhoff, Dimo and Tu{\v{s}}ar, Dejan and Tu{\v{s}}ar, Tea},
  title   = {{COCO}: Performance Assessment},
  journal = {arXiv preprint arXiv:1605.03560},
  year    = {2016}
}
```

## 4. Pytania decyzyjne do autora (R2-Dn)

### R2-D1. Co H1 ma mówić o wiedzy (#1, #18, R1, R6, r1-N3) — ponowne otwarcie G1-V19, nowy wpis G1-V20

**Czego autor nie wiedział przy G1-V19.** Na syntetyku graf losowy przechodzi kontrast H1 prawie jak prawdziwy (δ = +0,161 vs
+0,192), a graf pusty wygrywa najmocniej (+0,518). Po selekcji q > 0 na nowych seedach: ranking vs V0 +0,208 (24/24), losowy
vs V0 +0,180 (24/24), ranking vs losowy **+0,021** [−0,010; +0,051], ranking vs q = 0 **−0,334** (1/24) [RACHUNEK A]. To
mechanizm na syntetyku, nie prognoza dla benchmarków.

| Opcja | Treść | Skutki i miejsca | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Bramka + Holm:** H1 NKG-zamknięty(q\*) vs V0. Po odrzuceniu na korzyść NKG: rodzina {H2 vs graf losowy, H3 vs kontrola q = 0} z korektą Holma. H1 opisana jako efekt **pakietu** „graf + brak weryfikacji” | nowy wpis G1-V20 wskazujący G1-V19; G1-V9 (q = 0 jako ramię) | +1 ramię q = 0 ≈ 0,74 worker-h | H2 ma małą moc |
| (b) | H główna = NKG vs graf losowy; V0 wtórnie | zastępuje H1 w G1-V19 | jak (a) | przy δ = 0,02–0,04 i ρ = 0 moc ≈ 0,08–0,20 (zależność od ρ: A1) |
| (c) | H1 bez zmian, tylko opis „pakiet”; kontrole opisowo | G1-V19 (tekst) | 0 | G1-5 bez testu |

**Algorytm (a).** Wejście: miara G1-V2 na run; ramiona NKG-zamknięty(q\*), V0, graf losowy (R2-D20), kontrola q = 0; 9 warstw (R2-D3).
Każdy test: test wybrany w A1 (rekomendacja: T-δ), **dwustronny**, kierunek = znak średniego δ.
1. **H1** przy α = 0,05. Nieodrzucona albo odrzucona z δ < 0: STOP (H2, H3 tylko opisowo: δ i CI).
2. Po odrzuceniu z δ > 0 policz p₂ (H2) i p₃ (H3). **Holm, α = 0,05:** odrzuć hipotezę z mniejszym p, gdy p ≤ 0,025. Tylko wtedy
   odrzuć drugą, gdy jej p ≤ 0,05. Remis p: obie mają ten sam próg kroku, wynik nie zależy od kolejności.
3. Kierunek każdej odrzuconej hipotezy = znak δ.

**Kontrola FWER.** [WNIOSEK] Procedura jest testem domkniętym: każde przecięcie zawierające H1 testuje H1 (α), przecięcie H2 ∩ H3 testuje Bonferroni (α/2), a H2 i H3 pojedynczo mają próg α. H2 jest odrzucana, gdy p₁ ≤ α, p₂ ≤ α i min(p₂, p₃) ≤ α/2, czyli dokładnie jak w procedurze. Wymóg znaku przy H1 tylko zmniejsza zbiór odrzuceń.

**Kontrola błędu kierunku.** Dla μ₁ ≤ 0 jest dowód: przy μ₁ = 0 błąd zawiera się w {H1 odrzucona}, więc ≤ α, a przy μ₁ < 0 w {z₁ ≥ c}, więc ≤ α/2. Dla μ₁ > 0 mam **tylko wynik numeryczny**: maksimum na 3 072 układach μ × ρ ∈ {0,3; 0,5; 0,7} wynosi **0,0500** (Sobol 2²¹, `dirfwer.py`, powtórzone 2026-11-23). Źródło dla wniosków kierunkowych przy Holmie: wymaga PDF-u.

**FWER przy wspólnych seedach** [RACHUNEK P, model kopuły normalnej, 9 warstw × 60 par, 20 000 powtórzeń, błąd MC ≈ 0,0015, seed 20261122]. Każda komórka: T-δ / van Elteren.

| Prawdziwe hipotezy zerowe | ρ = 0 | ρ = 0,5 | ρ = 0,7 | ρ = 0,85 |
|---|---|---|---|---|
| H1, H2, H3 | 0,0498 / 0,0498 | 0,0473 / 0,0076 | 0,0490 / 0,0010 | 0,0408 / 0,0000 |
| H2, H3 (H1 fałszywa) | 0,0466 / 0,0474 | 0,0427 / 0,0038 | 0,0402 / 0,0001 | 0,0360 / 0,0000 |
| H2 (H1, H3 fałszywe) | 0,0509 / 0,0512 | 0,0452 / 0,0070 | 0,0442 / 0,0003 | 0,0389 / 0,0000 |
| H3 (H1, H2 fałszywe) | 0,0529 / 0,0532 | 0,0490 / 0,0075 | 0,0463 / 0,0006 | 0,0411 / 0,0000 |
| H1 (H2, H3 fałszywe) | 0,0515 / 0,0515 | 0,0444 / 0,0074 | 0,0452 / 0,0007 | 0,0430 / 0,0000 |

**Moc wniosku o transferze (H1, H2 i H3 odrzucone na korzyść NKG)** [RACHUNEK P, 5 000 powtórzeń na komórkę, błąd MC ≤ 0,007]. Każda komórka: **T-δ** / van Elteren. Test permutacyjny (d) różni się od T-δ o ≤ 0,024.

*ρ = 0, δ₁ = 0,20*

| δ₂ (vs losowy) \ δ₃ (vs q = 0) | −0,33 | 0 | 0,1 | 0,147 |
|---|---|---|---|---|
| 0,02 | **0,000** / 0,000 | **0,008** / 0,008 | **0,078** / 0,078 | **0,080** / 0,081 |
| 0,04 | **0,000** / 0,000 | **0,017** / 0,017 | **0,188** / 0,189 | **0,203** / 0,205 |
| 0,1 | **0,000** / 0,000 | **0,023** / 0,022 | **0,684** / 0,685 | **0,810** / 0,809 |
| 0,147 | **0,000** / 0,000 | **0,024** / 0,023 | **0,797** / 0,801 | **0,978** / 0,978 |

*ρ = 0,5, δ₁ = 0,20*

| δ₂ (vs losowy) \ δ₃ (vs q = 0) | −0,33 | 0 | 0,1 | 0,147 |
|---|---|---|---|---|
| 0,02 | **0,000** / 0,000 | **0,011** / 0,001 | **0,105** / 0,025 | **0,116** / 0,025 |
| 0,04 | **0,000** / 0,000 | **0,020** / 0,002 | **0,343** / 0,122 | **0,339** / 0,130 |
| 0,1 | **0,000** / 0,000 | **0,024** / 0,004 | **0,954** / 0,804 | **0,974** / 0,886 |
| 0,147 | **0,000** / 0,000 | **0,024** / 0,004 | **0,973** / 0,888 | **1,000** / 0,998 |

*ρ = 0,7, δ₁ = 0,20*

| δ₂ (vs losowy) \ δ₃ (vs q = 0) | −0,33 | 0 | 0,1 | 0,147 |
|---|---|---|---|---|
| 0,02 | **0,000** / 0,000 | **0,010** / 0,000 | **0,162** / 0,007 | **0,155** / 0,007 |
| 0,04 | **0,000** / 0,000 | **0,016** / 0,000 | **0,504** / 0,080 | **0,511** / 0,090 |
| 0,1 | **0,000** / 0,000 | **0,022** / 0,000 | **0,997** / 0,891 | **0,999** / 0,949 |
| 0,147 | **0,000** / 0,000 | **0,020** / 0,000 | **0,998** / 0,946 | **1,000** / 1,000 |

*ρ = 0,85, δ₁ = 0,20*

| δ₂ (vs losowy) \ δ₃ (vs q = 0) | −0,33 | 0 | 0,1 | 0,147 |
|---|---|---|---|---|
| 0,02 | **0,000** / 0,000 | **0,016** / 0,000 | **0,257** / 0,001 | **0,261** / 0,000 |
| 0,04 | **0,000** / 0,000 | **0,024** / 0,000 | **0,777** / 0,029 | **0,776** / 0,026 |
| 0,1 | **0,000** / 0,000 | **0,021** / 0,000 | **1,000** / 0,968 | **1,000** / 0,991 |
| 0,147 | **0,000** / 0,000 | **0,023** / 0,000 | **1,000** / 0,988 | **1,000** / 1,000 |

<details><summary>Te same tabele przy δ₁ = 0,10</summary>

*ρ = 0, δ₁ = 0,10*

| δ₂ (vs losowy) \ δ₃ (vs q = 0) | −0,33 | 0 | 0,1 | 0,147 |
|---|---|---|---|---|
| 0,02 | **0,000** / 0,000 | **0,008** / 0,008 | **0,080** / 0,081 | **0,081** / 0,080 |
| 0,04 | **0,000** / 0,000 | **0,015** / 0,016 | **0,185** / 0,185 | **0,194** / 0,194 |
| 0,1 | **0,000** / 0,000 | **0,023** / 0,024 | **0,617** / 0,617 | **0,698** / 0,701 |
| 0,147 | **0,000** / 0,000 | **0,022** / 0,024 | **0,698** / 0,700 | **0,806** / 0,807 |

*ρ = 0,5, δ₁ = 0,10*

| δ₂ (vs losowy) \ δ₃ (vs q = 0) | −0,33 | 0 | 0,1 | 0,147 |
|---|---|---|---|---|
| 0,02 | **0,000** / 0,000 | **0,009** / 0,001 | **0,117** / 0,027 | **0,114** / 0,025 |
| 0,04 | **0,000** / 0,000 | **0,017** / 0,003 | **0,340** / 0,134 | **0,344** / 0,134 |
| 0,1 | **0,000** / 0,000 | **0,026** / 0,004 | **0,938** / 0,761 | **0,957** / 0,818 |
| 0,147 | **0,000** / 0,000 | **0,021** / 0,004 | **0,950** / 0,816 | **0,980** / 0,895 |

*ρ = 0,7, δ₁ = 0,10*

| δ₂ (vs losowy) \ δ₃ (vs q = 0) | −0,33 | 0 | 0,1 | 0,147 |
|---|---|---|---|---|
| 0,02 | **0,000** / 0,000 | **0,010** / 0,000 | **0,156** / 0,009 | **0,167** / 0,008 |
| 0,04 | **0,000** / 0,000 | **0,020** / 0,000 | **0,503** / 0,075 | **0,495** / 0,077 |
| 0,1 | **0,000** / 0,000 | **0,024** / 0,000 | **0,995** / 0,856 | **0,997** / 0,904 |
| 0,147 | **0,000** / 0,000 | **0,025** / 0,000 | **0,999** / 0,895 | **0,997** / 0,937 |

*ρ = 0,85, δ₁ = 0,10*

| δ₂ (vs losowy) \ δ₃ (vs q = 0) | −0,33 | 0 | 0,1 | 0,147 |
|---|---|---|---|---|
| 0,02 | **0,000** / 0,000 | **0,014** / 0,000 | **0,268** / 0,000 | **0,256** / 0,001 |
| 0,04 | **0,000** / 0,000 | **0,019** / 0,000 | **0,774** / 0,031 | **0,779** / 0,029 |
| 0,1 | **0,000** / 0,000 | **0,018** / 0,000 | **1,000** / 0,960 | **1,000** / 0,977 |
| 0,147 | **0,000** / 0,000 | **0,021** / 0,000 | **1,000** / 0,976 | **1,000** / 0,989 |

</details>

Moc samej H2 i MDE dla wszystkich testów są w A1. Przy ρ = 0 tabela odtwarza wartości z f3 w granicach błędu MC. Przy ρ > 0 van Elteren jest zachowawczy, więc jego moc dla małych efektów spada, a T-δ rośnie. Holm kosztuje mało względem wymogu „obie przy α = 0,05 bez korekty” (różnica P(obie) ≤ 0,012 przy ρ = 0, z f3), a daje osobny werdykt dla H2 i H3.

**Interpretacja przed danymi.**

| H1 | Wniosek |
|---|---|
| NKG istotnie wolniejszy | Pakiet szkodzi przy b ≤ 100; H2, H3 opisowo |
| nieodrzucona | Brak potwierdzonej oszczędności; to nie jest dowód równoważności |
| NKG istotnie szybszy | Pakiet oszczędza; wkład treści grafu wg tabeli niżej |

| H2 (vs losowy) ↓ / H3 (vs q = 0) → | NKG szybszy | nieodrzucona | NKG wolniejszy |
|---|---|---|---|
| **NKG szybszy** | **Wsparcie transferu struktury w badanych przestrzeniach, przy b ≤ 100** | Treść grafu pomaga względem losowego; przewagi nad brakiem grafu nie wykazano | Treść grafu pomaga względem losowego, a brak grafu jest szybszy od grafu; przyczyn oszczędności pakietu nie rozdzielono (A9) |
| **nieodrzucona** | Graf bije brak grafu, ale wkładu treści nie wykazano (może działać sama obecność krawędzi) | Pakiet oszczędza; wkładu grafu nie wykazano (niska moc, raport CI) | Pakiet oszczędza; wkładu treści grafu nie wykazano; brak grafu jest szybszy od grafu; przyczyn nie rozdzielono (A9) |
| **NKG wolniejszy** | Anomalia: ranking gorszy od losowego, a lepszy od braku grafu; sprawdzić ranking i log | Ranking gorszy od losowego: baza nie niesie użytecznej informacji o niezależności | Baza szkodzi względem obu kontroli (A9) |

Tabela 2 × 4 z fixes-0 (D19) przechodzi do rejestru z tekstem „po” z §3.1. Przypadek „H1: NKG wolniejszy” dostaje własny wiersz (r2-N3).

**Proponowany wpis (nie przepisuje G1-V19; w G1-V19 tylko odsyłacz „→ G1-V20”):**

> | G1-V20 | Hipotezy po walidacji 2 (uzupełnia G1-V19; R2-D1, D2, D3, D9, D20) | **[otwarte]** H1 (NKG-zamknięty vs V0) = efekt pakietu „graf + brak weryfikacji”, test wg A1, dwustronnie, α = 0,05, 9 warstw (bez II-Plus). Po odrzuceniu na korzyść NKG: rodzina {H2 vs graf losowy, H3 vs kontrola q = 0}, Holm, α = 0,05, dwustronnie. Interpretacja: tabele R2-D1 i A9 w `v006-g1-validation-fixes-4.md`, przeniesione do prerejestracji. TOST KG vs V0 wg G1-V19, z bootstrapem wg A1. Holm i test z A1 — wymagają PDF-u. **Zależne od b)** |

- **W:** H2 / H3 nie są liczone potwierdzająco bez bramki; test Holma na danych sztucznych dla każdej z 9 komórek.
- **Literatura:** źródło procedury Holma i bramki — **wymaga PDF-u**; bez cytowania w tekście, dopóki go nie ma. Kod v005 ma funkcję Holma (`analysis_v005/tests.py:17, 50`).
- **Zależność:** b) (przy b-1 NKG do przeprojektowania).
- **Rekomendacja: (a).** Nie zwiększa FWER i jako jedyna daje osobny werdykt dla każdego z konkurencyjnych wyjaśnień.

**Zarzuty.** (1) „H2 ma za małą moc.” Tak, zależnie od ρ: 80 % przy δ = 0,04 wymaga z T-δ od ≈ 70 (ρ = 0,85) do ≈ 370 seedów na ramię (ρ = 0), a ρ na benchmarkach jest nieznane. Dlatego nieodrzucenie H2 nie jest wnioskiem
o braku wkładu. (2) „Bramka ukrywa H2, gdy H1 nie przejdzie.” H2 i H3 są wtedy raportowane opisowo. (3) „Syntetyk przesądza projekt.” Nie
przesądza wyniku; pokazuje, że H1 sama nie rozróżnia wyjaśnień, co wynika też z kodu.

### R2-D2. q\* = 0 (#2, R2, r1-N2, r2-N2) — uzupełnia G1-V4

**Korekta dowodu (V1 z fixes-2, odtworzone).** Krajobrazy „czysto epistatyczne” z r2 miały 38,6 % wariancji tablic interakcji w efektach
głównych. Po podwójnym centrowaniu q\* = 0 nadal wygrywa w **12/12** (mediana miary 60,8 vs 75,7–80,6).

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Selekcja tylko po q ∈ {5, 10, 20, 30, 50, 75}** (siatka R2-D12, bez 0 i 100). q = 0 zostaje kontrolą i punktem krzywej P4 | G1-V4, G1-O1; θ = ∞ = V0 tylko dla ramienia V0 | selekcja 3 600 zamiast 4 800 runów ≈ 0,59 worker-h | wybór skupia się przy małych grafach (R2-D21) |
| (b) | q = 0 dopuszczalne; zapis „q\* = 0 ⇒ fold bez przeniesionej struktury” | G1-V7, O10 tracą treść w tym foldzie | 0 | KG ≡ V0, „equivalent” mechanicznie |
| (c) | Bez selekcji: q ustalone z góry | ponownie otwiera G1-14, G1-V4 | −0,59 worker-h | arbitralne q, brak źródła |

**Algorytm (a).** Wejście: mediany miary G1-V2 dla q z siatki selekcji (30 seedów dev, uśrednione po źródłach foldu). Wyjście: **jedno q\* na fold, stosowane osobno do rankingu f1 i f2** (S8).
Remis → mniejsze q. Cel bez par z D > 0 (np. f2 JAHS): G = ∅ dla tego celu przy każdym q. Jeśli |P⁺| = 0 dla obu celów, fold nie ma grafu:
ramię = kontrola q = 0, zapis w logu.

- **W:** q\* ∉ {0, 100}; deterministyczny wybór przy remisie.
- **Literatura:** brak źródła dla wykluczenia.
- **Zależność:** nie zależy od a–d.
- **Rekomendacja: (a).** Jedyna opcja, przy której KG, wersje zepsute i oracle mają treść w każdym foldzie.

**Zarzuty.** (1) „Wykluczacie najlepszy punkt.” Tak, jawnie: q = 0 nie jest wiedzą i jest testowane jako H3. (2) „Selekcja po q > 0 to szum.”
Możliwe; dlatego pełna krzywa P4, rozrzut q\* i R2-D21. (3) „Czemu nie (c)?” Zmieniałoby decyzję autora bez dowodu z prawdziwych przestrzeni.

### R2-D3. NKG-zamknięty na NHB-II-Plus (#3, R4, N1) — uzupełnia G1-V13, G1-V19

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **NKG-zamknięty i jego pochodne nie biegną na II-Plus; H1–H3 na 9 warstwach.** KG, V0, NKG-1/x, oracle KG zostają | G1-V13 („NKG ≈ V0” tylko dla NKG-1/x), G1-T3, G1-V19 | −8 ramion na II-Plus (12 → 4) | MDE 0,094 → 0,099 przy ρ = 0 (zależność od ρ: A1) |
| (b) | G z 28 par wspólnych, pozostałe pary niezależne | odwraca G1-V13 (ii)(b) | 0 | fałszywe niezależności w innym kontekście optymalizatora |
| (c) | Zostawić G = ∅ jako warstwę H1 | przewidywanie do korekty | 0 | 1/10 wagi H1 mierzy samą kontrolę |

- **W:** plan siatki nie zawiera ramion NKG-zamkniętego na II-Plus; przewidywanie „≈ V0” przypisane tylko do NKG-1/x; krzywa P4 na II-Plus tylko dla KG (R2-P21); oracle KG wg A7.
- **Literatura:** brak.
- **Zależność:** a), b).
- **Rekomendacja: (a).** Na II-Plus nie mamy wiedzy o niezależności, więc świat zamknięty nie ma tam treści.

**Zarzuty.** (1) „Usuwacie przestrzeń dodaną dla toru G.” Zostaje dla KG i NKG-1/x. (2) „Wybór po fakcie.” Decyzja zapada przed
danymi i wynika z definicji. (3) „Mniej mocy.” Przy ρ = 0 MDE rośnie o 0,005.

### R2-D4. Kolejność G6 a baza NHB (#4, R5) — uzupełnia G1-O4, krok 5 i 11

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **G6a → treningi → G6b → G7.** G6a: hash kodu, procedur, siatki, reguły q\*, seedów, analiz, **n** (wyznacza liczbę treningów GPU, 417 · n · s), **Y i celów NB201** (S7). G6b: hash **baz, q\*, q_r\* i celów II-Plus**. Żadnego ramienia G przed G6b | kroki 3, 5, 11; plan:35, :45; G1-O4 zachowane („po G6” = po G6a) | GPU bez zmian (136–313 GPU-h przy n = 8); G7 czeka 6–13 dni | wynik kappa przychodzi po G6a |
| (b) | Treningi przed G6 jako jawny wyjątek | otwiera G1-O4 | jw. | treningi na niezamrożonej procedurze |
| (c) | Hash tylko procedury, bazy bez hasha | krok 11 | 0 | baza nie jest zamrożona przed runami |

**Kolejność przy (a) i rekomendacjach A4, A5, A8.**
1. Przed G6a, tylko CPU na NB201 cifar100 / ImageNet16-120: kalibracja n (G1-V15), cele NB201 (R2-D6, A8), pilotaż Y (R2-D10), zgodność f2 (R2-D18). Do tego pilotaż czasu GPU, jeśli autor wybierze A5 (a).
2. **G6a.**
3. Treningi G1-15 → baza NHB. Bazy JAHS, FCNet i NB201 (A4).
4. Selekcja q\* i q_r\* na źródłach (R2-D2, D20).
5. Kanoniczne P3 na II-Plus → cele II-Plus (R2-D6).
6. Kappa na pełnej tabeli, sprawdzenie „NKG-1/x ≈ KG” (G1-V9).
7. **G6b** → G7.

Kontrola G1-V9 i tabela kappa czytają D z JAHS / FCNet, więc **nie mogą zmienić żadnej decyzji projektu**. Niezgodność jest raportowana i nie zmienia bazy, q\*, ramion ani hipotez (S9). Zmiana procedury po G6a jest odstępstwem. Skrypty analiz pilotujemy w G6a na bazie zastępczej. Krok 11 [otwarte] (moment selekcji q\*) rozstrzyga się przy (a) na „między G6a a G6b”.

- **W:** (i) hash G6b zawiera hash G6a; (ii) n w manifeście treningów = n z G6a; (iii) pierwszy run G7 jest późniejszy niż G6b; (iv) hash celów NB201 i Y jest w G6a; (v) **przed G6b skrypt selekcji zapisuje log tylko do pliku objętego hashem, a na wyjście podaje wyłącznie q\*, q_r\* i liczbę awarii**.
- **Literatura:** brak źródła dla dwuetapowości.
- **Zależność:** treningi nie zależą od a–d, ale użycie bazy NKG tak.
- **Rekomendacja: (a).** Jedyna opcja zgodna jednocześnie z G1-O4, krokiem 5 i zasadą hasha przed runami.

**Zarzuty.** (1) „Dwa zamrożenia to furtka.” Między nimi wolno tylko wykonać procedurę z G6a, a log selekcji jest niewidoczny do G6b. (2) „Kappa po G6a nic nie zmieni.” Tak jest celowo; to kontrola, nie strojenie. (3) „Awaria treningów?” Polityka w R2-D19.

### R2-D5. Granica danych dla pilotaży (nowe; dotyczy też #10, Rewizji 7 i G1-V19)

**Problem [WNIOSEK z `rej:177-181`].** Źródła JAHS i FCNet są celami w innych foldach. Wybór q\* per fold jest czysty, bo fold T
używa tylko S ≠ T. Ale **decyzja globalna** (s, Y, m, plan warunkowy, rezygnacja z ramienia) podjęta na wszystkich
konfiguracjach G1-V5 przenosi informację z T do projektu foldu T. Moja propozycja pilotażu z Rewizji 7 ma tę wadę i ją
wycofuję. Osobno: `m1` (r1) czytał f2 JAHS, a `m4` (r1) liczył nową miarę na rekordach `c674c91e`; to nowe spojrzenia na
instancje docelowe poza listą P11. Nie powtarzałem ich.

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Decyzje globalne tylko z NB201 cifar100 i ImageNet16-120** (nigdy nie są celem). Selekcja q\* per fold bez zmian. Liczby z `m1`, `m4` nie wchodzą do projektu; ich wykonanie ujawnione w P11 | G1-T6, G1-V19 (pilotaż s, Y) | pilotaż s ≈ 0,08 worker-h (150 + 150 s) zamiast 1,1 | jedna rodzina może nie reprezentować pozostałych |
| (b) | Pilotaż na wszystkich konfiguracjach G1-V5 z ujawnieniem w P11 | G1-T6 | ≈ 1,1 worker-h | słabsze „bez wycieku” |
| (c) | Bez pilotaży; s, Y tylko po runach | G1-V19 | 0 | plan (b-1) bez oceny mocy |

- **W:** każdy pilotaż globalny ma w manifeście tylko dozwolone instancje. Kontrola G1-V9 i tabela kappa czytają D z JAHS / FCNet, więc ich wynik jest tylko raportowany i nie zmienia bazy, q\*, ramion ani hipotez (S9).
- **Literatura:** brak bezpośredniego źródła.
- **Zależność:** nie zależy od a–d.
- **Rekomendacja: (a).** Spełnia G1-T6 bez wyjątków i kosztuje mniej.

**Zarzuty.** (1) „NB201 nie reprezentuje JAHS.” Zgoda; Y i s są przybliżeniem i tak je opisujemy. (2) „To nadmierna ostrożność.”
Reguła kosztuje ≈ 0 i usuwa zarzut wycieku. (3) „`m4` już widziano.” Dlatego ujawniamy; nie da się tego cofnąć.

### R2-D6. Cele miary G1-V2 na NB201 (źródła) i II-Plus (#11, #12, R3, r2-N5)

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Źródła NB201:** kanoniczne P3, seedy wg A8 (rekomendacja: 182–211), kod metod jak `c674c91e` + nowy adapter, front IGD+ z tablicy. **II-Plus:** kanoniczne P3 z N-5 (seedy 62–91, nowe runy, A8) uruchomione po G6a i przed G7, cele w hashu G6b | G1-V2, T6, N-5 | NB201 ≤ 0,01 worker-h; II-Plus NIESPRAWDZONE | zależność G7 od części N-5 |
| (b) | II-Plus: cele z N-5 po runach G, przed odsłonięciem | G1-T6 | 0 | „stałe przed runami” niespełnione dosłownie |
| (c) | II-Plus poza TOST KG | G1-V19 | 0 | utrata przestrzeni dodanej dla toru G |

- **Kolejność:** cele NB201 liczone przed G6a i **objęte hashem G6a**, bo zależy od nich Y (S7). Cele II-Plus w hashu G6b (R2-D4).
- **W:** cele istnieją i mają hash przed pierwszym runem ramienia; seedy celów rozłączne z 1–60 i 122–181; hash celów NB201 jest w G6a.
- **Literatura:** Hansen i in. (COCO) — wymaga PDF-u.
- **Zależność:** brak.
- **Rekomendacja: (a).** Jedyna opcja spełniająca dosłownie G1-T6.

**Zarzuty.** (1) „Seedy 62–91 na nowych danych mylą.” Zgoda; dlatego A8 rekomenduje osobną pulę 182–211. (2)
„Blokada G7.” Dotyczy 30 runów jednego ramienia. (3) „Koszt II-Plus nieznany.” Da go pilotaż N-4.

### R2-D7. Leniwa dominacja (#5, #6, R9, r1-N4) — uzupełnia G1-T1, G1-V10

**Dowód zerowego zysku na JAHS [WNIOSEK].** Pominięcie f1 oszczędza tylko wtedy, gdy każdy poprawny kandydat jest ściśle gorszy na f2, bo `_compute` liczy wszystkie k wartości (`elympus.py:77-83, 94`). Wagi `none`, `skip`, `avg_pool` = 0 (`v006-g0-literature.md:124`). Z operacji o wadze 0 istnieje poprawny kandydat z remisem (`skip` lub `avg_pool`), a z konwolucji kandydat lepszy (`skip`). Zmiana na `skip` nie psuje ścieżki. Zmienne HP nie wchodzą do f2 (`v006-g0-options.md`, F-5), więc mają remis. Oszacowanie „5–10 % budżetu” liczyło kandydatów, nie ewaluacje. Potwierdzenie kodem na syntetycznym f2 z wagami JAHS: licznik = 0 w 720/720 runach [RACHUNEK L].

**Poza JAHS zysk może być duży.** Przy f2 addytywnym bez remisów i niepustym G licznik z f3 wynosi średnio **28,1 ewaluacji na run** przy b = 100 (360 runów, syntetyk). Przy G = ∅ wynosi 0, bo wpisy f1 i f2 powstają razem. Leniwa dominacja jest więc częścią pakietu H1, a kontrola q = 0 jej nie ma. Licznik per kandydat (niżej) trzeba policzyć od nowa w kodzie v006; 28,1 pochodzi z licznika per zmienna.

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Reguła z A2 i licznik per kandydat** (niżej). Zapis: zysk na JAHS = 0 | G1-V10, G1-T7 | 0 | złożoność |
| (b) | Wpisy częściowe (tylko potrzebne wartości) | łamie Z-E1 | kod + testy | inny algorytm niż eLyMPuS |
| (c) | Usunąć leniwą dominację z v006 | ponownie otwiera G1-T1 pyt. 2 | 0 | traci możliwy zysk poza JAHS |

**Algorytm (a).** Reguła zależy od zakresu weryfikacji, więc pełny algorytm dla każdej opcji jest w **A2**. Wspólny warunek pominięcia: f1 i f2 nie są weryfikowane dla (x, g), wpis f2 trafia w (x, g, v), r2 z pamięci < 0.

**Licznik, poprawka 10b.** Zdarzenie = **pominięcie f1 dla kandydata, dla którego f1 nie ma trafienia**. Pominięcie przy trafieniu f1 jest neutralne, bo odczyt bez weryfikacji nie zmienia stanu (`elympus.py:91-93`). Licznik z f3 był błędny: przy G1-O3 wpis f1 może trafiać dla v = 1 i nie trafiać dla v = 2. Wtedy f3 dodawał 0, choć pominięcie oszczędzało 2 ewaluacje.

Oszacowanie oszczędności: dla zdarzenia w (x, g), jeśli `virtual[g]` zawiera rozwiązanie zgodne z x na kontekście `vig[g]`, dodaj 0. Inaczej dodaj liczbę poprawnych genotypów `_compute`, których nie ma w `EvalCache`, i dopisz x do `virtual[g]`. `virtual` nie wpływa na trajektorię. Spór z fixes-2 zostaje: bez `virtual` ten sam kontekst był liczony przy każdym przejściu (35,08 vs 28,12 ewaluacji na run, maks. 129 vs 80). Oba liczniki są przybliżeniem pierwszego rzędu.

- **W:** (i) **0 zdarzeń ⇒ historia identyczna jak bez leniwej dominacji**; (ii) na syntetycznym f2 z wagami JAHS licznik = 0; (iii) `virtual` nie zmienia historii; (iv) testy obejmują f1 i f2 weryfikowane osobno i razem oraz wpis pełny i częściowy (S10).
- **Dowód W(i) w tej wersji [RACHUNEK L2]:** 0 zdarzeń i identyczna historia w **1 652/1 652** runach dla opcji A2 (a) oraz **1 651/1 651** dla (b) i (c). Runy mają harmonogram 1/x, weryfikację per zmienna lub per (zmienna, cel) i wpisy częściowe z G1-O3.
- **Literatura:** brak (nasz pomysł, raport G0 §4.3).
- **Zależność:** b), A2.
- **Rekomendacja: (a).** Domyka regułę bez otwierania decyzji autora, a licznik rozdziela udział leniwej dominacji w pakiecie H1.

**Zarzuty.** (1) „Po co mechanizm z zyskiem 0?” Zero udowodniono tylko dla JAHS; poza nim syntetyk daje 28 ewaluacji. (2) „Licznik to nie kontrfakt.” Tak, to przybliżenie i tak je nazywamy. (3) „Zaburza H1.” Tak, poza JAHS jest częścią pakietu; H1 mówi o pakiecie, a udział podaje licznik.

### R2-D8. Pełny porządek obciąża V0 (#8, R8, r2-N8) — uzupełnia G1-V12

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | Tylko pełny opis V0 (R2-P15) i zdanie w tekście | — | 0 | zarzut „osłabione odniesienie” bez danych |
| (b) | **Ramię wrażliwości V0-v005-order** (odniesienie = pierwsza wartość poprawna, D12 (b)), 9 przestrzeni, seedy 122–181; H1 powtórzona względem niego **eksploracyjnie** | G1-T3 (+1 ramię), G1-V12 bez zmian | ≈ 0,74 worker-h | więcej ramion |
| (c) | Powrót V0 do porządku v005 | otwiera G1-V12 | 0 | sprzeczne z D_rank |

- **W:** przy braku komórek niepoprawnych ramię daje porządek jak `elympus.py:85-87`.
- **Literatura:** brak.
- **Zależność:** d).
- **Rekomendacja: (b).** Za 0,74 worker-h sprawdza najtańsze alternatywne wyjaśnienie H1 i daje dane do pytania d).

**Zarzuty.** (1) „Kolejne ramię to rozmycie.” Jest eksploracyjne, bez wpływu na H1. (2) „Czemu nie kontrola tylko na źródłach?”
Efekt ma dotyczyć H1 na celach. (3) „Zmiana znaku?” Raportujemy ją wprost jako ograniczenie H1.

### R2-D9. Strona testu H1 (#9, R7) — uzupełnia G1-V1, G1-V19

| Opcja | Treść | Moc | Ryzyko |
|---|---|---|---|
| (a) | **Dwustronny, α = 0,05** (jak `tests.py:42`) | MDE przy 9 warstwach: T-δ 0,099–0,042, van Elteren 0,099–0,080 (ρ = 0–0,85; A1) | mniejsza moc |
| (b) | Jednostronny, α = 0,05 | MDE T-δ 0,088–0,037 (przeskalowanie, A1) | szkoda NKG nie jest wynikiem testu |

Koszt 0. **W:** test zwraca znak i p dwustronne. **Literatura:** źródło testu z A1 wymaga PDF-u. **Zależność:** brak.
**Rekomendacja: (a).** Istotnie gorszy NKG jest realnym wynikiem (fałszywa niezależność) i musi mieć interpretację.

**Zarzuty.** (1) „Hipoteza jest kierunkowa.” Ale skutki obu kierunków są różne i oba interpretujemy. (2) „Tracicie moc.” Przy ρ = 0 MDE rośnie
o 0,011. (3) „Bramka powinna być jednostronna.” Przejście wymaga istotności i znaku na korzyść NKG.

### R2-D10. Margines i Y (#10, R14) — uzupełnia G1-V19

| Opcja | Treść | Koszt | Ryzyko |
|---|---|---|---|
| (a) | **Y jako przedział** z dwóch modeli cenzury (A: skrócenie całej miary; B: skrócenie tylko osiągniętych celów), na runach V0 z NB201 cifar100 i ImageNet16-120, **seedy 31–60, przed G6a** (R2-D5). m = 0,147 główne, m = 0,33 tylko w suplemencie. Tekst: „KG nie oszczędza więcej niż Y_min–Y_max %” | ≈ 0,01 worker-h (60 runów, b = 100) | przeniesienie Y z NB201 to założenie |
| (b) | Zaostrzyć m do wartości z Y | jw. | moc TOST spada; przy m = 0,147 i δ = 0,05 P(eq) wynosi 0,90–1,00 dla ρ = 0–0,85 (wspólny bootstrap, A1) |
| (c) | Bez Y, tylko δ | 0 | „equivalent” bez jednostki praktycznej |

**Algorytm Y.** Dla r na siatce co 1 pp: przekształć miarę runów V0 modelem A lub B, policz δ względem niezmienionych runów. Y = najmniejsze
r z δ ≥ 0,147. Seed 20261122. Y i ewentualna zmiana m wchodzą do hasha G6a.

**W:** oba modele zwracają δ = 0 przy r = 0 i δ niemalejące z r. **Literatura:** Romano 2006 — wymaga PDF-u; progi to konwencja.
**Zależność:** brak. **Rekomendacja: (a).** Podaje wynik w ewaluacjach i nie zmienia marginesu po fakcie.

**Zarzuty.** (1) „Przedział jest szeroki.” To uczciwy obraz zależności od modelu. (2) „NB201 ≠ JAHS.” Założenie jawne. (3) „Y i tak nie
jest najmniejszym ważnym efektem.” Tak; autor ocenia go przed G6a i może wybrać (b).

### R2-D11. Pomiar cieniowy (#7, R11) — uzupełnia G1-V17

**Zakres po uwadze autora.** JAHS: **każda odpowiedź bez weryfikacji w pierwszych 100 ewaluacjach, we wszystkich ramionach, także q = 0.** Tablice: cały run.

Zapytania poza budżetem na run [RACHUNEK C, syntetyk JAHS, 12 krajobrazów × 10 seedów, b = 100]; koszt = średnia × 180 runów JAHS × 0,0305 s (IQR 0,0289–0,0314):

| Ramię | Średnia | Mediana | Maks. | worker-h |
|---|---|---|---|---|
| V0, V0-v005-order | 0 | 0 | 0 | 0 |
| KG, oracle KG | 0 | 0 | 0 | 0 |
| NKG-zamknięty, oracle NKG (2 ramiona) | 128,8 | 123 | 341 | 0,39 |
| Kontrola q = 0 | 929,5 | 826,5 | 1 851 | 1,42 |
| Graf losowy przy q\* | 144,0 | 135,5 | 310 | 0,22 |
| Graf losowy przy q_r\* (R2-D20; przybliżenie = losowy) | 144,0 | — | — | 0,22 |
| Słaba | 131,7 | 123 | 317 | 0,20 |
| Zła | 146,8 | 125,5 | 438 | 0,22 |
| NKG-1/x (proxy: u = 10 % / 50 % par nieznanych) | 33,7 / 0,2 | 27 / 0 | 154 / 8 | 0,05 / 0,00 |
| **Razem 12 ramion** | | | | **≈ 2,7** |

**Czego nie zmierzono.**
- **V0 i KG:** w syntetyku nie mają odpowiedzi bez weryfikacji przy b = 100, bo pierwsze wywołanie nieweryfikowane to co najmniej 3. wywołanie FIHC. Na JAHS: NIESPRAWDZONE. Koszt 0 jest wynikiem syntetyku; rzeczywistą liczbę poda log.
- **NKG-1/x:** kod v006 nie istnieje, a liczba par nieznanych zależy od G1-O9 na prawdziwych źródłach. Proxy pokazuje rozstęp 0,2–33,7 zapytania; prawdziwa wartość: NIESPRAWDZONE.
- **Wszystkie ramiona:** syntetyk nie modeluje komórek niepoprawnych, a koszt zapytania pochodzi z P3-eLyMPuS v005. Odpowiedzi po 100. ewaluacji na JAHS nie są mierzone.

| Opcja | Treść | Koszt JAHS | Ryzyko |
|---|---|---|---|
| (a) | Jak G1-V17: cały run | ≥ 22 worker-h (b = 350: 9,8 + 12,0 z fixes-2, plus ramię R2-D20) | przekracza koszt ramion |
| (b) | **Pierwsze 100 ewaluacji, wszystkie ramiona, także q = 0** | **≈ 2,7 worker-h** | brak trafności na JAHS przy b > 100 |
| (c) | Próbka p = 0,1 przez cały run (fixes-2) | ≈ 2,2 worker-h | mniejsza próba, inna dla rzadkich błędów |

**W:** historia z pomiarem = historia bez niego; log zawiera liczbę odpowiedzi bez weryfikacji per ramię. **Literatura:** brak. **Zależność:** c) (znaczenie błędu).
**Rekomendacja: (b).** Daje pełny pomiar dokładnie w horyzoncie H1, także dla kontroli q = 0, za ≈ 1/8 kosztu (a).

**Zarzuty.** (1) „Syntetyk zaniża liczbę zapytań.” Możliwe, stąd pilotaż kosztu przed G7. (2) „Bez trafności przy 350.” Ten horyzont jest eksploracyjny. (3) „q = 0
kosztuje najwięcej, a nie ma wiedzy.” Właśnie tam błędy niezależności są największe, a ich pomiar wyjaśnia H3.

### R2-D12. Stałe siatki q i wersji zepsutych (#14, R16, R17) — uzupełnia G1-O1, G1-V7

| Opcja | Treść | Ryzyko |
|---|---|---|
| (a) | **Siatka q = {0, 5, 10, 20, 30, 50, 75, 100}**; selekcja na {5, 10, 20, 30, 50, 75}. Liczba krawędzi: **dla q = 0: k = 0**; dla q > 0: k = ⌈q·\|P⁺\|/100⌉, P⁺ = pary z D > 0 per cel (ewentualny próg minimalny tylko dla q > 0: R2-D21) | wartości to nasz wybór |
| (b) | Siatka równomierna {0, 15, 30, 45, 60, 75, 90, 100} | słabo pokrywa rzadkie grafy (G1-13) |

**Algorytm zepsucia (a), przejęty z fixes-2.** Wejście: E, nie-E = pozostałe pary, f ∈ {0,1; 0,5}.
- s_zam = min(round_half_up(f·|E|), |E|, |nie-E|); przy |E| ≥ 1 i |nie-E| ≥ 1 co najmniej 1.
- round_half_up w liczbach całkowitych: dla f = a/b wynik = (2·a·|E| + b) // (2·b).
- Losuj s_zam par z E i s_zam z nie-E strumieniem seed + 10⁶, zamień stany. Faktyczny odsetek zamian idzie do logu.
- Losowa: |E| krawędzi jednostajnie z wszystkich par.
- Gdy E = ∅ dla celu: wersje zepsute tego celu = ∅, log. Remis na progu: wszystkie pary z D ≥ D_progu (G1-V6 (iv)).

**W:** k(q) niemalejące; gęstość stała; 1 ≤ s_zam ≤ min(|E|, |nie-E|); determinizm przy tym samym seedzie. **Koszt:** 0. **Literatura:** brak źródła dla wartości.
**Zależność:** brak. **Rekomendacja: (a).** Gęstsza przy małych q, gdzie zgodnie z G1-13 ma leżeć baza.

**Zarzuty.** (1) „Siatka arbitralna.” Tak, zamrożona przed danymi; pełna krzywa P4. (2) „Przy 15 parach punkty się sklejają.” Te same k dają te
same G, remis idzie do mniejszego q, a transfer na NHB rozstrzyga A3. (3) „Przy małym E »słaba« nie ma 10 %.” Zgoda; minimum 1 zamiany odróżnia ją od braku zepsucia, a faktyczny odsetek jest logowany.

### R2-D13. Seedy i stałe analiz (#17, #22, R16) — uzupełnia G1-O2, G1-V9, G1-V19

| Opcja | Treść | Koszt | Ryzyko |
|---|---|---|---|
| (a) | Selekcja: seedy **1–30**; pilotaże: **31–60**. Krzywe P4 na celach: po G6b, seedy **122–151**, punkty q\* i q = 0 z ramion głównych; **na II-Plus tylko KG**. `TOST_SEED_V006 = 20261122` | 0,59–0,96 worker-h bez II-Plus | P4 nie wpływa na q\*, co pilnuje hash |
| (b) | P4 na 60 seedach | 1,2–1,9 worker-h | mała korzyść dla krzywej opisowej |

**W:** q\* ma hash przed pierwszym runem P4; zbiory seedów rozłączne. **Literatura:** brak. **Zależność:** brak. **Rekomendacja: (a).**

**Zarzuty.** (1) „Seedy testowe w P4.” Tylko raport po zamrożeniu q\*. (2) „30 seedów to szum.” Krzywa jest opisowa, z IQR. (3) „Czemu 1–30?” Reguła
jawna, bez oglądania wyników.

### R2-D14. Momentum przy Adamie (#15) — uzupełnia G1-V14

| Opcja | Treść | Skutki | Ryzyko |
|---|---|---|---|
| (a) | **Bez pomijania ruchu**: wszystkie ramiona traktują momentum jak zwykłą zmienną, duplikaty liczone. Przekreślić G1-O14 w części „pomijany”; `plan:112` → G1-V14 (c) | G1-O14, N-2 | budżet na duplikaty |
| (b) | Pomijanie tylko w ramionach v006 | baseline'y N-5 na kodzie v005 nie pomijają | nierówne warunki (`CLAUDE.md` §3) |

**W:** liczba duplikatów funkcjonalnych w logu. **Koszt:** 0. **Literatura:** Hirose 2026, s. 4–6 (momentum przy SGD / RMSprop). **Zależność:** brak.
**Rekomendacja: (a).** Te same warunki dla wszystkich metod.

**Zarzuty.** (1) „Marnujecie budżet.” Tak samo u wszystkich; duży odsetek uruchamia wariant (a) z G1-V14. (2) „Niezgodne z G1-O3.” Tam wartość jest
niepoprawna, tu poprawna i tylko nieaktywna. (3) „Duplikat zaniża wynik P3.” Raportujemy odsetek.

### R2-D15. KG bez kontroli losowej (R10, r2-N7) — uzupełnia G1-T3

| Opcja | Treść | Koszt | Ryzyko |
|---|---|---|---|
| (a) | **Bez nowego ramienia.** Opis: „KG − V0 = treść grafu + wyłączenie reguły »VIG pusty« od 3. wywołania”; log udziału ewaluacji z wywołań ≥ 3 | 0 | efekt nierozdzielony przy 350 |
| (b) | Ramię KG-losowy | ≈ 0,74 worker-h | moc jak H2 |

Przy planie warunkowym (b-1), gdzie KG vs V0 staje się hipotezą przy horyzoncie 350, ramię KG-losowy jest **wymagane** (dopisać do tego planu).
**W:** log zawiera numer wywołania każdej ewaluacji. **Literatura:** brak. **Zależność:** b). **Rekomendacja: (a).** Przy horyzoncie 100 flaga dotyczy
≤ 1,7 % ewaluacji.

**Zarzuty.** (1) „KG też miesza efekty.” Tak, opis to mówi. (2) „1,7 % to dane v005.” Ujawnione w P11 (5); log v006 to potwierdzi. (3) „Przy 350?” Tam wynik
jest eksploracyjny, chyba że zajdzie (b-1).

### R2-D16. Efekt w części rodzin (R13) — uzupełnia G1-V1

| Opcja | Treść | Koszt | Ryzyko |
|---|---|---|---|
| (a) | **Opisowo, bez testów i p-value:** δ z 90 % przedziałem bootstrap (jak TOST: 4 000 powtórzeń, warstwowo, seedy losowane wspólnie dla obu ramion wg A1, seed 20261122) per rodzina (JAHS, FCNet, NB201, NHB) oraz po pominięciu każdej rodziny. Wniosek ograniczony do badanych przestrzeni | 0 | brak testu klasy problemów |
| (b) | Hipoteza na poziomie rodzin | 0 | 4 jednostki, brak mocy |

**W:** skrypt zwraca 4 + 4 estymaty i nie zwraca p-value. **Literatura:** brak. **Zależność:** brak. **Rekomendacja: (a).**

**Zarzuty.** (1) „Efekt z jednej rodziny.” Analiza to pokaże. (2) „Przedział to ukryty test.” Nie budujemy na nim werdyktu. (3) „7/10 wagi to dwie
rodziny.” Po R2-D3: 7/9; zgłaszamy to wprost.

### R2-D17. Z-7 i ochrona kodu v005 (R19) — uzupełnia Z-7

| Opcja | Treść | Koszt | Ryzyko |
|---|---|---|---|
| (a) | **Test W:** AST modułów v005 bez docstringów = AST z `c674c91e`. Z-7 i `CLAUDE.md`: „zachowanie (AST) + commit”, zamiast „bajty hashowane”. Ujawnić 2 pliki z różnicą w docstringu lub komentarzu oraz dodany `v005-e1.yaml` | test: minuty | — |
| (b) | Przywrócić bajty 2 plików | **niedozwolone** (zakaz zmian v005) | — |
| (c) | Tylko zmiana zdania | 0 | brak strażnika |

Wynik dziś: 24 pliki, 0 różnic AST [SPR]. **Literatura:** brak. **Zależność:** brak. **Rekomendacja: (a).**

**Zarzuty.** (1) „Zmieniono zamrożone pliki.” Tak, bez wpływu na wykonanie, i to ujawniamy. (2) „AST nie widzi zależności.” Biblioteki i commit są w
manifeście. (3) „Czemu nie hash bajtów?” Bajty już się różnią, więc taki test by nie przeszedł.

### R2-D18. Niezależność źródeł: energia NB201 i treningi NHB (R20, review-0 §6.4)

| Opcja | Treść | Koszt | Ryzyko |
|---|---|---|---|
| (a) | **Przed G6a:** zgodność grafu f2 między cifar100 i ImageNet16-120 (bez celu). Dla NHB ↔ NB201: porównanie **protokołów z PDF-ów**, bez wartości z tablicy NHB. Wynik opisać w prerejestracji | minuty CPU | nie rozstrzyga podobieństwa do celu |
| (b) | Porównać także z celem | minuty | **zabronione** (G1-T6) |

Wpis do Limitations dopiero po tym pomiarze. **W:** skrypt odczytuje tylko dozwolone zbiory. **Literatura:** Li 2021, Hirose 2021 (PDF-y w repo). **Zależność:** brak.
**Rekomendacja: (a).**

**Zarzuty.** (1) „Zgodność źródeł nie dowodzi transferu.” Tak; tego nie twierdzimy. (2) „Graf f2 może być kopią.” To opis ograniczenia. (3) „Wspólne treningi NHB i NB201?”
Jeśli protokoły się pokrywają, ujawniamy to przy G1-O11.

### R2-D19. Polityka awarii v006 (R23)

| Opcja | Treść | Ryzyko |
|---|---|---|
| (a) | **Przypadki:** awaria infrastruktury → powtórka nieudanych runów, liczba w raporcie. Błąd kodu ramienia → powtórka wszystkich runów ramienia. Błąd bazy lub selekcji → powtórka foldu i wszystkich zależnych ramion, odstępstwo. Awaria treningu GPU → powtórka z tym samym seedem; po 3 próbach kontekst wymieniany na następny z listy i ujawniany. Awaria pomiaru cieniowego → run ważny, brak trafności w logu | — |
| (b) | Tylko odesłanie do `CLAUDE.md` §3 | przypadki rozstrzyga implementujący |

**W:** raport zawiera liczbę awarii per przyczyna; żaden run nie znika. **Koszt:** 0. **Literatura:** brak. **Zależność:** brak. **Rekomendacja: (a).**

**Zarzuty.** (1) „Wymiana kontekstu to selekcja.” Następny z ustalonej listy, bez patrzenia na wynik. (2) „3 próby to arbitralne.” Tak, stała do karty. (3) „Powtórka
ramienia jest droga.” ≈ 0,74 worker-h.

### R2-D20. H2: strojony ranking kontra niestrojony graf losowy (nowe; `CLAUDE.md` §3)

**Problem.** q\* jest wybierane pod graf z rankingu, a graf losowy przejmuje tę gęstość bez własnego strojenia. `CLAUDE.md` §3: „Porównanie strojonej metody z niestrojoną
nie jest uczciwe: stroję obie albo nie wnioskuję o przewadze”.

**Rachunek [S, syntetyk, 45 par, 16 krajobrazów, selekcja na seedach 7000+, test na 9000+].** Ranking vs losowy przy tej samej gęstości δ = **+0,076** [+0,017; +0,145], 12/16.
Ranking vs losowy z własnym q_r\*: δ = **+0,071** [+0,011; +0,137], 11/16. q_r\* = q\* w 9/16 krajobrazów.

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Osobna selekcja q_r\* dla grafu losowego** (ta sama siatka, reguła, foldy; 30 seedów dev, graf per run ze strumienia seed + 10⁶). Komparator H2 = nowe ramię „losowy(q_r\*)”. „Losowa” z G1-V7 przy q\* zostaje opisowo | G1-V7 bez zmian; G1-T3 (+1 ramię); G6b obejmuje q_r\* | selekcja 3 600 runów ≈ 0,59–0,96 + ramię ≤ 0,74 + pomiar cieniowy ≈ 0,22 = **≈ 1,55–1,92 worker-h** | H2 porównuje różne gęstości |
| (b) | Bez strojenia; wniosek „ranking lepszy od grafu losowego **przy tej samej gęstości**” | tekst H2 | 0 | gęstość pochodzi ze strojenia rankingu; wprost zakazane jest tylko wnioskowanie o ogólnej przewadze |
| (c) | H2 opisowo, bez testu | R2-D1 | 0 | brak testu treści grafu |

**Algorytm (a).** Dla foldu: mediany miary G1-V2 grafu losowego po q z siatki selekcji; q_r\* = argmin; remis → mniejsze q. Gdy q_r\* = q\*, oba ramiona losowe są
identyczne przy tym samym strumieniu i liczone raz. NHB: q_r\* z NB201, jak q\* (G1-O11). II-Plus: H2 nie obowiązuje (R2-D3).

- **W:** selekcja q_r\* czyta z bazy **wyłącznie \|P⁺\| per cel, bez tożsamości i siły par** (S4); q_r\* w hashu G6b; przy q_r\* = q\* historia ramion jest identyczna.
- **Literatura:** brak źródła.
- **Zależność:** nie zależy od a–d.
- **Rekomendacja: (a).** Spełnia §3 dosłownie za ≈ 1,55–1,92 worker-h, a na syntetyku zmienia δ tylko o 0,005.

**Zarzuty.** (1) „Różna gęstość miesza treść z rozmiarem grafu.” Tak; dlatego ramię przy tej samej gęstości zostaje jako wynik opisowy. (2) „Strojenie grafu losowego to strojenie
szumu.” Stroimy tylko gęstość, a graf jest losowany per run, więc to najlepsza znana kontrola bez wiedzy. (3) „Koszt dla kontrastu o małej mocy.” To ≈ 11 % toru G; bez tego H2 łamie
standard projektu i recenzent ma gotowy zarzut.

### R2-D21. Selekcja skupia się przy bardzo małych grafach (nowe) — uzupełnia G1-V4, G1-O1

**Rachunek [S, tylko funkcje syntetyczne, siatka R2-D12, k = ⌈q·|P⁺|/100⌉, 8 krajobrazów na wiersz, 30 seedów].** Reżim A: P⁺ = pary z prawdziwą interakcją. Reżim B: P⁺ = wszystkie pary (pełny VIG, jak L6).

| Pary | Reżim | \|P⁺\| (mediana) | Rozkład q\* | Rozkład k\* | k\* ≤ 3 | q = 0 lepsze od najlepszego q > 0 |
|---|---|---|---|---|---|---|
| 45 | A | 21 | 5: 3, 10: 1, 75: 4 | 1: 3, 3: 1, 7: 1, 18: 2, 24: 1 | 4/8 | 7/8 |
| 45 | B | 45 | 5: 2, 30: 1, 50: 2, 75: 3 | 3: 2, 14: 1, 23: 2, 34: 3 | 2/8 | 7/8 |
| 28 | A | 12 | 5: 8 | 1: 8 | 8/8 | 6/8 |
| 28 | B | 28 | 5: 4, 10: 1, 30: 1, 50: 1, 75: 1 | 2: 4, 3: 1, 9: 1, 14: 1, 21: 1 | 5/8 | 7/8 |
| 15 | A | 8 | 5: 5, 20: 1, 30: 1, 75: 1 | 1: 5, 2: 2, 4: 1 | 7/8 | 7/8 |
| 15 | B | 15 | 5: 5, 10: 2, 75: 1 | 1: 5, 2: 2, 12: 1 | 7/8 | 7/8 |
| **Razem** | | | | k\* = 1 w 21/48 | **33/48** | **41/48** |

Przy 1–3 krawędziach ramię jest prawie kontrolą q = 0, a wersje zepsute i H2 tracą treść. Wynik jest najsilniejszy przy 15 i 28 parach, czyli NB201, skąd q dostają NHB i II-Plus (G1-O11, O13).

| Opcja | Treść | k\* ≤ 3 | k\* na progu | Mediana k\*/\|P⁺\| | Ryzyko |
|---|---|---|---|---|---|
| (a) | Bez zmian; raport „k\* ≤ 3 = fold bez użytecznej struktury” | 33/48 | 27/48 | 0,13 | H2 i wersje zepsute puste w większości foldów |
| (b) | **dla q = 0: k = 0; dla q > 0: k = max(⌈q·\|P⁺\|/100⌉, min(3, \|P⁺\|))** | 15/48 | 15/48 | 0,68 | próg 3 to nasz wybór |
| (c) | k ≥ max(3, ⌈0,1·\|P⁺\|⌉) | 13/48 | 13/48 | 0,68 | druga stała, zysk mały |
| (d) | Selekcja tylko po q ≥ 20 | 12/48 | 13/48 | 0,51 | 4 punkty selekcji; małe grafy wykluczone także przy 45 parach |

- **Skutki (b):** G1-V4, G1-O1, R2-D12 (wzór k), R2-D20, A3 (transfer q). Koszt: 0. Własność k(q) niemalejące zostaje. Przy |P⁺| < 3: k = |P⁺|.
- **W:** k = 0 dla q = 0; k ≥ min(3, |P⁺|) dla każdego q > 0 z siatki selekcji; log odsetka foldów na progu.
- **Literatura:** brak źródła dla progu. „Only the strongest dependencies” (`przewozniczek2025walsh` §1) nie wyznacza liczby krawędzi.
- **Zależność:** nie zależy od a–d.
- **Rekomendacja: (b).** Jedna stała usuwa grafy nieodróżnialne od q = 0 i zmniejsza udział foldów z k\* ≤ 3 z 33/48 do 15/48. Próg nie rozwiązuje przyczyny: q = 0 nadal jest lepsze w 41/48, co rozstrzyga H3.

**Zarzuty.** (1) „Próg 3 dobrano po obejrzeniu syntetyku.” Tak, jawnie i bez danych benchmarków; jest stałą do G6a. (2) „Wymuszacie graf gorszy od mniejszego.” Tak, bo pytanie brzmi, czy graf
pomaga; H3 pokazuje koszt tego wymuszenia. (3) „15/48 foldów nadal jest na progu.” Zgoda, dlatego raportujemy ten odsetek, a przy dużym udziale wniosek o wiedzy pozostaje słaby.

## 4A. Decyzje autora po kontroli (A1–A9)

Numer A6 (cytaty) nie jest już decyzją: §3.2. Każda sprawa ma format z `CLAUDE.md` §5 i trzy zarzuty recenzenta z §6.

### A1. Test przy wspólnych seedach (S1, blokuje) — zastępuje test w G1-V1 i bootstrap w G1-V19

**Kontekst.** Wszystkie ramiona biegną na seedach 122–181 z tym samym `Random(seed)`, więc pierwszy genotyp jest wspólny, a miary są skorelowane. Na syntetyku Spearman wynosi 0,87 (V0–NKG), 0,84 (NKG–losowy) i 0,67 (NKG–q = 0). G1-V1 zakłada niezależne ramiona. Przy ρ > 0 van Elteren jest wtedy zachowawczy: przy ρ = 0,85 rozmiar spada do 0, a moc przy δ = 0,04 do 0,03. Porównania z rekordami v005 (seedy 62–91) nie mają par i zostają niesparowane (G1-V11).

**Algorytm T-δ (opcja a).** Wejście: w każdej z K warstw n_k par (a_i, b_i), mniejsza miara = lepiej.
1. A_i = średnia po j z sign(b_j − a_i), B_i = średnia po j z sign(b_i − a_j). Remis ma znak 0.
2. δ_k = średnia A_i. φ_i = A_i + B_i − 2δ_k. V_k = Σφ_i² / (n_k(n_k − 1)).
3. T = średnia δ_k po warstwach. SE = √(ΣV_k) / K. z = T / SE, p = 2Φ(−|z|). Gdy SE = 0: z = 0, p = 1.
4. Kierunek = znak T. H0: **δ = 0**, czyli ta sama wielkość, którą raportuje TOST.

**TOST KG vs V0.** Procedura z G1-V19 (90 % przedział percentylowy, 4 000 powtórzeń, m = 0,147), ale bootstrap losuje **te same seedy dla obu ramion**, w każdej z **10 warstw**. Porównanie liczyło 9 warstw, a TOST KG obejmuje też II-Plus, więc tabelę niżej policzyłem dla 10.

**Para z nieudanym runem (luka z porównania §7).** Najpierw polityka R2-D19. Jeśli para nadal jest niepełna, seed wypada z tego kontrastu w tej warstwie dla obu ramion. Raport podaje liczbę takich par i analizę wrażliwości z brakującym runem jako m = 101.

**Opcje.**

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a)** | **T-δ + wspólny bootstrap** | nowy wpis zastępuje test w G1-V1 i bootstrap w G1-V19; G1-V20 odsyła do niego | analiza: pomijalny, 0 runów | rozkład normalny jako przybliżenie; brak źródła w repozytorium |
| (b) | Permutacja w obrębie seeda, średnie δ, 1 999 zamian + wspólny bootstrap (wynik reguły autora) | jw.; H0 = **wymienność ramion**, nie δ = 0 | pomijalny | odrzucenie może wynikać z różnicy rozrzutu |
| (c) | van Elteren bez zmian, z ujawnieniem zachowawczości | brak | 0 | moc dla małych efektów spada przy ρ > 0 |
| (d) | Osobne seedy dla każdego ramienia, van Elteren | G1-V11, seedy (12 × 60 nowych) | 0 runów dodatkowych | moc jak przy ρ = 0; traci sparowanie |

**MDE (80 %, dwustronnie, K = 9, n = 60)** [RACHUNEK P, siatka δ co 0,005, 4 000 powtórzeń, interpolacja]. Tabela dotyczy H1, H2 i H3, bo mają te same K i n.

| ρ | T-δ | Permutacja (d) | van Elteren | Seedy na ramię dla 80 % przy δ = 0,04, T-δ [przeskalowanie 1/√n] | MDE T-δ, jednostronnie [przeskalowanie] |
|---|---|---|---|---|---|
| 0 | **0,099** | 0,099 | 0,099 | ≈ 370 | 0,088 |
| 0,5 | **0,072** | 0,071 | 0,090 | ≈ 190 | 0,064 |
| 0,7 | **0,056** | 0,055 | 0,085 | ≈ 120 | 0,050 |
| 0,85 | **0,042** | 0,041 | 0,080 | ≈ 70 | 0,037 |

**Moc pojedynczego testu** [RACHUNEK P].

| ρ | δ = 0,02: T-δ / perm. / vE | δ = 0,04 | δ = 0,10 |
|---|---|---|---|
| 0 | **0,084** / 0,085 / 0,085 | **0,203** / 0,203 / 0,202 | **0,810** / 0,810 / 0,809 |
| 0,5 | **0,115** / 0,117 / 0,026 | **0,345** / 0,353 / 0,133 | **0,980** / 0,982 / 0,895 |
| 0,7 | **0,158** / 0,167 / 0,008 | **0,495** / 0,509 / 0,080 | **0,999** / 0,999 / 0,941 |
| 0,85 | **0,251** / 0,272 / 0,000 | **0,770** / 0,789 / 0,026 | **1,000** / 1,000 / 0,989 |

**Rozmiar przy δ = 0 i różnym rozrzucie ramion** (σ = stosunek odchyleń; maksimum po ρ ∈ {0; 0,5; 0,7; 0,85}, 10 000 zbiorów, błąd MC 0,0022).

| σ | T-δ | Permutacja (d) | van Elteren |
|---|---|---|---|
| 1,0 | **0,051** | 0,051 | 0,050 |
| 1,1 | **0,051** | 0,057 | 0,048 |
| 1,3 | **0,049** | 0,065 | 0,050 |
| 1,5 | **0,050** | 0,091 | 0,054 |
| 2,0 | **0,053** | 0,125 | 0,062 |

Dodatkowe sprawdzenie T-δ [RACHUNEK V]: remisy 10 % i 30 % przy σ ∈ {1; 1,3; 2}: rozmiar ≤ 0,052. Warstwy o różnych σ i ρ: 0,047 (permutacja: 0,056). `mech.csv` przy zamianach w obrębie seeda: 0,040–0,046 (permutacja: 0,050–0,051). Normalne przybliżenie testu permutacyjnego zgadza się z 1 999 prawdziwymi zamianami w 99,2–99,8 % zbiorów.

**TOST KG vs V0, 10 warstw, wspólny bootstrap** [RACHUNEK P]: P(equivalent) i średnia szerokość 90 % CI. Wiersz δ = 0,147 to błąd fałszywej równoważności na granicy (1 000 zbiorów, błąd MC 0,007). W porównaniu przy 9 warstwach i 30 % remisów jedna komórka dała 0,066, czego nie rozstrzygam.

| ρ | P(eq), δ = 0 | δ = 0,05 | δ = 0,10 | δ = 0,147 | Szerokość 90 % CI |
|---|---|---|---|---|---|
| 0 | 0,996 | 0,898 | 0,452 | 0,051 | 0,109 |
| 0,5 | 1,000 | 0,988 | 0,596 | 0,040 | 0,081 |
| 0,7 | 1,000 | 1,000 | 0,718 | 0,025 | 0,065 |
| 0,85 | 1,000 | 1,000 | 0,878 | 0,019 | 0,049 |

**Zależne liczby.** MDE 0,099 i 0,088 (R2-D3, D9), moce z R2-D1, „≈ 360 seedów” (R2-D1) i P(equivalent) z R2-D10 zależą od A1 i nieznanego ρ. Wartości dla każdego ρ podają tabele wyżej.

- **W:** (i) implementacja T-δ zgodna z rachunkiem bezpośrednim δ; (ii) rozmiar na danych sztucznych przy σ = 1 i σ = 2; (iii) bootstrap losuje te same indeksy dla obu ramion; (iv) para niepełna usuwa seed z obu ramion i jest logowana.
- **Literatura:** van Elteren, Wilcoxon, Pratt, Cliff, Romano i procedura studentyzowana: **wymagają PDF-u**. Wzór T-δ wyprowadziłem jako wariancję rzutu statystyki δ na pary [WNIOSEK]; przed użyciem w tekście trzeba wskazać źródło albo podać wyprowadzenie w suplemencie.
- **Zależność:** nie zależy od a–d, ale przeprojektowanie NKG przy (b-1) zmieniłoby ρ i rozrzut.
- **Rekomendacja: (a).** T-δ testuje dokładnie δ = 0 i trzyma rozmiar ≤ 0,054 we wszystkich sprawdzonych scenariuszach, a kosztuje ≤ 0,027 mocy względem (b). Reguła autora wskazuje (b), ale nie obejmowała scenariusza z różnym rozrzutem. Jeśli autor trzyma się reguły, H0 trzeba zapisać jako wymienność ramion.

**Zarzuty.** (1) *„Zmiana testu po obejrzeniu mocy to dopasowanie analizy.”* Nie widziano żadnych danych ramion v006, a zmiana zapada przed G6a. Jest jednak zmianą zamkniętej G1-V1 i wymaga nowego wpisu. (2) *„Korelacja to artefakt syntetyku.”* Możliwe, ale przy ρ = 0 T-δ ma tę samą moc co van Elteren, więc wybór nie zależy od pomiaru ρ. (3) *„Przybliżenie normalne przy n = 60.”* Rozmiar sprawdzono na siatce i na `mech.csv`, a suma biegnie po 9 warstwach. Na benchmarkach: NIESPRAWDZONE; dlatego W(ii) działa na danych sztucznych przed G6a.

### A2. Zakres weryfikacji w NKG-1/x (punkt 10a)

**Kontekst.** W NKG-1/x weryfikacja jest per zmienna. Zmienna ma być weryfikowana, gdy ma co najmniej jedną parę nieznaną, a pary mogą być nieznane dla jednego celu i znane dla drugiego. Algorytm z f3 pozwalał wtedy czytać f1 z pamięci, choć `_compute` dla f2 właśnie ocenił te same genotypy. Przykład na kodzie v005: r1 = +1 z pamięci, r2 = +1, **ruch przyjęty**, a prawdziwe f1 pogarsza się z 0 na 1. W v005 ten stan nie istnieje, bo `verify` jest jedną flagą na oba cele (`elympus.py:176, 206`).

**Algorytm każdej opcji.** Wejście: (x, g, v), flaga wywołania `call` z harmonogramu 1/x, zbiory U₁, U₂ zmiennych z parą nieznaną dla f1 i f2. Kandydaci niepoprawni są pomijani jak w G1-O3.

| Krok | (a) wspólnie | (b) per (zmienna, cel) + świeży odczyt | (c) per (zmienna, cel) |
|---|---|---|---|
| Flagi | v₁ = v₂ = `call` ∧ g ∈ U₁ ∪ U₂ | v_c = `call` ∧ g ∈ U_c | jak (b) |
| Pominięcie f1 | gdy ¬v₁ ∧ ¬v₂, wpis f2 trafia, r2 < 0 | to samo | to samo |
| v₁ = v₂ | kolejność v005: f1, potem f2 | kolejność v005 | kolejność v005 |
| v₁ ≠ v₂ | nie występuje | cel weryfikowany: `_pc_gen` z weryfikacją. **Drugi cel: znak z właśnie policzonych wartości**, bez RLL i bez nowego wpisu | cel weryfikowany z `_compute`, drugi z pamięci |
| Remis / brak wpisu | jak v005 i G1-O3 | jak v005 i G1-O3 | jak v005 i G1-O3 |

**W dla każdej opcji.** Wspólne: W(i)–(iv) z R2-D7.
- **(a):** obie flagi są zawsze równe; przy U₁ = U₂ historia jest równa (b).
- **(b):** świeży odczyt nie zwiększa liczby ewaluacji; drugi cel nie dostaje RLL ani wpisu; przy v₁ ≠ v₂ przyjęty ruch ma znaki równe prawdziwym wartościom obu celów. Na syntetyku wszystkie **32 197** świeżych odczytów dotyczyły genotypów już ocenionych [RACHUNEK L2].
- **(c):** log liczy ruchy przyjęte przy nieaktualnej wartości; W nie może obiecywać, że ruch dominuje.

**Wyniki** [RACHUNEK L2: syntetyk, b = 100, 24 krajobrazy × 10 seedów na wiersz, seed 20261122]. u = odsetek par nieznanych. HV to tylko orientacja; różnice są małe i bez testu.

| f2 | u | Opcja | Ruchy przyjęte | w tym niedominujące | Wywołania RLL | Pominięcia bez trafienia f1 | HV |
|---|---|---|---|---|---|---|---|
| addytywne | 0,1 | (a) | 9,83 | 0,004 | 0,96 | 8,00 | 0,884 |
| | | (b) | 9,97 | 0,008 | 0,64 | 8,03 | 0,887 |
| | | (c) | 9,97 | 0,008 | 0,64 | 8,07 | 0,887 |
| epistatyczne | 0,1 | (a) | 8,45 | 0,008 | 0,85 | 1,98 | 0,876 |
| | | (b) | 8,50 | 0,008 | 0,63 | 1,96 | 0,877 |
| | | (c) | 8,50 | 0,017 | 0,62 | 1,94 | 0,877 |

Przy u = 0,5 trzy opcje różnią się o ≤ 0,02 wywołania RLL, a ruchów niedominujących jest 0.

**Opcje.**

| Opcja | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|
| (a) | G1-V10, G1-T7, karta NKG-1/x | 0 ewaluacji porównania; więcej RLL (+0,2 do +0,3 wywołania na run) | **weryfikuje i może dodać krawędź dla celu, którego wszystkie pary zmiennej są znane jako niezależne**, wbrew treści bazy |
| **(b)** | jw. | 0 ewaluacji, RLL jak (c) | cel z odczytem świeżym nie wykrywa własnej brakującej zależności w tym kroku |
| (c) | jw. + ujawnienie | 0 | przyjmuje ruchy niedominujące, choć poprawna wartość była już opłacona |

- **Literatura:** brak źródła. eLyMPuS ma jedną flagę weryfikacji na wywołanie (`elympus.py:176, 206`), a dwucelowy zakres per zmienna jest naszą adaptacją.
- **Zależność:** b).
- **Rekomendacja: (b).** Usuwa błąd z punktu 10a tam, gdzie wartość jest już opłacona, i nie narusza wiedzy o niezależności drugiego celu. Różni się od rekomendacji kontroli, która wybrała (a), bo (a) wymusza RLL także dla celu z parami znanymi.

**Zarzuty.** (1) *„(a) jest prostsze.”* Tak, ale jego prostota polega na zignorowaniu bazy dla jednego celu. (2) *„Różnice 0,004–0,009 ruchu na run są pomijalne.”* Na syntetyku tak. Błąd logiki nie zależy od częstości, a poprawka nic nie kosztuje. (3) *„(b) ukrywa błąd w drugim celu.”* W tym kroku odpowiedź jest prawdziwa, a brakującą zależność wykryje późniejsza weryfikacja tego celu, jeśli zmienna należy do U dla tego celu.

### A3. Transfer q przy progu k ≥ 3 (S2)

**Kontekst.** Przy |P⁺| = 15 (NB201) q = 5, 10 i 20 dają to samo k = 3, więc remis wybiera q = 5. Na NHB (28 par) q = 5 daje k = 3, a q = 20 dałoby k = 6. O liczbie krawędzi na NHB decydowałaby więc reguła remisu, nie dane. Dla II-Plus liczymy od P⁺ wśród 28 par (R2-P20).

**Plateau** = wszystkie q z siatki selekcji dające tę samą parę (k_f1, k_f2) na NB201, bo jedno q\* działa osobno na ranking f1 i f2 (S8).

**Liczba krawędzi na 28 parach** [RACHUNEK Q, arytmetyka dokładna, bez danych]. Dla q > 0: k(q, P) = max(⌈q·P/100⌉, min(3, P)).

| \|P⁺\| NB201 (f1 = f2) | Wybrane q\* | k na NB201 | Plateau | Najmniejsze q (dziś) | **Największe q (a)** | Udział k\*/\|P⁺\| (b) | Bez progu (c) |
|---|---|---|---|---|---|---|---|
| 15 | 5 / 10 / 20 | 3 | {5, 10, 20} | 3 | **6** | 6 | 2 / 3 / 6 |
| 15 | 30 | 5 | {30} | 9 | **9** | 9 | 9 |
| 15 | 50 | 8 | {50} | 14 | **14** | 15 | 14 |
| 15 | 75 | 12 | {75} | 21 | **21** | 22 | 21 |
| 12 | 5 / 10 / 20 | 3 | {5, 10, 20} | 3 | **6** | 7 | 2 / 3 / 6 |
| 8 | 5 / 10 / 20 / 30 | 3 | {5, 10, 20, 30} | 3 | **9** | 11 | 2 / 3 / 6 / 9 |

Próg zmniejsza liczbę różnych punktów siatki NB201 z 6 do 4 przy |P⁺| = 15 i 12, a do 3 przy |P⁺| = 8.

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a)** | Selekcja jak dotąd (remis → mniejsze q). **Na NHB i II-Plus przenosić największe q z plateau** | G1-O11, O13, R2-D21 | 0 | przy małym \|P⁺\| plateau jest szerokie, więc transfer daje dużo krawędzi (9 z 28 przy \|P⁺\| = 8) |
| (b) | Przenosić udział k\*/\|P⁺\| osobno dla f1 i f2 | G1-O11, O13; k poza siatką | 0 | zaokrąglenie to nowa reguła; przy f1 ≠ f2 dwa różne udziały |
| (c) | Bez progu (R2-D21 (a)) | R2-D21 | 0 | k\* ≤ 3 w 33/48, a grafy prawie puste |

Ta sama reguła obowiązuje dla q_r\* grafu losowego, bo NHB bierze je z NB201 tak samo jak q\* (R2-D20).

- **W:** q_transfer = max{q : (k_f1(q), k_f2(q)) = (k_f1(q\*), k_f2(q\*))}, osobno dla q\* i q_r\*; q_transfer ≥ q wybranego; deterministyczne; zapisane w hashu G6b.
- **Literatura:** brak źródła. G1-O11 i O13 mówią tylko, że q pochodzi z NB201.
- **Zależność:** R2-D21 (b). Przy R2-D21 (a) sprawa znika.
- **Rekomendacja: (a).** Wszystkie q z plateau są na NB201 nieodróżnialne, a największe nie zawęża grafu na NHB bez podstawy w danych. Reguła jest jednoznaczna i pozostaje na siatce.

**Zarzuty.** (1) *„Największe q też jest arbitralne.”* Tak, ale jest stałą ustaloną przed danymi. Krzywa P4 na NHB pokazuje skutek każdego q. (2) *„Czemu nie udział?”* Daje podobne k (6 vs 6, 7 vs 6, 11 vs 9), ale wychodzi poza siatkę i wymaga reguły zaokrąglania. (3) *„Więcej krawędzi to przewaga wiedzy.”* Liczba krawędzi nie przesądza kierunku efektu, a graf losowy na NHB dostaje tę samą regułę transferu.

### A4. Moment liczenia baz JAHS i FCNet (S5)

**Kontekst.** P7 przenosiło `rej:61` na „po G4, przed G6a”, a `plan:35` i `rej:159` też mają pomiar przed G6. R2-D4 liczy bazy CPU **po** G6a. JAHS i FCNet są w foldach jednocześnie źródłami i celami (`rej:177-180`), więc baza liczona przed zamrożeniem procedury to czytanie instancji docelowych innych foldów przed G6a.

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a)** | **Bazy JAHS i FCNet po G6a.** Przed G6a tylko NB201 cifar100 / ImageNet16-120 (kalibracja n, R2-D18) | P7, `plan:35`, `rej:61, 159` | JAHS ≈ 0,13 worker-h; FCNet: NIESPRAWDZONE, odczyt z tablicy | błąd procedury wykryty po G6a jest odstępstwem |
| (b) | Bazy przed G6a jako wyjątek z `plan:35` | R2-D4, R2-D5 | jw. | D z instancji docelowych innych foldów jest znane przed zamrożeniem procedury |

- **W:** manifest pomiaru ma czas późniejszy niż hash G6a; przed G6a skrypt odmawia odczytu JAHS i FCNet.
- **Literatura:** brak bezpośredniego źródła.
- **Zależność:** R2-D4, R2-D5.
- **Rekomendacja: (a).** Jest jedyną opcją spełniającą R2-D5 bez wyjątku. Ryzyko błędu ogranicza pilotaż skryptu na NB201 przed G6a.

**Zarzuty.** (1) *„Plan pozwalał na te pomiary.”* Tak, ale wyjątek powstał, zanim wykazano, że JAHS i FCNet są też celami. (2) *„Po G6a nie poprawicie błędu.”* Poprawimy jako jawne odstępstwo. (3) *„NB201 nie wykryje błędów JAHS.”* Części nie wykryje; każdy taki błąd idzie drogą R2-D19.

### A5. Pilotaż treningów GPU (S6)

**Kontekst.** `f3:294` umieszczał pilotaż przed G6a, a `plan:35` mówi „Treningi GPU — po G6”. G1-O4 przewiduje „pilotaż kilku treningów przed startem”, ale bez miejsca względem G6. n jest zamrożone w G6a i wyznacza liczbę treningów, więc czas treningu przed G6a daje realny koszt tej decyzji. Na NHB **czas treningu jest też f2** (G1-V13), więc nawet odczyt czasu dotyka wielkości, z której powstaje baza f2.

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a)** | **Jawny wyjątek przed G6a: 8 treningów (liczba = nasz wybór), odczytywany wyłącznie czas.** Konteksty z osobnego strumienia, poza listą bazy. Na wyjście: tylko łączny i średni czas oraz liczba awarii. Dokładności ani czasy per konfiguracja nie są oglądane, a surowy log idzie do pliku objętego hashem | G1-O4, `plan:35` (wyjątek), P11 | ≈ 0,16–0,38 GPU-h [SZACUNEK z 136–313 GPU-h / 6 672 treningów]; RTX 4090: NIESPRAWDZONE | średni czas zdradza skalę f2 źródła |
| (b) | Pilotaż po G6a | bez zmian G1-O4 | jw. | n jest już zamrożone; za wysoki koszt oznacza odstępstwo |
| (c) | Bez pilotażu | G1-O4 | 0 | koszt 136–313 GPU-h zostaje szacunkiem do startu |

**Reguła wyniku, ustalona przed pomiarem.** Pilotaż nie zmienia n automatycznie, bo n wynika z kalibracji G1-V15 (R2-D5). Jeśli prognoza przekroczy budżet autora, autor decyduje jawnie przed G6a, a zmiana trafia do P11.

- **W:** konteksty pilotażu są rozłączne z kontekstami bazy; plik wynikowy zawiera tylko pola czasu i awarii; żaden trening pilotażu nie wchodzi do bazy.
- **Literatura:** brak.
- **Zależność:** R2-D4. Uruchomienie wymaga osobnego polecenia autora i podania kosztu.
- **Rekomendacja: (a).** Koszt poznajemy przed zamrożeniem n, a odczyt ogranicza się do agregatu czasu z danych źródłowych.

**Zarzuty.** (1) *„Czas to f2, więc to wyciek.”* To źródło CIFAR-100, nie instancja docelowa, i tylko agregat poza bazą. Wpływ ujawniamy w P11. (2) *„8 treningów to mało.”* Wystarcza do rzędu wielkości kosztu, nie do bazy. (3) *„Autor może zmienić n po pilotażu.”* Tak, ale jawnie, przed G6a i bez oglądania jakości.

### A7. Oracle KG na II-Plus: 28 czy 66 par (punkt 4)

**Kontekst.** Oracle = baza mierzona tą samą procedurą na instancji docelowej, przy q\* (G1-O10), i mierzy stratę na transferze. KG na II-Plus zna tylko 28 par wspólnych z NHB-II, a 38 par z nowymi HP jest „nieznanych” (G1-O12).

**Liczba zapytań** [RACHUNEK z `rej:120`]: 417 na kontekst i seed dla 28 par oraz 417 + 307 = 724 dla 66 par. Przy n = 8: 3 336 vs 5 792 na seed, a przy s = 2: 6 672 vs 11 584. **Czas: NIESPRAWDZONE**, bo adaptera II-Plus i pomiaru N-4 jeszcze nie ma. Czy surogat wymaga więcej niż jednego seeda: NIESPRAWDZONE.

| Opcja | Co mierzy | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a) 28 par** | stratę na transferze przy tym samym zakresie wiedzy co KG | G1-O10 (dopisek), R2-D3 | 3 336 zapytań na seed; czas NIESPRAWDZONE | nie mówi, ile daje wiedza o 38 parach |
| (b) 66 par | transfer **i** brak pokrycia naraz | G1-O10, G1-O13 (mianownik) | 5 792 zapytań na seed; czas NIESPRAWDZONE | KG vs oracle miesza dwa źródła straty |
| (c) oba | oba efekty osobno | jw., +1 ramię, +60 runów na II-Plus | 9 128 zapytań na seed; czas NIESPRAWDZONE | więcej ramion dla przestrzeni bez H1–H3 |

- **W:** zbiór par oracle = zbiór par KG na II-Plus; q liczone od P⁺ wśród 28 par.
- **Literatura:** brak bezpośredniego źródła.
- **Zależność:** N-2, N-4, a), b).
- **Rekomendacja: (a).** Zachowuje znaczenie oracle z G1-O10 („strata na transferze”) i ten sam mianownik co G1-O13.

**Zarzuty.** (1) *„Oracle powinien być sufitem.”* Pełny graf jest osobnym punktem siatki, a G1-O10 definiuje oracle jako górną granicę transferu. (2) *„38 par pominięto.”* Ujawnia to już G1-O12. (3) *„Koszt nieznany.”* Tak, poda go N-4 przed uruchomieniem.

### A8. Seedy 62–91 na NB201 (punkt 3 kontroli)

**Kontekst.** R2-D6 proponowało cele kanoniczne na źródłach NB201 z seedów 62–91. **To nowe runy**, bo te instancje nie mają rekordów v005. Nie obejmuje ich wyjątek „rekordy v005” z `CLAUDE.md`, a `rej:95` mówi o seedach deweloperskich „nigdy 62–121”. To decyzja o seedach, nie poprawka porządkowa. Kod potwierdza, że seed ma znaczenie: pierwszy genotyp kanonicznego P3 i P3-eLyMPuS jest równy w 200/200 seedów (kontrola, punkt 3).

W `implementation/experiments/configs/` występują zakresy 1–30, 31–60, 62–91, 92–121 oraz seed 61. Zakres **182–211** nie występuje tam ani w planach [SPR, wyszukanie po wartościach; rekordów runów nie czytałem].

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | 62–91 z **jawnym wyjątkiem**: „cele kanoniczne na źródłach NB201, nie ramiona” | `CLAUDE.md` (Bieżąca wersja), `rej:95`, R2-D6 | ≤ 0,01 worker-h | ta sama etykieta seedów dla rekordów v005 i nowych runów |
| **(b)** | **Nowy zakres 182–211 tylko dla celów NB201** | `CLAUDE.md` (nowa pula), G1-V2, R2-D6; `rej:95` bez zmian | ≤ 0,01 worker-h | jedna pula więcej |
| (c) | Seedy 1–30 (propozycja fixes-2) | R2-D6 | ≤ 0,01 worker-h | te same seedy co selekcja q\* na tych instancjach |

**Osobna uwaga: II-Plus.** N-5 (`plan:115`) uruchamia baseline'y na seedach 62–91 w nowym run roocie. Plan to dopuszcza, ale wyjątek w `CLAUDE.md` mówi tylko o rekordach v005. Przy każdej opcji potrzebne jest jedno zdanie: „baseline'y N-5 na II-Plus to nowe runy na seedach 62–91”.

- **W:** seedy celów NB201 są rozłączne z 1–60, 62–121 i 122–181; hash celów w G6a (S7).
- **Literatura:** brak.
- **Zależność:** R2-D6, R2-D10.
- **Rekomendacja: (b).** Nie wymaga wyjątku od `rej:95` i nie myli nowych runów z rekordami v005, za ten sam koszt.

**Zarzuty.** (1) *„Inne seedy celów niż na JAHS / FCNet.”* Tam są rekordy v005, a na źródłach NB201 ich nie ma. Etykieta seeda nie zmienia procedury. (2) *„Nowa pula to komplikacja.”* Jedna linia w `CLAUDE.md`, a znika wyjątek. (3) *„Czy 182–211 były używane?”* Nie ma ich w konfiguracjach ani planach, a manifest G6a to zapisze.

### A9. Co artykuł twierdzi, jeśli H1 wyjdzie na korzyść NKG, a H3 na korzyść braku grafu

**Kontekst.** Pytanie v006 brzmi: czy wiedza dziedzinowa ratuje P3-eLyMPuS przy b ≤ 100 (`plan`, „Cel”). Rozważany wynik: **NKG-zamknięty jest istotnie szybszy od V0 (H1), a kontrola q = 0 jest istotnie szybsza od NKG (H3)**. Syntetyk pokazuje, że ten układ jest możliwy (q = 0 lepsze w 41/48 krajobrazów). Nie jest to przewidywanie dla benchmarków, a tekst poniżej dotyczy tylko sytuacji, w której taki wynik wystąpi.

**Czego ten wynik nie dowodzi [WNIOSEK].**
- **Że brak grafu jest szybszy od V0.** Nie ma takiego testu, a δ nie jest przechodnie, więc nie wynika to z H1 i H3.
- **Że oszczędność daje wyłączenie weryfikacji.** q = 0 różni się od V0 wiedzą, weryfikacją i regułą „VIG pusty”.
- **Że wiedza dziedzinowa szkodzi ogólnie.** Wniosek dotyczy badanych przestrzeni, tej bazy, reguły q\* i b ≤ 100.

**Teza, tytułowy wkład i zakres dla każdego wyniku H2** (zdania do prerejestracji).

| H2 (NKG vs graf losowy) | Teza artykułu | Tytułowy wkład | Zakres wniosku |
|---|---|---|---|
| **NKG szybszy** | Treść grafu pomaga względem grafu losowego tej samej klasy, ale P3-eLyMPuS bez grafu i bez weryfikacji jest szybszy od grafu z bazy | Pomiar granicy użyteczności wiedzy dziedzinowej: treść grafu ma efekt, a użycie grafu nie daje przewagi nad brakiem grafu | 9 badanych przestrzeni, b ≤ 100; uogólnienie to ekstrapolacja |
| **nieodrzucona** | Pakiet NKG oszczędza względem V0. Wkładu treści grafu nie wykazano (to nie dowód jego braku), a brak grafu jest szybszy od grafu | Wynik negatywny dla tezy o transferze struktury przy małym budżecie | jw., z mocą H2 z A1 przy raportowanym ρ |
| **NKG wolniejszy** | Pakiet oszczędza względem V0, ale baza działa gorzej od obu kontroli | Wynik negatywny: ta baza nie niesie użytecznej informacji o niezależności | jw.; najpierw sprawdzić ranking i log (`CLAUDE.md` §3, kontrole mechanizmu) |

We wszystkich trzech wierszach tytuł ani abstrakt **nie mogą** mówić, że wiedza dziedzinowa przyspiesza P3-eLyMPuS. Ostateczny tytuł zostaje decyzją A.2 po G8 (`plan:67`).

**Opcje.**

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a)** | **Rdzeń artykułu = badanie empiryczne P3 (jak w „Cel”), v006 w tekście głównym jako wynik wyznaczający granicę.** Zdania z tabeli idą do prerejestracji. q = 0 vs V0 tylko opisowo (δ, CI) | G1-V20, tabela R2-D1, A.2 | 0 | recenzent zapyta o q = 0 vs V0, a odpowiedź będzie tylko opisowa |
| (b) | Jak (a) + **H4: q = 0 vs V0** w rodzinie Holma {H2, H3, H4} po bramce H1 | zmienia rodzinę z R2-D1 | 0 runów | zmienia rodzinę wskazaną przez autora; mimo H4 przyczyna zostaje nierozdzielona |
| (c) | v006 tylko w suplemencie | A.2, tor P | 0 | traci główne nowe pytanie wersji |

**Skutek opcji (b) dla mocy H2** [RACHUNEK H4, T-δ, 10 000 powtórzeń, δ₁ = 0,20]. Gdy q = 0 wyraźnie bije V0, H4 odpada w pierwszym kroku Holma i moc H2 jest taka sama jak w rodzinie dwuelementowej: np. δ₂ = 0,04, δ₃ = −0,33 daje 0,210 / 0,333 / 0,769 przy ρ = 0 / 0,5 / 0,85 w obu rodzinach. Przypadku, gdy H4 jest bliskie zera, nie liczyłem; wtedy pierwszy próg spada z α/2 do α/3.

Tryb „model separowalny na start” jako metoda to pomysł następnej wersji (`v007-ideas.md`, §7), więc przebudowa artykułu wokół niego nie jest opcją v006.

- **W:** skrypt raportu wybiera zdanie z tabeli wyłącznie z werdyktów H1–H3; dla q = 0 vs V0 przy opcji (a) nie zwraca p-value.
- **Literatura:** Holm i procedura bramkowa: wymagają PDF-u.
- **Zależność:** A1, R2-D1, R2-D2, R2-D21, pytania a–d.
- **Rekomendacja: (a).** Trzyma wniosek na poziomie tego, co testujemy, i zachowuje rodzinę wskazaną przez autora. Jeśli autor chce móc twierdzić, że brak grafu bije V0, musi wybrać (b) przed G6a.

**Zarzuty.** (1) *„To wynik negatywny, po co go publikować?”* Mierzy granicę stosowalności i jest ustalony przed danymi, więc nie jest raportowaniem selektywnym. (2) *„Kontrola q = 0 to właściwa metoda, a nie kontrola.”* Możliwe, ale v006 nie projektuje jej jako metody, a jej przewagę nad V0 trzeba by testować (opcja b). (3) *„Tytuł i tak będzie sugerował wiedzę.”* Dlatego zakaz sformułowania jest zapisany przed danymi, a tytuł zapada po G8.

## 5. Wspólne przyczyny i kolejność wdrażania

**Wspólne przyczyny.**
1. **Skutki decyzji liczono osobno.** D8 + D13 dały G = ∅ na II-Plus, a D19 + D4 uczyniły q = 0 kandydatem. Naprawa u źródła: R2-D1–D3, D20, D21, A3 oraz tabela w §6.
2. **Pojęcie „dane źródłowe” obejmuje instancje docelowe innych foldów.** Naprawa: R2-D5, A4.
3. **Etap G6 łączy zamrożenie procedury i zamrożenie danych.** Naprawa: R2-D4.
4. **Stałe zostawione na później.** Naprawa: R2-D12, D13, D21.
5. **Test założył niezależność, a projekt dzieli seedy.** Naprawa: A1.

**Próba obalenia rekomendacji.**
- **Nie przetrwało:** „hipoteza główna = graf vs losowy” (R2-D1 (b)); pilotaż na wszystkich źródłach (R2-D5); licznik leniwej dominacji z fixes-2 i licznik per zmienna z f3 (R2-D7); zdanie „żadna decyzja nie stoi na m1 / m4” (R2-P12); van Elteren przy wspólnych seedach (A1); permutacja jako test δ = 0 przy różnym rozrzucie (A1); weryfikacja „wspólnie dla obu celów” (A2).
- **Przetrwało częściowo:** wykluczenie q = 0 usuwa degenerację, ale selekcja idzie ku najmniejszym grafom (R2-D21). Próg k ≥ 3 tego nie leczy, tylko ogranicza.
- **Sprawdzone po poprawkach:** Holm trzyma FWER także przy wspólnych seedach (maks. 0,053 w 20 układach). Zależność „Y przed G6a” wymusza cele NB201 i ich hash w G6a (S7).

## 6. Spójność po wdrożeniu wszystkich rekomendacji

**Zmienione ID:** G1-T3, T6, V1, V2, V4, V7, V9, V10, V12 (treść bez zmian, nowe ramię), V13, V14, V17, V19 (odsyłacz), O1, O2, O4 (znaczenie „po G6”, wyjątek A5), O10 (dopisek A7), O11, O13 (A3, R2-P20), O14, kroki 3, 5, 10, 11, D7-2, Z-7. **Nowy wpis: G1-V20. Nowa pula seedów celów NB201 (A8).**

**Ramiona (12):** V0, V0-v005-order, KG, NKG-zamknięty, kontrola q = 0, NKG-1/x, losowa(q\*), słaba, zła, losowy(q_r\*), oracle KG, oracle NKG-zamknięty. Na II-Plus 4: V0, KG, NKG-1/x, oracle KG. **Krzywa P4 na II-Plus tylko dla KG**, bo NKG-zamknięty tam nie biegnie (R2-P21).

**Seedy.** Selekcja 1–30; pilotaże, w tym Y, 31–60; cele kanoniczne z rekordów v005 62–91; **cele NB201 182–211 (A8)**; ramiona testowe 122–181; krzywe P4 122–151 (podzbiór testowych, po G6b, bez wpływu na q\*).

| Liczba | f3 | Ta wersja | Rachunek |
|---|---|---|---|
| Runy główne | 6 720 | **6 720** (6 180, gdy q_r\* = q\* we wszystkich foldach) | 12 × 9 × 60 + 4 × 60 |
| Selekcja q\* i q_r\* | 7 200 runów | **≤ 7 200** | 2 × 20 × 6 × 30; punkty o tym samym k mogą dzielić runy |
| Krzywe P4 | — | **3 240 + II-Plus 180** | KG + NKG × 6 q × 9 przestrzeni × 30 seedów; KG × 6 q × 30 |
| Warstwy H1, H2, H3 / TOST KG | 9 / 10 | **9 / 10** | — |
| MDE H1, 80 %, dwustronnie | 0,099 | **T-δ: 0,099 / 0,072 / 0,056 / 0,042** przy ρ = 0 / 0,5 / 0,7 / 0,85. Van Elteren: 0,099 / 0,090 / 0,085 / 0,080 | A1 |
| Ramiona, 9 przestrzeni | 8,89 | **8,89** | 12 × 6,67 / 9 |
| Selekcja q\* i q_r\* | 1,19 | **1,19–1,92** | kontrola, punkt 11 |
| Krzywe P4 | ≤ 0,8 | **0,59–0,96** | bez II-Plus |
| Pomiar cieniowy JAHS | 2,73 | **2,73** [SZACUNEK] | R2-D11, proxy u = 10 % |
| Baza JAHS; cele NB201 i Y | 0,15 | **0,15** | 0,13 + 0,02 |
| Pilotaż s na NB201 | poza sumą | **0,08** | 150 + 150 s |
| **Tor G bez awarii, bez II-Plus** | ≈ 13,8 | **≈ 13,6–14,7 worker-h** | zegar ≈ 2,3–2,5 h przy 6 workerach; 1,9–2,1 % z 701,6 h |
| Pilotaż czasu GPU (A5) | — | **≈ 0,16–0,38 GPU-h** [SZACUNEK] | 8 treningów |
| Oracle KG na II-Plus (A7) | NIESPRAWDZONE | **3 336 zapytań na seed**, czas NIESPRAWDZONE | 417 × 8 |
| Ryzyko awarii mostu JAHS | do ≈ +29 h | proporcjonalnie więcej: NIESPRAWDZONE | `plan:46` |
| GPU (n = 8, s = 2) | 136–313 GPU-h | **bez zmian**; n zamrożone w G6a | [SZACUNEK], czas na RTX 4090 NIESPRAWDZONY |

Można pominąć, ze stratą: V0-v005-order (0,74, kontrola R2-D8), selekcję i ramię q_r\* (≈ 1,55–1,92, zgodność H2 z §3), pomiar cieniowy na JAHS (≈ 2,73, trafność na JAHS). Powtórka baseline'ów v005 i treningów G1-15 nie jest potrzebna.

**Sprawdzenie spójności rekomendacji.**

| Para | Wynik |
|---|---|
| R2-D1 ↔ D3 | H1–H3 na 9 warstwach; II-Plus bez ramion NKG-zamkniętego |
| R2-D1 ↔ D20 | H2 używa losowy(q_r\*); „losowa” z G1-V7 opisowo |
| R2-D1, D9, D10, D16 ↔ A1 | Wszystkie testy na parach seedów; TOST i przedziały z bootstrapem wspólnym; porównania z v005 niesparowane |
| R2-D2 ↔ D12 ↔ D21 ↔ A3 | Selekcja po {5, …, 75}; dla q = 0: k = 0; próg tylko dla q > 0; transfer = największe q z plateau |
| R2-D4 ↔ D10 ↔ D6 ↔ A8 | n, Y i cele NB201 w G6a; bazy, q\*, q_r\*, cele II-Plus w G6b |
| R2-D5 ↔ A4, A5 | Przed G6a tylko NB201 źródłowy oraz agregat czasu z pilotażu GPU; pilotaż nie zmienia n automatycznie |
| R2-D7 ↔ A2 ↔ D11 | Pominięcie tylko bez weryfikacji; świeży odczyt, pomiar cieniowy i `virtual` nie zmieniają budżetu ani historii (osobne W) |
| R2-D13 ↔ D4 | P4 po G6b; q\* w hashu wcześniej |
| A3 ↔ A7 | Mianownik II-Plus = P⁺ wśród 28 par dla KG i oracle |
| A9 ↔ R2-D1 | Teza z tabeli A9 jest zgodna z komórkami H3 „NKG wolniejszy” w R2-D1 |

Sprzeczności między rekomendacjami: §9.4. Ten sam przegląd był już raz błędny, więc niezależna kontrola przed G6a pozostaje uzasadniona.

**Pozostają [otwarte]:** wszystkie R2-D1–D21, R2-P1–P21 i A1–A9; plan przy (b-1) z pilotażem s; PAR2 / PAR10; PDF-y i wpisy z §3.2; PDF-y van Elterena, Romano, Holma, Cliffa i źródło T-δ; odpowiedzi a–d.

## 7. Wpisy proponowane do `v007-ideas.md`

| Data | Pomysł | Skąd |
|---|---|---|
| 2026-11-22 | Wariant „model separowalny na start” (G = ∅, bez weryfikacji) jako tani tryb P3-eLyMPuS przy b ≤ 100, z przełączeniem na weryfikację po wyczerpaniu ruchów | R2-D1, rachunek A (δ = +0,518 vs V0 na syntetyku) |
| 2026-11-22 | Wpisy częściowe eLyMPuS: liczyć tylko wartości potrzebne do porównania | R2-D7 (b) |
| 2026-11-22 | Test „graf vs losowy” z mocą na δ ≈ 0,04 (≈ 70–370 seedów na ramię, zależnie od ρ; A1) | R2-D1 |
| 2026-11-22 | Reguła wyboru q bez strojenia na benchmarku albo selekcja po zysku nad grafem losowym tej samej gęstości | R2-D2 (c), R2-D21 |

## 8. Czego nie sprawdziłem i dlaczego

- **Efekty na prawdziwych przestrzeniach:** NIESPRAWDZONE. Wszystkie rachunki to funkcje syntetyczne albo model normalny; nowe spojrzenie na instancje docelowe jest zabronione, a kodu v006 jeszcze nie ma.
- **`m1` i `m4` z r1:** celowo nieuruchomione (R2-D5). Zysk 0 na JAHS potwierdziłem dowodem i kodem na syntetycznym f2, a zależność δ od modelu cenzury wynika z konstrukcji modeli.
- **Dowód braku cyklu przy G1-O3:** nie mam go. Mam 0 cykli w 62 800 wywołaniach (1 080 runów, 36 krajobrazów).
- **Kontrola błędu kierunku przy μ₁ > 0:** tylko numerycznie (R2-D1).
- **T-δ:** wzór jest moim wyprowadzeniem, a rozkład normalny przybliżeniem. Sprawdzony na siatce syntetycznej; źródła w repozytorium brak.
- **Wariant permutacyjny T-δ:** nie liczyłem. T-δ używa rozkładu normalnego.
- **Licznik per kandydat:** działa w symulacji, ale średnia oszczędność 28,1 pochodzi z licznika per zmienna z f3.
- **Strona Noska w PNAS:** NIESPRAWDZONA; cytat sprawdzony w manuskrypcie.
- **Koszt NHB-II-Plus, oracle na II-Plus, koszt bazy FCNet, czas treningu na RTX 4090, zimny start mostu, faktyczny udział par nieznanych w NKG-1/x:** NIESPRAWDZONE; wymagają adaptera, pilotażu lub kodu v006.
- **Wagi f2 na JAHS:** wziąłem z `v006-g0-literature.md:124` i F-5; tablicy `jahs_param_counts.json` nie otwierałem (wartości instancji docelowych).
- **PDF-y:** COCO, van Elteren, Romano, Bartz-Beielstein, Nosek, Holm, Cliff: brak w `notes/articles` (wyszukanie po nazwie pliku). Nosek nie ma też wpisu w `refs.bib`.
- **Cytaty sprawdzone w PDF-ach:** noisedpx s. 4, Hauschild s. 14, Kitchenham s. 28, Bartz s. 22, COCO s. 7, Nosek s. 9 manuskryptu. Pozostałe cytaty z r1, r2 i fixes-2 przyjąłem bez ponownego sprawdzenia.
- **Pełna lektura:** nie czytałem w całości `chapters/`, `run_pipeline.py`, substratów, `v005-audit-cards.md` ani wszystkich plików `v006-g0-*`.
- **Odpowiedzi a–d:** brak; zależności oznaczone przy decyzjach.

## 9. Podsumowanie końcowe

### 9.1 Zmiany względem f3

| Źródło | Zmiana | Gdzie |
|---|---|---|
| Punkt 1 | Pilotaż s ≈ 0,08 worker-h zamiast ≈ 0,3; G1-V9 i kappa nie zmieniają decyzji | R2-D5, D4 |
| Punkt 2 | Własność W dla selekcji bez oglądania logu | R2-D4 |
| Punkt 4 | Redukcja z 12 ramion; krzywa P4 na II-Plus tylko dla KG | R2-D3, R2-P21, §6 |
| Punkt 5 | k na II-Plus od P⁺ wśród 28 par | R2-P20 |
| Punkt 6 | Usunięte tezy o przyczynie oszczędności | R2-D1, §3.1 |
| Punkt 7 | Zależność δ od modelu cenzury z konstrukcji, bez m4 | tabela r1 #10, R2-D10 |
| Punkt 9 | FWER kierunkowy: dowód dla μ₁ ≤ 0, wynik numeryczny dla μ₁ > 0 | R2-D1 |
| Punkt 10b | Licznik per kandydat; poprawione W(i) | R2-D7 |
| Punkt 11 | Koszt ≈ 13,6–14,7 worker-h | §1, §6 |
| S3 | Dla q = 0: k = 0 | R2-D12, D21 |
| S4 | Selekcja q_r\* czyta z bazy tylko \|P⁺\| | R2-D20 |
| S7 | Hash Y i celów NB201 w G6a | R2-D4, D6 |
| S8 | Jedno q\* na fold, stosowane osobno do f1 i f2 | R2-P14, D2 |
| S9 | Reguła wyniku dla G1-V9 | R2-D4, D5 |
| S10 | W(i) obejmuje weryfikację i wpisy częściowe | R2-D7 |
| Cytaty | Nosek, COCO i Bartz z cytatem dosłownym; osobny wpis COCO | §3.2, R2-P9, P19 |
| Polecenie autora | Nowe decyzje A1–A5, A7–A9 | §4A |
| Własne | Zmiany `f0:600, 601, 603`; `rej:161` (kappa); TOST liczony dla 10 warstw; reguła pary z nieudanym runem | §3.1, R2-P22, A1 |

### 9.2 Ramiona, runy i koszt

**12 ramion, 6 720 runów głównych, ≤ 7 200 runów selekcji, 3 420 runów krzywych P4.** Koszt toru G bez awarii i bez II-Plus to **≈ 13,6–14,7 worker-h** (przedział bez zmian względem kontroli), czyli ≈ 2,3–2,5 h przy 6 workerach i 1,9–2,1 % z 701,6 h. Rekomendacje A1–A9 dodają 0 worker-h CPU. Osobno: pilotaż GPU ≈ 0,16–0,38 GPU-h [SZACUNEK], treningi 136–313 GPU-h [SZACUNEK], II-Plus i oracle: NIESPRAWDZONE.

### 9.3 Kolejność decyzji

1. **R2-P1** (odsyłacz wskazuje nieistniejący plik).
2. **R2-D5, A4** (granica danych), potem **A8** (seedy celów).
3. **R2-D3, A7** (II-Plus), **R2-D2, D21, A3, D12** (q i stałe grafu).
4. **A1**, potem **R2-D20, D1, D9** (test, komparatory, hipotezy).
5. **A9** (teza dla wyniku H1 + / H3 − ); wymaga A1 i R2-D1.
6. **A5, R2-D4, D6, D10, D13** (kolejność, pilotaż, cele, margines, seedy).
7. **A2, R2-D7, D8, D11, D14, D15** (mechanizm i koszty).
8. **R2-D16–D19**, potem pozostałe R2-Pn i §3.1.

Zamknięcie G1 blokuje: R2-D1–D6, D21, A1, A4, A8 i A9. A2 blokuje kartę NKG-1/x, A3 kartę NHB i II-Plus, A5 start treningów, a A7 kartę oracle.

### 9.4 Sprzeczności między rekomendacjami

Sprzeczności logicznej między rekomendacjami po poprawkach nie znalazłem. Zostają cztery napięcia, które autor powinien świadomie przyjąć:

| Napięcie | Na czym polega | Jak je rozwiązuje rekomendacja |
|---|---|---|
| **A1 ↔ reguła autora** | Reguła wybrała (d), a rekomenduję T-δ | Decyzja autora. Przy wyborze (d) zmienia się tylko H0 i etykieta testu; moce różnią się o ≤ 0,027 |
| **A2 ↔ kontrola** | Kontrola rekomendowała „wspólnie dla obu celów” | Rekomenduję (b), bo tamta opcja może dodać krawędź wbrew bazie |
| **A5 ↔ R2-D5** | Pilotaż czyta czas z CIFAR-100, a decyzje globalne mają pochodzić tylko z NB201 | Pilotaż nie zmienia n automatycznie. Ewentualna zmiana n jest jawną decyzją budżetową autora, z wpisem do P11 |
| **R2-D21 + A3 ↔ A9** | Próg k ≥ 3 wymusza graf tam, gdzie syntetyk preferuje q = 0 | To celowe: H3 mierzy koszt wymuszenia, a A9 z góry ustala tezę na wypadek przewagi braku grafu |

## Załącznik: rachunki i skrypty

**Rachunki tej wersji** (tylko syntetyczne, poza repozytorium, seed główny 20261122, środowisko `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1`). `r4_lazy.py` wymaga `mech_sim.py` w `../r2` i kodu v005 tylko do odczytu; `r4_val.py` wymaga `mech.csv` (SHA-256 `bf956106d11a7e89…`, jak w porównaniu). Skrypty kontroli (`dirfwer.py`, `paired.py`, `lazy_check.py`, `cost.py`) są w `v006-g1-validation-fixes-3-check.md`. Instancji docelowych nie czytano.

```
python r4_power.py check   # P: zgodność przybliżenia normalnego z 1 999 zamianami
python r4_power.py all     # P: FWER, tabele R2-D1, MDE, rozrzut, TOST (≈ 6 min zegara, 10 procesów)
python r4_an.py            # P: podsumowanie
python r4_val.py           # V: T-δ przy remisach, mieszanych warstwach i na mech.csv
python r4_lazy.py          # L2: opcje A2, W(i)
python r4_q.py             # Q: transfer q (A3)
python r4_h4.py            # H4: opcja (b) w A9
python dirfwer.py          # punkt 9, skrypt z kontroli
```

#### r4_power.py

```python
"""A1: power, MDE, FWER of gate H1 -> Holm{H2,H3}. SYNTHETIC ONLY (Gaussian copula, 1..100 + censoring 101, K=9, n=60).
Tests: vE = unpaired van Elteren; perm = within-seed permutation of mean Cliff delta (normal approximation of its sign-flip
distribution, checked against 1 999 real flips in mode 'check'); stud = studentized mean delta with paired influence function, N(0,1).
Sign: positive = NKG (arm a) smaller = faster. Master seed 20261122. Usage: r4_power.py check|fwer|table|mde|hetero|tost|all"""
import json
import sys
from multiprocessing import Pool

import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm

SEED, K, N, CENS = 20261122, 9, 60, .108
C1, C2 = norm.isf(.025), norm.isf(.0125)
RHOS = (0, .5, .7, .85)
Q = norm.ppf(np.arange(1, 101) * (1 - CENS) / 100)


def disc(L):
    return np.clip(np.ceil(norm.cdf(L) * 100 / (1 - CENS)), 1, 101).astype(np.int32)


def pop(shift, sg=1.):
    """delta for a ~ N(0, sg), b ~ N(shift, 1), both discretized; positive = a smaller."""
    Fa, Fb = np.r_[norm.cdf(Q / sg), 1], np.r_[norm.cdf(Q - shift), 1]
    pa = np.diff(np.r_[0, Fa])
    return float((pa * (1 - Fb)).sum() - (pa * np.r_[0, Fb[:-1]]).sum())


def shift_for(d, sg=1.):
    return brentq(lambda u: pop(u, sg) - d, -3, 3, xtol=1e-10)


def midranks(x):
    """Mid-ranks within the last axis for integers 1..101, O(size)."""
    s = x.shape
    m = s[-1]
    g = np.arange(int(np.prod(s[:-1])))
    idx = (np.repeat(g, m) * 102 + x.ravel())
    c = np.bincount(idx, minlength=g.size * 102).reshape(g.size, 102)
    before = np.cumsum(c, 1) - c
    r = before[idx // 102, idx % 102] + (c[idx // 102, idx % 102] + 1) / 2
    return r.reshape(s)


def zs(a, b):
    n = a.shape[2]
    M = 2 * n
    r = midranks(np.concatenate([a, b], 2))
    ra, rb = r[:, :, :n], r[:, :, n:]
    d = rb - ra
    v = n * n / (M * (M - 1)) * ((r - (M + 1) / 2) ** 2).sum(2)
    zv = (d.sum(2) / 2).sum(1) / np.sqrt(np.maximum(v.sum(1), 1e-12))
    zp = d.sum((1, 2)) / np.sqrt(np.maximum((d ** 2).sum((1, 2)), 1e-12))
    A = 1 - 2 * (ra - midranks(a)) / n
    B = 2 * (rb - midranks(b)) / n - 1
    dk = A.mean(2)
    phi = A + B - 2 * dk[:, :, None]
    var = (phi ** 2).sum(2) / (n * (n - 1))
    zt = dk.mean(1) / (np.sqrt(np.maximum(var.sum(1), 1e-12)) / a.shape[1])
    return dict(vE=zv, perm=zp, stud=zt)


def arms(g, r, rho, shifts, k=K, n=N):
    Z = g.standard_normal((r, k, n))
    a = disc(np.sqrt(rho) * Z + np.sqrt(1 - rho) * g.standard_normal((r, k, n)))
    return a, [disc(np.sqrt(rho) * Z + np.sqrt(1 - rho) * g.standard_normal((r, k, n)) + s) for s in shifts]


def decide(z1, z2, z3):
    a1, a2, a3 = np.abs(z1), np.abs(z2), np.abs(z3)
    r1 = a1 >= C1
    gate = z1 >= C1
    lo, hi = np.maximum(a2, a3), np.minimum(a2, a3)
    first, both = lo >= C2, (lo >= C2) & (hi >= C1)
    r2 = gate & (((a2 >= a3) & first) | both)
    r3 = gate & (((a3 >= a2) & first) | both)
    return r1, gate, r2, r3


def cell_table(x):
    i, rho, d1, d2, d3, R = x
    g = np.random.default_rng([SEED, 100, i])
    sh = [shift_for(d) for d in (d1, d2, d3)]
    out = dict(rho=rho, d1=d1, d2=d2, d3=d3)
    hit = {t: 0 for t in ('vE', 'perm', 'stud')}
    for _ in range(R // 250):
        a, bs = arms(g, 250, rho, sh)
        Z = [zs(a, b) for b in bs]
        for t in hit:
            r1, gate, r2, r3 = decide(Z[0][t], Z[1][t], Z[2][t])
            hit[t] += int((r2 & r3 & (Z[1][t] > 0) & (Z[2][t] > 0)).sum())
    out.update({t: hit[t] / (R // 250 * 250) for t in hit})
    return out


def cell_fwer(x):
    i, rho, name, nulls, R = x
    g = np.random.default_rng([SEED, 200, i])
    sh = [0. if j in nulls else shift_for(.20) for j in (1, 2, 3)]
    e = {t: 0 for t in ('vE', 'perm', 'stud')}
    for _ in range(R // 250):
        a, bs = arms(g, 250, rho, sh)
        Z = [zs(a, b) for b in bs]
        for t in e:
            r1, gate, r2, r3 = decide(Z[0][t], Z[1][t], Z[2][t])
            bad = np.zeros(250, bool)
            if 1 in nulls:
                bad |= r1
            if 2 in nulls:
                bad |= r2
            if 3 in nulls:
                bad |= r3
            e[t] += int(bad.sum())
    return dict(rho=rho, nulls=name, **{t: e[t] / (R // 250 * 250) for t in e})


def cell_mde(x):
    i, rho, d, R = x
    g = np.random.default_rng([SEED, 300, i])
    s = shift_for(d)
    h = {t: 0 for t in ('vE', 'perm', 'stud')}
    for _ in range(R // 250):
        a, (b,) = arms(g, 250, rho, [s])
        z = zs(a, b)
        for t in h:
            h[t] += int((z[t] >= C1).sum())
    return dict(rho=rho, d=d, **{t: h[t] / (R // 250 * 250) for t in h})


def cell_het(x):
    i, sg, rho, d, R = x
    g = np.random.default_rng([SEED, 400, i])
    s = shift_for(d, sg)
    h = {t: 0 for t in ('vE', 'perm', 'stud')}
    for _ in range(R // 250):
        Z = g.standard_normal((250, K, N))
        a = disc(sg * (np.sqrt(rho) * Z + np.sqrt(1 - rho) * g.standard_normal(Z.shape)))
        b = disc(np.sqrt(rho) * Z + np.sqrt(1 - rho) * g.standard_normal(Z.shape) + s)
        z = zs(a, b)
        for t in h:
            h[t] += int((np.abs(z[t]) >= C1).sum() if d == 0 else (z[t] >= C1).sum())
    return dict(sigma=sg, rho=rho, d=d, **{t: h[t] / (R // 250 * 250) for t in h})


def tost_cell(x):
    i, rho, d, R = x
    g = np.random.default_rng([SEED, 500, i])
    s = shift_for(d)
    k, n, BB = 10, N, 4000
    I = g.integers(0, n, (BB, k, n))
    off = (np.arange(BB * k)[:, None] * n).reshape(BB, k, 1)
    c = np.bincount((I + off).ravel(), minlength=BB * k * n).reshape(BB, k, n).astype(np.float32)
    eq, w = 0, 0.
    for _ in range(R):
        a, (b,) = arms(g, 1, rho, [s], k, n)
        dd = np.zeros((BB, k))
        for t in range(k):
            Mx = np.sign(b[0, t][None, :] - a[0, t][:, None]).astype(np.float32)
            dd[:, t] = ((c[:, t] @ Mx) * c[:, t]).sum(1) / n ** 2
        lo, hi = np.quantile(dd.mean(1), [.05, .95])
        eq += int(-.147 < lo and hi < .147)
        w += hi - lo
    return dict(rho=rho, d=d, p_eq=eq / R, width=w / R)


def check():
    g = np.random.default_rng([SEED, 1])
    print('perm: normal approximation vs 1 999 real sign flips, 2 000 datasets')
    for rho in (0, .85):
        for de in (0, .04):
            a, (b,) = arms(g, 2000, rho, [shift_for(de)])
            r = midranks(np.concatenate([a, b], 2))
            D = (r[:, :, N:] - r[:, :, :N]).reshape(2000, -1).astype(np.float32).T
            T = D.sum(0)
            S = (2 * g.integers(0, 2, (1999, D.shape[0]), dtype=np.int8) - 1).astype(np.float32)
            p = (1 + (np.abs(S @ D) >= np.abs(T) - 1e-6).sum(0)) / 2000
            z = T / np.sqrt((D ** 2).sum(0))
            print(f'rho {rho} delta {de}: reject real {np.mean(p <= .05):.4f}, normal {np.mean(np.abs(z) >= C1):.4f}, agree {np.mean((p <= .05) == (np.abs(z) >= C1)):.4f}')
    a, (b,) = arms(g, 1, .5, [.3], 3, 40)
    q = zs(a, b)
    br = np.mean([np.sign(b[0, t][None] - a[0, t][:, None]).mean() for t in range(3)])
    print('delta check: brute', round(float(br), 6), 'from stud numerator consistent:', round(float(q['stud'][0]), 3))


if __name__ == '__main__':
    mode = sys.argv[1]
    out = {}
    with Pool(10) as P:
        if mode in ('check',):
            check()
        if mode in ('fwer', 'all'):
            cfg = [('H1,H2,H3', (1, 2, 3)), ('H2,H3', (2, 3)), ('H2', (2,)), ('H3', (3,)), ('H1', (1,))]
            jobs = [(i, r, n, u, 20000) for i, (r, (n, u)) in enumerate((r, c) for r in RHOS for c in cfg)]
            out['fwer'] = P.map(cell_fwer, jobs)
        if mode in ('table', 'all'):
            L = [(r, a, b, c) for r in RHOS for a in (.20, .10) for b in (.02, .04, .10, .147) for c in (-.33, 0., .10, .147)]
            out['table'] = P.map(cell_table, [(i, *x, 5000) for i, x in enumerate(L)])
        if mode in ('mde', 'all'):
            L = [(r, d) for r in RHOS for d in np.round(np.arange(.01, .161, .005), 3)]
            out['mde'] = P.map(cell_mde, [(i, r, float(d), 4000) for i, (r, d) in enumerate(L)])
        if mode in ('hetero', 'all'):
            L = [(s, r, d) for s in (1., 1.1, 1.3, 1.5, 2.) for r in RHOS for d in (0., .04)]
            out['hetero'] = P.map(cell_het, [(i, *x, 10000) for i, x in enumerate(L)])
        if mode in ('tost', 'all'):
            L = [(r, d) for r in RHOS for d in (0., .05, .10, .147)]
            out['tost'] = P.map(tost_cell, [(i, r, d, 1000 if d == .147 else 500) for i, (r, d) in enumerate(L)])
    if out:
        json.dump(out, open(f'r4_{mode}.json', 'w'))
        print('saved', {k: len(v) for k, v in out.items()})
```

#### r4_an.py

```python
import json, numpy as np, pandas as pd
pd.set_option('display.width',220); pd.set_option('display.max_rows',500)
o=json.load(open('r4_all.json'))
f=pd.DataFrame(o['fwer']); print('FWER max', f[['vE','perm','stud']].max().round(4).to_dict()); print(f.pivot(index='nulls',columns='rho',values='perm').round(4)); print(f.pivot(index='nulls',columns='rho',values='stud').round(4)); print(f.pivot(index='nulls',columns='rho',values='vE').round(4))
m=pd.DataFrame(o['mde'])
for t in ('vE','perm','stud'):
    r={}
    for rho,g in m.groupby('rho'):
        g=g.sort_values('d'); p=np.maximum.accumulate(g[t].values); r[rho]=round(float(np.interp(.8,p,g.d.values)),3) if p.max()>=.8 else None
    print('MDE80',t,r)
for d in (.02,.04,.10,.145):
    print('power at',d); print(m[np.isclose(m.d,d)][['rho','vE','perm','stud']].round(3).to_string(index=False))
h=pd.DataFrame(o['hetero'])
print('size by sigma (max over rho)'); print(h[h.d==0].groupby('sigma')[['vE','perm','stud']].max().round(4))
print('power d=.04 by sigma=1'); print(h[(h.d==.04)&(h.sigma==1)][['rho','vE','perm','stud']].round(3).to_string(index=False))
print(pd.DataFrame(o['tost']).pivot(index='rho',columns='d',values='p_eq').round(3)); print(pd.DataFrame(o['tost']).groupby('rho').width.mean().round(3))
T=pd.DataFrame(o['table'])
for t in ('perm','stud','vE'):
  for rho in (0,.5,.7,.85):
    x=T[(T.rho==rho)&(T.d1==.20)].pivot(index='d2',columns='d3',values=t).round(3); print(t,rho,'d1=.20'); print(x)
```

#### r4_val.py

```python
"""A1: extra validation of the studentized test: ties, unequal strata, mech.csv swaps. SYNTHETIC. Seed 20261122."""
import numpy as np, pandas as pd
from multiprocessing import Pool
import r4_power as P
def tied(x):
    i,sg,rho,tau,R=x; g=np.random.default_rng([P.SEED,600,i]); s=P.shift_for(0.,sg); h={t:0 for t in ('perm','stud')}
    for _ in range(R//250):
        Z=g.standard_normal((250,P.K,P.N)); a=P.disc(sg*(np.sqrt(rho)*Z+np.sqrt(1-rho)*g.standard_normal(Z.shape)))
        b=P.disc(np.sqrt(rho)*Z+np.sqrt(1-rho)*g.standard_normal(Z.shape)+s); a=np.where(g.random(Z.shape)<tau,b,a); z=P.zs(a,b)
        for t in h: h[t]+=int((np.abs(z[t])>=P.C1).sum())
    return dict(sigma=sg,rho=rho,tau=tau,**{t:h[t]/(R//250*250) for t in h})
def mixed(x):
    i,R=x; g=np.random.default_rng([P.SEED,700,i]); sg=[1,1,1.3,1.3,1.5,.8,.8,2,1]; rh=[0,.5,.7,.85,.5,.7,0,.85,.5]; h={t:0 for t in ('perm','stud')}
    sh=[P.shift_for(0.,s) for s in sg]
    for _ in range(R//250):
        A=[];B=[]
        for k in range(9):
            Z=g.standard_normal((250,1,60)); A.append(P.disc(sg[k]*(np.sqrt(rh[k])*Z+np.sqrt(1-rh[k])*g.standard_normal(Z.shape)))); B.append(P.disc(np.sqrt(rh[k])*Z+np.sqrt(1-rh[k])*g.standard_normal(Z.shape)+sh[k]))
        z=P.zs(np.concatenate(A,1),np.concatenate(B,1))
        for t in h: h[t]+=int((np.abs(z[t])>=P.C1).sum())
    return {t:h[t]/(R//250*250) for t in h}
if __name__=='__main__':
    L=[(s,r,t) for s in (1.,1.3,2.) for r in P.RHOS for t in (.1,.3)]
    with Pool(10) as p:
        d=pd.DataFrame(p.map(tied,[(i,*x,10000) for i,x in enumerate(L)])); m=p.map(mixed,[(j,2000) for j in range(10)])
    print(d.groupby(['sigma','tau'])[['perm','stud']].max().round(4)); print('mixed strata, 20000:',pd.DataFrame(m).mean().round(4).to_dict())
    x=pd.read_csv('mech.csv'); W=x.pivot_table(index=['land','seed'],columns='arm',values='m'); g=np.random.default_rng([P.SEED,800])
    for nm,u,v in (('NKG-V0','NKG_true','V0'),('NKG-rand','NKG_true','NKG_rand'),('NKG-q0','NKG_true','NKG_q0')):
        A,B=W[u].unstack().values.astype(int),W[v].unstack().values.astype(int); h={'perm':0,'stud':0}
        for _ in range(100):
            f=g.random((200,36,30))<.5; a=np.where(f,B[None],A[None]); b=np.where(f,A[None],B[None]); z=P.zs(a,b)
            for t in h: h[t]+=int((np.abs(z[t])>=P.C1).sum())
        print(nm,'swap size /20000',{t:round(h[t]/20000,4) for t in h})
```

#### r4_lazy.py

```python
"""A2: verification scope in NKG-1/x with lazy dominance. SYNTHETIC ONLY, v005 ELyMPuS read-only + G1-O3 semantics.
Options: a = per variable, shared by f1 and f2; b = per (variable, objective), the unverified objective reads the values just
computed; c = per (variable, objective), unverified objective reads memory. U_k = variables with >=1 unknown pair for objective k.
Counter = candidates whose f1 was skipped with no f1 hit. W(i): counter 0 => history identical to the same option without lazy.
Master seed 20261122. Usage: r4_lazy.py"""
import random
import sys
from multiprocessing import Pool

sys.path.insert(0, '../r2')
import numpy as np
import mech_sim as M
from mech_sim import Land, DOM, PAIRS, Genotype, hv
import p3net.v005.elympus as EL
from p3net.v005.elympus import ELyMPuS, OneOverX, _Entry, _sign

EDGES = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3)]


def ok(x):
    r = {0}
    for (u, v), o in sorted(zip(EDGES, x[:6])):
        if o != 0 and u in r:
            r.add(v)
    return 3 in r


class O3(ELyMPuS):
    st = None

    def find2(self, x, var, val):
        for c in self.entries[var]:
            if all(c.solution[j] == x[j] for j in self.vig[var]) and c.f[x[var]] is not None and c.f[val] is not None:
                return c
        return None

    def _compute(self, x, var):
        f = []
        for v in range(self.domains[var]):
            y = x[:var] + (v,) + x[var + 1:]
            f.append((yield Genotype(values=y)) if ok(y) else None)
        return f

    @staticmethod
    def _ordering(f):
        return tuple(None if a is None or b is None else _sign(a - b) for i, a in enumerate(f) for b in f[:i])

    def _rll_gen(self, x1, x2, var):
        O3.st['rll'] += 1
        return (yield from ELyMPuS._rll_gen(self, x1, x2, var))

    def _pc_gen(self, x, var, value, verify):
        xv = tuple(x.values)
        e = self.find2(xv, var, value)
        if e is not None and not verify:
            return _sign(e.f[xv[var]] - e.f[value])
        f = yield from self._compute(xv, var)
        if e is not None and any(a is not None and b is not None and a != b for a, b in zip(self._ordering(e.f), self._ordering(f))):
            yield from self._rll_gen(Genotype(values=e.solution), x, var)
        self.entries[var].append(_Entry(xv, f))
        return _sign(f[xv[var]] - f[value])


def comp(gen, k):
    try:
        g = next(gen)
        while True:
            g = gen.send((yield g)[k])
    except StopIteration as s:
        return s.value


def fihc(x, els, rng, lazy, st, opt, U, sched, truth):
    n = len(DOM)
    call = sched.start_call(all(not any(e.vig.values()) for e in els))
    for e in els:
        e.found = 0
    order = list(range(n))
    rng.shuffle(order)
    cur, traj, vis, quiet, pos = x, [], [x], 0, 0
    while quiet < n:
        i = order[pos % n]
        pos += 1
        changed = False
        for v in [v for v in range(DOM[i]) if v != cur.values[i]]:
            cand = cur.with_values(indices=[i], new_values=[v])
            if not ok(tuple(cand.values)):
                continue
            if opt == 'a':
                v1 = v2 = call and i in (U[0] | U[1])
            else:
                v1, v2 = call and i in U[0], call and i in U[1]
            xv = tuple(cur.values)
            if lazy and not v2 and not v1:
                e2 = els[1].find2(xv, i, v)
                if e2 is not None and _sign(e2.f[xv[i]] - e2.f[v]) < 0:
                    st['skip'] += 1
                    st['event'] += els[0].find2(xv, i, v) is None
                    continue
            if opt == 'b' and v1 != v2:
                k = 0 if v1 else 1
                rk = yield from comp(els[k]._pc_gen(cur, i, v, True), k)
                assert tuple(cur.values) in st['cache'] and tuple(cand.values) in st['cache']
                st['fresh'] += 1
                fx = yield cur
                fc = yield cand
                ro = _sign(fx[1 - k] - fc[1 - k])
                res = [rk, ro] if k == 0 else [ro, rk]
            else:
                res = []
                for k, e in enumerate(els):
                    res.append((yield from comp(e._pc_gen(cur, i, v, v1 if k == 0 else v2), k)))
            if all(r >= 0 for r in res) and any(r > 0 for r in res):
                tx, tc = truth(tuple(cur.values)), truth(tuple(cand.values))
                st['acc'] += 1
                st['false'] += not (tc[0] <= tx[0] and tc[1] <= tx[1] and (tc[0] < tx[0] or tc[1] < tx[1]))
                traj.append((cur, i, v))
                cur = cand
                changed = True
                if cur in vis:
                    yield from EL._check_circuits(traj, els, comp)
                    traj, vis = [], [cur]
                else:
                    vis.append(cur)
        quiet = 0 if changed else quiet + 1
    rep = cur in els[0].optima
    els[0].optima.add(cur)
    sched.end_call(sum(e.found for e in els) > 0, rep)
    return cur


def run(L1, f2, E2, seed, lazy, opt, u, b):
    rng = random.Random(seed)
    els = (O3(DOM, rng), O3(DOM, rng))
    st = dict(skip=0, event=0, acc=0, false=0, rll=0, fresh=0)
    O3.st = st
    U = []
    for k, E in enumerate((L1.E, E2)):
        for p, c in E:
            els[k].vig[p].add(c)
            els[k].vig[c].add(p)
        r = random.Random(seed + 2 * 10 ** 6 + k)
        unk = [p for p in PAIRS if p not in set(E) and r.random() < u]
        U.append({w for p in unk for w in p})
    truth = lambda v: (L1(Genotype(values=v))[0], f2(v))
    cache, H = {}, []
    st['cache'] = cache

    def F(v):
        if v not in cache:
            cache[v] = truth(v)
            H.append(v)
        return cache[v]

    sched, calls = OneOverX(), 0
    while len(cache) < b and calls < 400:
        calls += 1
        x = tuple(rng.randrange(k) for k in DOM)
        while not ok(x):
            x = tuple(rng.randrange(k) for k in DOM)
        F(x)
        g = fihc(Genotype(values=x), els, rng, lazy, st, opt, U, sched, truth)
        try:
            y = next(g)
            while len(cache) < b:
                y = g.send(F(tuple(y.values)))
            g.close()
            break
        except StopIteration:
            pass
    return H, st, [cache[h] for h in H]


def land_job(a):
    li, scen = a
    L = Land(20261122 + li, [.1, .3, .6][li % 3], [0, .3][(li // 3) % 2])
    if scen == 'additive':
        r = np.random.default_rng(li)
        c = [r.uniform(size=k) for k in DOM]
        f2 = lambda v: float(sum(c[i][o] for i, o in enumerate(v)))
        E2 = []
    else:
        L2 = Land(20261122 + 1000 + li, [.1, .3, .6][li % 3], 0)
        f2 = lambda v: L2(Genotype(values=v))[0]
        E2 = L2.E
    rr = random.Random(li)
    S = []
    for _ in range(3000):
        x = tuple(rr.randrange(k) for k in DOM)
        if ok(x):
            S.append((L(Genotype(values=x))[0], f2(x)))
    lo, hi = (min(s[0] for s in S), min(s[1] for s in S)), (max(s[0] for s in S), max(s[1] for s in S))
    rows = []
    for u in (.1, .5):
        for b in (25, 100):
            for opt in 'abc':
                for s in range(10):
                    H1, st, Y = run(L, f2, E2, 5000 + s, True, opt, u, b)
                    H0, st0, Y0 = run(L, f2, E2, 5000 + s, False, opt, u, b)
                    rows.append(dict(scen=scen, u=u, b=b, opt=opt, ev=st['event'], skip=st['skip'], acc=st['acc'], false=st['false'], rll=st['rll'], fresh=st['fresh'],
                                     same=H1 == H0, hv=hv(Y, lo, hi), acc0=st0['acc'], false0=st0['false'], rll0=st0['rll']))
    return rows


if __name__ == '__main__':
    import pandas as pd
    jobs = [(li, sc) for sc in ('additive', 'epistatic') for li in range(24)]
    with Pool(10) as P:
        d = pd.DataFrame([r for x in P.map(land_job, jobs) for r in x])
    d.to_csv('r4_lazy.csv', index=False)
    d['fs'] = d['false'] / d.acc.clip(lower=1)
    print('b=100, mean per run (runs per row = 240)')
    print(d[d.b == 100].groupby(['scen', 'u', 'opt'])[['acc', 'false', 'fs', 'rll', 'ev', 'hv']].mean().round(3).to_string())
    print('fresh reads with both genotypes already evaluated (option b):', int(d[d.opt == 'b'].fresh.sum()))
    print('W(i): counter 0 => identical history')
    z = d[d.ev == 0]
    print(z.groupby('opt').same.agg(['size', 'sum']).to_string())
    print('runs with counter > 0:', d[d.ev > 0].groupby('opt').size().to_dict(), '; of them history changed:', (~d[d.ev > 0].same).groupby(d.opt).sum().to_dict())
```

#### r4_q.py

```python
"""A3: transfer of q from NB201 (15 pairs) to NHB / II-Plus (28 pairs). Exact arithmetic, no data. k = max(ceil(qP/100), min(3,P)) for q>0."""
G=[5,10,20,30,50,75]
k=lambda q,P:max(-(-q*P//100),min(3,P))
for P1,P2 in ((15,15),(15,8),(12,12),(8,8)):
    print(f'|P+| f1={P1}, f2={P2}; distinct points {len({(k(q,P1),k(q,P2)) for q in G})}')
    for q in G:
        t=(k(q,P1),k(q,P2)); pl=[x for x in G if (k(x,P1),k(x,P2))==t]
        s=[max(1,round(a/b*28+1e-9)) for a,b in zip(t,(P1,P2))]
        print(f' q={q}: k={t}; plateau {pl}; 28 pairs: smallest q -> {k(min(pl),28)}, largest q -> {k(max(pl),28)}, share k/|P+| -> f1 {s[0]}, f2 {s[1]}, no threshold -> {-(-q*28//100)}')
```

#### r4_h4.py

```python
"""A9 option: family {H2,H3,H4=q0 vs V0} with Holm after gate H1 vs family {H2,H3}. Studentized test, SYNTHETIC, K=9, n=60. Seed 20261122."""
import numpy as np
from multiprocessing import Pool
from scipy.stats import norm
import r4_power as P
def holm(ps):
    o=np.argsort(ps,1); r=np.zeros(ps.shape,bool); m=ps.shape[1]; alive=np.ones(len(ps),bool)
    for s in range(m):
        i=o[:,s]; ok=alive&(ps[np.arange(len(ps)),i]<=.05/(m-s)); r[np.arange(len(ps))[ok],i[ok]]=True; alive=ok
    return r
def job(x):
    i,rho,d1,d2,d3,R=x; g=np.random.default_rng([P.SEED,900,i]); sh=[P.shift_for(d) for d in (d1,d2,d3)]; c=np.zeros(3); e=0
    for _ in range(R//250):
        a,(v,ra,q)=P.arms(g,250,rho,sh); z1=P.zs(a,v)['stud']; z2=P.zs(a,ra)['stud']; z3=P.zs(a,q)['stud']; z4=P.zs(q,v)['stud']
        gate=z1>=P.C1; p=lambda z:2*norm.sf(np.abs(z)); r2=holm(np.c_[p(z2),p(z3)])&gate[:,None]; r3=holm(np.c_[p(z2),p(z3),p(z4)])&gate[:,None]
        c+=[r2[:,0].sum(),r3[:,0].sum(),r3[:,2].sum()]; e+=int(r3.any(1).sum())
    n=R//250*250; return rho,d1,d2,d3,*(c/n).round(3),round(e/n,4)
if __name__=='__main__':
    L=[(r,.2,a,b) for r in (0,.5,.85) for a in (.04,.10) for b in (-.33,0.)]+[(r,0.,0.,0.) for r in (0,.5,.85)]
    with Pool(10) as p:
        for t in p.map(job,[(i,*x,10000) for i,x in enumerate(L)]): print('rho %s d1 %s d2 %s d3 %s | P(H2) family2 %s family3 %s | P(H4) %s | any rejection %s'%t)
```

### Rachunki z wersji 3 (bez zmian)


Uruchamiane poza repozytorium, z `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1`, seed główny 20261122. Wymagają `mech_sim.py`, `qsel.py` z Załącznika A `v006-g1-review-2.md` (najpierw `python mech_sim.py 36 30 mech.csv`, `python qsel.py`); V1: `v1_pure.py` z Załącznika A fixes-2.

```
python r2_sel.py     # A: q* bez 0; ranking vs losowy, q=0, V0
python r2_o3.py      # B: cykle przy G pustym i regule G1-O3
python r2_cost.py    # D: koszt ewaluacji JAHS, moc analityczna
python r3_holm.py    # H: FWER, moc, round_half_up
python r3_lazy.py    # L: reguła i licznik leniwej dominacji
python r3_shadow.py  # C: pomiar cieniowy, wszystkie ramiona, b = 100
for P in 45 28 15; do for R in A B; do python r3_sel.py $P $R r3s_${P}_$R.csv; done; done; python r3_an.py   # S
# opcje R2-D21: r3_opt.py = r3_sel.py z zapisem median per k (w tym k = 3 i ceil(10 %)), bez części P = 45; potem r3_opt_an.py
```

Wyniki:

```
A  q* bez 0 (siatka fixes-1): {10: 6, 25: 6, 50: 6, 75: 6}; rozstęp median po q>0: 6,83, IQR [5,2; 10,9]
   ranking vs losowy +0,021 [-0,010; +0,051], 16/24; ranking vs q=0 -0,334 [-0,401; -0,263], 1/24
   ranking vs V0 +0,208 [+0,174; +0,246], 24/24; losowy vs V0 +0,180 [+0,149; +0,213], 24/24
B  G pusty + G1-O3: 1 080 runów, 62 800 wywołań FIHC, 0 runów z CheckCircuits, 0 z krawędzią
D  JAHS 0,0305 s/ewaluację (IQR 0,0289–0,0314, n = 90); 9 warstw: SE 0,0353, MDE 0,088 / 0,099
V1 udział efektów głównych 0,386; po centrowaniu q* = 0 w 12/12; mediany: q0 60,8; q10 75,7; q25 80,6; q50–q90 76,9
L  JAHS, G pusty i G prawdziwy: licznik 0 (720 runów). f2 bez remisów, G pusty: 0 (360).
   f2 bez remisów, G prawdziwy (360): fixes-2 śr. 35,08, maks. 129; z poprawką śr. 28,12, maks. 80
   runy z licznikiem 0: 1 080, historia identyczna jak bez leniwej dominacji: 1 080
S  45 par, q_r* = {5: 7, 50: 3, 75: 6}; ranking vs losowy (ta sama gęstość) +0,076 [+0,017; +0,145], 12/16
   ranking vs losowy (q_r*) +0,071 [+0,011; +0,137], 11/16; ranking vs q=0 -0,252 [-0,328; -0,178], 0/16
```

#### qsel_lib.py

```python
"""Helpers copied verbatim from review-2 qsel.py (without its main loop)."""
import numpy as np
from mech_sim import *


def rank_pairs(L):
    s = {p: float(np.abs(L.b[p] - L.b[p].mean(0, keepdims=True) - L.b[p].mean(1, keepdims=True) + L.b[p].mean()).mean()) for p in L.E}
    return sorted(L.E, key=lambda p: -s[p])


def metric(H, T, lo, hi):
    c = [hv(H[:i + 1], lo, hi) for i in range(min(100, len(H)))]
    return float(np.mean([next((i + 1 for i, v in enumerate(c) if v >= t), 101) for t in T]))


def runG(L, G, seed):
    rng = random.Random(seed)
    m = seeded(SPACE, 100, rng, G, None)
    st = RunState()
    H = []
    while True:
        p = m.propose(st)
        if not p:
            break
        o = [Observation(genotype=g, objectives=L(g)) for g in p]
        H += [x.objectives for x in o]
        m.update(st, o)
    return H
```

#### r2_sel.py

```python
"""R2-A: after excluding q=0, which q* is chosen and does the ranked graph beat a random graph
of equal density? Synthetic only; selection on qsel.csv (seeds 7000+), test on fresh seeds 9000+."""
import random
import numpy as np
import pandas as pd
from mech_sim import *
from qsel_lib import rank_pairs, metric, runG

d = pd.read_csv('qsel.csv')
Q = [10, 25, 50, 75, 90]
rows = []
cl = lambda x, y: float(np.sign(y[:, None] - x[None, :]).mean())  # + = x needs fewer evaluations
for _, r in d.iterrows():
    li = int(r.li)
    L = Land(20261122 + li, r.dens, r.noise)
    if r['add'] == 0:
        L.a = [x * 0 for x in L.a]
        L.memo = {}
    rr = random.Random(li)
    S = [L(Genotype(values=tuple(rr.randrange(k) for k in DOM))) for _ in range(4000)]
    lo = (min(x[0] for x in S), min(x[1] for x in S))
    hi = (max(x[0] for x in S), max(x[1] for x in S))
    T = np.median([[hv(run('CAN', L, s)[0][:b], lo, hi) for b in (50, 75, 100)] for s in range(1000, 1030)], 0)
    v = [r[f'q{q}'] for q in Q]
    q = Q[int(np.argmin(v))]
    R = rank_pairs(L)
    G = R[:int(round(len(PAIRS) * q / 100))]
    A = {'top': [], 'rand': [], 'q0': [], 'V0': []}
    for s in range(30):
        sd = 9000 + s
        A['top'].append(metric(runG(L, G, sd), T, lo, hi))
        A['rand'].append(metric(runG(L, random.Random(sd + 10**6).sample(PAIRS, len(G)), sd), T, lo, hi))
        A['q0'].append(metric(runG(L, [], sd), T, lo, hi))
        rng = random.Random(sd)
        M = P3ELyMPuS(SPACE, 100, rng)
        st = RunState()
        H = []
        while True:
            p = M.propose(st)
            if not p:
                break
            o = [Observation(genotype=g, objectives=L(g)) for g in p]
            H += [x.objectives for x in o]
            M.update(st, o)
        A['V0'].append(metric(H, T, lo, hi))
    a = {k: np.array(x) for k, x in A.items()}
    rows.append(dict(li=li, q=q, n_edges=len(G), spread=max(v) - min(v),
                     top_rand=cl(a['top'], a['rand']), top_q0=cl(a['top'], a['q0']),
                     top_V0=cl(a['top'], a['V0']), rand_V0=cl(a['rand'], a['V0']),
                     raw=np.median(a['rand']) - np.median(a['top'])))
x = pd.DataFrame(rows)
x.to_csv('r2_sel.csv', index=False)
print('q* without 0:', x.q.value_counts().sort_index().to_dict(), '| spread of medians over q>0: median',
      x.spread.median(), 'IQR', x.spread.quantile([.25, .75]).round(1).tolist())
rg = np.random.default_rng(20261122)
for c in ['top_rand', 'top_q0', 'top_V0', 'rand_V0']:
    b = [x[c].values[rg.integers(0, 24, 24)].mean() for _ in range(4000)]
    lo_, hi_ = np.quantile(b, [.025, .975])
    print(f'{c}: mean delta {x[c].mean():+.3f} [{lo_:+.3f},{hi_:+.3f}], >0: {(x[c] > 0).sum()}/24')
print('raw median difference top vs rand [evals]:', round(x.raw.mean(), 2))
```

#### r2_o3.py

```python
"""R2-B: with G empty and no verification, is a FIHC cycle impossible also under rule G1-O3
(invalid values missing from entries)? Synthetic landscape, JAHS cell validity. Seed 20261122."""
import random
from mech_sim import Land, DOM, Genotype, NoVerify
import p3net.v005.elympus as EL
from p3net.v005.elympus import ELyMPuS, _Entry, _sign

EDGES = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3)]


def ok(x):
    r = {0}
    for (u, v), o in sorted(zip(EDGES, x[:6])):
        if o != 0 and u in r:
            r.add(v)
    return 3 in r


class O3(ELyMPuS):
    def _compute(self, x, var):
        f = []
        for v in range(self.domains[var]):
            y = x[:var] + (v,) + x[var + 1:]
            if ok(y):
                f.append((yield Genotype(values=y)))
            else:
                f.append(None)
        return f

    @staticmethod
    def _ordering(f):
        return tuple(None if a is None or b is None else _sign(a - b) for i, a in enumerate(f) for b in f[:i])

    def _pc_gen(self, x, var, value, verify):
        xv = tuple(x.values)
        ctx = self.vig[var]
        e = None
        for c in self.entries[var]:
            if all(c.solution[j] == xv[j] for j in ctx) and c.f[xv[var]] is not None and c.f[value] is not None:
                e = c
                break
        if e is not None and not verify:
            return _sign(e.f[xv[var]] - e.f[value])
        f = yield from self._compute(xv, var)
        if e is not None and any(a is not None and b is not None and a != b
                                 for a, b in zip(self._ordering(e.f), self._ordering(f))):
            yield from self._rll_gen(Genotype(values=e.solution), x, var)
        self.entries[var].append(_Entry(xv, f))
        return _sign(f[xv[var]] - f[value])


cyc = [0]
orig = EL._check_circuits


def counted(*a):
    cyc[0] += 1
    return (yield from orig(*a))


EL._check_circuits = counted
runs = with_cycle = with_edge = calls = 0
for li in range(36):
    L = Land(20261122 + li, [.1, .3, .6][li % 3], [0, .3][(li // 3) % 2])
    for s in range(30):
        rng = random.Random(5000 + s)
        els = (O3(DOM, rng), O3(DOM, rng))
        sch = NoVerify()
        c = {}
        cyc[0] = 0
        while len(c) < 100:
            x = tuple(rng.randrange(k) for k in DOM)
            if not ok(x):
                continue
            c.setdefault(x, L(Genotype(values=x)))
            g = EL._fihc_elympus_gen(Genotype(values=x), els, sch, rng, None, lambda h: ok(tuple(h.values)))
            calls += 1
            try:
                y = next(g)
                while len(c) < 100:
                    v = tuple(y.values)
                    c.setdefault(v, L(y))
                    y = g.send(c[v])
                g.close()
            except StopIteration:
                pass
        runs += 1
        with_cycle += cyc[0] > 0
        with_edge += any(els[0].vig.values()) or any(els[1].vig.values())
print(f'G empty + G1-O3: runs {runs}, FIHC calls {calls}, runs with CheckCircuits {with_cycle}, runs with >=1 edge {with_edge}')
```

#### r2_cost.py

```python
"""R2-D: JAHS time per evaluation (cost column only, P11 'cost-only') and analytic power for 10 vs 9 strata."""
import numpy as np
import pandas as pd
from scipy.stats import norm

d = pd.read_csv('c:/Workspace/Uczelnia/p3net_gecco2027/implementation/experiments/results/runs/c674c91e/analysis/per_run.csv')
e = d[(d.method == 'v005_p3_elympus') & d.space.str.startswith('jahs') & (d.budget == 350)]
x = (e.wall_seconds - e.surrogate_load_seconds) / 350
print('JAHS s/eval without load: median %.4f IQR %.4f-%.4f n=%d' % (x.median(), x.quantile(.25), x.quantile(.75), len(x)))
for K in (10, 9):
    se = np.sqrt(121 / (3 * 3600) / K)
    print(K, 'strata: SE %.4f MDE80 one-sided %.3f two-sided %.3f' % (se, (1.645 + .8416) * se, (1.96 + .8416) * se),
          '| two-sided power at d=.04: %.2f, d=.10: %.2f' % (norm.sf(1.96 - .04 / se), norm.sf(1.96 - .10 / se)))
```

#### r3_holm.py

```python
"""R3-H: gate H1 -> Holm{H2,H3}, van Elteren, two-sided, alpha=.05, 9 strata, 60 vs 60. Normal shift model, no ties.
Positive z = NKG better. Seed 20261122. Also integer vs float round_half_up for the swap count."""
import numpy as np
from scipy.stats import norm

rng = np.random.default_rng(20261122)
K, n, A = 9, 60, .05
mu = lambda d: np.sqrt(2) * norm.ppf((d + 1) / 2)


def z(a, b):
    x = np.concatenate([a, b], 2)
    r = x.argsort(2).argsort(2) + 1
    N = 2 * n
    T = (r[:, :, :n].sum(2) - n * (N + 1) / 2).sum(1)
    return T / np.sqrt(K * n * n * (N + 1) / 12)


def sim(d1, d2, d3, reps, batch=400):
    out = []
    for _ in range(int(np.ceil(reps / batch))):
        nk = rng.normal(0, 1, (batch, K, n))
        z1 = z(nk, rng.normal(-mu(d1), 1, (batch, K, n)))
        z2 = z(nk, rng.normal(-mu(d2), 1, (batch, K, n)))
        z3 = z(nk, rng.normal(-mu(d3), 1, (batch, K, n)))
        out.append(np.c_[z1, z2, z3])
    Z = np.vstack(out)[:reps]
    P = 2 * norm.sf(np.abs(Z))
    r1 = P[:, 0] <= A
    gate = r1 & (Z[:, 0] > 0)
    lo, hi = P[:, 1:].min(1), P[:, 1:].max(1)
    first = lo <= A / 2
    both = first & (hi <= A)
    r2 = gate & ((P[:, 1] == lo) & first | both)
    r3 = gate & ((P[:, 2] == lo) & first | both)
    return dict(r1=r1, gate=gate, r2=r2, r3=r3, f2=r2 & (Z[:, 1] > 0), f3=r3 & (Z[:, 2] > 0),
                iut=gate & (P[:, 1] <= A) & (P[:, 2] <= A) & (Z[:, 1] > 0) & (Z[:, 2] > 0))


print('FWER (20 000 reps, SE ~ .0015)')
for name, d in (('all null', (0, 0, 0)), ('H1 false; H2,H3 null', (.3, 0, 0)), ('H1,H3 false; H2 null', (.3, 0, .3)),
                ('H1,H2 false; H3 null', (.3, .3, 0)), ('H1 null; H2,H3 false', (0, .3, .3))):
    s = sim(*d, 20000)
    false = np.zeros(20000, bool)
    if d[0] == 0: false |= s['r1']
    if d[1] == 0: false |= s['r2']
    if d[2] == 0: false |= s['r3']
    print(f'{name:24s} FWER {false.mean():.4f}')
s = sim(.3, -.10, -.10, 20000)
print('directional: true d2=d3=-.10, H1 false: P(false favourable H2 or H3) %.4f' % (s['f2'] | s['f3']).mean())
print('power (5 000 reps): d1 d2 d3 | P(H1 fav) P(H2 fav) P(H3 fav) P(both, Holm) P(both, no correction)')
for d1 in (.20, .10):
    for d2 in (.02, .04, .10, .147):
        for d3 in (-.33, 0, .10, .147):
            s = sim(d1, d2, d3, 5000)
            print(f'{d1:.2f} {d2:.3f} {d3:+.2f} | {s["gate"].mean():.3f} {s["f2"].mean():.3f} {s["f3"].mean():.3f} {(s["f2"] & s["f3"]).mean():.3f} {s["iut"].mean():.3f}')


def rhu(num, den, E):  # f = num/den; floor(f*E + 1/2) in integers
    return (2 * num * E + den) // (2 * den)


bad = [(f, E) for f, (a, b) in ((.1, (1, 10)), (.5, (1, 2))) for E in range(0, 67)
       if int(np.floor(f * E + .5)) != rhu(a, b, E)]
print('float vs integer round_half_up mismatches for |E| in 0..66:', bad)
viol = 0
for E in range(1, 67):
    for P in range(E + 1, 67):
        for a, b in ((1, 10), (1, 2)):
            s = max(1, min(rhu(a, b, E), E, P - E))
            viol += not (1 <= s <= min(E, P - E))
print('swap-count bound violations:', viol)
```

#### r3_lazy.py

```python
"""R3-L: lazy-dominance rule and counter from fixes-2 (R2-D6) on synthetic functions, b=100, no verification.
Scenario JAHS: f2 = additive with weights none=skip=avg=0, conv1=1, conv3=3 (ties). Scenario NOTIES: additive f2 without ties.
Counter A = fixes-2 (uncached genotypes each time f1 skipped for all candidates and no f1 entry).
Counter B = A, but a skipped (var, context) is counted once (virtual entry). Seed 20261122."""
import random
import numpy as np
from mech_sim import Land, DOM, Genotype, NoVerify
import p3net.v005.elympus as EL
from p3net.v005.elympus import ELyMPuS, _Entry, _sign

EDGES = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3)]
W = [0, 0, 0, 1, 3]


def ok(x):
    r = {0}
    for (u, v), o in sorted(zip(EDGES, x[:6])):
        if o != 0 and u in r:
            r.add(v)
    return 3 in r


class O3(ELyMPuS):
    def find2(self, x, var, val):
        for c in self.entries[var]:
            if all(c.solution[j] == x[j] for j in self.vig[var]) and c.f[x[var]] is not None and c.f[val] is not None:
                return c
        return None

    def _compute(self, x, var):
        f = []
        for v in range(self.domains[var]):
            y = x[:var] + (v,) + x[var + 1:]
            if ok(y):
                f.append((yield Genotype(values=y)))
            else:
                f.append(None)
        return f

    @staticmethod
    def _ordering(f):
        return tuple(None if a is None or b is None else _sign(a - b) for i, a in enumerate(f) for b in f[:i])

    def _pc_gen(self, x, var, value, verify):
        xv = tuple(x.values)
        e = self.find2(xv, var, value)
        if e is not None and not verify:
            return _sign(e.f[xv[var]] - e.f[value])
        f = yield from self._compute(xv, var)
        if e is not None and any(a is not None and b is not None and a != b
                                 for a, b in zip(self._ordering(e.f), self._ordering(f))):
            yield from self._rll_gen(Genotype(values=e.solution), x, var)
        self.entries[var].append(_Entry(xv, f))
        return _sign(f[xv[var]] - f[value])


def fihc(x, els, rng, lazy, st, cache):
    n = len(DOM)
    verify = False
    for e in els:
        e.found = 0
    order = list(range(n))
    rng.shuffle(order)

    def comp(gen, k):
        try:
            g = next(gen)
            while True:
                g = gen.send((yield g)[k])
        except StopIteration as s:
            return s.value

    cur, traj, vis, quiet, pos = x, [], [x], 0, 0
    while quiet < n:
        i = order[pos % n]
        pos += 1
        changed = False
        skipped, asked, no_f1 = 0, False, True
        for v in [v for v in range(DOM[i]) if v != cur.values[i]]:
            cand = cur.with_values(indices=[i], new_values=[v])
            if not ok(tuple(cand.values)):
                continue
            if lazy:
                e2 = els[1].find2(tuple(cur.values), i, v)
                if e2 is not None and _sign(e2.f[cur.values[i]] - e2.f[v]) < 0:
                    skipped += 1
                    no_f1 &= els[0].find2(tuple(cur.values), i, v) is None
                    continue
            asked = True
            res = []
            for k, e in enumerate(els):
                res.append((yield from comp(e._pc_gen(cur, i, v, verify), k)))
            if all(r >= 0 for r in res) and any(r > 0 for r in res):
                traj.append((cur, i, v))
                cur = cand
                changed = True
                if cur in vis:
                    yield from EL._check_circuits(traj, els, comp)
                    traj, vis = [], [cur]
                else:
                    vis.append(cur)
        if lazy and skipped and not asked and no_f1:
            xv = tuple(cur.values)
            un = sum(1 for w in range(DOM[i]) if ok(xv[:i] + (w,) + xv[i + 1:]) and xv[:i] + (w,) + xv[i + 1:] not in cache)
            st['A'] += un
            ctx = els[0].vig[i]
            if not any(all(s[j] == xv[j] for j in ctx) for s in st['virt'][i]):
                st['virt'][i].append(xv)
                st['B'] += un
        quiet = 0 if changed else quiet + 1
    return cur


def run(L, f2, seed, lazy, G):
    rng = random.Random(seed)
    els = (O3(DOM, rng), O3(DOM, rng))
    for a, c in G:
        els[0].vig[a].add(c)
        els[0].vig[c].add(a)
    cache, H = {}, []
    st = dict(A=0, B=0, virt={i: [] for i in range(len(DOM))})

    def F(v):
        if v not in cache:
            cache[v] = (L(Genotype(values=v))[0], f2(v))
            H.append(v)
        return cache[v]

    calls = 0
    while len(cache) < 100 and calls < 400:
        calls += 1
        x = tuple(rng.randrange(k) for k in DOM)
        while not ok(x):
            x = tuple(rng.randrange(k) for k in DOM)
        F(x)
        g = fihc(Genotype(values=x), els, rng, lazy, st, cache)
        try:
            y = next(g)
            while len(cache) < 100:
                y = g.send(F(tuple(y.values)))
            g.close()
            break
        except StopIteration:
            pass
    return H, st['A'], st['B']


for scen in ('JAHS', 'NOTIES'):
    for gname in ('G empty', 'G true'):
        A, B, eq0, n0, N = [], [], 0, 0, 0
        for li in range(36):
            L = Land(20261122 + li, [.1, .3, .6][li % 3], [0, .3][(li // 3) % 2])
            if scen == 'JAHS':
                f2 = lambda v: float(sum(W[o] for o in v[:6]))
            else:
                r = np.random.default_rng(li)
                c = [r.uniform(size=k) for k in DOM]
                f2 = (lambda c: lambda v: float(sum(c[i][o] for i, o in enumerate(v))))(c)
            G = [] if gname == 'G empty' else L.E
            for s in range(10):
                H1, a, b = run(L, f2, 5000 + s, True, G)
                H0, _, _ = run(L, f2, 5000 + s, False, G)
                A.append(a); B.append(b); N += 1
                if a == 0:
                    n0 += 1
                    eq0 += H1 == H0
        print(f'{scen:6s} {gname:7s}: runs {N}; counter A mean {np.mean(A):.2f} max {max(A)}; counter B mean {np.mean(B):.2f} max {max(B)}; '
              f'runs with A=0: {n0}, of which history identical to no-lazy: {eq0}')
```

#### r3_shadow.py

```python
"""R3-C: shadow queries for every unverified answer in the first 100 evaluations, per arm. Synthetic, JAHS domains,
12 landscapes x 10 seeds. 'f1' = distinct genotypes needed for f1 answers (f2 on JAHS comes from a formula, no bridge).
NKG-1/x is a PROXY: a fraction u of pairs is 'unknown'; a variable with >=1 unknown pair follows 1/x. Seed 20261122."""
import random
import numpy as np
import pandas as pd
from mech_sim import *
from p3net.v005.elympus import _sign


class Sh(ELyMPuS):
    Q = set()
    Q1 = set()
    U = None
    full = False

    def _ordering(self, f):
        if type(self).full:
            return tuple(_sign(a - b) for i, a in enumerate(f) for b in f[:i])
        return ELyMPuS._ordering(f)

    def _pc_gen(self, x, var, value, verify):
        if Sh.U is not None:
            verify = verify and var in Sh.U
        xv = tuple(x.values)
        if not verify and self._find(xv, var) is not None:
            y = xv[:var] + (value,) + xv[var + 1:]
            Sh.Q |= {xv, y}
            if self is self.first:
                Sh.Q1 |= {xv, y}
        return (yield from ELyMPuS._pc_gen(self, x, var, value, verify))


class ShFull(Sh):
    full = True


def swap(E, seed, f):
    r = random.Random(seed + 10**6)
    E = list(E)
    non = [p for p in PAIRS if p not in set(E)]
    if not E or not non:
        return E
    s = max(1, min(int(f * len(E) + .5), len(E), len(non)))
    out = set(r.sample(E, s))
    return [p for p in E if p not in out] + r.sample(non, s)


def run1(L, seed, arm):
    Sh.Q, Sh.Q1, Sh.U = set(), set(), None
    rng = random.Random(seed)
    m = P3ELyMPuS(SPACE, 100, rng)
    cls = ShFull if arm == 'V0' else Sh  # V0 of v006 = full order; V0-v005-order = order vs value 0
    m.elympus = (cls(m.domains, rng), cls(m.domains, rng))
    for e in m.elympus:
        e.first = m.elympus[0]
    m.pyramid.known = vig_known(m.elympus)
    G = []
    if arm in ('KG', 'NKG', 'NKG-1/x u=.1', 'NKG-1/x u=.5'):
        G = L.E
    elif arm == 'random':
        G = random.Random(seed + 10**6).sample(PAIRS, len(L.E))
    elif arm == 'weak':
        G = swap(L.E, seed, .1)
    elif arm == 'bad':
        G = swap(L.E, seed, .5)
    for a, c in G:
        m.elympus[0].vig[a].add(c)
        m.elympus[0].vig[c].add(a)
    if arm in ('NKG', 'q0', 'random', 'weak', 'bad'):
        m.schedule = NoVerify()
    if arm.startswith('NKG-1/x'):
        u = float(arm.split('=')[1])
        r = random.Random(seed + 2 * 10**6)
        unk = [p for p in PAIRS if p not in set(L.E) and r.random() < u]
        Sh.U = {v for p in unk for v in p}
    st = RunState()
    H = set()
    while True:
        p = m.propose(st)
        if not p:
            break
        H |= {g.values for g in p}
        m.update(st, [Observation(genotype=g, objectives=L(g)) for g in p])
    return len(Sh.Q - H), len(Sh.Q1 - H)


ARMS = ['V0', 'V0-v005-order', 'KG', 'NKG', 'q0', 'random', 'weak', 'bad', 'NKG-1/x u=.1', 'NKG-1/x u=.5']
rows = []
for li in range(0, 36, 3):
    L = Land(20261122 + li, [.1, .3, .6][li % 3], 0)
    for arm in ARMS:
        for s in range(10):
            q, q1 = run1(L, 5000 + s, arm)
            rows.append((arm, q, q1))
d = pd.DataFrame(rows, columns=['arm', 'all', 'f1'])
t = d.groupby('arm')[['all', 'f1']].agg(['mean', 'median', 'max']).round(1).reindex(ARMS)
print(t.to_string())
CNT = {'V0': 1, 'V0-v005-order': 1, 'KG': 2, 'NKG': 2, 'q0': 1, 'random': 1, 'weak': 1, 'bad': 1}
for u in ('NKG-1/x u=.1', 'NKG-1/x u=.5'):
    for col in ('f1', 'all'):
        m = d.groupby('arm')[col].mean()
        tot = sum(m[a] * c * 180 * .0305 / 3600 for a, c in {**CNT, u: 1}.items())
        print(f'{u}, queries={col}: worker-h for 11 arms x 180 JAHS runs = {tot:.2f}')
```

#### r3_sel.py

```python
"""R3-S: selection on grid {5,10,20,30,50,75} with k = ceil(q*|P+|/100), synthetic only.
Usage: r3_sel.py <P in 45|28|15> <regime A|B> <out.csv>.
A: P+ = true interacting pairs. B: P+ = all pairs (full VIG with weak pairs), ranking = true pairs then random rest.
For P=45 also: q selection for a random graph (own tuning) and test on fresh seeds 9000-9029. Seed 20261122."""
import csv
import itertools
import math
import random
import sys
import numpy as np
import mech_sim as M
from mech_sim import Land, Genotype, RunState, Observation, SearchSpace, CategoricalDomain, hv, run, seeded, P3ELyMPuS
from qsel_lib import rank_pairs, metric

P, regime, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
DOMS = {45: [5] * 6 + [8, 6, 3, 2], 28: [4] * 6 + [8, 6], 15: [5] * 6}
dom = DOMS[P]
M.DOM, M.N = dom, len(dom)
M.SPACE = SearchSpace(domains=tuple(CategoricalDomain(values=tuple(f'v{j}' for j in range(k))) for k in dom))
M.PAIRS = list(itertools.combinations(range(len(dom)), 2))
GRID = [5, 10, 20, 30, 50, 75]
cl = lambda x, y: float(np.sign(np.asarray(y)[:, None] - np.asarray(x)[None, :]).mean())


def play(m, L):
    st, H = RunState(), []
    while True:
        p = m.propose(st)
        if not p:
            return H
        o = [Observation(genotype=g, objectives=L(g)) for g in p]
        H += [x.objectives for x in o]
        m.update(st, o)


def runG(L, G, seed):
    return play(seeded(M.SPACE, 100, random.Random(seed), G, None), L)


rows = []
for li in range(8):
    dens, noise, add = [.3, .6][li % 2], [0, .3][(li // 2) % 2], [1, 0][(li // 4) % 2]
    L = Land(20261122 + 100 * P + li, dens, noise)
    if not add:
        L.a = [x * 0 for x in L.a]
        for p in L.E:
            t = L.b[p]
            L.b[p] = t - t.mean(0, keepdims=True) - t.mean(1, keepdims=True) + t.mean()
        L.memo = {}
    rr = random.Random(li)
    S = [L(Genotype(values=tuple(rr.randrange(k) for k in dom))) for _ in range(4000)]
    lo = (min(x[0] for x in S), min(x[1] for x in S))
    hi = (max(x[0] for x in S), max(x[1] for x in S))
    T = np.median([[hv(run('CAN', L, s)[0][:b], lo, hi) for b in (50, 75, 100)] for s in range(1000, 1030)], 0)
    R = rank_pairs(L) if L.E else []
    if regime == 'B':
        rest = [p for p in M.PAIRS if p not in set(L.E)]
        random.Random(li).shuffle(rest)
        R = R + rest
    Pp = len(R)
    K = {q: min(math.ceil(q * Pp / 100), Pp) for q in GRID}
    byk = {}
    for k in sorted(set(K.values())):
        byk[k] = float(np.median([metric(runG(L, R[:k], 7000 + s), T, lo, hi) for s in range(30)]))
    med = {q: byk[K[q]] for q in GRID}
    best = min(med.values())
    qs = min(q for q in GRID if med[q] == best)
    q0 = float(np.median([metric(runG(L, [], 7000 + s), T, lo, hi) for s in range(30)]))
    row = dict(P=P, regime=regime, li=li, dens=dens, noise=noise, add=add, Pplus=Pp, qstar=qs, kstar=K[qs], med_best=best, med_q0=q0,
               spread=max(med.values()) - min(med.values()))
    if P == 45:
        byr = {}
        for k in sorted(set(K.values())):
            byr[k] = float(np.median([metric(runG(L, random.Random(7000 + s + 10**6).sample(M.PAIRS, k), 7000 + s), T, lo, hi) for s in range(30)]))
        mr = {q: byr[K[q]] for q in GRID}
        br = min(mr.values())
        qr = min(q for q in GRID if mr[q] == br)
        A = {x: [] for x in ('top', 'same', 'tuned', 'q0')}
        for s in range(30):
            sd = 9000 + s
            A['top'].append(metric(runG(L, R[:K[qs]], sd), T, lo, hi))
            A['same'].append(metric(runG(L, random.Random(sd + 10**6).sample(M.PAIRS, K[qs]), sd), T, lo, hi))
            A['tuned'].append(metric(runG(L, random.Random(sd + 10**6).sample(M.PAIRS, K[qr]), sd), T, lo, hi))
            A['q0'].append(metric(runG(L, [], sd), T, lo, hi))
        row.update(qr=qr, kr=K[qr], d_same=cl(A['top'], A['same']), d_tuned=cl(A['top'], A['tuned']), d_q0=cl(A['top'], A['q0']),
                   raw_same=np.median(A['same']) - np.median(A['top']), raw_tuned=np.median(A['tuned']) - np.median(A['top']))
    rows.append(row)
    print(P, regime, li, row['qstar'], row['kstar'], flush=True)
keys = sorted({k for r in rows for k in r})
with open(out, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=keys)
    w.writeheader()
    w.writerows(rows)
```

#### r3_an.py

```python
import glob
import numpy as np
import pandas as pd

d = pd.concat([pd.read_csv(f) for f in glob.glob('r3s_*.csv')])
print('runs of landscapes', len(d))
for (P, r), g in d.groupby(['P', 'regime']):
    print(f'P={P} regime={r}: |P+| median {g.Pplus.median():.0f}; q*: {g.qstar.value_counts().sort_index().to_dict()}; '
          f'k*: {g.kstar.value_counts().sort_index().to_dict()}; k*<=3: {(g.kstar <= 3).sum()}/{len(g)}; q=0 better than best q>0: {(g.med_q0 < g.med_best).sum()}/{len(g)}; '
          f'spread median {g.spread.median():.1f}')
print('all: k*<=3', (d.kstar <= 3).sum(), '/', len(d), '; k*==1', (d.kstar == 1).sum())
print('by |E| share k*/P+: median', (d.kstar / d.Pplus).median().round(3))
e = d[d.P == 45]
rg = np.random.default_rng(20261122)
print('P=45, q_r*:', e.qr.value_counts().sort_index().to_dict(), 'k_r*<=3:', int((e.kr <= 3).sum()), '/', len(e), '; q_r*==q*:', int((e.qr == e.qstar).sum()))
for c in ('d_same', 'd_tuned', 'd_q0'):
    v = e[c].values
    b = [v[rg.integers(0, len(v), len(v))].mean() for _ in range(4000)]
    print(f'{c}: mean {v.mean():+.3f} [{np.quantile(b, .025):+.3f},{np.quantile(b, .975):+.3f}], >0: {(v > 0).sum()}/{len(v)}')
print('raw evals same %.2f tuned %.2f' % (e.raw_same.mean(), e.raw_tuned.mean()))
```

#### r3_opt_an.py

```python
import glob, json, math
import numpy as np, pandas as pd
d = pd.concat([pd.read_csv(f) for f in glob.glob('r3o_*.csv')])
GRID = [5, 10, 20, 30, 50, 75]
def pick(byk, Pp, kf, grid):
    K = {q: min(kf(q, Pp), Pp) for q in grid}
    best = min(byk[K[q]] for q in grid)
    q = min(q for q in grid if byk[K[q]] == best)
    return K[q], min(K.values())
OPT = {'O0 k>=1': (lambda q, P: math.ceil(q * P / 100), GRID),
       'O1 k>=3': (lambda q, P: max(math.ceil(q * P / 100), min(3, P)), GRID),
       'O2 k>=max(3,10%)': (lambda q, P: max(math.ceil(q * P / 100), min(max(3, math.ceil(.1 * P)), P)), GRID),
       'O3 q>=20': (lambda q, P: math.ceil(q * P / 100), [20, 30, 50, 75])}
for name, (kf, grid) in OPT.items():
    r = []
    for _, x in d.iterrows():
        byk = {int(a): b for a, b in json.loads(x.byk).items()}
        try:
            k, floor = pick(byk, int(x.Pplus), kf, grid)
        except KeyError as e:
            k, floor = None, None
        r.append((x.P, k, floor, x.Pplus))
    t = pd.DataFrame(r, columns=['P', 'k', 'floor', 'Pp'])
    miss = int(t.k.isna().sum()); t = t.dropna()
    print(f'{name}: n={len(t)} missing={miss}; k*<=3: {(t.k <= 3).sum()}/{len(t)}; at floor: {(t.k == t.floor).sum()}/{len(t)}; median k*/|P+| {(t.k / t.Pp).median():.2f};',
          {int(P): f'kmed {g.k.median():.0f}, floor {(g.k == g.floor).sum()}/{len(g)}' for P, g in t.groupby('P')})
```

