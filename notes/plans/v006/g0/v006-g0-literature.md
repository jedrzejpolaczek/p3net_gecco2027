# v006 G0 — literatura i rozwiązania podobne jako wskazówki do decyzji (2026-11-17)

Cel: szerszy kontekst przed blokiem 2 pytań G1 (źródła wiedzy, brak źródła, wyciek, kto przygotowuje graf) oraz
wskazówki do bloków 3–4. Przeszukanie: WebSearch (abstrakty i fragmenty; pełne teksty — tylko artykuł promotora z
`notes/articles/linkage learn/`). **To nie zastępuje przeszukania Scholar/DBLP przez autora przed Related Work.**

## 1. Najważniejsze: sam artykuł promotora rozróżnia oba przypadki

`przewozniczek2026lympus`, §3.1 (pełny tekst w repo): **LyMPuS** jest zdefiniowany dla **znanego G** („Assume that G is
known … If G is known, then to construct LyMPuS it is enough to collect and store the outputs of b(x_g, C_g^G(x), x)”) —
to jest gray-box; Tw. 1 gwarantuje poprawność bez weryfikacji. **eLyMPuS** to wersja black-box z grafem empirycznym
eG, w której „all dependencies discovered using such checks are true. Thus, eG ⊆ G” — dlatego weryfikuje (1/x).
Artykuł umieszcza się w nurcie „dark gray-box” (Przewoźniczek, Tinós i in., GECCO'22, GECCO'23).

Wnioski:
- **„Graf pewny” (G1-1) = LyMPuS na znanej części G** — nie nasze odstępstwo, tylko przypadek opisany w źródle,
  zastosowany do części zmiennych. Mocniejsze zakotwiczenie niż „weryfikacja per para”.
- **„Graf jako hipoteza” (G1-2) = eLyMPuS z eG zainicjowanym wiedzą.** Uwaga: zasiana krawędź może być fałszywa, więc
  łamie własność eG ⊆ G („no false linkage”, na której opiera się m.in. jakość linkage). Poprawność odpowiedzi to nie
  narusza (nadzbiór VIG), ale miary jakości linkage (DSM quality, Przewoźniczek, Frej, Komarnicki) trzeba liczyć
  osobno dla krawędzi zasianych i odkrytych.
- Nasze położenie = **częściowo znany G**: między gray-box (G znany) a dark gray-box (G odkrywany). To jest naturalne
  osadzenie v006 w literaturze („gray-box optimization”, ustalenie 2026-11-16).

## 2. Wątki literatury i co z nich wynika dla nas

| Wątek | Prace (stan sprawdzenia) | Co mówią | Wskazówka dla v006 |
|---|---|---|---|
| Gray-box z VIG | ~~Whitley, Chicano, Goldman, *Gray Box Optimization for Mk Landscapes*, ECJ 2016~~ → Whitley, *Mk Landscapes, NK Landscapes, MAX-kSAT…*, GECCO'15 (`whitley2015mk`, pełny tekst; zamiana 2026-11-21); Chicano, Whitley, Sutton 2014 (ulepszające ruchy w czasie stałym); Partition Crossover (abstrakty) | VIG z definicji problemu daje szybkie ulepszające ruchy i rekombinację | źródło A (definicja przestrzeni) to dokładnie gray-box; uzasadnienie dla f2 liczonego przez nas z komórki |
| Partial evaluations w GOMEA | Bouter, Alderliesten, Bosman, ECJ 2020; Bouter i in. GECCO'17 (RV-GOMEA); GECCO'20 (conditional linkage) (abstrakty) | znana struktura daje duże zyski, **ale tylko gdy zależności nie nakładają się zbyt mocno** | ostrzeżenie dla f1: jeśli LR łączy się ze wszystkim (niżej), zysk znika — jak przy gęstym VIG f1 (raport G0 §4.3) |
| Wiedza a priori w EDA | Baluja, IJAR 2002 (pełny tekst, §6.2) [P9, 2026-11-22] | wiedza o zależnościach, **nawet niepełna**, ogranicza łuki modelu i poprawia modele | precedens dla „część znana, reszta uczona”; niepełność jest normalna |
| Transfer z poprzednich runów | Hauschild, Pelikan, Sastry, Goldberg, ECJ 20(1) 2012; Pelikan, Hauschild, arXiv 1203.5443 (abstrakty) | statystyki modeli z poprzednich runów na **podobnych** problemach biasują strukturę; siła biasu κ; działa nawet przy innym rozmiarze problemu | precedens dla wariantu transferu (V3); u nich miękki bias, nie pewność → transfer jako hipoteza, nie „pewny”; ryzyko negatywnego transferu |
| FOS z góry vs uczony | Thierens, Bosman, *Predetermined versus Learned Linkage Models*, GECCO'12 (abstrakt; **sprostowanie §6: cytat o NK pochodzi stąd, nie z Sadowski i in. 2013**); Sadowski, Bosman, Thierens GECCO'13 (pełny tekst, §6) | **FOS zgodny z prawdziwą strukturą addytywną nie jest optymalnym modelem linkage dla GOMEA** (NK); na MAX-SAT predeterminowany vs uczony — nierozstrzygnięte | dla linkage piramidy (blok 4): nie zastępować uczonego drzewa grafem wiedzy; zostawić wiedzę jako bias (kara +1, E-4) i zrobić ablację |
| BO ze znaną strukturą | Jenatton i in. ICML 2017 (struktura znana); Gardner i in. AISTATS 2017; drzewiaste modele addytywne arXiv 2012.13088 (prior Bernoulliego 1/2 na krawędź „gdy brak wiedzy”) (abstrakty) | znana struktura addytywna daje duże zyski; **brak wiedzy o krawędzi = prior neutralny, nie „brak krawędzi”** | wspiera stan NIEZNANA dla par bez źródła (blok 2, pyt. 2) |
| Interakcje HP | Goyal i in. 2017 (linear scaling rule: batch × k ⇒ LR × k); van Laarhoven 2017 (z BN L2 działa przez efektywny LR η/‖w‖², optymalny LR zależy od λ); Arora i in. NeurIPS 2020 (iloczyn η·λ) (abstrakty / streszczenia) | optymalny LR zależy od batch size i od WD — dokładnie zależność w sensie eLyMPuS (zmienia się najlepsza wartość) | f1: krawędzie LR–batch (NHB), LR–WD (JAHS) z literatury, stan ZALEŻNA |
| Architektura ↔ LR | Chen, Wu, Wang, Hanin, ICLR 2024, *Principled Architecture-aware Scaling of Hyperparameters* (abstrakt + streszczenia) | maksymalny LR zależy od **topologii grafu, głębokości ścieżek i rozmiaru jądra**; z LR dopasowanym do architektury **rankingi sieci w benchmarkach NAS się zmieniają** | f1: LR zależy od operacji na krawędziach komórki (konwolucja vs pooling/skip/none zmienia głębokość ścieżek i jądra) → krawędzie LR–każda krawędź. Potwierdza przewidywanie „gęste f1 wokół LR” |
| Ważność HP (fANOVA) | przegląd prac 2018–2026 (abstrakty) | LR zwykle dominuje; WD / batch zależnie od studium; mało wyników o interakcjach | nie daje pewnych niezależności; nie nadaje się na źródło „niezależna” |
| Wiedza dziedzinowa + linkage w NAS+HPO | nic nie znalezione (KEGNAS, MOE²-NAS, LEAF — inne rodzaje wiedzy) | — | luka wygląda na otwartą; **do potwierdzenia Scholar/DBLP** (→ `v006-plan.md` C.3, przed G9 Related Work) |

## 3. Wskazówki do pytań bloku 2 (i dalej)

| Pytanie G1 | Co podpowiada literatura | Kierunek rekomendacji |
|---|---|---|
| B2-1 dozwolone źródła | gray-box bierze G z definicji problemu (A); interakcje HP mają solidne źródła teoretyczne (B: Goyal, van Laarhoven, Chen 2024); brak standardu dla ocen eksperckich (D); dane innych benchmarków to tylko ważność, nie struktura, i grożą wyciekiem (C) | A + B; D tylko jako przegląd |
| B2-2 stan pary bez źródła | Baluja („niepełna wiedza”), BO (prior 1/2 przy braku wiedzy), Hauschild (miękki bias) — brak wiedzy jest traktowany neutralnie | NIEZNANA |
| B2-3 wyciek | Hauschild/Pelikan: transfer z **podobnych** problemów jest uprawniony, ale jawny i jako bias | ścisła zasada + jawny wyjątek dla transferu (V3) jako hipotezy |
| B2-4 kto | źródła B to prace teoretyczne → wpis = cytat + mechanizm; promotor jest autorem rozróżnienia LyMPuS/eLyMPuS | Claude szkic, autor zatwierdza, promotor przegląda (szczególnie mapowanie pewny = LyMPuS) |
| Blok 3 (dwa cele) | gray-box zyski rosną przy rzadkiej strukturze (Bouter); f1 wg Chen 2024 i van Laarhoven gęste wokół LR | spodziewany zysk głównie z f2 (pewny, rzadki); f1 — krawędzie z literatury, reszta NIEZNANA |
| Blok 4 (linkage piramidy) | FOS zgodny ze strukturą ≠ optymalny (CWI, NK) | wiedza jako bias (+1) zamiast zastąpienia drzewa; ablacja „graf w linkage tak / nie” |

## 4. Szkic grafu, który wynika z literatury (do dyskusji, nie decyzja)

- **f2, JAHS (liczba parametrów z komórki):** HP – wszystko: NIEZALEŻNA (A, pewne); krawędź–krawędź: NIEZALEŻNA, jeśli
  wzór jest addytywny (A, ~~do sprawdzenia w kodzie~~ sprawdzone: dokładnie addytywne, `v006-g0-options.md` F-6). NHB/FCNet (czas treningu), NB201 (energia z HW-NAS-Bench): NIEZNANA,
  chyba że znajdziemy źródło spoza tablic.
- **f1:** LR–WD (van Laarhoven), LR–batch (Goyal; NHB), LR–każda krawędź (Chen 2024): ZALEŻNA. Krawędzie komórki
  między sobą: kandydat strukturalny (krawędzie wspólnego węzła; `none` odcina ścieżki) — A, do uzasadnienia w karcie.
  Aktywacja, augmentacja, FCNet (dropout, units, schedule): NIEZNANA, dopóki nie ma źródła.
- Konsekwencja: f1 ma LR jako węzeł połączony z prawie wszystkim, więc kontekst LR = prawie cały genotyp (brak trafień
  dla LR), a pozostałe zmienne mają kontekst ≥ {LR} + sąsiedzi strukturalni. Zysk f1 możliwy tylko między zmiennymi
  NIEZNANYMI w wariancie hipotezy, a ten przy b ≤ 100 weryfikuje wszystko (G1-2). **Hipoteza „wiedza ratuje b ≤ 100”
  stoi więc głównie na f2.**

## 5. Pogłębienie (2026-11-17): pełne teksty + nowe wątki

Pełne teksty przeczytane: Chen i in. 2024 (HTML arXiv), Pelikan, Hauschild, Lanzi 2012 (PDF), Bouter i in. GECCO'20 i
ECJ (PDF), artykuł promotora (repo). Sadowski, Bosman, Thierens GECCO'13 (FOS z góry) — tylko abstrakt (PDF
niedostępny). Pozostałe nowe wątki — abstrakty.

### 5.1 Co się zmienia w rozumieniu „graf pewny”

- **LyMPuS w §3.1 zakłada G kompletny** („G contains a complete set of true dependencies”). Wierne mapowanie wariantu
  pewnego to więc **świat zamknięty**: graf wiedzy traktujemy jako cały G — para bez krawędzi = niezależna, bez
  weryfikacji. Wariant hipotezy = **świat otwarty**: eLyMPuS z eG zainicjowanym wiedzą, brak krawędzi = do sprawdzenia.
- Skutek dla G1-1 (doprecyzowanie z decyzji „weryfikacja, gdy zmienna ma parę nieznaną”): przy świecie otwartym w
  wariancie pewnym prawie każda zmienna f1 ma parę NIEZNANĄ, więc byłaby weryfikowana w wywołaniach 1–2 → wariant pewny
  ≈ pusty graf przy b ≤ 100. ~~Do ponownej decyzji autora~~ (rozstrzygnięte przez K-2, 2026-11-21: oba warianty) (blok 2): pewny = świat zamknięty (wierny LyMPuS) czy
  „pewne tylko to, co ma źródło”.
- Format trzech stanów (G1-3) zostaje: w świecie zamkniętym NIEZALEŻNA ze źródłem i NIEZNANA obie działają jak brak
  krawędzi, ale rozróżnienie jest potrzebne w analizie (które błędy pochodzą z pary bez źródła).

### 5.2 Asymetria siły dowodu

Fałszywa krawędź kosztuje tylko trafienia (nadzbiór VIG, Tw. 1); fałszywa niezależność daje **błędne odpowiedzi**.
Wniosek: dla ZALEŻNEJ wystarcza źródło umiarkowane (teoria z założeniami, jak Chen 2024 bez BN); dla NIEZALEŻNEJ —
tylko źródło mocne (definicja przestrzeni / wzór f2).

### 5.3 Konkretne źródła — co naprawdę mówią

| Para (cel) | Źródło | Treść (pełny tekst / abstrakt) | Stan | Siła |
|---|---|---|---|---|
| f2 JAHS: krawędź–krawędź, HP–wszystko | **nasz kod** (`substrates/jahs_bench_201.py::param_count`, tablica xautodl `infer.tiny` C = 16, N = 5) | **sprawdzone 2026-11-17:** model „stała + wkład operacji na każdej krawędzi” odtwarza wszystkie 15 625 komórek, maks. reszta ~10⁻⁸, 3/3 zbiory; HP nie wchodzą do wzoru | NIEZALEŻNA | pewna |
| f2 NB201 (energia edge GPU), NHB / FCNet (czas treningu) | nn-Meter (MobiSys 2021, abstrakt) | latencja modelu < suma latencji operatorów (fuzja jąder) → koszt sprzętowy nie jest addytywny | NIEZNANA | — |
| f1: LR–każda krawędź komórki | Chen i in. ICLR 2024, §3.3–3.4, Eq. 8–9 (pełny tekst) | η* ≃ c·(Σ_p L_p³)^(−1/2)·q^(−1): P = liczba ścieżek wejście–wyjście, L_p = liczba ReLU na ścieżce, q = rozmiar jądra; testbed: **NAS-Bench-201** (C10, C100, IN16), rankingi się zmieniają. Ograniczenia (§5): wczesny trening, brak normalizacji — NB201 ma BN | ZALEŻNA | umiarkowana (wystarcza, 5.2) |
| f1: krawędź–krawędź (komórka) | definicja NB201 + Chen 2024 (ścieżki) + `none` odcina ścieżki | najlepsza operacja na krawędzi zależy od tego, czy krawędź leży na ścieżce i jak długiej | ZALEŻNA | umiarkowana |
| f1: LR–WD | van Laarhoven 2017 (abstrakt); Arora i in. 2020 (iloczyn η·λ) | z BN optymalny LR zależy od λ | ZALEŻNA | umiarkowana |
| f1: LR–batch (NHB) | Goyal i in. 2017 (abstrakt) | batch × k ⇒ LR × k | ZALEŻNA | mocna |
| f1: WD–augmentacja (JAHS: TrivialAugment) | Hernández-García, König 2018 (abstrakt) | augmentacja może zastąpić WD → optymalne WD zależy od augmentacji | ZALEŻNA | umiarkowana |
| f1: aktywacja–cokolwiek; FCNet (dropout, units, schedule) | nic nie znalezione | — | NIEZNANA | — |

### 5.4 Wskazówki metodologiczne z pełnych tekstów

- **Transfer (Pelikan, Hauschild, Lanzi 2012, §3.2, §4):** wiedza z poprzednich runów jako **miękki bias** (prior
  p(B|ξ), Eq. 3, siła κ). Instancje do biasu i do testu rozdzielone **10-krotną walidacją krzyżową** — precedens dla
  naszej zasady braku wycieku. **Słaby bias szkodzi:** κ = 1 daje przyspieszenie 0.40–0.57 (czyli spowolnienie),
  korzyść dopiero od κ ≥ 3–5; transfer między rozmiarami problemu działa. Dla nas: wiedza częściowa nie jest
  automatycznie nieszkodliwa — trzeba to zmierzyć, nie zakładać.
- **Znany VIG bez partial evaluations też pomaga (Bouter i in. GECCO'20, §6):** wariant UCond-GG „only benefits from the
  fact that the VIG is known a-priori, which would need to be learned online in a BBO setting”. Nasz przypadek (pełna
  ewaluacja, VIG znany) jest dokładnie tym. Ostrzeżenie (§4): „The larger the clusters Cj, the less the independence
  structure imposed by the VIG is leveraged” — węzeł LR połączony z prawie wszystkim działa jak duży klaster.
- **Priory w HPO (πBO, PriorBand, DynaBO — abstrakty):** standardem jest test na **błędnych priorach**; PriorBand przy
  złym priorze startuje gorzej przy małym budżecie i dogania przy większym. Dla nas: dodać **kontrolę „graf losowy o
  tej samej gęstości”** w wariancie pewnym — inaczej nie odróżnimy zysku z treści wiedzy od zysku z samego pominięcia
  weryfikacji.
- **Evolution control (Jin, tutorial CEC'05):** częstotliwość weryfikacji surogatu: stała / po zbieżności / adaptacyjna
  wg błędu; 1/x eLyMPuS to schemat adaptacyjny. Dopasowanie częstotliwości do małego budżetu → `v007-ideas.md`.
- **Kolizja terminów:** w AutoML „gray-box HPO” = multi-fidelity / krzywe uczenia (freeze-thaw, Swersky 2014; ifBO,
  ICML 2024). W artykule definiować „gray-box w sensie Whitley/Chicano (znany VIG)”, żeby recenzent z AutoML nie
  pomylił z torem MF.

### 5.5 Rachunek oczekiwań (z mechanizmu i wzoru f2, bez danych benchmarku)

- **Leniwa dominacja przy JAHS:** wagi parametrów operacji: `none`, `skip`, `avg_pool` = 0, conv1×1 < conv3×3. Dla
  zmiany operacji na krawędzi kandydat jest ściśle gorszy na f2 w 7 z 20 uporządkowanych par (35 %). Krawędzie to 24 z
  39 kandydatów na przejście → **≈ 8 ewaluacji / przejście (~22 %)** — ale tylko od drugiego porównania danej zmiennej:
  wpis f2 powstaje z prawdziwych ewaluacji (A3 — f2 nie jest darmowe), więc przejście 1 płaci pełną cenę. Przy b = 100
  (≈ 2 przejścia) to rząd **5–10 % budżetu**. Mały zysk.
- **Świat zamknięty, f1 na JAHS:** 23 z 45 par zależnych (klika komórki 15, LR–krawędzie 6, LR–WD, WD–aug), 22
  niezależnych; aktywacja bez sąsiadów. W przejściu potwierdzającym (bez ruchów) trafia każda zmienna, której sąsiedzi
  nie zmienili się od jej wpisu — przy rzadkich ruchach to większość przejścia (do ~39 ewaluacji). To jest **główna
  dźwignia v006**, ale zależy od trafności niezależności (aktywacja, augmentacja), których nikt nie potwierdził → stąd
  znaczenie kontroli „graf losowy” i miary błędów wiedzy.

## 6. Pełne teksty (2026-11-17; dawniej `notes/articles/todo/`, rozłożone 2026-11-18 do `linkage learn/gray-box`, `linkage learn/prior knowledge`, `HPO/hyperparameter interactions`, `HPO/user priors`, `NAS/hardware cost`, `surrogates`)

Przeczytane (pypdf, tekst w całości): 14 PDF-ów. Brakują (autor nie ma dostępu): Przewoźniczek i in. GECCO'22 (dark gray,
DLED + PX), Whitley, Chicano, Goldman ECJ 2016. **Aktualizacja 2026-11-18:** GECCO'22 zdobyte i przeczytane (§8); nadal
brak tylko Whitley i in. ECJ 2016 (→ `v006-g1-decisions.md` G0-A2: zamknięte 2026-11-21 — zastąpione przez Whitley GECCO'15, `whitley2015mk`).

### 6.1 Sprostowania

- **Plik „suplement LyMPuS” to nie suplement**, tylko pełny tekst artykułu z arXiv (2604.11524v1). Sekcje S-I–S-V
  (PX, optymalizatory, Pseudocode S-3 OLyMPuS, PXrLL, problemy) — wg autora (2026-11-18) suplement nie istnieje; referencją pozostaje kod OLyMPuS.
  **Sprostowanie (2026-11-18, później):** suplement **istnieje** — 8 stron, „Supplementary document of 'Limited Perfect
  Monotonical Surrogates…'”, pobrany ze strony M. Przewoźniczka (`linkage learn/Przewoźniczek — strona autora/…, GECCO'26 —
  suplement.pdf`). Zawiera S-I (przykłady PX dla G_NL i G_NM), S-II (SLL, P3/LT-GOMEA z FIHCwLL), S-III (PXrLL, Pseudocode
  S-1, S-2) i opis iteracji OLyMPuS. Treść — §8.
- **Cytat „a linkage model that is an accurate description of the underlying additively decomposable fitness structure is
  clearly not an optimal linkage model” (NK)** pochodzi z Thierens, Bosman, GECCO'12 (*Predetermined versus Learned
  Linkage Models*, ref. [23] w artykule LyMPuS) — nie z Sadowski i in. 2013 (strona CWI pokazywała abstrakt innej
  pracy). Thierens i Bosman 2012 — ~~do zdobycia~~ zdobyte i przeczytane (§7).

### 6.2 Co wnoszą pełne teksty

| Praca | Kluczowe miejsce (cytat / treść) | Wniosek dla v006 |
|---|---|---|
| **Przewoźniczek, Tinós, Komarnicki, GECCO'23 (FIHCwLL)**, §2.1, §5 | „In Gray-box optimization, the user is supposed to support VIG, which is a binary matrix containing **only all** direct dependencies”; dark gray-box = eVIG, który „may miss some dependencies but contains only the true ones”; SLL „can report the false linkage … Such a flaw may significantly deteriorate the effectiveness” [14 = DSM quality]; §4.2: synergia SLL + ELL („Even if the ELL model is not complete yet, it may be successfully supplemented by the SLL-like information”); §5: ELL w MO „to the best of our knowledge, all these propositions use SLL” — kierunek przyszły | (1) **[WYCOFANE 2026-11-18: `v006-g0-options.md` T10, §4 — sprzeczne z G1-4; nazwa grafu → G1, T10]** ~~Nasz graf nie mieści się w żadnej kategorii promotora~~: gray-box = VIG od użytkownika, kompletny i prawdziwy; dark gray = tylko prawdziwe, niepełne; my = od użytkownika, **niepełne i możliwie fałszywe**. To trzeba nazwać w artykule (np. „knowledge-seeded dark gray-box”) i uzgodnić z promotorem. (2) Fałszywa krawędź nie psuje odpowiedzi eLyMPuS, ale **psuje linkage piramidy** (false linkage szkodzi) → blok 4. (3) Hybryda SLL + VIG (nasze E-4) ma uzasadnienie u promotora. (4) Dwukryterialny eLyMPuS z dwoma VIG to kierunek, który promotor nazwał przyszłą pracą — argument za nowością |
| **Przewoźniczek i in., GECCO'26 (LyMPuS), arXiv**, §3.1, §3.3, §5 | LyMPuS dla znanego G; eLyMPuS: „If eG contains all dependencies for x_g, i.e. C_eG = C_G, then it is guaranteed …”; 1/v: „if eG is complete, then the verification will be held more and more rarely”; OLyMPuS: PXlinkDiscovery (4 FFE na iterację), FIHC-eLyMPuS, krok ILS (perturbacja C_eG ∪ x_g), mixing z piramidą **przez PXrLL** | gwarancja poprawności jest **per zmienna** (C_eG^g = C_G^g) — uzasadnia pomijanie weryfikacji zmiennej, której sąsiedztwo jest znane w całości (świat zamknięty per zmienna). OLyMPuS używa VIG w mixing (PXrLL) — potwierdzenie pomysłu v007 |
| **Sadowski, Bosman, Thierens, GECCO'13**, §4.1, §4.2, §5 | SAT-GOMEA: FOS z klauzul formuły (white-box); „We were unable to determine if the linkage structure predetermined with SAT-GOMEA performed better than one learned by LTGA”; **„exploring the linkage by learning, or using a predetermined structure is an unnecessary overhead with small population sizes”** (losowe instancje) | przy małym budżecie (u nas b ≤ 100) linkage — uczony czy z góry — może nie pomagać w mixing; zgodne z tym, że przy b ≤ 100 mixing prawie nie zachodzi. Wiedza z góry w linkage piramidy: oczekiwać efektu najwyżej przy b ≥ 200 |
| **Baluja, IJAR 2002**, §3 (Eq. 6), §4 | wiedza ogranicza łuki; implementacja: **kara α od informacji wzajemnej dla par spoza zbioru z wiedzy** — „The severity of the penalty provides a means to convey confidence in the a priori information”; „100 % a priori” (kara dla wszystkich par spoza grafu) istotnie lepsze niż „50 %” i niż brak wiedzy; „50 %” nie zawsze istotnie lepsze od braku | **E-4 (kara +1 dla par nieznanych) to dokładnie mechanizm Baluji** — precedens do cytowania. Wiedza częściowa daje mało; wiedza „domknięta” (jak świat zamknięty) — najwięcej. Wielkość kary = pewność wiedzy (opcja: różne kary dla par ze źródłem i bez) |
| **Hauschild, Pelikan, Sastry, Goldberg, ECJ 2012**, §3, §4.4, §5.2 | przegląd: miękki bias (Schwarz & Ocenasek 2000 — prior network) vs **twarde ograniczenia** (Mühlenbein & Mahnig 2002; Baluja) — „less important with soft model restrictions … than with hard model restrictions which strictly disallow some dependencies”; za mocne ograniczenia szkodzą (próg p_min); walidacja krzyżowa, by nie uczyć i nie testować na tych samych instancjach | świat zamknięty = twarde ograniczenie (ryzyko przy błędnej wiedzy), świat otwarty = miękkie. Literatura EDA: twarde działa, gdy wiedza trafna, miękkie jest bezpieczniejsze → oba warianty v006 mają precedens; kontrola błędnej wiedzy konieczna |
| **van Laarhoven 2017**, §3.1, Fig. 4 | „Suppose that for a given value of λ the optimal learning rate is η*. … This implies that η* must be proportional to 1/λ” + Fig. 4 (optymalny LR z walidacji krzyżowej w funkcji λ) | para LR–WD: ZALEŻNA, źródło **mocne** (teoria + eksperyment) |
| **Goyal i in. 2017**, §2 | „Linear Scaling Rule: When the minibatch size is multiplied by k, multiply the learning rate by k. All other hyper-parameters (weight decay, etc.) are kept unchanged”; reguła załamuje się we wczesnym treningu (warmup) i powyżej ~8k | LR–batch (NHB): ZALEŻNA, mocna. Uwaga: „weight decay kept unchanged” — to **nie** jest dowód niezależności WD–batch, tylko praktyka |
| **Hernández-García, König 2018**, abstrakt / §1 | WD i dropout „can dramatically deteriorate the performance if the hyperparameters are not carefully tuned for the architecture and data set”; augmentacja nie wymaga ponownego strojenia | WD–augmentacja: ZALEŻNA (umiarkowana); **WD–architektura: ZALEŻNA** (nowa para, umiarkowana) |
| **HW-NAS-Bench (Li i in. ICLR 2021)**, §3.2 | energia Edge GPU: cała sieć kompilowana (optymalizacja przepływu) i **mierzona** czujnikiem zasilania, średnia z 50 przebiegów | f2 NB201 nie jest sumą operacji z definicji pomiaru → NIEZNANA (razem z nn-Meter: fuzja jąder) |
| **nn-Meter (MobiSys 2021)**, §1–§2 | metody operatorowe „sum up the latencies of all operators”, a latencja modelu < suma (fuzja) | jak wyżej; dotyczy też czasu treningu (NHB, FCNet) tylko pośrednio → NIEZNANA |
| **Chicano, Whitley, Sutton GECCO'14** (slajdy w PDF) | dla k-ograniczonych funkcji ulepszający ruch w kuli Hamminga w O(1) dzięki znanemu VIG | analogia teoretyczna do FIHC-LyMPuS: znany VIG = taniej znaleźć ulepszający ruch; do Related Work |
| **πBO (ICLR 2022)**, §3 | prior „can be inaccurate or even misleading”; wpływ priora **wygasa** (π(x)^{β/n}); testy z priorami złymi | kontrola „graf błędny” to standard; wygasanie zaufania do wiedzy = pomysł do `v007-ideas.md` |
| **PriorBand (NeurIPS 2023)**, §4–§5 | eksperymenty good/bad prior; „not sampling from the prior works best for misleading priors. 50 % random sampling works quite robustly” | protokół: wariant z grafem dobrym i złym (losowym); przy złej wiedzy oczekiwać straty przy małym budżecie |
| **Jin 2005**, §4.2 | evolution control: brak / stała (individual- vs generation-based) / adaptacyjna; bez kontroli surogat prowadzi do **false optimum** | świat zamknięty bez weryfikacji = „no evolution control” dla par niezależnych → ryzyko fałszywego lokalnego optimum FIHC; łagodzi to E-3 a (wynik FIHC oceniany naprawdę) i `CheckCircuits`, ale nie gwarantuje optymalności → mierzyć |

### 6.3 Nowe pozycje do zdobycia

Stan 2026-11-18: pozycje 1, 3, 4, 5 zdobyte i przeczytane (§7); 2 nie istnieje.

1. ~~Thierens, Bosman, GECCO'12~~ — przeczytane, §7.
2. ~~Suplement LyMPuS (S-I–S-V)~~ — ~~nie istnieje~~ → **istnieje**, pobrany ze strony autora artykułu 2026-11-18, przeczytany (§8).
3. ~~Przewoźniczek, Komarnicki, Tinós, FOGA'25~~ — przeczytane, §7.
4. ~~Przewoźniczek, Frej, Komarnicki, GECCO'20 (jakość DSM)~~ — przeczytane, §7.
5. ~~Schwarz, Očenášek 2000; Mühlenbein, Mahnig 2002~~ — przeczytane, §7.
6. ~~GECCO'22 (dark gray)~~ — przeczytane, §8. ~~Nadal brak: Whitley i in. ECJ 2016~~ (→ G0-A2: zastąpione przez Whitley GECCO'15).

### 6.4 Co z tego wynika dla pytań G1

- **G1-1′ (świat zamknięty / otwarty; rozstrzygnięte przez K-2):** literatura EDA zna oba (twarde vs miękkie); twarde daje najwięcej przy
  trafnej wiedzy (Baluja „100 %”), szkodzi przy błędnej (Hauschild: za mocne ograniczenia). Gwarancja eLyMPuS jest
  per zmienna → możliwy wariant pośredni: **świat zamknięty per zmienna** — zmienna bez weryfikacji, gdy jej całe
  sąsiedztwo uznajemy za znane. Mapowanie nazw „gray / dark gray / nasz” — do promotora (→ G1, T10).
- **Źródła:** LR–WD i LR–batch — mocne (pełne teksty); LR–krawędzie (Chen) — umiarkowane; WD–aug, WD–architektura —
  umiarkowane; f2 poza JAHS — NIEZNANA (HW-NAS-Bench mierzy całą sieć).
- **Warianty (blok 4):** kontrola „graf losowy / błędny” ma precedens (πBO, PriorBand); linkage piramidy: wiedza jako
  kara (Baluja), brak korzyści z linkage przy małych populacjach (Sadowski: „unnecessary overhead with small population sizes”); „b ≥ 200” to nasze przełożenie [MÓJ WNIOSEK] [P9, 2026-11-22], fałszywe krawędzie szkodzą linkage (FIHCwLL [14]).

## 7. Druga partia pełnych tekstów (2026-11-18)

PDF-y: `notes/articles/linkage learn/` i `linkage learn/prior knowledge/`. Wszystkie przeczytane w całości.

| Praca (sekcje) | Co mówi (cytat / wynik) | Co z tego dla v006 |
|---|---|---|
| **Thierens, Bosman, *Predetermined versus Learned Linkage Models*, GECCO'12**, §2.2, §3.3, §4 | GOMEA z FOS z góry (MPM, ADM = dokładna kopia struktury addytywnej, LN = sąsiedztwo, LT stałe) vs uczone LT. Onemax, trap: MPM z góry najlepsze. NK-S1: „a linkage model that is an accurate description of the underlying additively decomposable fitness structure is clearly not an optimal linkage model”; ADM skaluje się bardzo źle, LN lepiej, uczone LT najlepsze od ℓ ≥ 400; „Being able to learn a different linkage tree each generation … is a vital ingredient”. MAXCUT: uczone LT < FFE niż ADM (wszystkie krawędzie) | Wniosek potwierdzony z pełnego tekstu (wcześniej z abstraktu). Dla linkage piramidy (blok 4): **nie zastępować uczonego drzewa grafem wiedzy** — nawet idealna struktura przegrywa przy nakładaniu się zależności. Zostawić wiedzę jako bias (E-4). Uwaga skali: ℓ = 25–400 i 10⁴–10⁸ FFE, u nas ℓ ≈ 10–15 i b ≤ 1000 — przy prostej strukturze (onemax / trap) model z góry wygrywał, więc przy naszym małym ℓ efekt może być odwrotny niż w NK |
| **Przewoźniczek, Komarnicki, Tinós, *Empirical Linkage Discovery in Bi-Objective Optimization*, FOGA'25**, §1, §3.1–3.2, §4.3 | Zależności skalaryzacji ważonej „neither necessarily a subset nor a superset” sumy zależności celów (rozkłady: complete, left, right, LeftRight, **middle** — niezależne w obu celach, zależne w ich kombinacji). Czebyszew / PBI tworzą sztuczne zależności. BO-DGGA (VIG dla danego w) > BO-DGGA-Sum (suma zależności obu celów) na UFLP i problemach „middle”; na standardowych benchmarkach (rozkłady complete) — równe. Dla problemów rzeczywistych ELL „can not discover that two variables are independent for any range of w” | (1) **Nasze FIHC akceptuje na dominancji** (`v005/p3/fihc.py`, D-1), nie na skalaryzacji → dokładne porównanie w każdym celu osobno wystarcza do dokładnej decyzji o dominancji; problem „middle” nas bezpośrednio **nie dotyczy** (do potwierdzenia przez promotora i w karcie G2 jako W-…; → `v006-g1-decisions.md` G0-A1, otwarte — nie weszło do maila a–d). (2) Nasza suma VIG w linkage piramidy (Z-E7) to odpowiednik BO-DGGA-Sum — na problemach „complete” bez straty, ale nie jest „prawdą” o strukturze; zapisać w Limitations. (3) Niezależności **nie da się empirycznie potwierdzić** — jedynym jej źródłem jest wiedza → argument za wkładem v006 (zasiewanie niezależności). (4) Kierunek MO-P3 (losowe w na climbera) + eLyMPuS per w → `v007-ideas.md` |
| **Przewoźniczek, Frej, Komarnicki, *On Measuring and Improving the Quality of Linkage Learning…*, GECCO'20**, §4, §6.2–6.3 | Miara Fill (ułamek prawdziwych zależności wśród top-k wpisów DSM, tylko problemy addytywnie separowalne). Sztuczny linkage: minimalna jakość wystarczająca P3 / LT-GOMEA 0,4–1,0 zależnie od problemu (trap: 0,9–1; bimodalne: 0,5–0,6); poniżej progu skuteczność **spada gwałtownie**. P3 z **idealnym linkage od początku** (St.Dec.5, 1200 bit): 40 % sukcesów (vs 3 % bez) — za wysoka piramida, niska presja selekcji. ULI: zewnętrzny, nieobciążony linkage poprawia linkage optymalizatora | (1) Efekt jakości linkage jest progowy — mały błąd grafu może być bez znaczenia, duży katastrofalny → kontrola „graf błędny” powinna mieć **kilka poziomów błędu**, nie jeden (blok 4). (2) Miara Fill / odsetek trafnych par grafu — kandydat na metrykę (blok 5), choć u nas struktura nakłada się (Fill jej nie obejmuje). (3) Idealny linkage nie naprawia słabości samego P3 — zgodne z G0 §3 (budżet zjada jedno rozwiązanie) |
| **Mühlenbein, Mahnig, IJAR 31(3) 2002**, §9–§11 | FDA (struktura z definicji funkcji) vs LFDA (struktura uczona z danych). Hybryda dla bipartycji grafu: „we consider for our BN only those edges which are also edges of the given graph” — **twarde ograniczenie** kandydatów do krawędzi grafu, uczenie wewnątrz. Liczba użytych krawędzi BN spada z 984 do 56 (z 5064 w grafie) w 10 generacjach. Lokalne przeszukiwanie (Kernighan–Lin) „essential for all population based search methods”; UMDA + KL zaskakująco dobre | Precedens **świata zamkniętego jako twardego ograniczenia** z poprawną wiedzą (graf = definicja problemu, więc pewny). Różnica: u nich wiedza jest kompletna z definicji (gray-box w sensie FIHCwLL), u nas nie. Rola lokalnego przeszukiwania zbieżna z rolą FIHC w P3 |
| **Schwarz, Očenášek, *A Problem Knowledge-Based Evolutionary Algorithm KBOA for Hypergraph Bisectioning*, 2000** (miejsce publikacji niepodane w PDF), §5–§7 | Trzy sposoby użycia wiedzy: (a) prior struktury p(B\|ξ) = c·κ^δ, δ = liczba krawędzi BN spoza hipergrafu (**miękka kara**); (b) prior parametrów — „not too promising”; (c) **wstrzyknięcie klastrów z grafu do populacji początkowej**. Sama kara (1 % KBOA) daje „a slight increase of convergence speed”; główny zysk z (c): BOA osiąga podobny cut dopiero przy ~5× większej populacji. „we have no exact knowledge about the degree of independence between non-adjacent nodes” | (1) Kara za krawędzie spoza grafu = nasze E-4 (miękki bias) — **mały efekt** także u nich. (2) Ich stanowisko wobec niezależności = **świat otwarty**. (3) Największy zysk z wiedzy przyszedł nie z modelu linkage, lecz z **inicjalizacji rozwiązań** → pomysł do `v007-ideas.md` (start FIHC / pierwszych climberów z konfiguracji wynikających z wiedzy) — poza zakresem v006 |

### 7.1 Co się zmienia w pytaniach G1

- **G1-1′ (rozstrzygnięte przez K-2):** oba warianty mają teraz pełne precedensy — twardy (Mühlenbein, Mahnig; wiedza kompletna z definicji) i
  miękki (Schwarz, Očenášek; jawnie świat otwarty). Żaden nie miał wiedzy niepełnej **i** twardej jednocześnie — to
  właśnie nasz wariant „pewny”.
- **Blok 3 (dwa cele):** dominancja w FIHC chroni przed problemem „middle” (FOGA'25) — warto to wpisać jako własność
  W-… i zapytać promotora, czy się zgadza (→ G0-A1).
- **Blok 4 (warianty):** kontrola „graf błędny” z kilkoma poziomami błędu (próg jakości, GECCO'20); wiedza w linkage
  piramidy tylko jako bias, nie zamiast drzewa (GECCO'12); spodziewany efekt kary mały (KBOA, Baluja „50 %”).
- **Blok 5 (metryki):** odsetek trafnych par grafu względem par wykrytych przez eLyMPuS (odpowiednik Fill).

## 8. Trzecia partia: prace ze strony M. Przewoźniczka (2026-11-18)

PDF-y: `notes/articles/linkage learn/Przewoźniczek — strona autora/` (28 plików; wersje ACM GECCO'21, '22, '26 od autora
v006 z `todo/`, porównane z kopiami ze strony: tekst identyczny poza numerami stron i drobiazgami bibliografii → kopie ze
strony usunięte). Przeczytane w całości: 4 prace poniżej. Pozostałe 24 pliki — tylko pobrane.

| Praca (sekcje) | Co mówi (cytat / wynik) | Co z tego dla v006 |
|---|---|---|
| **Przewoźniczek, Komarnicki, Frej, *Direct linkage discovery with empirical linkage learning*, GECCO'21** (`przewozniczek2021dled`), §4, Def. 1, Tw. 1, §5, §6.1–6.2 | DLED: zależność g–h, gdy przełączenie h poprawia f w jednym z (x, x z przełączonym g), a w drugim nie (warunek (3), 2n+2 FFE na gen). Def. 1 (problemy addytywne z nakładaniem): **directly linked** (wspólne I_j), **linked** (łańcuch), **„not linked (independent)”**. Tw. 1: DLED zgłasza tylko pary directly linked (dowód przez addytywność). P3-DLED: prawdopodobieństwo wykrywania per gen 1 → ·0,5 po każdym użyciu, reset do 1 po nowej zależności lub podwojeniu piramidy. §6.1–6.2: budżet **czasowy** (12 h), bo przy fitness caching warunek stopu w FFE „may be unfair” / „does not seem reliable” | (1) Definicja niezależności u promotora = brak bezpośredniego **i** pośredniego powiązania w rozkładzie addytywnym — pojęcie strukturalne, mocniejsze niż nasze (por. GECCO'26 niżej). (2) Harmonogram 1, ½, ¼… z resetem po odkryciu to przodek 1/x z eLyMPuS — do opisu pochodzenia weryfikacji w karcie G2. (3) Argument promotora, że FFE nie mierzy kosztu uczciwie przy cache'owaniu — wspiera nasz wątek kosztu optymalizatora (`project_optimiser_cost_argument`) |
| **Przewoźniczek, Tinós, Frej, Komarnicki, *On turning Black- into Dark Gray-optimization…*, GECCO'22** (`przewozniczek2022darkgray`), §1, §2, §3.1, Tw. 3.2 | §1: „Using Gray-box mechanisms in Black-box optimization is denoted here as **Dark Gray Optimization**. Dark Gray Optimization refers only to the improvements on the optimizer level.” Dwa błędy linkage: **false linkage** (niezależne uznane za zależne) i **missing linkage**; ELL „proven never to report the false linkage” → empiryczny VIG = **partial VIG** G_p = (V, E_p), E_p ⊂ E, albo complete VIG. Tw. 3.2 (Walsh): jeśli PX poprawi lub pogorszy **oba** dzieci, VIG nie jest kompletny i brakuje krawędzi między maską a resztą. §3.1: „no model-building technique proposed so far can detect that the current model is missing some of the dependencies” | (1) Definicja dark gray-box do Related Work (brakowało jej). (2) Nasz graf wiedzy o zależnościach, jeśli prawdziwy, jest dokładnie **partial VIG** z tej pracy — tylko źródłem krawędzi jest wiedza, a nie ELL; to zgodne ze słowami promotora (K-1, „prawdziwa, ale niekompletna”). Graf, który może zawierać false linkage, wychodzi poza tę definicję (patrz §6.2, FIHCwLL) |
| **Przewoźniczek, Frej, Komarnicki, Prusik, Tinós, *Obtaining Partition Crossover masks using SLL for … noised optimization problems with hidden variable dependency structure*, GECCO'26** (`przewozniczek2026noisedpx`), §2.1, §2.4, §4 | §2.1: dwa rodzaje zależności. **Non-linearity check**: f(x)+f(x^{g,h}) ≠ f(x^g)+f(x^h). **Non-monotonicity check** (klauzule C1–C6, Munetomo, Goldberg 1999 [11]; wersja czulsza [15]): przełączenie h zmienia, czy przełączenie g poprawia / pogarsza / nie zmienia f. Przykład: f = (onemax)² ma **pełny** G_NL i **pusty** G_NM. §2.4: problem zaszumiony f_noised = f_true + f_noise (przykład: selekcja cech oceniana treningiem klasyfikatora); „noised problems are frequently characterized by VIGs that are full graphs, because even a very low noise volume may raise dependencies between all variable pairs [13]”; trzeba wykryć zależności f_true, a zależności z szumu **zignorować** („the dependency structure of f_true can be considered hidden”); non-monotonicity check jest „significantly more resistant” na szum niż non-linearity. §4 (I1, I2): szum nie powinien przesuwać dobrych optimów lokalnych; główna trudność szumu to zależności, „which do not help solve the considered instance”. Wynik: przy rosnącym szumie eVIG optymalizatorów z FIHCwLL robi się pełny i tracą przewagę; ich SLL-owy PX-OM nie | (1) **Nasze „zależność w sensie eLyMPuS” = zależność non-monotoniczna** (G_NM) — mamy formalną nazwę i źródło. (2) **Test addytywności f2 (R², §C.2 raportu) sprawdza non-linearity, czyli warunek za mocny**: f2 może być nieaddytywne, a mimo to bez zależności non-monotonicznych (jak (onemax)²); właściwą miarą jest D_rank. (3) Szum: nasze f1 na NHB (jeden seed) to dokładnie f_noised z „zamrożonym” f_noise; stanowisko autorów — zależności z szumu są dla optymalizacji zbędne i psują VIG (pełny graf). To częściowo odpowiada na pytanie 3 do promotora (§K): pytać już konkretniej (patrz niżej). (4) Ich problem z szumem jest z definicji deterministyczny (f_noise(x) stałe dla x) — tak jak nasze tablice |
| **Suplement LyMPuS (GECCO'26)**, S-I–S-III | S-I: przykłady PX — dla iloczynu podfunkcji G_NL pełny, G_NM = prawdziwa struktura; niepełny eG_NM daje maskę, po której oba dzieci są gorsze → wiadomo, że brakuje zależności. S-II: P3 / LT-GOMEA z FIHCwLL łączą DSM z eG_NM tak, że „the true dependencies are dominating”. S-III: PXrLL (Pseudocode S-1, S-2) — rekurencyjne szukanie genu, od którego zależy niepełna maska; **bez gwarancji** znalezienia („in contrast to the other dependency discovery procedures proposed in this work, it does not guarantee finding the dependency”); OLyMPuS: PXlinkDiscovery 4 FFE na iterację | (1) Potwierdza, że eG w LyMPuS to eG_NM. (2) Łączenie DSM z eG_NM tak, by prawdziwe zależności dominowały, to precedens dla naszego E-4 (kara +1 dla par nieznanych) — mocniejszy niż Baluja, bo od promotora. (3) PXrLL bez gwarancji — do Limitations, jeśli v007 przejmie mixing przez VIG |

### 8.1 Co to zmienia

- **Pojęcie zależności.** W raporcie `v006-g0-domain-knowledge.md` (§B.1, §C.1) nazwać nasze pojęcie „zależność
  non-monotoniczna (G_NM, klauzule C1–C6; Przewoźniczek i in. GECCO'26 §2)” i odróżnić od non-linearity. Wynik: test
  addytywności f2 nie jest testem niezależności w sensie eLyMPuS (tylko warunkiem wystarczającym); decyduje D_rank.
- **Niezależność.** Dwie definicje u promotora: strukturalna (GECCO'21 Def. 1: brak łańcucha w rozkładzie addytywnym) i
  empiryczna (brak krawędzi w G_NM). Nasza wiedza „negatywna” (G1-5) to twierdzenie o braku krawędzi w G_NM.
- **Szum (R6, §C.1 raportu).** Literatura promotora traktuje zależności z szumu jako szkodliwe dla optymalizacji, ale
  eLyMPuS gwarantuje poprawną odpowiedź tylko względem funkcji takiej, jaka jest (z szumem). Napięcie: graf wiedzy o
  f_true (np. „LR nie zależy od e2”) może być fałszywy dla f_noised (jeden seed) → błędne odpowiedzi z pamięci w
  wariancie negatywnym. To konkretna treść pytania 3 do promotora.
- **Sprawdzone przy okazji w kodzie v005** (`implementation/lib/src/p3net/v005/elympus.py:86-87, 95`): weryfikacja
  porównuje `_ordering` = znaki f[i] − f[0], czyli każdą wartość **tylko z wartością 0**, a odpowiedź z pamięci (l. 93)
  porównuje dowolną parę (bieżąca vs kandydat). Odwrócenie porządku dwóch wartości ≠ 0 bez zmiany względem 0 nie zostanie
  wykryte. Znane ograniczenie uogólnienia k-arnego (archiwum: `lympus-nas-adaptation-validation.md`, zastrzeżenie 4: „not a
  full k-value ranking or ordering consistency check”). Dla v006 (nowy kod w `p3net/v006/`): **do decyzji autora** (2026-11-21: = pytanie d) do M. Przewoźniczka; robocze stanowisko „tak”), czy
  weryfikować pełny porządek (wszystkie pary), co odpowiada mierze D_rank.

## Źródła

- Przewoźniczek, Chicano, Tinós, Komarnicki, GECCO'26 — `notes/articles/linkage learn/Limited Perfect Monotonical Surrogates constructed using.pdf` (§3.1, Pseudocode 1–5)
- [Hauschild, Pelikan et al., Using Previous Models to Bias Structural Learning in hBOA (ECJ 2012)](https://api.crossref.org/works/10.1162%2FEVCO_A_00056); [Pelikan, Hauschild, Transfer Learning, Soft Distance-Based Bias, and hBOA (arXiv 1203.5443)](https://arxiv.org/pdf/1203.5443)
- [Chicano, Whitley, Ochoa, Tinós, One million variable NK landscapes (GECCO 2017)](https://www.cs.stir.ac.uk/~goc/papers/one-million-nk-gecco2017.pdf); [Chicano, Gray-box optimization for million variable pseudo-Boolean problems (slajdy)](https://exhauro.uma.es/sites/default/files/inline-files/chicano-cimo2018.pdf)
- [GOMEA — predetermined FOS vs LT (CWI)](https://ir.cwi.nl/pub/22078); [MAX-SAT, TU Delft](https://repository.tudelft.nl/file/File_464cee3a-3459-4037-9053-e66711f3bb36)
- [Bouter, Alderliesten, Bosman, partial evaluations (ECJ 2020)](https://ir.cwi.nl/pub/30344/30344.pdf); [RV-GOMEA linkage (GECCO 2017)](https://ir.cwi.nl/pub/26553/GECC1115.pdf); [conditional linkage (GECCO 2020)](https://ir.cwi.nl/pub/30061/30061.pdf)
- [Baluja, Using a priori knowledge to create probabilistic models for optimization (IJAR 2002)](https://www.bohrium.com/paper-details/using-a-priori-knowledge-to-create-probabilistic-models-for-optimization/812435790557609986-2574); [Baluja 2006 (DBLP)](https://dblp1.uni-trier.de/rec/series/sci/Baluja06.html)
- [Gardner et al., Discovering and exploiting additive structure for BO (AISTATS 2017)](https://www.cs.toronto.edu/~rgrosse/aistats2017-additive.pdf); [Jenatton et al., BO with tree-structured dependencies (ICML 2017)](https://www.amazon.science/publications/bayesian-optimization-with-tree-structured-dependencies); [Tree-structured additive models (arXiv 2012.13088)](https://arxiv.org/pdf/2012.13088)
- [Goyal et al., Accurate, Large Minibatch SGD (arXiv 1706.02677)](https://arxiv.org/abs/1706.02677); [van Laarhoven, L2 Regularization versus Batch and Weight Normalization (arXiv 1706.05350)](https://arxiv.org/pdf/1706.05350); [Arora et al. NeurIPS 2020 (arXiv 2010.02916)](https://arxiv.org/pdf/2010.02916v1)
- [Chen, Wu, Wang, Hanin, Principled Architecture-aware Scaling of Hyperparameters (ICLR 2024)](https://arxiv.org/pdf/2402.17440)
- [Are NAS Benchmarks Well Designed? Operation importance (arXiv 2303.16938)](https://arxiv.org/pdf/2303.16938)
- [Bouter, Maree, Alderliesten, Bosman, Conditional linkage models in RV-GOMEA (GECCO 2020) — pełny tekst](https://ir.cwi.nl/pub/30061/30061.pdf); [Bouter, Alderliesten, Bosman, Exploiting partial evaluations (ECJ) — pełny tekst](https://ir.cwi.nl/pub/30344/30344.pdf)
- [Sadowski, Bosman, Thierens, On the usefulness of linkage processing (GECCO 2013) — abstrakt](https://ir.cwi.nl/pub/22078)
- [nn-Meter (MobiSys 2021)](https://microsoft.com/en-us/research/uploads/prod/2021/05/nn-Meter-Mobisys21.pdf)
- [Hernández-García, König, Data augmentation instead of explicit regularization (arXiv 1806.03852)](https://arxiv.org/pdf/1806.03852)
- [PriorBand (NeurIPS 2023)](https://proceedings.nips.cc/paper_files/paper/2023/file/1704fe7aaff33a54802b83a016050ab8-Paper-Conference.pdf); [DynaBO (arXiv 2511.02570)](https://arxiv.org/pdf/2511.02570v2)
- [Jin, Rasheed — surrogate-assisted EC tutorial (CEC 2005)](https://ieee-tf-ecidue.cug.edu.cn/JinRasheed-CEC05-Tutorial.pdf)
- [In-Context Freeze-Thaw BO (ICML 2024) — „gray-box” w AutoML](https://arxiv.org/html/2404.16795v3)
- [van Rijn, Hutter, Hyperparameter Importance Across Datasets (KDD 2018)](https://arxiv.org/abs/1710.04725v2)
- [Przewoźniczek et al. — linkage learning: ILS with LL (arXiv 2410.01583)](https://arxiv.org/pdf/2410.01583); [DSM quality (PWr)](https://www.kssk.pwr.edu.pl/paper/1156)
