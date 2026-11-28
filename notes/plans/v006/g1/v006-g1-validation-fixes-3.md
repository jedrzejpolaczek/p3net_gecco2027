# v006 G1: scalone propozycje naprawy po walidacji nr 2 (runda R2, wersja scalona, 2026-11-22)

Wejście: `v006-g1-review-1.md` (**r1**, #1–#25, N1–N5), `v006-g1-review-2.md` (**r2**, R1–R23, N1–N8). Baza tego pliku:
`v006-g1-validation-fixes-1.md` (**fixes-1**) i jego numeracja R2-Dn / R2-Pn. Przejęcia i spory z
`v006-g1-validation-fixes-2.md` (**fixes-2**): §2.3. Poprzednia runda: `v006-g1-validation-fixes-0.md` (**fixes-0**, D1–D19,
P1–P14). Pliki -0, -1 i -2 pozostały bez zmian (leżą teraz w `notes/plans/v006/g1/`; raporty r1, r2 w `notes/plans/`). Skróty: `rej:N` = `notes/plans/v006/g1/v006-g1-decisions.md`, `plan:N` =
`notes/plans/v006/v006-plan.md`, `elympus.py:N` = `implementation/lib/src/p3net/v005/elympus.py`.

Oznaczenia: [SPR] · NIESPRAWDZONE · [WNIOSEK] · [SZACUNEK] · [RACHUNEK] · „źródło wtórne”. **Wszystkie R2-Dn i R2-Pn są
[otwarte]: nic tu nie jest przyjęte, dopóki autor nie zdecyduje.** Rachunki są na funkcjach syntetycznych, na kolumnie kosztu
albo analityczne; skrypty i komendy: §8. Symbol **s_zam** oznacza liczbę zamian w wersjach zepsutych, bo „s” ma już dwa inne
znaczenia (seedy w 417 · n · s oraz parametr pilotażu z G1-V19).

## 1. Podsumowanie

Z 61 wpisów obu raportów **45 jest POTWIERDZONYCH, 12 CZĘŚCIOWO, 3 JUŻ ROZSTRZYGNIĘTE, 1 NIEROZSTRZYGALNY Z PLIKÓW, 0
ODRZUCONYCH**. Zamknięcie G1 blokuje siedem spraw: R2-D1 (H1–H3), D2 (q\* = 0), D3 (II-Plus), D4 (G6a / G6b), D5 (granica
danych), D6 (cele miary) i nowa D21 (selekcja skupia się przy 1–3 krawędziach, 33/48 krajobrazów syntetycznych). Kod v005 nie
ma błędu: AST 24/24 plików jest równe `c674c91e`. Bramka H1 → Holm{H2, H3} kontroluje FWER (dowód przez closed testing; symulacja
≤ 0,0522 przy błędzie MC 0,0015). Teza o transferze struktury jest jednak trudna do wykazania: przy efekcie H2 δ = 0,04 moc
wynosi ≈ 0,19, a na syntetyku q = 0 bije najlepsze q > 0 w 41/48 krajobrazów. Z pięciu przejęć z fixes-2 dwa przejąłem z
poprawką: licznik leniwej dominacji liczył te same oszczędności wielokrotnie (35,1 vs 28,1 ewaluacji na run), a tekst
ujawnienia m1 / m4 zaprzeczał ich wpływowi jakościowemu. Po wdrożeniu rekomendacji tor G ma **12 ramion, 6 720 runów głównych i
≈ 13,8 worker-h** bez awarii i bez kosztu II-Plus (≈ 2,0 % głównego runu v005).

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
| 10 | CZĘŚCIOWO | Zależność δ ↔ r od modelu cenzury jest realna. Liczby z `m4` pochodzą z nowego odczytu rekordów docelowych, więc nie mogą być podstawą projektu | nie (G1-T6) | R2-D5, D10 |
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
| Seedy celów na źródłach NB201 | 1–30 | 62–91 | rozłączność z seedami selekcji, jak na pozostałych przestrzeniach |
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
| P7 | `rej:61, 98, 99` | „w G3” (pomiary) | „po G4, przed G6a” (po R2-D4; przy innej opcji: „po G4, przed G6”) |
| P8 | `rej:162` | G1-T6 (z rozszerzeniem) | G1-T6 (zawężone 2026-11-22) |
| P9 | `rej:132` | Bartz-Beielstein i in. 2020, s. 22 [SPR] | Bartz-Beielstein i in. 2020, s. 22 [SPR: PDF poza repozytorium], wymaga PDF-u w `notes/articles` |
| P10 | `rej:41` | krawędź przez próg — `przewozniczek2026noisedpx` §2 („if DSM(i,j) > θ then VIG(i,j) = 1”) | definicja **idealnej DSM** — s. 4 („A perfect DSM is a matrix that allows recovering VIG G with the following rule: for some threshold θ if D(g,h) > θ then G(g,h) = 1 else G(g,h) = 0”); użycie progu do budowy bazy = **nasza adaptacja** |
| P11 | `rej:100` | (precedens: „averaging over all available models”, `hauschild2012previous` §4) | (analogia: Hauschild i in. uśredniają statystykę Q_d po modelach, PDF s. 14; uśrednianie siły pary między źródłami = **nasza adaptacja**) |
| P12 | `rej:83` (lista P11) | wpłynęły na G1-7 (L6) i G1-O11 (L5) | wpłynęły na G1-7 (L6), G1-13 i G1-O11 (L5), przez G1-O11 na G1-O13, a regułą odczytu „D ≤ N” słabiej na G1-O9. **L2 i L5 czytały tablicę NHB-II, będącą częścią danych surogatu NHB-II-Plus, więc ujawnienie dotyczy też tej instancji.** Raporty walidacyjne 2026-11-22 zawierają rachunki m1 (f2 JAHS) i m4 (rekordy `c674c91e`). Ich liczby nie wchodzą do żadnej decyzji v006. Wpływ jakościowy: m1 skierował uwagę na leniwą dominację (teza ma niezależny dowód z definicji f2), a m4 na zależność δ od modelu cenzury (dwa modele w Y, liczone na NB201 źródłowym) |
| P13 | `rej:161` | kappa | kappa (Kitchenham §6.2.3 dotyczy decyzji o włączeniu prac; użycie do kodowania „pomiar vs literatura” = **adaptacja**) |
| P14 | `rej:136` (iv) | q per cel | q osobno dla f1 i f2 (nie: per cel rotacji) |
| P15 | `rej:140` | V0 … „eLyMPuS + leniwa dominacja” | V0 = eLyMPuS v005 + pomijanie komórek niepoprawnych (G0-6) + pełny porządek (G1-V12) + leniwa dominacja (G1-V10). W prerejestracji: przesłanka Q7 dotyczy starego V0 |
| P16 | `rej:47` | (w NKG-zamkniętym tylko przez CheckCircuits — G1-T3 …) | (w NKG-zamkniętym tylko przez CheckCircuits; **przy G = ∅ nie powstaje żadna krawędź**: dowód dla `_find` v005, przy G1-O3 0 cykli w 62 800 wywołaniach syntetycznych) |
| P17 | `plan:3` | Stan: szkic do akceptacji autora. | Stan: G0 zamknięte 2026-11-21; G1 w toku (rejestr). |
| P18 | `plan:115` | **kod `c674c91e` bez zmian** (adapter benchmarku jako jedyny nowy kod) | kod metod v005 równy `c674c91e` co do AST (R2-D17); adapter w nowym commicie (`plan:118`) |
| P19 | `rej:83` | Hansen i in., COCO, arXiv 1605.03560, s. 7 [SPR]; Nosek i in. 2018, s. 9 [SPR] | Hansen i in., COCO, arXiv 1605.03560, s. 7 [SPR: PDF poza repozytorium], wymaga PDF-u w `notes/articles`; Nosek i in. 2018, s. 9 [SPR: PDF poza repozytorium], wymaga PDF-u w `notes/articles`, brak wpisu w `refs.bib`. Numer arXiv ≠ `refs.bib:11` (`Hansen2016b`, 1603.08785): do rozstrzygnięcia przy dodaniu PDF-u |

## 4. Pytania decyzyjne do autora (R2-Dn)

### R2-D1. Co H1 ma mówić o wiedzy (#1, #18, R1, R6, r1-N3) — ponowne otwarcie G1-V19, nowy wpis G1-V20

**Czego autor nie wiedział przy G1-V19.** Na syntetyku graf losowy przechodzi kontrast H1 prawie jak prawdziwy (δ = +0,161 vs
+0,192), a graf pusty wygrywa najmocniej (+0,518). Po selekcji q > 0 na nowych seedach: ranking vs V0 +0,208 (24/24), losowy
vs V0 +0,180 (24/24), ranking vs losowy **+0,021** [−0,010; +0,051], ranking vs q = 0 **−0,334** (1/24) [RACHUNEK A]. To
mechanizm na syntetyku, nie prognoza dla benchmarków.

| Opcja | Treść | Skutki i miejsca | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Bramka + Holm:** H1 NKG-zamknięty(q\*) vs V0. Po odrzuceniu na korzyść NKG: rodzina {H2 vs graf losowy, H3 vs kontrola q = 0} z korektą Holma. H1 opisana jako efekt **pakietu** „graf + brak weryfikacji” | nowy wpis G1-V20 wskazujący G1-V19; G1-V9 (q = 0 jako ramię) | +1 ramię q = 0 ≈ 0,74 worker-h | H2 ma małą moc |
| (b) | H główna = NKG vs graf losowy; V0 wtórnie | zastępuje H1 w G1-V19 | jak (a) | przy δ = 0,02–0,04 moc ≈ 0,09–0,20 |
| (c) | H1 bez zmian, tylko opis „pakiet”; kontrole opisowo | G1-V19 (tekst) | 0 | G1-5 bez testu |

**Algorytm (a).** Wejście: miara G1-V2 na run; ramiona NKG-zamknięty(q\*), V0, graf losowy (R2-D20), kontrola q = 0; 9 warstw (R2-D3).
Każdy test: van Elteren, **dwustronny**, remisy = rangi średnie, kierunek = znak średniego δ.
1. **H1** przy α = 0,05. Nieodrzucona albo odrzucona z δ < 0: STOP (H2, H3 tylko opisowo: δ i CI).
2. Po odrzuceniu z δ > 0 policz p₂ (H2) i p₃ (H3). **Holm, α = 0,05:** odrzuć hipotezę z mniejszym p, gdy p ≤ 0,025. Tylko wtedy
   odrzuć drugą, gdy jej p ≤ 0,05. Remis p: obie mają ten sam próg kroku, wynik nie zależy od kolejności.
3. Kierunek każdej odrzuconej hipotezy = znak δ.

**Kontrola FWER.** [WNIOSEK] Procedura jest testem domkniętym: każde przecięcie zawierające H1 testuje H1 (α), przecięcie H2 ∩ H3
testuje Bonferroni (α/2), a H2 i H3 pojedynczo mają próg α. Wymóg znaku przy H1 tylko zmniejsza zbiór odrzuceń. Kontrola błędu kierunku
nie jest tym dowiedziona. [RACHUNEK H, 9 warstw × 60 vs 60, 20 000 powtórzeń, błąd MC ≈ 0,0015, seed 20261122]:

| Prawdziwe hipotezy zerowe | FWER |
|---|---|
| H1, H2, H3 | 0,0519 |
| H2, H3 (H1 fałszywa) | 0,0464 |
| H2 (H1, H3 fałszywe) | 0,0520 |
| H3 (H1, H2 fałszywe) | 0,0496 |
| H1 (H2, H3 fałszywe) | 0,0522 |

Fałszywy wniosek kierunkowy (prawdziwe δ₂ = δ₃ = −0,10): 0,0000.

**Moc wniosku o transferze (H1, H2 i H3 odrzucone na korzyść NKG), P przy δ₁ = 0,20 / δ₁ = 0,10** [RACHUNEK H, 5 000 powtórzeń]:

| δ₂ (vs losowy) \ δ₃ (vs q = 0) | −0,33 | 0 | +0,10 | +0,147 |
|---|---|---|---|---|
| 0,02 | 0 / 0 | 0,010 / 0,008 | 0,082 / 0,075 | 0,087 / 0,075 |
| 0,04 | 0 / 0 | 0,011 / 0,015 | 0,187 / 0,194 | 0,198 / 0,196 |
| 0,10 | 0 / 0 | 0,024 / 0,028 | 0,688 / 0,619 | 0,803 / 0,691 |
| 0,147 | 0 / 0 | 0,025 / 0,023 | 0,802 / 0,695 | 0,976 / 0,808 |

Sama H2 (δ₁ = 0,20): moc 0,05–0,09 przy δ₂ = 0,02; 0,14–0,20 przy 0,04; 0,74–0,81 przy 0,10; 0,98–0,99 przy 0,147. Koszt Holma względem
wymogu „obie przy α = 0,05 bez korekty” jest mały: różnica P(obie) ≤ 0,012 w tabeli. Holm daje jednak osobny werdykt dla H2 i H3.

**Interpretacja przed danymi.**

| H1 | Wniosek |
|---|---|
| NKG istotnie wolniejszy | Pakiet szkodzi przy b ≤ 100; H2, H3 opisowo |
| nieodrzucona | Brak potwierdzonej oszczędności; to nie jest dowód równoważności |
| NKG istotnie szybszy | Pakiet oszczędza; wkład treści grafu wg tabeli niżej |

| H2 (vs losowy) ↓ / H3 (vs q = 0) → | NKG szybszy | nieodrzucona | NKG wolniejszy |
|---|---|---|---|
| **NKG szybszy** | **Wsparcie transferu struktury w badanych przestrzeniach, przy b ≤ 100** | Treść grafu pomaga względem losowego; przewagi nad brakiem grafu nie wykazano | Treść pomaga względem losowego, ale brak grafu jest szybszy: zysk głównie z wyłączenia weryfikacji |
| **nieodrzucona** | Graf bije brak grafu, ale wkładu treści nie wykazano (może działać sama obecność krawędzi) | Pakiet oszczędza; wkładu grafu nie wykazano (niska moc, raport CI) | Zysk z wyłączenia weryfikacji; graf kosztuje, wkładu treści nie wykazano |
| **NKG wolniejszy** | Anomalia: ranking gorszy od losowego, a lepszy od braku grafu; sprawdzić ranking i log | Ranking gorszy od losowego: baza nie niesie użytecznej informacji o niezależności | Baza szkodzi względem obu kontroli |

Tabela 2 × 4 z fixes-0 (D19) przechodzi do rejestru. W kolumnie „H1 odrzucona” zdanie „Oszczędność daje wiedza o niezależności”
zastępuje odpowiednia komórka tabeli wyżej; przypadek „H1: NKG wolniejszy” dostaje własny wiersz (r2-N3).

**Proponowany wpis (nie przepisuje G1-V19; w G1-V19 tylko odsyłacz „→ G1-V20”):**

> | G1-V20 | Hipotezy po walidacji 2 (uzupełnia G1-V19; R2-D1, D2, D3, D9, D20) | **[otwarte]** H1 (NKG-zamknięty vs V0) = efekt pakietu „graf + brak weryfikacji”, van Elteren, dwustronnie, α = 0,05, 9 warstw (bez II-Plus). Po odrzuceniu na korzyść NKG: rodzina {H2 vs graf losowy, H3 vs kontrola q = 0}, Holm, α = 0,05, dwustronnie. Interpretacja: tabele R2-D1 w `v006-g1-validation-fixes-3.md`, przeniesione do prerejestracji. TOST KG vs V0 bez zmian (G1-V19). Holm i van Elteren — wymagają PDF-u. **Zależne od b)** |

- **W:** H2 / H3 nie są liczone potwierdzająco bez bramki; test Holma na danych sztucznych dla każdej z 9 komórek.
- **Literatura:** źródło procedury Holma i bramki — **wymaga PDF-u**; bez cytowania w tekście, dopóki go nie ma. Kod v005 ma funkcję Holma (`analysis_v005/tests.py:17, 50`).
- **Zależność:** b) (przy b-1 NKG do przeprojektowania).
- **Rekomendacja: (a).** Nie zwiększa FWER i jako jedyna daje osobny werdykt dla każdego z konkurencyjnych wyjaśnień.

**Zarzuty.** (1) „H2 ma za małą moc.” Tak: 80 % przy δ = 0,04 wymagałoby ≈ 360 seedów na ramię. Dlatego nieodrzucenie H2 nie jest wnioskiem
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

**Algorytm (a).** Wejście: mediany miary G1-V2 dla q z siatki selekcji (30 seedów dev, uśrednione po źródłach foldu). Wyjście: q\* per fold.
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
| (a) | **NKG-zamknięty i jego pochodne nie biegną na II-Plus; H1–H3 na 9 warstwach.** KG, V0, NKG-1/x, oracle KG zostają | G1-V13 („NKG ≈ V0” tylko dla NKG-1/x), G1-T3, G1-V19 | −8 ramion na II-Plus (12 → 4) | MDE 0,094 → 0,099 |
| (b) | G z 28 par wspólnych, pozostałe pary niezależne | odwraca G1-V13 (ii)(b) | 0 | fałszywe niezależności w innym kontekście optymalizatora |
| (c) | Zostawić G = ∅ jako warstwę H1 | przewidywanie do korekty | 0 | 1/10 wagi H1 mierzy samą kontrolę |

- **W:** plan siatki nie zawiera ramion NKG-zamkniętego na II-Plus; przewidywanie „≈ V0” przypisane tylko do NKG-1/x.
- **Literatura:** brak.
- **Zależność:** a), b).
- **Rekomendacja: (a).** Na II-Plus nie mamy wiedzy o niezależności, więc świat zamknięty nie ma tam treści.

**Zarzuty.** (1) „Usuwacie przestrzeń dodaną dla toru G.” Zostaje dla KG i NKG-1/x. (2) „Wybór po fakcie.” Decyzja zapada przed
danymi i wynika z definicji. (3) „Mniej mocy.” MDE rośnie o 0,005.

### R2-D4. Kolejność G6 a baza NHB (#4, R5) — uzupełnia G1-O4, krok 5 i 11

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **G6a → treningi → G6b → G7.** G6a: hash kodu, procedur, siatki, reguły q\*, seedów, analiz i **n** (n wyznacza liczbę treningów GPU, 417 · n · s). G6b: hash **baz, q\* i celów**. Żadnego ramienia G przed G6b | kroki 3, 5, 11; plan:35, :45; G1-O4 zachowane („po G6” = po G6a) | GPU bez zmian (136–313 GPU-h przy n = 8); G7 czeka 6–13 dni | wynik kappa przychodzi po G6a |
| (b) | Treningi przed G6 jako jawny wyjątek | otwiera G1-O4 | jw. | treningi na niezamrożonej procedurze |
| (c) | Hash tylko procedury, bazy bez hasha | krok 11 | 0 | baza nie jest zamrożona przed runami |

**Kolejność przy (a).**
1. Przed G6a (CPU, wyjątki plan:35): kalibracja n (G1-V15), cele i pilotaż Y na NB201 cifar100 / ImageNet16-120 (R2-D5, D6, D10), pilotaż kilku treningów.
2. **G6a.**
3. Treningi G1-15 → baza NHB; bazy CPU (JAHS, FCNet, NB201).
4. Selekcja q\* i q_r\* na źródłach (R2-D2, D20).
5. Kanoniczne P3 na II-Plus → cele II-Plus (R2-D6).
6. Kappa na pełnej tabeli, sprawdzenie „NKG-1/x ≈ KG” (G1-V9).
7. **G6b** → G7.

Kappa i G1-V9 nie zmieniają bazy ani q\* (G1-9: baza jest liczona, literatura kontroluje); rozbieżności raportujemy. Zmiana procedury po G6a jest
odstępstwem. Skrypty analiz pilotujemy w G6a na bazie zastępczej. Krok 11 [otwarte] (moment selekcji q\*) rozstrzyga się przy (a) na „między G6a a G6b”.

- **W:** hash G6b zawiera hash G6a; n w manifeście treningów = n z G6a; pierwszy run G7 jest późniejszy niż G6b.
- **Literatura:** brak źródła dla dwuetapowości.
- **Zależność:** treningi nie zależą od a–d, ale użycie bazy NKG tak.
- **Rekomendacja: (a).** Jedyna opcja zgodna jednocześnie z G1-O4, krokiem 5 i zasadą hasha przed runami.

**Zarzuty.** (1) „Dwa zamrożenia to furtka.” Między nimi wolno tylko wykonać procedurę z G6a. (2) „Kappa po G6a nic nie zmieni.” Tak jest celowo; to
kontrola, nie strojenie. (3) „Awaria treningów?” Polityka w R2-D19.

### R2-D5. Granica danych dla pilotaży (nowe; dotyczy też #10, Rewizji 7 i G1-V19)

**Problem [WNIOSEK z `rej:177-181`].** Źródła JAHS i FCNet są celami w innych foldach. Wybór q\* per fold jest czysty, bo fold T
używa tylko S ≠ T. Ale **decyzja globalna** (s, Y, m, plan warunkowy, rezygnacja z ramienia) podjęta na wszystkich
konfiguracjach G1-V5 przenosi informację z T do projektu foldu T. Moja propozycja pilotażu z Rewizji 7 ma tę wadę i ją
wycofuję. Osobno: `m1` (r1) czytał f2 JAHS, a `m4` (r1) liczył nową miarę na rekordach `c674c91e`; to nowe spojrzenia na
instancje docelowe poza listą P11. Nie powtarzałem ich.

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Decyzje globalne tylko z NB201 cifar100 i ImageNet16-120** (nigdy nie są celem). Selekcja q\* per fold bez zmian. Liczby z `m1`, `m4` nie wchodzą do projektu; ich wykonanie ujawnione w P11 | G1-T6, G1-V19 (pilotaż s, Y) | pilotaż s ≈ 0,3 worker-h zamiast 1,1 | jedna rodzina może nie reprezentować pozostałych |
| (b) | Pilotaż na wszystkich konfiguracjach G1-V5 z ujawnieniem w P11 | G1-T6 | ≈ 1,1 worker-h | słabsze „bez wycieku” |
| (c) | Bez pilotaży; s, Y tylko po runach | G1-V19 | 0 | plan (b-1) bez oceny mocy |

- **W:** każdy pilotaż globalny ma w manifeście tylko dozwolone instancje.
- **Literatura:** brak bezpośredniego źródła.
- **Zależność:** nie zależy od a–d.
- **Rekomendacja: (a).** Spełnia G1-T6 bez wyjątków i kosztuje mniej.

**Zarzuty.** (1) „NB201 nie reprezentuje JAHS.” Zgoda; Y i s są przybliżeniem i tak je opisujemy. (2) „To nadmierna ostrożność.”
Reguła kosztuje ≈ 0 i usuwa zarzut wycieku. (3) „`m4` już widziano.” Dlatego ujawniamy; nie da się tego cofnąć.

### R2-D6. Cele miary G1-V2 na NB201 (źródła) i II-Plus (#11, #12, R3, r2-N5)

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Źródła NB201:** kanoniczne P3, seedy 62–91, kod metod jak `c674c91e` + nowy adapter, front IGD+ z tablicy. **II-Plus:** kanoniczne P3 z N-5 uruchomione po G6a i przed G7, cele w hashu G6b | G1-V2, T6, N-5 | NB201 ≤ 0,01 worker-h; II-Plus NIESPRAWDZONE | zależność G7 od części N-5 |
| (b) | II-Plus: cele z N-5 po runach G, przed odsłonięciem | G1-T6 | 0 | „stałe przed runami” niespełnione dosłownie |
| (c) | II-Plus poza TOST KG | G1-V19 | 0 | utrata przestrzeni dodanej dla toru G |

- **Kolejność:** cele NB201 liczone przed G6a (potrzebne do pilotażu Y, R2-D10), hash wszystkich celów w G6b (R2-D4).
- **W:** cele istnieją i mają hash przed pierwszym runem ramienia; seedy celów rozłączne z 1–60 i 122–181.
- **Literatura:** Hansen i in. (COCO) — wymaga PDF-u.
- **Zależność:** brak.
- **Rekomendacja: (a).** Jedyna opcja spełniająca dosłownie G1-T6.

**Zarzuty.** (1) „Seedy 62–91 na nowych danych mylą.” Te instancje nie miały runów v005, a seedy są rozłączne z ramionami. (2)
„Blokada G7.” Dotyczy 30 runów jednego ramienia. (3) „Koszt II-Plus nieznany.” Da go pilotaż N-4.

### R2-D7. Leniwa dominacja (#5, #6, R9, r1-N4) — uzupełnia G1-T1, G1-V10

**Dowód zerowego zysku na JAHS [WNIOSEK].** Pominięcie f1 oszczędza tylko wtedy, gdy każdy poprawny kandydat jest ściśle gorszy
na f2, bo `_compute` liczy wszystkie k wartości (`elympus.py:77-83, 94`). Wagi `none`, `skip`, `avg_pool` = 0 (`v006-g0-literature.md:124`).
Z operacji o wadze 0 istnieje poprawny kandydat z remisem (`skip` lub `avg_pool`), a z konwolucji kandydat lepszy (`skip`).
Zmiana na `skip` nie psuje ścieżki. Zmienne HP nie wchodzą do f2 (`v006-g0-options.md`, F-5), więc mają remis. Oszacowanie
„5–10 % budżetu” liczyło kandydatów, nie ewaluacje. Potwierdzenie kodem na syntetycznym f2 z wagami JAHS: licznik = 0 w 720/720 runach [RACHUNEK L].

**Poza JAHS zysk może być duży.** Przy f2 addytywnym bez remisów i niepustym G licznik wynosi średnio **28,1 ewaluacji na run** przy b = 100 (360 runów,
syntetyk). Przy G = ∅ wynosi 0, bo wpisy f1 i f2 powstają razem. Leniwa dominacja jest więc częścią pakietu H1, a kontrola q = 0 jej nie ma.

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Reguła per (zmienna, cel) i licznik z wirtualnym wpisem** (niżej). Zapis: zysk na JAHS = 0 | G1-V10, G1-T7 | 0 | złożoność |
| (b) | Wpisy częściowe (tylko potrzebne wartości) | łamie Z-E1 | kod + testy | inny algorytm niż eLyMPuS |
| (c) | Usunąć leniwą dominację z v006 | ponownie otwiera G1-T1 pyt. 2 | 0 | traci możliwy zysk poza JAHS |

**Algorytm (a), przejęty z fixes-2.** Dla kroku (x, g) i poprawnego kandydata v:
1. Jeśli f2 jest weryfikowane dla g albo nie ma wpisu f2 trafiającego w (x, g, v): kolejność v005 (f1, potem f2).
2. Inaczej r2 z pamięci. Jeśli r2 < 0 (kandydat ściśle gorszy) i f1 nie jest weryfikowane dla g: pomiń f1 dla v.
3. Inaczej zapytaj o f1.

**Licznik, z poprawką.** Po przejściu całej zmiennej g, jeśli f1 pominięto dla **wszystkich** poprawnych kandydatów i nie było wpisu f1:
- jeśli `virtual[g]` zawiera rozwiązanie zgodne z x na kontekście `vig[g]`: dodaj 0;
- inaczej dodaj liczbę poprawnych genotypów `_compute`, których nie ma w `EvalCache`, i dopisz x do `virtual[g]`.

W każdym innym przypadku dodaj 0. `virtual` nie wpływa na trajektorię.

**Spór z fixes-2.** Bez `virtual` ten sam kontekst jest liczony przy każdym przejściu, choć po pierwszym `_compute` kolejne odpowiedzi byłyby darmowe: 35,08 vs
28,12 ewaluacji na run (maks. 129 vs 80). Oba liczniki są przybliżeniem pierwszego rzędu; licznik z poprawką usuwa tylko to konkretne zawyżenie.

- **W:** (i) licznik = 0 ⇒ historia identyczna jak bez leniwej dominacji (1 080/1 080 runów syntetycznych); (ii) na syntetycznym f2 z wagami JAHS licznik = 0; (iii) `virtual` nie zmienia historii.
- **Literatura:** brak (nasz pomysł, raport G0 §4.3).
- **Zależność:** b).
- **Rekomendacja: (a).** Domyka regułę bez otwierania decyzji autora, a licznik rozdziela udział leniwej dominacji w pakiecie H1.

**Zarzuty.** (1) „Po co mechanizm z zyskiem 0?” Zero udowodniono tylko dla JAHS; poza nim syntetyk daje 28 ewaluacji. (2) „Licznik to nie kontrfakt.” Tak, to
przybliżenie i tak je nazywamy. (3) „Zaburza H1.” Tak, poza JAHS jest częścią pakietu; H1 mówi o pakiecie, a udział podaje licznik.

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
| (a) | **Dwustronny, α = 0,05** (jak `tests.py:42`) | MDE 0,099 przy 9 warstwach | mniejsza moc |
| (b) | Jednostronny, α = 0,05 | MDE 0,088 | szkoda NKG nie jest wynikiem testu |

Koszt 0. **W:** test zwraca znak i p dwustronne. **Literatura:** brak PDF-u van Elterena (wymaga PDF-u). **Zależność:** brak.
**Rekomendacja: (a).** Istotnie gorszy NKG jest realnym wynikiem (fałszywa niezależność) i musi mieć interpretację.

**Zarzuty.** (1) „Hipoteza jest kierunkowa.” Ale skutki obu kierunków są różne i oba interpretujemy. (2) „Tracicie moc.” MDE rośnie
o 0,011. (3) „Bramka powinna być jednostronna.” Przejście wymaga istotności i znaku na korzyść NKG.

### R2-D10. Margines i Y (#10, R14) — uzupełnia G1-V19

| Opcja | Treść | Koszt | Ryzyko |
|---|---|---|---|
| (a) | **Y jako przedział** z dwóch modeli cenzury (A: skrócenie całej miary; B: skrócenie tylko osiągniętych celów), na runach V0 z NB201 cifar100 i ImageNet16-120, **seedy 31–60, przed G6a** (R2-D5). m = 0,147 główne, m = 0,33 tylko w suplemencie. Tekst: „KG nie oszczędza więcej niż Y_min–Y_max %” | ≈ 0,01 worker-h (60 runów, b = 100) | przeniesienie Y z NB201 to założenie |
| (b) | Zaostrzyć m do wartości z Y | jw. | moc TOST spada (0,85 przy δ = 0,05 już dla 0,147) |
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
| (a) | **Siatka q = {0, 5, 10, 20, 30, 50, 75, 100}**; selekcja na {5, 10, 20, 30, 50, 75}. Liczba krawędzi k = ⌈q·\|P⁺\|/100⌉, P⁺ = pary z D > 0 per cel (ewentualny próg minimalny: R2-D21) | wartości to nasz wybór |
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
same G, a remis idzie do mniejszego q. (3) „Przy małym E »słaba« nie ma 10 %.” Zgoda; minimum 1 zamiany odróżnia ją od braku zepsucia, a faktyczny odsetek jest logowany.

### R2-D13. Seedy i stałe analiz (#17, #22, R16) — uzupełnia G1-O2, G1-V9, G1-V19

| Opcja | Treść | Koszt | Ryzyko |
|---|---|---|---|
| (a) | Selekcja: seedy **1–30**; pilotaże: **31–60**. Krzywe P4 na celach: po G6b, seedy **122–151**, punkty q\* i q = 0 z ramion głównych. `TOST_SEED_V006 = 20261122` | 0,8 worker-h | P4 nie wpływa na q\*, co pilnuje hash |
| (b) | P4 na 60 seedach | 1,6 worker-h | mała korzyść dla krzywej opisowej |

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
| (a) | **Opisowo, bez testów i p-value:** δ z 90 % przedziałem bootstrap (jak TOST: 4 000 powtórzeń, warstwowo, seed 20261122) per rodzina (JAHS, FCNet, NB201, NHB) oraz po pominięciu każdej rodziny. Wniosek ograniczony do badanych przestrzeni | 0 | brak testu klasy problemów |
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
| (a) | **Osobna selekcja q_r\* dla grafu losowego** (ta sama siatka, reguła, foldy; 30 seedów dev, graf per run ze strumienia seed + 10⁶). Komparator H2 = nowe ramię „losowy(q_r\*)”. „Losowa” z G1-V7 przy q\* zostaje opisowo | G1-V7 bez zmian; G1-T3 (+1 ramię); G6b obejmuje q_r\* | selekcja 3 600 runów ≈ 0,59 + ramię ≤ 0,74 + pomiar cieniowy ≈ 0,22 = **≈ 1,55 worker-h** | H2 porównuje różne gęstości |
| (b) | Bez strojenia; wniosek „ranking lepszy od grafu losowego **przy tej samej gęstości**” | tekst H2 | 0 | gęstość pochodzi ze strojenia rankingu; wprost zakazane jest tylko wnioskowanie o ogólnej przewadze |
| (c) | H2 opisowo, bez testu | R2-D1 | 0 | brak testu treści grafu |

**Algorytm (a).** Dla foldu: mediany miary G1-V2 grafu losowego po q z siatki selekcji; q_r\* = argmin; remis → mniejsze q. Gdy q_r\* = q\*, oba ramiona losowe są
identyczne przy tym samym strumieniu i liczone raz. NHB: q_r\* z NB201, jak q\* (G1-O11). II-Plus: H2 nie obowiązuje (R2-D3).

- **W:** selekcja q_r\* nie czyta bazy wiedzy; q_r\* w hashu G6b; przy q_r\* = q\* historia ramion jest identyczna.
- **Literatura:** brak źródła.
- **Zależność:** nie zależy od a–d.
- **Rekomendacja: (a).** Spełnia §3 dosłownie za ≈ 1,55 worker-h, a na syntetyku zmienia δ tylko o 0,005.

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
| (b) | **k = max(⌈q·\|P⁺\|/100⌉, min(3, \|P⁺\|))** | 15/48 | 15/48 | 0,68 | próg 3 to nasz wybór |
| (c) | k ≥ max(3, ⌈0,1·\|P⁺\|⌉) | 13/48 | 13/48 | 0,68 | druga stała, zysk mały |
| (d) | Selekcja tylko po q ≥ 20 | 12/48 | 13/48 | 0,51 | 4 punkty selekcji; małe grafy wykluczone także przy 45 parach |

- **Skutki (b):** G1-V4, G1-O1, R2-D12 (wzór k), R2-D20. Koszt: 0. Własność k(q) niemalejące zostaje. Przy |P⁺| < 3: k = |P⁺|.
- **W:** k ≥ min(3, |P⁺|) dla każdego q > 0 z siatki selekcji; log odsetka foldów na progu.
- **Literatura:** brak źródła dla progu. „Only the strongest dependencies” (`przewozniczek2025walsh` §1) nie wyznacza liczby krawędzi.
- **Zależność:** nie zależy od a–d.
- **Rekomendacja: (b).** Jedna stała usuwa grafy nieodróżnialne od q = 0 i zmniejsza udział foldów z k\* ≤ 3 z 33/48 do 15/48. Próg nie rozwiązuje przyczyny: q = 0 nadal jest lepsze w 41/48, co rozstrzyga H3.

**Zarzuty.** (1) „Próg 3 dobrano po obejrzeniu syntetyku.” Tak, jawnie i bez danych benchmarków; jest stałą do G6a. (2) „Wymuszacie graf gorszy od mniejszego.” Tak, bo pytanie brzmi, czy graf
pomaga; H3 pokazuje koszt tego wymuszenia. (3) „15/48 foldów nadal jest na progu.” Zgoda, dlatego raportujemy ten odsetek, a przy dużym udziale wniosek o wiedzy pozostaje słaby.

## 5. Wspólne przyczyny i kolejność wdrażania

**Wspólne przyczyny.**
1. **Skutki decyzji liczono osobno.** D8 + D13 dały G = ∅ na II-Plus, a D19 + D4 uczyniły q = 0 kandydatem. Naprawa u źródła: R2-D1–D3, D20, D21 oraz tabela w §6.
2. **Pojęcie „dane źródłowe” obejmuje instancje docelowe innych foldów.** Naprawa: R2-D5.
3. **Etap G6 łączy zamrożenie procedury i zamrożenie danych.** Naprawa: R2-D4.
4. **Stałe zostawione na później.** Naprawa: R2-D12, D13, D21.

**Kolejność.**
1. R2-P1 (odsyłacz wskazuje nieistniejący plik).
2. R2-D5, potem R2-D3, R2-D2, R2-D21, R2-D12 (dane, warstwy, q, stałe grafu).
3. R2-D20, R2-D1, R2-D9 (komparatory i hipotezy).
4. R2-D4, R2-D6, R2-D10, R2-D13 (kolejność, cele, margines, seedy).
5. R2-D7, D8, D11, D14, D15 (mechanizm i koszty).
6. R2-D16–D19, potem pozostałe R2-Pn.

**Próba obalenia rekomendacji.**
- **Nie przetrwało:** „hipoteza główna = graf vs losowy” (moc ≈ 0,09–0,20, R2-D1 (b)); mój pilotaż na wszystkich źródłach (R2-D5); licznik leniwej dominacji z fixes-2 (R2-D7); zdanie „żadna decyzja nie stoi na m1 / m4” (R2-P12).
- **Przetrwało częściowo:** wykluczenie q = 0 usuwa degenerację, ale selekcja idzie ku najmniejszym grafom (R2-D21). Próg k ≥ 3 tego nie leczy, tylko ogranicza.
- **Sprawdzone po poprawkach:** Holm trzyma FWER; zależność „Y przed G6a” wymusiła przeniesienie celów NB201 i pilotażu przed G6a (R2-D4, D10). Bez tego R2-D10 byłoby sprzeczne z R2-D4.

## 6. Spójność po wdrożeniu wszystkich rekomendacji

**Zmienione ID:** G1-T3, T6, V1, V2, V4, V7, V9, V10, V12 (treść bez zmian, nowe ramię), V13, V14, V17, V19 (odsyłacz), O1, O2, O4 (znaczenie „po G6”), O14, kroki 3, 5, 11, Z-7. **Nowy wpis: G1-V20.**

**Ramiona (12):** V0, V0-v005-order, KG, NKG-zamknięty, kontrola q = 0, NKG-1/x, losowa(q\*), słaba, zła, losowy(q_r\*), oracle KG, oracle NKG-zamknięty. Na II-Plus 4: V0, KG, NKG-1/x, oracle KG.

**Seedy.** Selekcja 1–30; pilotaże, w tym Y, 31–60; cele kanoniczne 62–91; ramiona testowe 122–181; krzywe P4 122–151 (podzbiór testowych, po G6b, bez wpływu na q\*). Zbiory dev, celów i testowe są rozłączne.

| Liczba | Przed | Po | Rachunek |
|---|---|---|---|
| Runy główne | 9 × 10 × 60 = 5 400 | **6 720** | 12 × 9 × 60 = 6 480 + II-Plus 4 × 60 = 240 |
| Warstwy H1, H2, H3 | 10 / — / — | **9 / 9 / 9** | TOST KG: nadal 10 |
| MDE H1, 80 %, dwustronnie | 0,094 | **0,099** | SE = √(121/(3·3600)/9) = 0,0353 |
| Ramiona, 9 przestrzeni | 6,67 worker-h | **8,89** | 12 × 6,67/9 |
| Selekcja q\* i q_r\* | 4 800 runów, 0,79 | **7 200 runów, 1,19** | 2 × 20 × 6 × 30; 2 × 0,79 × 6/8 |
| Krzywe P4 | 0,8 | **≤ 0,8** | punkty q\*, q = 0 z ramion głównych |
| Pomiar cieniowy JAHS | nieliczony | **≈ 2,73** [SZACUNEK] | R2-D11, proxy u = 10 % |
| Baza JAHS | — | ≈ 0,13 | 3 × 8 × 713 × 0,0272 s |
| Cele NB201 i pilotaż Y | — | ≈ 0,02 | po 60 runów przy b = 100 |
| **Tor G bez awarii, bez II-Plus** | ≈ 8 | **≈ 13,8 worker-h** | zegar ≈ 2,3 h przy 6 workerach; ≈ 2,0 % z 701,6 h |
| Ryzyko awarii mostu JAHS | do ≈ +29 | proporcjonalnie więcej: NIESPRAWDZONE | `plan:46` |
| GPU (n = 8, s = 2) | 136–313 GPU-h | **bez zmian**; n zamrożone w G6a | [SZACUNEK], czas na RTX 4090 NIESPRAWDZONY |

Można pominąć, ze stratą: V0-v005-order (0,74, kontrola R2-D8), selekcję i ramię q_r\* (≈ 1,55, zgodność H2 z §3), pomiar cieniowy na JAHS (≈ 2,73, trafność na JAHS). Powtórka baseline'ów v005 i treningów G1-15 nie jest potrzebna.

**Sprawdzenie spójności rekomendacji.**

| Para | Wynik |
|---|---|
| R2-D1 ↔ D3 | H1–H3 na 9 warstwach; II-Plus bez ramion NKG-zamkniętego |
| R2-D1 ↔ D20 | H2 używa losowy(q_r\*); „losowa” z G1-V7 opisowo |
| R2-D2 ↔ D12 ↔ D21 | Selekcja po {5, …, 75}; k z progiem min(3, \|P⁺\|); q = 0 tylko jako kontrola |
| R2-D4 ↔ D10 ↔ D6 | n, Y i cele NB201 przed G6a; bazy, q\*, q_r\*, cele II-Plus w G6b |
| R2-D5 ↔ D10, D21 | Decyzje globalne tylko z NB201 źródłowego. Selekcja q\* per fold zostaje czysta. R2-D21 opiera się wyłącznie na syntetyku |
| R2-D7 ↔ D11 | Pomiar cieniowy i `virtual` nie zmieniają historii (osobne W) |
| R2-D9 ↔ D1 | Wszystkie testy dwustronne; bramka wymaga znaku na korzyść NKG |
| R2-D11 ↔ D20 | 12 ramion w koszcie pomiaru cieniowego |
| R2-D13 ↔ D4 | P4 po G6b; q\* w hashu wcześniej |

Sprzeczności po tych sprawdzeniach nie znalazłem. Ten sam wniosek w fixes-0 okazał się błędny, więc przegląd niezależny przed G6a pozostaje uzasadniony.

**Pozostają [otwarte]:** wszystkie R2-D1–D21 i R2-P1–P19; plan przy (b-1) z pilotażem s; PAR2 / PAR10; PDF-y: COCO, van Elteren, Romano, Bartz-Beielstein, Nosek, Holm i źródło procedury bramkowej; odpowiedzi a–d.

## 7. Wpisy proponowane do `v007-ideas.md`

| Data | Pomysł | Skąd |
|---|---|---|
| 2026-11-22 | Wariant „model separowalny na start” (G = ∅, bez weryfikacji) jako tani tryb P3-eLyMPuS przy b ≤ 100, z przełączeniem na weryfikację po wyczerpaniu ruchów | R2-D1, rachunek A (δ = +0,518 vs V0 na syntetyku) |
| 2026-11-22 | Wpisy częściowe eLyMPuS: liczyć tylko wartości potrzebne do porównania | R2-D7 (b) |
| 2026-11-22 | Test „graf vs losowy” z mocą na δ ≈ 0,04 (≈ 360 seedów na ramię) | R2-D1 |
| 2026-11-22 | Reguła wyboru q bez strojenia na benchmarku albo selekcja po zysku nad grafem losowym tej samej gęstości | R2-D2 (c), R2-D21 |

## 8. Czego nie sprawdziłem i dlaczego

- **Efekty na prawdziwych przestrzeniach:** NIESPRAWDZONE. Rachunki A–C, H, L, S to funkcje syntetyczne albo model normalny; nowe spojrzenie na instancje docelowe jest zabronione, a kodu v006 jeszcze nie ma.
- **`m1` i `m4` z r1:** celowo nieuruchomione (R2-D5). Zysk 0 na JAHS potwierdziłem dowodem i kodem na syntetycznym f2, MDE wzorem i symulacją z r2.
- **Dowód braku cyklu przy G1-O3:** nie mam go. Mam 0 cykli w 62 800 wywołaniach (1 080 runów, 36 krajobrazów).
- **Kontrola błędu kierunku w bramce Holma:** bez dowodu; symulacja przy δ₂ = δ₃ = −0,10 dała 0,0000.
- **Numer arXiv COCO:** `rej:83` podaje 1605.03560, a `refs.bib:11` przy `Hansen2016b` 1603.08785. Czy to ta sama praca: **NIESPRAWDZONE**, bo próba otwarcia obu stron arXiv została zablokowana przez uprawnienia sesji. Rozstrzygnąć przy dodawaniu PDF-u.
- **Koszt NHB-II-Plus, czas treningu na RTX 4090, zimny start mostu, faktyczny udział par nieznanych w NKG-1/x:** NIESPRAWDZONE; wymagają adaptera, pilotażu lub kodu v006.
- **Wagi f2 na JAHS:** wziąłem z `v006-g0-literature.md:124` i F-5; tablicy `jahs_param_counts.json` nie otwierałem (wartości instancji docelowych).
- **PDF-y:** COCO, van Elteren, Romano, Bartz-Beielstein, Nosek, Holm: brak w `notes/articles` (wyszukanie po nazwie pliku). Nosek nie ma też wpisu w `refs.bib`.
- **Cytaty sprawdzone w PDF-ach:** noisedpx s. 4, Hauschild s. 14, Kitchenham s. 28. Pozostałe cytaty z r1, r2 i fixes-2 przyjąłem bez ponownego sprawdzenia.
- **Pełna lektura:** nie czytałem w całości `chapters/`, `run_pipeline.py`, substratów, `v005-audit-cards.md` ani wszystkich plików `v006-g0-*`; korzystałem ze wskazanych fragmentów.
- **Odpowiedzi a–d:** brak; zależności oznaczone przy decyzjach.

### Rachunki własne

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

