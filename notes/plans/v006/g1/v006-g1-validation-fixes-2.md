# v006 G1: propozycje naprawy po drugiej walidacji (2026-11-22)

Wejście: `v006-g1-review-1.md` (#1–#25, N1–N5) i `v006-g1-review-2.md` (R1–R23, N1–N8). Pliki nazwane w rejestrze
`v006-g1-review.md` i `v006-g1-validation-fixes.md` mają dziś przyrostek `-0`. Nic poza tym plikiem nie zostało zmienione.
Żadna propozycja nie jest przyjęta: wszystko poniżej czeka na decyzję autora **[otwarte]**.

Skróty: `rej:N` = `notes/plans/v006-g1-decisions.md`, `plan:N` = `notes/plans/v006-plan.md`, `fixes:N` =
`notes/plans/v006-g1-validation-fixes-0.md`, `elympus.py:N` = `implementation/lib/src/p3net/v005/elympus.py`.
Oznaczenia: [SPR] · NIESPRAWDZONE · [WNIOSEK] · [SZACUNEK] · [RACHUNEK] · „źródło wtórne”. V1–V4 = moje rachunki (Załącznik A).

## 1. Podsumowanie

Z 61 pozycji obu raportów **45 potwierdzam, 14 potwierdzam częściowo, 1 jest już rozstrzygnięta, 1 jest nierozstrzygalna
z plików, a żadnej nie odrzucam**. Zamknięcie G1 blokuje pięć spraw: H1 nie izoluje wiedzy (R2-D1), q\* może wynosić 0
(R2-D2), NKG-zamknięty jest sprzeczny na NHB-II-Plus (R2-D3), kolejność G6 jest niewykonalna (R2-D4) i brakuje celów miary
na trzech instancjach (R2-D5). Pozostałe R2-D6–R2-D15 też muszą zapaść w G1, ale nie podważają sensu eksperymentu.
Kodu v005 nic nie unieważnia: 24 pliki mają AST identyczne z `c674c91e` po pominięciu docstringów (V3), więc baseline'y
zachowują status. Rachunki syntetyczne testerów odtworzyły się co do cyfry, ale jeden opis był błędny: krajobrazy
„czysto epistatyczne” miały 38,6 % wariancji w efektach głównych, a po ich usunięciu q\* = 0 wygrywa nadal w 12/12 (V1).
Po wdrożeniu rekomendacji tor G to 11 ramion i ≈ 12 worker-h zamiast ≈ 8, bez dodatkowych treningów GPU.
Najważniejsza konsekwencja: na syntetyku teza „transfer struktury” **nie przechodzi** poprawionego testu, więc wynik
negatywny na benchmarkach jest realny i musi mieć interpretację zapisaną przed danymi.

## 2. Tabela weryfikacji

Odtworzenie: **T** = uruchomiłem skrypt testera i dostałem te same liczby; **K** = sprawdziłem w kodzie, pliku lub PDF-ie;
**L** = dowód logiczny zastępuje pomiar; **N** = celowo nie powtórzyłem (nowe spojrzenie na instancję docelową, G1-T6).

### Raport 1

| # | Werdykt | Uzasadnienie z dowodem | Odtw. |
|---|---|---|---|
| 1 | POTWIERDZONE | `elympus.py:92-93`, rej:149. Pusty graf bez weryfikacji: 37–38 wywołań FIHC, V0: 0–1 (`m2_fihc`) | T |
| 2 | POTWIERDZONE | rej:134 wyklucza tylko q = 100 %, remis → mniejsze q | K, T |
| 3 | POTWIERDZONE | rej:80, :138, :143, :183 | K |
| 4 | POTWIERDZONE | rej:97, :159, :161, :167; plan:35 | K |
| 5 | POTWIERDZONE | Dowód: z konwolucji poprawnym kandydatem o mniejszym f2 jest `skip`; z operacji zerowej poprawny remis daje inna operacja zerowa (`none`→`skip`, `skip`→`avg_pool`, `avg_pool`→`skip`). Zamiana na `skip` nie psuje ścieżki. Zmienne HP nie wchodzą do f2 (F-5, `v006-g0-options.md`). Skoro nie każdy kandydat jest ściśle gorszy, `_compute` f1 i tak się wykona. Pomiaru 0 / 91 704 nie powtarzałem | L, N |
| 6 | POTWIERDZONE | rej:10, :138, :140: reguła dotyczy „wywołania”, a weryfikacja NKG-1/x jest per zmienna | K |
| 7 | CZĘŚCIOWO | Liczby zapytań się zgadzają (108 / 374 / 1 835 / 9 211). Oba raporty liczą jednak tylko 5 ramion rodziny NKG-zamknięty, a rej:147 obejmuje **każdą** odpowiedź bez weryfikacji, także NKG-1/x, KG i V0 od 3. wywołania | T, K |
| 8 | CZĘŚCIOWO | Efekt na syntetyku potwierdzony (krawędzie 2,36 → 3,49). Wpływ na H1 na benchmarkach: NIESPRAWDZONE | T |
| 9 | POTWIERDZONE | rej:131, :149 nie podają strony testu | K |
| 10 | CZĘŚCIOWO | Zależność δ od modelu cenzury jest prawdziwa (fixes:576 vs `m4_power`). Liczb z `m4_power` nie powtarzałem (R2-D11) | K, N |
| 11 | POTWIERDZONE | `per_run.csv`: 9 przestrzeni, z NB201 tylko `nas_bench_201_v005` | K |
| 12 | POTWIERDZONE | rej:132; plan:115; reguła zgubiona między fixes:172 a :175 | K |
| 13 | POTWIERDZONE | rej:83 bez II-Plus; Hirose 2026, PDF s. 5: „combined them with the existing NAS-HPO-Bench-II tabular dataset” | K |
| 14 | CZĘŚCIOWO | Remisy i D = 0 zamknęło D6 (fixes:266). Wartości siatki i zaokrąglenia nadal brak (rej:94, :137) | K |
| 15 | POTWIERDZONE | rej:122, plan:112 vs rej:144 | K |
| 16 | CZĘŚCIOWO | Pokrycie seedów zamknięte (D6 (v)). Sprzeczny zapis rej:99 vs rej:136 został | K |
| 17 | CZĘŚCIOWO | Liczba runów jest w fixes:312 (8 q × 10 × 30). Brak informacji, które seedy | K |
| 18 | POTWIERDZONE | rej:149 odsyła do fixes:608-613 | K |
| 19 | POTWIERDZONE | rej:80, :81, :95 | K |
| 20 | POTWIERDZONE | rej:162 vs rej:83 | K |
| 21 | CZĘŚCIOWO | Treść naprawiona w G1-V6 (iv); opis w rej:94 został | K |
| 22 | POTWIERDZONE | rej:149 bez seeda bootstrapu | K |
| 23 | POTWIERDZONE | noisedpx, PDF s. 4: „A perfect DSM is a matrix that allows recovering VIG G with the following rule: for some threshold θ if D(g,h)>θ then G(g,h)= 1” | K |
| 24 | POTWIERDZONE | Kitchenham, PDF s. 28: „inclusion decisions […] agreement between researchers can be measured using the Cohen Kappa statistic” | K |
| 25 | POTWIERDZONE | rej:63, :140, :142: nowy V0 ma trzy zmiany względem v005 | K |
| N1 | POTWIERDZONE | = #3 (fixes:301, :379-382) | K |
| N2 | POTWIERDZONE | = #2; rej:48 „θ = ∞ = zwykły eLyMPuS” nie zachodzi na NKG-zamkniętym | K |
| N3 | POTWIERDZONE | fixes:610: teza przyczynowa bez kontroli | K |
| N4 | POTWIERDZONE | `elympus.py:94, 200-206`; wynika z dowodu przy #5 | K, L |
| N5 | POTWIERDZONE | `v006-g1-review-0.md:118-119` dotyczy b = 350; przy b = 100 selekcja = 0,73 h na JAHS (`m3_cost`) | T |

### Raport 2

| # | Werdykt | Uzasadnienie z dowodem | Odtw. |
|---|---|---|---|
| R1 | POTWIERDZONE | δ = +0,192 / +0,161 / +0,518; prawdziwy vs losowy +0,038 [0,010; 0,068], 23/36. To syntetyk: pokazuje, co mechanizm potrafi, nie efekt na benchmarkach | T |
| R2 | POTWIERDZONE, z korektą | q\* = 0 w 21/24. Korekta: „czysto epistatyczne” nieprawdziwe (38,6 % wariancji w efektach głównych); po centrowaniu **12/12** (V1). Dowód braku cyklu jest poprawny dla `_compute` v005 | T, K |
| R3 | POTWIERDZONE | jak #11, #12 | K |
| R4 | POTWIERDZONE | jak #3 | K |
| R5 | POTWIERDZONE | jak #4 | K |
| R6 | POTWIERDZONE | jak #18 | K |
| R7 | POTWIERDZONE | jak #9 | K |
| R8 | CZĘŚCIOWO | δ = +0,055, 2,5 ewaluacji, 35/36 na syntetyku. Na benchmarkach NIESPRAWDZONE | T |
| R9 | POTWIERDZONE | jak #6 | K |
| R10 | CZĘŚCIOWO | Kod potwierdza: `elympus.py:160, 175-176`; zasiany VIG wyłącza weryfikację od 3. wywołania. Przy horyzoncie 100 dotyczy ≤ 1,7 % ewaluacji (fixes:474), więc waży głównie dla planu (b-1) | K |
| R11 | CZĘŚCIOWO | jak #7; liczby 1 288 i 7 858 odtworzone | T, K |
| R12 | POTWIERDZONE | rej:47, :83, :107, :121 | K |
| R13 | POTWIERDZONE | Tabela mocy odtworzona (np. 0,913; 0,370) | T |
| R14 | POTWIERDZONE | P(equivalent) = 1,00 / 0,85 / 0,49 / 0,18 przy m = 0,147; 1,00 przy m = 0,33 | T |
| R15 | JUŻ ROZSTRZYGNIĘTE | D6 (iv), fixes:258, :266: ranking osobno dla f1 i f2. Jedno q na fold wynika z rachunku 20 × 8 × 30 = 4 800 [WNIOSEK]. Zostaje poprawka zapisu (R2-P8) | K |
| R16 | CZĘŚCIOWO | jak #14, #17, #22 | K |
| R17 | POTWIERDZONE | rej:137 bez zaokrągleń i przypadków brzegowych | K |
| R18 | POTWIERDZONE | (a) jak #23; (b) Hauschild, PDF s. 14: „the proportion Qd of dependencies at a specific distance d […] when averaging over all available models” | K |
| R19 | CZĘŚCIOWO | Różnice w 2 plikach to docstring i komentarz (V3). Manifest hashuje konfiguracje, ale kod chroni `git_fingerprint` (commit + hash diffu, `run_pipeline.py:287-326`), więc „nie chroni” jest za mocne. Brakuje tylko testu zgodności **między** commitami | K |
| R20 | NIEROZSTRZYGALNE Z PLIKÓW | Rozstrzygnęłaby zgodność energii cifar100 vs ImageNet16-120 (tylko źródła), minuty CPU. Nie liczyłem (§8) | — |
| R21 | POTWIERDZONE | jak #16, #19. Drobna poprawka: nieaktualna nazwa pliku jest w rej:125, a nie w :127 | K |
| R22 | POTWIERDZONE | Brak PDF-u Bartz-Beielsteina (wyszukanie po nazwie: 0), wpis w `refs.bib:1`. Ten sam problem mają COCO i Nosek w rej:83 | K |
| R23 | CZĘŚCIOWO | Zasada jest w `CLAUDE.md` §3; brakuje przypadków v006 | K |
| N1 | POTWIERDZONE | = #3 | K |
| N2 | POTWIERDZONE | = #2 | K |
| N3 | POTWIERDZONE | fixes:610; kolumna „H1 nieodrzucona” łączy brak różnicy z istotnie gorszym NKG | K |
| N4 | POTWIERDZONE | = N4 raportu 1 | K |
| N5 | POTWIERDZONE | fixes:172 vs :175 | K |
| N6 | CZĘŚCIOWO | Przy `_compute` v005 cykl jest niemożliwy (0 krawędzi w 1 080/1 080). Reguła braków G1-O3 wychodzi poza ten dowód; empirycznie też 0/1 080 (V2), ale to nie dowód | T, K |
| N7 | POTWIERDZONE | fixes:462 pomija regułę `vig_empty` (`elympus.py:160`) | K |
| N8 | POTWIERDZONE | rej:140 vs rej:142 | K |

## 3. Propozycje porządkowe (R2-Pn)

Do zatwierdzenia jednym ruchem. Żadna nie zmienia decyzji. Nieaktualny tekst jest przekreślany, nie usuwany.

| ID | Znal. | Miejsce | Przed | Po |
|---|---|---|---|---|
| R2-P1 | R21 | rej:125 | `` `v006-g1-review.md` → `v006-g1-validation-fixes.md` `` | `` `v006-g1-review-0.md` → `v006-g1-validation-fixes-0.md` `` |
| R2-P2 | #19, R21 | rej:80 | `Razem 9 ramion ≈ 18–45 h serwera [SZACUNEK z planu G7: 2–5 h na ramię]` | `Razem 9 ramion ~~≈ 18–45 h serwera [SZACUNEK z planu G7: 2–5 h na ramię]~~ (koszt: plan:46)` |
| R2-P3 | #19, R21 | rej:81 | `ramiona G: 10 × 4 × 30 = 1 200 runów na ramię` | `ramiona G: ~~10 × 4 × 30 = 1 200 runów na ramię~~ 10 × 60 = 600 runów na ramię (G1-V3, G1-V11)` |
| R2-P4 | #19, R21 | rej:95 | `koszt ≈ 4,5 h CPU (G1-14)` | `koszt ~~≈ 4,5 h CPU (G1-14)~~ ≈ 0,8 worker-h (G1-V5)` |
| R2-P5 | #20 | rej:162 | `G1-T6 (z rozszerzeniem)` | `G1-T6 (w brzmieniu zawężonym 2026-11-22)` |
| R2-P6 | #16, R21 | rej:99 | `f1 = średnia z seedów (2–3 seedy)` | `~~f1 = średnia z seedów (2–3 seedy)~~ f1: D na seedzie 777, N = 777 vs 888 (G1-V6 (v))` |
| R2-P7 | R21 | rej:61, :98, :99, :136, :139 | `w G3` (o pomiarach) | `przed G6 (pomiar CPU; kod w G4, wyjątek plan:35)` |
| R2-P8 | #21, R15 | rej:94 | `q = 100 % (= θ = 0, pełny graf)` | `q = 100 % (= wszystkie pary z D > 0, G1-V6 (iv); pełny graf tylko, gdy każda para ma D > 0)` |
| R2-P8 | R15 | rej:136 | `(iv) q per cel` | `(iv) jedno q na fold, ranking par osobno dla f1 i f2` |
| R2-P9 | #23, R18a | rej:41 | `krawędź przez próg — `przewozniczek2026noisedpx` §2 („if DSM(i,j) > θ then VIG(i,j) = 1”)` | `krawędź przez próg — nasza adaptacja definicji idealnej DSM: „A perfect DSM is a matrix that allows recovering VIG G with the following rule: for some threshold θ if D(g,h)>θ then G(g,h)= 1” (`przewozniczek2026noisedpx`, s. 4)` |
| R2-P10 | R18b | rej:100 | `(precedens: „averaging over all available models”, `hauschild2012previous` §4)` | `(nasza analogia; u źródła „averaging over all available models” dotyczy statystyki Q_d, `hauschild2012previous`, PDF s. 14)` |
| R2-P11 | #24 | rej:161 | `kappa;` | `kappa (adaptacja: Kitchenham §6.2.3 dotyczy decyzji o włączeniu prac);` |
| R2-P12 | R22 | rej:132 | `Bartz-Beielstein i in. 2020, s. 22 [SPR]` | `Bartz-Beielstein i in. 2020, s. 22 — NIESPRAWDZONE, wymaga PDF-u` |
| R2-P12 | R22 | rej:83 | `s. 7 [SPR]` oraz `s. 9 [SPR]` | `s. 7 — wymaga PDF-u` oraz `s. 9 — wymaga PDF-u, brak wpisu w refs.bib` |
| R2-P13 | rap. 1, sprz. 11 | plan:3 | `Stan: szkic do akceptacji autora.` | `Stan: G0 zamknięte 2026-11-21, trwa G1.` |
| R2-P14 | R19, S12 | plan:115 | `**kod `c674c91e` bez zmian** (adapter benchmarku jako jedyny nowy kod)` | `**kod metod v005 zgodny z `c674c91e`** (test AST, R2-D14; adapter benchmarku jako jedyny nowy kod)` |
| R2-P15 | #25, R8, N8 | rej:140 | `V0 przy b = 200 / 350 opisywać jako „eLyMPuS + leniwa dominacja”` | `V0 opisywać jako „eLyMPuS + pomijanie komórek niepoprawnych (G0-6) + pełny porządek (G1-V12) + leniwa dominacja (G1-V10)”; przesłanka z Q7 dotyczy V0 v005, nie tego V0` |
| R2-P16 | R23 | plan:45, koniec komórki „Co” | — | `Awarie (CLAUDE.md §3): infrastruktura → powtórzenie nieudanych runów, także w selekcji q* i przy budowie bazy, z liczbą awarii w raporcie; błąd w kodzie → poprawka i powtórzenie wszystkich runów ramienia.` |

## 4. Pytania decyzyjne do autora (R2-Dn)

Wspólne dla wszystkich: bez wycieku, bez zmian w kodzie v005 i `configs/`, bez powtórki baseline'ów i treningów G1-15.
Koszt bazowy ramienia: 6,67 / 9 = **0,74 worker-h** (9 przestrzeni, 60 seedów, b = 350; `m3_cost`). II-Plus: NIESPRAWDZONE.

---

### R2-D1. Co ma testować H1 i po której stronie (#1, #9, N3, R1, R7) — BLOKUJE

**Kontekst.** H1 porównuje NKG-zamknięty z V0, a to ramię różni się od V0 i wiedzą, i brakiem weryfikacji. Na syntetyku
graf losowy „wygrywa” z V0 prawie jak prawdziwy (+0,161 vs +0,192), a pusty najmocniej (+0,518). Dodatnia H1 nie mówi więc,
że pomaga **przeniesiona struktura** (teza G1-11). Strona testu nie jest zadeklarowana.

| | (a) Procedura bramkowa | (b) Zamiana H1 | (c) Bez zmiany testu |
|---|---|---|---|
| **Treść** | H1 zostaje jako bramka, dochodzi test wkładu wiedzy | Jedyna hipoteza: NKG(q\*) vs graf losowy | H1 zostaje; kontrole opisowo; tekst mówi tylko „pominięcie weryfikacji z grafem” |
| **Zastępuje** | uzupełnia G1-V19 | zastępuje H1 z G1-V19 | uzupełnia G1-V19 (zawężenie wniosku) |
| **Koszt** | +1 ramię q = 0: 0,74 worker-h | +0,74 (kontrola q = 0 opisowo) | 0 |
| **Ryzyko** | test wkładu wiedzy ma małą moc | brak odpowiedzi „czy NKG w ogóle bije V0” | tytułowa teza zostaje bez testu |

**Algorytm (a).** Wejście: miara G1-V2 na run; ramiona NKG-zamknięty(q\*), V0, NKG-losowy (G1-V7), NKG-q0; 9 warstw (R2-D3).
Test każdego kroku: van Elteren, **dwustronny, α = 0,05**, remisy = rangi średnie, kierunek ze znaku średniego δ.
1. **H1:** NKG-zamknięty vs V0. Brak odrzucenia → STOP, „brak przewagi nad V0”. Odrzucenie z δ < 0 → STOP, „NKG gorszy od V0”.
2. Tylko po odrzuceniu z δ > 0: **H2a** NKG vs NKG-losowy i **H2b** NKG vs NKG-q0.
3. Twierdzenie „transfer struktury” **tylko, gdy H2a i H2b są odrzucone z δ > 0**. Oba warunki muszą zajść, więc nie ma korekty
   wewnątrz kroku 2, a sekwencja nie podnosi błędu I rodzaju [WNIOSEK; nazwa i źródło procedury: wymaga PDF-u].

Interpretacja (zastępuje kolumnę „H1 odrzucona” w fixes:608-613 i rozdziela w niej przypadek „gorszy”):

| Wynik | Znaczenie |
|---|---|
| H1 nieodrzucona | Brak potwierdzonej oszczędności względem V0 |
| H1 odrzucona, δ < 0 | NKG-zamknięty szkodzi; fałszywe niezależności kosztują więcej, niż daje pominięta weryfikacja |
| H1 tak, H2a lub H2b nie | Oszczędność daje **pominięcie weryfikacji**; brak dowodu na wkład przeniesionej struktury |
| H1, H2a, H2b tak | Przeniesiona struktura daje oszczędność ponad graf losowy i ponad brak grafu |

**Miejsca.** rej:149 (nowy wpis G1-V20 wskazujący G1-V19); tabela 2 × 4 przeniesiona do rejestru z tą poprawką (#18, R6).
**Skutki.** G1-V9 (q = 0 z punktu krzywej staje się ramieniem), G1-V19, G1-T3 (10 ramion), tekst G1-11 warunkowy.
**Zależy od:** b) (b-1 przeprojektowuje NKG). **W:** „krok 2 nie jest liczony bez spełnienia kroku 1”; test na danych sztucznych
dla każdej z czterech ścieżek. **Literatura:** brak PDF-u dla procedury bramkowej ani van Elterena (wymaga PDF-u).

**Moc [RACHUNEK V4, przybliżenie normalne, 9 warstw, 60 vs 60].** Dwustronnie MDE (80 %) = 0,099. Przy δ = 0,10 moc 0,81,
przy δ = 0,038 (syntetyczny prawdziwy vs losowy) **0,19**.

**Rekomendacja: (a), test dwustronny.** Tylko (a) odpowiada osobno na „czy NKG bije V0” i „czy pomaga wiedza”, a test
dwustronny daje werdykt także dla szkody, którą N3 wskazał jako nieobsłużoną.

| Zarzut recenzenta | Odpowiedź |
|---|---|
| „H2a ma moc 0,19, więc porażka nic nie znaczy.” | Zgoda przy δ ≈ 0,04: wtedy piszemy „nie wykazano”, nie „nie ma efektu”. Pełnej odpowiedzi nie ma bez większej liczby seedów |
| „q = 0 to nie jest uczciwa kontrola, bo to inny algorytm.” | To właśnie jego rola: ten sam kod i polityka weryfikacji, zero wiedzy. Jeśli wygrywa, teza o wiedzy upada |
| „Bramka ukrywa wynik H2, gdy H1 nie przejdzie.” | H2a/H2b raportujemy zawsze opisowo (δ, CI), bez wniosku potwierdzającego |

---

### R2-D2. Co, gdy selekcja wybiera q\* = 0 (#2, N2, R2, N6) — BLOKUJE

**Kontekst.** Przy q = 0 NKG-zamknięty jest wspinaczką po stałym modelu addytywnym i nie odkrywa krawędzi (0 w 1 080/1 080).
Selekcja wybrała q = 0 w 21/24 krajobrazów, a przy czystej epistazie w 12/12 (V1). Na benchmarkach: NIESPRAWDZONE. Wtedy
KG ≡ V0, wersje zepsute ≡ NKG, oracle ≡ pusty graf.

| | (a) Wykluczyć q = 0 z selekcji | (b) Zostawić i zinterpretować | (c) Wykluczyć + próg użyteczności |
|---|---|---|---|
| **Treść** | q\* = argmin po q ∈ siatka \ {0, 100 %}; q = 0 jest osobnym ramieniem kontrolnym (R2-D1) | q = 0 dopuszczalne; „q\* = 0 w foldzie = brak przeniesionej struktury, H1 i KG w tym foldzie nieinterpretowalne” | jak (a), ale gdy q = 0 bije najlepsze q > 0 na źródłach o ≥ X, projekt przechodzi na plan awaryjny |
| **Zastępuje** | uzupełnia G1-V4 | uzupełnia G1-V4 | uzupełnia G1-V4; nowy próg X |
| **Koszt** | 0 w selekcji | 0 | 0 + decyzja o X (bez źródła) |
| **Ryzyko** | wymuszamy graf, także gdy szkodzi; odpowiedź daje H2b | foldy mogą odpaść nierówno, H1 traci warstwy | X to kolejna swoboda badacza |

**Algorytm (a).** Wejście: fold, siatka Q (R2-D10), mediany miary G1-V2 z 30 seedów dev, uśrednione po źródłach foldu.
Wyjście: q\* ∈ Q \ {0, 100}. Remis → mniejsze q. Runy q = 0 w selekcji zostają i są **logowane** (bez wpływu na q\*).
Brzeg: cel bez par z D > 0 (f2 JAHS) → G = ∅ dla tego celu przy każdym q; to wiedza, nie przypadek q = 0.

**Miejsca.** rej:134, rej:48 (dopisek: „θ = ∞ = V0” tylko dla KG), rej:47 (G1-13: przy G = ∅ CheckCircuits nie odkrywa zależności
na `_compute` v005). **Skutki.** G1-V4, O1, O9, O10, V7, V8. **Zależy od:** a), b). **W:** „q\* ∉ {0, 100 %}”; „przy G = ∅ i pamięci
bez braków liczba krawędzi = 0”. **Literatura:** brak źródła.

**Rekomendacja: (a).** Pytanie brzmi „czy graf pomaga”, więc graf musi istnieć w ramieniu testowanym, a brak grafu ma być
kontrolą. Przy (b) najbardziej prawdopodobny wynik syntetyczny zamieniłby eksperyment w puste porównanie.

| Zarzut | Odpowiedź |
|---|---|
| „Wymuszacie wiedzę, która na źródłach przegrywa.” | Tak, i właśnie to pokaże H2b. Log selekcji ujawnia, ile foldów wybrałoby q = 0 |
| „Bez q = 0 selekcja wybiera najmniej szkodliwe q, nie dobre.” | Zgoda. Dlatego wniosek o wiedzy wymaga H2a i H2b, a nie samego q\* |
| „Wiedzieliście z syntetyku, że q = 0 wygra, i zmieniliście regułę.” | Reguła zmienia się przed danymi z benchmarków, a syntetyk jest ujawniony w prerejestracji |

---

### R2-D3. NKG-zamknięty na NHB-II-Plus (#3, N1, R4) — BLOKUJE

**Kontekst.** G1-V13 daje NKG stan „nieznana” dla wszystkich par, a świat zamknięty czyta „nieznana” jako „niezależna”. Na II-Plus
NKG-zamknięty to więc G = ∅, czyli kontrola q = 0, a przewidywanie „NKG ≈ V0” jest prawdziwe tylko dla NKG-1/x.

| | (a) II-Plus poza H1 / H2 | (b) G z 28 par wspólnych | (c) Zostawić, poprawić przewidywanie |
|---|---|---|---|
| **Treść** | H1, H2 na 9 warstwach; na II-Plus NKG opisowo; przewidywania: NKG-1/x ≈ V0, NKG-zamknięty ≡ q = 0 | na II-Plus NKG-zamknięty = top q\* z 28 par, 38 par nowych = niezależne | 10 warstw; II-Plus wnosi do H1 efekt q = 0 |
| **Zastępuje** | uzupełnia G1-V13 (ii), G1-V19 | **ponowne otwarcie G1-V13 (ii)** | uzupełnia G1-V13 |
| **Koszt** | 0; MDE 0,094 → 0,099 | 0 | 0 |
| **Ryzyko** | mniej mocy; II-Plus (główny powód G1-T4) bez testu potwierdzającego | 38 par niezależnych bez żadnego źródła, wbrew G1-O12 | 1/10 wagi H1 mierzy brak wiedzy, a nie wiedzę |

**Algorytm (a).** `strata_H = spaces \ {NHB-II-Plus}`. Ramiona na II-Plus biegną bez zmian. NKG-zamknięty i NKG-q0 są tam tym
samym algorytmem, więc przy tym samym seedzie **W: identyczna historia**. TOST dla KG zostaje na 10 warstwach (KG jest tam zdefiniowane).
**Miejsca.** rej:143, :183, :149. **Skutki.** G1-O12, O13 bez zmian w bazie. **Zależy od:** a), b). **Literatura:** brak źródła.

**Rekomendacja: (a).** Nie przypisuje niezależności bez źródła i usuwa z H1 warstwę, która z konstrukcji nie mierzy wiedzy.

| Zarzut | Odpowiedź |
|---|---|
| „Usunęliście przestrzeń po fakcie.” | Przed danymi, z powodu konstrukcyjnego, i wynik II-Plus jest raportowany |
| „II-Plus miał być najciekawszy, a nie ma testu.” | Zgoda. KG tam działa i wchodzi do TOST; pełnej odpowiedzi dla NKG nie ma bez danych dla 38 par (G1-O12 C) |
| „Dziewięć warstw to wciąż cztery rodziny.” | Zakres wniosku: badane przestrzenie; analiza per rodzina w R2-D13 |

---

### R2-D4. Kolejność zamrożenia a treningi NHB (#4, R5) — BLOKUJE

**Kontekst.** Krok 11 hashuje bazę w G6, krok 5 wymaga kappy przed G6, a treningi NHB są po G6 (G1-O4).

| | (a) Zamrożenie dwuetapowe | (b) Treningi przed G6 | (c) W hashu tylko procedura |
|---|---|---|---|
| **Treść** | **G6a:** prerejestracja, kod, procedury, bazy CPU. Potem treningi GPU, N-5 kanoniczne, kappa NHB. **G6b:** hash bazy NHB i celów II-Plus, przed pierwszym runem ramion G | treningi i kappa przed całym G6 | hash procedury; baza NHB bez hasha przed runami |
| **Zastępuje** | uzupełnia G1-O4, G1-V16 (kroki 5, 11) | **ponowne otwarcie G1-O4** | zmienia krok 11 |
| **Koszt** | GPU bez zmian (136–313 GPU-h); zegar: G7 czeka 6–13 dni | ten sam, ale ryzyko zapłaty przed gotowym kodem | 0 |
| **Ryzyko** | wymaga reguły, że wynik treningów nie zmienia projektu | zmiana po G4/G5 unieważnia treningi | baza możliwa do podmiany po obejrzeniu wyników |

**Algorytm (a).** Kolejność: G5 → **G6a** → treningi G1-15 → baza NHB → N-5 (kanoniczne P3) → cele II-Plus → kappa na pełnej tabeli →
sprawdzenie „NKG-1/x ≈ KG” (G1-V9) → **G6b** → G7. Reguła w G6a: **wynik kappy i G1-V9 nie zmienia bazy ani q\*** (G1-9: literatura
kontroluje, baza jest liczona); rozbieżność jest raportowana. Awaria treningu: powtórzenie według §3.
**Miejsca.** rej:97, :159, :161, :167, plan:35, :45, :144. **W:** „manifest G7 zawiera hash G6b; run ramienia G bez niego kończy się błędem”.
**Zależy od:** żadnego z a–d. **Literatura:** brak źródła.

**Moment selekcji q\* [otwarte, rej:167].** Selekcja biegnie tylko na źródłach, więc może być przed G6a (q\* w hashu; ≈ 0,8 worker-h,
wymaga dopisania jej do wyjątków plan:35) albo po G6a (w hashu tylko reguła). **Rekomendacja: przed G6a.** Autor zobaczy wtedy log
z R2-D2, zanim zamrozi projekt, a dane celu nadal nie biorą udziału.

**Rekomendacja: (a).** Jedyna opcja, która zachowuje G1-O4 i daje hash bazy przed runami.

| Zarzut | Odpowiedź |
|---|---|
| „Po G6a wciąż zmieniacie dane wejściowe.” | Zmienia się tylko wartość liczona zamrożoną procedurą, a hash powstaje przed ramionami |
| „Kappa bez skutku to fikcja.” | Kappa ocenia zgodność z literaturą i jest raportowana. Prawo weta zrobiłoby z literatury źródło bazy, wbrew G1-9 |
| „Treningi po prerejestracji mogą ujawnić problem z procedurą.” | Wtedy jawne odstępstwo (§3). Pilotaż kilku treningów jest przed G6a (G1-15) |

---

### R2-D5. Cele miary na źródłach NB201 i II-Plus (#11, #12, R3, N5) — BLOKUJE

**Kontekst.** Cele G1-V2 pochodzą z rekordów kanonicznego P3 v005, a tych nie ma dla NB201 cifar100, ImageNet16-120 ani II-Plus.

| | (a) Runy kanoniczne | (b) Inna definicja celu na tych instancjach | (c) Selekcja NB201 bez miary G1-V2 |
|---|---|---|---|
| **Treść** | NB201: kanoniczne P3 na 2 źródłach, **seedy dev 1–30**, b = 100, kod v005. II-Plus: cel z kanonicznego P3 N-5 (seedy 62–91), policzony przed ramionami G | cel z próbki losowej | q dla NHB wybierane inną miarą |
| **Koszt** | NB201: 60 runów ≤ 0,05 worker-h [SZACUNEK]; II-Plus: w N-5 | podobny | 0 |
| **Ryzyko** | seedy dev współdzielone z selekcją (dopuszczalne: to źródła) | różne definicje miary między przestrzeniami | dwie miary, sprzeczne z G1-V4 |

**Algorytm (a).** Dla instancji I: cele = mediany po 30 runach kanonicznego P3 jakości przy b = 50 / 75 / 100 (prefiksy), tą samą metryką co
w G1-V2. NB201: front IGD+ z pełnej tablicy **źródła**. II-Plus: metryka z N-2. Zapis do pliku celów, hash w G6a (NB201) i G6b (II-Plus).
**Miejsca.** rej:132, :135, :181-183, plan:43, :115, :144 (N-5 przed ramionami G na II-Plus, nie równolegle).
**Skutki.** G1-V2, V5, T6 (dopisek, R2-D11). **Zależy od:** N-2 (metryka II-Plus). **W:** „plik celów ma hash sprzed pierwszego runu ramienia G”.
**Literatura:** COCO: wymaga PDF-u.

**Rekomendacja: (a).** To ta sama definicja celu na wszystkich instancjach, za pomijalny koszt.

| Zarzut | Odpowiedź |
|---|---|
| „Cel II-Plus powstał po prerejestracji.” | Reguła jest w G6a, wartość wyliczona zamrożonym kodem, hash przed ramionami |
| „Kanoniczne P3 na II-Plus biegnie na seedach innych niż ramiona.” | Tak, jak na pozostałych przestrzeniach (62–91 vs 122–181) |
| „Na NB201 seedy dev służą i do celu, i do selekcji.” | To instancje źródłowe; cel docelowy powstaje z innych danych. Ryzyko optymizmu selekcji zostaje i dotyczy tylko q\* |

---

### R2-D6. Leniwa dominacja (#5, #6, N4, R9) — ponowne otwarcie G1-T1 pyt. 2

**Czego autor nie wiedział.** Szacunek „5–10 % budżetu” (`v006-g0-literature.md:124-128`) liczył kandydatów. Przy `_compute` liczącym
wszystkie k wartości **zysk na JAHS wynosi dokładnie 0** (dowód przy #5). Na pozostałych przestrzeniach: NIESPRAWDZONE.

| | (a) Zostawić, naprawić regułę i licznik | (b) Wpisy częściowe | (c) Usunąć z v006 |
|---|---|---|---|
| **Treść** | reguła per (zmienna, cel); zapis „zysk na JAHS = 0” | `_compute` liczy tylko potrzebne wartości | V0 bez leniwej dominacji; pomysł do v007 |
| **Zastępuje** | uzupełnia G1-V10 | zastępuje Z-E1 w v006 | zastępuje G1-T1 pyt. 2, G1-V10 |
| **Koszt** | 0 | implementacja + nowe W; zmienia trajektorie | 0, mniej kodu i testów |
| **Ryzyko** | złożoność za zysk tylko na części przestrzeni | odchodzi od publikacji, nowa decyzja o pamięci | tracimy możliwy zysk na FCNet / NHB |

**Algorytm (a), dla zmiennej i, kandydata v:**
1. Jeśli f2 jest weryfikowane dla i albo nie ma wpisu f2 → kolejność v005 (f1, potem f2).
2. Inaczej r2 z pamięci. Jeśli r2 < 0 (kandydat ściśle gorszy) **i f1 nie jest weryfikowane dla i** → pomiń f1 dla v.
3. Inaczej zapytaj o f1.

**Licznik:** oszczędność liczona **po przejściu całej zmiennej**: jeśli f1 pominięto dla wszystkich poprawnych kandydatów i nie było
wpisu f1, zapisz liczbę niezacache'owanych genotypów, które policzyłby `_compute`. Inaczej 0. Usuwa N4.
**Miejsca.** rej:78, :140; fixes:339-347 (zdanie „działa od 1. wywołania”). **W:** „gdy żaden kandydat nie spełnia kroku 2, historia identyczna
jak bez leniwej dominacji”; „na JAHS licznik = 0”. **Zależy od:** b) (weryfikacja per zmienna). **Literatura:** brak źródła.

**Rekomendacja: (a).** Na przestrzeniach, gdzie f2 nie ma remisów, zysk jest możliwy, a usunięcie decyzji autora bez pomiaru byłoby
przedwczesne. Jeśli autor woli prostszy V0 bliższy publikacji, (c) jest uczciwą alternatywą.

| Zarzut | Odpowiedź |
|---|---|
| „Mechanizm, który na 3 z 10 przestrzeni nic nie daje, to zbędna złożoność.” | Częściowo słuszne; to główny argument za (c) |
| „Zmieniacie V0 względem publikacji.” | Tak, jawnie (R2-P15), a przy b ≤ 100 V0 rzadko dochodzi do odpowiedzi z pamięci (fixes:327-328) |
| „Licznik to nie kontrfakt.” | Zgoda: przybliżenie pierwszego rzędu, tak opisane w fixes:344 |

---

### R2-D7. Koszt pomiaru cieniowego (#7, R11)

**Kontekst.** Pełny pomiar na JAHS [SZACUNEK z syntetyku, 0,0305 s na zapytanie]: 5 ramion × 180 runów × 1 288 zapytań = **9,8 worker-h**,
a ramię q = 0 (180 × 7 858) dodaje **12,0**. Razem ≈ 21,8 worker-h, czyli więcej niż wszystkie ramiona. NKG-1/x, KG i V0 od 3. wywołania
też mają odpowiedzi bez weryfikacji: NIESPRAWDZONE, więc to dolna granica zakresu.

| | (a) Próbka na JAHS | (b) Pełny pomiar | (c) Bez JAHS |
|---|---|---|---|
| **Treść** | JAHS: każda odpowiedź z p = 0,1; reszta przestrzeni w całości | wszystko | JAHS bez pomiaru |
| **Zastępuje** | uzupełnia G1-V17 | bez zmian | uzupełnia G1-V17 |
| **Koszt** | ≈ 2,2 worker-h [SZACUNEK] | ≈ 21,8+ | ≈ 0 |
| **Ryzyko** | szerszy przedział trafności | koszt 3× tor G, większa ekspozycja na awarię mostu | brak trafności na 3 z 10 przestrzeni |

**Algorytm (a).** Dla każdej odpowiedzi bez weryfikacji: Bernoulli(p) z **osobnego** strumienia RNG (seed run + 2·10⁶), niezależnego od RNG
optymalizatora. Trafienie → zapytanie poza budżetem i cache. Log: liczba odpowiedzi, liczba próbkowanych, trafne / błędne; raport z
przedziałem Wilsona. Brak odpowiedzi → pusty wiersz. **W:** „historia z pomiarem = historia bez niego” (G1-V17).
**Miejsca.** rej:147, plan:46. **Zależy od:** nie. **Literatura:** brak źródła. Przed G6: pilotaż kosztu (minuty).

**Rekomendacja: (a).** Trafność to miara mechanizmu, a próbka daje ją nieobciążoną za ≈ 10 % kosztu.

| Zarzut | Odpowiedź |
|---|---|
| „Próbka może przegapić rzadkie błędy.” | Przy setkach odpowiedzi na run i 180 runach przedział jest wąski; dla rzadkich zdarzeń raportujemy górną granicę |
| „Czemu inaczej na JAHS?” | Tylko tam koszt zapytania to ~0,03 s; reguła jest ustalona przed danymi |
| „Szacunek pochodzi z syntetyku.” | Tak; dlatego pilotaż przed G6 |

---

### R2-D8. Obciążenie V0 pełnym porządkiem (#8, R8, N8)

**Kontekst.** G1-V12 podnosi koszt RLL w V0, a NKG-zamknięty go prawie nie płaci. Syntetyk: V0 z porządkiem v005 lepszy o δ = +0,055.

| | (a) Ramię wrażliwości | (b) Tylko ujawnienie | (c) Zmienić porządek V0 |
|---|---|---|---|
| **Treść** | „V0-order-v005”, 60 seedów, kontrast eksploracyjny z NKG | zdanie w Limitations (R2-P15) | V0 z porządkiem v005 |
| **Zastępuje** | uzupełnia G1-V12 | — | **ponowne otwarcie G1-V12** |
| **Koszt** | 0,74 worker-h | 0 | 0 |
| **Ryzyko** | jedno ramię więcej | zarzut „osłabiony baseline” bez danych | V0 i KG / NKG na różnych porządkach |

**Algorytm (a).** V0 z `_ordering` względem pierwszej poprawnej wartości, reszta bez zmian. Raport: δ(NKG, V0) i δ(NKG, V0-order-v005) per
przestrzeń i zbiorczo; zmiana znaku raportowana wprost. Bez testu potwierdzającego. **Miejsca.** rej:142, :149. **Zależy od:** **d)**: przy
„nie” G1-V12 się zmienia i ramię jest zbędne. **W:** „V0-order-v005 różni się od V0 wyłącznie funkcją `_ordering`; decyzja o ruchu (znak z wpisu) jest liczona tym samym kodem”. **Literatura:** brak źródła.

**Rekomendacja: (a).** Za 0,74 worker-h zamienia najłatwiejszy zarzut wobec H1 w pomiar.

| Zarzut | Odpowiedź |
|---|---|
| „Osłabiliście V0.” | Pokazujemy wynik przy obu porządkach |
| „Ramię eksploracyjne niczego nie dowodzi.” | Zgoda; służy tylko do sprawdzenia wrażliwości znaku |
| „Czemu nie przy KG?” | KG przy horyzoncie 100 jest prawie równe V0 (fixes:494); koszt bez proporcjonalnej korzyści |

---

### R2-D9. Margines równoważności KG (#10, R14) [otwarte w rej:149]

| | (a) Y z runów selekcji, przedział | (b) Zaostrzyć m teraz | (c) Bez zmian |
|---|---|---|---|
| **Treść** | Y = oszczędność odpowiadająca δ = 0,147, liczona na runach selekcji w **dwóch** modelach cenzury (skraca się cała miara / tylko cele osiągnięte); m = 0,33 tylko w suplemencie | m = 0,10 | m = 0,147, m = 0,33 obok |
| **Koszt** | minuty CPU na danych selekcji | 0; P(equivalent) spada | 0 |
| **Ryzyko** | założenie przeniesienia Y ze źródeł na cele | m bez uzasadnienia praktycznego | „equivalent” może ukrywać oszczędność do ≈ 35 % (review-1 §8.3; model, nie pomiar) |

**Algorytm (a).** Wejście: runy NKG-zamknięty przy q\* na źródłach foldów. Dla r ∈ {0,05; 0,10; …; 0,50} skróć miarę w każdym modelu, policz δ
względem nieskróconej. Y = najmniejsze r z δ ≥ 0,147, osobno per model. Seed 20261122. Wynik: „KG nie oszczędza więcej niż Y_min–Y_max %”.
**Miejsca.** rej:149. **W:** test funkcji na danych sztucznych. **Zależy od:** nie. **Literatura:** Romano: wymaga PDF-u.

**Rekomendacja: (a).** Y jest jedyną drogą do uzasadnienia praktycznego wymaganego przez `CLAUDE.md` §3; zaostrzenie m dopiero po poznaniu Y.

| Zarzut | Odpowiedź |
|---|---|
| „Y ze źródeł nie przenosi się na cele.” | To założenie, zapisane wprost. Bez patrzenia na cele innej drogi nie ma |
| „0,147 to tylko konwencja.” | Tak i tak ją nazywamy; Y przekłada ją na ewaluacje |
| „Równoważność jest mechaniczna.” | Zgoda, Limitations już to mówią (rej:149) |

---

### R2-D10. Brakujące stałe (#14, #17, #22, R16, R17)

Jedna opcja na stałą, bo to uzupełnienia; każdą wartość autor może zmienić. Wszystkie wartości to **nasz wybór, bez źródła**.

| Stała | Propozycja | Brzeg / remis |
|---|---|---|
| Siatka q | {0, 5, 10, 20, 30, 50, 75, 100} % (8 punktów, zgodnie z 4 800 runami) | 0 i 100 poza selekcją (R2-D2) |
| Liczba krawędzi | `m = min(ceil(q/100 · P), P₊)`; P = liczba par (45 JAHS, 28 NHB, 15 NB201 itd.; II-Plus od 28, G1-O13), P₊ = pary z D > 0 | remis na progu: wszystkie z D ≥ D_progu (G1-V6) |
| Wersja słaba / zła | s = min(round_half_up(f · #E), #E, #nie-E), gdzie #E = liczba krawędzi, #nie-E = liczba par poza G; f = 0,1 / 0,5 | przy #E ≤ 4 i f = 0,1 wzór daje s = 0, więc s = max(1, s), jeśli #E ≥ 1 i #nie-E ≥ 1 |
| G = ∅ | wersje zepsute = G = ∅, log „brak zepsucia” | dotyczy np. f2 JAHS |
| Seedy dev selekcji | 1–30 | pula 31–60 w rezerwie na pilotaże |
| Seedy krzywych P4 | **122–151**, po G6b; q\* ustalone wcześniej, więc krzywa nie wpływa na selekcję | ramiona KG i NKG-zamknięty, 8 q, b = 100 |
| Seed bootstrapu TOST | 20261122 | — |

**Miejsca.** rej:94, :95, :137, :149, :166. **Koszt.** P4: 0,8 worker-h (bez zmian). **W:** po jednym teście na stałą. **Zależy od:** R2-D2.
**Rekomendacja:** przyjąć całość. **Zarzuty:** (1) „Siatka dobrana arbitralnie”: tak, dlatego raportujemy pełną krzywą P4. (2) „P4 na seedach
testowych to podglądanie”: q\* jest zamrożone wcześniej, a krzywa jest tylko raportem. (3) „Wersja słaba przy małym E nie ma 10 %”: zgoda,
faktyczny odsetek jest logowany.

---

### R2-D11. Lista P11 i rachunki testerów na danych docelowych (#13, R12)

**Kontekst.** P11 pomija II-Plus (L2, L5 czytały tablicę NHB-II) oraz drogę L5 → G1-13 → G1-O13. Dodatkowo **same raporty** użyły danych docelowych:
`m1_lazy` czyta f2 JAHS na trzech zbiorach, a `m4_power` liczy krzywe z rekordów `c674c91e`. Każde użycie tych wyników w projekcie jest nowym
użyciem rekordów. Obu skryptów nie uruchamiałem.

| | (a) Dopisać ujawnienia, nie opierać się na m1 / m4 | (b) Dopisać także m1 i m4 do P11 |
|---|---|---|
| **Treść** | P11 + II-Plus + G1-13, O13, O9. #5 stoi na dowodzie logicznym, moc na przybliżeniu i syntetyku, Y na runach selekcji (R2-D9) | jak (a) + oba rachunki jako wpływ na projekt |
| **Koszt** | 0 | 0 |
| **Ryzyko** | autor widział liczby z m1 / m4, co trzeba ujawnić jedną linią | lista rośnie, choć wyniki są zbędne |

**Tekst do P11 (a):** „(8) L2 i L5 czytały tablicę NHB-II, będącą częścią danych surogatu II-Plus. (9) L5 wpłynęło także na G1-13 i przez G1-O11 na G1-O13;
reguła odczytu D ≤ N z G1-O9 powstała przy pomiarach na tablicach docelowych. (10) Raporty walidacyjne 2026-11-22 zawierają rachunki m1 (f2 JAHS) i m4
(rekordy `c674c91e`); żadna decyzja v006 na nich nie stoi.” **Miejsca.** rej:83. **W:** brak, to ujawnienie. **Zależy od:** nie.

**Rekomendacja: (a).** Lista zostaje zamknięta i prawdziwa, a żadna decyzja nie zależy od nowych spojrzeń.
**Zarzuty:** (1) „Widzieliście wynik m1”: tak, ujawnione, a teza ma dowód niezależny od danych. (2) „m4 wpłynął na wybór testu dwustronnego”: nie, argumentem jest
obsługa szkody, a moc liczę analitycznie. (3) „Lista P11 ciągle rośnie”: to skutek przeglądu przed zamrożeniem; po G6a zmiany byłyby odstępstwem.

---

### R2-D12. KG a flaga pustego VIG (R10, N7)

| | (a) Zawęzić opis | (b) Ramię KG-losowy |
|---|---|---|
| **Treść** | poprawić fixes:462 w prerejestracji: „zasiany VIG zmienia też harmonogram od 3. wywołania”; KG-losowy tylko, jeśli uruchomiony zostanie plan (b-1) | dodatkowe ramię zawsze |
| **Koszt** | 0 | 0,74 worker-h |
| **Ryzyko** | różnica KG − V0 przy 350 nierozdzielona (eksploracyjna) | koszt dla obszaru ≤ 1,7 % ewaluacji przy horyzoncie 100 |

**Miejsca.** rej:149 (plan warunkowy). **W:** „V0 weryfikuje przy pustym VIG, KG od 3. wywołania wg 1/x” (`elympus.py:149-160`). **Zależy od:** b).
**Rekomendacja: (a).** **Zarzuty:** (1) „KG miesza treść i flagę”: tak, i tekst to mówi. (2) „Przy 350 to ma znaczenie”: dlatego KG-losowy wchodzi z planem (b-1). (3) „Pilotaż s mierzy oba efekty”: zgoda, opis pilotażu zostanie poprawiony.

---

### R2-D13. Wniosek per rodzina (R13)

**(a)** Prerejestrować opisowo: δ per rodzina (JAHS, FCNet, NB201, NHB) i analizę „bez jednej rodziny” dla H1, bez testu. **(b)** Nic nie dodawać.
Koszt (a): minuty, te same runy. Moc przy efekcie w 3 warstwach: 0,263 dwustronnie (`power.py`). **W:** test funkcji agregacji. **Literatura:** brak źródła. **Zależy od:** nie.
**Rekomendacja: (a).** **Zarzuty:** (1) „Efekt z jednej rodziny”: analiza to pokaże. (2) „To wielokrotne testowanie”: bez testów i p-value. (3) „Rodzin za mało na uogólnienie”: nie uogólniamy (`CLAUDE.md` §3).

---

### R2-D14. Ochrona kodu v005 między commitami (R19)

**(a)** Nowy test poziomu 1 w plikach v006: AST 24 modułów v005 bez docstringów = AST z `c674c91e`; sprostować zdanie „bajty hashowane” w `CLAUDE.md:96-97` na „kod chroniony commitem i testem AST”.
**(b)** Tylko sprostowanie. Koszt (a): minuty implementacji, sekundy testu (V3 pokazuje wykonalność). **W:** ten test. **Zależy od:** nie.
**Rekomendacja: (a).** **Zarzuty:** (1) „AST nie obejmuje zależności”: zgoda, pakiety z lockfile są osobno. (2) „Docstringi się zmieniły”: ujawnione, bez wpływu na zachowanie. (3) „Test pisze implementujący”: nie, autor testów (Z-6).

---

### R2-D15. Momentum przy Adamie (#15)

**Kontekst.** G1-V14 (c) wybrało dwie zmienne, a G1-O14 i plan:112 wciąż mówią o kanonizacji i pomijaniu ruchu. Nierozstrzygnięte: czy ruch po momentum przy Adamie kosztuje ewaluację.

| | (a) Ruch ewaluowany | (b) Ruch pomijany w ramionach v006 |
|---|---|---|
| **Treść** | duplikat funkcjonalny jest zwykłą ewaluacją, liczony i raportowany | pomijany bez ewaluacji jak wartość niepoprawna |
| **Zastępuje** | przekreśla G1-O14 w części „pomijany” | zachowuje tę część G1-O14 |
| **Koszt** | 0 | 0 + nowa logika |
| **Ryzyko** | budżet na duplikaty | **nierówne warunki:** baseline'y N-5 na kodzie v005 nie mogą pomijać |

**Zmiany (a).** rej:122: `~~kanonizacja w adapterze […] ruch po momentum przy Adamie pomijany bez ewaluacji~~ → G1-V14 (c)`; plan:112: `momentum przy Adamie kanonizowane do stałej wartości (G1-O14)` → `momentum: dwie zmienne, duplikaty liczone (G1-V14)`.
**W:** „ten sam wynik surogatu dla obu wartości momentum przy Adamie; licznik duplikatów zgodny”. **Zależy od:** N-2, N-4. **Literatura:** Hirose 2026 (momentum przy SGD / RMSprop), strona wg raportów, nie czytałem ponownie.
**Rekomendacja: (a).** **Zarzuty:** (1) „Marnujecie budżet”: tak samo u wszystkich metod; próg przejścia na jedną zmienną daje G1-V14. (2) „P3 trafia w duplikaty częściej”: licznik to pokaże. (3) „To nie odpowiada przestrzeni z publikacji”: odpowiada kodowaniu benchmarku, a odstępstwo opisuje N-1.

## 5. Wspólne przyczyny i kolejność wdrażania

**Wspólne przyczyny.**
1. **„Brak wiedzy” ma dwa znaczenia.** Przy KG pusty graf to V0, przy NKG-zamkniętym to „wszystko niezależne, bez weryfikacji”. Stąd #1, #2, #3, N1, N2, N6, R1, R2, R4. Naprawa u źródła: **q = 0 na NKG-zamkniętym staje się nazwaną kontrolą** (R2-D1, D2, D3).
2. **Etap G6 zakładał, że wszystkie dane wejściowe istnieją przed zamrożeniem.** Stąd #4, #12, R3, R5. Naprawa: G6a / G6b (R2-D4, D5).
3. **Reguły zapisane per wywołanie, a mechanizm działa per (zmienna, cel).** Stąd #6, N4, R9 (R2-D6).
4. **Poprawki przenoszone do rejestru bez starego tekstu i odesłań.** Stąd #15, #16, #19, #20, #21, R21 (R2-P1–P16, R2-D15).

**Kolejność.**
1. R2-D1, D2, D3 razem, bo definiują ramiona i warstwy.
2. R2-D4, potem R2-D5 (cele zależą od etapów).
3. R2-D10 (stałe zależą od D2), R2-D6, D7, D8, D12.
4. R2-D9, D11, D13, D14, D15.
5. R2-P1–P16 na końcu, żeby przekreślenia objęły stan po decyzjach.

## 6. Spójność po wdrożeniu wszystkich rekomendacji

**Zmienione ID:** G1-V4, V9, V10, V12 (ramię wrażliwości, treść bez zmian), V13, V14, V17, V19, O1, O14, T3, T6, 13, kroki 5 i 11 procedury G1-6. Nowy wpis: G1-V20 i kolejne. Upada: „q\* = 0 jako wynik selekcji”, „θ = ∞ = V0” na ramieniu NKG, część „pomijany” w G1-O14.

**Liczby [RACHUNEK; 9 przestrzeni v005, II-Plus NIESPRAWDZONE].**

| Pozycja | Przed | Po |
|---|---|---|
| Ramiona | 9 | **11** (+ NKG-q0, + V0-order-v005) |
| Runy ramion, 10 przestrzeni × 60 seedów | 5 400 | **6 600** |
| Warstwy H1 / H2 | 10 / — | **9 / 9**; TOST KG: 10 |
| Seedy | 122–181 | bez zmian; P4: 122–151; selekcja: 1–30 |
| Ramiona, worker-h | 6,67 | 11 × 0,741 = **8,15** |
| Selekcja q\* | 0,79 | 0,79 |
| Krzywe P4 | 0,8 | 0,8 |
| Runy kanoniczne na źródłach NB201 | brak | ≤ 0,05 |
| Pomiar cieniowy | nieliczony (≈ 21,8 przy pełnym) | ≈ **2,2** (p = 0,1 na JAHS) |
| **Razem tor G bez awarii** | ≈ 8 (bez pomiaru cieniowego) | **≈ 12 worker-h**, ≈ 2 h zegara przy 6 workerach, ≈ 1,7 % głównego runu (701,6 h) |
| Awaria mostu JAHS | do ≈ +29 | bez zmian; czy można pominąć: nie |
| GPU | 136–313 GPU-h | bez zmian; termin między G6a a G6b |

**Sprzeczności między rekomendacjami:** nie znalazłem. Sprawdziłem w szczególności: NKG-q0 ≡ NKG-zamknięty na II-Plus (jawna własność W, R2-D3), wykluczenie q = 0 przy f2 JAHS (G = ∅ pozostaje poprawne, R2-D2), N-5 przed ramionami G na II-Plus (R2-D4, D5).

**Próba obalenia własnych rekomendacji.**
- **Wycofane:** hipoteza, że reguła braków G1-O3 tworzy cykle przy G = ∅. Wynik 0/1 080 (V2), więc nie proponuję dla niej osobnej naprawy.
- **Wycofane:** pierwotny zamiar rekomendowania usunięcia leniwej dominacji. Dowód dotyczy tylko JAHS, a na przestrzeniach bez remisów f2 zysk jest możliwy.
- **Skorygowane:** „koszt ≈ 0” dla kontroli q = 0 z review-2 jest za niski. Test wymaga pełnego ramienia (0,74 worker-h) i na JAHS największego pomiaru cieniowego (12,0 worker-h bez próbkowania).
- **Utrzymane, ze słabością:** R2-D1 przy efekcie rzędu syntetycznego ma moc 0,19. Procedura jest poprawna, ale wynik „nie wykazano” jest prawdopodobny.

**Sprawy [otwarte] po wdrożeniu:** wszystkie R2-D; moment selekcji q\*; plan przy (b-1); pilotaż s; Y; PAR2 / PAR10; PDF-y COCO, van Elterena, Romano, Noska, Bartz-Beielsteina i źródła procedury bramkowej; odpowiedzi a–d.

## 7. Wpisy proponowane do `v007-ideas.md`

| Data | Pomysł | Skąd |
|---|---|---|
| 2026-11-22 | Wpisy częściowe eLyMPuS (`_compute` tylko dla potrzebnych wartości), żeby leniwa dominacja dawała zysk także przy remisach f2 | R2-D6 (b) |
| 2026-11-22 | Model addytywny bez weryfikacji (NKG, G = ∅) jako osobna metoda przy bardzo małym budżecie; na syntetyku wyraźnie bije V0 | R1, R2, V1 |
| 2026-11-22 | Większa liczba seedów lub przestrzeni dla kontrastu „graf prawdziwy vs losowy” (efekt syntetyczny δ ≈ 0,04, moc 0,19 przy 60 seedach) | R2-D1 |

## 8. Czego nie sprawdziłem i dlaczego

- **`m1_lazy.py` i `m4_power.py`:** celowo nieuruchomione, bo czytają wartości instancji docelowych lub krzywe z rekordów (G1-T6). Zastąpiłem je dowodem logicznym i rachunkiem analitycznym. Liczby 0 / 91 704 oraz tabela mocy z review-1 §5: NIESPRAWDZONE.
- **Efekty na prawdziwych przestrzeniach:** NIESPRAWDZONE. Wszystkie wyniki R1, R2, R8, V1, V2 dotyczą funkcji syntetycznych.
- **Zysk leniwej dominacji poza JAHS:** NIESPRAWDZONE, wymaga odczytu f2. Na NB201 można to zmierzyć tylko na źródłach (minuty CPU).
- **R20 (energia NB201 między zbiorami):** NIEROZSTRZYGNIĘTE. Rozstrzygnie korelacja rang energii cifar100 vs ImageNet16-120, minuty CPU, tylko źródła. Nie liczyłem, bo to nowe użycie danych w projekcie i wymaga zgody autora.
- **Czy wycinek NHB to te same treningi co NB201 przy 12 epokach** (review-0 §6.4): NIEROZSTRZYGNIĘTE z plików; słabo dotyka G1-O11.
- **Koszt pomiaru cieniowego NKG-1/x, KG, V0, koszt II-Plus, czas treningu na RTX 4090, zimny start mostu:** NIESPRAWDZONE; wymagają pilotażu lub kodu v006.
- **Pełna lektura:** `fixes` czytałem w sekcjach D8–D10, D19 i we wskazanych wierszach, nie w całości. Nie czytałem w tej pracy `chapters/`, `v005-preregistration.md`, `v005-audit-cards.md`, plików `v006-g0-*` poza cytowanymi wierszami, `p3/engine.py`, substratów poza grepem. Twierdzenia o nich pochodzą z cytowanych miejsc.
- **Cytowania sprawdzone przeze mnie w PDF-ie:** noisedpx s. 4, Hauschild s. 14, Kitchenham s. 28 i 41, Hirose 2026 s. 5. Pozostałe cytaty w raportach: nie weryfikowałem ponownie.
- **Procedura bramkowa, van Elteren, TOST, Romano, COCO:** brak PDF-ów; wszystkie wymagają PDF-u przed użyciem w tekście.

## Załącznik A. Moje rachunki

Skrypty są poza repozytorium, w katalogu tymczasowym sesji. Uruchamiane z `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0`, seed główny 20261122. Łączny czas wszystkich powtórzeń i V1–V4: ≈ 6 min. Skrypty testerów wyodrębniono bez zmian z załączników raportów.

| Rachunek | Co | Wynik |
|---|---|---|
| Powtórzenia | `mech_sim`, `mech_an`, `qsel`, `extra`, `power`, `m2_fihc`, `m3_cost`, `m5_shadow`, `m6_order` | zgodne z raportami |
| V1 | `qsel` z podwójnie centrowanymi tablicami, a = 0, 12 krajobrazów × 6 q × 30 seedów | q\* = 0 w 12/12; mediana miary 60,8 (q = 0) vs 75,7–80,6 |
| V2 | FIHC, G = ∅, reguła braków G1-O3 vs `_compute` v005, walidacja komórki, 36 × 30 runów | CheckCircuits 0/1 080, krawędzie 0/1 080 w obu |
| V3 | AST 24 plików v005: `c674c91e` vs drzewo robocze, bez docstringów | 0 różnic; `git status` v005 i `configs`: czysto |
| V4 | SE = √(121 / (3 · 3600 · K)); MDE = (z₁₋α/₂ + z₀,₈) · SE; moc = Φ(δ/SE − z₁₋α/₂) | K = 10: 0,0335, MDE 0,094; K = 9: 0,0353, MDE 0,099; moc przy δ = 0,038 / 0,10: 0,189 / 0,809 |

Koszt pomiaru cieniowego: 900 × 1 288 × 0,0305 / 3600 = 9,82; 180 × 7 858 × 0,0305 / 3600 = 11,98; próbka: 0,1 × 21,80 = 2,18 worker-h. Założenie: liczba różnych zapytań maleje proporcjonalnie do p [SZACUNEK].

### V1: v1_pure.py (importuje `mech_sim.py` z review-2 i `qsel_fn.py` = definicje Q, metric, runG z `qsel.py`)

```python
# V1: qsel.py z PRAWDZIWIE czysta epistaza (tablice b podwojnie centrowane, a=0). Syntetyk, seed 20261122.
import random,numpy as np,pandas as pd
from mech_sim import *
from qsel_fn import metric,runG,Q
rows=[]
for li in range(12):
    dens=[.3,.6][li%2]; noise=[0,.3][(li//2)%2]
    L=Land(20261122+li,dens,noise); L.a=[x*0 for x in L.a]
    main_share=[]
    for p in L.E:
        t=L.b[p]; c=t-t.mean(0,keepdims=True)-t.mean(1,keepdims=True)+t.mean(); main_share.append(1-c.var()/t.var()); L.b[p]=c
    L.memo={}
    rr=random.Random(li); S=[L(Genotype(values=tuple(rr.randrange(k) for k in DOM))) for _ in range(4000)]
    lo=(min(x[0] for x in S),min(x[1] for x in S)); hi=(max(x[0] for x in S),max(x[1] for x in S))
    T=np.median([[hv(run('CAN',L,s)[0][:b],lo,hi) for b in (50,75,100)] for s in range(1000,1030)],0)
    s_=lambda p: float(np.abs(L.b[p]).mean()); R=sorted(L.E,key=lambda p:-s_(p)); med={}
    for q in Q:
        G=R[:int(round(len(PAIRS)*q/100))] if q else []
        med[q]=float(np.median([metric(runG(L,G,7000+s),T,lo,hi) for s in range(30)]))
    best=min(med.values()); rows.append(dict(li=li,dens=dens,noise=noise,qstar=min(q for q,v in med.items() if v==best),main=np.mean(main_share),**{f'q{q}':med[q] for q in Q}))
d=pd.DataFrame(rows); print('udzial wariancji tablic b w efektach glownych przed centrowaniem: %.3f'%d.main.mean())
print('q* counts:',d.qstar.value_counts().sort_index().to_dict()); print(d[[f'q{q}' for q in Q]].median().round(1).to_dict())
```

### V2: v2_o3.py

```python
# V2: czy przy G = pusty i regule brakow G1-O3 moze wystapic cykl / CheckCircuits? Syntetyk, domeny JAHS, walidacja komorki.
import random,numpy as np,sys
sys.path.insert(0,'c:/Workspace/Uczelnia/p3net_gecco2027/implementation/lib/src')
import p3net.v005.elympus as E
from p3net.problem.genotype import Genotype
from mech_sim import Land,DOM
ED=[(0,1),(0,2),(1,2),(0,3),(1,3),(2,3)]
def ok(x):
    r={0}
    for (u,v),o in zip(ED,x[:6]):
        if o!=0 and u in r: r.add(v)
    return 3 in r
class O3(E.ELyMPuS):
    def _find2(s,x,var,val):
        for e in s.entries[var]:
            if all(e.solution[j]==x[j] for j in s.vig[var]) and e.f[x[var]] is not None and e.f[val] is not None: return e
    def _compute(s,x,var):
        f=[]
        for v in range(s.domains[var]):
            y=x[:var]+(v,)+x[var+1:]
            f.append((yield Genotype(values=y)) if ok(y) else None)
        return f
    @staticmethod
    def _ordering(f):
        return tuple(None if f[i] is None or f[j] is None else E._sign(f[i]-f[j]) for i in range(len(f)) for j in range(i))
    def _pc_gen(s,x,var,value,verify):
        xv=tuple(x.values); e=s._find2(xv,var,value)
        if e is not None and not verify: return E._sign(e.f[xv[var]]-e.f[value])
        f=yield from s._compute(xv,var)
        if e is not None:
            a,b=s._ordering(e.f),s._ordering(f)
            if any(p is not None and q is not None and p!=q for p,q in zip(a,b)):
                yield from s._rll_gen(Genotype(values=e.solution),x,var)
        s.entries[var].append(E._Entry(xv,f))
        return E._sign(f[xv[var]]-f[value])
class Never:
    def start_call(s,e): return False
    def end_call(s,a,b): pass
circ=[0]; orig=E._check_circuits
def cc(*a):
    circ[0]+=1; return (yield from orig(*a))
E._check_circuits=cc
def run(li,seed,cls,b=100):
    L=Land(20261122+li,[.1,.3,.6][li%3],[0,.3][(li//3)%2]); rng=random.Random(seed); c={}; els=(cls(DOM,rng),cls(DOM,rng)); circ[0]=0; calls=0
    def F(v):
        if v not in c: c[v]=L(Genotype(values=v))
        return c[v]
    while len(c)<b and calls<400:
        calls+=1
        x=tuple(rng.randrange(k) for k in DOM)
        while not ok(x): x=tuple(rng.randrange(k) for k in DOM)
        F(x); g=E._fihc_elympus_gen(Genotype(values=x),els,Never(),rng,None,lambda h: ok(tuple(h.values)))
        try:
            y=next(g)
            while len(c)<b: y=g.send(F(tuple(y.values)))
            break
        except StopIteration: pass
    return circ[0],sum(len(v) for v in els[0].vig.values())//2+sum(len(v) for v in els[1].vig.values())//2
for nm,cls in (('v005 _compute (bez brakow)',None),('G1-O3 (braki = nie trafia)',O3)):
    if cls is None:
        class V(O3):
            def _find2(s,x,var,val): return E.ELyMPuS._find(s,x,var)
            def _compute(s,x,var): return (yield from E.ELyMPuS._compute(s,x,var))
        cls=V
    R=np.array([run(l,5000+s,cls) for l in range(36) for s in range(30)])
    print(nm,'runy:',len(R),'| runy z CheckCircuits:',int((R[:,0]>0).sum()),'| runy z >=1 krawedzia:',int((R[:,1]>0).sum()),'| srednio krawedzi: %.3f'%R[:,1].mean())
```

### V3: porównanie AST

```python
import ast, subprocess
def strip(t):
    for n in ast.walk(t):
        if isinstance(n,(ast.Module,ast.ClassDef,ast.FunctionDef,ast.AsyncFunctionDef)) and n.body \
           and isinstance(n.body[0],ast.Expr) and isinstance(getattr(n.body[0],'value',None),ast.Constant) \
           and isinstance(n.body[0].value.value,str):
            n.body=n.body[1:] or [ast.Pass()]
    return ast.dump(t)
fs=[f for f in subprocess.check_output(['git','ls-tree','-r','--name-only','c674c91e','implementation/lib/src/p3net/v005/'],text=True).split() if f.endswith('.py')]
print([f for f in fs if strip(ast.parse(subprocess.check_output(['git','show','c674c91e:'+f]).decode()))!=strip(ast.parse(open(f,encoding='utf-8').read()))])
```
