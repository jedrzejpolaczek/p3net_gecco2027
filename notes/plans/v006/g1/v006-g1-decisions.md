# v006 G1 — decyzje projektowe P3-eLyMPuS z wiedzą dziedzinową

Rejestr decyzji autora z G1 (pytania z kontekstem: `v006-g0-elympus-report.md`). Każda decyzja dostanie w karcie G2
(`v006-sources/elympus-domain-graph.md`) numer D-… i własność W-….

**Status: G1 zamknięte 2026-11-23 (decyzja autora)**, na roboczych stanowiskach a–d, bez odpowiedzi M. Przewoźniczka na mail z 2026-11-23 (pytania 1–8, w tym a–d). Po odpowiedzi: korekta wg „Plan (b-1)” i R2-D14 (sekcja „Walidacja G1, runda 2”). ~~Otwarte, niezablokowały zamknięcia: R2-D17 (blokuje G6), R2-D16, pozostałe R2-Pn, kodowanie „inactive” w II-Plus (N-1, N-2), para momentum–optymalizator (N-6), zakresy celów w N-3, koszt Q-3, PDF-y źródeł, `limit_days`, `workers`, `budget_gpu_h`.~~ → Otwarte po rundzie 3 (2026-11-23): ~~kodowanie „inactive” w II-Plus (N-1, N-2)~~ (poza G1: wymaganie wobec adaptera, 2026-11-24, zob. plan N-1, N-2 i R2-D14), ~~`budget_gpu_h` (przed A5)~~ (podane: R3-V), ~~PDF-y: Holm, Romano, Cliff, Konietschke i Pauly, Munzel~~ → ~~PDF oryginału Romano (R3-KP)~~ (PDF dodany, R3-ROM), ~~wybór estymatora T lub T′ (R3-SRC), ~~ → wybór estymatora rozstrzygnięty (R3-T), ~~odpowiedzi M. Przewoźniczka (U-3)~~ → ~~po rozmowie 2026-11-24: klasyfikacja b) i pytanie 8 (U-3a), punkty U-4 (1)–(4), U-5~~ → rozstrzygnięte 2026-11-24 (b_class = b-1 (decyzja autora 2026-11-24), U-4, U-5); otwarte: definicja ramienia local search i nowe liczby runów i kosztu (karta G2), ~~dyskretyzacja i metryka II-Plus (U-1, U-2)~~ → rozstrzygnięte 2026-11-24: U-1 (a), U-2 (a); opisy w sekcji „Pozycje do ustalenia dla G0 i G1”. Następny etap: G2.

## Blok 1 — znaczenie „pewny” / „hipoteza”, polityka weryfikacji (2026-11-17)

| # | Decyzja | Uwagi do karty |
|---|---|---|
| G1-1 | **Wariant „graf pewny” (b) w v006:** niezależność zapisana w grafie nie jest weryfikowana; oszczędność od 1. wywołania FIHC | odstępstwo od publikacji (weryfikacja per para / zmienna zamiast per wywołanie); ~~do doprecyzowania w G2~~ (rozstrzygnięte 2026-11-22 przez K-2 i G1-T3: NKG-zamknięty i NKG-1/x): porównanie zmiennej g pomijane w weryfikacji, gdy wszystkie pary g (dla danego celu) mają stan znany (zależna / niezależna); g z co najmniej jedną parą nieznaną — weryfikacja wg 1/x **→ brzegi NKG: G1-V8 (2026-11-22).** **Zależne od a) i b)** (mail 2026-11-18) [P10, 2026-11-22]. |
| G1-1′ | **Zamknięte 2026-11-21: rozstrzygnięte przez K-2 („do both” — oba warianty w eksperymencie).** ~~Otwarte (2026-11-17, po pogłębieniu literatury):~~ doprecyzowanie G1-1 do ponownej decyzji — „pewny” jako świat zamknięty (cały graf wiedzy = G, jak LyMPuS §3.1) czy tylko pary ze źródłem; przy drugiej opcji wariant pewny ≈ pusty graf przy b ≤ 100 | `v006-g0-literature.md` §5.1 |
| G1-2 | **Wariant „graf jako hipoteza” = (a):** graf zasiany, harmonogram 1/x bez zmian (jak publikacja) | (c) „harmonogram zaufany” → `v007-ideas.md` |
| G1-3 | **Format wiedzy: trzy stany** na parę i cel (f1, f2): zależna / niezależna / nieznana; każdy wpis z uzasadnieniem i źródłem | plik grafu = tabela par |
| G1-4 | **Zależności zawsze pewne;** pewność / hipoteza dotyczy tylko niezależności | test usuwania krawędzi → `v007-ideas.md` |

## Blok 2 — warianty eksperymentu (2026-11-18, dyskusja nad `v006-g0-domain-knowledge.md` §A.2 R4)

| # | Decyzja | Uwagi do karty |
|---|---|---|
| G1-5 | **Dwa osobne warianty w eksperymencie:** **P3-eLyMPuS-knowledge_graph** (graf wiedzy o **zależnościach**: krawędzie w VIG od startu, drogi (i) i (iii) z §B.1 raportu) oraz **P3-eLyMPuS-negative_knowledge_graph** (graf wiedzy o **niezależnościach**: pomijanie weryfikacji, droga (ii) z §B.1). Cel autora: rozdzielić, który rodzaj wiedzy daje oszczędność ewaluacji | ~~do G2: czy G1-1 (wariant „pewny”) i G1-2 (wariant „hipoteza”) dotyczą obu wariantów, czy tylko negatywnego — do ustalenia; wariant łączny (oba grafy naraz) niezdecydowany~~ **Rozstrzygnięte 2026-11-22 w G1-T3:** tylko NKG; bez wariantu łącznego |

## Konsultacja z M. Przewoźniczkiem (odpowiedź e-mail, 2026-11-18)

| # | Pytanie autora | Odpowiedź (streszczenie; pełny tekst w wiadomości autora) | Skutek |
|---|---|---|---|
| K-1 | eLyMPuS startujący z częściowo znanym grafem (część krawędzi z wiedzy dziedzinowej, resztę odkrywa sam) | pomysł „bardzo fajny” — wiedza **prawdziwa, ale niekompletna**; po wdrożeniu badania porównawcze, ile oszczędności daje | potwierdza kierunek v006 i G1-4 (zależności zawsze pewne) |
| K-2 | pary bez wiedzy dziedzinowej: niezależne (graf jak kompletny G z LyMPuS, bez weryfikacji) czy nieznane (weryfikacja 1/x jak w eLyMPuS)? | **„Do both”** — opcja 1 ryzykuje zły wynik, ale przy mega-małym budżecie wiedza może wystarczyć; opcja 2 to drobne wydatki i szansa na lepszy wynik; porównać na naszych instancjach; potrafi „z marszu” zdefiniować funkcję preferującą każdą z opcji | rozstrzyga G1-1′: oba warianty (świat zamknięty vs pary nieznane z weryfikacją 1/x) w eksperymencie |

Źródło definicji dark gray-box (pobrane 2026-11-18, `notes/articles/linkage learn/Przewoźniczek — strona autora/`): Przewoźniczek i in., GECCO'22, §1 — „Using Gray-box mechanisms in Black-box optimization is denoted here as Dark Gray Optimization. Dark Gray Optimization refers only to the improvements on the optimizer level.”; ELL „proven never to mark two independent genes as dependent” (tylko brakujące, nigdy fałszywe krawędzie).

## G1 blok 1 — skąd bierzemy bazę wiedzy o zależnościach (2026-11-18; właściwe G1, wariant pozytywny)

Propozycja: procedura 13 kroków (protokół przeglądu, reguły przełożenia, procedura pomiaru, tabela par, dwie osoby +
kappa + promotor, bez wycieku, oracle grafu, trafność bazy, wersje zepsute, analiza wrażliwości, zamrożenie + hash,
koszt, publikacja) — źródła: Kitchenham, Charters 2007 (§5.4, §6.2.3, §6.4.3, §6.5.6); Lindauer, Hutter 2020 (BP4 przyp. 4,
BP5, BP12, BP13); πBO, PriorBand (jakości priora); GECCO'20 (próg jakości linkage).

| # | Decyzja | Uwagi |
|---|---|---|
| G1-6 | **Cała procedura** (13 kroków), bez okrajania | „robimy dokładną robotę” |
| G1-7 | ~~Próg uznania krawędzi z pomiaru = jak eLyMPuS: każda zmiana porządku wartości g (D_rank > 0)~~ **Zmienione 2026-11-18:** **ważony graf zależności + próg siły** (połączenie opcji „próg ponad szumem” i „najsilniejsze pary”): siła pary = zmierzone D; krawędź w bazie, gdy D > θ. Powód zmiany: przy D_rank > 0 graf z pomiaru jest pełny wszędzie (`v006-g0-domain-knowledge.md` §C.2 L6), sprzeczne z G1-13. Wartość θ — osobne pytanie G1-14 | **Literatura:** pełny VIG bezużyteczny — `przewozniczek2026noisedpx` §2 („Full VIGs are useless for PX”), `przewozniczek2025walsh` §1 („full masks […] which may be useless”); problemy ML mają pełne VIG przez szum — `przewozniczek2025walsh` §4.2 („For every considered real-world problem instance, all considered VIG types were full graphs”), §1 (zależności o „noise-like origins” […] „can be ignored”), `przewozniczek2026noisedpx` §2.4; siła zależności — `tinos2023gawll` (ważony VIG, „weights indicate the strength of the interaction”); tylko najsilniejsze — `przewozniczek2025walsh` §1 („use only the strongest dependencies”); ~~krawędź przez próg — `przewozniczek2026noisedpx` §2 („if DSM(i,j) > θ then VIG(i,j) = 1”)~~ → definicja **idealnej DSM** — s. 4 („A perfect DSM is a matrix that allows recovering VIG G with the following rule: for some threshold θ if D(g,h) > θ then G(g,h) = 1 else G(g,h) = 0”); użycie progu do budowy bazy = **nasza adaptacja** [R2-P10, 2026-11-23]; wybór θ otwarty — `przewozniczek2025walsh` §1 („it may be hard to decide what threshold shall we use”). **Zastrzeżenia:** (1) u autorów próg filtruje maski PX/SLL, nie pamięć eLyMPuS — przeniesienie na eLyMPuS to nasza interpretacja; (2) eLyMPuS w runie nadal dodaje krawędź po 1 odwróceniu — słabe zależności mogą wrócić z szumu [MÓJ WNIOSEK, niezmierzone]; (3) argument „zależności z szumu zbędne” zakłada cel f_true — zależy od pytania c) do M. Przewoźniczka. ~~G1-7 do domknięcia (z G1.1)~~ **Zamknięte 2026-11-21** (źródło bazy ustalone w G1-9, G1-10, G1-15; zastrzeżenia (1)–(3) zostają: (1) → Limitations, (2) → mierzy siatka θ z G1-14, (3) → do sprawdzenia po odpowiedzi M. Przewoźniczka). **Dopisek 2026-11-22 (G1-O1):** θ wyrażone jako odsetek najsilniejszych par w przestrzeni (q %), nie bezwzględne D **→ doprecyzowane w G1-V6 (2026-11-22).** |
| G1-8 | **Wersje zepsute (słaba / zła / losowa) na wszystkich 9 przestrzeniach** | ~~koszt obliczeń do policzenia przed blokiem 4~~ zakres i koszt ustalone w G1-T3 (2026-11-22): tylko dla NKG-zamknięty, 3 ramiona **→ treść wersji: G1-V7 (2026-11-22).** |
| G1-9 | **Baza jest liczona** (pomiar zależności skryptem na danych rozłącznych z testowymi), **literatura służy do kontroli** (czy pomiar zgadza się z tym, co piszą inni); oracle na danych testowych tylko jako miarka | zmienia opowieść artykułu z „wiedza dziedzinowa” na „przeniesiona struktura zależności” — ~~do decyzji~~ rozstrzygnięte w G1-11 |
| G1-10 | **Źródło bazy liczonej = oba:** (a) graf odkryty przez eLyMPuS w runach na innym zbiorze tej samej przestrzeni — metoda; (b) pełny pomiar tablicy innego zbioru — górna granica transferu. **Rotacja jak w walidacji krzyżowej**: graf z pozostałych zbiorów, test na zbiorze docelowym, nigdy na zbiorze źródłowym | odparcie zarzutu „nierealne”: baza budowana raz dla dziedziny, koszt rozkłada się na wiele problemów; ~~(a) bez kosztu ekstra~~ (a) jako analiza, nie ramię — G1-O8 (2026-11-22; koszt ~0 tylko dlatego, że VIG z V0); (b) — oracle G1-O10; precedens rotacji: Hauschild, Pelikan **→ JAHS (b) = wycinek: G1-V18 (2026-11-22).** |
| G1-11 | **Opowieść artykułu: „transfer struktury zależności”**, nie „wiedza dziedzinowa” — uczciwsze, bo baza jest liczona | do T10 i do korespondencji z promotorem (pytaliśmy go o „wiedzę dziedzinową”) |
| G1-12 | **Kontrola z literaturą: autor i promotor** (dwie osoby wg Kitchenham §6.4.3); Claude pomaga po cichu, **nie jest uwzględniany w badaniu** jako osoba kodująca | |
| G1-13 | [Zastrzeżenie 2026-11-28, decyzja autora; recenzja 3A F7: cytaty o „zależnościach specyficznych” (Hirose 2021 §4.3, Hernández-García i König 2018, Klein i Hutter 2019 §4.3) mówią o **wartościach optymalnych** zależnych od instancji, nie o **strukturze zależności**; Hirose §4.3 wspiera raczej istnienie zależności ogólnej architektura × (LR, batch).] **Baza = tylko część grafu, nigdy graf pełny.** Baza zawiera **zależności ogólne dla rodziny problemów** (np. trening sieci na obrazach); **zależności specyficzne** dla konkretnego problemu eLyMPuS odkrywa sam w trakcie runu ~~(w NKG-zamkniętym tylko przez CheckCircuits — G1-T3~~ → (w NKG-zamkniętym tylko przez CheckCircuits; **przy G = ∅ nie powstaje żadna krawędź**: dowód dla `_find` v005, przy G1-O3 0 cykli w 62 800 wywołaniach syntetycznych — G1-T3 [R2-P16, 2026-11-23]; reguła zachowania: G1-V8 [P12, 2026-11-22]). Graf pełny odbiera eLyMPuS elastyczność (kontekst każdej zmiennej = wszystkie pozostałe, pamięć prawie nie trafia) | **Źródła, reguły ogólne:** Goyal i in. 2017 §2 (liniowe skalowanie LR z batchem, ResNet-50/ImageNet) i Hirose i in. 2021 §4.1–4.2 (na NHB „is also valid in our dataset on average”); pomiar L5 (struktura krawędź–krawędź NB201 cifar100 ≈ NHB prawie jak cifar10-valid). **Źródła, reguły specyficzne:** Hirose i in. 2021 §4.3 (najlepszy stosunek batch/LR „differs depending on the architectures”); Klein, Hutter 2019 §4.3 (aktywacje, rozmiary warstw różne między zbiorami — porównanie najlepszych konfiguracji między zbiorami, nie reguła zależności między zmiennymi, R1-e; init LR przeniesiony z reguł ogólnych [P2, 2026-11-22]); Hernández-García, König 2018 (WD, dropout strojone „for the architecture and data set”). Zgodne z K-1 (wiedza „prawdziwa, ale niekompletna”). Podział „ogólne / specyficzne” to **nasza interpretacja** — żadne źródło nie formułuje go wprost. Konflikt ze starą G1-7 (D_rank > 0 → graf pełny, §C.2 L6) rozwiązany zmianą G1-7 na ważony graf + próg siły (2026-11-18); wartość θ: G1-14 |
| G1-14 | **Wyznaczanie θ z G1-7 — eksperymentalnie, optymalny próg w v006** (2026-11-18). **Kryterium (K2):** θ optymalne = najlepszy wynik optymalizacji P3-eLyMPuS z bazą przy danym θ (oszczędność ewaluacji i jakość: HV / IGD+ przy budżecie), nie zgodność grafu z miarką (K1 najwyżej jako analiza pomocnicza); główna miara wyniku — budżet do celu (G1-T7, 2026-11-22). **Procedura (P2 + P3 + P4):** P2 — wybór θ na seedach deweloperskich, potwierdzenie na nowych, nigdy nieuruchamianych (jak v005: projekt na seedach 1–60, testy na 62–91, `chapters/limitations/main.tex` l. 21–22); P3 — rotacja między zbiorami jak G1-10 (θ wybrane na zbiorach źródłowych, test na docelowym; nigdy na danych testowych, G1-9); P4 — raport pełnej krzywej wyniku po siatce θ, nie tylko optimum (analiza wrażliwości, Kitchenham §6.5.6 [adaptacja nazwy: u Kitchenham to wrażliwość na podzbiory prac w metaanalizie (poprawka opisowa 2026-11-28, decyzja autora; recenzja 3), 3A F13]). Siatka θ zawiera końce **θ = 0** (stara G1-7, graf pełny) i **θ = ∞** (pusta baza = zwykły eLyMPuS) → zarazem ablacja wkładu bazy | **Praktyki:** prerejestracja siatki θ i kryterium przed obliczeniami (`chapters/reproducibility/main.tex` l. 8; Kitchenham §5.4); ~~testy jak w artykule (Mann–Whitney U, Holm–Bonferroni, δ Cliffa, TOST, bootstrap CI)~~ testy: G1-V1 (van Elteren, warstwy = przestrzenie) i G1-V19 (H1 bez Holma, TOST łączny) [2026-11-22]; analizy po obejrzeniu wyników = eksploracyjne, na nowych seedach (jak E1); Lindauer, Hutter 2020 BP12 (raportować, jak ustawiono hiperparametry własnej metody — θ), BP5 (ablacja), BP13 (koszt end-to-end: wyznaczenie θ i budowa bazy w koszcie metody), przyp. 4 (test tylko do raportu końcowego); `przewozniczek2025walsh` §1 (wybór progu trudny → wyznaczamy eksperymentalnie). **Limitations:** strojenie θ = strojenie naszej metody, baseline'y niestrojone (`chapters/limitations/main.tex` l. 21). **Koszt [SZACUNEK z `runs/c674c91e`]:** 1 080 runów P3-eLyMPuS v005 = 2 034 s CPU; ~~siatka 8 × 9 przestrzeni × 4 budżety × 30 seedów = 8 640 runów ≈ 4,5 h CPU~~ **[P4, 2026-11-22] selekcja q\*: 20 konfiguracji (G1-V5) × 8 q × 30 seedów dev, b = 100, na NKG-zamkniętym = 4 800 runów ≈ 0,8 worker-h (JAHS ≈ 0,73 h); dawny rachunek:** siatka 8 × 9 przestrzeni × 4 budżety × 30 seedów = 8 640 runów ≈ 4,5 h CPU ≈ 45 min–1 h na Hetznerze (6 workerów) ≈ 0,6 % głównego runu (701,6 h); bez narzutu ładowania surogatu JAHS; NHB wymaga najpierw treningów z G1-15. ~~Gęstość siatki, liczba seedów deweloperskich i miara „oszczędności ewaluacji” — do ustalenia w G2~~ Miara: G1-T7; gęstość siatki: G1-O1; liczba seedów deweloperskich: G1-O2 (rozstrzygnięte 2026-11-22) **→ zmienione 2026-11-22 (G1-V4, G1-V5, G1-V19):** K2 = najlepszy wynik P3-eLyMPuS-NKG-zamknięty z bazą przy danym q, miara G1-V2, horyzont 100. |
| G1-15 | **Źródło bazy dla NHB = własny wycinek na CIFAR-100** (opcja c, 2026-11-18): protokół NHB (komórka 4 operacje, 12 epok, siatka LR × batch), wszystkie 28 par, **≥ 2 seedy** (szum N — opis szumu źródła; próg G1-7 jest od 2026-11-22 odsetkiem par, G1-O1), wybrane konteksty zamiast pełnej tablicy. ~~Adnotacja: maszynę trzeba dopiero ustalić (laptop RTX 3050 Ti zajęty ~22 dni vs wynajęty serwer GPU — tak, by obliczenia szły równolegle z innymi)~~ **Maszyna: RunPod (decyzja autora 2026-11-21)**; typ GPU i chmura (Community / Secure), kiedy liczyć → G1-O4 (rozstrzygnięte 2026-11-22: RTX 4090, Secure, po G6); przed startem pomiar kilku treningów (rzeczywisty czas) | Dlaczego (c): ten sam protokół co NHB, jedno źródło dla wszystkich par, szum mierzalny; odrzucone: (a) NB201 — przy 12 epokach na CIFAR-100 / ImageNet16 tylko 1 seed (sprawdzone 2026-11-18, próba 400 komórek; przy 200 epokach 2–3 seedy, ale inny protokół), (b) JAHS + PD1 — mieszanie surogatu bez seedów i innych modeli, (d) — niespójne źródła. Pełna tablica nierealna (`v006-g0-domain-knowledge.md` D.8). Koszt ~~~6 200~~ **417 · n · s treningów** (G1-O5; przykład n = 8, s = 2 → 6 672; n z kalibracji G1-V15) [P4, 2026-11-22]; dawny szacunek ~6 200 treningów ≈ ~22 dni na RTX 3050 Ti [SZACUNEK; sposób wyboru liczby kontekstów → G1-O5, rozstrzygnięte 2026-11-22]. Warunki: wszystkie treningi źródła na **jednym** typie maszyny; sprzęt i wersje bibliotek udokumentowane; **f2 (czas) zależy od sprzętu** — baza f2 z tych treningów to transfer między sprzętami (NHB = V100), ~~opisać albo nie budować~~ budujemy i opisujemy (G1-T2, 2026-11-22). Ograniczenie: wycinek może przegapić krawędzie (`przewozniczek2022darkgray` §1) |

## Pytania z G0 D.7 (przeniesione do G1 2026-11-21; wszystkie rozstrzygnięte)

Pochodzenie: dawniej `v006-g0-domain-knowledge.md` D.7 (pytania do autora; usunięte stamtąd 2026-11-21 — jedynym
miejscem jest ten rejestr; kontekst każdego pytania: B.2, C.2 L4, C.3 raportu G0). Pytania „pełny porządek wartości” (= pytanie d) do M. Przewoźniczka, robocze
stanowisko: tak) i „zależności tylko przez szum” (wstępnie rozstrzyga siatka θ z G1-14: θ = 0 je zostawia, wyższe θ
odcina) nie są tu powtórzone.

| # | Pytanie | Stan |
|---|---|---|
| D7-1 | f1 na NHB z jednego seeda (domyślne API, B.2) czy ze średniej z 3 seedów jak FCNet (spójność vs porównywalność z v005) | **(a) — decyzja autora 2026-11-22:** f1 na NHB z seeda 222, jak v005 — ta sama instancja, baseline'y z `c674c91e` i front IGD+ ważne; szum jednego seeda = znane ograniczenie. (b) średnia z 3 seedów → `v007-ideas.md` (wymaga przeliczenia wszystkich ramion na NHB) |
| D7-2 | czy uruchamiamy L4 (JAHS) — koszt w C.2 | **(a) — decyzja autora 2026-11-21:** rozstrzygnięte przez G1-9 i G1-10 (baza liczona z danych, rotacja między zbiorami JAHS) — ~~pomiar na JAHS odbywa się w G3~~ → R2-P7, A4: po G6a; osobnego L4 teraz nie liczymy |
| D7-3 | czy w JAHS przyjmujemy dedukcje ze źródeł o innych sieciach (van Laarhoven, Chen, Hernández-García) bez potwierdzenia na danych | **(a) — decyzja autora 2026-11-21:** rozstrzygnięte przez G1-9 („baza jest liczona, literatura służy do kontroli”) — dedukcje nie wchodzą do bazy, tylko są porównywane z pomiarem |
| G0-6 | **eLyMPuS w v005 ocenia niepoprawne komórki** (0,2–1,9 % ewaluacji; `v006-g0-elympus-report.md` §6, `v006-g0-options.md` F-8). Zdanie Setup „Cells without a path from input to output are rejected for every method” jest dla P3-eLyMPuS nieprawdziwe; Q7 lekko zaniża P3-eLyMPuS. (i) tekst o v005: A — poprawka zdania w Setup + zdanie w Limitations; B — A + wpis w `notes/archive/v005/plans/v005-preregistration.md` §8 „Deviations”; (ii) kod v006 | **(i) B — decyzja autora 2026-11-21** (wykonane 2026-11-21: `chapters/setup/main.tex`, `chapters/limitations/main.tex`, `chapters/limitations/supplement_deviations.tex`, `v005-preregistration.md` §8.6); **(ii) A — decyzja autora 2026-11-21:** kod v006 poprawiony (`_compute` i `RecursiveLL` pomijają wartości dające niepoprawną komórkę, jak kanoniczne P3); V0 przeliczone na kodzie v006 (= θ = ∞ z G1-14); ~~do G2~~ → G1-O3 (rozstrzygnięte 2026-11-22): jak porównanie wartości traktuje wartość niepoprawną (propozycja: pominięta w porządku) |

## Sprawy z przeglądu plików G0 (2026-11-21; rozstrzygnięte)

| # | Sprawa | Stan |
|---|---|---|
| G0-A1 | Pytanie do M. Przewoźniczka: czy akceptacja na dominancji w FIHC (`v005/p3/fihc.py`, D-1) chroni przed problemem „middle” z FOGA'25 (zależności tylko w kombinacji celów); jeśli tak — własność W-… w karcie G2. Źródło: `v006-g0-literature.md` §7 (FOGA'25), §7.1. Nie weszło do maila a–d | **(c) — decyzja autora 2026-11-21:** (b) sami — w karcie G2 własność W-… z naszym argumentem (FIHC akceptuje ruch tylko przy dominacji, więc porównuje każdy cel osobno), oznaczona jako nasz wniosek; (a) potwierdzenie — pytanie do M. Przewoźniczka w następnym mailu (najpierw nasze stanowisko, potem pytanie o jego doświadczenie) Leniwa dominacja (G1-T1 pyt. 2, G1-V10) nie zmienia argumentu: ruch nadal wymaga dominacji, każdy cel porównywany osobno [P10, 2026-11-22]. |
| G0-A2 | Brak PDF: Whitley, Chicano, Goldman, *Gray Box Optimization for Mk Landscapes*, ECJ 2016 (`v006-g0-literature.md` §2, §6) — bez PDF nie cytujemy | **zamknięte 2026-11-21:** PDF ECJ 2016 niedostępny (dwa pliki w `notes/articles/todo/` okazały się innymi pracami); cytowanie zastąpione przez Whitley, GECCO'15 (`whitley2015mk`, PDF + Crossref) w `refs.bib`, `chapters/related_work/positioning.tex:16` i notatkach; wspiera definicję gray-box („the optimizer is given access to the set of M subfunctions”) |

## Tematy G1 (dopisane 2026-11-21; rozstrzygnięte 2026-11-22)

Źródła tematów: wiersz G1 w `v006-plan.md`; `v006-g0-elympus-report.md` §4; `v006-g0-options.md` T1–T10.

| # | Temat | Skąd | Stan |
|---|---|---|---|
| G1-T1 | **Mechanizm:** jak graf trafia do VIG i do linkage piramidy (kara +1 jak dziś / inna kara dla par niezależnych / bez wpływu na linkage — ablacja); leniwa dominacja („f2 najpierw”) | raport G0 §4.3–4.4; options T3 | **decyzja autora 2026-11-22:** pytanie 1 — **(a)** jak v005: zasiane krawędzie wchodzą przez `vig_known`, pozostałe pary +1 (droga iii); silniejsza kara dla niezależnych = `v007-ideas.md`. Pytanie 2 — **(b)** leniwa dominacja („f2 najpierw”: gdy pamięć f2 mówi „kandydat ściśle gorszy”, pytanie o f1 pomijane) we wszystkich wariantach v006 razem z V0; zysk mierzony licznikiem pominiętych ewaluacji, bez osobnego ramienia **→ pyt. 2 doprecyzowane w G1-V10 (2026-11-22).** |
| G1-T2 | **Dwa cele:** gdzie powstaje zysk (f1 vs f2); czy budujemy bazę dla f2 (czas zależy od sprzętu, G1-15) | raport G0 §4.3; options T1 | **(a) — decyzja autora 2026-11-22:** baza dla f1 i f2 na wszystkich przestrzeniach. Konsekwencje: f2 jako czas zależy od sprzętu — baza f2 dla NHB z treningów G1-15 (RunPod) to transfer między sprzętami (tablica NHB = V100) → opisać (G1-15); f2 na NB201 (energia) bez pomiaru szumu N |
| G1-T3 | **Warianty i kontrole:** pełna lista ramion (G1-5, K-2, G1-14 θ = ∞ = V0, G0-6), wersje zepsute (G1-8) z kosztem, oracle grafu / sufit zysku (options T4, G1-6) | raport G0 §4.6; options T4–T5 | **decyzja autora 2026-11-22:** pytanie 1 — **(a)** 4 ramiona główne: V0 (pusty graf, kod v006, = θ = ∞), KG (graf zależności przy θ*, drogi i + iii), NKG-zamknięty (pary nieznane = niezależne, bez weryfikacji), NKG-1/x (pary nieznane weryfikowane 1/x); bez wariantu łącznego; „pewny / hipoteza” dotyczy tylko NKG (z G1-4). Pytanie 2 — wersje zepsute (G1-8: słaby / zły / losowy) **tylko dla NKG-zamknięty** (3 ramiona) + **oracle** (graf zmierzony na instancji testowej, tylko jako miarka, G1-9) dla KG i NKG-zamknięty (2 ramiona). ~~Razem 9 ramion ≈ 18–45 h serwera [SZACUNEK z planu G7: 2–5 h na ramię]~~ → koszt: `plan:36` [R2-P2, 2026-11-23] **→ G1-V7, G1-V8, G1-V9 (2026-11-22).** **Zależne od a) i b)** (mail 2026-11-18) [P10, 2026-11-22]. |
| G1-T4 | **Przestrzenie i budżety** | options T7; plan G1 | **decyzja autora 2026-11-22:** przestrzenie ~~**(a)** wszystkie 9 z v005 (NHB-II-Plus zależy od bloku N, nie od toru G)~~ **zmienione 2026-11-22 (decyzja autora): 10 przestrzeni = 9 z v005 + NAS-HPO-Bench-II-Plus** — opis opcji (a) był mylący (decyzja E.4 już zapadła), a głównym powodem dodania NHB-II-Plus był właśnie tor G (`v006-carryover.md` E, pkt 4: „silne zależności architektura–trening — tam wiedza dziedzinowa dla eLyMPuS może mieć znaczenie”); ~~ramiona G: 10 × 4 × 30 = 1 200 runów na ramię~~ → 10 × 60 = 600, tylko b = 350 (G1-V3, V11) [R2-P3, 2026-11-23]; budżety **(a)** 50, 100, 200, 350 jak v005 **→ budżety jako prefiksy runu b = 350: G1-V3 (2026-11-22).** |
| G1-T5 | **F1** | plan G1 | **(a) — decyzja autora 2026-11-22:** usunięte z tematów G1 — F1 (audyt v005, bramka kwantylowa P3Net-gate) rozstrzygnięte w `v006-plan.md` E.1, wykonanie w bloku Q; w G6 jako „decyzja F1” |
| G1-T6 | **Ochrona przed wyciekiem z benchmarku testowego** (częściowo: G1-9, G1-10, G1-14 P3) | raport G0 §4.5; options T6 | **(b) — decyzja autora 2026-11-22:** zasada „żadna wartość z instancji testowej nie wpływa na bazę ani na θ” (G1-9, G1-10, G1-14 P3) jako własność W-… z testem pochodzenia każdego wpisu bazy **+ jawna lista źródło → cel dla każdej przestrzeni** (np. NHB ← CIFAR-100, G1-15; źródło dla NB201 → G1-O6) ~~Rozszerzenie — decyzja autora 2026-11-22 (walidacja): „żadna wartość z instancji testowej nie wpływa na bazę, na θ ani na projekt analizy (miara, hipoteza, plan warunkowy)”; obowiązuje od 2026-11-22 — wcześniejszy wpływ rekordów `c674c91e` na projekt ujawniony w prerejestracji (P11 z pliku napraw), nie jest naruszeniem.~~ **Zawężone — decyzja autora 2026-11-22 (kolizja z G1-V2):** baza wiedzy i q: żadnej wartości z instancji docelowej. Projekt analizy: nowe spojrzenia na instancje docelowe zabronione; rekordy v005 tylko z zamkniętej, ujawnionej listy (P11, niżej w tym wierszu), jako stałe ustalone przed runami, na seedach rozłącznych z testowymi. Podstawa: cele z danych algorytmu referencyjnego (~~Hansen i in., COCO, arXiv 1605.03560, s. 7 [SPR]~~ → Hansen i in., „COCO: Performance Assessment”, arXiv 1605.03560, s. 7 [SPR, `Hansen2016performance`] [R2-P19, 2026-11-23]); świeże seedy jako holdout (~~Nosek i in. 2018, s. 9 [SPR]~~ → Nosek i in. 2018, manuskrypt, s. 9 PDF-u (nadruk 8) [SPR, `nosek2018preregistration`], strona w PNAS NIESPRAWDZONA [R2-P19, 2026-11-23]); ~~oba wymagają PDF-u w `notes/articles` przed użyciem w tekście~~ → oba PDF-y w `notes/articles/methodology` [R2-P19, 2026-11-23]. **Ujawnienie do prerejestracji v006 i Limitations v006 (P11, 2026-11-22; ograniczenie projektu, nieusuwalne pomiarem):** pomiary G0 L1–L6 liczono na tablicach testowych (FCNet ×4, NHB, NB201 cifar10-valid); ~~wpłynęły na G1-7 (L6) i G1-O11 (L5)~~ → wpłynęły na G1-7 (L6), G1-13 i G1-O11 (L5), przez G1-O11 na G1-O13, a regułą odczytu „D ≤ N” słabiej na G1-O9. **L2 i L5 czytały tablicę NHB-II, będącą częścią danych surogatu NHB-II-Plus, więc ujawnienie dotyczy też tej instancji.** Raporty walidacyjne 2026-11-22 zawierają rachunki m1 (f2 JAHS) i m4 (rekordy `c674c91e`). Ich liczby nie wchodzą do żadnej decyzji v006. Wpływ jakościowy: m1 skierował uwagę na leniwą dominację (teza ma niezależny dowód z definicji f2), a m4 na zależność δ od modelu cenzury (dwa modele w Y, liczone na NB201 źródłowym) [R2-P12, 2026-11-23]. W v006 FCNet nie jest „outside the design loop” — zdanie `limitations/main.tex:22` dotyczy projektu P3Net v005. Decyzje projektu v006 oparte na rekordach `c674c91e` (seedy 62–91 = dane testowe v005; nie wyciek do ramion v006, które biegną na świeżych seedach, G1-V11): (1) przesłanka i moc: plan:11 / F-3 (Q7, 33/36), G1-V1 (|δ| ≤ 0,21 przy b ≤ 100); (2) G1-V2: cele @50 / @75 / @100 jako mediany kanonicznego P3 z tych rekordów (→ R4 S16, 2026-11-28: także @200 i @350, dla 9 przestrzeni i źródeł S w EX1, z hashem w G6a), wybór celu i horyzontu po cenzurze, liczba różnych wartości miary (137 vs 79); czułość na kontraście zastępczym (z −2,35 vs −1,83) liczona, ale nie jest podstawą wyboru; (3) G1-V3: własność prefiksu (1 620/1 620) → jeden run b = 350; (4) G1-V10: liczba wywołań FIHC (9/540) → brak ramienia V0-wiernego; (5) G1-V19: udziały iteracji i RLL, górne granice δ, wybór opcji (iii″), symulacja mocy TOST na rozkładzie miary V0 (wybór m = 0,147 jako marginesu głównego); hipoteza zastępcza przy (b-1) (horyzont 350, cele @100 / @200 / @350); (6) G0-6: 0,2–1,9 % ewaluacji niepoprawnych komórek → poprawka kodu v006; (7) raport G0 §3 i F-2: liczby ukończonych wywołań FIHC → „zysk musi powstać w 1. wywołaniu FIHC”, motywacja drogi (ii) / NKG (G1-1, G1-5). (8) [dopisek 2026-11-28, recenzja 3C C-11] literatura z wynikami na instancjach docelowych NHB i FCNet użyta w G1-13 (Hirose 2021 §4.1–4.3, Klein i Hutter 2019 §4.3) oraz F-6 (graf f2 JAHS pusty — własność definicji f2, F-5); fronty i granice HV v005 jako infrastruktura miary. Tylko do kosztu, bez wpływu na wnioskowanie: P4, G1-V5, G1-V9, G1-V17, G1-V18, G1-14 (Koszt). |
| G1-T7 | **Miary** (logowane od pierwszego runu, F8 / Z-4) | raport G0 §4.7; options T8 | **(c) — decyzja autora 2026-11-22:** główna miara oszczędności = budżet do celu (ewaluacje do osiągnięcia X % HV, jak cost-to-target v005); wspierająco HV / IGD+ przy stałym budżecie; miary mechanizmu z raportu G0 §4.7 logowane od pierwszego runu. Zamyka punkt „miara oszczędności ewaluacji” z G1-14 **→ miara główna G1-V2; miary mechanizmu dopisane 2026-11-22: ewaluacje oszczędzone przez leniwą dominację (G1-V10), trafność z pomiaru cieniowego (G1-V17), liczba ewaluacji RLL na run oraz źródło każdej ewaluacji (FIHC / RLL / mixing) i udział punktów frontu z RLL (G1-V19).** |
| G1-T8 | **T10 i nazwa grafu** w artykule (gray-box / dark gray-box / nowa) | options T10 | **(c) — decyzja autora 2026-11-22:** własna nazwa w duchu G1-11 (przeniesiona struktura zależności); w artykule nadmienić „partial VIG” (`przewozniczek2022darkgray` §1, jak w `v006-g0-domain-knowledge.md` A.3) jako odniesienie dla czytelnika |

## Sprawy ściągnięte z „do G2” (2026-11-22)

G2 = spisanie decyzji w kartach; decyzje projektowe muszą zapaść w G1 (inaczej rozstrzyga je implementujący — przyczyna
F1 z audytu v005).

| # | Sprawa | Skąd | Stan |
|---|---|---|---|
| G1-O1 | Gęstość siatki θ (ile wartości między θ = 0 a θ = ∞) | G1-14 | **(b) — decyzja autora 2026-11-22:** siatka θ po odsetku najsilniejszych par w każdej przestrzeni (q % krawędzi o największym D), 7–8 punktów z końcami q = 0 % (= θ = ∞, pusty graf) i ~~q = 100 % (= θ = 0, pełny graf)~~ → q = 100 % (= wszystkie pary z D > 0, G1-V6 (iv)) [R2-P5, 2026-11-23]; siatka zamrożona w prerejestracji (jak siatki MO-DSA / MO-PSA w v005). Oparcie: gęstość grafu jako „percentage of pairs marked as dependent” i „correct value of the threshold cannot be obtained from the DSM, without the knowledge of VIG” (`przewozniczek2026noisedpx` §2); „only the strongest dependencies” (`przewozniczek2025walsh` §1). Dopisek do G1-7: próg wyrażony jako odsetek par; liczba punktów — nasz wybór, bez źródła |
| G1-O2 | Liczba seedów deweloperskich do wyboru θ (P2) | G1-14 | **decyzja autora 2026-11-22:** **30 seedów z puli 1–60** (precedens: 30 seedów na rundę w v004 / v005 / E1; nigdy 62–121); ~~koszt ≈ 4,5 h CPU (G1-14)~~ → selekcja przy b = 100 ≈ 0,8 worker-h (G1-14) [R2-P4, 2026-11-23] |
| G1-O3 | Jak porównanie wartości w eLyMPuS (kod v006) traktuje wartość dającą niepoprawną komórkę (propozycja: pominięta w porządku) | G0-6 (ii) | **(a) — decyzja autora 2026-11-22:** wartość dająca niepoprawną komórkę = brak we wpisie, bez ewaluacji; porównania i weryfikacja porządku tylko na wartościach poprawnych; wpis z brakiem przy potrzebnej wartości = „nie trafia” (ewaluacja prawdziwa). Precedens: kanoniczne FIHC i mixing v005 (`p3/engine.py:90, 115, 136, 160`, decyzja #33); w literaturze eLyMPuS / LyMPuS brak (zmienne binarne, bez ograniczeń) **Zależne od d)** (porządek wartości) [P10, 2026-11-22]. |
| G1-O4 | Treningi G1-15 na RunPod: typ GPU, chmura (Community / Secure), kiedy liczyć wobec zasady „żadnego liczenia przed G6” | G1-15 | **decyzja autora 2026-11-22:** GPU — **RTX 4090**; ~~kiedy — **po G6** (zgodnie z planem: „żadnego liczenia przed G6”)~~ → R2-D4, A5; chmura — **Secure** (decyzja autora 2026-11-22; spójny czas treningu między podami, bo z tych treningów powstaje baza f2, G1-T2; sprzęt zapisany przy każdym treningu; pilotaż kilku treningów przed startem) |
| G1-O5 | Wycinek G1-15: ile kontekstów (ustawień pozostałych zmiennych) na parę i jak je losować — od tego zależy liczba treningów (~6 200 w szacunku) i koszt | G1-15 | **(a) + (ii) — decyzja autora 2026-11-22:** konteksty losowane jednostajnie z całej przestrzeni, stała liczba n; n z kalibracji na tablicach spoza instancji testowych (NB201 cifar100, ImageNet16-120: od jakiego n ranking siły par — top q % — się stabilizuje; ~~tanio, CPU, w G3~~ → R2-P7: tanio, CPU, przed G6a), wartość n do prerejestracji. Koszt: 417 treningów na kontekst i seed (pełne siatki 28 par przez punkt bazowy) [MÓJ RACHUNEK] → ~834 na kontekst przy 2 seedach. Oparcie: zależność sprawdzana na pojedynczych rozwiązaniach (`przewozniczek2022darkgray` §2); „every available context” przy małych instancjach (`przewozniczek2025walsh`); zastrzeżenie: silne interakcje głównie z dala od optimum (`pushak2022automl`) |
| G1-O6 | Źródło bazy dla NB201 (nasza przestrzeń: `cifar10-valid`): które zbiory tablic NB201 (cifar100, ImageNet16-120) i który protokół (12 vs 200 epok) | G1-T6 (b) | **(a) — decyzja autora 2026-11-22:** NB201 cifar100 + ImageNet16-120, 200 epok, ~~f1 = średnia z seedów (2–3 seedy)~~ → D na seedzie 777, N = 777 vs 888 (G1-V6 (v)) [R2-P6, 2026-11-23], f2 = energia HW-NAS-Bench na tym samym urządzeniu (pomiar osobno dla każdego zbioru, Li i in. 2021 §3); `cifar10` (te same obrazy co cel) i wersje 12-epokowe odrzucone. Zgodność struktury przy 200 epokach — ~~pomiar w G3, przed zamrożeniem~~ → R2-P7, R2-D18: przed G6a (bez wpisu do Limitations) |
| G1-O7 | Jak łączyć kilka źródeł w rotacji (G1-10: JAHS — 2 pozostałe zbiory, FCNet — 3, NB201 — 2 wg G1-O6): średnie D, minimum D (krawędź tylko, gdy silna we wszystkich źródłach — bliżej „zależności ogólnych dla rodziny”, G1-13) czy maksimum | G1-10, G1-13, G1-O6 | **(d) — decyzja autora 2026-11-22:** reguła zależna od wariantu — **KG:** siła pary = średnia D ze źródeł ~~(precedens: „averaging over all available models”, `hauschild2012previous` §4)~~ → (analogia: Hauschild i in. uśredniają statystykę Q_d po modelach, PDF s. 14; uśrednianie siły pary między źródłami = **nasza adaptacja**) [R2-P11, 2026-11-23]; **NKG-1/x:** para niezależna tylko, gdy słaba we wszystkich źródłach (decyduje maksimum D; „słaba” = max D ≤ N, G1-O9 B); **NKG-zamknięty:** G = top q\* par wg średniej D (q\* wybrane na NKG-zamkniętym, G1-V19), pozostałe pary niezależne (G1-O9 (i)) [P1, 2026-11-22] — z asymetrii kosztu błędu (fałszywa krawędź kosztuje tylko trafienia, LyMPuS Tw. 1; fałszywa niezależność daje błędne odpowiedzi; `v006-g0-literature.md` §5.2 [MÓJ WNIOSEK]; zgodne z G1-4). NHB: jedno źródło (G1-15), bez łączenia |

## Luki spójności z przeglądu rejestru (2026-11-22)

| # | Sprawa | Skąd | Stan |
|---|---|---|---|
| G1-O8 | Źródło (a) z G1-10 — graf odkryty przez eLyMPuS w runach na innym zbiorze tej samej przestrzeni: G1-10 deklaruje oba źródła (a) i (b), a lista ramion G1-T3 ma tylko KG z pomiaru. Dołożyć ramię „transfer z runów eLyMPuS” czy zmienić G1-10 | G1-10, G1-T3 | **(c) — decyzja autora 2026-11-22:** graf odkryty przez eLyMPuS jako **analiza, nie ramię**: końcowy VIG logowany w runach V0; grafy odkryte na zbiorach źródłowych porównywane z bazą z pomiaru (zgodność w duchu miary Fill, `przewozniczek2020dsmquality`); koszt ~0. Zastrzeżenie: przy b ≤ 350 V0 odkrywa mało krawędzi. G1-10 zaktualizowane |
| G1-O9 | Progi dla NKG: NKG-zamknięty — to samo θ* co KG czy strojone osobno; NKG-1/x — dwa progi (zależna powyżej θ_hi, niezależna poniżej θ_lo, pomiędzy nieznana): jak je ustalić; co znaczy „słaba” w G1-O7 | G1-14, G1-O1, G1-O7, G1-T3 | **(B) — decyzja autora 2026-11-22 (dla NKG-1/x):** θ_hi = θ* (jak KG); para niezależna, gdy max D ze źródeł ≤ N (reguła odczytu z `v006-g0-domain-knowledge.md` C.2: „D ≤ N — nieodróżnialne od szumu”); gdzie brak N (deterministyczny surogat JAHS, f2 na NB201) N = 0, czyli tylko D = 0; pomiędzy = nieznana. **Zależne od odpowiedzi M. Przewoźniczka na c)** (zakłada: błędy z szumu = koszt). **NKG-zamknięty — (i), decyzja autora 2026-11-22:** ten sam θ* co KG (G = KG przy θ*, pary bez krawędzi = niezależne; bez osobnego strojenia) **→ zmienione 2026-11-22 (G1-V19):** q\* wybierane na NKG-zamkniętym; KG, NKG-1/x (θ_hi), wersje zepsute i oracle używają tego q\*. |
| G1-O10 | Oracle (G1-T3): przy jakim q — tym samym co θ* czy przy własnym optimum na instancji testowej | G1-T3, G1-9 | **(a) — decyzja autora 2026-11-22:** oracle = baza mierzona tą samą procedurą na instancji docelowej, przy q* (dla KG i NKG-zamkniętego) — mierzy stratę na transferze (= „górna granica transferu” z G1-10 b); ramię-miarka, wyłączone z własności W-… z G1-T6. Graf pełny (pierwotny „sufit” z options T4) = punkt θ = 0 siatki, osobno niepotrzebny |
| G1-O11 | Wybór θ dla NHB: P3 z G1-14 wybiera θ, uruchamiając P3-eLyMPuS na zbiorach źródłowych; dla NHB jedyne źródło to wycinek CIFAR-100 (G1-15), nie pełna tablica — optymalizatora nie da się na nim uruchomić, a strojenie na NHB CIFAR-10 to dane testowe (G1-9, G1-T6). Skąd θ dla NHB (np. q przeniesione z innych przestrzeni) | G1-14, G1-15, G1-T6 | **(a) — decyzja autora 2026-11-22:** q dla NHB przeniesione z NB201 (ta sama rodzina komórek; podstawa: L5 przy 12 epokach, pary krawędź–krawędź; G1-13 — nasza interpretacja ⚠️); na NHB raport pełnej krzywej po siatce q (P4). **Do Limitations:** dla NHB q pochodzi z innej rodziny zbiorów, nie z rotacji — ograniczenie projektu, nieusuwalne pomiarem przed zamrożeniem |

## NAS-HPO-Bench-II-Plus w torze G (2026-11-22)

Fakty (Hirose i in. 2026, PDF w `notes/articles/NAS/`, §III, Table 2–3): ta sama komórka co NHB-II (6 krawędzi × 4
operacje); protokół „strictly followed” NHB-II (CIFAR-10, 12 i 200 epok, 3 seedy, V100); dane surogatu „combined … with the
existing NAS-HPO-Bench-II tabular dataset”; zmienne: LR (8 wartości, jak NHB-II), batch (6, jak NHB-II), weight decay (4),
flip (3), optymalizator (SGD / RMSprop / Adam), momentum (3; nieaktywne przy Adamie).

| # | Sprawa | Stan |
|---|---|---|
| G1-O12 | Źródło bazy dla NHB-II-Plus | **(A) — decyzja autora 2026-11-22:** pary wspólne z NHB-II (komórka–komórka, komórka–LR, komórka–batch, LR–batch; 28 par) z wycinka CIFAR-100 z G1-15 (ten sam protokół i te same wartości LR / batch); pary z nowymi HP (38 par: WD, flip, optymalizator, momentum) = **„nieznana”** (G1-3, G1-13) — eLyMPuS odkrywa je sam. Odrzucone: tablica NHB-II i surogat NHB-II-Plus (dane instancji testowej; NHB-II-Plus zawiera NHB-II, G1-T6); (B) źródła zewnętrzne — PD1, Crowded Valley, TaskSet to losowe przeszukiwanie, brak kontekstów do pomiaru D (sprawdzone 2026-11-22: PD1 CIFAR-100 — 0 grup z ustalonymi pozostałymi HP; Crowded Valley — 75 losowych konfiguracji na optymalizator, batch stały, bez WD; TaskSet — `sample_log_float`, tylko rodzina Adama). **Do Limitations — dlaczego nie (C) (własne treningi z protokołem NHB-II-Plus):** dodatkowe ~4 900 treningów przy n = 8 i 12 epokach (+307 na kontekst i seed; ~100–230 GPU-h, ~4–10 dni na RTX 4090, ~$90–205) [MÓJ RACHUNEK; czas treningu na 4090 niesprawdzony], ~16× więcej przy 200 epokach; brak publicznych danych w układzie siatki dla nowych HP. Skutek: na NHB-II-Plus baza obejmuje tylko pary wspólne z NHB-II **→ pary wspólne dla NKG „nieznana”: G1-V13 (2026-11-22).** |
| G1-O13 | θ dla NHB-II-Plus — brak rotacji (jeden zbiór); skąd q (jak G1-O11: przeniesione z NB201 / z NHB?) | **(a) = (b) — decyzja autora 2026-11-22:** q z NB201 (jak NHB, G1-O11), ~~**liczone od 28 zmierzonych par**~~ → R2-P20: liczone od P⁺ wśród 28 zmierzonych par (nie od 66) — baza dla par wspólnych = ta sama co dla NHB; na NHB-II-Plus raport pełnej krzywej po siatce q (P4). Do Limitations: jak O11 + „na NHB-II-Plus baza obejmuje tylko pary wspólne z NHB-II” (O12) |
| G1-O14 | Zmienne warunkowe w grafie i eLyMPuS: momentum nieaktywne przy Adamie — stan pary, porównanie wartości, wpisy pamięci, gdy zmienna nieaktywna | **(a) — decyzja autora 2026-11-22:** ~~kanonizacja w adapterze (przy Adamie momentum = stała wartość kanoniczna; **wymaganie wobec N-2**); w eLyMPuS ruch po momentum przy Adamie pomijany bez ewaluacji (jak wartość niepoprawna, G1-O3; precedens: kanoniczne FIHC, decyzja #33);~~ → R2-D14 para momentum–optymalizator = „zależna” z definicji przestrzeni (źródło dozwolone, raport G0 §4.5, jak F-6). W przeczytanej literaturze eLyMPuS / LyMPuS brak zmiennych warunkowych; w HPO obsługuje je model optymalizatora (SMAC3 §2, Optuna, Bag of Baselines) **→ G1-V14 (2026-11-22, decyzja N-2).** |
| G1-O15 | Funkcja celu f1 na NHB-II-Plus: 12 czy 200 epok (decyzja N-2 bloku N) — musi być zgodna z protokołem źródła (wycinek G1-15 = 12 epok); przy 200 epokach źródło G1-15 nie pasuje | **(a) — decyzja autora 2026-11-22:** f1 po **12 epokach** (jak NHB w v005; źródło G1-15 pasuje; dane NHB-II-Plus dla 12 epok gęstsze — przy 200 epokach siatka NHB-II tylko dla 100 architektur, §III.B; τ surogatu raportowane dla 12 epok, §IV). **Wymaganie wobec N-2**; jeśli N-2 wybierze 200 epok — G1-O12 i G1-O13 do ponownego otwarcia |

## Walidacja G1 (2026-11-22; ~~`v006-g1-review.md` → `v006-g1-validation-fixes.md` D1–D19~~ → `v006-g1-review-0.md` → `v006-g1-validation-fixes-0.md` D1–D19 [R2-P1, 2026-11-23], Rewizje 1–10)

Numer G1-Vn = decyzja Dn z pliku napraw; tam pełny kontekst, rachunki i dowody. Wszystkie: **decyzja autora 2026-11-22**.

| # | Sprawa | Stan |
|---|---|---|
| G1-V1 | Przesłanka i test główny (D1) | **(b):** przesłanka „czy przeniesiona struktura zmniejsza budżet do celu względem V0” (nie „ratuje”); ~~**warstwowy test rangowy van Elterena**~~ → A1 (warstwa = przestrzeń, jednostka = run); **60 seedów** na ramiona v006 (G1-V11), porównania z kanonicznym P3 na 30 rekordach v005; testy per komórka i spójność między rodzinami — eksploracyjnie / opisowo. Liczba hipotez potwierdzających i α → G1-V19 (bez Holma). Van Elteren — **wymaga PDF-u przed użyciem w tekście** (przy równej liczbie runów na warstwę wagi są równe, więc wybór wzoru wag nie zmienia wyniku) |
| G1-V2 | Miara główna (D2) | **(d):** trzy cele w horyzoncie 100 = mediany kanonicznego P3 v005 przy b = 50 / 75 / 100 w komórce (HV ≥ cel albo IGD+ ≤ cel); miara na run = **średnia trzech budżetów do celu**, brak celu = 101 (= 101 − pole pod ECDF runu na **liniowej** osi budżetu); horyzont 350 eksploracyjnie. Opis w tekście: „budżet do jakości kanonicznego P3 po 50, 75 i 100 ewaluacjach, uśredniony”, „w duchu ECDF z COCO” (COCO liczy pole na osi logarytmicznej ≈ średnia geometryczna — nie pisać „równoważne”). ECDF / COCO (`Hansen2016b`) — wymaga PDF-u ~~**[otwarte, przed G6; zapis 2026-11-22]**~~ → rozstrzygnięte: R3-PAR. Wpływ kary za brak celu na rangi (średnia z trzech celów; kara typu PAR, ~~Bartz-Beielstein i in. 2020, s. 22 [SPR]~~ → Bartz-Beielstein i in. 2020, arXiv 2007.03488, s. 22 [SPR, PDF w `notes/articles/methodology`]: „It penalizes unsuccessful runs with a multiple of the maximum allowed budget” [R2-P9, 2026-11-23]). Proponowane rozstrzygnięcie: 101 zostaje miarą główną, bo tylko wtedy miara = 101 − pole pod ECDF runu [MÓJ WNIOSEK]; w prerejestracji analiza wrażliwości z karą 200 (PAR2) i 1000 (PAR10), eksploracyjnie, z tych samych historii; zmiana znaku efektu H1 przy innej karze raportowana wprost. |
| G1-V3 | Budżety (D3) | **(a):** ramiona v006 tylko przy b = 350, wyniki przy 50 / 100 / 200 z prefiksu; W: „historia przy b = prefiks historii przy 350” (test na pilotażu każdego ramienia); komórek różnych budżetów nie łączyć w jednym teście |
| G1-V4 | Reguła wyboru θ\* (D4) | **(a):** q\* per cel rotacji (fold) = ~~argmin po siatce q (bez q = 100 %)~~ → R2-D2 mediany miary G1-V2 **na NKG-zamkniętym** (G1-V19), 30 seedów dev, uśredniona po zbiorach źródłowych foldu; remis → mniejsze q; q = 100 % tylko jako punkt krzywej P4; q\* różne między foldami — raportować. Koszt selekcji (ewaluacje, worker-h) raportowany jako część kosztu metody (Lindauer–Hutter BP12, s. 9–10 [SPR]) |
| G1-V5 | Zagnieżdżenie rotacji (D5) | **(a):** dla celu T i źródła S baza = źródła \ {S, T}; 20 konfiguracji (JAHS 3 × 2, FCNet 4 × 3, NB201 2); ~~selekcja **tylko na NKG-zamkniętym** przy b = 100 (≈ 0,8 worker-h)~~ → R2-D2, R2-D20, A11 (EX1); W: pochodzenie bazy w runach selekcji; do prerejestracji: skład bazy w selekcji (1–2 źródła) ≠ w teście (2–3). Precedens rotacji: Hauschild i in. 2012, 10-fold CV (s. 15 [SPR]; tam CV tylko dla bazy, próg jako krzywa — nasze (a) ostrzejsze) |
| G1-V6 | Siła pary D i próg q (D6) | (i) **D_rank** — **zależne od d)** (przy „nie” → D_argmin); (ii) **max symetryczne** z D(g←v), D(v←g); (iii) **średnia po parach wartości g**, N tą samą formułą; L1–L3 bez przeliczania, L5 powtórzone ~~w G3~~ → G1-L5R: po G7, eksploracyjnie, z tą definicją; ~~(iv) q per cel~~ → R2-P14: (iv) jedno q\* na fold, stosowane osobno do rankingu f1 i f2, ranking **tylko par z D > 0**, remis na progu → wszystkie pary z D ≥ D_progu; (v) **jedna replika dla D i N** (FCNet D na seedach 0, 1, N = A vs B; NB201 D na 777, N = 777 vs 888; wycinek NHB D na seedzie 1, N = 1 vs 2; JAHS N = 0). Reguła G1-O9 (B) **zależna od c)** |
| G1-V7 | Wersje zepsute (D7) | **(a):** od G przy q\*, per cel; **losowa** = tyle samo krawędzi losowanych jednostajnie; **słaba** = 10 % krawędzi zamienionych na niezależność + tyle samo niezależności na krawędzie; **zła** = 50 % zamian; gęstość stała; zepsucie per run z osobnego strumienia RNG (seed run + 10⁶), log zepsutych par. 10 % / 50 % — nasz wybór. Baluja 2002 „50 %” = kara na losowej połowie krawędzi spoza grafu (wiedza **niepełna**, [SPR]) — nie cytować jako precedensu zamian |
| G1-V8 | NKG na brzegach (D8) | (i) **(a):** w NKG reguła per zmienna ma pierwszeństwo przed regułą (1) OneOverX (G = ∅ ⇒ brak weryfikacji poza CheckCircuits; punkt q = 0 % = kontrola); (ii) **(a):** odkrycie krawędzi wbrew zadeklarowanej niezależności → krawędź dodana, para „zależna”, log „błąd wiedzy”; (ii)(c) → `v007-ideas.md`. **Zależne od a) i b)** |
| G1-V9 | Lista ramion (D9) | **(a):** ~~9 ramion bez zmian~~ → R2-D15: 12 ramion; przewidywanie „NKG-1/x ≈ KG dla f1” do prerejestracji, sprawdzone przed zamrożeniem liczbą par ≤ N na źródłach bazy (G3); krzywa P4 także dla NKG-zamkniętego, jej punkt q = 0 % = kontrola „bez weryfikacji, bez wiedzy” |
| G1-V10 | Leniwa dominacja a V0 (D10) | **(a):** f1 pomijane tylko, gdy odpowiedź o f2 pochodzi z pamięci bez weryfikacji; w wywołaniu weryfikowanym kolejność pytań jak v005; W: „w wywołaniu weryfikowanym historia identyczna jak bez leniwej dominacji”; ~~V0 przy b = 200 / 350 opisywać jako „eLyMPuS + leniwa dominacja”~~ → V0 = eLyMPuS v005 + pomijanie komórek niepoprawnych (G0-6) + pełny porządek (G1-V12) + leniwa dominacja (G1-V10). W prerejestracji: przesłanka Q7 dotyczy starego V0 [R2-P15, 2026-11-23]; rekordy `c674c91e` nie zastępują V0-wiernego. Efekt w NKG rozdzielany w przybliżeniu pierwszego rzędu logiem ewaluacji oszczędzonych na pominiętych `_compute` dla f1 (miara G1-T7) |
| G1-V11 | Seedy (D11) | **(a):** ramiona toru G na świeżych seedach **122–181**; porównania z rekordami v005 (62–91) niesparowane; Q-3 i N-5 bez zmian |
| G1-V12 | Wartość niepoprawna a porządek (D12) | **(a):** pełny porządek par wartości poprawnych, bez punktu odniesienia; wpisy o różnych zbiorach wartości poprawnych porównywane na części wspólnej. **Zależne od d)** (przy „nie” → odniesienie = pierwsza wartość poprawna) |
| G1-V13 | NHB-II-Plus: f2 i pary wspólne (D13) | (i) **(a):** f2 = czas treningu (surogat XGBoost, 12 epok), baza f2 z G1-15 — **wymaganie wobec N-2**; przy innym wyborze N-2 G1-O12 dla f2 do ponownego otwarcia; (ii) **(b):** pary wspólne na II-Plus tylko jako zależności (KG), dla NKG „nieznana”; ~~przewidywanie „NKG ≈ V0 na II-Plus” do prerejestracji~~ → R2-D3 |
| G1-V14 | Momentum przy Adamie (D14) | **Decyzja bloku N-2:** (c) dwie zmienne zgodne z benchmarkiem, duplikaty funkcjonalne liczone i raportowane~~; jeśli pilotaż N-4 pokaże duży odsetek duplikatów → (a) jedna zmienna „optymalizator × momentum” (wtedy G1-O14 do ponownego otwarcia); (b′) tylko po zmianie Z-7 dla N-5~~ → SP3, R2-D14 |
| G1-V15 | Kalibracja n (D15) | **(b):** tylko NB201 cifar100 / ImageNet16-120 (krawędź–krawędź), zgodnie z G1-O5 i G1-T6 (FCNet / JAHS to instancje docelowe); kryterium: Jaccard top q % ≥ 0,9 między n a 2n dla każdego q siatki (0,9 — nasz wybór); do prerejestracji: „brak par HP (LR / batch) w kalibracji” |
| G1-V16 | Procedura G1-6 i kontrola z literaturą (D16) | **(a):** 13 kroków rozpisane w G1 (wejście, wyjście, kto, kiedy); promotor przegląda **całą** tabelę par z wpisem z literatury; kappa na pełnym zbiorze (autor + promotor); test–retest autora tylko jako zapas |
| G1-V17 | Pomiar cieniowy (D17) | **(a):** ~~każda odpowiedź bez weryfikacji sprawdzana na tablicy / surogacie poza budżetem i cache~~ → R2-D11; log trafna / błędna; W: „historia z pomiarem cieniowym = bez niego”; wyłączenie JAHS rozważyć dopiero po pilotażu kosztu |
| G1-V18 | Baza na JAHS (D18) | **(a):** wycinek jak G1-O5: n losowych kontekstów × 713 zapytań (punkt bazowy + siatki 2D), n z G1-V15; G1-10 (b) dla JAHS = wycinek, nie pełna tablica; oracle na JAHS tak samo, na instancji docelowej |
| G1-V19 | Hipotezy a miejsce działania mechanizmu (D19) | **(iii″):** **H1** NKG-zamknięty vs V0 — przewaga, α = 0,05, miara G1-V2, horyzont 100, ~~test G1-V1 (jedyna hipoteza potwierdzająca)~~ → R2-D1, A1. **Osobne pytanie (jak Q3 v005):** KG vs V0 — równoważność, procedura łączna TOST: δ zbiorcze = średnia δ Cliffa z przestrzeni (równe wagi, dodatnie = KG szybszy); ~~90 % warstwowy bootstrap percentylowy (4 000 powtórzeń)~~ → TOST; werdykt jak v005 (`tests.py:65-66`: equivalent ma pierwszeństwo, different gdy CI wyklucza 0, inaczej inconclusive); **m = 0,147 główne, m = 0,33 obok** (odstępstwo od v005 do prerejestracji); per przestrzeń eksploracyjnie. Interpretacja werdyktów i tabela 2 × 4 (H1 × werdykt KG) — z pliku napraw §D19 (Rewizje 9–10) **do prerejestracji przed runami**. KG przy horyzoncie 350 — eksploracyjnie. Do Limitations: zdanie o mechanicznej równoważności (jak v005 `limitations/main.tex:45`). **Kierunek θ\*:** q\* wybierane na NKG-zamkniętym; KG, NKG-1/x (θ_hi), wersje zepsute i oracle biorą to q\*. ~~Romano 2006 — wymaga PDF-u (dotyczy też `setup/main.tex:77`).~~ → Romano i in. 2006: PDF w `notes/articles/methodology`, zdanie w `chapters/setup/main.tex:77-79` poprawione (R3-ROM). **Zależne od b)** (b-1 → przeprojektowanie NKG). ~~**Otwarte (osobna decyzja):** plan warunkowy przy (b-1) przed G6 (D19 (i) z miarą @100 / @200 / @350, horyzont 350, selekcja na KG) i pilotaż s na konfiguracjach G1-V5 (≈ 1,1 worker-h)~~ → Plan (b-1), EX4 ~~**[otwarte, przed G6; zapis 2026-11-22]**~~ → rozstrzygnięte: R2-D10 (Y jako przedział, m = 0,147 bez zaostrzania). Uzasadnienie praktyczne marginesu: m = 0,147 to konwencja. Oszczędność r = 10 % daje δ ≈ 0,09 (symulacja D19), czyli mieści się w marginesie, więc „equivalent” nie wyklucza oszczędności rzędu 10 %. Proponowane rozstrzygnięcie: przed G6 policzyć Y (oszczędność budżetu do celu odpowiadającą δ = 0,147) na runach selekcji z instancji źródłowych (G1-V5), zapisać założenie przeniesienia Y ze źródeł na cele; w tekście „KG nie oszczędza więcej niż Y %”; zaostrzenie m — decyzja autora po poznaniu Y. |

## Procedura G1-6 — 13 kroków rozpisane (G1-V16; decyzja autora 2026-11-22)

Treść z decyzji w rejestrze; **[otwarte]** = brak decyzji.

| # | Krok | Wejście | Wyjście | Kto | Kiedy |
|---|---|---|---|---|---|
| 1 | Protokół przeglądu literatury | pytanie „które pary (per cel) literatura uznaje za zależne / niezależne”; źródła z `v006-g0-literature.md` | protokół: zapytania, bazy, kryteria włączenia (G2-D6: Claude pisze protokół i zapytania, autor uruchamia; G2-D7: kryteria; 2026-11-24) | autor (Claude pomaga) | G2; przed nim ponowne wyszukanie Scholar / DBLP |
| 2 | Reguły przełożenia | protokół (1); stany G1-3; G1-13 | reguły „tekst źródła → zależna / niezależna / brak źródła” (np. R1-e: porównanie najlepszych konfiguracji między zbiorami ≠ zależność) | autor, promotor zatwierdza; **zatwierdzone 2026-11-24: R-1–R-5 (G2-D8)** | G2 (karta) |
| 3 | Procedura pomiaru | źródła z tabeli „Źródło → cel”; D i N (G1-V6); n (G1-V15); wycinek JAHS (G1-V18); NHB (G1-15, G1-O5) | skrypt + D, N per para i cel, per źródło | Claude (kod), autor testów (W) | kod G4; pomiary CPU przed G6 (wyjątki P3, plan:25); treningi NHB po G6 (G1-O4) |
| 4 | Tabela par | wyniki (3) + wpisy literatury (1–2) | para × cel: D, N, stan z pomiaru, wpis literatury, ocena zgodne / sprzeczne / brak źródła | Claude zestawia | po (3) |
| 5 | Dwie osoby + kappa + promotor | tabela (4) | kodowanie „pomiar vs literatura” przez autora i promotora na całej tabeli; kappa (Kitchenham §6.2.3 dotyczy decyzji o włączeniu prac; użycie do kodowania „pomiar vs literatura” = **adaptacja**) [R2-P13, 2026-11-23]; rozstrzygnięte rozbieżności (G1-12, G1-V16); reguła: kappa przed dyskusją, nierozstrzygnięte = „brak źródła”, nigdy „niezależna” (G2-D5, 2026-11-24) | autor + promotor; Claude nie koduje | ~~przed G6~~ → R2-P22: między G6a a G6b |
| 6 | Bez wycieku | tabela „Źródło → cel”; ~~G1-T6 (z rozszerzeniem)~~ → G1-T6 (zawężone 2026-11-22) [R2-P8, 2026-11-23] | W: test pochodzenia każdego wpisu bazy i każdej konfiguracji selekcji | Claude (kod), autor testów | G3 / G4; sprawdzane w bramce G7 |
| 7 | Oracle grafu | procedura (3) na instancji docelowej, przy q\* (G1-O10) | baza oracle; ramię-miarka wyłączone z W | Claude | po G6 (poza wyjątkami P3) |
| 8 | Trafność bazy | runy | pomiar cieniowy (G1-V17), trafność na wywołaniach weryfikowanych, zgodność VIG z V0 z bazą (G1-O8, w duchu Fill) | Claude (analiza) | G7–G8 |
| 9 | Wersje zepsute | G przy q\* | losowa / słaba 10 % / zła 50 % zamian, per run (G1-V7) | Claude (kod) | G4; runy G7 |
| 10 | Analiza wrażliwości | siatka q | ~~krzywa P4 dla KG i NKG-zamkniętego (G1-V9)~~ → R2-P21: na II-Plus tylko dla KG; q\* per fold; NHB / II-Plus tylko krzywa (G1-O11, O13); TOST przy m = 0,33 obok 0,147 (G1-V19) | Claude | G8 |
| 11 | Zamrożenie + hash | baza, n, procedura, kod, siatka q, reguła q\* | hash w prerejestracji | autor | G6. ~~**[otwarte]** selekcja q\* przed G6 (q\* w hashu) czy po G6 (w hashu tylko reguła)~~ → R2-D4: między G6a i G6b |
| 12 | Koszt | logi | koszt budowy bazy (CPU pomiaru; 417 · n · s treningów GPU) i selekcji q\* (≈ 0,8 worker-h) w koszcie metody (Lindauer–Hutter BP12, BP13) | Claude | G8–G9 |
| 13 | Publikacja | wszystko wyżej | pliki bazy, skrypty pomiaru, tabela par z kodowaniem, kappa, hash | autor | G9 |

## Źródło → cel dla każdej przestrzeni (G1-T6; decyzja autora 2026-11-22)

Zebrane z G1-10, G1-15, G1-O6, G1-O11–O13, G1-V5, G1-V6, G1-V13, G1-V18.

| Cel (przestrzeń) | Źródło bazy f1 / f2 | Selekcja q\* (G1-V5) | Uwagi |
|---|---|---|---|
| JAHS cifar10 | JAHS colorectal + fashion, wycinek n × 713 zapytań (G1-V18) | S ∈ {colorectal, fashion}, baza z pozostałego | f2: D_rank = 0 dla 45/45 par (F-6) → graf f2 pusty |
| JAHS colorectal | JAHS cifar10 + fashion | S ∈ {cifar10, fashion} | jw. |
| JAHS fashion | JAHS cifar10 + colorectal | S ∈ {cifar10, colorectal} | jw. |
| FCNet protein / slice / naval / parkinsons | pozostałe 3 tablice FCNet; D na seedach 0–1, N = A vs B (G1-V6) | S = każde z 3 źródeł, baza z 2 pozostałych | 12 konfiguracji |
| NB201 cifar10-valid | NB201 cifar100 + ImageNet16-120, 200 epok; f1: D na seedzie 777, N = 777 vs 888; f2: energia HW-NAS-Bench per zbiór (G1-O6) | cifar100 ↔ ImageNet16-120, baza z 1 | `cifar10` i wersje 12-epokowe wykluczone |
| NHB (CIFAR-10) | wycinek CIFAR-100 (G1-15): 28 par, 12 epok, n kontekstów, s ≥ 2, RTX 4090; f2 = czas treningu z tych treningów (transfer V100 → 4090) | brak; q z NB201 (G1-O11) | tylko krzywa P4; Limitations: q z innej rodziny |
| NHB-II-Plus | pary wspólne (28) z wycinka G1-15; 38 par z nowymi HP „nieznana” (G1-O12); dla NKG pary wspólne „nieznana” (G1-V13) | brak; q z NB201, od 28 par (G1-O13) | przewidywanie NKG ≈ V0; f2 = czas treningu (wymaganie wobec N-2) |
| **Wykluczone wszędzie** | sam cel; NB201 `cifar10` (te same obrazy co cel); tablica NHB-II i surogat II-Plus | — | wyjątek: oracle (G1-O10), wyłączony z W |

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

  **Zakres FWER.** Nie wolno pisać, że (B) kontroluje FWER na poziomie 0,05 we wszystkich układach. W sprawdzonych układach (wspólne σ ∈ {1, 2}, ρ ≤ 0,95) mieści się w tolerancji O1 (≤ 0,060). Przy σ = 2 i ρ = 0,95 ~~ma realną inflację do **0,0580** (95 % CI [0,0548; 0,0612], R = 20 000).~~ → ma realną inflację: **0,0580** i **0,05985** w dwóch niezależnych przebiegach R = 20 000, łącznie ≈ **0,0589** (95 % CI [0,0566; 0,0612]) [R3-T]. Odrzuceń ze złym znakiem przy δ = 0,04, σ = 1: 0 na 24 000 zbiorów. Tabele mocy transferu (`f4:250-326`) są wyznaczone dla (A).

  **Zdanie do prerejestracji:** „In the checked synthetic configurations (common σ ∈ {1, 2} across strata, ρ ≤ 0.95, K = 9, n = 60), the familywise error of the gate-and-Holm procedure with the studentized permutation test stayed within the pre-specified tolerance of deviation O1 (≤ 0.060). It is not controlled at 0.05 in all configurations: at σ = 2 and ρ = 0.95 ~~the test shows a real inflation, 0.0580 (95% CI [0.0548, 0.0612], R = 20,000).~~ → the test shows a real inflation: 0.0580 and 0.05985 in two independent runs of R = 20,000 each, pooled ≈ 0.0589 (95% CI [0.0566, 0.0612]). The tolerance of 0.060 is our convention, set after inspecting synthetic results.”

  **Zdanie do Limitations:** „The studentized permutation test does not hold the nominal 5% familywise error everywhere. In synthetic checks it stayed within our tolerance of 0.060, but with unequal spread between arms (σ = 2) and very high pairing (ρ = 0.95) ~~the error rate was 0.0580 (95% CI [0.0548, 0.0612]).~~ → the error rate was 0.0580 and 0.05985 in two independent runs, pooled ≈ 0.0589 (95% CI [0.0566, 0.0612]). We did not check strata with different σ.”
- **W:** T, SE i z zgodne z rachunkiem bezpośrednim; rozmiar (B) przy σ = 1 i σ = 2; statystyka macierzowa = liczona wprost; SE\* od nowa; zamiany niezależne i deterministyczne; przypadki SE = 0; pełne 1 999 zamian; Φ_i całkowite, znaki na 3m; n_k < 2 zatrzymuje kontrast; para niepełna usuwa seed z obu ramion; bootstrap losuje te same indeksy dla obu ramion; (A) nie zmienia werdyktu.
- **Źródło:** decyzja autora; ad2 §1, ad3 §5, ad4 §3, ad5 §6. ~~Wzór wariancji: nasze wyprowadzenie. Konietschke i Pauly (2012), Munzel (1999): wymagają PDF-u.~~ → Wzór wariancji dla jednej warstwy: Konietschke i Pauly 2012, wzory 2.2–2.3; łączenie warstw: nasza adaptacja (R3-KP).
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy; przeprojektowanie NKG przy (b-1) zmienia ρ i σ ramion.

### A2. Zakres weryfikacji w NKG-1/x

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-V10, G1-T7.
- **Treść.** Opcja **(b)**. Flagi: v_c = `call` ∧ g ∈ U_c, gdzie U_c to zmienne z parą nieznaną dla celu c. Pominięcie f1: ¬v₁ ∧ ¬v₂, wpis f2 trafia i r2 < 0. Przy v₁ = v₂: kolejność v005. Przy v₁ ≠ v₂: cel weryfikowany przez `_pc_gen` z weryfikacją, drugi cel dostaje znak z właśnie policzonych wartości, bez RLL i bez nowego wpisu.

  **Log niezgodności** (czysty odczyt), klucz (przestrzeń, seed, ramię, cel): `reads`, `hits`, `mismatch` (znak z pamięci ≠ znak świeży), `decision` (znak z pamięci zmieniłby przyjęcie ruchu, wartość kontrfaktyczna). Raport podaje `mismatch / hits` razem z `hits`. Przy b ≤ 100 log był na syntetyku pusty z powodu harmonogramu, więc zero zdarzeń nie jest dowodem zgodności.
- **W:** świeży odczyt nie zwiększa liczby ewaluacji; drugi cel nie dostaje RLL ani wpisu; log nie zmienia historii, wpisów, VIG, RLL, budżetu ani stanu RNG; `mismatch ≤ hits ≤ reads`, `decision ≤ mismatch`; ramiona bez kroku v₁ ≠ v₂ mają `reads = 0`.
- **Źródło:** decyzja autora; f4 A2, ad1 §4. Dwucelowy zakres to nasza adaptacja.
- **Data:** 2026-11-23. **Zależność a–d:** b).
- **Po b-1 (2026-11-24):** traci przedmiot razem z NKG-1/x (Plan (b-1); `v006-g1-validation-fixes-4-addendum-5.md` §4.4). Wpis zostaje dla śladu; żadne ramię go nie używa.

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
- **Uzupełnia:** `rej:61, 98, 99, 159`, `plan:25`.
- **Treść.** Opcja **(a)**: bazy JAHS i FCNet liczone **po G6a**. Przed G6a tylko NB201 cifar100 i ImageNet16-120.
- **W:** manifest pomiaru ma czas późniejszy niż hash G6a; przed G6a skrypt odmawia odczytu JAHS i FCNet.
- **Źródło:** decyzja autora; f4 A4.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### A5. Pilotaż czasu GPU

- **Stan:** decyzja autora 2026-11-23; **moment zastąpiony przez R13-K (2026-12-01): po G6a, w G6.5**; reszta bez zmian.
- **Uzupełnia:** G1-O4, `plan:25`.
- **Treść.** Opcja **(a)**: ~~jawny wyjątek przed G6a~~ (→ R13-K), **8 treningów** na CIFAR-100, z kontekstów z osobnego strumienia, poza listą bazy. Odczytywany jest wyłącznie czas. Na wyjściu: łączny i średni czas oraz liczba awarii. Surowy log idzie do pliku objętego hashem. Wpływ na n wyłącznie przez regułę SP2. Ujawnienie: ~~sekcja „Pomiary projektowe przed G6a” w prerejestracji~~ (→ R13-K: opis procedury n), nie P11. Koszt ≈ 0,16–0,38 GPU-h [SZACUNEK].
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
- **Uzupełnia:** R2-D4, R2-D5, `plan:25`. Pozycja EX2 listy A11.
- **Treść.** Po G4, przed G6a. NB201 cifar100 i ImageNet16-120, seedy ~~31–60~~ → 31–45 (R5-A; ramiona po b-1 wg A11a), b = 100. Baza z drugiego źródła, policzona przy kalibracji G1-V15, poza bazami końcowymi. q ∈ {10, 30}, bez selekcji. Ramiona (8): V0, q = 0 oraz KG, NKG-zamknięty i graf losowy przy każdym q. 480 runów, ≈ 0,08–0,66 worker-h [SZACUNEK].

  **Estymand** θ_{c,q} = średnia z dwóch źródeł populacyjnego Spearmana miary dyskretnej dwóch ramion na tym samym seedzie, z midrangami i cenzurą. Kontrasty: H1, H2, H3, KG–V0.

  **Przedział:** tanh(atanh(θ̂) ± 1,645·SE\*), SE\* po ważnych replikacjach z 4 000, `default_rng([20261122, 730, id])`. Reguły brzegowe: n_S < 3, źródło bez wariancji, < 95 % ważnych replikacji albo SE\* = 0 dają „nieokreślone”; żadne źródło nie jest pomijane przy uśrednianiu; θ̂ = ±1 (oba źródła) daje status brzegowy, L = U = θ̂; replikacja |θ̂\*| ≥ 1 − 10⁻⁶ jest jawnie obcinana przed atanh.

  **Strefy** (najgorsza po q, A < nieokreślone < N < P < W): W: L ≥ 0,5, MDE (B) ≤ 0,080; P: L < 0,5 ≤ U, MDE (B) ≤ 0,102; N: 0 ≤ U < 0,5, MDE (B) ≤ 0,102; A: U < 0, stop do decyzji autora; nieokreślone jak N.

  **Raport dla autora:** strefa najgorsza po q dla każdego z 4 kontrastów, B̄\* = min po q z B̄(q) dla KG–V0 bez etykiety q, łączna liczba runów i awarii. Surowy log jest objęty hashem G6a i **zamknięty dla wszystkich, także dla autora, do G6b**. Pomiar niczego nie zmienia automatycznie. Ujawnienie: sekcja „Pomiary projektowe przed G6a”, nie P11.
- **W:** manifest tylko z dwóch źródeł NB201 i seedów 31–60; skrypt odmawia odczytu JAHS, FCNet, NHB i II-Plus; graf na S nie używa wartości z S; raport wg whitelisty; konfiguracja G6a bajtowo niezależna od wyniku; niezmienniczość raportu przy tych samych strefach i B̄\*; zamiana etykiet q nie zmienia raportu; przed G6b jedyną operacją na logu jest SHA-256; przypadki brzegowe θ̂ wg tabeli z ad3 §3.
- **Źródło:** decyzja autora; ad1 §2, ad2 §6–§8, ad3 §2–§3, ad5 §3.
- **Data:** 2026-11-23. **Zależność a–d:** przy (b-1) kontrasty wg planu (b-1).

### A11. Zamknięta lista wyjątków przed G6b

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** R2-D4, `plan:25`.
- **Treść.** **Żadnego ramienia G przed G6b** na prawdziwych instancjach benchmarków. Testy na krajobrazach syntetycznych nie wymagają pozycji z listy. Test uruchamiający ramię G na prawdziwej tablicy wymaga pozycji z listy, a dziś takiej nie ma. Test adaptera bez ramienia nie jest objęty zakazem. Zamknięta lista:
 **Tabela niżej zastąpiona po b-1 przez A11a (decyzja autora 2026-11-28).**
  | ID | Pozycja | Ramiona | Instancje | Seedy | b | Moment | Runy |
  |---|---|---|---|---|---|---|---|
  | ~~**EX1**~~ | ~~selekcja q wg G1-V4, z W(v) z R2-D4~~ | ~~NKG-zamknięty, graf losowy~~ | ~~źródła każdego foldu~~ | ~~1–30~~ | ~~100~~ | ~~między G6a i G6b~~ | ~~≤ 7 200~~ |
  | ~~**EX2**~~ | ~~pomiar A10~~ | ~~8 konfiguracji~~ | ~~NB201 cifar100, ImageNet16-120~~ | ~~31–60~~ | ~~100~~ | ~~po G4, przed G6a~~ | ~~480~~ |
  | ~~**EX3**~~ | ~~pilotaż Y~~ | ~~V0~~ | ~~NB201 cifar100, ImageNet16-120~~ | ~~31–60~~ | ~~100~~ | ~~przed G6a~~ | ~~60~~ |
  | ~~**EX4**~~ | ~~pilotaż s, **tylko gdy przed G6a b_class = b-1**~~ | ~~V0, KG, KG-losowy~~ | ~~NB201 cifar100, ImageNet16-120~~ | ~~31–60~~ | ~~350~~ | ~~po G4, przed G6a~~ | ~~0 albo 300~~ |
  | ~~**EX5**~~ | ~~pilotaż skryptów analiz, baza zastępcza~~ | ~~12 ramion~~ | ~~NB201 cifar100, ImageNet16-120~~ | ~~31–40~~ | ~~350~~ | ~~w G6a, przed hashem~~ | ~~≤ 240~~ |
  | ~~**EX6**~~ | ~~pilotaż kosztu, układ wewnętrzny foldu~~ | ~~10 ramion, bez oracle~~ | ~~JAHS jako źródło foldu~~ | ~~31–32~~ | ~~350~~ | ~~po selekcji, przed hashem G6b~~ | ~~≤ 60~~ |

  Manifest każdego przebiegu ma `item`, `arms`, `instances`, `seeds`, `stage`, hash kodu; dla EX1 i EX6 także `run_instance`, `base_source`, `fold_target`, a dla EX6 także `b`. Bez poprawnego `item` skrypt odmawia uruchomienia.

  **EX1:** przed G6b log tylko do pliku objętego hashem, na wyjściu wyłącznie q\*, q_r\* i liczba awarii.

  **EX5:** skrypty czytają rekordy EX5 wyłącznie po to, by zwrócić pass/fail i listę brakujących pól. Rekordy są dla ludzi zamknięte do G6b. **Zakaz otwierania logu A10 nie ma wyjątku.**

  **EX6:** run na zbiorze JAHS o indeksie i w porządku (cifar10, colorectal, fashion) używa bazy (i + 1) mod 3, a fold to (i + 2) mod 3. Graf powstaje wyłącznie z D i N bazy, q\*(T), q_r\*(T) i seeda; ramiona zepsute i losowe używają strumienia `seed + 10⁶`, kolejność f1, f2. Raport: `item`, `runs`, `failures`, `worker_seconds_total`, jedna suma czasu, 2 cyfry znaczące. Służy wyłącznie harmonogramowi G7. Koszt ≈ 0,33–1,09 worker-h [SZACUNEK].
- **W:** strażnik odmawia ramienia, instancji, seeda lub układu spoza pozycji; EX6: podmiana tablic instancji runu i celu foldu nie zmienia grafu; EX5: wyjście ma dokładnie `status` i `missing`, ścieżki poza EX5 są odrzucane, te same schematy dają bajtowo identyczne wyjście; konfiguracje G6a i G6b niezależne od wyników EX5 i EX6.
- **Źródło:** decyzja autora; ad3 §1, ad4 §1–§2 i §4.1, ad5 §3 i §5.
- **Data:** 2026-11-23. **Zależność a–d:** przy (b-1) ramiona wg planu (b-1).

### A11a. Zamknięta lista wyjątków przed G6b po b-1 (zastępuje tabelę A11)

- **Stan:** decyzja autora 2026-11-28 (recenzje 3B R3B-04, 3C C-04; synteza S4).
- **Zastępuje:** tabelę pozycji w A11 (ramiona, b, liczby runów sprzed b-1). Reszta A11 (zakaz ramion G przed G6b poza listą, manifest, zasady EX1 / EX5 / EX6, W) bez zmian.
- **Treść.**

  | ID | Pozycja | Ramiona | Instancje | Seedy | b | Moment | Runy |
  |---|---|---|---|---|---|---|---|
  | **EX1** | selekcja q\* (KG) i q_r\* (KG-losowy), D-G8 | KG, KG-losowy | źródła każdego foldu (T, S); baza ze źródeł \ {S, T} | 1–30 | 350 | między G6a i G6b | 20 konfiguracji × 6 q × 30 × 2 = 7 200 |
  | **EX2** | pomiar A10 po b-1 (karta grafu §13 pyt. 2) | V0; KG i KG-losowy przy q ∈ {10, 30} | NB201 cifar100, ImageNet16-120 | ~~31–60~~ → 31–45 (R5-A) | 100 | przed G6a | ~~5 × 2 × 30 = 300~~ → 5 × 2 × 15 = 150 (R5-A) |
  | **EX3** | pilotaż Y | V0 | jw. | ~~31–60~~ → 31–45 (R5-A) | 100 | przed G6a | ~~60~~ → 0 nowych: runy V0 z EX2 (R5-A) |
  | **EX4** | pilotaż s (b_class = b-1) | V0; KG i KG-losowy przy q ∈ {10, 30} | jw. | ~~31–60~~ → 46–60 (R5-A) | 350 | przed G6a | ~~300~~ → 150 (R5-A) |
  | **EX5** | pilotaż skryptów analiz, baza zastępcza | 7 ramion eLyMPuS + MO-LS | jw. | 31–40 | 350 | w G6a, przed hashem | 8 × 2 × 10 = 160 |
  | **EX6** | pilotaż kosztu, układ wewnętrzny foldu | 6 ramion bez oracle + MO-LS | JAHS jako źródło foldu | 31–32 | 350 | ~~po selekcji, przed hashem G6b~~ → przed G6a, baza sztuczna, q = 30 (R13-O) | 7 × 3 × 2 = 42 |

  Liczby runów [RACHUNEK]; siatka q z D-G7 (6 punktów, `transfer_q` grid). ~~Otwarte w partii 3 syntezy: EX2 i EX3 są prefiksami runów EX4 (te same seedy 31–60, C-12).~~ → ~~R4 S17 (2026-11-28): EX2 i EX3 liczone z prefiksów runów EX4, bez osobnych runów.~~ → R5-A (2026-11-28): osobne seedy, EX3 z runów V0 EX2.
- **W:** jak A11 (strażnik odmawia ramienia, instancji, seeda, b lub układu spoza pozycji A11a).
- **Źródło:** decyzja autora; Plan (b-1); karta grafu §13 pyt. 2; `ad5` §4.4.
- **Data:** 2026-11-28.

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
- **Uzupełnia:** R2-D4 krok 1, ~~`plan:114`~~ → `plan:75`.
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
- **Uzupełnia:** G1-O4, kroki 3, 5, 11, `plan:25, 35`.
- **Treść.** **G6a → treningi → G6b → G7.** G6a: hash kodu, procedur, siatki, reguły q\*, seedów, analiz, n, Y i celów NB201, logu EX2 i, przy b_class = b-1, logu EX4. G6b: hash baz, q\*, q_r\* i celów II-Plus. Kolejność:
  1. Przed G6a: CPU na NB201 cifar100 i ImageNet16-120 (kalibracja n, cele NB201, EX2, EX3, przy b_class = b-1 także EX4, zgodność f2 wg R2-D18), ~~pilotaż GPU A5~~ (→ po G6a, w G6.5: R13-K) i, jako jawny wyjątek, N-4.
  2. **G6a** (w nim EX5).
  3. Treningi G1-15 → baza NHB. Bazy JAHS, FCNet i NB201. **[od R13-K: kroki 3, 4 i 6 oraz A5 = etap G6.5]**
  4. Selekcja q\* i q_r\* na źródłach (EX1).
  5. ~~Pilotaż kosztu EX6.~~ → EX6 przed G6a (R13-O).
  6. Kanoniczne P3 na II-Plus → cele II-Plus.
  7. Kappa na pełnej tabeli, ~~sprawdzenie „NKG-1/x ≈ KG”~~ (traci przedmiot po b-1 — brak ramion NKG; decyzja autora 2026-11-28, A11a).
  8. **G6b** → G7.

  Kontrola G1-V9 i tabela kappa nie zmieniają żadnej decyzji projektu. Zmiana procedury po G6a jest odstępstwem.
- **W:** hash G6b zawiera hash G6a; ~~n w manifeście treningów = n z G6a~~ → n w manifeście treningów = wynik reguły n zamrożonej w G6a, zastosowanej do raportu A5 (R13-K); pierwszy run G7 jest późniejszy niż G6b; hash celów NB201 i Y jest w G6a; przed G6b skrypt selekcji zapisuje log tylko do pliku objętego hashem, a na wyjście podaje wyłącznie q\*, q_r\* i liczbę awarii.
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
- **Treść.** m = 0,147 główne, m = 0,33 tylko w suplemencie. Y jako przedział z dwóch modeli cenzury (A: skrócenie całej miary, B: skrócenie tylko osiągniętych celów), na runach V0 z NB201 cifar100 i ImageNet16-120, seedy ~~31–60~~ → 31–45 (runy V0 EX2, R5-A), przed G6a. Dla r na siatce co 1 pp: przekształć miarę V0, policz δ względem niezmienionych runów. **Reguła przekształcenia (decyzja autora 2026-11-28, runda G4d Q1-55):** r = k/100, k = 0…100; model A: m′_j = (100 − k)/100 · m_j dla każdego z trzech budżetów do celu (także 101); model B: tak samo tylko dla m_j ≤ 100, m_j = 101 bez zmian; **bez zaokrąglenia**, ułamki dokładne; δ = średnia po 2 warstwach δ_k = C / n_k² (A1 kroki 1–2), a = suma przekształcona, b = suma oryginalna; Y_model = najmniejsze k z δ ≥ 0,147 (porównanie dokładne), brak → „nieokreślone”. Skutek: przekształcone wartości nie remisują z oryginałem, więc Y jest nieco mniejsze niż przy zaokrągleniu w górę [MÓJ WNIOSEK]. Y = najmniejsze r z δ ≥ 0,147. Seed 20261122. Y wchodzi do hasha G6a i nie zmienia m. Tekst: „KG nie oszczędza więcej niż Y_min–Y_max %”.
- **W:** oba modele zwracają δ = 0 przy r = 0 i δ niemalejące z r.
- **Źródło:** decyzja autora; f4 R2-D10. ~~Romano 2006: wymaga PDF-u; progi to konwencja.~~ → Romano i in. 2006, s. 14–15, 17, 19 [SPR]; progi to konwencja (R3-ROM).
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R2-D11. Pomiar cieniowy

- **Stan:** decyzja autora 2026-11-23: opcja (b).
- **Zastępuje:** zakres JAHS w G1-V17.
- **Treść.** JAHS: każda odpowiedź bez weryfikacji w **pierwszych 100 ewaluacjach**, we wszystkich ramionach, także q = 0. Tablice: cały run. Koszt JAHS ≈ 2,7 worker-h [SZACUNEK].
- **W:** historia z pomiarem = historia bez niego; log zawiera liczbę odpowiedzi bez weryfikacji per ramię.
- **Źródło:** decyzja autora; f4 R2-D11.
- **Data:** 2026-11-23. **Zależność a–d:** c); ~~przy (b-1) do ponownego otwarcia.~~ → otwarte ponownie i rozstrzygnięte po b-1 (niżej).
- **Po b-1 (decyzja autora 2026-11-24).** JAHS: zostaje do 100 ewaluacji, trafność raportowana **opisowo**, z jawnym zastrzeżeniem, że nie obejmuje horyzontu H1′ (350); odrzucone: JAHS do 350 (≈ +6,8 worker-h [SZACUNEK]) i JAHS bez pomiaru. Tablice (NB201, FCNet, NHB): cały run. **II-Plus (luka w R2-D11 uzupełniona): cały run**, koszt mierzy pilotaż N-4 (NIESPRAWDZONE); odrzucone: do 100 jak JAHS, bez pomiaru. Miara trafności na całym horyzoncie H1′: 7 z 10 przestrzeni. Pomiar dotyczy odpowiedzi z pamięci bez weryfikacji w V0 i KG (harmonogram 1/x); NKG wypadło (Plan (b-1)).
- **W (dopisane 2026-11-24):** na II-Plus i tablicach log trafności obejmuje cały run; na JAHS tylko ewaluacje 1–100, z flagą zakresu w raporcie.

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

### R2-D20a. KG-losowy zawsze losowy (zastępuje część R2-D20)

- **Stan:** decyzja autora 2026-11-28 (recenzja 3B, R3B-01; synteza `review/v006-review-3-synthesis.md` S1).
- **Zastępuje:** zdanie R2-D20 „Gdy q_r\* = q\*, oba ramiona są identyczne i liczone raz” oraz W „przy q_r\* = q\* historia ramion jest identyczna”.
- **Treść.** KG-losowy **zawsze** losuje graf o k(q_r\*) krawędziach ze strumienia seed + 10⁶, także gdy q_r\* = q\*. Zdanie R2-D20 pochodziło z `f3` i `f4` (algorytm (a): „oba ramiona **losowe** są identyczne”) i dotyczyło dwóch ramion losowych („losowa” z G1-V7 przy q\* i losowy(q_r\*)); po Plan (b-1) zostało jedno ramię losowe, więc reguła „liczone raz” nie ma przedmiotu. Skrót w R2-D20 przeniesiony do karty grafu W-G12 został odczytany jako „KG-losowy = KG” (kod `arms.py:137`, test `test_arms.py:238-246`, claim C-V17) — błąd autora kart.
- **W:** przy q_r\* = q\* graf KG-losowego ma dokładnie k(q_r\*) krawędzi i pochodzi ze strumienia seed + 10⁶ (jak przy q_r\* ≠ q\*); na teście z ustalonym seedem jest różny od grafu KG.
- **Źródło:** decyzja autora; `f3` / `f4` R2-D20 algorytm (a); recenzja 3B R3B-01.
- **Data:** 2026-11-28.

### R2-D20b. H2′ na 10 warstwach (zastępuje zdanie R2-D20 o II-Plus)

- **Stan:** decyzja autora 2026-11-28 (recenzja 3B R3B-06; synteza S13).
- **Zastępuje:** zdanie R2-D20 „Na II-Plus H2 nie obowiązuje” (z czasów ramion NKG, R2-D3).
- **Treść.** H2′ (KG vs KG-losowy) ma **K = 10** warstw, z NAS-HPO-Bench-II-Plus — zgodnie z H1′, z Plan (b-1) (KG-losowy na II-Plus) i z rachunkiem FWER G2-D13 przy K = 10.
- **Data:** 2026-11-28.

### R4. Decyzje po recenzji 3, partia 3 (przed G6b)

- **Stan:** decyzje autora 2026-11-28 (synteza `review/v006-review-3-synthesis.md` S15–S21).
- **S15 (MDE H1′, recenzja 3B R3B-02):** MDE H1′ **przeliczone przed G6a** na modelu syntetycznym z trzema celami (@100 / @200 / @350, cel = mediana referencji) i podane także w ewaluacjach (surowa różnica). Job CPU, start na „uruchom”, koszt przed startem. Zastępuje założenie CENS = 0,108 z modelu h = 100 w G2-D13.
- **S16 (cele z v005, 3B R3B-08, 3C C-07):** cele @50, @75, @100, @200, @350 dla 9 przestrzeni v005 (także źródeł S w EX1) liczone skryptem z rekordów `c674c91e` (seedy 62–91, już w P11) i zapisane z hashem w G6a; poprawka P11 (2) i karty grafu D-G13.
- **S17 (EX2 / EX3 vs EX4, 3C C-12):** ~~EX2 i EX3 liczone **z prefiksów 100 ewaluacji runów EX4** (G1-V3); w prerejestracji: trzy pomiary nie są niezależne [WNIOSEK: pilotaże projektu, nie testy]. A11a: EX2, EX3 bez osobnych runów (−360).~~ → zastąpione przez R5-A (2026-11-28): osobne seedy EX2 / EX3 (31–45) i EX4 (46–60).
- **S18 (miara porównania z P3, 3C C-14):** porównania ramion v006 z kanonicznym P3 (rekordy v005, N-5) — **HV i IGD+ przy stałym budżecie** 100 / 200 / 350, opisowo; D-G12 tylko między ramionami v006.
- **S19 (seedy Q-3, 3C C-18):** Q-3 na 9 przestrzeniach v005 zostaje na seedach **62–91** (G1-V11 bez zmian) jako jawny wyjątek w `CLAUDE.md`; w prerejestracji ujawnienie, że pomysł bramki kwantylowej powstał po obejrzeniu wyników v005 (P3Net-gate) na tych seedach.
- **S20 (3C C-15–C-17):** seed i generator list kontekstów zapisane w G6a; c i σ w hashu (NB201 w G6a, pozostałe w G6b); run root `<commit>-<pozycja>` (np. `<commit>-ex1`); katalog bazy z hashem G6b, po G6b tylko do odczytu.
- **S21 (FWER testu (B), 3B R3B-10):** jedna konfiguracja syntetyczna z różnym σ w warstwach, w tym samym przebiegu co S15.
- **S22 (f2 na NB201, 3A F3; partia 4):** opcja **C**: zdanie w Methods / Setup („struktura f2 na NB201 jest wspólna dla zbiorów z definicji benchmarku; zgodność między źródłami: R2-D18”), Limitations po pomiarze R2-D18, **oraz eksploracyjne ramiona „KG-f1” (graf tylko dla f1) i „KG-f2” (graf tylko dla f2) na NB201 cifar10-valid**, seedy 122–181, b = 350: 2 × 60 = 120 runów poza rodziną H1′ / H2′, opisowo. Wchodzą do G4d (interfejs, testy, `v006.yaml`) i do prerejestracji; liczba runów głównych 4 620 → 4 740 [RACHUNEK] (C-V39 do zmiany).
- **S23 (komórki równoważne II-Plus, 3A F5):** odczyt **wyłącznie kolumn `cellcode_*`** z danych Zenodo (bez celów), na „uruchom”: czy dane uczące obejmują 4 096 kodów czy 1 011 reprezentantów; siódme ujawnione spojrzenie (lista w karcie N-1).
- **S23-A+ (decyzja autora 2026-11-30; zamyka [otwarte] po S23).** Dane uczące II-Plus mają 4 096 kodów komórek (S23);
  czy surogat daje komórkom równoważnym te same wartości: NIESPRAWDZONE. Decyzja: **adapter i `functional_key` bez zmian**
  (benchmark używany tak, jak go opublikowano; Q2-31 zostaje), opis w karcie N-1 i Limitations, **po G7 opisowo** porównanie
  wartości surogatu dla komórek równoważnych (miara i interpretacja w G6b; nie zmienia werdyktów; algorytm równoważności
  Hirose 2021 s. 5–6, kontrola 1 011 klas, skrypt z testem przed G7). Odrzucone: kanonizacja komórki (B), odczyt wartości
  surogatu przed G6b (C, sprzeczne z R2-D5), test potwierdzający bez surogatów. Konfrontacja z literaturą (po pytaniu
  autora; PDF-y w `notes/articles`): `g4/v006-g4-answers.md` runda 40.
- **S24 (źródła przeciwne, 3A §3a):** Pushak i Hoos 2022 oraz Thierens i Bosman 2012 → Related Work / Limitations i lista przed przeszukaniem Scholar / DBLP (etap C).
- **S25 (G1-13, 3A F7):** zastrzeżenie dopisane w wierszu G1-13.
- **S26 (opisy, 3A F8–F15, 3B R3B-07, R3B-09, 3C C-11):** poprawki w kartach i rejestrach z dopiskiem „poprawka opisowa 2026-11-28”; EX4 jako ekstrapolacja z dwóch źródeł NB201 przy q ∈ {10, 30} na 10 warstw — zdanie do prerejestracji; NATS-Bench na liście zaległości cytowań (`CLAUDE.md`).
- **Data:** 2026-11-28.

### R5. Sprzeczności po rundzie G4d (2026-11-28)

- **Stan:** decyzje autora 2026-11-28 (pytania autorów testów G4d; `g4/v006-g4-answers.md` runda 12).
- **R5-A (zastępuje R4 S17).** Sprzeczność: A11a (EX2 300, EX3 60 runów) i EX4 („Runów EX2 ani EX3 nie używamy ponownie”) vs S17 (prefiksy EX4). Decyzja: **osobne seedy, 15 / 15.** EX2: V0; KG i KG-losowy przy q ∈ {10, 30}; NB201 cifar100, ImageNet16-120; seedy **31–45**; b = 100; 5 × 2 × 15 = **150** runów. EX3 (Y): **z runów V0 EX2**, bez nowych runów (te same seedy i konfiguracja dają identyczne historie, G1-V3). EX4: te same ramiona i instancje, seedy **46–60**, b = 350, **150** runów. Wzór EX4: SE_d = √(średnia V · (n_EX4 / 60) / 10), n_EX4 = 15. Skutki [MÓJ RACHUNEK: SE ∝ 1/√n]: SE_p w EX4 ≈ √2 × większe niż przy n = 30, więc wyższa szansa wyniku „moc < 0,8” (KG eksploracyjny); A10 przy n_S = 15 — szersze przedziały ρ; Y na 15 seedach V0 na źródło. Zdanie EX4 o niewykorzystywaniu runów EX2 / EX3 i zdanie A10 o SHA-256 zostają (teraz spójne). Pilotaże EX2 / EX3 i EX4 są niezależne; EX3 i EX2 dzielą runy V0.
- **R5-B (uzupełnia Q-G4b-2).** Sprzeczność: A11a ma `oracle-KG` w EX5 (G6a), a moduł `p3net.v006.oracle` był zaplanowany po G6b; strażnik I-D2 odrzuca oracle-KG bez pliku oracle. Decyzja: **moduł oracle przed EX5.** Przed hashem G6b przyjmuje wyłącznie instancje nie-docelowe, instancje docelowe dopiero po G6b. Plik oracle w EX5 = D instancji runu (NB201 cifar100 / ImageNet16-120), już zmierzone jako baza innego foldu [MÓJ WNIOSEK: nie jest spojrzeniem na cel]. Uzasadnienie Q-G4b-2 (pomiar na celu = nowe spojrzenie) bez zmian. Osobna runda interfejs → testy → implementacja przed G6a.
- **R5-C.** Sprzeczność: karta D-G4c („z repliką zamiast zmiany kontekstu” — dosłownie dawne kb przypadków, które S7 uznało za błąd) vs I-D4 (funkcja szumu e = (f_rep1 − f_rep2)/√2 w procedurze D, C(kb, 2) przypadków, ten sam filtr). Decyzja: **karta wg I-D4** (poprawka opisowa). Syntetyk D-G4c (na „uruchom”) sprawdza udział par z D > 0 ≤ 5 % na addytywnej funkcji z szumem i wzrost c względem potrzeby [MÓJ WNIOSEK: e = para addytywna z zerowym efektem głównym, przypadek najostrożniejszy; niedowiedzione]. Założenie: szum niezależny między konfiguracjami.
- **W:** EX2 i EX4 na rozłącznych seedach; EX3 bez manifestu runu; `power_class` z jawnym n pilotażu; oracle przed G6b odmawia instancji docelowej.
- **Data:** 2026-11-28.

### R6. Ślady wskaźników i liczba wskaźników na przestrzeń (2026-11-28)

- **Stan:** decyzje autora 2026-11-28 (pytania autorów testów G4d-2, Q1-56, Q1-59; `g4/v006-g4-answers.md` runda 13).
- **R6-A (ślady HV / IGD+).** Fakt [SPR]: plik runu v006 nie zapisuje śladów wskaźników, tylko `"history"` (`run_experiment.py:457-458, 567`); kod v006 nie ma funkcji liczącej ślady z historii (`measures.py` przyjmuje gotowe ślady). Decyzja: **import z v005** — nowa funkcja `indicator_traces(history, space)` (`experiments/analysis_v006/traces.py`) woła `analysis_v005/metrics.py` i `analysis_v005/fronts.py` bez zmian; ta sama funkcja liczy cele z rekordów `c674c91e` (D-G13a) i miarę runów v006. Skutek: normalizacja v006 = v005 z konstrukcji (zamyka ryzyko NIESPRAWDZONE z rundy 12, Q1-51).
- **R6-B (jeden wskaźnik na przestrzeń; doprecyzowanie D-G12a).** Fakt [SPR `analysis_v005/spec.py:25-36`]: v005 definiuje jeden wskaźnik na przestrzeń — IGD+ (front oracle) dla FCNet ×4, NHB-II, NB201 cifar10-valid; HV (granice JAHS) dla JAHS ×3. II-Plus: HV wg U-2 (a) (granice f2 z karty N-1). Źródła NB201 cifar100 i ImageNet16-120: IGD+ z frontu z tablicy (wpis „Źródła NB201: … front IGD+ z tablicy”); fronty `oracle__…` tych instancji nie istnieją w `results/reference_fronts/` [SPR] — budowane procedurą K1 (`fronts.build_oracle`) przez nowy kod v006, instancje źródłowe [MÓJ WNIOSEK: bez wycieku]; koszt przed „uruchom”. Decyzja: **jeden wskaźnik na przestrzeń**; „policzalne” w D-G12a = zdefiniowane w v005 albo U-2; reguła „albo” w praktyce nie łączy dwóch wskaźników. Ujawnić w prerejestracji. Bez nowych stałych.
- **R6-C (fronty źródeł NB201; decyzja autora 2026-11-28, potwierdzenie planu).** Fronty IGD+ dla NB201 cifar100 i ImageNet16-120 buduje nowy skrypt v006 (I-D23, W-D20) zasadą K1 v005: ten sam substrat co runy (`NB201SourceSubstrate.query`), **`source_seed` czytany z konfiguracji przestrzeni źródłowej runów** (I2-16, otwarte), nie ze stałej skryptu; wynik w hashu G6a. Koszt runu [SZACUNEK z v005: 15 625 konfiguracji w 324 s]: ≈ 11 min, ≈ 0,2 worker-h; nie do pominięcia (bez frontu brak IGD+ i celów źródeł NB201 → EX1); start na „uruchom”.
- **W:** `indicator_traces` zwraca dokładnie jeden klucz (`"hv"` albo `"igd+"`) wg tabeli przestrzeni; przestrzeń spoza tabeli → `ValueError`; dla przestrzeni v005 wynik równy wartościom `analysis_v005` na tym samym rekordzie.
- **Data:** 2026-11-28.

### R7. Seed źródeł NB201 poza selekcją i lista metod planu N-5 (2026-11-28)

- **R7-A (I2-22; decyzja autora 2026-11-28).** Kontekst: §11.1 ustala `source_seed = null` (średnia po seedach 777 / 888)
  tylko dla runów selekcji, 777 dla D, 777 vs 888 dla N; pilotaże EX2 / EX4 / EX5, front I-D23 i kanoniczne P3 na
  źródłach (A8-I) nieustalone. Decyzja: **`null` we wszystkich runach na źródłach NB201 i we froncie** — jeden front
  na źródło, IGD+ pilotaży, selekcji i celów względem tej samej funkcji celu. D (777) i wzorzec D-G15a (888) bez zmian.
  Koszt frontów bez zmian (R6-C). **Ujawnienie do prerejestracji:** runy na średniej 777 / 888, D na jednej replice (777).
  Odrzucone: 777 dla pilotaży (dwa fronty na źródło, IGD+ pilotaży i selekcji nieporównywalny).
- **R7-B (I2-26; decyzja autora 2026-11-28).** Plan N-5 (`v006-nhb2plus-baselines.yaml`) = etapy v005 `main` (18 metod ×
  4 budżety), `gp` (2 × {50, 100}), `elympus` — **2 400 runów** [RACHUNEK implementującego I2: 2 160 + 120 + 120]; bez toru
  mf (II-Plus ma jedną wierność, W-H5), Vizier osobno (plan N-5). **Q-3 na II-Plus (A8-II) w osobnym planie**, który
  z konfiguracją ramienia Q-3 trafia do commitu przed N-4 (S14); wymaga osobnej rundy karta → testy → implementacja.
  Ryzyko: N-4 nie sprawdza wykonalności Q-3. Zastępuje liczbę „~3 000+” w planie N-5 (przekreślona).
- **W:** wszystkie konfiguracje źródeł NB201 mają `source_seed: null`; plan N-5 ma dokładnie 2 400 pozycji i nie zawiera
  Q-3 ani toru mf.
- **Data:** 2026-11-28.

### R8. Wejście testu (B) i TOST, siatka c, modele S15 / S21 i D-G4c (2026-11-28)

- **R8-A (błąd G4d; decyzja autora 2026-11-28).** Fakt [SPR]: `stats._pairs` rzutuje dane na `int64`
  (`implementation/lib/src/p3net/v006/stats.py:70`), także w `tost` (`stats.py:234`); miara główna (D-G12) = średnia
  trzech budżetów, wartości ułamkowe. Sprawdzenie [MÓJ RACHUNEK]: pary (100,4 / 100,6), (117,33 / 117,67),
  (120,67 / 119,33) ×3: δ Cliffa bez obcięcia = +0,111, `test_b` po obcięciu do `int64` = −0,111 (znak odwrócony,
  remisy z obcięcia). Decyzja: **do `test_b` i `tost` idzie
  suma trzech budżetów (3 × miara, liczba całkowita; rangi i δ Cliffa bez zmian); wartość niecałkowita → `ValueError`.**
  Surowa różnica raportowana na średniej (suma / 3). Runda: interfejs §13.16 → T1 → I1.
- **R8-B (siatka c; decyzja autora 2026-11-28).** Karta D-G4 / D-G4a nie podaje siatki c [SPR: brak w karcie
  i interfejsie]. Decyzja: **najpierw syntetyk D-G4c na siatce 0–8 co 0,25 (33 punkty); siatka prawdziwej kalibracji
  ~~[otwarte] — wybór autora po wyniku D-G4c~~** → R9-A (2026-11-29): 0–8 co 0,25, z warunkiem przy n = 32; przed kalibracją NB201. Do prerejestracji: decyzja po pilotażu na funkcji
  syntetycznej, bez danych instancji docelowych.
- **R8-C (model S15; decyzja autora 2026-11-28).** Trzy cele b ∈ {100, 200, 350}: log T_b = log b + s·L + τ·ε_b,
  T_b monotoniczne po b, obcięte na 351; siatka czułości **s ∈ {0,5; 1,0}, τ = 0,3**; ρ ∈ {0; 0,5; 0,7; 0,85; 0,95},
  σ_KG ∈ {1, 2}, δ ∈ {0,02; 0,03; 0,045; 0,06; 0,08; 0,10}, R = 1 000; MDE jako zakres. s, τ = założenia (nie oszacowania;
  oszacowanie z rekordów v005 = nowe spojrzenie, zakazane) → Limitations. S21: globalne H0, różne σ w warstwach,
  R = 10 000. Specyfikacja: `g6a/v006-g6a-helper-jobs-spec.md`.
- **R8-D (D-G4c; decyzje autora 2026-11-28).** R = **300** replikacji na poziom szumu, **σ_ε ∈ {0,1; 0,5; 1,0}** × odchylenie
  standardowe efektów addytywnych (900 replikacji). Reguła wyniku przed runem: „przechodzi” na poziomie szumu ⇔ górna
  granica 95 % przedziału bootstrapu (po replikacjach) odsetka par z D > 0 ≤ 0,05.
- **R8-E (błąd G4d; zapis na polecenie autora 2026-11-28).** Fakt [SPR, uruchomienie]: `pair_strength` na przestrzeni
  `nas_bench_201_genotype` (domeny = nazwy operacji, z `'none'`) z kontekstami z `context_lists` → `TypeError: tuple indices
  must be integers or slices, not str`. Przyczyna: dwa kodowania genotypu — przestrzeń NB201, `sample_uniform`
  (`context_lists`) i substrat (`NB201SourceSubstrate.query` → `arch_str(g)`) używają **wartości**; `graph._with`
  (`graph.py:126-141`) wstawia **indeksy**, a `p3net.v005.common.is_valid` (`common.py:40`) czyta indeksy. Testy na atrapach
  z domenami liczbowymi tego nie wykrywają. Skutek: pomiar bazy NB201, kalibracja c i syntetyk D-G4c zablokowane.
  `elympus.py:157, 247, 293`, `gate.py:159` też wołają `is_valid` v005 — NIESPRAWDZONE, czy runy dotyczy ten sam problem.
  Decyzja: **pomiar bazy działa w kodowaniu przestrzeni (wartości)**; interfejs §13.17; runda T1 (10) → I1 (3, rozszerzona),
  I1 sprawdza i zgłasza kodowanie w `elympus`, `gate` i adapterze.
- **R8-F (nazwa wyniku S21; decyzja autora 2026-11-30).** S21 w prerejestracji i w tekście nazywamy **„rozmiar testu (B)”**
  (błąd I rodzaju jednego kontrastu przy globalnym H0), nie FWER. Powód [MÓJ WNIOSEK z kodu
  `g6a/calc/s15_s21_power.py`, `s21_chunk`]: jeden test jednego kontrastu na zbiór danych. Uzupełnia R4 S21 i R8-C, treść
  ich bez zmian; wynik 0,0480 [0,0439; 0,0524] w `g6a/v006-g6a-helper-jobs-spec.md` §5. Zakaz zdania „kontroluje FWER na
  0,05 we wszystkich układach” (A1) bez zmian.
- **R8-G (surowa różnica przy MDE; decyzja autora 2026-11-30).** Przełożenie MDE H1′ na ewaluacje (R4 S15) raportujemy jako
  **różnicę median i różnicę średnich, bez wyróżniania głównej**, z zakresem po s. Wybór po obejrzeniu obu liczb
  (`g6a/calc/s15_mde_raw.json`), jawny; propozycja autora kart sprzed wyniku: różnica median jako główna. Wartości
  opisowe, MDE i decyzje bez zmian.
- **W:** `test_b` / `tost` odmawiają wartości niecałkowitej; skrypty analiz podają sumę; specyfikacja i reguła D-G4c
  zapisane przed runem; pomiar bazy na prawdziwym układzie NB201 (wartości) bez błędu.
- **Data:** 2026-11-28.

### R9. Siatka c, kalibracja n i rundy R9 / R10 (2026-11-29)

Zapis na polecenie autora „zapisz” (2026-11-29). Decyzje autora z AskUserQuestion 2026-11-29; szkic i uzasadnienia:
`g6a/v006-g6a-round-r9-draft.md`.

- **R9-A (siatka c; uzupełnia R8-B).** Wejście [SPR, `g6a/calc/dg4c_result_n8.json`, `dg4c_result_n16.json`]: D-G4c
  przy n = 8 i 16 przechodzi na wszystkich 3 poziomach σ_ε (górna granica bootstrapu 0,017–0,049 ≤ 0,05), „brak c”
  0 / 1 800 replikacji, c ∈ [3,5; 5,5], mediana 4,0–4,25. Decyzja: **siatka prawdziwej kalibracji c = 0; 0,25; …; 8
  (33 punkty, ta sama co D-G4c)**, dla każdej kalibracji c (NB201, FCNet, NHB / II-Plus przez c_A, kalibracja n).
  **Warunek:** jeśli n = 32 da w którejkolwiek replikacji c ≥ 7, decyzja wraca do autora przed promptami R9. Odrzucone:
  0–16 co 0,25 (zakres niesprawdzony; wysokie c po cichu zeruje krawędzie), 0–8 co 0,5, decyzja po n = 32.
  Do prerejestracji: siatka wybrana po pilotażu syntetycznym, bez danych instancji; założenie R5-C (szum niezależny
  między konfiguracjami) → przy c > 8 na prawdziwym szumie „brak c” i stop (D-G4a).
- **R9-B (siatka n; uzupełnia G1-V15).** **n ∈ {2, 4, 8, 16, 32}**, porównanie n vs 2n (2n ≤ 64); konteksty n =
  pierwsze n z listy 2n (jak SP2). n_kal = najmniejsze n siatki, przy którym przechodzą wszystkie porównania (2 źródła
  NB201 × 2 cele × 6 q `SELECTION_GRID`); brak n → stop do decyzji autora.
- **R9-C (D w kalibracji n).** **D z filtrem B, c i σ kalibrowane osobno dla każdego n** (777 vs 888 na kontekstach n).
  Odrzucone: D bez filtra (n niezależne od c). Skutek: kalibracja n po R9-A.
- **R9-D (puste P⁺).** Porównanie (źródło, cel, q) przechodzi tylko przy |P⁺_n| > 0, |P⁺_2n| > 0 i Jaccard ≥ 0,9;
  raport podaje |P⁺| obok J. Powód [SPR, `graph.py:473-482`, `analysis.py:136-137`]: `top_k_edges` rankuje tylko pary
  z D > 0, a Jaccard(∅, ∅) = 1,0 (I1-08) dałby trywialne przejście. Konwencja I1-08 zostaje dla walidacji filtra.
- **R9-E (brak c przy n).** Brak c dla danego n i źródła = **to n nie przechodzi**; stop tylko, gdy żadne n siatki nie
  przechodzi; brak c raportowany per n i źródło.
- **R9-F (zakres rund).** **Dwie rundy:** R9 = kalibracja n, sterownik pomiaru bazy (źródła NB201), cele NB201 na
  seedach 182–211 (A8-I; dziś `targets_from_traces` przyjmuje tylko 62–91 [SPR, `measure_base.py:139-140`]) — blokuje
  EX2 / EX4; R10 = moduł `p3net.v006.oracle` (R5-B, zamyka `OPEN I2-25`) — blokuje EX5. Skutek: dwa commity kodu,
  fronty NB201 do przebudowy po każdym (strażnik `check_front_for_hash`).
- **R9-G (c per cel; decyzja autora 2026-11-29, AskUserQuestion).** Fakt [SPR]: `measure_source` przyjmuje jedno c
  dla obu celów (`implementation/lib/src/p3net/v006/measure_base.py:87`), `calibrate_from_replicas` kalibruje jedną
  funkcję celu (`graph.py:256`); karta D-G4 tego nie rozstrzyga. Decyzja: **c_k kalibrowane na szumie celu k i stosowane
  wyłącznie do D_k** (jak σ_k), w pomiarze bazy i w kalibracji n; brak c dla któregokolwiek celu przy n → to n nie
  przechodzi (R9-E). Odrzucone: jedno c = max(c_0, c_1); jedno c z f1. Interfejs §13.19 I-D25.
- **R9-H (lista kontekstów bazy NB201; decyzja autora 2026-11-29, AskUserQuestion).** **Jedna lista
  `context_lists(space, 64, seed=6060)`, wspólna dla cifar100 i ImageNet16-120**; kalibracja n i baza biorą jej prefiksy
  (SP2). Seed 6060 = mój wybór, jawny; rozłączny z D-G4c (4 040 000 + r) i G2-D13 (2012–2014). Odrzucone: osobna lista
  per źródło (6060, 6061). Interfejs §13.19 (stałe `BASE_CONTEXT_SEED`, `N_CONTEXT_LIST`).
- **R9-I (W-H9; decyzja autora 2026-11-30, AskUserQuestion).** **W-H9 porównuje drzewo robocze z commitem `f6925d70b`**
  (zamknięcie v005) i obejmuje tylko pliki, które w nim istniały (6 katalogów, §13.21). Uzupełnia I2-14; zastępuje
  odpowiedź Q3-23 (dosłowny `git diff` względem HEAD). Powód: po commicie `f39a5b191` pliki v006 są śledzone (test czerwony
  przy każdej zmianie v006), a zatwierdzonej zmiany v005 test nie wykrywał. Różnica względem `f6925d70b` dziś pusta [SPR,
  `git diff --diff-filter=MD`, 2026-11-30]. Odrzucone: commit przed testem; zawężenie `git diff` względem HEAD. Baza
  `c674c91e` odpada: 14 plików `scripts`, 2 `substrates`, 2 `methods`, 3 `analysis_v005` zmienione od tamtej pory [SPR].
- **R9-B, wynik kalibracji 2026-11-30 (stop): `n_kal = None`.** Żadne n z {2, 4, 8, 16, 32} nie przechodzi; szczegóły i dwie
  przyczyny: `g4/v006-g4-answers.md` runda 40. ~~Zmiana reguły (c, n, próg Jaccarda) [otwarte] — decyzja autora; zmiana po
  wyniku = jawne odstępstwo.~~ → R11 (2026-11-30).
- **W:** siatka c w kodzie kalibracji = 33 punkty 0–8; n_kal najmniejsze spełniające R9-B–R9-E; konteksty n prefiksem
  listy 2n; puste P⁺ nie przechodzi; `c[k]` filtruje tylko D_k; lista kontekstów z seedem 6060 i długością 64.
- **Data:** 2026-11-29; R9-I 2026-11-30.

### R11. Filtr c i liczba kontekstów po stopie kalibracji (2026-11-30)

Decyzje autora z AskUserQuestion 2026-11-30 po wyniku kalibracji (`n_kal = None`) i diagnozie źródeł
(`g6a/calc/nb201_noise_diag.json`). **Odstępstwo:** reguły zmienione po obejrzeniu wyniku na źródłach NB201, przed G6a, bez
danych instancji docelowej; odrzucona reguła, jej wynik i diagnoza do prerejestracji.

- **R11-A (c; opcja C2; zastępuje U-4 (1), R9-A, R9-E; zmienia D-G4, D-G4a, D-G4c).** c = **kwantyl 0,99** wielkości |Δ| / (2σ)
  po przypadkach czystego szumu (e = (f_rep1 − f_rep2) / √2) ze zmianą znaku, zaokrąglony w górę do 0,25. Powód [SPR]: przy
  15 parach „≤ 5 % par z D > 0” oznacza 0 par (1/15 = 0,067 > 0,05), więc dawne c było maksimum z próby i rosło z liczbą
  kontekstów (m = 64: 8,5 / 17,75 wobec siatki do 8). Wartości przy m = 64: 3,33 → 3,5 (cifar100), 3,16 → 3,25
  (ImageNet16-120); przy wszystkich kontekstach nieliczone. **0,99 bez źródła, wybór po obejrzeniu danych.** Odrzucone: C1
  (siatka do 20), C2′ (kwantyl 0,95), C3 (maksimum permutacyjne), C4 (zgodność replik 777 / 888: wzorzec D-G15a).
- **R11-B (n; opcja N1; zastępuje G1-V15, R9-B, R9-C, R9-D; zmienia G1-O5, SP2, G1-V18, D-G10).** Na tablicach (NB201, FCNet)
  D i c ze **wszystkich** kontekstów (bez losowania, bez n_kal); JAHS n = **64**; NHB: n = n_bud, **stop, gdy n_bud < 4**
  (4 = wybór autora kart, zamiast ⌈n_kal / 2⌉), raport błędu grafu z bootstrapu po kontekstach. Powód [SPR]: przy 15 parach
  Jaccard ≥ 0,9 wymaga identycznych zbiorów; nawet 64 konteksty dają Jaccard 0,5 wobec wszystkich dla q = 5–20. Koszt FCNet
  NIESPRAWDZONY; n_bud ok. 4–10 [SZACUNEK z A5], bazy NHB i II-Plus mogą być niestabilne.
- **R11-C (reguła D-G4c przy C2; propozycja autora kart, zatwierdzona „zapisz”; zastępuje regułę wyniku R8-D).** „Przechodzi”
  na poziomie szumu ⇔ górna granica 95 % bootstrapu po replikacjach średniego D par ≤ **0,01**. Wyprowadzenie: 0,01 ×
  P(zmiana znaku) = 0,01 × ½ = 0,005 na kierunek; D pary = max z dwóch kierunków ≤ suma, więc E[D] ≤ 0,01 [MÓJ RACHUNEK;
  założenia: szum niezależny i symetryczny]. Kontrola mechanizmu, nie test jakości grafu.
- **W (do zapisania w §13.22):** c = kwantyl 0,99 (`linear`) po przypadkach obu kierunków wszystkich par; σ = 0 → c = 0;
  brak przypadków → c = 0; tablice: konteksty bez powtórzeń na parę; n_bud < 4 → stop.
- ~~**Otwarte (propozycje autora kart, do karty §13.22):** konteksty do c = te same co do D; FCNet: c per fold jak D-G4b / D-G4e;
  NHB i II-Plus: c_A (D-G4d bez zmian); `pair_strength` z kontekstami per para (zmiana kodu); D-G5 bez zmian; czas FCNet.~~ →
  R11-D–R11-J; czas FCNet wciąż NIESPRAWDZONY.
- **Osobno (nierozstrzygnięte):** q = 5, 10, 20 dają na NB201 ten sam graf (reguła min 3 krawędzi, D-G5).
- **Decyzje autora do §13.22 (2026-11-30; propozycje autora kart 1–7 na czacie):**
  - **R11-D:** c kalibrowane osobną funkcją; `measure_source` dalej przyjmuje `c: {0, 1}`. Powód: D-G4b, D-G4d, D-G4e (c z innego
    źródła niż mierzone). Pierwotna propozycja autora kart (c wewnątrz `measure_source`) była z nimi sprzeczna.
  - **R11-E:** stary kod kalibracji (`calibrate_c`, `calibrate_from_replicas`, `calibrate_n`) **usunąć**; rekomendacja autora kart
    była inna (zostawić dwie pierwsze). Skutek: dawne D-G4c i diagnoza odtwarzalne tylko z commitów `f39a5b191` / `3568b9627`.
  - **R11-F:** NHB n = n_bud bez limitu górnego.
  - **R11-G:** kwantyl po wszystkich parach razem, oba kierunki (nierówne wagi par na FCNet: do ujawnienia).
  - **R11-H:** konteksty: NB201 625 na parę, FCNet wszystkie, JAHS 64 (seed 6061), NHB n_bud (seed 6062); seedy = wybór autora kart
    zatwierdzony przez autora. FCNet: pomiar kosztu przed „uruchom”, > 3 h na źródło → powrót do autora.
  - **R11-I:** stop przy n_bud < 4, `count = 0`, `total_ms = 0`.
  - **R11-J:** wspólny rdzeń `_measure_core` wydzielony w tej samej rundzie co §13.22.
- **Data:** 2026-11-30.

### R12. Moduł oracle (R10) i Q-3 na II-Plus (2026-11-30)

Decyzje autora 2026-11-30 (karty decyzji na czacie).

- **R12-A (R10; opcja O1; uzupełnia R5-B, Q-G4b-2):** osobny moduł `p3net.v006.oracle` i osobny plik `oracle__<instancja>.json`
  z `"oracle": true`; wspólny rdzeń z `measure_source` (I-D34). Przed G6b tylko źródła NB201; po hashu G6b instancje docelowe;
  `cifar10` nigdy. Interfejs: §13.23. **Propozycje autora kart, niezatwierdzone osobno [otwarte]:** q = 30 w EX5 dla ramion z grafem
  (dziś `q_star = None`, EX5 poza `Q_GRID_OF`); n = 64 dla oracle na II-Plus (zamiast przykładowych 8, A7); repliki NHB-II i II-Plus.
- **R12-B (Q-3 na II-Plus; opcja P1; uzupełnia R7-B):** osobny plan, konfiguracja i adapter (120 runów: b = 50 / 100 / 200 / 350 ×
  seedy 62–91, run root `<commit>-q3`), w commicie przed N-4; plan N-5 bez zmian. Siatka 9 przestrzeni w osobnym planie; R3-Q3
  (koszt na źródłach NB201, seedy 31–33) przed N-4. Interfejs: §13.24. **Propozycje autora kart niezatwierdzone osobno [otwarte]:** nazwa
  metody `v006_p3net_gate_q`, kodek adaptera jak v005, jawny manifest R3-Q3.
- **R12-C (R10) i R12-D (Q-3), decyzje autora 2026-11-30** („zatwierdzam rekomendacje dla paragrafów 13.23 i 13.24”): treść i uzasadnienia
  w §13.23 i §13.24; zamykają [otwarte] z R12-A i R12-B. R12-C m.in.: `q_star = q_r_star = 30` w bazach pilotażowych (EX5), c oracle z szumu
  celu, konteksty i repliki na celach. R12-D: R3-Q3 = 6 runów, `exploration_collapse` nie jest awarią, kodek sprawdzony testami.
- **I1-18 (b), decyzja autora 2026-11-30:** pusta lista kontekstów pary → `ValueError` (§13.22).
- **R12-E (decyzje autora 2026-12-01, AskUserQuestion; pakiet R13):** odpowiedzi na Q1-77–Q1-80 i Q3-62–Q3-68 (§13.23 / §13.24 „Doprecyzowania R13”);
  wspólna instancja API NATS dla czterech substratów bazy NB201 (powód [SPR, pomiar]: 16,9 GB po przejściu tablicy jedną instancją; cztery
  przekroczyłyby 31,7 GB [MÓJ WNIOSEK]); pole `n_kal` usunięte z pliku bazy (I2-35).
- **R12-F (decyzje autora 2026-12-01, AskUserQuestion):** I2-36 (b) — liczniki bramki i przebieg α w rekordzie runu Q-3; I1-19 (b) — oracle II-Plus na
  podprzestrzeni 8 zmiennych (28 par). Treść: §13.24 / §13.23 („Doprecyzowania R13”).
- **Data:** 2026-11-30; R12-E, R12-F 2026-12-01.

### R13. Decyzje do rund kodu R14 i R16 oraz ustalenia (2026-12-01)

Decyzje autora z AskUserQuestion 2026-12-01 (chyba że oznaczono inaczej); szkice: `g6a/v006-g6a-round-r14-draft.md`, `g6a/v006-g6a-round-r15-r16-draft.md`.

- **R13-A (id strumienia A10):** jawna lista 0–3 (KG-V0 / 10, KG-V0 / 30, KG-KG-random / 10, KG-KG-random / 30). Uzupełnia A10.
- **R13-B (EX4, e_i):** koniec 2. wywołania FIHC w V0 = przed pierwszym zdarzeniem `mixing` / `init` / `oneoverx_call(call_no = 3)` po `oneoverx_call(call_no = 2)`; brak → 350. Uzupełnia EX4, aneks 5 §5.2.
- **R13-C (selekcja EX1):** identyczne grafy (hash) wykonywane raz, pozostałe q = kopia z `copied_from_q`; rekomendacja autora kart była inna („bez zmian”). Skutki: plan EX1 i strażnik 7 200 (R17).
- **R13-D (strefy A10, MDE):** strefa zależy tylko od L, U (aneks 2 §6.3); MDE nieliczone w kodzie. Ustalenie z tekstu rejestru (nie decyzja).
- **R13-E (treningi G1-15, R16):** podział 25 000 / 25 000 i augmentacja walidacji jak NHB-II; seedy 222 i 555; f2 = `total_trainval_time` (poprawka autora kart w rozmowie: wcześniejsza nazwa opcji
  „total_train_time” była błędna, substrat NHB-II woła API w trybie `valid`, `nashpobench2api/api.py:122-162`); pody uruchamia autor.
- **R13-F (I2-38 (a)):** ostatni krok bramki przed wyczerpaniem budżetu może nie mieć zdarzenia `cluster_step` (≤ 1 na run zakończony budżetem); zostaje, do ujawnienia. Zapisane na polecenie autora „zapisz”.
- **R13-I (pakiet R14, decyzje autora 2026-12-01, AskUserQuestion):** odpowiedzi na Q1-81–Q1-86 i Q3-69–Q3-74 w §13.25 („Doprecyzowania R14”); w tym
  poprawka autora kart: raport EX2 bez sumy SHA-256 (Q3-70).
- **R13-E, potwierdzenie (autor 2026-12-01, „ok”):** f2 treningów G1-15 = `total_trainval_time`.
- **R13-J (decyzje autora 2026-12-01):** I1-20 (`undetermined` → θ, L, U = None), I1-21 (Jaccard pustych zbiorów = 1,0); suma granic HV II-Plus liczona na
  treści z końcami LF (opcja A, wdrożenie w R15). Treść: §13.25 („Doprecyzowania R14”).
- **R13-K (etap G6.5; decyzja autora 2026-12-01, pomysł autora):** nowy etap **G6.5** między hashem G6a a hashem G6b: wszystko, co trzeba policzyć, żeby eksperymenty G7 mogły działać,
  a czego nie potrzebuje implementacja ani sprawdzenie. Efektem są tylko pliki z danymi; etap **nie zawiera implementacji, testów ani decyzji** i biegnie na maszynie docelowej.
  Pozycje: A5 i n_bud; treningi G1-15 i baza NHB; bazy JAHS i FCNet; składanie baz (także NB201); EX1; cele II-Plus. Lokalnie przed G6a: tylko poprawność implementacji
  (testy; dla treningów krótki smoke test na GPU laptopa, konfiguracje spoza list A5 i bazy, wyniki kasowane, nic z nich nie wchodzi do bazy ani do n).
  **Zastępuje:** moment A5 („przed G6a”, A5, R2-D4 krok 1). **Uzupełnia:** R2-D4 (kolejność G6a → … → G6b → G7 bez zmian), SP2 (reguła n i budżet 168 GPU-h w manifeście przed pierwszym
  treningiem A5 bez zmian). **Skutek:** G6a zamraża regułę n, nie wartość n; A5 przestaje być wyjątkiem przed G6a, więc jego wynik nie może wpłynąć na nic zamrożonego.
  **Warunek „bez decyzji”:** każde „stop do decyzji autora” w pozycjach G6.5 musi mieć regułę ustaloną przed G6a ~~**[otwarte]**~~ → reguły w R13-P: n_bud < 4 lub brak udanych treningów A5 (R11-I);
  FCNet > 3 h na źródło (R11-H); wyczerpanie listy kontekstów po awariach treningów (R2-D19). ~~**[Otwarte]** także: czy EX6 jest potrzebny (dyskusja 2026-12-01).~~ → R13-O.
  Zmiana kodu po G6a = jawne odstępstwo; poprawka środowiska maszyny bez zmiany kodu nie jest odstępstwem, ale jest opisana [MÓJ WNIOSEK].
- **R13-L (R14, część 2; decyzje autora 2026-12-01, AskUserQuestion):** I2-40–I2-45: losowanie bootstrapu jak wdrożono; h tylko KG-V0 i awarie na trójkę w logu (aneks 2 §8); nieczytelna
  kwarantanna po nazwie; run krótszy niż b wchodzi, cel = h + 1, liczba w zamkniętym logu; osobny `manifest_a11.json` sprawdzany przed startem (A11, „każdego przebiegu”); cele v005: inne metody
  pomijane bez otwierania. Padnięcie między logiem a raportem = stop i decyzja autora. Treść: §13.25 („Doprecyzowania R14, część 2”). Zastępuje Q3-73 / Q3-74 w tych punktach (R13-I).
- **R13-M (R16; decyzje autora 2026-12-01, AskUserQuestion):** formaty treningów (nazwy operacji; nazwa pliku; `status` / `attempts`); seed podziału CIFAR-100 6065; A5: plan i n na laptopie, czas zegarowy, 3 próby bez
  wymiany, zbieg z pierwszymi 64 kontekstami → następny; baza NHB: udział krawędzi pełnej listy, σ i c z pełnej listy, reguły wymian, po 28 par w obu bazach. Treść: §13.27 („Doprecyzowania R16”).
  Wybory autora kart bez źródła: 6064, 6065, 6066, próg 64. **Korzysta z:** R2-D19, SP2, A5, R11-B, R3-N6.
- **R13-N (c na NHB-II i II-Plus; decyzja autora 2026-12-01, AskUserQuestion):** c liczone z **własnych treningów G1-15** (repliki 222 i 555, lista kontekstów jak D, kwantyl 0,99, f1 i f2 osobno)
  zamiast c_A z NB201 cifar100. **Zastępuje** D-G4d w części NHB-II / II-Plus (karta grafu D-G4g) i wpis `c_from` I-D5. Powód: D-G4d uzasadniało c_A tylko „najbliższym zbiorem” [MÓJ WNIOSEK przyjęty przez autora];
  szum NHB może mieć inny kształt (12 epok, LR do 0,4); reguła zgodna z NB201 i FCNet (każda rodzina swoje c). Reguła zamrożona w G6a, wartość liczona w G6.5; bez dodatkowych treningów i bez instancji docelowej.
  Diagnostyka opisowa: zgodność grafu z c_NHB i z c_A. Ograniczenia: mało kontekstów (ok. 4–10 [SZACUNEK]); c i D z tych samych dwóch seedów (jak NB201, L6). Rekomendacja autora kart zgodna z wyborem.
- **R13-O (poprawka etapu G6.5 i kontrole „czy się nie wywala”; decyzja autora 2026-12-01: „wprowadź poprawki”):** w R13-K autor kart pomylił się: EX6 sprawdza, czy ramiona się nie wywalają na JAHS, więc nie może
  stać w G6.5 (po zamrożeniu kodu poprawka jest odstępstwem), a bazy JAHS i FCNet biegłyby tam po raz pierwszy. Ustalenia:
  (1) **zasada G6.5:** kod każdej pozycji był uruchomiony przed G6a, choćby na sztucznych danych; pozycja bez takiego sprawdzenia nie wchodzi;
  (2) **EX6 przed G6a** („EX6′”): 42 runy bez zmian (ramiona, instancje, seedy 31–32, b = 350), ale baza **sztuczna** (losowe siły, bez danych JAHS) i q\* = q_r\* = 30 (jak EX5, R12-C); raport 4 pola;
  rekordy objęte hashem G6a, wartości celów nie są czytane przez człowieka ani przez skrypty poza raportem. **Zastępuje** moment i bazę EX6 w A11, A11a, R2-D4 krok 5.
  Rzetelność: ramiona na instancjach JAHS przed G6a, do ujawnienia; precedens: N-4 na II-Plus (SP1); wynik nie wpływa na q, bazy, ramiona, hipotezy (R2-D5 bez zmian);
  (3) **test wszystkich ramion na przestrzeniach 10 instancji** ze sztuczną funkcją celu i bazą (W-D52), bez danych benchmarków;
  (4) **smoke adaptera i mostka** JAHS i II-Plus bez ramienia (A11: „Test adaptera bez ramienia nie jest objęty zakazem”), wynik tylko „działa / nie działa”, wartości nie są zapisywane ani wypisywane; uruchamia autor na serwerze;
  (5) **czas bazy FCNet** (R11-H, > 3 h → decyzja autora) mierzony na sztucznej tablicy tego samego rozmiaru **przed G6a**, nie w G6.5 (runda R17);
  (6) **G6.5 bez walidacji D-G15 / D-G16 i kappa** (opisowe, po EX1, przed G6b).
  Wybory autora kart bez źródła: strumienie 6067 (sztuczna baza EX6′) i 6068 (zapytania smoke).
- **R13-P (R17 i c własne na FCNet; decyzje autora 2026-12-01, „zatwierdzam szkic” i AskUserQuestion):** §13.29 zatwierdzony. **c własne na każdym źródle** (FCNet: szum połówek A vs B tego samego zbioru). **Zastępuje** D-G4b i D-G4e
  w części FCNet (karta D-G4h) i 22 wpisy `calibration_plan` (I-D5). Powód: zgodność z NB201 i NHB (R13-N); zakaz wartości z celu (D-G4b) nadal spełniony, bo T i S nie są źródłami swojej bazy.
  **Reguły „stop” dla G6.5 (zamykają [otwarte] w R13-K):** (1) n_bud < 4 albo 0 udanych treningów A5 → NHB-II i II-Plus bez ramion z grafem; test główny na 8 warstwach, te dwie przestrzenie raportowane jako niewykonane;
  (2) FCNet > 3 h na źródło (pomiar czasu na sztucznej tablicy przed G6a, I-D74) → 2 048 losowych kontekstów na parę (seed 6070) zamiast wszystkich; (3) koniec kontekstów zapasowych → liczba kontekstów = kompletne, minimum 4, inaczej jak (1).
  Reguły i liczby: wybory autora kart bez źródła. **Do zrobienia:** moc na 8 warstwach (S15 / S21 przy K = 8) liczona tylko, gdy reguła (1) zadziała; brak tej mocy ujawniany. Seedy 6069 (czas FCNet), 6070 (konteksty awaryjne).
  **EX1:** kopie runów identycznych grafów = osobne pliki z `copied_from_q` (R13-C).
- **R13-H (R15; decyzje autora 2026-12-01, AskUserQuestion):** wyniki analiz w `results/v006/analysis/`; runy Q-3 z `exploration_collapse` wchodzą do Q-4 bez zmian
  (odsetek i wrażliwość opisowo); EX5 przed hashem, błąd skryptu → poprawka i EX5 od nowa. §13.26.
- **R13-G (M. Przewoźniczek):** kodowanie tabeli par ustalone przez autora (2026-12-01: „uznaj to za zrobione/ustalone”); termin prowadzi autor, autor kart go nie śledzi.
- **Data:** 2026-12-01.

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

  **4 020 runów głównych** (7 × 9 × 60 + 4 × 60). Koszt netto ≈ +3,2 do +3,9 worker-h przed przeniesieniem EX4, a ≈ +3,4 do +4,2 względem toru bez (b-1) [SZACUNEK]. Tor G przy (b-1): ~~≈ 17,4–20,9 worker-h (do przeliczenia po U-4 (4) i U-5 (2), 2026-11-24).~~ → z ramieniem MO-LS (G2-D1, 2026-11-24): **4 620 runów głównych**, tor G ≈ 20,0–24,0 worker-h [SZACUNEK]; walidacja B i leave-one-source-out (G2-D2a, G2-D2b) to pomiary CPU, koszt podany przed startem. Przy wyniku EX4 „moc < 0,8” wynik KG jest eksploracyjny.

  **Odpowiedź po G6a:** jawne odstępstwo, obydwa wyniki. EX4 nie biegnie, a wynik KG jest eksploracyjny, chyba że autor przyjmie jawne odstępstwo także dla EX4. **(b-2):** zmienia tylko opis: NKG jest wariantem empirycznym, bez powołania na gwarancję z GECCO'26 §3.1.

  **Zmieniają się przy (b-1):** G1-V2, V4, V5, V7, V9, V13, V19, G1-8, G1-T3, R2-D1, D2, D3, D6, D7, D8, D10, D11, D12, D15, D20, D21, A1, A2, A3, A7, A8-I, A9, A10, A11, TOST, M1 (zakres wg ad5 §4.4 i ad6 §4). **Nie zmieniają się:** A4, A5, SP1, SP2, A8-II, R2-D4, D5, D9, D19.
- **W:** G6a zawiera `b_class` i datowany cytat; klasyfikacja ma czas niezależny od otwarcia logów; przy (b-1) lista siedmiu ramion i miara zgodne z tym wpisem; zepsucie grafu KG zachowuje gęstość i liczbę zamian; przy (b-2) konfiguracja bajtowo bez zmian.
- **Źródło:** decyzja autora; `f0:640-683`, f4:623, ad5 §4, ad6 §4.
- **Data:** 2026-11-23. **Zależność a–d:** **b)**.

### EX4. Pilotaż s

- **Stan:** decyzja autora 2026-11-23. Reguła 90 % (C3) to nasza stała, ustalona na danych syntetycznych.
- **Zastępuje:** fragment o pilotażu s w G1-V19 („na konfiguracjach G1-V5, ≈ 1,1 worker-h”).
- **Treść.** **Biegnie tylko wtedy, gdy przed G6a b_class = b-1.** Przy tak, b-2, „brak odpowiedzi” i odpowiedzi po G6a żaden run EX4 nie startuje, a strażnik manifestu odmawia. Przy (b-1) po G6a EX4 nie biegnie, a wynik KG jest eksploracyjny, chyba że autor przyjmie jawne odstępstwo.

  NB201 cifar100 i ImageNet16-120, seedy ~~31–60~~ → 46–60 (R5-A), b = 350, po G4 i przed G6a. Ramiona: V0, KG, KG-losowy; q ∈ {10, 30}, bez selekcji; baza z drugiego źródła. **0 albo ~~300~~ → 150 (R5-A) runów, ~~≈ 0,21~~ → ≈ 0,11 worker-h (połowa runów) w koszcie warunkowym** [SZACUNEK].

  Dla (S, q): e_i = koniec 2. wywołania FIHC w V0; D_i = max(M^V0_i − e_i, 0); **s = Σ(M^V0_i − M^KG_i) / ΣD_i**; s i s^los trafiają tylko do logu. Moc(q) = Φ((T_q − 1,282 · SE_p) / SE_d − 1,96), gdzie SE_p = √(ΣV) / 2, SE_d = √(średnia V · ~~(30/60)~~ → (n_EX4 / 60), n_EX4 = 15 (R5-A) / 10). SE_d = 0: „< 0,8”. **Wynik „moc ≥ 0,8”, gdy Moc(q) ≥ 0,8 dla obu q.**

  „Moc < 0,8” oznacza, że przy (b-1) wynik KG jest eksploracyjny, a w tekście: „nie wykazano mocy 0,8”. Runów EX2 ani EX3 nie używamy ponownie. Raport: `item`, `runs`, `failures`, `power_class`. Wartości per q i per źródło w logu zamkniętym dla wszystkich do G6b.
- **W:** manifest wg pozycji EX4 z datowanym b_class = b-1 wcześniejszym niż pierwszy run i hash G6a; przy innej klasie albo po G6a strażnik odmawia, poza (b-1) z zapisanym odstępstwem; graf na S bez wartości z S; skrypt nie otwiera logów A10, EX3 ani EX5; raport 4 pola; niezmienniczość przy tej samej klasie; log zamknięty do G6b; konfiguracja G6a bajtowo niezależna od klasy; s nieokreślone i SE_d = 0 dają „< 0,8”.
- **Źródło:** decyzja autora; `f0:680-683`, ad5 §5, ad6 §3.
- **Data:** 2026-11-23. **Zależność a–d:** b).

### G1-L5R. Powtórka L5 z G0

- **Stan:** decyzja autora 2026-11-23.
- **Zastępuje:** „powtórka L5” w `plan:25`. Ma pierwszeństwo przed zapisem „L5 powtórzone w G3 z tą definicją” w G1-V6 (iii), `rej:136`, oraz przed „Do powtórzenia w G3” w `v006-g0-domain-knowledge.md:508`. Oba te teksty są nieaktualne i pozostają bez zmian.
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
| R2-D16 | efekt w części rodzin; rekomendacja (a), `f4:637` | ~~przed G6~~ → rozstrzygnięte: R2-D16 (a) |
| R2-D17 | Z-7 i AST; rekomendacja (a), `f4:650` | ~~**blokuje G6**~~ → rozstrzygnięte: R2-D17 (a) |
| Pozostałe R2-Pn | poprawki porządkowe, `f4:151-178` | ~~przy zapisie albo przed G6~~ → wprowadzone, runda 3 |
| ~~Kodowanie „inactive”~~ | ~~jak surogat II-Plus koduje momentum przy Adamie: NIESPRAWDZONE~~ → poza G1: wymaganie wobec adaptera (R2-D14, W), rozstrzygane z kodu benchmarku w N-1 i N-2; stop do decyzji autora, jeśli kod nie definiuje stanu (2026-11-24) | ~~N-1, N-2~~ → plan N-1, N-2 |
| Para momentum–optymalizator | `rej:120` wymienia pary z momentum jako nieznane, `rej:122` tę parę jako zależną; czy krawędź wchodzi do P⁺ i k na II-Plus | ~~N-6, karta G2~~ → rozstrzygnięte: R3-N6 |
| N-3, zakresy celów | asercja czyta wartości celów II-Plus; propozycja: tylko pass/fail | ~~przed N-3~~ → rozstrzygnięte: R3-N3 |
| Koszt Q-3 | N-4 nie mierzy ramienia z bramką kwantylową | ~~przed Q-3~~ → rozstrzygnięte: R3-Q3 |
| PDF-y źródeł | Holm, van Elteren, Romano, Cliff, COCO, Nosek, Bartz-Beielstein, Konietschke i Pauly, Munzel | przed użyciem w tekście → ~~częściowo: R3-PDF~~ → komplet: R3-PDF, R3-KP, R3-SRC, R3-ROM |
| `limit_days`, `workers` | autor podaje przed N-4 | ~~przed N-4~~ → podane: R3-V |
| `budget_gpu_h` | autor podaje przed A5 | ~~przed A5~~ → podane: R3-V (168 GPU-h) |
| `b_class` | klasyfikacja odpowiedzi na pytanie b) | ~~przed G6a, jeśli odpowiedź nadejdzie~~ → rozstrzygnięte: b_class = b-1 (decyzja autora 2026-11-24, U-3a) |

## Walidacja G1, runda 3 (2026-11-23)

Domknięcie spraw otwartych po zamknięciu G1. Decyzje autora z 2026-11-23. **Wszystkie liczby z rachunków są syntetyczne.** Kopie plików sprzed tej rundy: `backup-2026-11-23b/`.

### R3-PAR. Kara za brak celu w mierze G1-V2

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-V2.
- **Treść.** Kara 101 zostaje miarą główną, bo tylko wtedy miara = 101 − pole pod ECDF runu [MÓJ WNIOSEK]. Analiza wrażliwości, eksploracyjna, z tych samych historii: kara 200 (PAR2) i 1000 (PAR10). Zmiana znaku efektu H1 przy innej karze jest raportowana wprost i nie zmienia werdyktu.
- **W:** miara główna używa 101; PAR2 i PAR10 powstają z tych samych historii, bez nowych ewaluacji; wynik wrażliwości nie zmienia werdyktu; zmiana znaku jest w raporcie.
- **Źródło:** decyzja autora; Bartz-Beielstein i in. 2020, arXiv 2007.03488, s. 22 [SPR].
- **Koszt:** 0 runów. **Zależność a–d:** nie zależy.

### R3-TXT. Zdania o przyczynie oszczędności

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** tabelę interpretacji 2 × 4 z G1-V19 i `v006-g1-validation-fixes-0.md`, który pozostaje bez zmian. Przy przenoszeniu do prerejestracji obowiązuje kolumna „Po”.
- **Powód.** Żaden test nie izoluje wyłączenia weryfikacji. NKG i V0 różnią się pakietem: graf, weryfikacja, leniwa dominacja i reguła „VIG pusty” (`f4:182`).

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

### R2-D16. Efekt w części rodzin

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** G1-V1.
- **Treść.** Opisowo, bez testów i p-value: δ z 90 % przedziałem bootstrap (4 000 powtórzeń, warstwowo, seedy losowane wspólnie dla obu ramion wg A1, seed 20261122) per rodzina (JAHS, FCNet, NB201, NHB) oraz po pominięciu każdej rodziny. Wniosek ograniczony do badanych przestrzeni.
- **W:** skrypt zwraca 4 + 4 estymaty i nie zwraca p-value.
- **Źródło:** decyzja autora; `f4` R2-D16. **Koszt:** 0 runów. **Zależność a–d:** nie zależy.

### R2-D17. Z-7 i ochrona kodu v005

- **Stan:** decyzja autora 2026-11-23: opcja (a).
- **Uzupełnia:** Z-7 i `CLAUDE.md` §4.
- **Treść.** Test W: AST modułów v005 bez docstringów = AST z `c674c91e`. Z-7 i `CLAUDE.md` mówią „zachowanie (AST) + commit” zamiast „bajty hashowane”. Prerejestracja ujawnia 2 pliki z różnicą w docstringu lub komentarzu oraz dodany `v005-e1.yaml`.
- **W:** test porównuje AST bez docstringów dla wszystkich modułów v005 i kończy się błędem przy różnicy. Stan z `f4` R2-D17: 24 pliki, 0 różnic AST; w tej rundzie nie uruchamiano ponownie.
- **Źródło:** decyzja autora; `f4` R2-D17. **Koszt:** minuty przy G3/G4. **Zależność a–d:** nie zależy.

### R2-Pn. Poprawki porządkowe

- **Stan:** decyzja autora 2026-11-23.
- **Treść.** Wprowadzone R2-P1–P6, P8–P13, P15, P16, P18 i P19, oznaczone w wierszach `[R2-Pn, 2026-11-23]`. R2-P17 w `plan:3` ma brzmienie aktualne: G1 zamknięte. R2-P7, P14 i P20–P22 weszły w rundzie 2.

### R3-N6. Para momentum–optymalizator na II-Plus

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** G1-O12, G1-O14, R2-D14, R2-P20.
- **Treść.** Para jest **krawędzią z definicji przestrzeni** we wszystkich ramionach z grafem na II-Plus. Nie wchodzi do P⁺ ani do k, nie jest losowana ani psuta. Pozostałe pary z nowymi HP zostają „nieznane”. To **przewaga informacyjna** ramion z grafem względem V0, ujawniana w karcie, prerejestracji i tekście.
- **W:** krawędź występuje w każdym ramieniu z grafem na II-Plus, nie występuje w V0; k liczone bez niej; zepsucie i losowanie jej nie dotyczą.
- **Źródło:** decyzja autora; Hirose i in. 2026, s. 4–5 (przez R2-D14). **Zależność:** pytanie 6 do M. Przewoźniczka, jak w R2-D14.

### R3-N3. Zakresy celów w N-3

- **Stan:** decyzja autora 2026-11-23.
- **Treść.** Asercja zakresów celów na II-Plus zwraca wyłącznie pass/fail, bez wartości celów na wyjściu i w logu.
- **W:** wyjście testu nie zawiera wartości celów; niepowodzenie zatrzymuje N-3 do decyzji autora.

### R3-Q3. Koszt ramienia z bramką

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** Q-2, Q-3.
- **Treść.** Koszt mierzymy po Q-2 na NB201 cifar100 i ImageNet16-120, seedy 31–33, zapisując wyłącznie czas i awarie. Ramię z bramką nie jest ramieniem G, więc pomiar nie wchodzi do listy EX1–EX6. Przed startem podajemy koszt.
- **W:** manifest ma tylko te instancje i seedy; raport nie zawiera wartości celów; wynik nie zmienia siatki Q-3.

### R3-V. Wartości dla pilotaży

- **Stan:** decyzja autora 2026-11-23.
- **Treść.** `limit_days` = **5**, `workers` = **6** (reguła SP1). ~~**`budget_gpu_h` [otwarte]:** autor poda, gdy będzie mieć dane albo gdy będzie niezbędny; reguła SP2 i pilotaż A5 pozostają bez zmian, a A5 nie startuje bez tej wartości.~~ → **`budget_gpu_h` = 168 GPU-h** (decyzja autora 2026-11-24: górny koszt 150 $ przy 0,89 $ za GPU-h, zaokrąglone w dół). Sprzęt: RunPod, RTX 4090, Secure (filtr Cloud type = Secure zastosowany; karta: 24 GB VRAM, 8 vCPU, 31 GB RAM, 0,89 $/h, 4 max), źródło: konsola RunPod, zrzuty z 2026-11-23 i 2026-11-24. Reguła SP2 i pilotaż A5 bez zmian; wartość trafia do manifestu przed pierwszym treningiem A5. Skutek [MÓJ RACHUNEK; czas treningu na 4090 NIESPRAWDZONY]: n_bud od 4 (przy 169 s na trening) do 9 (przy 73 s); n = 8 wymaga średniego czasu ≤ 91 s; przy n_kal = 8 stop do decyzji autora dopiero powyżej ≈ 181 s. Przy n < n_kal baza nie spełnia kryterium stabilności G1-V15 (ujawnienie, SP2). Budżet w GPU-h nie zmienia się z ceną, kwota w dolarach tak. Pilotaż w konfiguracji bazy, skrypt treningowy i szczegóły wdrożenia (liczba GPU w podzie, dysk, vCPU, CUDA) to implementacja, nie G1; wartości sprzętu zapisywane przy każdym treningu (G1-O4).

### R3-PDF. Źródła statystyczne

- **Stan na 2026-11-23.** W `notes/articles/methodology`: Bartz-Beielstein i in. 2020, Hansen i in. 2016 (COCO: Performance Assessment), Nosek i in. 2018 (manuskrypt), van Elteren (raport SP 68, wersja poprawiona).
- ~~**Nadal wymagają PDF-u:** Holm 1979 (DOI 10.2307/4615733), Romano i in. 2006, Cliff 1993 (DOI 10.1037/0033-2909.114.3.494), Konietschke i Pauly 2012 (DOI 10.1214/12-EJS714, otwarty dostęp, ale serwer zablokował pobranie automatyczne), Munzel 1999 (DOI 10.1111/1467-9574.00112). Dane tych pozycji: „źródło wtórne”.~~ → ~~**Nadal wymaga PDF-u:** Romano i in. 2006 (dane: „źródło wtórne”).~~ → **PDF Romano i in. 2006 dodany (R3-ROM).** PDF-y Holma, Cliffa oraz Konietschkego i Pauly'ego są w `notes/articles/methodology`. Munzel 1999 zastąpiony przez Konietschkego i Pauly'ego (R3-KP).
- ~~**Treści źródeł nie czytano w tej rundzie**, w tym zgodności wzoru wariancji z testem (B).~~ → Zgodność wzoru dla jednej warstwy sprawdzona w R3-KP. Treści Holma i Cliffa nie czytano.

### R3-KP. Konietschke i Pauly zamiast Munzela

- **Stan:** decyzja autora 2026-11-23.
- **Uzupełnia:** A1, R3-PDF.
- **Treść.** Jako źródło statystyki i testu (B) cytujemy **Konietschke, Pauly 2012** (`konietschke2012studentized`, PDF w `notes/articles/methodology`), a nie oryginał Munzel 1999. Statystykę opisujemy jako „statystykę Munzela w zapisie Konietschkego i Pauly'ego”. Oryginału nie czytaliśmy, więc nie cytujemy go bezpośrednio.
- **Dlaczego.** (1) Praca podaje wprost statystykę Munzela (1999b) i estymator wariancji, PDF s. 4 (nadruk 1361), wzory 2.2–2.3: „the linear rank statistic Mn = n1/2(bp −1/2)/bσ”. (2) Opisuje też zamiany ramion w obrębie pary ze studentyzacją, czyli test (B) dla jednej próby, z dowodem asymptotycznej dokładności przy H0: p = 1/2 (PDF s. 5–6). (3) Munzel 1999 nie dodałby nic potrzebnego do sprawdzenia naszego wzoru.
- **Sprawdzenie [MÓJ RACHUNEK].** Nasze z dla jednej warstwy = M_n: największa różnica 7,5·10⁻¹⁵ na 2 000 losowych zbiorach (n = 5–60, skorelowane pary zaokrąglone do całkowitych, więc z remisami, seed 20261123).
- **Ograniczenie.** Łączenie K warstw (T = średnia δ_k, SE = √(ΣV_k) / K) i permutacja niezależna w każdej warstwie to **nasza adaptacja**, sprawdzona tylko na danych syntetycznych.
- **Amro, Konietschke, Pauly (`notes/articles/methodology`) nie są źródłem wzoru:** wzór 3.2 z PDF s. 6, czytany dosłownie, daje wartość 2n razy większą od M_n [MÓJ RACHUNEK], co wygląda na niespójną skalę zapisu.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R3-SRC. Wyciąg ze źródeł statystycznych

- **Stan:** wyciąg 2026-11-23: `v006-g1-source-extracts.md`. PDF-y Holma, Cliffa, Konietschkego i Pauly'ego oraz Amro są w `notes/articles/methodology`, a Chicano i Whitleya w `notes/articles/linkage learn/gray-box`. ~~Slajdy Romano zostają w `notes/articles/todo` do czasu znalezienia oryginału.~~ → Pełny artykuł Romano i in.: `notes/articles/methodology` (R3-ROM).
- **Treść.** Holm 1979 potwierdza schemat dla {H2, H3}, ale nie obejmuje bramki H1. Konietschke i Pauly 2012 są źródłem testu (B) dla jednej warstwy i odrzucenia testu bez studentyzacji. Cliff 1993 (s. 502, wzór 11) pokazuje, że estymator z porównaniami i = j jest obciążony, a T′ = d_b jest statystyką U o wartości oczekiwanej δ.
- ~~**[otwarte]:** czy werdykty zostają na T, czy przechodzą na T′. Do decyzji autora obowiązuje wpis T/T′ (werdykty na T, T′ obok).~~ → rozstrzygnięte: R3-T (werdykty na T, T′ obok).
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R3-ROM. Romano i in. 2006: progi δ

- **Stan:** polecenie autora 2026-11-23.
- **Uzupełnia:** R2-D10, TOST, R3-PDF, `CLAUDE.md` §3 (progi to konwencja).
- **Źródło.** Romano, Kromrey, Coraggio, Skowronek, *Appropriate statistics for ordinal level data: Should we really be using t-test and Cohen's d for evaluating group differences on the NSSE and other surveys?*, Annual Meeting of the Florida Association of Institutional Research, 1–3 lutego 2006, Cocoa Beach (`romano2006appropriate`). PDF złożony ze skanów 32 stron autora: `notes/articles/methodology`.
- **Treść [SPR].** S. 14–15: d = 0,20 „will have of delta value of 0.147”, d = 0,50 „corresponds to a delta value of 0.33”, d = 0,80 „corresponds to a delta of 0.474”, jako przejście przez *non-overlap* dwóch rozkładów normalnych Cohena (1988). S. 17, Tabela 4: kryterium „Delta > .147”. S. 19: 0,147 i d = 0,20 są „classified as ‘small’”, a wartości poniżej obu progów „considered someone [sic] negligible”.
- **Zastrzeżenie [MÓJ RACHUNEK].** Przy dwóch rozkładach normalnych o równej wariancji δ = 2Φ(d/√2) − 1, czyli d = 0,2 / 0,5 / 0,8 daje δ = 0,112 / 0,276 / 0,428. Liczby 0,147 / 0,33 / 0,474 to *non-overlap* U1 Cohena. δ = 0,147 odpowiada d ≈ 0,26, a δ = 0,33 odpowiada d ≈ 0,60. **W tekście nie piszemy, że δ = 0,147 odpowiada d = 0,2 ani że margines ma taką wielkość efektu.**
- **Skutek dla tekstu.** `chapters/setup/main.tex:77-79`: m = 0,33 to próg, który źródło wiąże z efektem medium, a m = 0,147 to próg efektu small. Oba są konwencją. Etykiety „small” przy 0,33 i „negligible” przy 0,147 zostały usunięte.
- **Skutek dla decyzji:** żaden. m = 0,147 i Y z R2-D10 bez zmian.
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

### R3-T. Werdykty zostają na T

- **Stan:** decyzja autora 2026-11-23: wariant W1.
- **Potwierdza:** wpis T/T′. **Zamyka:** sprawę otwartą w R3-SRC. **Uzupełnia:** A1.
- **Treść.** Werdykty H1–H3 i TOST liczymy na T, a T′ = d_b raportujemy obok, opisowo, przy każdym kontraście. Próba przejścia na T′ (`v006-g1-validation-fixes-4-addendum-7.md`) nie przeszła reguły ustalonej przed danymi: rozmiar (B) przeszedł (maks. 0,0577), ale FWER w układzie σ = 2, ρ = 0,95, wszystkie hipotezy prawdziwe wyniósł **0,0631** > 0,060 (R = 20 000). T na tych samych zbiorach: **0,05985**. Progu ani testu nie zmieniamy po wyniku. Przyczyny różnicy nie badano, a TOST, MDE i EX4 dla T′ nie zostały policzone.
- **Ujawnienie.** T zawiera porównania wewnątrz par, więc jest obciążone: E[T] = [δ_w + (n − 1)δ]/n (Cliff 1993, s. 502). Na syntetyku przy ρ = 0,95 zawyża |δ| o ≈ 0,005–0,006.
- **Zdanie do prerejestracji i Limitations:** „Verdicts use the Cliff's δ estimator over all n² comparisons, which includes within-pair comparisons and is therefore biased when runs are strongly paired (about 0.005 at ρ = 0.95 in synthetic checks). The estimator without these comparisons is reported alongside; a test based on it exceeded our pre-specified error tolerance in one extreme synthetic configuration (0.0631 > 0.060) and was not adopted.”
- **Reguła SE = 0.** Konietschke i Pauly (Remark 2, PDF s. 6) zastępują zerowe σ̂ przez 1/n. Nasza reguła z A1 jest inna i zostaje naszą adaptacją.
- **W:** bez nowych; obowiązują W z A1, TOST i T/T′. Granica B′ i próg 33/118 z aneksu 7 **nie obowiązują**, bo dotyczą T′.
- **Źródło:** decyzja autora 2026-11-23; ad7 §1, §3, §4; Cliff 1993, s. 502 [SPR]; Konietschke, Pauly 2012, PDF s. 6 [SPR].
- **Data:** 2026-11-23. **Zależność a–d:** nie zależy.

## Pozycje do ustalenia dla G0 i G1 (stan 2026-11-24)

Pozycje **[otwarte]**: brak decyzji autora. Rekomendacje to propozycje, nie decyzje. Zestawienie powstało z przeglądu rejestru, planu i dokumentów G0 z 2026-11-24. ~~Pozycje U-1 i U-2 dotyczą G1 i blokują kartę II-Plus (N-1, N-6) w G2, ale nie karty eLyMPuS.~~ → U-1 i U-2 rozstrzygnięte 2026-11-24 (opcje (a)). ~~U-3 dotyczy G0 i G1 i zostaje otwarte.~~ → ~~U-3: odpowiedzi z 2026-11-24 w U-3a, otwarte klasyfikacja b) i pytanie 8; U-4 (filtr szumu, decyzja B, punkty otwarte); U-5 (nowe sprawy, otwarte).~~ → U-3, U-4, U-5 rozstrzygnięte 2026-11-24; do karty G2: definicja ramienia local search i przeliczenie runów i kosztu.

**Wykreślone z listy otwartych: urządzenie dla f2 (plan N-2).** G1-V13 (i) ustala f2 jako czas treningu (surogat XGBoost, 12 epok), a ten czas został zmierzony na jednym V100 (Hirose i in. 2026, s. 5 i s. 6 [SPR]). Urządzenia z Tabeli 4 (Raspberry Pi 4, Jetson Orin Nano, EPYC 7502P, A100) dotyczą latencji wnioskowania, której nie używamy [MÓJ WNIOSEK].

### U-1. Dyskretyzacja zmiennych ciągłych w NAS-HPO-Bench-II-Plus

- **Stan:** decyzja autora 2026-11-24: opcja (a). Dotyczy N-1, N-3 i N-6.
- **Kontekst.** P3 i eLyMPuS pracują na zmiennych o skończonym alfabecie. II-Plus ma zmienne ciągłe: learning rate 0,003125–0,4, weight decay 1·10⁻⁴–5·10⁻³, random flip 0,25–0,75 i momentum 0,7–0,9 (nieaktywne przy Adamie). Batch size {16, 32, 64, 128, 256, 512} i optymalizator (SGD, RMSprop, Adam) są dyskretne. Cell ma 6 krawędzi po 4 operacje (Hirose i in. 2026, Tabela 2, s. 5 [SPR]). Dane do surogatów zebrano na siatce z Tabeli 3: LR 8 wartości (0,003125; 0,00625; 0,0125; 0,025; 0,05; 0,1; 0,2; 0,4), WD 4 wartości (1·10⁻⁴; 5·10⁻⁴; 1·10⁻³; 5·10⁻³), flip 3 wartości (0,25; 0,5; 0,75), momentum 3 wartości (0,7; 0,8; 0,9). Surogat interpoluje między nimi do przestrzeni ciągłej (s. 5 [SPR]). Zapisane już: LR i batch jak w NHB-II, czyli 8 i 6 wartości (G1-O12; Hirose 2021: „eight learning rates and six batch sizes” [SPR]), oraz 12 zmiennych i 66 par, w tym 28 wspólnych z NHB-II (G1-O12, G1-O13). v005 na JAHS dyskretyzowało LR do 8 wartości log w [10⁻³, 1] i WD do 6 wartości w [10⁻⁵, 10⁻²] (`chapters/setup/main.tex` [SPR]).
- **Opcje.**

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a)** | Siatka z Tabeli 3: LR 8, WD 4, flip 3, momentum 3, batch 6, optymalizator 3 | zgodna z G1-O12 i G1-O13; domeny 2–8 wartości; bez zmian rejestru | 0 runów | grube dyskretyzacje WD, flip i momentum ubożą przestrzeń |
| (b) | Gęstsza własna siatka dla WD, flip i momentum (np. WD 6 wartości jak na JAHS); LR i batch bez zmian | zmienia rozmiary domen, nie liczbę par; weryfikacja pełnego porządku (pytanie d) droższa | 0 runów | wartości poza siatką treningową surogatu: dokładność NIESPRAWDZONA |

- **Literatura:** Hirose i in. 2026, Tabele 2–3; Hirose i in. 2021; `chapters/setup/main.tex`.
- **Zależność a–d:** d) przez rozmiar domen.
- **Rekomendacja: (a).** Jest zgodna z zapisanymi decyzjami (66 par, domeny do 8 wartości, LR i batch jak w NHB-II) i nie wymaga zmian w rejestrze. Ubóstwo siatki WD, flip i momentum idzie do Limitations jako ograniczenie przestrzeni.
- **Decyzja autora 2026-11-24: (a).** Domeny zmiennych II-Plus: 6 krawędzi cella po 4 operacje, LR 8 wartości, batch 6, WD 4, flip 3, momentum 3 (nieaktywne przy Adamie, R2-D14), optymalizator 3.
- **W:** (i) domeny w adapterze to dokładnie wartości z Tabeli 3 i Tabeli 2 (Hirose i in. 2026); (ii) LR i batch zgodne z G1-O12; (iii) 12 zmiennych i 66 par; (iv) adapter odrzuca wartość spoza siatki i woła surogat tylko w punktach siatki; (v) stan momentum przy Adamie wg R2-D14.
- **Źródło:** decyzja autora 2026-11-24; Hirose i in. 2026, Tabele 2–3, s. 5 [SPR]. **Data:** 2026-11-24.

### U-2. Metryka jakości dla II-Plus

- **Stan:** decyzja autora 2026-11-24: opcja (a). Potrzebne najpóźniej w G6a (analizy w prerejestracji) i przed N-3, jeśli adapter ma zwracać wartości w jednostkach metryki.
- **Kontekst.** v005 liczy IGD+ względem dokładnego frontu tam, gdzie jest tablica, a dla JAHS hypervolume z granicami przestrzeni: f1 w [0, 100], f2 w zakresie przestrzeni, punkt odniesienia (1,1; 1,1) dzielony przez 1,21, granice ustalone przed runami i niezależne od wyników ramion (`chapters/setup/main.tex` [SPR]). v005 odrzuciło II-Plus właśnie dlatego, że surogat nie daje dokładnego frontu (tamże [SPR]). G1-V2: cel = mediana kanonicznego P3, „HV ≥ cel albo IGD+ ≤ cel”. R2-D6: cele II-Plus z N-5 w hashu G6b. Hirose i in. 2026 (s. 8 [SPR]): regret HV względem empirycznego frontu z miliona losowych próbek, punkt odniesienia 5 % gorszy od maksymalnej latencji i minimalnej dokładności w danych treningowych surogatu, normalizacja między punktem idealnym a odniesienia.
- **Opcje.**

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a)** | HV jak na JAHS: f1 w [0, 100], f2 w zakresie czasu treningu z opublikowanych danych treningowych surogatu (nie z naszych runów), punkt (1,1; 1,1) / 1,21 | G1-V2 (wskaźnik HV dla II-Plus), R2-D6, karta N-1 zapisuje granice | 0 | dostępność opublikowanych danych treningowych: NIESPRAWDZONE, sprawdza N-1 |
| (b) | IGD+ względem frontu empirycznego z miliona próbek surogatu | jw., plus nowy front przed G6 | milion ewaluacji surogatu, czas CPU NIESPRAWDZONY | to nowe spojrzenie na instancję docelową przed G6 (`CLAUDE.md` §3) [MÓJ WNIOSEK]; front przybliżony |
| (c) | (a) jako główna, IGD+ z frontu empirycznego jako analiza eksploracyjna po G7 | jak (a), plus wpis do prerejestracji | po G7 | eksploracyjna, nie wpływa na werdykty |

- **Literatura:** Hirose i in. 2026, s. 8; Ishibuchi i in. 2015 (IGD+); `chapters/setup/main.tex`.
- **Zależność a–d:** nie zależy.
- **Rekomendacja: (a).** Jest zgodna z JAHS, granice ustala się przed runami z danych publicznych, a nie z wyników ramion, i nie wymaga spojrzenia na instancję docelową. Opcję (c) można dopisać do prerejestracji bez zmiany werdyktów.
- **Decyzja autora 2026-11-24: (a).** HV dla II-Plus: f1 w [0, 100], f2 w zakresie czasu treningu z opublikowanych danych treningowych surogatu (nie z naszych runów), punkt odniesienia (1,1; 1,1) dzielony przez 1,21, jak dla JAHS w v005. Karta N-1 sprawdza dostępność tych danych i zapisuje granice f2 z hashem przed pierwszym runem. Brak danych oznacza stop do decyzji autora i powrót do U-2.
- **W:** (i) granice f1 i f2 zapisane w karcie N-1 z hashem przed pierwszym runem ramienia; (ii) punkt odniesienia (1,1; 1,1) / 1,21; (iii) granice niezależne od wyników jakiegokolwiek ramienia i od naszych runów; (iv) brak dostępu do danych treningowych kończy się stopem bez wartości granic.
- **Źródło:** decyzja autora 2026-11-24; `chapters/setup/main.tex` (HV na JAHS) [SPR]; Hirose i in. 2026, s. 8 [SPR]. **Data:** 2026-11-24.

### U-3. Odpowiedzi M. Przewoźniczka (G0: pytania a–d, G1: pytania 5–8 z maila 2026-11-23)

- **Stan:** ~~[otwarte]; odpowiedzi spodziewane po spotkaniu autora z M. Przewoźniczkiem (zapowiedziane przez autora).~~ → odpowiedzi ustne z 2026-11-24 w U-3a; ~~[otwarte]: klasyfikacja b) przez autora i potwierdzenie pytania 8.~~ → klasyfikacja b): **b-1** (decyzja autora 2026-11-24); pytanie 8: M. Przewoźniczek koduje tabelę par (decyzja autora 2026-11-24). U-3 zamknięte. Stanowiska robocze to to, na czym G0 i G1 zostały zamknięte.
- **Zasada.** Odpowiedź na pytanie b) klasyfikuje autor wyłącznie z jej dosłownego tekstu (wpis Plan (b-1)). Najlepiej poprosić o odpowiedź piśmienną albo zapisać słowa dosłownie, z datą.

| Pytanie | Stanowisko robocze | Zależne wpisy | Po odpowiedzi „nie” albo zastrzeżeniu | Rekomendacja |
|---|---|---|---|---|
| **1. b)** pomijanie weryfikacji dla pojedynczej zmiennej | niczego nie psuje | A2, R2-D1, R2-D3, R2-D4, R2-D7, R2-D15, A9, Plan (b-1), EX4 | (b-1): plan 7 ramion, KG vs V0 przy horyzoncie 350, 4 020 runów głównych, tor G ≈ 17,4–20,9 worker-h; (b-2): zmiana opisu | zapis dosłowny; klasyfikacja tylko z tekstu; przy niejednoznacznej jedno pytanie uzupełniające |
| **2. c)** niezależność a szum | niezależność to wiedza o f_true, błędy z szumu to koszt | G1-7, G1-14, G1-O9 (B), R2-D11, A9 | para niezależna tylko przy D = 0 (N = 0 także tam, gdzie N jest mierzone); przeliczenie ramienia NKG-1/x [MÓJ WNIOSEK] | przy „nie” zmienić regułę G1-O9 zamiast otwierać H1 |
| **3. a)** rodzaj niezależności | wystarcza niezależność w sensie G_NM, nie strukturalna | G1-5, R2-D3, A9 | przeliczenie ramion wariantu negatywnego (NKG-zamknięty, NKG-1/x); powrót do R2-D3 | do rozstrzygnięcia po odpowiedzi |
| **4. d)** zmienne niebinarne | weryfikacja pełnego porządku wartości | G1-V12, R2-D8 | przy „nie” odniesienie = pierwsza wartość poprawna (G1-V12); ramię V0-v005-order z R2-D8 | zostawić V0 z pełnym porządkiem i ramię wrażliwości V0-v005-order |
| **5.** problem „middle” (FOGA'25) | dominancja w FIHC chroni, bo cele porównywane osobno | G0-A1 | przeoczony przypadek: własność W i test w karcie G2 | przy „tak” dopisać W z G0-A1 do karty G2 |
| **6.** zmienne warunkowe | momentum jako zwykła zmienna, ruch kosztuje ewaluację; mail poszedł ze starszą wersją (stała wartość, bez ruchu) | R2-D14, SP3, G1-O14 | zastrzeżenie wobec zwykłej zmiennej: powrót do R2-D14; zgoda na pomijanie niczego nie zmienia, pomijanie idzie do v007-ideas | brak uwag nie jest zgodą na zwykłą zmienną |
| **7.** nazwa i partial VIG | własna nazwa „przeniesiona struktura zależności”, partial VIG jako odniesienie | G1-T8, G1-11 | zmiana sformułowania T10 w tekście | bez kosztu |
| **8.** drugi oceniający tabeli par | Przewoźniczek koduje całą tabelę, kappa z autorem | G1-V16, G1-12 | G1-V16 do zmiany: inna osoba albo test–retest autora (słabszy, bo to nie niezależna ocena) | poprosić o wskazanie osoby; test–retest tylko z ujawnieniem |

- **Priorytet na spotkaniu:** pytanie 1 (b), potem 2 (c). Pozostałe nie zmieniają ramion ani kosztu, poza 3 (a) i 4 (d), które kosztują przeliczenie wybranych ramion.
- **Zależność a–d:** to jest zależność od a–d.

### U-3a. Odpowiedzi M. Przewoźniczka z rozmowy 2026-11-24 (zapis autora)

- **Źródło:** notatki autora z rozmowy telefonicznej 2026-11-24, przekazane na czacie; odpowiedzi ustne, nie pisemne. Pytania skrócone znakiem […], odpowiedzi dosłownie, z literówkami oryginału. Pytanie 5 nie padło w pierwszej części; pytania 5, 7 i 8 padły w drugiej części, w skróconej formie.
- **Część 1 (notatki autora, dosłownie):**
  > 1. Pytanie: Pomijanie weryfikacji dla pojedynczej zmiennej. […] Miałeś okazję to sprawdzić?Odpowiedź: Tak ma sens pominąć, jeśli wiedza dot. zależności, ale muszę na pewno wiedzieć.
  > 2. Pytanie: Niezależność a szum. […] Odpowiedź: Tak, moge traktować je jako niezależne. O ile odnosisz się do testu niemonotonicznego. Co do klauzuli, czyli ważonego testu niemonotoniczności to Przewoźniczek uwaza ze nikt tego nie robił.
  > 3. Pytanie: Rodzaj niezależności. […] Dobrze to rozumiem?Odpowiedź: DObrze rozumiesz.
  > 4. Pytanie: Zmienne niebinarne. […] Spotkałeś się z takim przypadkiem? Odpowiedź: Tak, to dobre podejście. W innym przykłądzie jak mu wychodził missage linkage to szukał zalezności dla tych zmiennych którymi osobniki się różniły i traktował to jako ograniczoną przestrzeń bibnarną,
  > 6. Pytanie: Zmienne warunkowe. […] Widzisz w tym jakiś problem?Odpowiedź: jesli mam trzecia wartosc ktora nie uzywa tego parametru, modyfikacja wartosci tego parametru w oglle nie wplywa na biznes. I to moze być absolutna wiedza do grafu.
  > Uwaga: (przewoźniczek) uważam że niezależność jest trudniejsza do wykazania więc lepiej nie iść tą drogą chyba ze mamy wiedzę dziedzinową pełną (white boxową) no ale to inny problem.Ale jeśli mam jakąś wiedzę którą uważam ze jest pewna to trzeba to sprawdzić i potwierdzić eksperymentalnie.
  > Local search dla przestrzeni niemonotoniczncyh może być spoko metodą w niektórych problemach które macie. Npo. czasem z punktu widzenia optymalizacji test niemonotonicznosci moze nic nie wniesc wzgledem local searcha.
  > Inna sprawa czasami z local searcha wybieramy jednego osobnika tak zeby osobnik miał inne wartosci jak ten do ktorego powiorwunje TYLKo na tych pozycjach ktore sprawdzam i tutaj juz binbarniae sprawdzam, To nie jest idealne rozwiazanie ale to skrót.
- **Część 2 (odpowiedzi na pytania uzupełniające, dosłownie; w nawiasie skrót pytania):**
  > Czy ε dotyczy porównań w teście niemonotoniczności, czyli |Δf| ≤ ε to remis? tak
  > Jak dobrać ε: z szumu, np. z różnic między seedami tej samej konfiguracji? to ma być skrajnie nietrywialne
  > Uwaga, uważa ze test nieliniowości moze tu pomóć zamiast epsilon
  > (pytanie: potwierdzenie przeniesionej niezależności na innych źródłach, nie na instancji docelowej, wystarczy?) 1. tak
  > (pytanie: jak test nieliniowości zastępuje ε?) 2. po prostu zwykły test nieliniowości, czyli jedne dwa fitnesy maja byc rowne innym fitnesom. Mozna to wazyc "dla tych dwoch zmiennych znalazlem zaleznosc i patrze jak bardzoo jest ta nierownosc zlamana"
  > (pytanie 5 z maila, problem „middle”: czy coś przeoczam?) 3. tak, nic nie przeoczyles
  > (pytanie 7 z maila: czy jest lepsza, przyjęta nazwa?) 4. nie jest
  > (pytanie 8 z maila: zakoduje Pan tabelę par albo wskaże osobę?) 5. ma czas
  > (pytanie: w których problemach local search dałby tyle co test niemonotoniczności; ramię kontrolne?) 6. nie wiem, pomysl
- **Mapowanie na tabelę U-3** [MÓJ WNIOSEK; klasyfikacja b) należy do autora]:

| Pytanie | Odpowiedź | Stan wpisów zależnych |
|---|---|---|
| **1. b)** | zgoda warunkowa: „ma sens pominąć […], ale muszę na pewno wiedzieć”; uwaga: niezależność trudniejsza do wykazania, wiedzę uważaną za pewną „trzeba sprawdzić i potwierdzić eksperymentalnie”; potwierdzenie na innych źródłach (nie na instancji docelowej) wystarcza („tak”) | ~~**[otwarte]: klasyfikacja autora (b-1 / b-2)**~~ → **b_class = b-1 (decyzja autora 2026-11-24)**: obowiązuje Plan (b-1), w tym EX4 przed G6a (wpis EX4); nowa analiza potwierdzająca na źródłach: U-5 (1) |
| **2. c)** | „tak […] o ile odnosisz się do testu niemonotonicznego”; ε jako remis: „tak”; dobór ε „skrajnie nietrywialny”; zamiast ε test nieliniowości z ważeniem wielkości złamania | stanowisko robocze utrzymane; G1-O9 (B) uzupełnia U-4 |
| **3. a)** | „DObrze rozumiesz” | potwierdzone; G1-5, R2-D3, A9 bez zmian |
| **4. d)** | „Tak, to dobre podejście”; dodatkowo skrót binarny na pozycjach różniących osobniki | potwierdzone; G1-V12 bez zmian (poza filtrem U-4); skrót binarny: U-5 (3) |
| **5.** | „nic nie przeoczyles” | potwierdzone; G0-A1 bez zmian; W z G0-A1 do karty G2 zbędna |
| **6.** | nieaktywny parametr „może być absolutna wiedza do grafu” | odpowiedź na starszą wersję z maila; brak zastrzeżenia wobec zwykłej zmiennej, ale też brak zgody: **R2-D14 zostaje**; wiedza z definicji przestrzeni = jawna przewaga informacyjna (`CLAUDE.md` §3) |
| **7.** | lepszej przyjętej nazwy „nie jest” | nazwa „przeniesiona struktura zależności” zostaje; G1-T8 bez zmian |
| **8.** | „ma czas” | ~~**[otwarte]:** do potwierdzenia, że koduje całą tabelę par niezależnie od autora~~ → M. Przewoźniczek koduje tabelę par (decyzja autora 2026-11-24); G1-V16 bez zmian |

- **„Ważony test niemonotoniczności nikt nie robił”** (ustnie) ma pisemne źródło: GECCO'26 o problemach zaszumionych, s. 1: „However, the weighted non-monotonicity check is not available.” [SPR]. Przeszukanie literatury 2026-11-24: 6 zwykłych wyszukiwań, nie systematyczny przegląd Scholar/DBLP.
- **Data:** 2026-11-24.

### U-4. Filtr szumu w teście niemonotoniczności (ε)

- **Stan:** decyzja autora 2026-11-24: opcja B. ~~Punkty U-4 (1)–(4) **[otwarte]**.~~ → (1), (2), (4): decyzja autora 2026-11-24; (3): sprawdzone w kodzie 2026-11-24.
- **Uzupełnia:** G1-V12 (porównanie porządku wartości) i G1-O9 (pomiar D). Nie zastępuje ich treści do rozstrzygnięcia U-4 (2). Kod v005 nietknięty (R2-D17); zmiana dotyczy tylko nowego kodu v006.
- **Kontekst.** eLyMPuS v005 porównuje dokładny znak różnicy, `_sign(x) = (x > 0) - (x < 0)` (`implementation/lib/src/p3net/v005/elympus.py:48-49`) [SPR], bez tolerancji: różnica wielkości szumu liczy się jako zmiana kolejności. Szum uwzględnia tylko pomiar bazy (D ≤ N, G1-O9). M. Przewoźniczek (U-3a): ε jako remis „tak”, dobór „skrajnie nietrywialny”, zamiast ε test nieliniowości z ważeniem wielkości złamania.
- **Definicje.** Dla wartości u, w zmiennej g i kontekstów b, b′ zmiennej v: zmiana kolejności = sign(f(u,b) − f(w,b)) ≠ sign(f(u,b′) − f(w,b′)); Δ = [f(u,b) − f(w,b)] − [f(u,b′) − f(w,b′)] (test nieliniowości). Przy niezależnym szumie o odchyleniu σ na ewaluację Var(Δ) = 4σ², SD(Δ) = 2σ [MÓJ RACHUNEK].
- **Opcje.**

| Opcja | Treść | Skutki | Ryzyko |
|---|---|---|---|
| A | bez zmian: dokładny znak, szum tylko przez D ≤ N | zero | zmiany kolejności wielkości szumu zawyżają D |
| **B** | zmiana kolejności liczy się tylko przy \|Δ\| > c·2σ; σ z rozrzutu między seedami tej samej konfiguracji na źródłach | G1-V12, G1-O9, nowy kod v006, claim, prerejestracja | dobór c; nowa reguła wymaga walidacji |
| C | ważona siła S = średnie \|Δ\|/(2σ), para niezależna przy S ≤ S na samym szumie | jw. | wykrywa zależności czysto nieliniowe (sprzeczne z odpowiedzią 3); mniej pominięć |

- **Literatura** [SPR, lokalne PDF-y]: Tinós, Przewoźniczek, Whitley, Chicano, GECCO'23, s. 2, wzór 4: „𝜔𝑔,ℎ(x) = |𝛿𝑔(x ⊕1ℎ) − 𝛿𝑔(x)|” (ważony test nieliniowości już istnieje, więc C nie jest nowością); Przewoźniczek i in., GECCO'26 (zaszumione), s. 1: „the weighted non-monotonicity check is not available”; Przewoźniczek i in., GECCO'25 (Walsh), s. 5: „the non-linear VIG becomes a full graph in all tested cases, even for the lowest noise values”, s. 6: „dependency checks based on non-monotonicity are more useful than the non-linearity check for decomposing problems with noise-like features”, s. 1: „it may be hard to decide what threshold shall we use”. „Źródło wtórne” (wymaga PDF-u): Omidvar i in. 2017 (DG2, próg ε z oszacowania błędu zaokrągleń); Munetomo i Goldberg 1999 (LIMD, tightness detection). Bezpośredniego źródła reguły c·2σ brak [MÓJ WNIOSEK].
- **Rekomendacja (przed decyzją): B.** Zachowuje niezależność w sensie testu niemonotoniczności (potwierdzoną w odpowiedzi 3), Δ służy tylko jako filtr szumu, a ε = c·2σ ma jawne pochodzenie. B to ważony test niemonotoniczności, którego wg GECCO'26 nie ma: potencjalny wkład, wymagający walidacji.
- **Decyzja autora 2026-11-24: B.**
- ~~**[otwarte] U-4 (1):** wartość c, zadeklarowane α i korekta na liczbę par × kontekstów (`CLAUDE.md` §3).~~
- **U-4 (1), decyzja autora 2026-11-24: c z samego szumu.** Na źródłach porównujemy dwa seedy tej samej konfiguracji (czysty szum) i wybieramy najmniejsze c, przy którym odsetek par z D > 0 nie przekracza α = 0,05 (α zadeklarowane). Bez instancji docelowej. Odrzucone: stałe c = 2 (brak korekty na liczbę porównań), c z korektą Bonferroniego (zbyt konserwatywne).
- ~~**[otwarte] U-4 (2):** relacja do G1-O9: B zastępuje D ≤ N czy działa razem z nim.~~
- ~~**U-4 (2), decyzja autora 2026-11-24: oba razem.** Najpierw filtr B na pojedynczych porównaniach, potem D ≤ N na całej parze. G1-O9 zostaje bez zmian, B je uzupełnia. Odrzucone: tylko B (para niezależna przy D = 0 po filtrze).~~
- **U-4 (2), decyzja autora 2026-11-24, po klasyfikacji b-1: nieużywane.** Przy b-1 ramiona NKG wypadają (Plan (b-1)), więc reguła D ≤ N (G1-O9) nie wchodzi do żadnego ramienia. Filtr B działa na pomiarze D przed rankingiem KG (G1-V6 (iv): tylko pary z D > 0). N nadal liczone i raportowane jako opis szumu źródła (G1-15). Zob. `../g2/v006-g2-decisions.md` G2-D2a, G2-D2b.
- ~~**[otwarte] U-4 (3):**~~ → **U-4 (3), sprawdzone 2026-11-24 (poniżej):** czy ewaluacja w trakcie biegu jest zaszumiona (NIESPRAWDZONE; do sprawdzenia w kodzie adapterów). Od tego zależy, czy filtr działa tylko w pomiarze grafu, czy też w weryfikacji w trakcie biegu. Uwaga: G1-V6 (v) podaje dla JAHS N = 0, więc tam σ = 0 i filtr B nic nie zmienia [MÓJ WNIOSEK].
  **Wynik [SPR]:** adaptery v005 są deterministyczne. NB201: średnia z zalogowanych trialów, `is_random=False` (`implementation/experiments/substrates/nas_bench_201.py:118-126`); FCNet: średnia z 4 seedów treningu (`fcnet.py:27-31`); NAS-HPO-Bench-II: tabela przy stałym seedzie API, `self.seed = self.seeds[0]` (`nashpobench2api/api.py:50`), adapter nie podaje seeda (`nas_hpo_bench_ii.py:91-113`); JAHS: surogat, `deterministic: bool = True` (`base.py:32-33`). **Skutek [MÓJ WNIOSEK]:** w trakcie biegu szumu nie ma; filtr B działa tylko w pomiarze grafu na źródłach. Na NB201 i FCNet bieg widzi średnią z seedów, a graf mierzymy na pojedynczych seedach, więc szum w pomiarze grafu jest większy niż w biegu. **Wymaganie N-1:** determinizm adaptera II-Plus (nowy kod v006) NIESPRAWDZONY; karta N-1 sprawdza go testem, brak determinizmu = stop do decyzji autora.
- ~~**[otwarte] U-4 (4):** walidacja B na źródłach (nie na instancjach docelowych), zgodnie z odpowiedzią 1 z U-3a.~~
- **U-4 (4), decyzja autora 2026-11-24: walidacja B w v006.** Na źródłach: graf z B kontra graf z dokładnym znakiem, oceniane na odłożonym seedzie; raport: ile fałszywych zależności B usuwa, ile prawdziwych gubi. Do G2 i prerejestracji razem z U-5 (1). Koszt liczony przed uruchomieniem.
- **Literatura do uzupełnienia:** PDF-y Omidvar i in. 2017 (DG2), Munetomo i Goldberg 1999.
- **Źródło:** decyzja autora 2026-11-24; U-3a. **Data:** 2026-11-24.

### U-5. Nowe sprawy z rozmowy 2026-11-24

- **Stan:** ~~wszystkie **[otwarte]**~~ → (1)–(4): decyzja autora 2026-11-24; źródło: U-3a (ustnie).
- **(1) Potwierdzenie przeniesionej wiedzy na źródłach.** Odpowiedź 1 z U-3a: wiedzę uważaną za pewną trzeba potwierdzić eksperymentalnie; potwierdzenie na innych źródłach wystarcza. Propozycja [MÓJ WNIOSEK]: analiza leave-one-source-out w G2 i w prerejestracji; koszt do policzenia przed decyzją. Potwierdzanie na instancjach docelowych zabronione (`CLAUDE.md` §3). **decyzja autora 2026-11-24: wchodzi do v006** (G2, prerejestracja).
- **(2) Ramię kontrolne local search.** M. Przewoźniczek: local search może czasem dać tyle co test niemonotoniczności; na pytanie, gdzie, „nie wiem, pomysl”. Zmienia plan i koszt: decyzja autora, v006 albo `notes/plans/v007/v007-ideas.md`. **decyzja autora 2026-11-24: ramię w v006.** ~~Definicja local search, budżet i przestrzenie: karta G2 **[otwarte]**.~~ → G2-D1 (2026-11-24): MO-LS z v005, seedy 122–181, przestrzenie i budżety ramion G, porównanie eksploracyjne.
- **(3) Skrót binarny.** Sprawdzanie tylko pozycji, którymi różnią się dwa osobniki, binarnie („To nie jest idealne rozwiazanie ale to skrót”). Alternatywa dla pełnego porządku (G1-V12) [MÓJ WNIOSEK]; kandydat do `v007-ideas.md`, decyzja autora. **decyzja autora 2026-11-24: do `v007-ideas.md`** (dopisane).
- **(4) Drugi oceniający (pytanie 8).** ~~„ma czas”: do potwierdzenia, że M. Przewoźniczek koduje całą tabelę par niezależnie od autora.~~ → decyzja autora 2026-11-24: M. Przewoźniczek koduje tabelę par.
- **Zależne liczby (zgłoszone 2026-11-24):** ~~ramię local search (U-5 (2)) i walidacja B (U-4 (4)) zwiększają liczbę runów ponad 4 020 i koszt toru G ponad ≈ 17,4–20,9 worker-h (Plan (b-1)). Nowe wartości po karcie G2.~~ → przeliczone w G2-D1 (`../g2/v006-g2-decisions.md`): 4 620 runów, ≈ 20,0–24,0 worker-h [SZACUNEK].
- **Data:** 2026-11-24.
