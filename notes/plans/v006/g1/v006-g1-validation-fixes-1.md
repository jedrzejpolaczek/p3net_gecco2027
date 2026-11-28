# v006 G1: propozycje naprawy po walidacji nr 2 (runda R2, 2026-11-22)

Wejście: `v006-g1-review-1.md` (dalej **r1**, znaleziska #1–#25, N1–N5) i `v006-g1-review-2.md` (**r2**, R1–R23, N1–N8).
Poprzednia runda to `v006-g1-validation-fixes-0.md` (**fixes-0**, D1–D19, P1–P14). Skróty: `rej:N` =
`notes/plans/v006-g1-decisions.md`, `plan:N` = `notes/plans/v006-plan.md`, `elympus.py:N` =
`implementation/lib/src/p3net/v005/elympus.py`.

Oznaczenia: [SPR] · NIESPRAWDZONE · [WNIOSEK] · [SZACUNEK] · [RACHUNEK] · „źródło wtórne”. **Wszystkie R2-Dn są [otwarte]:
nic tu nie jest przyjęte, dopóki autor nie zdecyduje.** Żadnego innego pliku repozytorium nie zmieniłem. Rachunki własne
(A–D) są na funkcjach syntetycznych albo na kolumnie kosztu; skrypty i komendy: §8.

## 1. Podsumowanie

Sprawdziłem 61 wpisów z obu raportów: **45 POTWIERDZONE, 12 CZĘŚCIOWO, 3 JUŻ ROZSTRZYGNIĘTE, 1 NIEROZSTRZYGALNE Z PLIKÓW, 0
ODRZUCONE**. Sześć spraw blokuje zamknięcie G1: identyfikacja H1 (R2-D1), q\* = 0 (R2-D2), NKG-zamknięty na NHB-II-Plus
(R2-D3), kolejność G6 (R2-D4), granica danych dla pilotaży (R2-D5) i brak celów miary (R2-D6). Błędu w zamrożonym kodzie
v005 nie ma: AST 24/24 plików jest identyczne z `c674c91e`, więc baseline'y zachowują status. Rachunki syntetyczne r2
odtworzyły się co do cyfry, ale obie recenzje rekomendują kontrast „graf vs graf losowy”, który ma tam moc tylko ≈ 0,09–0,19
i nie może być jedynym testem. Wykluczenie q = 0 usuwa degenerację, ale na syntetyku pozostała selekcja q jest prawie
nieinformacyjna. Znalazłem też nowy problem: pilotaże „na źródłach” używają instancji, które w innych foldach są celami, co
dotyczy także mojej propozycji z Rewizji 7. Po wdrożeniu rekomendacji tor G ma 11 ramion, 6 180 runów i ≈ 10,6 worker-h bez
awarii i bez NHB-II-Plus (≈ 1,5 % głównego runu v005).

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
| R2 | CZĘŚCIOWO | q\* = 0 i 0 krawędzi w 1 080/1 080: tak. **Dowód „cykl niemożliwy” obowiązuje dla `_find` z v005.** Przy G1-O3 odpowiedź może pochodzić z różnych wpisów, więc dowód nie przechodzi; empirycznie 0 cykli w 62 800 wywołaniach [RACHUNEK B] | tak | R2-D2 |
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

## 3. Propozycje porządkowe (R2-Pn)

Nie zmieniają żadnej decyzji. Tekst nieaktualny przekreślać, nie usuwać. Daty wpisów: data zatwierdzenia.

| ID | Miejsce | Przed | Po |
|---|---|---|---|
| P1 | `rej:125, 127` | `v006-g1-review.md` → `v006-g1-validation-fixes.md` D1–D19 | `v006-g1-review-0.md` → `v006-g1-validation-fixes-0.md` D1–D19. **Pilne:** obecna nazwa wskazywałaby teraz na ten plik R2 |
| P2 | `rej:80` | Razem 9 ramion ≈ 18–45 h serwera [SZACUNEK z planu G7: 2–5 h na ramię] | ~~…~~ → koszt: `plan:46` |
| P3 | `rej:81` | ramiona G: 10 × 4 × 30 = 1 200 runów na ramię | ~~…~~ → 10 × 60 = 600, tylko b = 350 (G1-V3, V11) |
| P4 | `rej:95` | koszt ≈ 4,5 h CPU (G1-14) | ~~…~~ → selekcja przy b = 100 ≈ 0,8 worker-h (G1-14) |
| P5 | `rej:94` | q = 100 % (= θ = 0, pełny graf) | q = 100 % (= wszystkie pary z D > 0, G1-V6 (iv)) |
| P6 | `rej:99` | f1 = średnia z seedów (2–3 seedy) | ~~…~~ → D na seedzie 777, N = 777 vs 888 (G1-V6 (v)) |
| P7 | `rej:61, 98, 99` | „w G3” (pomiary) | „po G4, przed G6a” (po R2-D4; przy innej opcji: „po G4, przed G6”) |
| P8 | `rej:162` | G1-T6 (z rozszerzeniem) | G1-T6 (zawężone 2026-11-22) |
| P9 | `rej:132` | Bartz-Beielstein i in. 2020, s. 22 [SPR] | Bartz-Beielstein i in. 2020, s. 22 — **wymaga PDF-u** (w `notes/articles` brak) |
| P10 | `rej:41` | krawędź przez próg — `przewozniczek2026noisedpx` §2 („if DSM(i,j) > θ then VIG(i,j) = 1”) | definicja **idealnej DSM** — s. 4 („A perfect DSM is a matrix that allows recovering VIG G with the following rule: for some threshold θ if D(g,h) > θ then G(g,h) = 1 else G(g,h) = 0”); użycie progu do budowy bazy = **nasza adaptacja** |
| P11 | `rej:100` | (precedens: „averaging over all available models”, `hauschild2012previous` §4) | (analogia: Hauschild i in. uśredniają statystykę Q_d po modelach, PDF s. 14; uśrednianie siły pary między źródłami = **nasza adaptacja**) |
| P12 | `rej:83` (lista P11) | wpłynęły na G1-7 (L6) i G1-O11 (L5) | wpłynęły na G1-7 (L6), G1-13 i G1-O11 (L5), przez G1-O11 na G1-O13, a regułą odczytu „D ≤ N” słabiej na G1-O9. **L2 i L5 czytały tablicę NHB-II, będącą częścią danych surogatu NHB-II-Plus, więc ujawnienie dotyczy też tej instancji** |
| P13 | `rej:161` | kappa | kappa (Kitchenham §6.2.3 dotyczy decyzji o włączeniu prac; użycie do kodowania „pomiar vs literatura” = **adaptacja**) |
| P14 | `rej:136` (iv) | q per cel | q osobno dla f1 i f2 (nie: per cel rotacji) |
| P15 | `rej:140` | V0 … „eLyMPuS + leniwa dominacja” | V0 = eLyMPuS v005 + pomijanie komórek niepoprawnych (G0-6) + pełny porządek (G1-V12) + leniwa dominacja (G1-V10). W prerejestracji: przesłanka Q7 dotyczy starego V0 |
| P16 | `rej:47` | (w NKG-zamkniętym tylko przez CheckCircuits — G1-T3 …) | (w NKG-zamkniętym tylko przez CheckCircuits; **przy G = ∅ nie powstaje żadna krawędź**: dowód dla `_find` v005, przy G1-O3 0 cykli w 62 800 wywołaniach syntetycznych) |
| P17 | `plan:3` | Stan: szkic do akceptacji autora. | Stan: G0 zamknięte 2026-11-21; G1 w toku (rejestr). |
| P18 | `plan:115` | **kod `c674c91e` bez zmian** (adapter benchmarku jako jedyny nowy kod) | kod metod v005 równy `c674c91e` co do AST (R2-D17); adapter w nowym commicie (`plan:118`) |

## 4. Pytania decyzyjne do autora (R2-Dn)

### R2-D1. Co H1 ma mówić o wiedzy (#1, #18, R1, R6, r1-N3) — ponowne otwarcie G1-V19

**Czego autor nie wiedział przy G1-V19.** Na syntetyku graf losowy przechodzi kontrast H1 prawie jak prawdziwy (δ = +0,161 vs
+0,192), a graf pusty wygrywa najmocniej (+0,518). Po selekcji q > 0 na nowych seedach: ranking vs V0 +0,208 (24/24), losowy
vs V0 +0,180 (24/24), ranking vs losowy **+0,021** [−0,010; +0,051], ranking vs q = 0 **−0,334** (1/24) [RACHUNEK A]. To
mechanizm na syntetyku, nie prognoza dla benchmarków.

| Opcja | Treść | Skutki i miejsca | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Bramka szeregowa:** H1 NKG-zamknięty(q\*) vs V0 → H2 vs graf losowy tej samej gęstości (istniejące ramię G1-V7) → H3 vs kontrola q = 0. Każda dwustronnie, α = 0,05, test G1-V1; kolejna tylko po odrzuceniu poprzedniej na korzyść NKG. H1 opisana jako efekt **pakietu** „graf + brak weryfikacji” | uzupełnia G1-V19, G1-V9 (q = 0 jako ramię na seedach testowych), tabela 2 × 4 | +1 ramię ≈ 0,74 worker-h | H2 ma małą moc |
| (b) | H główna = NKG vs graf losowy; V0 wtórnie | zastępuje H1 w G1-V19 | jak (a) | przy δ = 0,02–0,04 moc ≈ 0,09–0,19 [RACHUNEK], więc główny wynik będzie najpewniej nierozstrzygnięty |
| (c) | H1 bez zmian, tylko zmiana opisu na „pakiet”; kontrole opisowo | G1-V19 (tekst) | 0 | G1-5 pozostaje bez testu |

**Interpretacja przed danymi przy (a)** (horyzont 100, 9 warstw przy R2-D3 (a)):

| Wynik | Wniosek |
|---|---|
| H1: NKG istotnie wolniejszy | Pakiet szkodzi przy b ≤ 100; H2, H3 tylko eksploracyjnie |
| H1 nieodrzucona | Brak potwierdzonej oszczędności; to nie dowód równoważności |
| H1 tak; H2 nieodrzucona lub NKG wolniejszy | Pakiet oszczędza; **wkładu treści grafu nie wykazano** (przy H2 nieodrzuconej: niska moc, raport CI) |
| H1, H2 tak; H3 nieodrzucona lub q = 0 szybsze | Treść grafu pomaga względem losowego, ale graf nie bije braku grafu; zysk głównie z wyłączenia weryfikacji |
| H1, H2, H3 tak | NKG szybszy od V0, grafu losowego i q = 0: wsparcie transferu struktury **w badanych przestrzeniach, przy b ≤ 100** |

Tabela 2 × 4 z fixes-0 (D19) przechodzi do rejestru. Zdanie „Oszczędność daje wiedza o niezależności” zastępuje wiersz z
tabeli wyżej.

- **W:** procedura nie liczy H2 / H3 po nieodrzuceniu poprzedniej; ramię losowe ma tę samą liczbę krawędzi per cel.
- **Literatura:** brak PDF-u o gatekeepingu, więc „wymaga PDF-u”; bez cytowania w tekście, dopóki go nie ma.
- **Zależność:** b) (przy b-1 NKG do przeprojektowania).
- **Rekomendacja: (a).** Zachowuje decyzję o H1, nie zwiększa α i jako jedyna rozróżnia wszystkie cztery wyjaśnienia.

**Zarzuty.** (1) „H2 ma za małą moc.” Tak: 80 % przy δ = 0,04 wymagałoby ≈ 360 seedów na ramię. Dlatego nieodrzucenie H2 nie
jest wnioskiem o braku wkładu. (2) „Bramka ukrywa H2, gdy H1 nie przejdzie.” H2 i H3 są wtedy raportowane jako eksploracyjne.
(3) „Syntetyk przesądza projekt.” Nie przesądza wyniku; pokazuje tylko, że H1 sama nie rozróżnia wyjaśnień, co wynika też z kodu.

### R2-D2. q\* = 0 (#2, R2, r1-N2, r2-N2) — uzupełnia G1-V4

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Selekcja tylko po q > 0** (bez 0 i 100 %). q = 0 zostaje kontrolą i punktem krzywej P4 | G1-V4, G1-O1; θ = ∞ = V0 tylko dla ramienia V0 | selekcja 3 600 zamiast 4 800 runów ≈ 0,59 worker-h | na syntetyku q\* rozkłada się 6/6/6/6 na q = 10/25/50/75, rozstęp median 6,8 ewaluacji |
| (b) | q = 0 dopuszczalne; zapis „q\* = 0 ⇒ fold bez przeniesionej struktury” | G1-V7, O10 tracą treść w tym foldzie | 0 | KG ≡ V0, „equivalent” mechanicznie |
| (c) | Bez selekcji: q ustalone z góry | ponownie otwiera G1-14, G1-V4 | −0,59 worker-h | arbitralne q, brak źródła |

**Algorytm (a).** Wejście: mediany miary G1-V2 dla q ∈ siatka R2-D12 bez 0 i 100. Wyjście: q\* per fold. Remis → mniejsze q.
Jeśli |P⁺| = 0 dla obu celów (brak par z D > 0), fold nie ma grafu: ramię = kontrola q = 0, zapis w logu.

- **W:** q\* ∉ {0, 100}; deterministyczny wybór przy remisie.
- **Literatura:** brak źródła dla wykluczenia.
- **Zależność:** nie zależy od a–d.
- **Rekomendacja: (a).** Jedyna opcja, przy której KG, wersje zepsute i oracle mają treść w każdym foldzie.

**Zarzuty.** (1) „Wykluczacie najlepszy punkt.” Tak, jawnie: q = 0 nie jest wiedzą i jest testowane jako kontrola H3. (2)
„Selekcja po q > 0 to szum.” Możliwe; dlatego raportujemy pełną krzywą P4 i rozrzut q\*. (3) „Czemu nie (c)?” Zmieniałoby
decyzję autora bez dowodu z prawdziwych przestrzeni; syntetyk nie wystarcza.

### R2-D3. NKG-zamknięty na NHB-II-Plus (#3, R4, N1) — uzupełnia G1-V13, G1-V19

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **NKG-zamknięty i jego pochodne nie biegną na II-Plus; H1–H3 na 9 warstwach.** KG, V0, NKG-1/x, oracle KG zostają | G1-V13 („NKG ≈ V0” tylko dla NKG-1/x), G1-T3, G1-V19 | −5 ramion na II-Plus | MDE 0,094 → 0,099 |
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
| (a) | **G6a → treningi → G6b → G7.** G6a: hash kodu, procedur, siatki, reguły q\*, seedów, analiz. Potem treningi G1-15, baza NHB, kappa. G6b: hash baz, n, q\*, celów. Żadnego ramienia G przed G6b | kroki 3, 5, 11; plan:35, :45; G1-O4 zachowane („po G6” = po G6a) | GPU bez zmian (136–313 GPU-h) | wynik kappa przychodzi po G6a |
| (b) | Treningi przed G6 jako jawny wyjątek | otwiera G1-O4 | jw. | ryzyko treningów na niezamrożonej procedurze |
| (c) | Hash tylko procedury, bazy bez hasha | krok 11 | 0 | baza nie jest zamrożona przed runami |

**Reguła dla (a).** Kappa nie zmienia bazy (G1-9: baza jest liczona, literatura kontroluje). Rozbieżności raportujemy. Zmiana
procedury po G6a jest odstępstwem. Skrypty analiz pilotujemy w G6a na bazie zastępczej.

- **W:** hash G6b zawiera hash G6a; znacznik czasu pierwszego runu G7 jest późniejszy niż G6b.
- **Literatura:** brak źródła dla dwuetapowości.
- **Zależność:** treningi nie zależą od a–d, ale użycie bazy NKG tak.
- **Rekomendacja: (a).** Jedyna opcja zgodna jednocześnie z G1-O4, krokiem 5 i zasadą hasha przed runami.

**Zarzuty.** (1) „Dwa zamrożenia to furtka.” Między nimi wolno tylko wykonać procedurę z G6a. (2) „Kappa po G6a nic nie
zmieni.” Tak jest celowo; to kontrola, nie strojenie. (3) „Awaria treningów?” Polityka w R2-D19.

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
„5–10 % budżetu” liczyło kandydatów, nie ewaluacje.

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Reguła per (zmienna, cel) i licznik kontrfaktyczny** (niżej). Zapis: zysk na JAHS = 0 | G1-V10, G1-T7 | 0 | złożoność dla małego zysku |
| (b) | Wpisy częściowe (tylko potrzebne wartości) | łamie Z-E1 | kod + testy | inny algorytm niż eLyMPuS |
| (c) | Usunąć leniwą dominację z v006 | ponownie otwiera G1-T1 pyt. 2 | 0 | traci możliwy zysk poza JAHS (NIESPRAWDZONE) |

**Algorytm (a).** Dla kroku (x, g) i kandydata v:
1. Jeśli f1 dla g jest w tym wywołaniu weryfikowane: kolejność jak v005 (f1, f2), bez pomijania.
2. W przeciwnym razie pytaj f2. Gdy odpowiedź pochodzi z pamięci i kandydat jest ściśle gorszy, nie pytaj o f1.
3. Inaczej pytaj f1.
4. Na końcu kroku (x, g): jeśli był pominięty kandydat i `_compute` f1 nie wykonano, licznik += liczba poprawnych wartości g,
   których genotypów nie ma w `EvalCache`. W każdym innym przypadku += 0.

- **W:** (i) gdy f1 jest weryfikowane, historia = historia bez leniwej dominacji; (ii) na syntetycznym f2 z wagami JAHS licznik = 0.
- **Literatura:** brak (nasz pomysł, raport G0 §4.3).
- **Zależność:** b).
- **Rekomendacja: (a).** Domyka regułę bez otwierania decyzji autora; licznik pokaże, czy (c) ma sens w v007.

**Zarzuty.** (1) „Po co mechanizm z zyskiem 0?” Zero udowodniono tylko dla JAHS. (2) „Licznik to nie kontrfakt.” Tak, to
przybliżenie pierwszego rzędu i tak je nazywamy. (3) „Zaburza H1.” Na JAHS nie; poza JAHS jest częścią pakietu z R2-D1.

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
| (a) | **Y jako przedział** z dwóch modeli cenzury (A: skrócenie całej miary; B: skrócenie tylko osiągniętych celów), na runach V0 z NB201 cifar100 i ImageNet16-120 (R2-D5). m = 0,147 główne, m = 0,33 tylko w suplemencie. Tekst: „KG nie oszczędza więcej niż Y_min–Y_max %” | ≈ 0 (runy selekcji + V0, ≈ 0,05 worker-h) | przeniesienie Y z NB201 to założenie |
| (b) | Zaostrzyć m do wartości z Y | jw. | moc TOST spada (0,85 przy δ = 0,05 już dla 0,147) |
| (c) | Bez Y, tylko δ | 0 | „equivalent” bez jednostki praktycznej |

**Algorytm Y.** Dla r na siatce co 1 pp: przekształć miarę runów V0 modelem A lub B, policz δ względem niezmienionych runów. Y = najmniejsze
r z δ ≥ 0,147. Seed 20261122.

**W:** oba modele zwracają δ = 0 przy r = 0 i δ rosnące z r. **Literatura:** Romano 2006 — wymaga PDF-u; progi to konwencja.
**Zależność:** brak. **Rekomendacja: (a).** Podaje wynik w ewaluacjach i nie zmienia marginesu po fakcie.

**Zarzuty.** (1) „Przedział jest szeroki.” To uczciwy obraz zależności od modelu. (2) „NB201 ≠ JAHS.” Założenie jawne. (3) „Y i tak nie
jest najmniejszym ważnym efektem.” Tak; autor ocenia go przed G6a i może wybrać (b).

### R2-D11. Koszt pomiaru cieniowego (#7, R11) — uzupełnia G1-V17

Liczby [RACHUNEK C, syntetyk, mediany z 120 runów]: zapytania poza budżetem na run przy b = 100: **123** (graf niepusty), 826 (q = 0);
przy b = 350: **1 288** i 7 858. Koszt zapytania JAHS: 0,0305 s (IQR 0,0289–0,0314, 90 runów, `per_run.csv`).

| Opcja | Treść | Koszt JAHS (5 ramion × 180 runów) | Ryzyko |
|---|---|---|---|
| (a) | Jak G1-V17: cały run | ≈ 9,8 worker-h | przekracza koszt ramion |
| (b) | **JAHS: pomiar tylko dla pierwszych 100 ewaluacji** (horyzont H1); tablice: cały run; kontrola q = 0 bez pomiaru | ≈ 0,94 worker-h | brak trafności na JAHS przy b > 100 |
| (c) | Próbka 10 % runów przez cały run | ≈ 1,0 worker-h | mniejsza próba na fold |

**W:** historia z pomiarem = historia bez niego. **Literatura:** brak. **Zależność:** c) (znaczenie błędu). **Rekomendacja: (b).** Mierzy
tam, gdzie stoi hipoteza, i obniża koszt ≈ 10 razy.

**Zarzuty.** (1) „Syntetyk zaniża liczbę zapytań.” Możliwe, stąd pilotaż kosztu przed G7. (2) „Bez trafności przy 350.” Ten horyzont jest
eksploracyjny. (3) „Różny zakres między przestrzeniami.” Zapisany w prerejestracji; porównania trafności w horyzoncie 100.

### R2-D12. Stałe siatki q i wersji zepsutych (#14, R16, R17) — uzupełnia G1-O1, G1-V7

| Opcja | Treść | Ryzyko |
|---|---|---|
| (a) | **Siatka q = {0, 5, 10, 20, 35, 50, 75, 100}**; selekcja na {5, 10, 20, 35, 50, 75}. Liczba krawędzi k = ⌈q·\|P⁺\|/100⌉, P⁺ = pary z D > 0 per cel | wartości to nasz wybór |
| (b) | Siatka równomierna {0, 15, 30, 45, 60, 75, 90, 100} | słabo pokrywa rzadkie grafy (G1-13) |

**Algorytm zepsucia (a).** Wejście: E, Ē = pozostałe pary, f ∈ {0,1; 0,5}. Liczba zamian s = min(⌈f·|E|⌉, |E|, |Ē|). Losuj s z E i s z Ē
strumieniem seed + 10⁶, zamień stany. Losowa: |E| krawędzi jednostajnie z wszystkich par. Gdy E = ∅ dla celu: wersje zepsute tego
celu = ∅, log. Remis na progu: wszystkie pary z D ≥ D_progu (G1-V6 (iv)).

**W:** k(q) niemalejące; gęstość stała; determinizm przy tym samym seedzie. **Koszt:** 0. **Literatura:** brak źródła dla wartości.
**Zależność:** brak. **Rekomendacja: (a).** Gęstsza przy małych q, gdzie zgodnie z G1-13 ma leżeć baza.

**Zarzuty.** (1) „Siatka arbitralna.” Tak, zamrożona przed danymi; pełna krzywa P4. (2) „Przy 15 parach punkty się sklejają.” Te same k dają te
same G, a remis idzie do mniejszego q. (3) „⌈⌉ zawyża małe zepsucia.” Gwarantuje co najmniej 1 zamianę, inaczej „słaba” = brak zepsucia.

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
| (a) | **Opisowo per rodzina** (JAHS, FCNet, NB201, NHB) + analiza „bez jednej rodziny” (van Elteren, eksploracyjnie). Wniosek ograniczony do badanych przestrzeni | 0 | brak testu klasy problemów |
| (b) | Hipoteza na poziomie rodzin | 0 | 4 jednostki, brak mocy |

**W:** skrypt zwraca 4 wyniki bez jednej rodziny. **Literatura:** brak. **Zależność:** brak. **Rekomendacja: (a).**

**Zarzuty.** (1) „Efekt z jednej rodziny.” Analiza to pokaże. (2) „Eksploracyjne nic nie dowodzi.” Ogranicza wniosek, nie rozszerza go. (3) „7/10 wagi to dwie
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

## 5. Wspólne przyczyny i kolejność wdrażania

**Wspólne przyczyny.**
1. **Skutki decyzji liczono osobno.** D8 + D13 dały G = ∅ na II-Plus, a D19 + D4 uczyniły q = 0 kandydatem. Naprawa u źródła: R2-D1–D3 oraz tabela w §6.
2. **Pojęcie „dane źródłowe” obejmuje instancje docelowe innych foldów.** Naprawa: R2-D5.
3. **Etap G6 łączy zamrożenie procedury i zamrożenie danych.** Naprawa: R2-D4.
4. **Stałe zostawione na później.** Naprawa: R2-D12, D13.

**Kolejność.**
1. R2-P1 (odsyłacz wskazuje teraz zły plik).
2. R2-D5, potem R2-D3, R2-D2, R2-D1 (definiują ramiona i hipotezy).
3. R2-D4, R2-D6 (kolejność i cele).
4. R2-D9, D10, D12, D13 (statystyka i stałe).
5. R2-D7, D8, D11, D14, D15 (mechanizm i koszty).
6. R2-D16–D19, potem pozostałe R2-Pn.

**Próba obalenia rekomendacji.** Rekomendacja obu recenzji „hipoteza główna = graf vs losowy” nie przetrwała: moc ≈ 0,09–0,19 (R2-D1 (b)). Wycofałem własną propozycję
pilotażu na wszystkich źródłach (R2-D5). Założenie „wykluczenie q = 0 przywraca sensowną selekcję” przetrwało tylko częściowo: usuwa degenerację, ale na syntetyku nie daje
wyraźnego optimum (R2-D2). Sprzeczności między rekomendacjami nie znalazłem po sprawdzeniu ramion, seedów i kolejności w §6; zastrzegam, że taki sam wniosek w fixes-0 okazał się błędny.

## 6. Spójność po wdrożeniu wszystkich rekomendacji

**Zmienione ID:** G1-T3, T6, V1, V2, V4, V7, V9, V10, V12 (bez zmiany treści, nowe ramię), V13, V14, V17, V19, O1, O2, O4 (znaczenie „po G6”), O14, kroki 3, 5, 11, Z-7.

**Ramiona (11):** V0, V0-v005-order, KG, NKG-zamknięty, kontrola q = 0, NKG-1/x, 3 zepsute, oracle KG, oracle NKG-zamknięty.

| Liczba | Przed | Po | Rachunek |
|---|---|---|---|
| Runy główne | 9 × 10 × 60 = 5 400 | **6 180** | 11 × 9 × 60 = 5 940 + II-Plus 4 ramiona (V0, KG, NKG-1/x, oracle KG) × 60 = 240 |
| Warstwy H1 | 10 | **9** | R2-D3 |
| MDE H1, 80 %, dwustronnie | 0,094 | **0,099** | SE = √(121/(3·3600)/9) = 0,0353 |
| Ramiona, 9 przestrzeni | 6,67 worker-h | **8,15** | 11 × 6,67/9 |
| Selekcja q\* | 4 800 runów, 0,79 | **3 600 runów, 0,59** | 6/8 |
| Krzywe P4 | 0,8 | **≤ 0,8** | punkty q\*, q = 0 z ramion głównych |
| Pomiar cieniowy JAHS | nieliczony | **≈ 0,94** [SZACUNEK] | 123 × 0,0305 s × 900 runów |
| Baza JAHS + cele NB201 | — | **≈ 0,14** | 0,13 + ≤ 0,01 |
| **Tor G bez awarii, bez II-Plus** | ≈ 8 | **≈ 10,6 worker-h** | zegar ≈ 1,8 h przy 6 workerach; ≈ 1,5 % z 701,6 h |
| Ryzyko awarii mostu JAHS | do ≈ +29 | proporcjonalnie więcej: NIESPRAWDZONE | `plan:46` |
| GPU (n = 8, s = 2) | 136–313 GPU-h | **bez zmian** | [SZACUNEK], czas na RTX 4090 NIESPRAWDZONY |

Koszt można pominąć: V0-v005-order (0,74) i pomiar cieniowy na JAHS (0,94), z utratą odpowiednio kontroli R2-D8 i trafności na JAHS. Powtórka baseline'ów v005 i treningów
G1-15 nie jest potrzebna.

**Pozostają [otwarte]:** wszystkie R2-D1–D19; moment selekcji q\* (krok 11; przy R2-D4 (a) naturalnie między G6a i G6b); plan przy (b-1) z pilotażem s; PAR2 / PAR10; PDF-y COCO, van Elterena, Romano,
Bartz-Beielsteina; odpowiedzi a–d.

## 7. Wpisy proponowane do `v007-ideas.md`

| Data | Pomysł | Skąd |
|---|---|---|
| 2026-11-22 | Wariant „model separowalny na start” (G = ∅, bez weryfikacji) jako tani tryb P3-eLyMPuS przy b ≤ 100, z przełączeniem na weryfikację po wyczerpaniu ruchów | R2-D1, rachunek A (δ = +0,518 vs V0 na syntetyku) |
| 2026-11-22 | Wpisy częściowe eLyMPuS: liczyć tylko wartości potrzebne do porównania, co daje leniwej dominacji realny zysk | R2-D7 (b) |
| 2026-11-22 | Test „graf vs losowy” z mocą na δ ≈ 0,04 (≈ 360 seedów na ramię) | R2-D1 |
| 2026-11-22 | Reguła wyboru q bez strojenia na benchmarku (np. z rozkładu D), jeśli selekcja okaże się nieinformacyjna | R2-D2 (c) |

## 8. Czego nie sprawdziłem i dlaczego

- **Efekty na prawdziwych przestrzeniach:** NIESPRAWDZONE. Rachunki A–C to funkcje syntetyczne; nowe spojrzenie na instancje docelowe jest zabronione, a kodu v006 jeszcze nie ma.
- **`m1` i `m4` z r1:** celowo nieuruchomione (R2-D5). Zysk 0 na JAHS potwierdziłem dowodem, MDE wzorem i symulacją z r2.
- **Dowód braku cyklu przy G1-O3:** nie mam go. Mam 0 cykli w 62 800 wywołaniach (1 080 runów, 36 krajobrazów).
- **Koszt NHB-II-Plus, czas treningu na RTX 4090, zimny start mostu:** NIESPRAWDZONE; wymagają adaptera lub pilotażu.
- **Wagi f2 na JAHS:** wziąłem z `v006-g0-literature.md:124` i F-5; tablicy `jahs_param_counts.json` nie otwierałem (wartości instancji docelowych).
- **PDF-y:** COCO (Hansen), van Elteren, Romano, Bartz-Beielstein, Nosek: brak w `notes/articles` (wyszukanie po nazwie pliku). Literatury o gatekeepingu nie szukałem.
- **Cytaty sprawdzone w PDF-ach w tej rundzie:** noisedpx s. 4, Hauschild s. 14, Kitchenham s. 28. Pozostałe cytaty z tabel r1 i r2 przyjąłem bez ponownego sprawdzenia.
- **Pełna lektura:** nie czytałem w całości `chapters/`, `run_pipeline.py`, substratów, `v005-audit-cards.md` ani wszystkich plików `v006-g0-*`; korzystałem ze wskazanych fragmentów.
- **Odpowiedzi a–d:** brak; zależności oznaczone przy decyzjach.

### Rachunki własne

Uruchamiane poza repozytorium, z `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1`, seed główny 20261122; łącznie kilka minut CPU. Wymagają skryptów `mech_sim.py` i `qsel.py` z
Załącznika A `v006-g1-review-2.md` (najpierw `python mech_sim.py 36 30 mech.csv`, `python qsel.py`).

```
python r2_sel.py     # A: q* bez 0; ranking vs losowy, q=0, V0 na nowych seedach
python r2_o3.py      # B: cykle przy G pustym i regule G1-O3
python r2_shadow.py  # C: zapytania cieniowe przy b = 100 i 350
python r2_cost.py    # D: koszt ewaluacji JAHS, moc analityczna 10 vs 9 warstw
```

Wyniki:

```
A  q* bez 0: {10: 6, 25: 6, 50: 6, 75: 6}; rozstęp median po q>0: mediana 6,83, IQR [5,2; 10,9]
   ranking vs losowy +0,021 [-0,010; +0,051], >0: 16/24; surowo 0,97 ewaluacji
   ranking vs q=0    -0,334 [-0,401; -0,263], >0: 1/24
   ranking vs V0     +0,208 [+0,174; +0,246], >0: 24/24
   losowy vs V0      +0,180 [+0,149; +0,213], >0: 24/24
B  G pusty + G1-O3: 1 080 runów, 62 800 wywołań FIHC, 0 runów z CheckCircuits, 0 z krawędzią
C  zapytania poza budżetem (mediana, n = 120): b=100: q0 826, graf 123; b=350: q0 7 858, graf 1 288
D  JAHS 0,0305 s/ewaluację (IQR 0,0289–0,0314, n = 90)
   10 warstw: SE 0,0335, MDE 0,083 / 0,094; 9 warstw: SE 0,0353, MDE 0,088 / 0,099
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

#### r2_shadow.py

```python
"""R2-C: distinct shadow queries outside the budget at b = 100 and 350 (12 landscapes x 10 seeds). Synthetic."""
import random
import pandas as pd
from mech_sim import *


class Sh(Cnt):
    Q = set()

    def _pc_gen(self, x, var, value, verify):
        xv = tuple(x.values)
        if not verify and self._find(xv, var) is not None:
            Sh.Q.add(xv)
            Sh.Q.add(xv[:var] + (value,) + xv[var + 1:])
        return (yield from ELyMPuS._pc_gen(self, x, var, value, verify))


o = []
for b in (100, 350):
    for li in range(0, 36, 3):
        L = Land(20261122 + li, [.1, .3, .6][li % 3], 0)
        for kind, G in (('q0', []), ('true', L.E)):
            for s in range(10):
                Sh.Q = set()
                rng = random.Random(5000 + s)
                m = P3ELyMPuS(SPACE, b, rng)
                m.elympus = (Sh(m.domains, rng), Sh(m.domains, rng))
                m.schedule = NoVerify()
                m.pyramid.known = vig_known(m.elympus)
                for a, c in G:
                    m.elympus[0].vig[a].add(c)
                    m.elympus[0].vig[c].add(a)
                st = RunState()
                H = set()
                while True:
                    p = m.propose(st)
                    if not p:
                        break
                    H |= {g.values for g in p}
                    m.update(st, [Observation(genotype=g, objectives=L(g)) for g in p])
                o.append((b, kind, len(Sh.Q - H)))
print(pd.DataFrame(o, columns=['b', 'k', 'x']).groupby(['b', 'k']).x.describe(percentiles=[.25, .5, .75])[['count', '25%', '50%', '75%', 'max']].round(0))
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

