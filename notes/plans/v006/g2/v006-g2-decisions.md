# v006 G2 — decyzje autora przy kartach

Rejestr decyzji podjętych w G2 (karty). Decyzje G1: `../g1/v006-g1-decisions.md`. Każda decyzja dostaje w karcie
numer D-… i własność W-….

**Status: G2 zamknięte 2026-11-26 (decyzja autora „sprawdź i zrób”, 2026-11-26; ostatnia decyzja: podział seedów
NB201 → plan G2-D12 D1).** Zrobione: karty N-1, N-6, Q-1, karta grafu,
protokół i raport przeglądu (`../v006-sources/domain-graph-lit-report.md`), kolumna literatury tabeli par
(`lit/pairs_literature.csv`), `refs.bib` (+93), fakty karty N-1 §6 (2 sprawdzone, 1 częściowo — `total_time`
bez danych instancji docelowej; kody komórki do testu W-N10 w G3). Poza G2: skrypt listy par (G3/G4), pomiar D i N
(G6a), kodowanie z promotorem (między G6a i G6b), G2-D13 MDE → surowa różnica (prerejestracja).
~~**Status: G2 otwarte 2026-11-24.**~~ ~~Otwarte: definicja szczegółów ramienia MO-LS w karcie (G2-D1), treść karty Q-1
(G2-D3), karty N-1 i N-6 (bez decyzji, reguły stopu z U-2 i U-4 (3)).~~ → Decyzje G2-D1–G2-D12 podjęte 2026-11-24.
Zostaje: pisanie kart (Claude), w tym sprawdzenie trzeciego seeda NB201 (G2-D2a) i rozbieżności MLP / XGBoost (G2-D12);
decyzje warunkowe G2-D12 stosowane tylko przy regule stopu.
**Karty G2 zatwierdzone (2026-11-24 – 2026-11-25):** `../v006-sources/nashpobench2plus.md`, `p3net-gate-quantile.md`,
`elympus-domain-graph.md`, `domain-graph-lit-protocol.md`, `domain-graph-pairs.md` (szkielet). Zostają zaległości G2-D13
(MDE i FWER dla H1′ — na „uruchom”) oraz wypełnianie tabeli par wg jej §5.

## G2-D1. Ramię kontrolne z local search

- **Stan:** decyzja autora 2026-11-24: opcja (b).
- **Uzupełnia:** U-5 (2) (`../g1/v006-g1-decisions.md`), Plan (b-1).
- **Kontekst.** M. Przewoźniczek (U-3a): local search może czasem dać tyle co test niemonotoniczności. W v005 istnieje
  MO-LS (`implementation/lib/src/p3net/v005/baselines/mo_ls.py:1-9`) [SPR]: Den Ottelander i in., EMO 2021, karta
  `notes/archive/v005/plans/v005-sources/mo-ls.md` (zatwierdzona 2026-10-16); losowy start, losowa skalaryzacja λ, jedna
  runda po zmiennych, restart.
- **Opcje.** (a) rekordy MO-LS z v005 (seedy 62–91), koszt 0, n = 30, wyniki oglądane; **(b) MO-LS, kod v005 bez zmian,
  nowe runy na seedach testowych 122–181, te same przestrzenie i budżety co ramiona G;** (c) nowy local search (FIHC z P3
  z restartami), nowy kod i karta.
- **Treść.** MO-LS jako ramię toru G: kod v005 równy `c674c91e` co do AST (R2-D17), seedy 122–181, przestrzenie
  i budżety ramion G, na II-Plus 60 runów. **Porównanie KG vs MO-LS eksploracyjne**: ~~poza rodziną Holma~~ poza rodziną H1′ / H2′ (po b-1 rodzina sekwencyjna, bez Holma (poprawka opisowa 2026-11-28, decyzja autora; recenzja 3), 3A F15), bez wpływu na
  moc H1′; raport: efekt (δ Cliffa i surowa różnica), IQR, liczba runów i runów z wynikiem.
- **Koszt.** ≈ +600 runów (9 × 60 + 60) [MÓJ RACHUNEK, analogicznie do 7 × 9 × 60 + 4 × 60 w Plan (b-1)]; ≈ +2,6–3,1
  worker-h [SZACUNEK: średni koszt runu z Plan (b-1); MO-LS może być tańszy]. Runy główne 4 020 → 4 620; tor G
  ≈ 17,4–20,9 → ≈ 20,0–24,0 worker-h [SZACUNEK].
- **Literatura:** Den Ottelander i in., EMO 2021 (PDF w `notes/articles/NAS/`, klucz `denottelander2021localsearch`).
- **Ryzyko.** Ramię eksploracyjne nie daje twierdzenia potwierdzającego; przejście na potwierdzające wymaga zmiany
  rodziny Holma i nowego rachunku mocy.
- **W:** (i) konfiguracja MO-LS bajtowo jak w v005 poza seedem, przestrzenią i budżetem; (ii) seedy 122–181; (iii)
  porównanie KG vs MO-LS ~~poza rodziną Holma~~ poza rodziną H1′ / H2′ (po b-1 rodzina sekwencyjna, bez Holma (poprawka opisowa 2026-11-28, decyzja autora; recenzja 3), 3A F15) w prerejestracji; (iv) log jak dla innych ramion.
- **Źródło:** decyzja autora 2026-11-24. **Data:** 2026-11-24.

## G2-D2a. Walidacja filtra B

- **Stan:** decyzja autora 2026-11-24: opcja (a). ~~Treść niżej w wersji pod NKG~~ → **zmiana 2026-11-24 (decyzja autora 2026-11-24, po klasyfikacji b-1): miara na krawędziach KG, bez reguły stopu** (na końcu wpisu).
- **Uzupełnia:** U-4 (4).
- **Treść.** Kontrola mechanizmu (`CLAUDE.md` §3), tylko na źródłach. Wzorzec: graf z wartości uśrednionych po seedach
  (to widzi bieg, U-4 (3)). Porównanie: graf z jednego seeda z dokładnym znakiem vs z filtrem B. Miary: odsetek
  fałszywych niezależności (groźny błąd: pominięcie weryfikacji) i fałszywych zależności, z liczbami par. Kalibracja c
  (U-4 (1)) i walidacja na rozłącznych seedach. JAHS pominięty (~~brak szumu~~ szumu nie da się zmierzyć: jedna ewaluacja surogatu, N = 0; szum danych colorectal „zamrożony” w surogacie (poprawka opisowa 2026-11-28, decyzja autora; recenzja 3A F10)). Interpretacja zapisana
  w prerejestracji przed danymi. **Reguła stopu:** jeśli B zwiększa odsetek fałszywych niezależności względem
  dokładnego znaku, stop do decyzji autora przed zamrożeniem.
- **Odrzucone:** (b) analiza potwierdzająca z testem i marginesem (brak źródła marginesu).
- **Status wobec zakazu liczenia:** to nie są runy ramion G, więc nie wchodzi do listy EX1–EX6 (A11); to tani pomiar
  CPU na danych nietestowych, dopisany do listy wyjątków `v006-plan.md:25`.
- ~~**[otwarte]:** czy NB201 ma trzeci seed obok 777 i 888 (NIESPRAWDZONE); bez niego kalibracja i walidacja na NB201
  wymagają innego podziału (do karty).~~ → **Sprawdzone 2026-11-26** (NATS-Bench tss, `hp="200"`, tylko metadane
  `get_dataset_seeds`, tylko zbiory źródłowe cifar100 i ImageNet16-120; losowa próbka 300 architektur, seed 20261126):
  seed 999 ma **168/300 (56 %)** architektur, pozostałe 132 tylko 777 i 888; identycznie dla obu zbiorów [SPR].
  Trzeci seed jest więc dostępny **tylko dla podzbioru** architektur. Wybór: kalibracja c / walidacja na podzbiorze
  z seedem 999 albo plan G2-D12 D1 (walidacja krzyżowa cifar100 ↔ ImageNet16-120) — ~~**[otwarte, decyzja autora]**~~
  → **decyzja autora 2026-11-26: plan G2-D12 D1** (c kalibrowane na szumie cifar100 z seedów 777/888, walidacja na
  ImageNet16-120, i odwrotnie; wszystkie architektury, bez selekcji po dostępności seeda 999). Odrzucone: podzbiór
  z seedem 999 (56 % architektur, ryzyko błędu selekcji).
- **Koszt:** pomiary D i N na źródłach powstają w kroku 3 procedury G1-6; koszt dodatkowy mały [SZACUNEK,
  NIESPRAWDZONE], podany przed startem.
- **Zmiana 2026-11-24 (po klasyfikacji b-1).** Przy b-1 ramiona NKG wypadają (Plan (b-1)); fałszywa krawędź KG kosztuje tylko trafienia pamięci (LyMPuS Tw. 1, G1-O7), a brakującą eLyMPuS odkrywa sam. ~~Miary: odsetek fałszywych niezależności i fałszywych zależności; reguła stopu przy wzroście fałszywych niezależności.~~ → **Miara:** zbiór krawędzi top q* z filtrem B i bez niego porównany z wzorcem ze średniej po seedach: zgodność (Jaccard) i liczby krawędzi fałszywych i brakujących, osobno dla f1 i f2. Raport opisowy, **bez reguły stopu**. Odrzucone: ta sama miara z regułą stopu (brak źródła progu); pozostawienie wersji pod NKG.
- **Źródło:** decyzja autora 2026-11-24. **Data:** 2026-11-24.

## G2-D2b. Leave-one-source-out

- **Stan:** decyzja autora 2026-11-24: opcja (a). **Zmiana 2026-11-24 (decyzja autora 2026-11-24, po klasyfikacji b-1): przenoszenie krawędzi KG zamiast niezależności** (na końcu wpisu).
- **Uzupełnia:** U-5 (1).
- **Treść.** W rodzinach z co najmniej dwoma źródłami (JAHS 2, FCNet 3, NB201 2; G1-O7) graf z jednego źródła
  przewiduje niezależności na drugim; nigdy z danymi instancji docelowej. NHB (jedno źródło, G1-15) pominięty. Miara:
  odsetek przeniesionych niezależności potwierdzonych na odłożonym źródle, z liczbą par. Raport opisowy; interpretacja
  zapisana w prerejestracji przed danymi: niska trafność osłabia w tekście twierdzenie o przeniesionej niezależności.
- **Odrzucone:** (b) bramka z progiem (próg bez źródła).
- **Status wobec zakazu liczenia:** jak G2-D2a (lista `v006-plan.md:25`, nie EX).
- **Zmiana 2026-11-24 (po klasyfikacji b-1).** ~~Miara: odsetek przeniesionych niezależności potwierdzonych na odłożonym źródle.~~ → **Miara:** odsetek krawędzi top q* z jednego źródła, które są też krawędziami top q* na odłożonym źródle (i odwrotnie), z liczbą krawędzi, osobno dla f1 i f2. Interpretacja w prerejestracji przed danymi: niska zgodność osłabia w tekście twierdzenie o przenoszeniu struktury zależności (G1-11). Odrzucone: usunięcie G2-D2b; pozostawienie miary na niezależnościach.
- **Źródło:** decyzja autora 2026-11-24; M. Przewoźniczek, U-3a (potwierdzenie na źródłach wystarcza). **Data:**
  2026-11-24.

## G2-D3. Bramka kwantylowa (Q-1)

- **Stan:** decyzja autora 2026-11-24: opcja (a), z dopowiedzeniem.
- **Kontekst.** P3NetGate v005 (`implementation/lib/src/p3net/v005/methods.py:27-31`, `p3/engine.py:15-16`) [SPR]
  wykonuje prawdziwą ewaluację, gdy predykcja zostaje przyjęta (porównanie, nie kwantyl). Reguła kwantylowa: Bartnik,
  `bartnik.py:73-75` (α-kwantyl historii, wzór 6.2) [SPR].
- **Treść.** Karta `v006-sources/p3net-gate-quantile.md` z dokumentów v005 (`p3net.md` D-3 a, `p3net-surrogate.md` §5,
  prerejestracja v005 Q2 b). **Dopowiedzenie autora:** tam, gdzie dokumenty milczą, Claude odpowiada regułą Bartnik
  (bez pytania); pytanie do autora tylko wtedy, gdy reguła Bartnik nie daje odpowiedzi. Każde takie uzupełnienie
  oznaczone w karcie jako „z reguły Bartnik (G2-D3)”.
- **Źródło:** decyzja autora 2026-11-24. **Data:** 2026-11-24.

## G2-D5. Rozbieżności w kodowaniu tabeli par

- **Stan:** decyzja autora 2026-11-24: opcja (b).
- **Uzupełnia:** procedura G1-6, krok 5; G1-V16, G1-12.
- **Treść.** Autor i M. Przewoźniczek kodują niezależnie; kappa liczona **przed** dyskusją; potem dyskusja;
  przypadki nierozstrzygnięte dostają stan „brak źródła”, nigdy „niezależna”.
- **Odrzucone:** (a) sam konsensus; (c) trzecia osoba.
- **Uzasadnienie:** uwaga M. Przewoźniczka (U-3a): niezależność trudniej wykazać; asymetria kosztu błędu z G1-O7.
- **Przypomnienie (`CLAUDE.md` §1):** przed krokiem 1 procedury G1-6 powtórzyć wyszukiwanie Scholar / DBLP.
- **Źródło:** decyzja autora 2026-11-24. **Data:** 2026-11-24.

## G2-D4. Karty II-Plus (N-1, N-6)

- **Stan:** bez decyzji (decyzja autora 2026-11-24: „-”). Reguły stopu: U-2 (brak danych na granice f2), U-4 (3)
  (determinizm adaptera II-Plus).

## G2-D6. Wyszukiwanie literatury do tabeli par (procedura G1-6, krok 1)

- **Stan:** decyzja autora 2026-11-24: opcja (a) (rekomendacja przyjęta).
- **Treść.** Claude pisze protokół (zapytania, bazy, kryteria) i zapytania; autor uruchamia je w Scholar i DBLP
  i przekazuje wyniki. Wyniki wyszukiwarki webowej Claude'a tylko jako „źródło wtórne” (`CLAUDE.md` §1).
- **Odrzucone:** (b) wyszukiwanie przez Claude'a; (c) całość po stronie autora.
- **Źródło:** decyzja autora 2026-11-24. **Data:** 2026-11-24.
- **Zmiana 2026-11-25 (decyzja autora, AskUserQuestion; zastępuje „autor uruchamia” tylko dla kolumny DBLP):**
  DBLP przeszukuje Claude skryptem przez API (`lit/dblp_search.py`; surowy JSON + CSV + log z datą UTC), przesiew
  po tytułach robi Claude, autor sprawdza próbkę. Scholar bez zmian (autor). Odstępstwo od protokołu §3 do raportu.
  **Sprawdzenie 2026-11-25 12:27:** API DBLP (`dblp.org` i `dblp.uni-trier.de`) odpowiada stroną anty-botową
  (Anubis, HTTP 202, HTML zamiast JSON) dla każdego testowanego User-Agenta → skrypt w obecnej postaci nie działa.
  ~~Dalszy sposób przeszukania DBLP: [otwarte].~~ → DBLP przeszukał autor w przeglądarce 2026-11-25 (zrzuty ekranu;
  decyzja autora 2026-11-25), przesiew po tytułach: Claude; wynik w `lit/screening_abstracts.md` §3a i raporcie
  `../v006-sources/domain-graph-lit-report.md`.

## G2-D7. Kryteria włączenia prac do tabeli par

- **Stan:** decyzja autora 2026-11-24: opcja (b) (rekomendacja przyjęta).
- **Treść.** Włączamy pomiary interakcji par (np. fANOVA, ablacje) i reguły analityczne łączące dwa HP (np. skalowanie
  LR z batch size, Goyal i in., PDF w `notes/articles/HPO/hyperparameter interactions/`); typ źródła kodowany w tabeli.
  Wykluczone: szara literatura (blogi, zalecenia bez pomiaru) oraz wyniki zmierzone na instancjach docelowych (G1-T6).
- **Odrzucone:** (a) tylko pomiary; (c) z szarą literaturą.
- **Źródło:** decyzja autora 2026-11-24. **Data:** 2026-11-24.
- **Zastosowanie 2026-11-25 (decyzja autora, AskUserQuestion):** Klein, Hutter 2019 (*Tabular benchmarks for joint
  architecture and hyperparameter optimization*, FCNet) wykluczony z tabeli par — mierzy na instancjach docelowych
  FCNet (E2); w tekście tylko jako źródło benchmarku, z adnotacją (jak Hirose 2021, protokół §7 p. 1).

## G2-D8. Reguły przełożenia tekstu źródła na stan pary (procedura G1-6, krok 2)

- **Stan:** zatwierdzone przez autora i M. Przewoźniczka 2026-11-24 (wg autora, na czacie).
- **Treść** (projekt Claude'a, [MÓJ WNIOSEK], przyjęty bez zmian):
  - **R-1.** Zmierzona interakcja pary dla danego celu → „zależna (nieliniowo)”.
  - **R-2.** Reguła analityczna łącząca dwa HP → „zależna”.
  - **R-3.** Zmierzony brak interakcji danej pary → „niezależna”.
  - **R-4** (dawne R1-e). Ta sama najlepsza wartość na różnych zbiorach ≠ zależność.
  - **R-5.** Brak wzmianki → „brak źródła”.
  - **Kodowanie zgodności.** Literatura mierzy zwykle interakcję nieliniową, a my zależność w sensie niemonotoniczności
    (U-3a, pytanie 3). Brak nieliniowości oznacza brak niemonotoniczności, więc R-3 jest bezpieczne. Nieliniowość nie
    oznacza niemonotoniczności (np. mnożenie przez stałą), więc „zależna” z literatury przy D > N = „zgodne”, przy
    D ≤ N = „sprzeczne”, bez uznawania tego za błąd literatury. Dotyczy G1-13 (nasza interpretacja bez bezpośredniego
    źródła).
- **Źródło:** decyzja autora 2026-11-24; zatwierdzenie M. Przewoźniczka przekazane przez autora. **Data:** 2026-11-24.

## G2-D9. Pozycje bloków N i Q w wierszach G2–G9 planu

- **Stan:** decyzja autora 2026-11-24: opcja (b) (rekomendacja przyjęta).
- **Treść.** Każdy wiersz G2–G9 w `v006-plan.md` wymienia ID pozycji N i Q; treść zostaje w blokach N i Q (jedna wersja
  prawdy).
- **Odrzucone:** (a) przeniesienie treści do wierszy i usunięcie bloków; (c) bez zmian.
- **Data:** 2026-11-24.

## G2-D10. Nazwa toru G

- **Stan:** decyzja autora 2026-11-24 (rekomendacja przyjęta).
- **Treść.** Litera G zostaje; tytuł: „Tor G — eksperyment główny (P3-eLyMPuS z wiedzą dziedzinową, bloki N i Q)”.
  ID bez zmian.
- **Data:** 2026-11-24.

## G2-D11. Bramka kwantylowa: predykcje historii przy surogacie względnym (Q-1)

- **Stan:** decyzja autora 2026-11-24: opcja (a) (rekomendacja przyjęta).
- **Kontekst.** Bramka v005 nie ma kwantyla (`notes/archive/v005/plans/v005-sources/p3net.md`, Z-G1; prerejestracja v005
  §8.5 pkt 5) [SPR]. Reguła Bartnik (G2-D3) progowała predykcje historii surogatu absolutnego (RF); surogat P3Net jest
  względny (`predict_chain(anchor, …)`).
- **Treść.** Przy każdym kroku cała historia prawdziwie ocenionych rozwiązań jest przewidywana względem tej samej kotwicy
  co kandydat (bieżące rozwiązanie); kwantyl liczony z tych predykcji.
- **Odrzucone:** (b) kwantyl prawdziwych wartości historii (błąd modelu przesuwa próg); (c) kotwica w samej pozycji
  historii (zdegenerowane).
- **Odpowiedzi z dokumentów lub reguły Bartnik (G2-D3), bez pytania:** kandydat przechodzi, gdy na każdym celu jego
  predykcja jest lepsza niż (1 − α)-kwantyl predykcji ocenionych (Bartnik Z-B1′, `implementation/lib/src/p3net/v005/bartnik.py:13-16`);
  α = 1 na starcie, × γ = 0,999 po iteracji bez zmiany archiwum, reset po zmianie (B5, `bartnik.py:7-8`); iteracja =
  przejście nowego rozwiązania przez piramidę (analogia Z-B3); przeuczanie po każdej prawdziwej ewaluacji (karta S-7 a,
  Bartnik B6; kod v005 przeuczał przed poziomem, karta wygrywa wg G2-D3); decyzja po ewaluacji na prawdziwych
  wartościach wg D-1 b (D-3 a); bramka tylko dla kroków zmieniających rozwiązanie, z poprawnym genotypem, w mieszaniu
  po pierwszym FIHC (Z-G1, W17); stop po 1 000 kolejnych iteracjach bez nowej prawdziwej ewaluacji (Bartnik B7).
- **Koszt:** ≤ 350 predykcji na krok [SZACUNEK].
- **Data:** 2026-11-24.

## G2-D12. Decyzje warunkowe (stosowane tylko przy regule stopu)

- **Stan:** decyzja autora 2026-11-24 (rekomendacje przyjęte z góry).
- **C1, brak opublikowanych danych na granice f2 II-Plus (U-2):** najpierw zakresy z artykułu Hirose i in. (tabele,
  rysunki); potem czasy treningu z NAS-HPO-Bench-II, z ujawnieniem. Granice z predykcji surogatu na siatce zakazane
  (nowe spojrzenie na instancję docelową, `CLAUDE.md` §3).
- **C2, niedeterministyczny adapter II-Plus (U-4 (3)):** wymusić determinizm (tryb eval, stały seed, CPU); jeśli się nie
  da, cache pierwszej wartości genotypu w runie, z ujawnieniem. Odrzucone: traktowanie jako zaszumionego (s > 1).
- **D1, NB201 bez trzeciego seeda (G2-D2a):** walidacja krzyżowa: c kalibrowane na szumie cifar100, walidacja na
  ImageNet16-120, i odwrotnie. Odrzucone: kalibracja i walidacja na tych samych seedach.
- ~~**Do sprawdzenia w karcie N-1:** rozbieżność „surogat MLP” (`v006-plan.md`, N-1) vs „surogat XGBoost” (G1-V13 (i))
  — NIESPRAWDZONE.~~ → **Sprawdzone** (2026-11-24, potwierdzone 2026-11-26): oba są prawdziwe — „we used a multilayer
  perceptron (MLP) … to predict accuracy, and extreme gradient boosting (XGBoost) to predict training time”
  (`scratchpad/iiplus.txt`, sekcja IV-A, wiersze 435–439) [SPR]; f1 (MLP), f2 (XGBoost).
- **Data:** 2026-11-24.

## G2-D13. Skutki b-1 dla wpisów G1 (zaległości)

- **Stan:** decyzje autora 2026-11-24 (R2-D11) i zaległości do wykonania.
- **Źródło zakresu:** `../g1/v006-g1-validation-fixes-4-addendum-5.md` §4.4 („Decyzje, które zmienia (b-1) przed G6a”) [SPR].
- **R2-D11:** rozstrzygnięte 2026-11-24 — JAHS do 100 ewaluacji opisowo, tablice i II-Plus cały run (rejestr G1, R2-D11).
- **A2:** traci przedmiot (rejestr G1, A2).
- ~~**[otwarte, do wykonania] R2-D1, A9:** tabele interpretacji dla H1′ (KG vs V0, horyzont 350) i H2′ (KG vs KG-losowy). Claude pisze razem z kartą `elympus-domain-graph.md`, autor zatwierdza; wchodzą do prerejestracji.~~ → **wykonane:** karta grafu §9 (zatwierdzona 2026-11-24); przekreślenie na polecenie autora 2026-11-28.
- ~~**[otwarte, do wykonania] A1:** MDE i FWER testu (B) dla H1′ przy K = 10. Rachunek syntetyczny CPU; start tylko na „uruchom” autora, koszt podany przed startem.~~
  → **A1 wykonane 2026-11-25** (start na „uruchom” autora; zapis na „zapisz” 2026-11-25). **Tylko model syntetyczny**,
  nie dane. Skrypt `calc/h1p_power.py` (tryb `all`), wyniki `calc/h1p_power_grid.json`, `calc/h1p_mde.json`,
  `calc/h1p_fwer.json`, log `calc/h1p_run.log` (exit 0, koniec 13:04). Model: kopuła gaussowska na seed, K = 10,
  n = 60, horyzont 350 (brak celu = 351), cenzurowanie 0,108 (przeniesione z modelu A1, nie re-estymowane), test (B)
  wg A1 kroki 1–9 (1 999 zamian, p = (1 + c)/2000), master seed 20261122 (moc: [20261122, 2013, i]; FWER:
  [20261122, 2014, i]). Siatka: σ_KG ∈ {1, 2}, ρ ∈ {0; 0,5; 0,7; 0,85; 0,95}.
  - **FWER** (R = 10 000 na punkt, błąd MC ±0,0022). *global_null* (wszystkie ramiona równe; FWER = błąd I rodzaju
    H1′): σ = 1: 0,0512 / 0,0533 / 0,0484 / 0,0446 / 0,0507; σ = 2: 0,0526 / 0,0498 / 0,0518 / 0,0556 / 0,0548
    (kolejno ρ). *h1_alt_h2_null* (δ1 = 0,3, H1′ odrzucone w 100 %; KG = KG-losowy; FWER = błąd I rodzaju H2′;
    bramka H1′ z przybliżenia normalnego (A) — skrót opisany w docstringu): σ = 1: 0,0482 / 0,0524 / 0,0474 /
    0,0524 / 0,0473; σ = 2: 0,0529 / 0,0513 / 0,0504 / 0,0500 / 0,0562. Zakres 0,045–0,056; średnia 20 punktów
    0,0511 ± 0,0005 [MÓJ RACHUNEK]. Wniosek [MÓJ WNIOSEK]: FWER ≈ 0,05, lekkie przekroczenie do ~0,056 przy σ = 2;
    zgodne z A1 (bez zdania „kontroluje FWER na 0,05 we wszystkich układach”).
  - **MDE** (δ Cliffa przy mocy 0,8; R = 1 000 na punkt; interpolacja liniowa na siatce δ ∈ {0,02; 0,03; 0,045;
    0,06; 0,08; 0,10}; niepewność ≈ ±0,005 [SZACUNEK]): σ = 1: 0,096 / 0,070 / 0,054 / 0,040 / 0,024; σ = 2:
    0,098 / 0,077 / 0,067 / 0,057 / 0,050 (kolejno ρ). Przełożenie na surową różnicę w ewaluacjach: wymaga
    założonego rozkładu czasu do celu — [otwarte].
  - Koszt rzeczywisty: ~5 h zegara (07:51–13:04), powyżej podanego wcześniej szacunku 1–1,7 h.
- **Data:** 2026-11-24.

## G2-D14. Uzupełnienie reguł przełożenia (agregacja, R-6, R-3 analityczna, LLM) — kolumna literatury tabeli par

- **Stan:** decyzje autora 2026-11-26 (AskUserQuestion; rekomendacje Claude'a przyjęte). Uzupełnia G2-D8 (R-1–R-5
  bez zmian).
- **Agregacja źródeł:** stan pary = stan większości prac (liczonych po pracach, nie twierdzeniach); jedno lub więcej
  źródeł przeciwnych → flaga „źródła sprzeczne (k z n)” z listą prac; remis → „brak źródła” (G2-D5: nierozstrzygnięte
  nigdy „niezależna”).
- **R-6 (przekład niebezpośredni):** twierdzenie o harmonogramie zamiast stałej wartości (np. harmonogram batch size),
  o zmiennej zastępczej (np. szum wejścia zamiast augmentacji) albo o niestandardowej parametryzacji (np. μP) nie wchodzi
  do stanu pary; wpis z flagą „przekład niebezpośredni”. Uzasadnienie: nasze przestrzenie mają stałe wartości HP
  i standardową parametryzację.
- **R-3 analityczna:** niezależność wyprowadzona analitycznie → „niezależna” (symetrycznie do R-2), typ „reguła”.
- **Twierdzenia tylko o transformerach/LLM:** wchodzą do stanu z flagą („w tym tylko LLM: k”); obok stan bez nich
  (analiza wrażliwości).
- **Źródło:** decyzje autora 2026-11-26. **Data:** 2026-11-26.
