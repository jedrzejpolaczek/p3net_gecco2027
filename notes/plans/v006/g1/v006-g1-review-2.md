# v006 G1: niezależna walidacja nr 2 (2026-11-22)

Sekcje 1–7 zapisano **przed** otwarciem `v006-g1-review.md` i `v006-g1-validation-fixes.md`.

Skróty dowodów: `rej:N` = `notes/plans/v006-g1-decisions.md`, linia N; `plan:N` = `notes/plans/v006-plan.md`;
`elympus.py:N` = `implementation/lib/src/p3net/v005/elympus.py`; `c674c91e` = `implementation/experiments/results/runs/c674c91e/`.
Oznaczenia: [SPR], NIESPRAWDZONE, [WNIOSEK], [SZACUNEK], [RACHUNEK], „źródło wtórne”.

**Zasada własnych obliczeń.** Nie patrzyłem w nowy sposób na wartości instancji docelowych (G1-T6). Mechanizm badałem na
funkcjach **syntetycznych** z zamrożonym kodem v005 importowanym tylko do odczytu. Z rekordów `c674c91e` brałem czasy oraz
liczby już ujawnione w P11 (Q7). Skrypty i komendy: Załącznik A. Wyniki syntetyczne pokazują, co mechanizm **potrafi**
zrobić; nie są prognozą efektu na benchmarkach.

## 1. Podsumowanie

**Gotowość do zamrożenia: niegotowe.** Pięć znalezisk krytycznych da się naprawić głównie decyzjami i tanimi obliczeniami
(rząd 1–2 worker-h plus zmiana kolejności etapów), ale bez nich wynik H1 nie odpowiada na pytanie badawcze albo procedury
nie da się wykonać. Rejestr jest poza tym staranny: rotacja źródło → cel jest szczelna w 10/10 przestrzeni na poziomie
bazy i q, a liczby kosztu głównych ramion, Q7 i wzory 417 / 713 odtworzyły się niezależnie.

Trzy największe ryzyka:
1. **H1 nie mierzy wiedzy.** NKG-zamknięty vs V0 zmienia jednocześnie wiedzę i wyłącza weryfikację. Na funkcjach
   syntetycznych graf **losowy** „wygrywa” z V0 prawie tak samo jak graf prawdziwy (δ = +0,161 vs +0,192), a graf **pusty**
   wygrywa najmocniej (+0,518).
2. **Reguła q\* może wybrać q = 0 %,** czyli brak wiedzy, a remis dodatkowo ciągnie ku mniejszemu q. Przy idealnym rankingu
   par wybrała q = 0 w 21/24 syntetycznych krajobrazów. Wtedy KG, wersje zepsute i oracle tracą treść.
3. **Specyfikacja nie domyka się na trzech przestrzeniach:** brak celów miary G1-V2 dla źródeł NB201 i dla NHB-II-Plus,
   sprzeczna definicja NKG na II-Plus, a baza NHB powstaje po G6, choć ma być zahashowana i zakodowana przed G6.

## 2. Tabela znalezisk

Waga: **K** krytyczne, **W** ważne, **D** drobne. Typ: F = fakt, O = ocena, P = pytanie.

| # | Wym. | Waga | Typ | Opis | Dowód | Najmocniejszy kontrargument | Skutek (ID) | Rekomendacja i koszt |
|---|---|---|---|---|---|---|---|---|
| R1 | B, D | K | F (kod, syntetyk) + O | **H1 nie izoluje wiedzy.** Jedyna hipoteza potwierdzająca porównuje NKG-zamknięty z V0, a to ramię różni się od V0 także brakiem weryfikacji i aktywną leniwą dominacją. Dodatni wynik H1 nie odróżnia „wiedza pomaga” od „weryfikacja szkodzi przy małym b”. | `rej:149`, `rej:138-140`. Syntetyk [RACHUNEK], 36 krajobrazów × 30 seedów, b = 100, miara jak G1-V2, δ dodatnie = mniej ewaluacji, średnia po krajobrazach [95 % bootstrap po krajobrazach]: prawdziwy G vs V0 **+0,192** [0,158; 0,226], surowo 9,5 ewaluacji; losowy G vs V0 **+0,161** [0,132; 0,188], 8,3; pusty G vs V0 **+0,518** [0,468; 0,565], 27,9; prawdziwy vs losowy tylko **+0,038** [0,010; 0,068], 1,2 ewaluacji, 23/36 krajobrazów | Kontrole są już w projekcie: wersja losowa (G1-V7) i punkt q = 0 (G1-V9). Odpowiedź: są opisowe; werdykt H1 od nich nie zależy. Funkcje syntetyczne mogą też przesadzać | G1-V19, V1, V7, V9 | Hipoteza główna: NKG(q\*) vs **kontrola o tej samej polityce weryfikacji** (graf losowy tej samej gęstości, osobno q = 0). V0 jako kontrast wtórny. Koszt obliczeń ≈ 0 (ramiona istnieją), do decyzji autora |
| R2 | B, C | K | F (kod, dowód) + O | **q\* może wynosić 0 %.** G1-V4 wyklucza z wyboru tylko q = 100 %, a remis rozstrzyga na mniejsze q. Przy G = ∅ każda zmienna zawsze trafia w swój **pierwszy** wpis, więc FIHC staje się wspinaczką po stałym, separowalnym modelu. Cykl jest wtedy niemożliwy (każdy ruch ściśle poprawia sumę stałych rang w co najmniej jednym celu i nie pogarsza w drugim), więc CheckCircuits nie odpali i żadna krawędź nie powstanie. Zdanie G1-13 „zależności specyficzne odkrywa sam” jest przy q = 0 fałszywe. | `rej:134`, `elympus.py:70-75, 92-93, 211-213`. Syntetyk: krawędzie VIG = 0 w 1 080/1 080 runów q = 0; mediana 16 wywołań FIHC vs 0 dla V0. **Próba obalenia:** idealny ranking siły par, także krajobrazy czysto epistatyczne, q ∈ {0, 10, 25, 50, 75, 90}: q\* = 0 w **21/24** (50 % w 2, 75 % w 1) | Na prawdziwych przestrzeniach f1 może karać stały model mocniej niż na syntetyku. Możliwe, ale reguła i tak musi określać, co wtedy | G1-V4, O1, O9, V7, V8, O10, G1-13 | Wykluczyć q = 0 z wyboru q\* (zostaje punktem krzywej) **albo** zapisać interpretację „q\* = 0 ⇒ brak dowodu na użyteczność transferu”. Przed G6 sprawdzić na źródłach (selekcja ≈ 0,8 worker-h) |
| R3 | A, C | K | F | **Miara G1-V2 nie ma celów na trzech instancjach.** Cele to mediany kanonicznego P3 z rekordów v005, a rekordy obejmują 9 przestrzeni. Brak ich dla NB201 cifar100 i ImageNet16-120 (źródła selekcji), więc selekcji q dla NB201 nie da się policzyć, a z niej biorą q NHB i II-Plus. Brak też dla II-Plus: baseline'y powstają w N-5 **po** G6, poza zamkniętą listą P11. | `rej:132, 134, 135, 181-183`, `plan:115`; `c674c91e/analysis/per_run.csv`: 9 wartości `space`, tylko `nas_bench_201_v005` z rodziny NB201 | Cele można dopisać małym runem kanonicznego P3. Tak, ale to nowa decyzja: seedy, kod, moment, ujawnienie | G1-V2, V4, V5, O11, O13, T6 | Zdefiniować: kanoniczne P3 na źródłach NB201 na seedach dev (koszt ≈ 60 runów, sekundy–minuty CPU). Dla II-Plus: runy celów przed G7 na osobnych seedach albo inna definicja celu, dopisana do T6 |
| R4 | A | K | F | **Sprzeczna definicja NKG na II-Plus.** G1-V13 daje NKG stan „nieznana” dla wszystkich par i przewiduje „NKG ≈ V0”. Ale NKG-zamknięty traktuje pary nieznane jako **niezależne, bez weryfikacji**. Na II-Plus jest to więc dokładnie przypadek q = 0, najdalszy od V0. Przewidywanie jest prawdziwe tylko dla NKG-1/x. II-Plus jest jedną z 10 warstw H1. | `rej:80, 100, 143, 183` | Można czytać „nieznana” jako „ramię NKG-zamknięty nie ma tu zastosowania”. Rejestr tego nie mówi, a H1 liczy 10 warstw | G1-V13, T3, V19, O13 | Decyzja: wyłączyć II-Plus z H1, albo zmienić definicję, albo zmienić przewidywanie. Koszt: decyzja |
| R5 | C | K | F | **Kolejność G6 jest niewykonalna dla NHB i II-Plus.** Treningi bazy są po G6, a krok 5 (kappa na całej tabeli) jest przed G6, krok 11 hashuje w G6 „bazę”. Pilotaż skryptów na tych ramionach też wymaga bazy. | `rej:97, 159, 161, 167`, `plan:35` | Hash może objąć procedurę zamiast wartości. Tak, ale krok 11 mówi „baza”, a kappa i tak wymaga wartości | G1-O4, V16, kroki 3, 5, 11; Z-4 | Dwustopniowe zamrożenie: G6a (procedura, kod), treningi, kappa, G6b (hash bazy) przed G7. Albo treningi przed G6. Koszt: zmiana planu, bez dodatkowych obliczeń |
| R6 | A, B | W | F | Rejestr **nie wystarcza** do interpretacji wyników: tabela 2 × 4 (H1 × werdykt KG) i interpretacje werdyktów są tylko odesłaniem do pliku napraw. | `rej:149` | Plik istnieje i ma wejść do prerejestracji | G1-V19 | Przenieść tabelę do rejestru. Minuty |
| R7 | B | W | F | H1 nie ma zadeklarowanej **strony testu** („przewaga, α = 0,05”). v005 używał testów dwustronnych. MDE przy mocy 80 %: 0,083 (jednostronny) vs 0,094 (dwustronny). | `rej:149`; grep „jednostronn / dwustronn / one-sided / two-sided” w rejestrze i planie: 0 trafień; `implementation/experiments/analysis_v005/tests.py:42` | Słowo „przewaga” sugeruje jednostronny | G1-V1, V19 | Zapisać stronę. Minuty |
| R8 | B | W | F (syntetyk) | **V0 nie jest eLyMPuS z v005.** Pełny porządek (G1-V12) podnosi czułość weryfikacji i koszt RLL, a NKG-zamknięty prawie tego kosztu nie płaci. Zmiana działa więc na korzyść H1. Opis V0 wymienia tylko leniwą dominację. | `rej:140, 142`, `elympus.py:85-87, 95`. Syntetyk: V0 z porządkiem v005 vs z pełnym porządkiem δ = **+0,055**, 2,5 ewaluacji, 35/36 krajobrazów | Pełny porządek jest poprawniejszy i zależy od pytania d) | G1-V10, V12, T3 | Opisać V0 pełną listą zmian. Rozważyć V0-v005-order jako kontrolę na źródłach (≈ 0,1 worker-h) |
| R9 | A, C | W | F | **Leniwa dominacja jest niedookreślona przy weryfikacji per zmienna i cel.** G1-V10 mówi o „wywołaniu weryfikowanym”, a NKG-1/x na JAHS ma f2 znane (bez weryfikacji) i f1 weryfikowane w tym samym wywołaniu. Własność W nie rozstrzyga, czy f1 wolno wtedy pominąć. | `rej:107, 140, 177`; F-6 w `v006-g0-options.md:69-72` | Można przyjąć: f2 z pamięci ⇒ pomijaj. Wtedy jednak W „historia jak bez leniwej dominacji” nie zachodzi | G1-T1, V10 | Algorytm per (zmienna, cel) + test. Minuty |
| R10 | B | W | F (kod) | **KG nie ma kontroli losowej,** a samo zasianie zmienia harmonogram: niepusty VIG wyłącza regułę „weryfikuj, gdy VIG pusty”. Różnica KG − V0 miesza treść grafu z efektem flagi. | `elympus.py:160, 175-176`; `rej:80` (zepsute tylko dla NKG) | Przy b ≤ 100 wywołań jest mało; KG i tak ma być równoważny | G1-T3, V9, V19 | Dodać KG-losowy (≈ 0,74 worker-h) albo zawęzić wniosek |
| R11 | C | W | F + [SZACUNEK] | **Pomiar cieniowy nie jest w koszcie.** Na JAHS może przewyższyć główny run kilka razy. | `rej:147`, `plan:46`; sekcja 5 | Rejestr przewiduje pilotaż i ewentualne wyłączenie JAHS | G1-V17, plan G7 | Doliczyć; cache zapytań, limit albo próbka runów; pilotaż kosztu |
| R12 | B | W | F | **Lista P11 jest niepełna.** L5 (liczone na NHB) jest wprost źródłem G1-13 i przechodzi przez G1-O11 do G1-O13; P11 wymienia tylko G1-7 i G1-O11. G1-O9 używa reguły odczytu „D ≤ N” zaprojektowanej przy pomiarach na tablicach docelowych (wpływ słabszy). | `rej:47, 83, 107, 109, 121`; `v006-g0-domain-knowledge.md:432, 507-523` | Wpływ jest jakościowy, wartości nie przechodzą do bazy | G1-T6 | Dopisać G1-13, G1-O13, G1-O9. Minuty |
| R13 | B | W | F (symulacja) + O | **Moc jest dobra tylko dla efektu wspólnego.** 10 warstw × 60 vs 60: δ = 0,10 we wszystkich daje moc 0,91 (jednostronnie). Efekt 0,147 tylko w 3 warstwach (np. JAHS) daje 0,37. Warstwy nie są niezależnymi problemami: JAHS × 3, FCNet × 4, NHB i II-Plus dzielą dane; 7/10 wagi to dwie rodziny. | Sekcja 5a, `power.py` | Wniosek deklarowany jest o badanych przestrzeniach | G1-V1, V19 | Zapisać wniosek per rodzina (opisowo) i analizę „bez jednej rodziny” |
| R14 | B | W | F (symulacja) | **Margines m = 0,33 prawie nie może dać innego werdyktu niż „equivalent”** przy małych efektach: P(equivalent) = 1,00 dla prawdziwego δ ≤ 0,12. Przy m = 0,147: 1,00 / 0,85 / 0,49 / 0,18 dla δ = 0 / 0,05 / 0,09 / 0,12. | Sekcja 5a | Rejestr już nazywa 0,147 marginesem głównym i planuje wyznaczyć Y | G1-V19 | m = 0,33 tylko w suplemencie; zamknąć Y przed G6 |
| R15 | A | W | F | **Kolizja terminu „cel”:** „q per cel” w G1-V6 (iv) nie mówi, czy chodzi o f1 / f2, czy o instancję; G1-V4 używa „cel rotacji”. Nie wiadomo, czy jest jedno q\*, czy osobne dla f1 i f2. | `rej:134, 136` | Z kontekstu raczej jedno q stosowane per cel f | G1-V4, V6, O1 | Zapisać wprost. Minuty |
| R16 | A | W | F | **Brakujące stałe:** wartości siatki q („7–8 punktów”), które 30 z seedów 1–60, seedy pilotaży, seedy i ramiona krzywych P4 (koszt 0,4–1,6 worker-h zależnie od wyboru), seed bootstrapu TOST. | `rej:94, 95, 149, 166`, `plan:46`; `analysis_v005/spec.py:46` (v005 miał seed) | To drobiazgi do G2. Ale właśnie takie stałe były przyczyną F4 / F5 | Z-5, G1-O1, O2, V19 | Dopisać. Minuty |
| R17 | A, C | W | F | **Wersje zepsute mają nieokreślone brzegi:** zaokrąglenie 10 % / 50 %, brak dość niezależności do zamiany przy gęstym G, zachowanie przy G = ∅ (wszystkie wersje = q = 0). | `rej:137` | Rzadkie przy małym q | G1-V7 | Reguła: `round`, limit `min(|E|, |nie-E|)`, przypadek pusty |
| R18 | B | W | F | **Dwa cytowania mówią mniej, niż im przypisano.** (a) G1-7 podaje w cudzysłowie „if DSM(i,j) > θ then VIG(i,j) = 1”; oryginał brzmi inaczej i **definiuje idealną DSM**, która „may be unattainable”. (b) G1-O7: „averaging over all available models” dotyczy statystyki Q_d (odsetek zależności w danej odległości), nie uśredniania siły pary między źródłami. | `przewozniczek2026noisedpx` s. 4: „A perfect DSM is a matrix that allows recovering VIG G with the following rule: for some threshold θ if D(g,h)>θ then G(g,h)= 1”; Hauschild i in. 2012, PDF s. 14 | Idea progu i agregacji jest podobna | G1-7, O7 | Poprawić cytat; (b) opisać jako naszą analogię |
| R19 | C | W | F | **Z-7 literalnie nie zachodzi, a manifest nie chroni bajtów kodu.** HEAD różni się od `c674c91e` w 2 plikach v005 (tylko docstring i komentarz). Manifest hashuje YAML metod i przestrzeni; kod chroni tylko commit. N-5 nie może też biec na „kodzie `c674c91e`”, bo adapter wymaga nowego commitu. | `git diff c674c91e -- implementation/lib/src/p3net/v005`; `run_pipeline.py:287-326`; `CLAUDE.md:96-97`, `plan:29, 115, 118` | Zachowanie jest identyczne | Z-7, N-5, Q-3 | Test: AST modułów v005 = AST z `c674c91e`; poprawić zdanie o hashach |
| R20 | B | P | P | Czy energia NB201 między zbiorami to realny transfer? Sieci różnią się głównie wejściem i głowicą, więc baza f2 może być prawie kopią struktury celu. | `rej:99, 181`. NIESPRAWDZONE: porównanie z celem byłoby nowym spojrzeniem na instancję docelową | To nie wyciek wartości | G1-O6, T2 | Zmierzyć zgodność tylko między dwoma źródłami; zdanie w Limitations |
| R21 | A | D | F | Nieaktualne bez przekreślenia: T3 „18–45 h”, T4 „1 200 runów”, O2 „4,5 h CPU”; pomiary „w G3”, choć kod powstaje w G4; O6 „f1 = średnia z seedów” vs V6 „D na seedzie 777”. | `rej:80, 81, 95, 98, 99, 61, 136, 159` | Część ma strzałki do nowszych wpisów | porządek | Przekreślić / dopisać odesłania |
| R22 | B | D | F | Bartz-Beielstein 2020 ma w rejestrze [SPR] i wpis w `refs.bib`, ale w `notes/articles` nie ma PDF-u i pozycja nie jest oznaczona „wymaga PDF-u”. | `rej:132`; wyszukanie plików po nazwie: 0 | Mogło być czytane online | G1-V2 | Dodać PDF lub oznaczyć |
| R23 | B | D | O | Polityka awarii jest w `CLAUDE.md` §3, ale nie w planie G6 / G7 jako procedura dla v006 (co z foldem selekcji, bazą, pomiarem cieniowym). | `CLAUDE.md:75-78`, `plan:45-46` | Zasada ogólna obowiązuje | G6 | Skopiować do prerejestracji z przypadkami |

**Sprawdzone bez znalezisk:** Q7 (33/36, 3/36, 0/18, |δ| ≤ 0,209) [SPR, przeliczone]; 417 i 713 punktów [RACHUNEK]; 28 + 38 = 66 par
II-Plus [RACHUNEK]; 20 konfiguracji selekcji; 701,6 h = 798,5 h minus Vizier 96,9 h [SPR]; seedy 777 i 888 na źródłach NB201 w
120/120 wylosowanych komórek (tylko klucze) [SPR]. Mechanizmy są wykonalne bez zmiany v005: `_fihc` da się nadpisać w podklasie,
`_compute` i `_ordering` też, a pomiar cieniowy może działać poza `Budget` i `EvalCache` [WNIOSEK z `elympus.py:250-269`, `stepper.py:84-97`].

## 3. Lista sprzeczności

| # | Miejsce A | Miejsce B | Sprzeczność |
|---|---|---|---|
| S1 | `rej:143, 183`: NKG ≈ V0 na II-Plus | `rej:80, 100`: NKG-zamknięty, nieznane = niezależne | Na II-Plus NKG-zamknięty to brak weryfikacji (R4) |
| S2 | `rej:161, 167`: kappa i hash bazy przed / w G6 | `rej:97, 159`, `plan:35`: treningi NHB po G6 | R5 |
| S3 | `rej:132`: cele z rekordów kanonicznego P3 v005 | `rej:135, 181-183`: selekcja na NB201 i test na II-Plus | Takich rekordów nie ma (R3) |
| S4 | `rej:47`: zależności specyficzne odkrywane w runie | `rej:138` + `elympus.py:211-213`: przy G = ∅ tylko CheckCircuits, który wtedy nie odpala | R2 |
| S5 | `rej:140`: V0 = eLyMPuS + leniwa dominacja | `rej:63, 142`: V0 ma też poprawkę komórek i pełny porządek | R8 |
| S6 | `rej:83`: P11 wymienia L5 → G1-O11 | `rej:47, 121`: L5 także w G1-13, przez O11 w O13 | R12 |
| S7 | `rej:99`: f1 NB201 = średnia z seedów | `rej:136, 181`: D na seedzie 777 | Nowszy wpis bez odesłania w O6 |
| S8 | `rej:61, 98, 99`: pomiary „w G3” | `rej:159`, `plan:42-43`: G3 = testy, kod w G4 | Nieaktualna etykieta etapu |
| S9 | `rej:80`: 9 ramion ≈ 18–45 h | `plan:46`: ≈ 8 worker-h | Stara liczba bez przekreślenia |
| S10 | `rej:81`: 1 200 runów na ramię | `rej:133, 141`, `plan:46`: 10 × 60 = 600 | jw. |
| S11 | `plan:29`, `CLAUDE.md:96-97`: v005 nietknięty, bajty hashowane | `git diff`, `run_pipeline.py:312-326` | R19 |
| S12 | `plan:115`: N-5 na „kodzie `c674c91e` bez zmian” | `plan:118`: adapter w nowym commicie | Plan sam to zastrzega, ale pierwsze zdanie jest nieścisłe |

## 4. Macierz wycieku

Legenda: ✓ brak wpływu instancji docelowej; ◐ wpływ ujawniony lub dopuszczony; ✗ luka. Baza i q z `rej:177-184`, n z `rej:145`,
oracle z `rej:108`, analiza z `rej:83`.

| Przestrzeń docelowa | Baza | q | Kalibracja n | Oracle | Projekt analizy |
|---|---|---|---|---|---|
| JAHS C10 | ✓ CRC + FMN | ✓ S ∈ {CRC, FMN} | ✓ NB201 c100 / IN16 | ◐ cel, wyłączony z W | ◐ rekordy v005, P11 |
| JAHS CRC | ✓ C10 + FMN | ✓ S ∈ {C10, FMN} | ✓ jw. | ◐ | ◐ P11 |
| JAHS FMN | ✓ C10 + CRC | ✓ S ∈ {C10, CRC} | ✓ jw. | ◐ | ◐ P11 |
| FCNet protein | ✓ 3 pozostałe | ✓ 3 foldy | ✓ jw. | ◐ | ◐ P11 + L1 |
| FCNet slice | ✓ jw. | ✓ | ✓ | ◐ | ◐ P11 + L1 |
| FCNet naval | ✓ jw. | ✓ | ✓ | ◐ | ◐ P11 + L1 |
| FCNet parkinsons | ✓ jw. | ✓ | ✓ | ◐ | ◐ P11 + L1 |
| NB201 cifar10-valid | ✓ c100 + IN16; f2 patrz R20 | ✗ procedura bez celów (R3); bez wycieku | ✓ źródła celu, nie cel | ◐ | ◐ P11 + L3 |
| NHB | ✓ własny wycinek CIFAR-100 | ◐ z NB201; wybór transferu oparty na L5 (ujawnione) | ✓ | ◐ | ◐ P11 + L2, L5, L6 |
| NHB-II-Plus | ✓ wycinek; tablica i surogat wykluczone | ◐ jak NHB; **O13 brak w P11** (R12) | ✓ | ◐ | ✗ cele nie istnieją przed runami (R3) |

Reguła rotacji jest szczelna [SPR w tabeli rejestru]. Wyjątek dla rekordów v005 uważam za uzasadniony [OCENA]: stałe na
rozłącznych seedach, z zamkniętą listą. Warunek: uzupełnienie listy (R12) i rozstrzygnięcie II-Plus (R3).

## 5. Przeliczony koszt

Dane: `c674c91e/analysis/per_run.csv`, kolumna `wall_seconds`, ramię `v005_p3_elympus`. Średni czas runu przy b = 100 / 350:
JAHS 1,835 / 13,846 s; NB201 0,399 / 2,456 s; NHB 0,005 / 0,370 s; FCNet 0,004 / 0,025 s.

| Pozycja | worker-h | Status |
|---|---|---|
| 9 ramion × 9 przestrzeni × 60 seedów, b = 350 | **6,67** | [RACHUNEK] zgodne z planem |
| Selekcja q\*: 4 800 runów, b = 100 | **0,79** (JAHS 0,73) | [RACHUNEK] zgodne |
| Krzywe P4, b = 100 | **0,40–1,58** | zależy od nieokreślonych ramion i seedów (R16) |
| Pomiar cieniowy, JAHS, 5 ramion rodziny NKG-zamknięty (900 runów) | **+12,7 do +77,7** | [SZACUNEK]: 1 288–7 858 dodatkowych różnych genotypów na run (syntetyk b = 350, mediana, graf prawdziwy / pusty) × 0,0396 s |
| **Tor G bez awarii i bez II-Plus** | **≈ 20,6–86,7** | zegar przy 6 workerach ≈ 3,4–14,5 h; dłużej, jeśli ogranicza most JAHS |
| Awaria mostu | do ≈ +29 | wg `plan:46`; nie przeliczałem |
| Q-3 (gate, 1 080 runów) | ≈ 1,9 | [SZACUNEK] z czasu `v005_p3net_gate` |
| N-5 (II-Plus, wszystkie ramiona) | ≈ 72 | [SZACUNEK] przez analogię do NHB (3 060 runów); koszt zapytań MLP NIESPRAWDZONY |
| **Razem CPU bez awarii** | **≈ 95–161** | **13–23 %** głównego runu v005 (701,6 h) |

**GPU (G1-15):** 417 · n · s treningów. Dla n = 8, s = 2: 6 672 treningi. Przy czasie 73–169 s na trening (wyprowadzone z
`rej:120`: 4 900 treningów ≈ 100–230 GPU-h; czas na RTX 4090 NIESPRAWDZONY) daje to **136–313 GPU-h, czyli 5,7–13 dni** na
jednej karcie, ≈ $120–280. Dla n = 16: 272–626 GPU-h, 11–26 dni, ≈ $245–560.

**Założenia o największym wpływie:** n z kalibracji (koszt GPU liniowy), liczba zapytań cieniowych, koszt zapytania II-Plus.
**Ryzyko przekroczenia:** duże dla GPU i pomiaru cieniowego, małe dla samych ramion.

### 5a. Moc [RACHUNEK; symulacja, seed 20261122; rozkład normalny z przesunięciem, nie dane benchmarków]

Przybliżenie: SE(średniego δ) = √(121 / (3 · 3600) / 10) = 0,0335, MDE (80 %) = 0,083 jednostronnie, 0,094 dwustronnie.
Druga metoda: symulacja testu van Elterena, 1 000 powtórzeń, α = 0,05 (błąd I rodzaju: 0,046 jednostronnie, 0,050 dwustronnie).

| Prawdziwe δ | Warstwy z efektem | Cenzura | Moc 1-str. | Moc 2-str. |
|---|---|---|---|---|
| 0,10 | 10 | 0 | 0,913 | 0,860 |
| 0,10 | 10 | 30 % | 0,887 | 0,828 |
| 0,147 | 10 | 0 | 0,996 | 0,991 |
| 0,10 | 5 | 0 | 0,436 | 0,319 |
| 0,147 | 3 | 0 | 0,370 | 0,263 |
| 0,20 | 3 | 0 | 0,547 | 0,422 |
| 0,33 | 1 | 0 | 0,263 | 0,165 |

TOST łączny (100 powtórzeń, 500 bootstrapów, przybliżenie względem docelowych 4 000): P(equivalent) dla prawdziwego δ =
0 / 0,05 / 0,09 / 0,12 wynosi 1,00 / 0,85 / 0,49 / 0,18 przy m = 0,147 oraz 1,00 we wszystkich przypadkach przy m = 0,33.

### 5b. Ile ewaluacji zostaje na mechanizm przy b ≤ 100 [RACHUNEK]

Pierwsze przejście FIHC kosztuje Σ(k − 1) ewaluacji i żadna metoda go nie omija, bo pamięć jest wtedy pusta:
JAHS 39, II-Plus 39, NHB 30, FCNet 25, NB201 24. Przy b = 50 to 78 / 78 / 60 / 50 / 48 % budżetu, przy b = 100 połowa
tych wartości. Na działanie wiedzy zostaje więc na JAHS najwyżej ≈ 10 ewaluacji przy b = 50 i ≈ 60 przy b = 100. Ruchy
i komórki niepoprawne zmieniają te liczby nieznacznie.

## 6. Pięć zarzutów recenzenta GECCO

| # | Zarzut | Czy projekt ma odpowiedź |
|---|---|---|
| 1 | „Zysk bierze się z wyłączenia weryfikacji, nie z wiedzy.” | **Nie w obecnej H1** (R1, R2). Dane do odpowiedzi będą (graf losowy, q = 0), ale nie są częścią testu |
| 2 | „To nie wiedza dziedzinowa, tylko dane z sąsiednich benchmarków; koszt budowy bazy przekracza oszczędność.” | **Częściowo.** G1-11 zmienia narrację na transfer, kroki 12–13 raportują koszt. Baza NHB to setki GPU-h wobec oszczędności dziesiątek ewaluacji; potrzebny jawny rachunek zwrotu |
| 3 | „Strojona metoda kontra niestrojone baseline'y.” | **Częściowo.** Koszt selekcji jest liczony i opisany, ale H1 porównuje w ramach rodziny eLyMPuS; wniosek o przewadze nad innymi metodami nie jest uprawniony i powinien być wprost wykluczony |
| 4 | „Dziesięć przestrzeni to w rzeczywistości cztery rodziny, a efekt może pochodzić z jednej.” | **Słabo** (R13). Zakres wniosku jest poprawny, brak analizy per rodzina jako planu |
| 5 | „Przy b ≤ 100 P3 prawie nie dochodzi do mixingu, więc badacie FIHC, nie P3; ‘równoważność’ KG jest mechaniczna.” | **Tak, częściowo.** Projekt to przyznaje (`rej:149`, plan ryzyko b), a horyzont 350 jest eksploracyjny. Tytuł i wnioski muszą mówić o FIHC przy małym budżecie |

**Czy całość ma sens [OCENA].** Pytanie jest dobre i warte zbadania, a infrastruktura kontroli jest wyjątkowo solidna. Złożoność
(9 ramion, trzy reguły progów, cztery rodzaje źródeł) jest jednak większa niż to, co może się ujawnić w ≈ 10–60 ewaluacjach.
Najprostsza poprawa bez straty rzetelności: jedna hipoteza „NKG(q\*) vs graf losowy tej samej gęstości”, q = 0 jako jawna kontrola,
KG jako analiza mechanizmu. **Wynik obalający:** NKG(q\*) nie lepszy od grafu losowego i od q = 0. Obecny projekt takiego wyniku
**nie rozpozna** w teście głównym, bo H1 może wtedy nadal być dodatnia.

## 7. Czego nie sprawdziłem i dlaczego

**NIESPRAWDZONE:**
- Wielkość efektów na prawdziwych przestrzeniach: celowo, bo byłoby to nowe spojrzenie na instancje docelowe. Syntetyk nie zawiera leniwej dominacji, komórek niepoprawnych ani pełnego porządku (poza osobnym testem R8).
- Koszt zapytań i działanie surogatu II-Plus: adaptera jeszcze nie ma. Czas treningu na RTX 4090: wymaga pilotażu.
- Treść R20 względem celu: jw. Koszt awarii mostu przyjęty z planu.
- Treść maila a–d i odpowiedź promotora. **Od a) i b) zależą** G1-1, T3, V8 i cały NKG; **od c)** G1-7 (zastrzeżenie 3), O9, V6; **od d)** O3, V6 (i), V12. Rejestr oznacza to poprawnie. R1 i R2 nie zależą od tych odpowiedzi.

**Przeczytane tylko częściowo (odstępstwo od „w całości”):** `run_pipeline.py` (fragmenty: fingerprint, manifest, retry, checks); substraty `jahs_bench_201.py` i `nas_bench_201.py` nieczytane, `nas_hpo_bench_ii.py` i `fcnet.py` we fragmentach; `fcnet_dep.out` i `nb201_dep.out` nieczytane (liczby wzięte z raportu G0); `nb201_dep.py` do linii 40; `v005-preregistration.md`, audyt, rejestr i plan w całości. `chapters/related_work/main.tex`, `compared_methods.tex`, `llm.tex` nieczytane. Z `notes/articles` czytałem fragmenty wskazane niżej.

**Sprawdzone cytowania (PDF, kontekst):**

| # | Pozycja | Miejsce | Wynik |
|---|---|---|---|
| 1 | `przewozniczek2026noisedpx` „Full VIGs are useless for PX” | s. 4 | zgodne |
| 2 | jw., „if DSM(i,j) > θ…” (G1-7) | s. 4 | **niedosłowne, inny sens: definicja idealnej DSM** (R18) |
| 3 | jw., „percentage of pairs marked as dependent”; „cannot be obtained from the DSM” | s. 3, 4 | zgodne |
| 4 | `przewozniczek2025walsh` „full masks… may be useless”, „strongest dependencies”, „hard to decide what threshold” | s. 1 | zgodne (kontekst: maski PX, co rejestr zastrzega) |
| 5 | jw., „all considered VIG types were full graphs”; „noise-like”; „every available context” | s. 6, 1, 5 | zgodne (ostatnie: instancje „toy size”, jak w rejestrze) |
| 6 | `tinos2023gawll` „strength of the interaction” | s. 1 | zgodne |
| 7 | `hauschild2012previous` „averaging over all available models” (G1-O7) | PDF s. 14 | **dotyczy statystyki Q_d, nie siły pary** (R18) |
| 8 | jw., 10-fold CV | PDF s. 16 = druk. 15 | zgodne |
| 9 | `goyal2017largeminibatch` linear scaling rule | s. 1 | reguła potwierdzona; dosłowny cytat z §2 nie był sprawdzany |
| 10 | `hirose2021nashpobenchii` „is also valid…”, „differs depending on the architectures” | s. 9 | zgodne |
| 11 | `hirose2026nashpobenchiiplus` „strictly followed”, „combined…”, momentum przy Adamie, XGBoost dla czasu, 12 / 200 epok | s. 4–6 | zgodne |
| 12 | `lindauer2020bestpractices` BP12 | s. 9–10 | zgodne |
| 13 | `baluja2002apriori` „50 %” = kara na losowej połowie krawędzi spoza grafu | opis eksperymentu przed s. 15 | zgodne z G1-V7 |
| 14 | `przewozniczek2026lympus` „complete set of true dependencies”, „Assume that G is known” | s. 2, 3 | zgodne |
| 15 | `przewozniczek2022darkgray` definicja, partial VIG | s. 2 | zgodne |
| 16 | `pushak2022automl` „statistically tied” | s. 1 | zgodne |
| 17 | Bartz-Beielstein 2020, s. 22 | brak PDF | **NIESPRAWDZONE, nieoznaczone** (R22) |

## 8. Porównanie z poprzednią walidacją

Dopisane po zapisaniu sekcji 1–7, których nie zmieniałem. Przeczytałem w całości trzy pliki:
- `v006-g1-review-0.md`: pierwotna recenzja (#1–#33), czyli plik, który rejestr i plik napraw nazywają `v006-g1-review.md`;
- `v006-g1-validation-fixes-0.md`: plik napraw (D1–D19, P1–P14, Rewizje 1–10), dalej `fixes:N`;
- `v006-g1-review-1.md`: równoległa druga walidacja (#1–#25, N1–N5).

Wszystkie napisał ten sam model, więc zgodność znalezisk jest słabszym potwierdzeniem niż zgodność niezależnych recenzentów [OCENA]. Nazwy po zmianie: `rej:125` i `fixes:3` nadal wskazują stare nazwy plików.

**Korekty sekcji 1–7 wynikające z lektury (samych sekcji nie zmieniam):**
- **R6: waga pozostaje „ważne”.** Tabela 2 × 4 istnieje i jest kompletna co do werdyktów KG (`fixes:608-613`). Zarzut dotyczy jej miejsca poza rejestrem i treści jednej komórki (N3 niżej).
- **R15:** D6 (iv) rozstrzyga, że „per cel” znaczy osobno dla f1 i f2 (`fixes:258, 266`). Do rejestru przeszło to bez tego wyjaśnienia, więc zostaje poprawka zapisu.
- **R16:** D9 podaje dla krzywej P4 NKG-zamkniętego 8 q × 10 × 30 (`fixes:312`). Nadal nie wiadomo, **które** seedy.
- **Koszt pomiaru cieniowego.** W sekcji 5 użyłem 0,0396 s na ewaluację JAHS, co zawiera ładowanie surogatu. Po odjęciu ładowania: **0,0305 s** (mediana, 90 runów, `per_run.csv`), czyli **+9,8 do +59,9 worker-h**. Przy 0,0269 s z `fixes:437` (sam czas zapytań, nieprzeliczany przeze mnie): +8,7 do +52,8. Tor G bez awarii: **≈ 17–69 worker-h**, razem CPU z Q-3 i N-5 **≈ 91–143 worker-h (13–20 %** głównego runu v005).

### 8.1 Co wykryłem niezależnie

| Ten raport | `review-0` | Plik napraw | `review-1` |
|---|---|---|---|
| R1 H1 nie izoluje wiedzy | częściowo #16 | D9: kontrola q = 0 jako punkt krzywej, bez testu; D10: efekt NKG = weryfikacja + leniwa dominacja | #1 |
| R2 q\* = 0 | nie | nie; D4 sam wprowadza remis → mniejsze q | #2 |
| R3 brak celów G1-V2 | częściowo #20 | II-Plus w D2 (a), zgubione w (d); NB201 nie | #11, #12 |
| R4 NKG na II-Plus | nie | **błąd powstał tu** (`fixes:381-382`) | #3 |
| R5 kolejność G6 | nie | P3 ustawia treningi po G6, D16 kappę przed G6 | #4 |
| R6 tabela poza rejestrem | nie dotyczy | tabela jest w `fixes:608-613` | #18 |
| R7 strona testu H1 | nie | nie | #9 |
| R8 V0 obciążony | częściowo #17 | D10 tylko o leniwej dominacji; D12 bez skutku dla V0 | #8 |
| R9 leniwa dominacja per zmienna | nie | nie | #6 |
| R11 koszt pomiaru cieniowego | nie | D17: koszt jednostkowy, bez sumy | #7 |
| R12 niepełna lista P11 | #13 | P11 (kompletność sprawdzona tylko dla rekordów `c674c91e`, `fixes:117`) | #13 |
| R13 moc | #27 | D1, D19 (efekt jednorodny) | sekcja 5 |
| R14 m = 0,33 | nie | `fixes:567-568` zmienia margines główny na 0,147 z tego samego powodu; m = 0,33 zostaje „obok” | nie |
| R16, R17 brakujące stałe | #1, #4 | D4, D7 bez zaokrągleń i wartości siatki | #14, #17, #22 |
| R18 cytaty | (b) w §6.1; (a) uznane za zgodne | nie | (a) #23 |
| R21 nieaktualne wpisy | #22, sprz. 1–3 | P4 częściowo | #16, #19 |

**Tylko w tym raporcie:** R19 (Z-7 i zakres hashy manifestu), R20 (energia NB201 między zbiorami), R22 (Bartz-Beielstein bez PDF-u) oraz dwa wyniki rachunkowe: graf **losowy** przechodzi kontrast H1 prawie jak prawdziwy, a q\* = 0 wygrywa w 21/24 krajobrazów przy idealnym rankingu. R10 jest tu pierwszy, ale `fixes:473` liczy wywołania ≥ 3 jako obszar, w którym KG może się różnić, więc przy horyzoncie 100 skutek jest mały (≤ 1,7 % ewaluacji). R10 ma znaczenie głównie dla planu warunkowego (b-1), czyli KG vs V0 przy horyzoncie 350, bo tam nie ma KG-losowego.

### 8.2 Co pominąłem

| Skąd | Znalezisko | Ocena po sprawdzeniu |
|---|---|---|
| `review-1` #5 | **Leniwa dominacja nie oszczędza na JAHS ani jednej ewaluacji** | **Potwierdzam logicznie** [WNIOSEK]: `_compute` liczy wszystkie k wartości (`elympus.py:77-83, 94`), więc pominięcie f1 oszczędza tylko, gdy każdy poprawny kandydat jest ściśle gorszy na f2. Na krawędzi JAHS `none`, `skip`, `avg_pool` mają 0 wag (`v006-g0-literature.md:124`). Z operacji zerowej zawsze istnieje poprawny kandydat z remisem (`skip` lub `avg_pool`), a z konwolucji kandydat lepszy. Ich pomiaru 0 / 91 704 nie odtwarzałem |
| `review-1` #13 | L2 i L5 czytały tablicę NHB-II, która jest częścią danych II-Plus; P11 tego nie ujawnia | Trafne, uzupełnia R12 |
| `review-1` #15 | Momentum: kanonizacja (`plan:112`, `rej:122`) vs dwie zmienne (`rej:144`) | Trafne. D14 (c) wybrało dwie zmienne, a G1-O14 i `plan:112` nie zostały przekreślone |
| `review-1` #10 | δ odpowiadające oszczędności zależy od modelu cenzury | Trafne. `fixes:584` skraca całą miarę, `review-1` tylko cele osiągnięte. Y podawać jako przedział |
| `review-1` #21, #24 | q = 100 % to nie graf pełny; kappa u Kitchenham to adaptacja | Trafne, drobne |
| `review-0` §6.4 | Czy wycinek NHB (lr 0,1, batch 256) to te same treningi co NB201 przy 12 epokach (Spearman 0,996) | **Otwarte.** Plik napraw tego nie podejmuje. Dotyczy G1-O11 |
| D19 | Górna granica efektu KG przy horyzoncie 100, rozdział (b-1) / (b-2), plan warunkowy, pilotaż tylko na konfiguracjach źródłowych (Rewizja 7) | Mocne elementy projektu, których sekcje 1–7 nie doceniły |

### 8.3 Poprawki, które wprowadziły nowy błąd

Wszystkie propozycje P1–P14 znalazłem naniesione w rejestrze, planie i plikach G0. Błędy dotyczą decyzji D.

| # | Poprawka | Nowy błąd | Dowód | Znalezisko |
|---|---|---|---|---|
| N1 | D8 (i)(a) + D13 (ii)(b) | Każda sensowna osobno. Razem dają na II-Plus G = ∅ bez weryfikacji, a D13 przewiduje „NKG ≈ V0”. To prawda tylko dla NKG-1/x. §5 stwierdza „Sprzeczności między propozycjami nie znalazłem” | `fixes:301, 379-382, 740` | R4 |
| N2 | D19 + D4: selekcja przeniesiona z KG na NKG-zamknięty, remis → mniejsze q | Na KG q = 0 to nieszkodliwe V0. Na NKG-zamkniętym q = 0 to inny algorytm i najsilniejszy kandydat. Kontrola z D9 staje się kandydatem na q\*. Równość „θ = ∞ = V0” (`rej:48, 80`) nie obowiązuje na ramieniu selekcji; `fixes:712` jest poprawne tylko dla selekcji na KG | `fixes:229, 301, 312, 622, 712` | R2 |
| N3 | D19, tabela 2 × 4 | Komórka „H1 odrzucona → **oszczędność daje wiedza o niezależności**” to teza przyczynowa, której H1 nie dowodzi. Rewizja 10 poprawiła to samo tylko dla wiersza „equivalent”. Kolumna „H1 nieodrzucona” łączy też brak różnicy z **istotnie gorszym NKG**, czyli najbardziej prawdopodobną szkodą z fałszywej niezależności, i nie ma dla niej interpretacji | `fixes:600, 610, 874`; R1, R7 | R1, R7 |
| N4 | D10, Rewizja 9: log oszczędności leniwej dominacji | Log liczy pominięcie f1 przy braku wpisu, ale kolejny kandydat tej samej zmiennej może wykonać ten sam `_compute`. Licznik bywa więc dodatni przy zerowym zysku (JAHS). Zdanie „w NKG leniwa dominacja działa od 1. wywołania” jest na JAHS nieprawdziwe co do oszczędności | `fixes:332, 343, 866`; `elympus.py:94, 200-206` | `review-1` N4, potwierdzam |
| N5 | D2 (a) → (d) | (a) miało regułę „na NHB-II-Plus kanoniczne P3 z N-5”; (d) i G1-V2 jej nie przejęły. Żadna wersja nie obejmuje źródeł NB201, choć D5 każe tam liczyć selekcję tą miarą | `fixes:172, 175, 246`; `rej:132` | R3 |
| N6 | D8, sprzeczność 7, P12 | „NKG-zamknięty odkrywa przez CheckCircuits” nie zachodzi przy G = ∅: decyzje idą ze stałych wpisów, więc cykl jest niemożliwy (0 krawędzi w 1 080/1 080 runów syntetycznych) | `fixes:94, 304`; `rej:47`; `elympus.py:211-213` | R2 |
| N7 | D19, opis KG | „Zasiany VIG zmienia tylko dwie rzeczy” pomija wyłączenie reguły „weryfikuj, gdy VIG pusty”. Pilotaż s z Rewizji 7 mierzy więc łącznie treść grafu i ten efekt harmonogramu | `fixes:462-465, 680-713`; `elympus.py:160, 175-176` | R10 |
| N8 | D10 + G1-V12 | Opis „V0 = eLyMPuS + leniwa dominacja” pomija pełny porządek, który czyni V0 droższym w RLL i działa na korzyść H1 | `fixes:332, 363`; `rej:140, 142` | R8 |

`review-1` N5 (koszt selekcji 6,0 worker-h w `review-0` dotyczy b = 350) potwierdzam: po D4 i D5 selekcja biegnie przy b = 100 i kosztuje 0,79 worker-h.

### 8.4 Co pozostaje niezamknięte

- **Blokujące zamrożenie:** R1, R2, R3, R4, R5.
- **Do decyzji lub zapisu przed G6:** R6–R20, N3, N4, N6–N8, zerowy zysk leniwej dominacji na JAHS, momentum, II-Plus w P11, pytanie o wspólne treningi NB201 i NHB.
- **Odsyłacze do naprawy:** `rej:125` i `rej:127` wskazują `v006-g1-review.md` oraz `v006-g1-validation-fixes.md`; obecne nazwy mają przyrostki `-0`.
- **Znane [otwarte], bez zmian:** moment selekcji q\*, plan przy (b-1), pilotaż s, Y, PAR2 / PAR10, PDF-y COCO, van Elterena i Romano, odpowiedzi a–d.
- **Zamknięte poprawnie (sprawdzone w rejestrze i kodzie):** zagnieżdżenie rotacji (G1-V5), świeże seedy (G1-V11), prefiksy budżetu (G1-V3), definicja D (G1-V6), pokrycie seedów 777 / 888 (D6 (v) i moja próba 120 komórek), równanie miary G1-V2 = 101 − pole pod ECDF [RACHUNEK], procedura TOST (`fixes:558-571`; moja symulacja daje P(equivalent) = 0,85 / 0,49 przy δ = 0,05 / 0,09, plik napraw 0,85 / 0,52).

## Załącznik A. Skrypty własnych rachunków

Skrypty leżały poza repozytorium. Uruchamiane z `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0`, seed główny 20261122. Łączny czas: kilka minut CPU.

```
python mech_sim.py 36 30 mech.csv   # 6 480 runów, ok. 62 s
python mech_an.py                   # kontrasty R1
python extra.py                     # R8, zapytania cieniowe
python qsel.py                      # próba obalenia R2, ok. 43 s
python power.py                     # sekcja 5a
```

### mech_sim.py

```python
"""Synthetic mechanism check (no benchmark data). Imports frozen v005 code read-only.
Usage: mech_sim.py <n_landscapes> <n_seeds> <out.csv>. Master seed 20261122."""
import sys, random, itertools, time, csv
sys.path.insert(0, 'c:/Workspace/Uczelnia/p3net_gecco2027/implementation/lib/src')
import numpy as np
from p3net.problem.genotype import Genotype, SearchSpace, CategoricalDomain
from p3net.harness.runner import Observation, RunState
from p3net.v005.elympus import P3ELyMPuS, ELyMPuS, vig_known
from p3net.v005.p3.engine import P3Engine
DOM=[5]*6+[8,6,3,2]; N=len(DOM)
SPACE=SearchSpace(domains=tuple(CategoricalDomain(values=tuple(f'v{j}' for j in range(k))) for k in DOM))
PAIRS=list(itertools.combinations(range(N),2))
class Land:
    def __init__(s,seed,dens,noise):
        r=np.random.default_rng(seed); s.a=[r.normal(0,1,k) for k in DOM]
        s.E=[p for p in PAIRS if r.random()<dens]; s.b={p:r.normal(0,1.0,(DOM[p[0]],DOM[p[1]])) for p in s.E}
        s.c=[np.sort(r.uniform(0,1,k)) if i<6 else np.zeros(k) for i,k in enumerate(DOM)]
        s.noise=noise; s.seed=seed; s.memo={}
    def __call__(s,g):
        x=g.values; m=s.memo.get(x)
        if m is None:
            f=sum(s.a[i][x[i]] for i in range(N))+sum(s.b[p][x[p[0]],x[p[1]]] for p in s.E)
            if s.noise: f+=s.noise*random.Random(hash((s.seed,x))).gauss(0,1)
            m=(float(f),float(sum(s.c[i][x[i]] for i in range(N)))); s.memo[x]=m
        return m
class NoVerify:
    def start_call(s,vig_empty): return False
    def end_call(s,found_dependency,repeated_optimum): pass
class Cnt(ELyMPuS):
    unverified=0
    def _pc_gen(s,x,var,value,verify):
        if not verify and s._find(tuple(x.values),var) is not None: Cnt.unverified+=1
        return (yield from super()._pc_gen(x,var,value,verify))
def seeded(space,b,rng,G,obs):
    m=P3ELyMPuS(space,b,rng,observer=obs); m.elympus=(Cnt(m.domains,rng),Cnt(m.domains,rng)); m.schedule=NoVerify()
    m.pyramid.known=vig_known(m.elympus)
    for a,c in G: m.elympus[0].vig[a].add(c); m.elympus[0].vig[c].add(a)
    return m
def run(kind,L,seed,b=100):
    rng=random.Random(seed); ev={'it':0,'opt':[]}
    def obs(k,p):
        if k=='iteration': ev['it']+=1
        if k=='fihc_end': ev['opt'].append(p['genotype'].values)
    Cnt.unverified=0
    if kind=='RS':
        H=[];seen=set()
        while len(H)<b:
            g=SPACE.sample_uniform(rng); 
            g=Genotype(values=tuple(rng.randrange(k) for k in DOM))
            if g.values in seen: continue
            seen.add(g.values);H.append(L(g))
        return H,ev,0
    if kind=='CAN': m=P3Engine(SPACE,b,rng,step_evaluator='real',observer=obs)
    elif kind=='V0':
        m=P3ELyMPuS(SPACE,b,rng,observer=obs); m.elympus=(Cnt(m.domains,rng),Cnt(m.domains,rng)); m.pyramid.known=vig_known(m.elympus)
    elif kind=='NKG_q0': m=seeded(SPACE,b,rng,[],obs)
    elif kind=='NKG_true': m=seeded(SPACE,b,rng,L.E,obs)
    elif kind=='NKG_rand':
        r=random.Random(seed+10**6); m=seeded(SPACE,b,rng,r.sample(PAIRS,len(L.E)),obs)
    st=RunState();H=[]
    while True:
        p=m.propose(st)
        if not p: break
        o=[Observation(genotype=g,objectives=L(g)) for g in p]; H+= [x.objectives for x in o]; m.update(st,o)
    edges=sum(len(v) for v in m.elympus[0].vig.values())//2 if hasattr(m,'elympus') else 0
    return H,ev,edges
def hv(pts,lo,hi):
    P=sorted({((a-lo[0])/(hi[0]-lo[0]),(c-lo[1])/(hi[1]-lo[1])) for a,c in pts}); A=0;best=1.1
    for a,c in P:
        if a>=1.1: break
        if c<best: A+=(1.1-a)*(best-c); best=c
    return A/1.21
def cliffs(a,b): return float(np.sign(np.asarray(a)[:,None]-np.asarray(b)[None,:]).mean())
if __name__=='__main__':
    nL,nS,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; t0=time.time(); rows=[]
    ARMS=['CAN','V0','NKG_q0','NKG_true','NKG_rand','RS']
    for li in range(nL):
        dens=[.1,.3,.6][li%3]; noise=[0,.3][(li//3)%2]; L=Land(20261122+li,dens,noise)
        rr=random.Random(li); S=[L(Genotype(values=tuple(rr.randrange(k) for k in DOM))) for _ in range(4000)]
        lo=(min(x[0] for x in S),min(x[1] for x in S)); hi=(max(x[0] for x in S),max(x[1] for x in S))
        # targets from canonical P3 on separate seeds 1000..1029
        cur=[]
        for s in range(1000,1030):
            H,_,_=run('CAN',L,s); cur.append([hv(H[:b],lo,hi) for b in (50,75,100)])
        T=np.median(cur,0)
        for arm in ARMS:
            for s in range(nS):
                H,ev,e=run(arm,L,5000+s)
                curve=[hv(H[:i+1],lo,hi) for i in range(min(100,len(H)))]
                btt=[next((i+1 for i,v in enumerate(curve) if v>=t),101) for t in T]
                o=ev['opt']
                rows.append(dict(land=li,dens=dens,noise=noise,arm=arm,seed=s,hv=curve[-1],m=np.mean(btt),n_eval=len(H),iters=ev['it'],fihc=len(o),uniq=len(set(o)),unverified=Cnt.unverified,vig_edges=e))
        print(li,round(time.time()-t0,1),flush=True)
    with open(out,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
```

### mech_an.py

```python
import pandas as pd,numpy as np
d=pd.read_csv('mech.csv'); rng=np.random.default_rng(20261122)
def cl(a,b): return float(np.sign(a[:,None]-b[None,:]).mean())
def eff(A,B):  # positive = A needs fewer evaluations than B
    r=[]
    for l,g in d.groupby('land'):
        r.append((l,g.dens.iloc[0],g.noise.iloc[0],cl(-g[g.arm==A].m.values,-g[g.arm==B].m.values),g[g.arm==B].m.median()-g[g.arm==A].m.median()))
    return pd.DataFrame(r,columns=['l','dens','noise','delta','raw'])
print('runs',len(d),'landscapes',d.land.nunique())
for A,B in [('NKG_true','V0'),('NKG_q0','V0'),('NKG_rand','V0'),('NKG_q0','NKG_true'),('NKG_true','NKG_rand'),('V0','CAN')]:
    e=eff(A,B); bs=[e.delta.values[rng.integers(0,len(e),len(e))].mean() for _ in range(4000)]
    print(f'{A} vs {B}: mean delta {e.delta.mean():+.3f} [{np.quantile(bs,.025):+.3f},{np.quantile(bs,.975):+.3f}] raw median diff (evals) mean {e.raw.mean():+.1f}; landscapes delta>0: {(e.delta>0).sum()}/{len(e)}')
    if A=='NKG_q0' and B=='NKG_true': print(e.groupby(['dens','noise']).delta.mean().round(3).to_dict())
print(d.groupby('arm')[['m','hv','iters','fihc','uniq','unverified','vig_edges']].median().round(2))
print('IQR m', d.groupby('arm').m.quantile([.25,.75]).unstack().round(1).to_dict('index'))
```

### extra.py

```python
import random,numpy as np,pandas as pd
from mech_sim import *
import mech_sim as M
d=pd.read_csv('mech.csv'); print('NKG_q0 max VIG edges (f1) over runs:',d[d.arm=='NKG_q0'].vig_edges.max(),'runs',len(d[d.arm=='NKG_q0']))
# (a) full-order verification in V0 (G1-V12) vs v005 ordering
class Full(Cnt):
    @staticmethod
    def _ordering(f):
        return tuple((f[i]>f[j])-(f[i]<f[j]) for i in range(len(f)) for j in range(i+1,len(f)))
def v0(L,seed,cls,b=100):
    rng=random.Random(seed); m=P3ELyMPuS(SPACE,b,rng); m.elympus=(cls(m.domains,rng),cls(m.domains,rng)); m.pyramid.known=vig_known(m.elympus)
    st=RunState();H=[]
    while True:
        p=m.propose(st)
        if not p: break
        o=[Observation(genotype=g,objectives=L(g)) for g in p]; H+=[x.objectives for x in o]; m.update(st,o)
    return H
res=[]
for li in range(36):
    dens=[.1,.3,.6][li%3]; noise=[0,.3][(li//3)%2]; L=Land(20261122+li,dens,noise)
    rr=random.Random(li); S=[L(Genotype(values=tuple(rr.randrange(k) for k in DOM))) for _ in range(4000)]
    lo=(min(x[0] for x in S),min(x[1] for x in S)); hi=(max(x[0] for x in S),max(x[1] for x in S))
    T=np.median([[hv(run('CAN',L,s)[0][:b],lo,hi) for b in (50,75,100)] for s in range(1000,1030)],0)
    def met(H):
        c=[hv(H[:i+1],lo,hi) for i in range(min(100,len(H)))]
        return np.mean([next((i+1 for i,v in enumerate(c) if v>=t),101) for t in T])
    a=np.array([met(v0(L,5000+s,Cnt)) for s in range(30)]); b=np.array([met(v0(L,5000+s,Full)) for s in range(30)])
    res.append((cliffs(-a,-b),np.median(b)-np.median(a)))
r=np.array(res); print('V0(v005 order) vs V0(full order, G1-V12): mean delta %+.3f, raw median diff (evals, + = full order slower) %+.1f, landscapes delta>0: %d/36'%(r[:,0].mean(),r[:,1].mean(),(r[:,0]>0).sum()))
# (b) shadow: distinct genotypes queried for unverified answers, b=350
class Shadow(Cnt):
    Q=set()
    def _pc_gen(s,x,var,value,verify):
        xv=tuple(x.values)
        if not verify and s._find(xv,var) is not None:
            Shadow.Q.add(xv); Shadow.Q.add(xv[:var]+(value,)+xv[var+1:])
        return (yield from ELyMPuS._pc_gen(s,x,var,value,verify))
out=[]
for li in range(0,36,3):
    L=Land(20261122+li,[.1,.3,.6][li%3],0)
    for kind,G in (('q0',[]),('true',L.E)):
      for s in range(10):
        Shadow.Q=set(); rng=random.Random(5000+s); m=P3ELyMPuS(SPACE,350,rng); m.elympus=(Shadow(m.domains,rng),Shadow(m.domains,rng)); m.schedule=NoVerify(); m.pyramid.known=vig_known(m.elympus)
        for a,c in G: m.elympus[0].vig[a].add(c); m.elympus[0].vig[c].add(a)
        st=RunState();H=set()
        while True:
            p=m.propose(st)
            if not p: break
            H|={g.values for g in p}; m.update(st,[Observation(genotype=g,objectives=L(g)) for g in p])
        out.append((kind,len(Shadow.Q-H),len(H)))
o=pd.DataFrame(out,columns=['k','extra','evals']); print(o.groupby('k').extra.describe(percentiles=[.5]).round(0))
```

### qsel.py

```python
"""Attempt to refute: does argmin-over-q (ties -> smaller q) pick q=0 even with a PERFECT strength ranking?
Regimes include pure-epistatic landscapes (additive part removed). Synthetic only; seed 20261122."""
import random,numpy as np,pandas as pd,time
from mech_sim import *
Q=[0,10,25,50,75,90]
def rank_pairs(L):
    s={p:float(np.abs(L.b[p]-L.b[p].mean(0,keepdims=True)-L.b[p].mean(1,keepdims=True)+L.b[p].mean()).mean()) for p in L.E}
    return sorted(L.E,key=lambda p:-s[p])
def metric(H,T,lo,hi):
    c=[hv(H[:i+1],lo,hi) for i in range(min(100,len(H)))]
    return float(np.mean([next((i+1 for i,v in enumerate(c) if v>=t),101) for t in T]))
def runG(L,G,seed):
    rng=random.Random(seed); m=seeded(SPACE,100,rng,G,None); st=RunState();H=[]
    while True:
        p=m.propose(st)
        if not p: break
        o=[Observation(genotype=g,objectives=L(g)) for g in p]; H+=[x.objectives for x in o]; m.update(st,o)
    return H
rows=[];t0=time.time()
for li in range(24):
    dens=[.3,.6][li%2]; add=[1,0][(li//2)%2]; noise=[0,.3][(li//4)%2]
    L=Land(20261122+li,dens,noise)
    if add==0: L.a=[x*0 for x in L.a]; L.memo={}
    rr=random.Random(li); S=[L(Genotype(values=tuple(rr.randrange(k) for k in DOM))) for _ in range(4000)]
    lo=(min(x[0] for x in S),min(x[1] for x in S)); hi=(max(x[0] for x in S),max(x[1] for x in S))
    T=np.median([[hv(run('CAN',L,s)[0][:b],lo,hi) for b in (50,75,100)] for s in range(1000,1030)],0)
    R=rank_pairs(L); med={}
    for q in Q:
        G=R[:int(round(len(PAIRS)*q/100))] if q else []
        med[q]=float(np.median([metric(runG(L,G,7000+s),T,lo,hi) for s in range(30)]))
    best=min(med.values()); qs=min(q for q,v in med.items() if v==best)
    rows.append(dict(li=li,dens=dens,add=add,noise=noise,qstar=qs,**{f'q{q}':med[q] for q in Q}))
d=pd.DataFrame(rows); d.to_csv('qsel.csv',index=False); print(round(time.time()-t0),'s')
print('q* counts:',d.qstar.value_counts().sort_index().to_dict())
print(d.groupby(['add','dens']).qstar.value_counts().unstack(fill_value=0))
print(d.groupby('add')[[f'q{q}' for q in Q]].median().round(1))
```

### power.py

```python
import numpy as np,time
from scipy.stats import norm,rankdata
rng=np.random.default_rng(20261122); t0=time.time()
shift=lambda d: np.sqrt(2)*norm.ppf((d+1)/2)
def ve_z(A,B):
    W=V=0
    for a,b in zip(A,B):
        n,m=a.size,b.size; r=rankdata(np.r_[a,b]); U=r[:n].sum()-n*(n+1)/2-n*m/2
        _,c=np.unique(np.r_[a,b],return_counts=True); N=n+m
        W+=U/(N+1); V+=(n*m/12*((N+1)-(c**3-c).sum()/(N*(N-1))))/(N+1)**2
    return W/np.sqrt(V)
def sim(dl,active,cens=0.,reps=1000,n=60):
    mu=shift(dl); z=[]
    q=norm.ppf(cens) if cens else -np.inf
    for _ in range(reps):
        a=rng.normal(0,1,(10,n)); a[:active]+=mu; b=rng.normal(0,1,(10,n))
        z.append(ve_z(np.maximum(a,q),np.maximum(b,q)))
    z=np.array(z); return (z>1.645).mean(),(np.abs(z)>1.96).mean()
se=np.sqrt(121/(3*3600)/10); print('analytic SE %.4f MDE80 one-sided %.3f two-sided %.3f'%(se,(1.645+.8416)*se,(1.96+.8416)*se),flush=True)
for c in [(0.,10,0.),(0.10,10,0),(0.10,10,.3),(0.147,10,0),(0.147,3,0),(0.20,3,0),(0.33,1,0),(0.10,5,0)]:
    p=sim(*c); print('delta',c[0],'active',c[1],'cens',c[2],'P1s',round(p[0],3),'P2s',round(p[1],3),flush=True)
def tost(tr,reps=100,B=500,n=60):
    mu=shift(tr) if tr else 0; ok={.147:0,.33:0}
    for _ in range(reps):
        a=rng.normal(mu,1,(10,n)); b=rng.normal(0,1,(10,n)); ds=np.zeros(B)
        for s in range(10):
            S=np.sign(a[s][:,None]-b[s][None,:]); wa=rng.multinomial(n,[1/n]*n,B); wb=rng.multinomial(n,[1/n]*n,B)
            ds+=((wa@S)*wb).sum(1)/n**2
        ds/=10; lo,hi=np.quantile(ds,[.05,.95])
        for m in ok: ok[m]+=(-m<lo and hi<m)
    return {m:v/reps for m,v in ok.items()}
for tr in (0.,.05,.09,.12): print('TOST true',tr,tost(tr),round(time.time()-t0),flush=True)
```

