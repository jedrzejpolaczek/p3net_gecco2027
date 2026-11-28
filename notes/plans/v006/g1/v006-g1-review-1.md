# v006 G1 — druga walidacja projektu przed zamrożeniem (2026-11-22)

**Ograniczenie niezależności (ujawnione, decyzja autora 2026-11-22).** Ten raport napisała ta sama sesja, która jest
autorem `v006-g1-review.md` i wcześniej czytała fragmenty `v006-g1-validation-fixes.md` (D1, D2, D6, D10, D14, D16, P4,
P14). Warunek „sekcje 1–7 przed lekturą obu plików” jest więc **złamany co do pamięci sesji**. Przy pisaniu sekcji 1–7
żadnego z tych plików nie otwierałem ponownie, a wszystkie liczby policzyłem od nowa. Nie jest to jednak recenzja
niezależna: znaleziska pokrywające się z pierwszą recenzją nie są niezależnym potwierdzeniem.

Oznaczenia: [SPR] sprawdzone · NIESPRAWDZONE · [WNIOSEK] · [SZACUNEK] · [RACHUNEK]. „Rejestr” = `v006-g1-decisions.md`,
„plan” = `v006-plan.md`. Rachunki R1–R6: Załącznik A.

## 1. Podsumowanie

**Gotowość do zamrożenia: niegotowe.** Cztery znaleziska blokują zamrożenie, ale ich usunięcie to głównie decyzje i
zapisy, a dodatkowy koszt obliczeń jest mały (rząd 1–2 worker-h, poza ewentualnym przesunięciem treningów GPU).
Mechanizm eLyMPuS, rotacja źródeł, seedy i rachunek głównej siatki są spójne.

Trzy największe ryzyka:
1. **H1 nie mierzy wiedzy.** NKG-zamknięty różni się od V0 przede wszystkim brakiem weryfikacji. Na funkcji syntetycznej
   wariant z pustym grafem kończy 37–38 wywołań FIHC przy b = 100, a V0 0–1 (R2). Wynik H1 może więc być dodatni bez
   żadnego wkładu przeniesionej struktury, a jedyna hipoteza potwierdzająca tego nie rozróżnia (#1).
2. **q\* = 0 jest dopuszczalnym wynikiem selekcji i nie ma interpretacji.** Wtedy KG jest identyczny z V0, więc werdykt
   „equivalent” powstaje mechanicznie, a wersje zepsute i oracle tracą treść (#2).
3. **Kolejność etapów jest niewykonalna dla NHB i NHB-II-Plus.** Baza ma być w hashu w G6 i przejść kappę przed G6, a
   treningi, które ją tworzą, są po G6 (#4).

Dodatkowo leniwa dominacja **nie oszczędza na JAHS ani jednej ewaluacji** przy obecnym `_compute` (0 z 91 704 stanów,
R1, #5).

## 2. Tabela znalezisk

Waga: K = krytyczne, W = ważne, D = drobne. Typ: F = fakt, O = ocena, P = pytanie.

| # | Wym. | Waga | Typ | Opis | Dowód | Najmocniejszy kontrargument | Skutek (ID) | Rekomendacja i koszt |
|---|---|---|---|---|---|---|---|---|
| 1 | B, D | K | F + O | **H1 miesza dwa efekty:** usunięcie weryfikacji i treść wiedzy. Jedyna hipoteza potwierdzająca porównuje NKG-zamknięty z V0, więc wynik dodatni nie wspiera tezy „transfer struktury” (G1-11) | rejestr:149 („jedyna hipoteza potwierdzająca”), :139 (q = 0 tylko jako punkt krzywej P4); `v005/elympus.py:92-93`; R2: pusty graf bez weryfikacji 37–38 FIHC, V0 0–1, koszt wywołania ≥ 2: 2 ewaluacje [RACHUNEK, funkcja syntetyczna, bez mixing] | Ramiona kontrolne już są (losowa G1-V7, q = 0). To prawda, ale rejestr nie nadaje im testu ani interpretacji, a R2 nie mówi, która wersja daje lepszą jakość | G1-V19, G1-V9, G1-11 | Druga hipoteza w procedurze bramkowej (gatekeeping, bez wzrostu α): NKG-zamknięty(q\*) vs kontrola q = 0 i vs graf losowy. Koszt: 1 ramię q = 0 ≈ 0,74 worker-h + pomiar cieniowy (#7) |
| 2 | A, B | K | F | **q\* = 0 jest dopuszczalne:** siatka zawiera q = 0, wykluczone jest tylko q = 100 %, a remis idzie do mniejszego q. Skutki: KG ≡ V0 (δ = 0, „equivalent” mechanicznie), wersje zepsute ≡ NKG-zamknięty, oracle ≡ pusty graf | rejestr:94, :134, :137, :108; R2 pokazuje silną presję na rzadki graf: koszt wywołania 2 przy G = ∅, 35–40 przy 12 krawędziach | Selekcja może nigdy nie wybrać 0. Nie wiadomo tego przed pilotażem, a skutek jest zerojedynkowy | G1-V4, G1-V7, G1-O10, G1-V19 | Wykluczyć q = 0 z selekcji albo zapisać przed danymi: „q\* = 0 w foldzie = brak przeniesionej struktury, H1 i KG nieinterpretowalne w tym foldzie”. Koszt: 0 |
| 3 | A, C | K | F | **NKG-zamknięty na NHB-II-Plus jest sprzecznie zdefiniowany.** Dla NKG wszystkie pary są tam „nieznane”, a w świecie zamkniętym nieznane = niezależne. Wtedy G = ∅, czyli kontrola q = 0, a nie przewidywane „NKG ≈ V0”. Ta przestrzeń to 1/10 wagi H1 | rejestr:80, :100, :138 (G = ∅ ⇒ brak weryfikacji), :143 (ii), :183 | Autor mógł mieć na myśli NKG-1/x, dla którego „≈ V0” jest poprawne. Rejestr pisze jednak „NKG” bez rozróżnienia, więc rozstrzygałby implementujący | G1-V13, G1-O12, H1 | Rozstrzygnąć: wyłączyć II-Plus z H1 (9 warstw) albo użyć tam G z par wspólnych. Skorygować przewidywanie. Koszt: 0 |
| 4 | A, C | K | F | **Kolejność niewykonalna.** Krok 11 hashuje bazę w G6, krok 5 wymaga kappy na całej tabeli przed G6, G1-V9 sprawdza pary ≤ N przed zamrożeniem, ale treningi NHB (baza NHB i II-Plus) są po G6. Także „pomiar w G3” poprzedza kod pomiaru z G4 | rejestr:97, :139, :159, :161, :167; plan:35, :42-43 | Krok 11 ma opcję „w hashu tylko reguła” dla q\*. Dotyczy ona jednak q\*, nie bazy | G1-O4, G1-V16, G1-V9, kroki 3, 5, 11 | Treningi jako jawny wyjątek przed G6 albo zamrożenie dwuetapowe (reguły w G6, hash bazy NHB przed G7, kappa NHB przed G7). Koszt: 136–313 GPU-h bez zmian, inny termin |
| 5 | C, D | W | F | **Leniwa dominacja nie oszczędza na JAHS.** `_compute` liczy wszystkie k wartości, więc pominięcie f1 oszczędza tylko wtedy, gdy **każdy** poprawny kandydat jest ściśle gorszy na f2. Na JAHS nie zdarza się to nigdy (remisy `none` / `skip` / `avg_pool`). Szacunek „5–10 % budżetu” liczy kandydatów, nie ewaluacje | R1: 0 / 91 704 stany × 3 zbiory; ściśle gorszych kandydatów 35,2 % (zgodne z 7/20); `elympus.py:77-83, 94`; `v006-g0-literature.md:124-128` | v006 może liczyć tylko potrzebne wartości. To jednak łamie „wpis = wszystkie k wartości” (Z-E1) i nie ma takiej decyzji. Na innych przestrzeniach (f2 bez remisów) zysk możliwy: NIESPRAWDZONE | G1-T1 pyt. 2, G1-V10, G1-T7 | Zapisać zysk = 0 na JAHS albo zdecydować o wpisach częściowych. Licznik z G1-T7 zostaje. Koszt: 0 |
| 6 | A, C | W | F | **Leniwa dominacja a weryfikacja per zmienna nie są zdefiniowane razem.** W NKG-1/x f1 może być weryfikowane, a f2 nie. G1-V10 pomija f1 przy odpowiedzi f2 z pamięci, a jednocześnie wymaga kolejności v005 w „wywołaniu weryfikowanym”, które w NKG nie jest własnością wywołania | rejestr:10, :138, :140 | Na JAHS skutek jest zerowy (#5) | G1-V10, G1-1, własność W z G1-V10 | Reguła per (zmienna, cel): f1 weryfikowane nigdy nie jest pomijane. Koszt: 0 |
| 7 | C | W | F + szac. | **Koszt pomiaru cieniowego pominięty w planie.** Każda odpowiedź bez weryfikacji to zapytania poza budżetem. Na JAHS może to przewyższyć całą siatkę | plan:46 (≈ 8 worker-h bez tej pozycji); rejestr:147; R5: 108 / 374 / 1 835 / 9 211 zapytań na run przy 23 / 12 / 5 / 0 krawędziach; 0,0272 s na zapytanie (mediana, 90 runów b = 350) | R5 to funkcja syntetyczna bez mixing, więc to rząd wielkości. Cache zapytań może obniżyć koszt | G1-V17, plan G7 | Pilotaż przed G6; limit lub próbkowanie cieniowe na JAHS jako decyzja. Koszt: +0,7 do +12,5 worker-h (q\* = 0: ≈ 63) |
| 8 | B | W | F + O | **V0 jest obciążony naszą decyzją.** Pełny porządek (G1-V12) wykrywa więcej „zależności” z szumu niż porządek względem wartości 0 z v005, więc V0 płaci więcej za RLL, a NKG-zamknięty tego nie płaci. Przewaga H1 może częściowo wynikać z osłabienia odniesienia | R6, szum sd = 0,2: krawędzie 2,36 → 3,49, ukończone FIHC 0,55 → 0,33 (150 seedów); rejestr:142; `elympus.py:86-87` | Pełny porządek jest poprawniejszy i odpowiada D_rank. R6 to funkcja syntetyczna | G1-V12, H1, pytanie d) | Ramię wrażliwości „V0 z porządkiem v005” albo jawne zdanie w Limitations. Koszt: ≈ 0,74 worker-h |
| 9 | B | W | F | **Strona testu H1 nie jest zadeklarowana.** „Przewaga, α = 0,05” nie mówi, czy test jest jedno-, czy dwustronny, a od tego zależy moc | rejestr:131, :149; CLAUDE.md §3 („α zawsze zadeklarowane wprost”); R4: r = 10 %: moc 0,36 vs 0,49; r = 20 %: 0,77 vs 0,85 | v005 używał testów dwustronnych (`tests.py:42`), więc to domyślne odczytanie. Prerejestracja nie może jednak opierać się na domyśle | G1-V1, G1-V19 | Zapisać stronę testu. Koszt: 0 |
| 10 | B | W | F + szac. | **Margines m = 0,147 może dopuszczać dużą oszczędność.** W moim modelu δ = 0,128 odpowiada r = 30 %, a rejestr podaje δ ≈ 0,09 dla r = 10 %. Różnica wynika z traktowania runów bez celu (u mnie nie przesuwają się) | R4; rejestr:149 | Mój model jest konserwatywny: runy cenzurowane nie korzystają z oszczędności, a przy celu @100 jest ich 50–73 % | G1-V19 (Y) | Policzyć Y w obu modelach cenzury przed G6. Koszt: minuty CPU |
| 11 | A, C | W | F | **Cele G1-V2 nie istnieją na źródłach NB201.** Selekcja na cifar100 / ImageNet16-120 wymaga celów z kanonicznego P3 i frontów IGD+, a v005 ma tylko `cifar10-valid` | rejestr:132, :135, :181; `spec.py:25-35`; plan:43 (adaptery bez tych runów) | Koszt jest znikomy | G1-V2, G1-V5 | Dopisać runy kanonicznego P3 na 2 zbiorach (seedy, kod) i budowę frontów. Koszt ≈ 0,01–0,05 worker-h [SZACUNEK] |
| 12 | A, B | W | F | **Cel na NHB-II-Plus powstaje po zamrożeniu.** Rekordy v005 nie obejmują tej przestrzeni, a N-5 zależy od G6. Zasada „stałe ustalone przed runami” nie jest tu spełniona i lista P11 tego nie obejmuje | rejestr:83, :132; plan:115 | Cel nie wpływa na przebieg runów, tylko na analizę | G1-V2, G1-T6, N-5 | Zapisać regułę: cel z N-5 liczony przed odsłonięciem ramion G; albo osobne runy przed G6 | 
| 13 | B | W | F | **Lista P11 pomija II-Plus.** Pomiary L2 i L5 czytały tablicę NHB-II, a ta jest częścią danych surogatu II-Plus. Wcześniejsze spojrzenie dotyczy więc też tej instancji docelowej | rejestr:83, :113 („combined”); Hirose 2026, s. 5: „combined them with the existing NAS-HPO-Bench-II tabular dataset” | Rejestr wyklucza te dane z bazy (:120, :184), więc to brak ujawnienia, nie wyciek do bazy | G1-T6 (P11) | Dopisać do P11. Koszt: 0 |
| 14 | A | W | F | **Siatka q nie jest ustalona:** „7–8 punktów” bez wartości. Brak reguły zaokrąglenia q % przy 15 lub 28 parach, brak zaokrąglenia 10 % / 50 % zamian, „q per cel” bywa czytane jako cel optymalizacji albo cel rotacji | rejestr:94, :134-137 | Część wartości może powstać w G2. Rejestr sam uznaje to za przyczynę błędu F1 z v005 (:89-90) | G1-O1, G1-V6, G1-V7 | Podać wartości, `ceil` / `floor` i przypadek G z 1–3 krawędziami. Koszt: 0 |
| 15 | A | W | F | **Momentum przy Adamie: dwie sprzeczne decyzje.** Plan i G1-O14 wymagają kanonizacji, G1-V14 wybiera dwie zmienne z duplikatami. G1-O14 nie jest przekreślone | plan:112; rejestr:122, :144 | G1-O14 ma odsyłacz „→ G1-V14” | G1-O14, G1-V14, N-2 | Przekreślić G1-O14 i poprawić plan:112. Ustalić, czy ruch po momentum przy Adamie jest pomijany. Koszt: 0 |
| 16 | A | W | F | **f1 źródła NB201 ma dwie definicje:** średnia z seedów (G1-O6) i seed 777 (G1-V6). Dostępność 777 i 888 dla każdej komórki cifar100 i ImageNet16-120: NIESPRAWDZONE (L3 bierze `seeds[0]`, `seeds[1]` na cifar10-valid) | rejestr:99, :136, :181; `nb201_dep.py:93-97` | G1-V6 jest późniejsze | G1-O6, G1-V6 | Oznaczyć zastąpienie i sprawdzić pokrycie seedów. Koszt: minuty |
| 17 | B, C | W | F | **Krzywa P4 nie ma zbioru seedów.** Nie wiadomo, czy biegnie na seedach deweloperskich, czy testowych 122–181, na ilu i na których instancjach. Plan liczy ją za 0,8 worker-h, co odpowiada 2 wariantom × 30 seedów | plan:46; rejestr:139, :166 | P4 jest raportem, nie selekcją | G1-14 P4, G1-V9 | Zapisać seedy. Przy testowych pokazać, że nie wpływają na q\*. Koszt: 0,8 lub 1,6 worker-h |
| 18 | A | W | F | **Rejestr nie wystarcza do implementacji analizy H1 × KG.** Interpretacja werdyktów i tabela 2 × 4 są tylko w pliku napraw | rejestr:125, :149 | Rejestr jawnie wskazuje miejsce | G1-V19, zasada jednej wersji prawdy | Przenieść tabelę do rejestru lub karty. Koszt: minuty |
| 19 | A | D | F | **Nieaktualne liczby bez przekreślenia:** 18–45 h, 1 200 runów na ramię, „≈ 4,5 h CPU” | rejestr:80, :81, :95 wobec plan:46 | Mają odsyłacze do nowszych wpisów | G1-T3, G1-T4, G1-O2 | Przekreślić |
| 20 | A | D | F | Krok 6 odsyła do G1-T6 „z rozszerzeniem”, które zostało przekreślone i zawężone | rejestr:83, :162 | — | G1-V16 | Poprawić odsyłacz |
| 21 | A | D | F | q = 100 % to nie „graf pełny”, gdy ranking obejmuje tylko pary z D > 0 (f2 JAHS: 45/45 z D = 0; FCNet f2: 8/72) | rejestr:94, :136, :177; `v006-g0-domain-knowledge.md:536` | Dotyczy punktu poza selekcją | G1-O1 | Sprostować opis |
| 22 | C | D | F | Seed bootstrapu TOST nie jest ustalony (v005 miał `TOST_SEED`) | rejestr:149; `spec.py:46` | Oczywiste uzupełnienie | G1-V19 | Dopisać |
| 23 | B | D | F | Cytat G1-7 nie jest dosłowny i ma węższy kontekst: źródło definiuje **perfect DSM** przez istnienie progu, nie procedurę progowania | rejestr:41; `przewozniczek2026noisedpx`, s. 4: „A perfect DSM is a matrix that allows recovering VIG G with the following rule: for some threshold θ if D(g,h)>θ then G(g,h)= 1” | Sens ogólny jest bliski | G1-7 | Poprawić cytat, oznaczyć jako adaptację |
| 24 | B | D | F | Kappa u Kitchenham (§6.2.3) dotyczy decyzji o włączeniu prac. Użycie do kodowania „pomiar vs literatura” to adaptacja | Kitchenham, s. 28; rejestr:35, :161 | §6.4.3 wspiera dwie osoby przy ekstrakcji | G1-V16 | Oznaczyć jako adaptację |
| 25 | D | D | O | Przesłanka z Q7 dotyczy starego V0. Nowy V0 ma trzy zmiany (komórki niepoprawne, pełny porządek, leniwa dominacja), więc „V0 gorszy od P3” trzeba sprawdzić na nim | plan:11; rejestr:63, :140, :142 | Rejestr tego nie ukrywa (:140) | plan: Cel | Zdanie w prerejestracji |

Obalone w trakcie pracy: hipoteza, że rachunek 0,8 worker-h dla selekcji jest zaniżony. Selekcja biegnie przy b = 100, a
rekordy dają 1 440 × 1,835 s = 0,73 h na JAHS (R3), czyli zgodnie z planem.

## 3. Lista sprzeczności

| # | Miejsce A | Miejsce B | Sprzeczność |
|---|---|---|---|
| 1 | rejestr:167 (hash bazy w G6) | rejestr:97, :159 (treningi po G6) | baza NHB nie istnieje w G6 |
| 2 | rejestr:161 (kappa przed G6) | rejestr:159 | tabela par NHB niepełna przed G6 |
| 3 | rejestr:61, :98, :99, :136 („w G3”) | plan:42-43, rejestr:159 (G3 = testy, kod w G4) | pomiar przed kodem |
| 4 | rejestr:143, :183 („NKG ≈ V0”) | rejestr:80, :138 (świat zamknięty, G = ∅ bez weryfikacji) | przewidywanie fałszywe dla NKG-zamkniętego |
| 5 | rejestr:122, plan:112 (kanonizacja) | rejestr:144 (dwie zmienne) | reprezentacja momentum |
| 6 | rejestr:99 (f1 = średnia) | rejestr:136, :181 (seed 777) | definicja f1 źródła |
| 7 | rejestr:94 (q = 100 % = graf pełny) | rejestr:136 (tylko D > 0) | znaczenie końca siatki |
| 8 | rejestr:80, :81 (18–45 h, 1 200 runów) | plan:46, rejestr:133 (8 worker-h, tylko b = 350, 60 seedów) | koszt i siatka |
| 9 | rejestr:162 („z rozszerzeniem”) | rejestr:83 (rozszerzenie przekreślone) | nieaktualny odsyłacz |
| 10 | `v006-g0-literature.md:124-128` (5–10 % budżetu) | R1, `elympus.py:77-83` | zysk leniwej dominacji na JAHS = 0 |
| 11 | plan:3 („szkic do akceptacji”) | plan:39 (G0 zamknięte), rejestr | nieaktualny status |

## 4. Macierz wycieku

✓ = zgodne z regułą · ⚠ = ujawnione wcześniejsze spojrzenie albo luka. Kolumna „kalibracja n” jest wspólna: NB201
cifar100 i ImageNet16-120 (rejestr:145), czyli poza wszystkimi celami. Oracle z definicji używa celu i jest wyłączony z
własności W (rejestr:108, :184).

| Cel | Baza | q | Kalibracja n | Oracle | Projekt analizy |
|---|---|---|---|---|---|
| JAHS C10 | ✓ CRC + FMN (:177); f2 ze wzoru (F-6) | ✓ S ∈ {CRC, FMN} (:177) | ✓ | ✓ miarka | ⚠ cele z rekordów v005 (P11, :83) |
| JAHS CRC | ✓ C10 + FMN (:178) | ✓ | ✓ | ✓ | ⚠ jw. |
| JAHS FMN | ✓ C10 + CRC (:179) | ✓ | ✓ | ✓ | ⚠ jw. |
| FCNet protein | ✓ 3 pozostałe (:180) | ✓ | ✓ | ✓ | ⚠ L1 na celu + P11 |
| FCNet slice | ✓ jw. | ✓ | ✓ | ✓ | ⚠ jw. |
| FCNet naval | ✓ jw. | ✓ | ✓ | ✓ | ⚠ jw. |
| FCNet parkinsons | ✓ jw. | ✓ | ✓ | ✓ | ⚠ jw. |
| NB201 cifar10-valid | ✓ cifar100 + ImageNet16 (:181) | ✓, ale brak celów na źródłach (#11) | ✓ (te same tablice co źródła, nie cel) | ✓ | ⚠ L3 i L5 na celu + P11 |
| NHB | ✓ wycinek CIFAR-100 (:182) | ⚠ z NB201, wybór reguły oparty na L5 z tablicą NHB (ujawnione, :83, :109) | ✓ | ✓ | ⚠ L2, L5 + P11 |
| NHB-II-Plus | ✓ pary wspólne z G1-15 (:183) | ⚠ jw. (:121) | ✓ | ✓ | ⚠ **brak w P11** (#13); cel po G6 (#12) |

Lista G1-T6 jest kompletna dla 9 przestrzeni v005. Brakuje w niej II-Plus. Wyjątek dla rekordów v005 uważam za
uzasadniony: cele z algorytmu referencyjnego mają precedens w COCO (wg rejestru:83; PDF-u brak, więc nie sprawdziłem
samodzielnie), a ramiona v006 biegną na świeżych seedach.

## 5. Przeliczony koszt

Dane: `analysis/per_run.csv`, ramię `v005_p3_elympus`, średnia `wall_seconds` na run (R3). Założenie o największym
wpływie: koszt ramienia v006 ≈ koszt P3-eLyMPuS v005 na ewaluację.

| Pozycja | Rachunek | Worker-h | Status |
|---|---|---|---|
| 9 ramion, 9 przestrzeni, 60 seedów, b = 350 | 9 × 2 × (90 × 13,846 + 30 × 2,456 + 30 × 0,370 + 120 × 0,025) s | **6,67** | [RACHUNEK], zgodne z planem |
| Selekcja q\* (4 800 runów, b = 100) | 1 440 × 1,835 + 2 880 × 0,004 + 480 × 0,399 s | **0,79** | [RACHUNEK], zgodne z planem |
| Krzywe P4 | 2 warianty × 8 q, b = 100; 30 lub 60 seedów | 0,8 lub 1,6 | seedy niezapisane (#17) |
| Pomiar cieniowy (5 ramion bez weryfikacji, 180 runów JAHS na ramię) | zapytania R5 × 0,0272 s | **0,7 / 2,5 / 12,5**; q\* = 0: 63 | [SZACUNEK] dla 23 / 12 / 5 / 0 krawędzi f1 |
| Baza JAHS (n = 8) | 3 × 8 × 713 × 0,0272 s | 0,13 + 3 ładowania | [SZACUNEK] |
| Runy kanoniczne na źródłach NB201 | 2 × 30 runów | ≤ 0,05 | [SZACUNEK] |
| Ramiona dodane w rekomendacjach (#1, #8) | 2 × 0,74 | 1,5 | opcjonalne |
| **Razem tor G bez awarii** | | **≈ 9–21 worker-h** | zegar ≈ 1,5–3,5 h przy 6 workerach; 1,3–3 % głównego runu (701,6 h, rejestr:48) |
| Awaria mostu JAHS | wg plan:46 | do ≈ +29 | ryzyko |
| Treningi GPU (n = 8, s = 2) | 417 · 8 · 2 = 6 672 treningi; tempo z rejestru:120 (100–230 GPU-h na ~4 900) | **136–313 GPU-h**, 6–13 dni, ≈ $120–280 | [SZACUNEK]; czas na RTX 4090 NIESPRAWDZONY |

NIESPRAWDZONE: koszt NHB-II-Plus (surogat MLP, brak pomiaru), N-5, Q-3, zimny start mostu. Największe ryzyko przekroczenia
to n > 8 z kalibracji (koszt GPU rośnie liniowo) i pomiar cieniowy przy rzadkim G.

**Moc H1 [RACHUNEK R4].** 9 przestrzeni v005, 60 seedów na ramię, 1 500 powtórzeń, seed 20261122. V0 przybliżone rekordami
P3-eLyMPuS, oszczędność r skraca tylko runy, które osiągnęły cel.

| r | średnie δ | moc, test dwustronny α = 0,05 | moc, jednostronny α = 0,05 |
|---|---|---|---|
| 0 (błąd I rodzaju) | −0,001 | 0,058 | 0,061 |
| 5 % | 0,035 | 0,156 | 0,256 |
| 10 % | 0,056 | 0,363 | 0,485 |
| 20 % | 0,093 | 0,767 | 0,848 |
| 30 % | 0,128 | 0,963 | 0,981 |

Druga metoda (analitycznie, bez remisów, 10 warstw, n = 60): SE średniej δ = 0,0335, minimalny wykrywalny efekt przy mocy
80 % = 0,094 (dwustronnie) i 0,083 (jednostronnie), zgodnie z symulacją. Projekt wykrywa oszczędność rzędu 20 %, a 10 %
najpewniej przeoczy. Cenzura miary: 20–43 % runów nie osiąga żadnego z trzech celów, a celu @100 nie osiąga 50–73 %.

**Ile ewaluacji zostaje na mechanizm przy b ≤ 100.** Pierwsze przejście FIHC to Σ(kᵢ − 1): JAHS 39, NHB 30, FCNet 25,
NB201 24 (`v006-g0-options.md:58-59`, `v006-g0-domain-knowledge.md:357-360`). Tego przejścia pamięć nie skraca, więc
mechanizm działa na pozostałych ≈ 60–76 ewaluacjach przy b = 100 i ≈ 11–26 przy b = 50.

## 6. Pięć zarzutów recenzenta GECCO

1. **„Zysk pochodzi z wyłączenia weryfikacji, nie z wiedzy.”** Projekt ma potrzebne ramiona, ale nie ma testu. **Odpowiedź
   niepełna** (#1).
2. **„Budowa bazy kosztuje setki GPU-h, a oszczędzacie kilkadziesiąt ewaluacji.”** Koszt jest raportowany (rejestr:168) i
   rozkładany na wiele problemów (:44), ale nie ma rachunku progu opłacalności. Przy 136–313 GPU-h i treningu rzędu minut
   baza NHB odpowiada tysiącom ewaluacji. **Odpowiedź częściowa.**
3. **„Baseline'y nie są strojone, a q jest strojone.”** Limitations to opisują (:48), V0 ma θ = ∞ jako punkt tej samej
   siatki, a koszt selekcji wchodzi do kosztu metody. CLAUDE.md §3 zabrania jednak wnioskowania o przewadze strojonej metody
   nad niestrojoną. Względem V0 zarzut jest słaby, bo V0 nie ma czego stroić w tej siatce. Względem kanonicznego P3 wniosek o
   przewadze byłby niedozwolony. **Odpowiedź wystarczająca, jeśli tekst nie twierdzi przewagi nad P3.**
4. **„10 przestrzeni z 4 rodzin, wniosek o klasie problemów jest nieuprawniony.”** Test warstwowy na runach ogranicza wniosek
   do badanych przestrzeni (G1-V1). **Odpowiedź jest**, pod warunkiem że tekst nie uogólnia.
5. **„Efekt przy b ≤ 100 to artefakt miary z cenzurą i arbitralnego celu.”** Jest analiza wrażliwości PAR2 / PAR10 (rejestr:132)
   i horyzont 350 eksploracyjnie. Brakuje wrażliwości na wybór celu i na model cenzury przy Y (#10). **Odpowiedź częściowa.**

## 7. Czego nie sprawdziłem i dlaczego

- **Niezależność:** patrz nagłówek.
- **R2, R5, R6 używają funkcji syntetycznych i pomijają mixing.** Pokazują mechanizm i rząd wielkości, nie wynik na benchmarkach.
  Celowo nie uruchamiałem ich na tablicach docelowych (zakaz nowych spojrzeń, CLAUDE.md §3).
- **Nie uruchomiłem żadnego ramienia v006** (kod nie istnieje). Rzeczywista wartość q\*, jakość NKG i efekt H1: NIESPRAWDZONE.
- **Zysk leniwej dominacji poza JAHS:** NIESPRAWDZONE, bo wymaga odczytu f2 tablic docelowych.
- **Koszt NHB-II-Plus, czas treningu na RTX 4090, pokrycie seedów 777 / 888 na źródłach NB201:** NIESPRAWDZONE.
- **Pełna lektura:** nie czytałem w całości `chapters/` (tylko fragmenty `limitations`, `setup`), `p3/engine.py`, `p3/linkage.py`,
  `stepper.py`, `common.py` w tej sesji raportu, `run_pipeline.py` (tylko grep), `manifest.json` i logów. Twierdzeń o nich
  nie formułuję, poza cytowanymi wierszami.
- **COCO, Nosek, van Elteren, Romano, Bartz-Beielstein:** nie sprawdzałem treści (brak PDF-u w `notes/articles` dla COCO, Noska,
  van Elterena i Romano; rejestr je oznacza, poza Noskiem i COCO podanymi jako [SPR] w :83). Bartz-Beielstein ma wpis w
  `refs.bib`, treści nie czytałem.
- **Pytania a–d:** zależność jest oznaczona przy G1-1, G1-T3, G1-O3, G1-O9, G1-V6, G1-V8, G1-V12, G1-V19. Nieoznaczone, a
  zależne [WNIOSEK]: G1-V10 (przez weryfikację per zmienna, b), G1-V7 (wersje zepsute NKG, b), #8 (d).

**Sprawdzone cytowania (PDF, strona PDF, dosłownie):**

| # | Źródło | Cytat lub teza | Wynik |
|---|---|---|---|
| 1 | noisedpx, s. 4 | „Full VIGs are useless for PX” | zgodny |
| 2 | noisedpx, s. 3 | „the percentage of pairs marked as dependent” | zgodny |
| 3 | noisedpx, s. 4 | „the correct value of the threshold θ cannot be obtained from the DSM, without the knowledge of VIG” | zgodny |
| 4 | noisedpx, s. 4 | „if DSM(i,j) > θ then VIG(i,j) = 1” | **niedosłowny, węższy kontekst** (#23) |
| 5 | walsh, s. 6 | „For every considered real-world problem instance, all considered VIG types were full graphs” | zgodny |
| 6 | walsh, s. 1 | „use only the strongest dependencies”; „hard to decide what threshold shall we use” | zgodne |
| 7 | gawll, s. 1 | „weights indicate the strength of the interaction” | zgodny |
| 8 | Lindauer, Hutter, s. 5, 6, 9, 10 | przyp. 4 (test), BP5, BP12, BP13 | zgodne |
| 9 | Kitchenham, s. 28, 41 | kappa przy włączaniu prac; ekstrakcja przez ≥ 2 osoby | zgodne, użycie to adaptacja (#24) |
| 10 | Hauschild, PDF s. 16 | 10-fold CV | zgodny; rejestr podaje s. 15 (numeracja druku: NIESPRAWDZONE) |
| 11 | Baluja, s. 14 | „50 %” = kara na losowej części krawędzi | zgodny z G1-V7 |
| 12 | Hirose 2021, s. 9 | „also valid in our dataset on average”; „best-performed ratio differs depending on the architectures” | zgodne |
| 13 | Hirose 2026, s. 4–6 | „strictly followed”, „combined”, momentum przy SGD / RMSprop, XGBoost dla czasu | zgodne |
| 14 | Goyal, s. 2 | Linear Scaling Rule | zgodny |
| 15 | LyMPuS, s. 2 | „G contains a complete set of true dependencies” | zgodny |
| 16 | FOGA'25, s. 9 | „can not discover that two variables are independent” | zgodny |
| 17 | GECCO'22, s. 1 | „proven never to report the false linkage” | zgodny |
| 18 | Hernández-García, s. 1 | „for the architecture and data set” | zgodny |

Wpisy w `refs.bib` potwierdzone dla: noisedpx, walsh, lympus, gawll, darkgray, dsmquality, hauschild2012previous, goyal,
hirose 2021 i 2026, klein2019, pushak2022, li2021, romano2006, Hansen2016b, `lindauer2020bestpractices`, `baluja2002apriori`.
Brak wpisu van Elterena w `refs.bib` jest zgodny z oznaczeniem „wymaga PDF-u” (rejestr:131).

## 8. Porównanie z poprzednią walidacją

Wypełnione po zapisaniu sekcji 1–7, których nie zmieniałem. Przeczytałem w całości `v006-g1-review.md` i
`v006-g1-validation-fixes.md`. Ze względu na nagłówek raportu „wykryte niezależnie” znaczy tu tylko „policzone od nowa”.

### 8.1 Co pokrywa się z poprzednią walidacją

| Ten raport | Poprzednio | Różnica |
|---|---|---|
| #1 brak rozdzielenia wiedzy i weryfikacji | recenzja #16, D9 | tam „brak kontroli”, naprawione punktem q = 0 na krzywej P4; tu: kontrola bez testu nie wystarcza, efekt policzony (R2) |
| #7 pomiar cieniowy | recenzja #31, D17 | koszt jednostkowy zgodny (0,027 s); suma nigdzie nie policzona |
| #9, moc | recenzja #27, D1, D19 | zgodne co do rzędu (wykrywalne δ ≈ 0,09); strona testu nadal niezapisana |
| #11 źródła NB201 | recenzja #20, P6 | tam adaptery i energia; runy kanoniczne i fronty nadal brakują |
| #14 reguły q | recenzja #6, D6 | D6 zamknęło remisy i D = 0; wartości siatki i zaokrąglenia nie |
| #16 definicja f1 źródła | D6 (v) | patrz 8.3 |
| #21 q = 100 % | recenzja #6, D6 (iv) | naprawione w D6, opis w G1-O1 został |
| Zarzuty recenzenta 2–5 | recenzja §5 | ta sama treść, inna kolejność |

### 8.2 Co dodaje ten raport

Nie ma tego w żadnym z dwóch plików: #2 (q\* = 0), #3 (NKG-zamknięty na II-Plus), #4 (kolejność G6 a treningi), #5 (zerowy
zysk leniwej dominacji na JAHS), #6, #8 (obciążenie V0 pełnym porządkiem), #13 (II-Plus w P11), #15, #17, #18, #23.
Recenzja oceniła cytat z #23 jako zgodny, bo przytoczyła tekst źródła, a nie brzmienie z rejestru.

### 8.3 Co pominąłem lub oceniłem nietrafnie w sekcjach 1–7

- **#16:** pokrycie seedów 777 / 888 oznaczyłem jako NIESPRAWDZONE. D6 (v) sprawdziło je na próbce co 7. komórki (2 233 z
  2 233). Zostaje sama sprzeczność zapisu G1-O6 ↔ G1-V6.
- **#10:** rozbieżność δ (0,056–0,061 u mnie, 0,09 w D19 przy r = 10 %) nie wynika z zaokrąglania. Bez `ceil` dostaję δ = 0,061
  przy r = 10 % i δ = 0,149 przy r = 35 % (600 powtórzeń). D19 skraca całą miarę zagregowaną, ja tylko cele osiągnięte. Żaden
  model nie jest pomiarem, więc Y trzeba podawać jako przedział. Przy moim modelu „equivalent” nie wyklucza oszczędności ≈ 35 %.
- **#12:** reguła „na II-Plus cel z N-5” istnieje w D2 (a) (l. 172). Zgubiła się przy przejściu na opcję (d) i nie trafiła do
  rejestru. Znalezisko zostaje, ale to luka w przeniesieniu, nie brak pomysłu.
- **#18:** tabela 2 × 4 jest kompletna i dobrze napisana (D19, l. 608–613). Zarzut dotyczy tylko jej miejsca.
- **Pominąłem:** górną granicę efektu KG przy horyzoncie 100 (D19, δ ≤ ≈ 0,04–0,07), rozróżnienie (b-1) / (b-2), plan warunkowy
  i ograniczenie pilotażu do konfiguracji źródłowych (Rewizja 7). To mocne elementy projektu. Pominąłem też pary wspólne II-Plus
  mierzone w jednym kontekście optymalizatora (recenzja #19) oraz pytanie, czy wycinek NHB to te same treningi co NB201 (§6.4).

### 8.4 Poprawki, które wprowadziły nowy błąd

| # | Poprawka | Nowy błąd | Dowód |
|---|---|---|---|
| N1 | D8 (i)(a) + D13 (ii)(b), każda poprawna osobno | Razem dają G = ∅ bez weryfikacji na II-Plus, czyli odwrotność przewidywanego „NKG ≈ V0” (#3). §5 pliku napraw stwierdza „sprzeczności między propozycjami nie znalazłem” | fixes:301, :379-382, :740 |
| N2 | D19: selekcja przeniesiona z KG na NKG-zamknięty, przy remisie mniejsze q (D4) | Na KG q = 0 to nieszkodliwe V0. Na NKG-zamkniętym q = 0 to inny algorytm, a kontrola z D9 staje się kandydatem na q\* (#2). Równość „θ = ∞ = V0” (rejestr:48, :80) przestaje obowiązywać na ramieniu selekcji | fixes:229, :622, :712 (tam poprawnie tylko dla KG) |
| N3 | D19, tabela 2 × 4 | „Oszczędność daje wiedza o niezależności” jest tezą przyczynową, której H1 nie dowodzi (#1). Rewizja 10 poprawiła to samo dla „equivalent”, ale nie dla H1 | fixes:600, :610, :874 |
| N4 | D10, Rewizja 9: log oszczędności leniwej dominacji | Log liczy pominięcie f1 przy braku wpisu, ale ten sam `_compute` może wykonać kolejny kandydat tej zmiennej. Licznik może więc być dodatni przy rzeczywistym zysku 0 (JAHS, R1). Zdanie „w NKG leniwa dominacja działa od 1. wywołania” jest na JAHS fałszywe | fixes:332, :343; `elympus.py:94, 200-206` |
| N5 | Moja druga rewizja recenzji (selekcja ≈ 6,0, P4 ≈ 3,0 worker-h) | Liczby dotyczą b = 350, a po G1-V4 / V5 selekcja biegnie przy b = 100 (0,79 worker-h, R3). Recenzja §4 jest nieaktualna, a FCNet 0,17 s to maksimum, nie średnia (fixes:750) | `v006-g1-review.md:118-119`, R3 |

### 8.5 Co pozostaje niezamknięte

- **Blokujące zamrożenie:** #1, #2, #3, #4.
- **Do decyzji lub zapisu przed G6:** #5–#18, N3, N4.
- **Z poprzedniej walidacji:** wybór f2 na II-Plus i momentum (N-2, po N-4); prognoza „NKG-1/x ≈ KG” (recenzja #15, dla NHB
  niewykonalna przed G6, #4); pytanie o wspólne treningi NB201 i NHB (recenzja §6.4), które słabo dotyka G1-O11, bo q pochodzi
  z cifar100 i ImageNet16-120 [WNIOSEK]; przyczyna awarii mostu JAHS.
- **Znane [otwarte], bez zmian:** moment selekcji q\*, plan przy (b-1), pilotaż s, Y i ewentualne zaostrzenie m, PAR2 / PAR10,
  PDF-y COCO, van Elterena i Romano, odpowiedzi a–d.
- **Zamknięte poprawnie (sprawdziłem w rejestrze):** zagnieżdżenie rotacji (G1-V5), definicja miary (G1-V2), seedy (G1-V11), prefiksy
  (G1-V3), definicja D (G1-V6), treść wersji zepsutych (G1-V7, poza zaokrągleniem), rozpisanie 13 kroków (poza kolejnością, #4).

## Załącznik A. Rachunki R1–R6

Skrypty są poza repozytorium, w katalogu tymczasowym sesji, więc ich treść podaję niżej. Uruchamiane z
`implementation/experiments`. Ziarna: podane w skryptach. Łączny czas CPU: kilka minut. R3 = `m3_cost.py`, R4 = `m4_power.py`
(wariant bez zaokrąglania: `ceil` usunięty, 600 powtórzeń, r ∈ {0,05; 0,10; 0,20; 0,30; 0,35}).

```
python m1_lazy.py results/benchmark_tables/jahs_param_counts.json
python m2_fihc.py ../lib/src
python m3_cost.py results/runs/c674c91e/analysis/per_run.csv
python m4_power.py
python m5_shadow.py ../lib/src
PYTHONHASHSEED=0 python m6_order.py ../lib/src
```

### m1_lazy.py

```python
# R1: czy leniwa dominacja moze cokolwiek oszczedzic na JAHS przy _compute = wszystkie k wartosci?
import json, itertools, sys
P=json.load(open(sys.argv[1]))
ops=P['ops']; T=P['params']
E=[(0,1),(0,2),(1,2),(0,3),(1,3),(2,3)]
def valid(a):
    r={0}
    for (u,v),o in sorted(zip(E,a),key=lambda x:x[0]):
        if o!='none' and u in r: r.add(v)
    return 3 in r
def key(a): return f"|{a[0]}~0|+|{a[1]}~0|{a[2]}~1|+|{a[3]}~0|{a[4]}~1|{a[5]}~2|"
for ds in ['cifar10','colorectal_histology','fashion_mnist']:
    total=allworse=0; cand=worse=0
    for a in itertools.product(ops,repeat=6):
        if not valid(a): continue
        f=T[key(a)][ds]
        for i in range(6):
            cs=[]
            for o in ops:
                if o==a[i]: continue
                b=a[:i]+(o,)+a[i+1:]
                if valid(b): cs.append(T[key(b)][ds])
            total+=1; cand+=len(cs); w=sum(c>f for c in cs); worse+=w
            if cs and w==len(cs): allworse+=1
    print(ds,'stany (komorka poprawna, krawedz):',total,'| wszyscy poprawni kandydaci scisle gorsi na f2:',allworse,'| kandydaci scisle gorsi:',worse,'/',cand, round(worse/cand,3))
```

### m2_fihc.py

```python
# R2: koszt kolejnych wywolan FIHC-eLyMPuS na funkcji SYNTETYCZNEJ (bez danych benchmarku), domeny JAHS.
import sys, random, numpy as np
sys.path.insert(0, sys.argv[1])
from p3net.problem.genotype import Genotype
from p3net.v005.elympus import ELyMPuS, OneOverX, _fihc_elympus_gen
D=[5]*6+[8,6,3,2]; n=len(D)
class Never:
    def start_call(self,e): return False
    def end_call(self,a,b): pass
def make(seed, inter):
    r=np.random.default_rng(seed); main=[r.normal(size=k) for k in D]
    pairs=[(i,j) for i in range(n) for j in range(i+1,n)]; r.shuffle(pairs); pp=pairs[:12]
    tab={p:r.normal(scale=inter,size=(D[p[0]],D[p[1]])) for p in map(tuple,pp)}
    w=[r.uniform(0,1,size=k) if i<6 else np.zeros(k) for i,k in enumerate(D)]
    def f(x):
        a=sum(main[i][x[i]] for i in range(n))+sum(t[x[p[0]],x[p[1]]] for p,t in tab.items())
        return float(a), float(sum(w[i][x[i]] for i in range(n)))
    return f, [tuple(p) for p in pp]
def run(seed, mode, inter, b=100):
    f,pp=make(seed,inter); rng=random.Random(seed); cache={}
    els=(ELyMPuS(D,rng),ELyMPuS(D,rng))
    if mode=='oracle':
        for e in els[:1]:
            for a,c in pp: e.vig[a].add(c); e.vig[c].add(a)
    sch=OneOverX() if mode=='V0' else Never()
    costs=[]; 
    while len(cache)<b:
        x=tuple(rng.randrange(k) for k in D); before=len(cache); cache.setdefault(x,f(x))
        g=_fihc_elympus_gen(Genotype(values=x),els,sch,rng,None,lambda _:True)
        try:
            y=next(g)
            while True:
                v=tuple(y.values)
                if v not in cache: cache[v]=f(v)
                if len(cache)>=b: raise StopIteration
                y=g.send(cache[v])
        except StopIteration as s:
            if s.value is not None:
                v=tuple(s.value.values); cache.setdefault(v,f(v))
                costs.append(len(cache)-before)
    return costs
for inter in (0.0,0.5,2.0):
  for mode in ('V0','closed_empty','oracle'):
    R=[run(s,mode,inter) for s in range(200)]
    print(f'interakcja={inter} {mode:13s} medianaFIHC ukonczonych przy b=100: {np.median([len(c) for c in R]):.0f} | koszt 1. wyw.: {np.median([c[0] for c in R if c]):.0f} | mediana kosztu wyw. >=2: {np.median([x for c in R for x in c[1:]] or [np.nan]):.0f}')
```

### m3_cost.py

```python
import pandas as pd, numpy as np, sys
d=pd.read_csv(sys.argv[1]); e=d[d.method=='v005_p3_elympus']
e=e.assign(fam=e.space.str.replace('_v005','').map(lambda s:'JAHS' if s.startswith('jahs') else 'FCNet' if s.startswith('fcnet') else 'NHB' if 'hpo' in s else 'NB201'))
g=e.groupby(['fam','budget']).agg(n=('wall_seconds','size'),sum_h=('wall_seconds',lambda x:x.sum()/3600),mean=('wall_seconds','mean'),med=('wall_seconds','median'),load=('surrogate_load_seconds','mean'))
print(g.round(3).to_string())
m=g['mean'].unstack(0)
for b in (100,350):
    print('b',b,'selekcja 4800 runow [h]: JAHS',round(1440*g.loc[('JAHS',b),'mean']/3600,2),'FCNet',round(2880*g.loc[('FCNet',b),'mean']/3600,3),'NB201',round(480*g.loc[('NB201',b),'mean']/3600,3))
print('bez ladowania JAHS b=100 [s/run]', round(g.loc[('JAHS',100),'mean']-g.loc[('JAHS',100),'load'],2))
```

### m4_power.py

```python
# R4: miara G1-V2 na rekordach v005 (P3-eLyMPuS jako przyblizenie V0), moc van Elterena. seed=20261122
import json, sys, numpy as np, pandas as pd
from pathlib import Path
sys.path[:0]=['.','../lib/src']
from analysis_v005 import spec
from analysis_v005.metrics import IGDPlus, hv_jahs
from analysis_v005.fronts import load_oracle, load_jahs_bounds
R=Path('results/runs/c674c91e/raw'); B=load_jahs_bounds()
def scorer(sp):
    g,m,_,task=spec.SPACES[sp]
    if m=='hv':
        b=B[sp]
        return lambda p: -hv_jahs(p,b,spec.HV_REF)
    I=IGDPlus(load_oracle(sp.replace('_v005','')+'_v005') if False else load_oracle(sp)); return lambda p: I(p)
def curve(me,sp,s,sc):
    h=json.load(open(R/f'{me}__{sp}__budget350__seed{s}.json'))['history']
    pts=[tuple(x['objectives']) for x in h[:100]]
    return np.array([sc(pts[:t]) for t in range(1,len(pts)+1)])
out={}; rows=[]
for sp in spec.SPACES:
    sc=scorer(sp); C=[curve('v005_p3_canonical',sp,s,sc) for s in spec.SEEDS]
    tg=[np.median([c[b-1] for c in C]) for b in (50,75,100)]
    E=[curve('v005_p3_elympus',sp,s,sc) for s in spec.SEEDS]
    T=np.array([[ (int(np.argmax(c<=t))+1 if (c<=t).any() else 101) for t in tg] for c in E])
    out[sp]=T; m=T.mean(1)
    rows.append(dict(space=sp.replace('_v005',''),med=np.median(m),iqr=np.subtract(*np.quantile(m,[.75,.25])),cenz_cel50=(T[:,0]==101).mean(),cenz_cel75=(T[:,1]==101).mean(),cenz_cel100=(T[:,2]==101).mean(),wszystkie3=(T==101).all(1).mean(),unikalne=len(set(m.round(6)))))
print(pd.DataFrame(rows).round(3).to_string(index=False))
from scipy.stats import rankdata, norm
def ve(A,Bb):
    num=var=0
    for a,b in zip(A,Bb):
        x=np.r_[a,b]; N=len(x); r=rankdata(x); _,t=np.unique(x,return_counts=True)
        na,nb=len(a),len(b); num+=(r[:na].sum()-na*(N+1)/2)/(N+1)
        var+=na*nb*((N+1)-(t**3-t).sum()/(N*(N-1)))/12/(N+1)**2
    return num/np.sqrt(var)
rng=np.random.default_rng(20261122); K=list(out); n=60
for rr in (0,.05,.10,.20,.30):
    z=[];d=[]
    for _ in range(1500):
        A=[];Bb=[]
        for k in K:
            T=out[k]; a=T[rng.integers(0,30,n)]; b=T[rng.integers(0,30,n)].astype(float)
            b=np.where(b<101,np.ceil(b*(1-rr)),b); A.append(a.mean(1)); Bb.append(b.mean(1))
        z.append(ve(Bb,A)); d.append(np.mean([np.sign(x[:,None]-y[None,:]).mean() for x,y in zip(A,Bb)]))
    z=np.array(z); print(f'r={rr:.2f} srednie delta={np.mean(d):.3f} moc: dwustronny a=.05 {np.mean(np.abs(z)>1.96):.3f} | jednostronny a=.05 {np.mean(z<-1.645):.3f}')
for K_,n_ in ((9,60),(10,60)):
    se=np.sqrt((2*n_+1)/(3*n_*n_*K_)); print(f'analitycznie bez remisow K={K_} n={n_}: SE(sr. delta)={se:.4f}, MDE 80% dwustronny={(1.96+.8416)*se:.3f}, jednostronny={(1.645+.8416)*se:.3f}')
```

### m5_shadow.py

```python
# R5: liczba zapytan pomiaru cieniowego (G1-V17) przy b=350, funkcja syntetyczna, domeny JAHS, bez mixing.
import sys, random, numpy as np, importlib.util
sys.path.insert(0, sys.argv[1]); sys.argv=['x',sys.argv[1]]
src=open(sys.argv[0]).read() if False else None
from p3net.problem.genotype import Genotype
from p3net.v005.elympus import ELyMPuS, OneOverX, _fihc_elympus_gen
D=[5]*6+[8,6,3,2]; n=len(D)
class Never:
    def start_call(self,e): return False
    def end_call(self,a,b): pass
class Sh(ELyMPuS):
    q=None
    def _pc_gen(self,x,var,value,verify):
        xv=tuple(x.values)
        if not verify and self._find(xv,var) is not None:
            Sh.q.add(xv); Sh.q.add(xv[:var]+(value,)+xv[var+1:])
        return (yield from super()._pc_gen(x,var,value,verify))
def run(seed,mode,edges,b=350):
    r=np.random.default_rng(seed); M=[r.normal(size=k) for k in D]; W=[r.uniform(size=k) if i<6 else np.zeros(k) for i,k in enumerate(D)]
    f=lambda x:(float(sum(M[i][x[i]] for i in range(n))),float(sum(W[i][x[i]] for i in range(n))))
    rng=random.Random(seed); c={}; Sh.q=set(); els=(Sh(D,rng),Sh(D,rng))
    P=[(i,j) for i in range(n) for j in range(i+1,n)]; rng.shuffle(P)
    for a,d in P[:edges]: els[0].vig[a].add(d); els[0].vig[d].add(a)
    sch=OneOverX() if mode=='V0' else Never()
    calls=0
    while len(c)<b:
        x=tuple(rng.randrange(k) for k in D); c.setdefault(x,f(x))
        g=_fihc_elympus_gen(Genotype(values=x),els,sch,rng,None,lambda _:True); calls+=1
        try:
            y=next(g)
            while len(c)<b or tuple(y.values) in c:
                v=tuple(y.values)
                if v not in c: c[v]=f(v)
                y=g.send(c[v])
        except StopIteration as st:
            v=tuple(st.value.values); c.setdefault(v,f(v))
        if calls>5000: break
    return len(Sh.q-set(c))
for mode,e in (('V0',0),('closed',0),('closed',5),('closed',12),('closed',23)):
    x=[run(s,mode,e) for s in range(60)]; print(mode,'krawedzi f1 =',e,': zapytan cieniowych poza budzetem, mediana',int(np.median(x)),'IQR',int(np.subtract(*np.percentile(x,[75,25]))),'n=60')
```

### m6_order.py

```python
# R6: V0 z porzadkiem wzgledem wartosci 0 (v005) vs pelny porzadek (G1-V12). Funkcja syntetyczna z zamrozonym szumem, domeny JAHS, bez mixing.
import sys, random, numpy as np
sys.path.insert(0, sys.argv[1])
from p3net.problem.genotype import Genotype
from p3net.v005.elympus import ELyMPuS, OneOverX, _fihc_elympus_gen, _sign
D=[5]*6+[8,6,3,2]; n=len(D)
class Full(ELyMPuS):
    @staticmethod
    def _ordering(f): return tuple(_sign(f[i]-f[j]) for i in range(len(f)) for j in range(i))
def run(seed,cls,noise,b=100):
    r=np.random.default_rng(seed); M=[r.normal(size=k) for k in D]; W=[r.uniform(size=k) if i<6 else np.zeros(k) for i,k in enumerate(D)]
    def f(x):
        e=np.random.default_rng(abs(hash((seed,)+x))%2**32).normal(scale=noise) if noise else 0.
        return float(sum(M[i][x[i]] for i in range(n))+e), float(sum(W[i][x[i]] for i in range(n)))
    rng=random.Random(seed); c={}; els=(cls(D,rng),cls(D,rng)); sch=OneOverX(); done=0
    while len(c)<b:
        x=tuple(rng.randrange(k) for k in D); c.setdefault(x,f(x))
        g=_fihc_elympus_gen(Genotype(values=x),els,sch,rng,None,lambda _:True)
        try:
            y=next(g)
            while len(c)<b:
                v=tuple(y.values); c.setdefault(v,f(v)); y=g.send(c[v])
        except StopIteration: done+=1
    return done, sum(len(v) for v in els[0].vig.values())//2
for noise in (0.0,0.05,0.2,0.5):
    a=np.array([run(s,ELyMPuS,noise) for s in range(150)]); b=np.array([run(s,Full,noise) for s in range(150)])
    print(f'szum sd={noise}: krawedzie f1 odkryte przy b=100: wzgl. 0 mediana {np.median(a[:,1]):.0f} sr {a[:,1].mean():.2f} | pelny {np.median(b[:,1]):.0f} sr {b[:,1].mean():.2f}; ukonczone FIHC sr: {a[:,0].mean():.2f} vs {b[:,0].mean():.2f}')
```
