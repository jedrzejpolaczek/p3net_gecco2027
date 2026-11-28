# v006 G0: wiedza dziedzinowa a nasze przestrzenie (2026-11-18, wersja 3)

Zmiany w wersji 3 (po dyskusji A.2 i lekturze prac M. Przewoźniczka): wyjaśnione, czym są R1–R6 i co jest cytatem (A.2);
podsumowanie każdego rodzaju z kontekstem; R4 uzupełnione o Pushaka i Hoosa §2.9; R5 = f2, nie „koszt” ogólnie; R6 z
definicją tablicy, seeda i szumu; A.3 o GECCO'21, '22, '26 i suplemencie LyMPuS; nazwa naszego pojęcia zależności
(non-monotoniczna, B.1); ograniczenie weryfikacji w v005 (B.1); test addytywności f2 to warunek wystarczający, nie
konieczny (C.1, C.2); decyzje G1-5, K-1, K-2 w D. Uzupełnienie tego samego dnia: zmienne binarne vs k-arne, oznaczenia
C_g^G i Theorem 1, droga (ii) jako wariant pośredni (B.1); skąd jeden seed na NHB (B.2); założenie I1 przy szumie (C.1);
pytania a–d do promotora i pytanie o seed NHB (D).

## 0. Po co ten dokument i jak go czytać

**Cel v006** [autor]: P3Net + eLyMPuS + graf wiedzy dziedzinowej ma zużyć **mniej ewaluacji** przy tej samej lub
lepszej jakości (wszystkie zmienne, oba cele f1 i f2). Dlaczego graf w ogóle mógłby oszczędzać ewaluacje, wynika z
mechanizmu eLyMPuS — opisanego w §B.1. Ten dokument nie zakłada, który rodzaj wiedzy pomoże; to ma wyjść z §C–§D.

**Plan pracy autora** (2026-11-18), według którego dokument jest ułożony:
1. co mówi literatura (bez przekładania na nasze przestrzenie) — **część A**;
2. co mamy: mechanizm, na którym wiedza ma działać, i nasze przestrzenie; kto je badał — **część B**;
3. zestawienie: jak opisy z literatury przekładają się na pojęcie zależności, którego używa eLyMPuS; mapowanie na
   każdą przestrzeń i każdą grupę par zmiennych; lekkie eksperymenty kontrolne tam, gdzie źródło nie opisuje naszej
   przestrzeni — **część C**;
4. dopiero na końcu wnioski — **część D**.

**Oznaczenia pochodzenia** (każde zdanie merytoryczne ma jedno):
- **[ŹRÓDŁO: …]** — co praca mówi (cytat lub wynik; miejsce w pracy);
- **[DEFINICJA]** — wynika z definicji przestrzeni lub z kodu (plik podany);
- **[POMIAR Lx]** — nasz lekki eksperyment kontrolny (§C.2);
- **[MÓJ WNIOSEK]** — rozumowanie Claude'a, do dyskusji.

**f1 i f2** bez dopisku = definicje artykułu: f1 = błąd walidacyjny po pełnym treningu, f2 = koszt modelu, inny w każdej
przestrzeni (`chapters/problem_formulation/main.tex`, `chapters/setup/main.tex`). Konkretne znaczenie w danej
przestrzeni zawsze dopisuję, np. „f2 na FCNet, czyli czas treningu”.

**„Koszt” ma w projekcie dwa znaczenia** i tu chodzi tylko o pierwsze:
- **f2 = koszt modelu** (liczba parametrów, czas treningu, energia — zależnie od przestrzeni, B.2);
- **zużycie zasobów przez optymalizator** (czas, pamięć, CPU) — mierzone osobno, osobny wkład artykułu; ten dokument go
  nie dotyczy.

**Pojęcia używane od części A** (wprowadzone tu, bo pojawiają się przed opisem przestrzeni w B):
- **tablica** (tabular benchmark) — plik, w którym autorzy z góry wytrenowali każdą konfigurację z siatki i zapisali
  wyniki; optymalizator nie trenuje, tylko odczytuje f1 i f2. Tablice: NHB, FCNet, NB201;
- **surogat** — model (u nas XGBoost w JAHS), który przewiduje wynik treningu; deterministyczny, bez seedów;
- **seed** — liczba ustawiająca losowość treningu (inicjalizacja wag, kolejność danych); autorzy tablic trenowali każdą
  konfigurację kilka razy z różnymi seedami;
- **szum** — różnica wyniku tej samej konfiguracji między seedami (losowość treningu, nie konfiguracja).

---

# CZĘŚĆ A. Co mówi literatura

## A.1 Przeczytane źródła i na czym badały

| Źródło (klucz `refs.bib`) | Plik | Co badali (model, dane) |
|---|---|---|
| Hirose, Yoshinari, Shirakawa, NAS-HPO-Bench-II, ACML 2021 (`hirose2021nashpobenchii`) | `notes/articles/NAS/` | komórka NB201-podobna (4 operacje) + LR (8) + batch (6), CIFAR-10, 12 epok, 3 seedy — **to jest nasza przestrzeń NHB** |
| Hirose i in., NAS-HPO-Bench-II-Plus, IEEE Access 2026 (`hirose2026nashpobenchiiplus`) | `notes/articles/NAS/` | rozszerzenie NHB: 6 HP, surogaty, czas inferencji na 4 urządzeniach |
| Bansal i in., JAHS-Bench-201, NeurIPS 2022 D&B (`bansal2022jahsbench`; tekst główny) | `notes/articles/NAS/` | komórka NB201 + LR, WD, aktywacja, TrivialAugment, fidelity; surogat XGBoost — **nasza przestrzeń JAHS** |
| Dong, Yang, NAS-Bench-201, ICLR 2020 (`dong2020nasbench201`) | `notes/articles/NAS/` | 15 625 komórek, jeden zestaw HP dla wszystkich — **nasza przestrzeń NB201** |
| Klein, Hutter, Tabular Benchmarks…, arXiv 1905.04970, 2019 (`klein2019tabular`) | `notes/articles/NAS/` (dodany 2026-11-18) | sieć 2-warstwowa, 4 zbiory regresji UCI, siatka 62 208 konfiguracji, 4 seedy — **nasza przestrzeń FCNet** |
| Pushak, Hoos, AutoML Loss Landscapes, ACM TELO 2(3) 2022 (`pushak2022automl`) | `notes/articles/HPO/hyperparameter interactions/` (preprint) | m.in. **ta sama siatka FCNet** (Klein, Hutter) + 4 inne modele AutoML |
| Chen, Wu, Wang, Hanin, ICLR 2024 (`chen2024architectureaware`) | `notes/articles/HPO/hyperparameter interactions/` | MLP, CNN i **komórki NB201** (CIFAR-10/100, ImageNet16) z LR dobieranym pod architekturę |
| Zela, Klein, Falkner, Hutter 2018 (`zela2018towards`) | `notes/articles/NAS/MO-NAS/` | ResNet-owa przestrzeń + HP, CIFAR-10, fANOVA |
| Goyal i in. 2017 (`goyal2017largeminibatch`) | `notes/articles/HPO/hyperparameter interactions/` | ResNet-50, ImageNet, duże batche |
| van Laarhoven 2017 (`vanlaarhoven2017l2`) | jw. | sieci z normalizacją (BN/WN), CIFAR-10 |
| Hernández-García, König 2018 (`hernandezgarcia2018augmentation`) | jw. | CNN (All-CNN, WRN), CIFAR, augmentacja vs WD/dropout |
| Li i in., HW-NAS-Bench, ICLR 2021 (`li2021hwnasbench`) | `notes/articles/NAS/hardware cost/` | koszt sprzętowy komórek NB201 na 6 urządzeniach — **źródło naszego f2 na NB201** |
| Zhang i in., nn-Meter, MobiSys 2021 (`zhang2021nnmeter`) | jw. | opóźnienie sieci mobilnych na urządzeniach brzegowych |
| Akiba i in. 2019 (Optuna, `akiba2019optuna`); Falkner i in. 2018 (BOHB, `falkner2018bohb`); Ozaki i in. 2022 (MOTPE, JAIR 73, `ozaki2022motpe`; plik nazwany „2020”, treść = wersja JAIR, s. 1209–1250) | `notes/articles/HPO/` | optymalizatory HPO — użyte tylko w R4 (jak zakładają niezależność) |
| Przewoźniczek i in. GECCO'21, '22, '26 i suplement LyMPuS (`przewozniczek2021dled`, `przewozniczek2022darkgray`, `przewozniczek2026noisedpx`, `przewozniczek2026lympus`) | `notes/articles/linkage learn/Przewoźniczek — strona autora/` | linkage learning, definicje zależności — użyte w R6 i A.3 |

Przejrzane, bez stwierdzeń o relacjach zmiennych: NAS-Bench-101, Bag of Baselines, Yang i in. 2020 (*NAS evaluation is
frustratingly hard*), Den Ottelander i in. (*Local Search is a Remarkably Strong Baseline*; NB201 wprost pominięte,
„We did not consider NAS-Bench-201”).

## A.2 Co źródła mówią — pogrupowane według **rodzaju stwierdzenia**

**Czym są R1–R6.** To nie wnioski, tylko **moja klasyfikacja** stwierdzeń ze źródeł według tego, *jakiego rodzaju* jest
stwierdzenie. Nagłówek rodzaju nie twierdzi, że coś zachodzi — mówi tylko, jakie stwierdzenia są pod nim zebrane.
Klasyfikacja jest potrzebna, bo każdy rodzaj przekłada się na pojęcie zależności eLyMPuS inaczej (wyjaśnione w §C.1).

**Struktura każdego rodzaju:** R1, R2, … — rodzaj (moja etykieta); R1-a, R1-b, … — para lub temat, którego stwierdzenie
dotyczy; **[ŹRÓDŁO: …]** — co mówi źródło. **Dosłowne są tylko fragmenty w cudzysłowie „…”**; reszta wpisu [ŹRÓDŁO] to
moje streszczenie ze wskazaniem miejsca w pracy. Na końcu rodzaju — **podsumowanie z samej literatury** (bez przekładania
na nasze przestrzenie; to robi część C).

### Rodzaj R1: stwierdzenia o tym, czy najlepsza wartość zmiennej zależy od innej zmiennej

- **R1-a. LR–batch.**
  [ŹRÓDŁO: Goyal i in. 2017, §2] „Linear Scaling Rule: When the minibatch size is multiplied by k, multiply the learning
  rate by k. All other hyper-parameters (weight decay, etc.) are kept unchanged.” ResNet-50, ImageNet; reguła załamuje
  się we wczesnym treningu i przy bardzo dużych batchach.
  [ŹRÓDŁO: Hirose i in. 2021, §4.1–4.2, Fig. 3; test accuracy, średnia z 3 seedów, 12 epok] na NHB „the mean test
  accuracy degrades when using a large batch size and a small learning rate or vice versa”; reguła skalowania „is also
  valid in our dataset on average”.
- **R1-b. LR i batch – architektura.**
  [ŹRÓDŁO: Hirose i in. 2021, §4.3, Fig. 5] na NHB „the best-performed ratio [|B|/η] differs depending on the
  architectures, i.e., the best combination of the learning rate and batch size are different”. Trzy grupy komórek
  (w grafie skompresowanym: węzły `none` usunięte, węzły skip zastąpione krawędziami): grupa 1 — „one direct edge”
  (krawędź wejście→wyjście), najlepszy stosunek ≈ 320; grupa 2 — co najwyżej jedna ścieżka z samych poolingów i ≥ 1
  konwolucja, ≈ 10 240; grupa 3 — reszta, ≈ 1280. „the architecture topology information may be useful to determine
  the best training hyperparameters”.
  [ŹRÓDŁO: Chen i in. 2024, abstrakt, §3, §4.3] maksymalny LR zależy od głębokości, szerokości, rozmiaru jądra i wzorca
  połączeń; na NB201 LR dobrany pod architekturę zmienia ranking architektur („current rankings in these benchmarks
  can be easily broken”). Ograniczenia autorów (§5): skalowanie od szerokości, zależność od głębokości poza wczesnym
  treningiem, **zależność od głębokości przy warstwach normalizacji**.
  [ŹRÓDŁO: Hirose i in. 2026, §V.C, Fig. 6] na NHB-II-Plus najlepszy optymalizator i LR różnią się między architekturami
  frontu Pareto.
  [ŹRÓDŁO: Dong, Yang 2020, „Limitation regarding to hyper-parameter optimization”] „the optimal configuration of H may
  vary for different architectures. In NAS-Bench-201, we use the same configuration for all architectures” —
  przypuszczenie, bez pomiaru.
- **R1-c. LR–WD.** [ŹRÓDŁO: van Laarhoven 2017, §3.1, Fig. 4] „Suppose that for a given value of λ the optimal learning
  rate is η* … This implies that η* must be proportional to 1/λ” (sieci z normalizacją wag); Fig. 4 — optymalny LR z
  walidacji krzyżowej w funkcji λ, CIFAR-10.
- **R1-d. WD/dropout – architektura i dane.** [ŹRÓDŁO: Hernández-García, König 2018, abstrakt] WD i dropout „can
  dramatically deteriorate the performance if the hyperparameters are not carefully tuned for the architecture and data
  set”; augmentacja „does not require hyperparameter re-tuning”. Nie podają, które WD jest najlepsze przy czym.
- **R1-e. Najlepsza konfiguracja między zbiorami danych.** [ŹRÓDŁO: Klein, Hutter 2019, §4.3, Tab. 4] na FCNet najlepsze
  init LR = 0.0005 na wszystkich 4 zbiorach, a aktywacje i rozmiary warstw różnią się między zbiorami. (To porównanie
  między zbiorami, nie między zmiennymi.)

**Podsumowanie R1.** Literatura daje **kandydatów na krawędzie grafu wiedzy o zależnościach**: LR–batch, LR–architektura
(oraz batch–architektura), LR–WD, WD–architektura. Gotowego grafu dla przestrzeni takich jak nasze nikt nie zbudował.
Większość stwierdzeń zmierzono na innych sieciach (ResNet-50/ImageNet, CIFAR-10); bezpośrednio na naszej przestrzeni —
tylko Hirose (NHB). Czy stwierdzenia przenoszą się na nasze przestrzenie — §C.

### Rodzaj R2: „ważność” i „interakcje” w sensie dekompozycji wariancji (fANOVA)

**Kontekst: co to fANOVA.** Tak analizowali FCNet Klein i Hutter oraz Pushak i Hoos. FCNet to tablica (§0) z f1 dla
wszystkich 62 208 konfiguracji 9 zmiennych; f1 = błąd walidacyjny (MSE) po treningu. fANOVA (functional ANOVA) bierze
wszystkie wartości f1 i dzieli ich rozrzut (wariancję) na części [ŹRÓDŁO: Pushak, Hoos 2022, §2.8: „It decomposes the
variance observed in the performance into components associated with each hyper-parameter individually and with their
interactions”]:
- **efekt jednej zmiennej** — część rozrzutu f1 tłumaczona samą tą zmienną (np. samym LR);
- **interakcja pary** (np. LR × batch) — część, której nie tłumaczy suma „efekt LR + efekt batcha”: wpływ LR na f1 jest
  inny przy różnych batchach;
- **interakcja rzędu n** — to samo dla n zmiennych naraz.

- [ŹRÓDŁO: Klein, Hutter 2019, §4.1, Fig. 3; Protein] w całej przestrzeni init LR ma największą ważność, ale ważności
  pojedynczych HP i par są małe, co „indicates that the benchmarks exhibit higher order interaction effects”; w top 1 %
  i top 10 % konfiguracji „other hyperparameters also become important”. Wśród 10 najważniejszych par (trzy panele: top
  1 %, top 10 %, wszystkie) 5–6 par zawiera init LR (z rozmiarami warstw, aktywacjami, dropoutem, batchem, schedule).
- [ŹRÓDŁO: Pushak, Hoos 2022, §4–5, Tab. 4–5; FCNet] 19,90–24,27 % krajobrazu zależy od interakcji wszystkich 9 HP;
  fANOVA przypisuje 17,01–28,58 % wariancji interakcjom 6. rzędu, a 0,15–4,50 % efektom pojedynczych HP.
- [ŹRÓDŁO: Zela i in. 2018, Fig. 2] LR ważny przy każdym budżecie; interakcja liczby bloków rezydualnych z długością
  CutOut zmienia się z budżetem; „close interaction between good architectural choices and hyperparameters on the one
  hand, and the runtime budget on the other”.
- [ŹRÓDŁO: Bansal i in. 2022, §4] na JAHS optymalizacja łączna jest lepsza niż samo HPO i sam NAS (z losowo ustaloną
  drugą częścią). Analizy par zmiennych w tekście głównym nie ma.

**Podsumowanie R2.** Na FCNet każda zmienna osobno tłumaczy tylko 0,15–4,5 % rozrzutu f1, a interakcje sześciu zmiennych
naraz 17–29 % (dla porównania na XGBoost pojedyncze zmienne tłumaczą 58,94 %; Pushak, Hoos §5). Po ludzku: na FCNet wpływ
jednej zmiennej na błąd prawie zawsze zależy od ustawienia **wielu innych zmiennych jednocześnie**. Init LR jest
najważniejszy i występuje w większości najważniejszych par. Ograniczenie tego rodzaju: fANOVA mówi, *o ile* zmienia się f1,
nie — czy zmienia się *najlepsza wartość* lub porządek wartości zmiennej (§C.1).

### Rodzaj R3: kształt krajobrazu

**Kontekst.** „Krajobraz” = f1 jako funkcja konfiguracji. **Wycinek 1D** = ustalamy wszystkie zmienne oprócz jednej i
patrzymy na f1 przy kolejnych wartościach tej jednej; **unimodalny** = ma jedno minimum (f1 spada do jednej najlepszej
wartości i rośnie dalej, bez kilku osobnych dołków). Szukanym wynikiem autorów nie było minimum lokalne, tylko najlepsza
konfiguracja całej tablicy (optimum globalne); unimodalność to cecha krajobrazu, którą mierzyli. Jeśli przekroje mają jedno
minimum, optymalizacja po jednej zmiennej nie utyka w dołkach — stąd ich test „każda zmienna raz”.

- [ŹRÓDŁO: Pushak, Hoos 2022, abstrakt, §4–5; FCNet i 4 inne modele] prawie wszystkie wycinki 1D i 2D są unimodalne;
  procedura „optymalizuj każdy HP raz, w losowej kolejności” daje konfiguracje „statistically tied with optimal in all of
  the n-dimensional AutoML loss landscapes that we studied”; autorzy tłumaczą to tym, że silne interakcje leżą daleko od
  optimum.
- [ŹRÓDŁO: Klein, Hutter 2019, §4.2, Tab. 3; Protein] zmiana jednego HP najlepszej konfiguracji pogarsza błąd testowy
  o 0,4–7,1 %, z wyjątkiem aktywacji (relu→tanh: +33,5 % i +39,9 %).

**Podsumowanie R3.** Pozorna sprzeczność z R2: interakcje są silne, a optymalizacja po jednej zmiennej dochodzi do
optimum. Autorzy tłumaczą to tak: fANOVA mierzy interakcje w **całej** przestrzeni, a silne interakcje leżą głównie w
złych rejonach, daleko od optimum; blisko optimum zmiana jednej zmiennej mało przesuwa najlepsze wartości pozostałych
(„most of these interactions are relatively benign from the perspective of a hyper-parameter optimizer”, §5). Nasz pomiar
tej procedury na tablicy FCNet daje słabszy wynik niż u nich (§C.2, L1).

### Rodzaj R4: stwierdzenia o **niezależności**

**Kontekst: zależność, a w kontrapunkcie niezależność** (pełna definicja w §B.1). *Zależność* w sensie eLyMPuS: przy
ustalonych pozostałych zmiennych zmiana wartości v potrafi zmienić **porządek** wartości g (która wartość g jest lepsza od
której). Przykład zmierzony na NHB (§C.2, L2): przy batchu 16 najlepszy LR = 0,00625, przy batchu 512 — 0,1.
*Niezależność* to stwierdzenie odwrotne i **o wszystkich kontekstach naraz**: przy każdym ustawieniu pozostałych zmiennych i
każdej wartości v porządek wartości g jest ten sam; v może przesuwać f1 nawet bardzo, byle nie zmieniała, która wartość g
jest lepsza (najprostszy przypadek: f = a(g) + b(v)).

- [ŹRÓDŁO: Hirose i in. 2026, opis pomiaru czasu inferencji] „Since inference time is independent of the training
  hyperparameters, we can provide a lookup table of inference times for a given architecture.” — wynika z definicji
  (inferencja nie używa HP treningu); nie dotyczy f1.
- [ŹRÓDŁO: Hernández-García, König 2018, abstrakt] augmentacja „does not require hyperparameter re-tuning”.
- [ŹRÓDŁO: Pushak, Hoos 2022, §2.9 „Optimizing Hyper-Parameters Independently”] **jedyna praca, która bada niezależność
  wprost**: „a much more natural and practical question to ask is: Can I optimize each of the hyper-parameters of my
  algorithm independently and still obtain a high-quality loss value?”. Dlaczego dostępne narzędzia na to nie odpowiadają
  (§1): „local methods cannot determine if hyper-parameters can safely be optimized independently”; fANOVA jest
  „particularly sensitive to hyper-parameters for which a small fraction of their values yield extremely bad performance”
  i dotąd liczono ją tylko do interakcji 2.–3. rzędu (koszt rośnie wykładniczo z rzędem, §2.8). Dlatego budują własny test
  (każda zmienna raz, R3) jako narzędzie do sprawdzenia, na ile optymalizator „can rely upon an assumption of independence
  between its hyper-parameters”. **Ich „niezależność” jest słabsza niż nasza**: wymaga tylko, by optymalizacja po jednej
  zmiennej doszła do optimum, nie — by porządek wartości nigdy się nie zmieniał. Traktują to jako analizę krajobrazu, nie
  mechanizm w optymalizatorze.
- Inne źródła niezależność tylko **zakładają lub definiują**, nie badają: [ŹRÓDŁO: Akiba i in. 2019 (Optuna), §3.1]
  próbkowanie każdej zmiennej osobno (TPE) „is not necessarily a naive option”; [ŹRÓDŁO: Falkner i in. 2018 (BOHB),
  dodatek przed sekcją I] problem testowy „perfectly separable (there are no interaction effects between any dimensions)”;
  [ŹRÓDŁO: Hernández-García, König 2018, tekst PDF] techniki regularyzacji „implicitly assumed … contributes additively”,
  a ich wzajemne działanie „is yet to be well understood”; [ŹRÓDŁO: Ozaki i in. 2022 (MOTPE, JAIR), opis WFG1] separowalność
  = „objectives can be optimized by considering each parameter in turn, independently of one another”.
- **Nie znalazłem** stwierdzenia, że konkretna para zmiennych architektury lub treningu jest niezależna dla dokładności lub
  błędu. Przeszukanie tekstu wszystkich PDF-ów w `notes/articles` (2026-11-18): **żadne źródło nie podaje, dlaczego
  niezależności się nie sprawdza**.

**Podsumowanie R4.** Literatura prawie nic nie mówi o niezależności par; najbliżej jest Pushak i Hoos, i to w słabszym
sensie. Możliwe powody: (1) niezależność to stwierdzenie o wszystkich kontekstach, więc trudno ją wykazać (wystarczy
jeden kontrprzykład, a przy szumie kontrprzykłady są zawsze) — **uaktualnione 2026-11-21: poparte źródłami** z R6:
[ŹRÓDŁO: Przewoźniczek, Komarnicki, Tinós FOGA'25] niezależności nie da się empirycznie potwierdzić, linkage learning
wykrywa tylko zależności; [ŹRÓDŁO: GECCO'26 `przewozniczek2026noisedpx` §2.4] „even a very low noise volume may raise
dependencies between all variable pairs”; (2) badaczy interesuje, co stroić i z czym, a nie co pominąć — [MÓJ WNIOSEK,
nadal niesprawdzony w źródłach; tylko jako hipoteza, nie do tekstu artykułu bez źródła].

### Rodzaj R5: struktura f2 (koszt modelu)

- [ŹRÓDŁO: Li i in. 2021 (HW-NAS-Bench), §3.2] energia na Edge GPU: cała sieć jest kompilowana (TensorRT) i **mierzona**
  czujnikiem zasilania, średnia z 50 przebiegów.
- [ŹRÓDŁO: Zhang i in. 2021 (nn-Meter), §1–2] metody operatorowe „sum up the latencies of all operators”, a opóźnienie
  modelu jest mniejsze niż suma (fuzja operacji przez kompilator).
- [ŹRÓDŁO: Klein, Hutter 2019, §3] na FCNet „due to the changing number of parameters, also the training time varies
  dramatically across configurations”.

**Podsumowanie R5.** Kontekst: f2 w trzech z czterech przestrzeni to **pomiar na sprzęcie** (czas treningu na NHB i FCNet,
energia na NB201), a tylko na JAHS jest **liczone** (liczba parametrów; B.2). Pytanie istotne dla nas: czy f2 jest sumą
wkładów poszczególnych zmiennych (wtedy najlepsza wartość każdej zmiennej dla f2 nie zależy od innych). Źródła mówią, że
dla kosztów mierzonych tak z założenia nie jest (cała sieć kompilowana i mierzona; fuzja operacji). Uwaga: brak sumy nie
oznacza jeszcze zależności w sensie eLyMPuS (§C.1).

### Rodzaj R6: szum pomiaru

**Kontekst** (pojęcia z §0): tablica zapisuje wyniki treningu; ta sama konfiguracja z innym seedem daje inny wynik.
„Duży szum” = porównywalny z różnicami między konfiguracjami, które optymalizator rozstrzyga.

- [ŹRÓDŁO: Hirose i in. 2021, §4.1, Fig. 4] na NHB różnica max–min dokładności testowej między 3 seedami przekracza 1 %
  w 63,41 % konfiguracji; „the randomness for training cannot be ignored”.
- [ŹRÓDŁO: Klein, Hutter 2019, §3, Fig. 1] na FCNet szum (odchylenie między 4 powtórzeniami) jest heteroskedastyczny
  (różny w różnych rejonach przestrzeni) i maleje z liczbą epok.
- [ŹRÓDŁO: Bansal i in. 2022, §2.2] znaczny szum w danych Colorectal-Histology (JAHS; dane, na których uczono surogat).
- [ŹRÓDŁO: Przewoźniczek i in. GECCO'26 (`przewozniczek2026noisedpx`), §2.4] problem zaszumiony f_noised = f_true +
  f_noise, z przykładem oceny przez trening klasyfikatora; „noised problems are frequently characterized by VIGs that are
  full graphs, because even a very low noise volume may raise dependencies between all variable pairs”; zależności
  f_true są potrzebne, a z szumu — do zignorowania („the dependency structure of f_true can be considered hidden”); §4:
  główna trudność szumu to zależności, „which do not help solve the considered instance”. Zależności non-monotoniczne
  (B.1) są „significantly more resistant” na szum niż nieliniowe.

**Podsumowanie R6.** Szum w tablicach jest duży i nie można go pominąć. Autorzy eLyMPuS traktują zależności wywołane
szumem jako zbędne dla optymalizacji i psujące VIG (graf robi się pełny).

## A.3 Literatura o używaniu wiedzy o strukturze w optymalizatorach (skrót)

Pełne omówienie: `notes/plans/v006-g0-literature.md` §5–§8. Tu tylko to, co jest potrzebne w §B–§D.
- [ŹRÓDŁO: Przewoźniczek i in. GECCO'26 (LyMPuS), §2, §3.1] zależność jest definiowana klauzulami C1–C6
  (**non-monotonicity check**): x_g zależy od x_h, gdy przełączenie x_h zmienia, czy przełączenie x_g poprawia, pogarsza
  albo nie zmienia f; VIG tego typu to G_NM. LyMPuS jest zdefiniowany dla znanego, **kompletnego** G i wtedy nie potrzebuje
  weryfikacji; eLyMPuS pracuje na grafie empirycznym eG ⊆ G i weryfikuje. Gwarancja poprawności jest per zmienna: gdy
  sąsiedztwo g w eG równa się sąsiedztwu w G.
- [ŹRÓDŁO: Przewoźniczek i in. GECCO'26 (`przewozniczek2026noisedpx`), §2.1] dwa rodzaje zależności: **nieliniowa**
  (f(x) + f(x^{g,h}) ≠ f(x^g) + f(x^h)) i **non-monotoniczna** (C1–C6). Przykład: f = (onemax)² ma pełny graf zależności
  nieliniowych i pusty graf non-monotonicznych — każdą zmienną można optymalizować osobno, choć f nie jest sumą.
- [ŹRÓDŁO: Przewoźniczek i in. GECCO'22 (`przewozniczek2022darkgray`), §1] „Using Gray-box mechanisms in Black-box
  optimization is denoted here as **Dark Gray Optimization**”; dwa błędy linkage: false linkage (niezależne uznane za
  zależne) i missing linkage; empiryczny VIG bez false linkage to **partial VIG** G_p = (V, E_p), E_p ⊂ E.
- [ŹRÓDŁO: Przewoźniczek, Komarnicki, Frej GECCO'21 (`przewozniczek2021dled`), Def. 1] dla problemów addytywnych z
  nakładaniem: geny directly linked (wspólna podfunkcja), linked (łańcuch), „not linked (independent)” — definicja
  strukturalna, mocniejsza niż brak krawędzi w G_NM. §5: w P3-DLED prawdopodobieństwo wykrywania dla genu 1 → ½ → ¼ …,
  reset po odkryciu nowej zależności — poprzednik harmonogramu 1/x.
- [ŹRÓDŁO: suplement LyMPuS, S-II] P3 i LT-GOMEA z FIHCwLL łączą DSM z eG_NM tak, że „the true dependencies are
  dominating” — precedens kary +1 w linkage piramidy (droga (iii), B.1).
- [ŹRÓDŁO: Baluja 2002; Mühlenbein, Mahnig 2002; Schwarz, Očenášek 2000] wiedza o zależnościach (nawet niepełna) jako
  twarde ograniczenie lub miękka kara w modelach EDA; twarde działa przy trafnej wiedzy, miękkie jest bezpieczniejsze.
- [ŹRÓDŁO: Przewoźniczek, Frej, Komarnicki GECCO'20] wpływ jakości linkage na P3 jest progowy; fałszywy linkage szkodzi.
- [ŹRÓDŁO: Przewoźniczek, Komarnicki, Tinós FOGA'25] niezależności nie da się empirycznie potwierdzić, linkage learning
  wykrywa tylko zależności.

---

# CZĘŚĆ B. Co mamy

## B.1 Mechanizm, na którym wiedza ma działać: eLyMPuS w FIHC (kod `implementation/lib/src/p3net/v005/elympus.py`)

**Krok FIHC.** FIHC przechodzi po zmiennych w losowej kolejności. Dla zmiennej g sprawdza każdą inną wartość: czy
rozwiązanie z g zmienioną na tę wartość jest lepsze (dominacja po f1 i f2). Bez eLyMPuS to kosztuje ewaluacje. [DEFINICJA:
`_fihc_elympus_gen`, l. 170–221]

**Pamięć eLyMPuS.** eLyMPuS trzyma osobny graf zależności (VIG) i osobną pamięć dla f1 i dla f2. Gdy liczy porównanie dla g
naprawdę, ewaluuje rozwiązanie przy **wszystkich k wartościach g** i zapisuje ten wektor (`_compute`, l. 77–83). Gdy
później ma porównać dwie wartości g w innym rozwiązaniu, szuka zapisu, w którym **wszyscy sąsiedzi g w VIG** mają te same
wartości co teraz (`_find`, l. 70–75). Jeśli znajdzie — odpowiada z zapisu, **bez ewaluacji** (`_pc_gen`, l. 92–93).
[DEFINICJA]

**Co to jest „zależność” dla eLyMPuS.** Zapis jest użyty ponownie, gdy zgadzają się tylko sąsiedzi g. Odpowiedź jest więc
poprawna tylko wtedy, gdy **porównanie dowolnych dwóch wartości g** nie zmienia się przy zmianie zmiennych spoza
sąsiedztwa. Zmienna v jest dla g „zależna”, jeśli zmiana v potrafi odwrócić któreś porównanie wartości g. [MÓJ WNIOSEK z
l. 70–99] To jest pojęcie **silniejsze** niż „zmienia się najlepsza wartość g”: porównanie dwóch nienajlepszych wartości też
się liczy.

**Nazwa w literaturze.** To jest **zależność non-monotoniczna** (graf G_NM, klauzule C1–C6) z prac autorów eLyMPuS (A.3),
uogólniona z przełączania bitu na k wartości zmiennej. Nie jest to zależność **nieliniowa** (brak addytywności): f może
nie być sumą wkładów zmiennych, a mimo to nie mieć żadnej zależności non-monotonicznej (przykład (onemax)², A.3).
[ŹRÓDŁO + MÓJ WNIOSEK o uogólnieniu k-arnym]

**Zmienne binarne a k-arne.** W artykule LyMPuS zmienne są binarne („x is a binary solution vector”, §2): dla zmiennej
jest jedno porównanie (obecna wartość vs przeciwna). U nas zmienne przyjmują od 2 do 8 wartości (B.2), więc par wartości
jest k(k−1)/2 (np. 28 dla LR) i zależność może odwrócić tylko część z nich. [ŹRÓDŁO + DEFINICJA]

**Oznaczenia z artykułu LyMPuS (§3.1)**, używane dalej i w korespondencji z promotorem: **C_g^G** („close context”) =
wszyscy sąsiedzi g w prawdziwym grafie zależności G; **Theorem 1** — jeśli dwa rozwiązania mają tę samą wartość g i te
same wartości całego C_g^G, to zmiana g działa w obu tak samo (poprawia / pogarsza / nie zmienia), gdy G jest pełnym
G_NL lub G_NM. Na tym opiera się poprawność odpowiedzi z pamięci. [ŹRÓDŁO]

**VIG startuje pusty** (l. 64): eLyMPuS zakłada na starcie, że żadna zmienna od żadnej nie zależy. [DEFINICJA]

**Weryfikacja** — to jest mechanizm, który chroni przed błędnymi odpowiedziami przy niepełnym VIG.
- W wywołaniu FIHC z weryfikacją eLyMPuS **nie ufa zapisom**: każde porównanie liczy naprawdę (k ewaluacji na zmienną) i
  porównuje wynik z zapisem (`_pc_gen`, l. 94–95). [DEFINICJA]
- **Ograniczenie v005:** porównanie z zapisem sprawdza `_ordering` = znaki f[i] − f[0] (l. 86–87), czyli każdą wartość g
  **tylko z wartością 0**, a odpowiedź z pamięci porównuje dowolne dwie wartości (bieżąca vs kandydat, l. 93). Odwrócenie
  porządku dwóch wartości różnych od 0, przy niezmienionym porządku względem 0, nie zostanie wykryte. Znane z walidacji
  uogólnienia k-arnego (`notes/archive/lympus-nas-adaptation-validation.md`, zastrzeżenie 4). Pełny porządek odpowiada
  mierze D_rank (§C.2). Dla v006: pytanie d) do M. Przewoźniczka (D, pkt 7), robocze stanowisko „tak”. [DEFINICJA]
- Gdy wynik różni się od zapisu, wie, że brakuje krawędzi. RecursiveLL szuka winnej zmiennej przez połowienie zbioru
  zmiennych, którymi różnią się oba rozwiązania; każdy podział kosztuje k ewaluacji (`_rll_gen`, l. 106–130). Znaleziona
  krawędź trafia do VIG. [DEFINICJA]
- Kiedy weryfikować, decyduje harmonogram `OneOverX` (l. 137–167): (1) **zawsze, dopóki VIG jest pusty**; (2) w wywołaniu
  po wywołaniu, które odkryło zależność; (3) poza tym coraz rzadziej (odstępy rosną o 1: wywołania 1, 2, 4, 7, 11, …);
  licznik zeruje się, gdy FIHC dojdzie do już znanego optimum lokalnego. [DEFINICJA]
- Między weryfikacjami brakująca krawędź daje **błędne odpowiedzi** FIHC (zła decyzja o ruchu). Część z nich wyłapuje
  `CheckCircuits` (powrót do odwiedzonego rozwiązania, l. 224–234). [DEFINICJA]

**Gdzie wiedza mogłaby wejść** (opis możliwości, nie wybór):
- **(i) krawędź w VIG od startu** — zależność znana z góry. Skutek: eLyMPuS nie podaje dla niej błędnych odpowiedzi i nie
  płaci za jej odkrycie (weryfikacja + RecursiveLL). Koszt fałszywej krawędzi: mniej trafień w pamięć (więcej ewaluacji),
  odpowiedzi nadal poprawne. [MÓJ WNIOSEK z mechanizmu]
- **(ii) pominięcie weryfikacji zmiennej, której wszystkie pary są znane** (wiemy, od czego g zależy **i** od czego nie).
  Skutek: oszczędność k ewaluacji na każdą pominiętą weryfikację g. Wymaga wiedzy o niezależności; fałszywa niezależność
  daje błędne odpowiedzi bez szansy wykrycia. Pomysł Claude'a z `v006-g0-options.md` (wariant b3); oparcie w źródle:
  gwarancja per zmienna z GECCO'26 §3.1 (A.3). [MÓJ WNIOSEK] Decyzja autora G1-5 (`v006-g1-decisions.md`): osobny wariant
  eksperymentu **P3-eLyMPuS-negative_knowledge_graph** (droga ii) obok **P3-eLyMPuS-knowledge_graph** (drogi i, iii).
  **Relacja do „całego grafu”:** przy wiedzy kompletnej (każda para każdej zmiennej znana) droga (ii) = LyMPuS. Przy wiedzy
  niepełnej to **wariant pośredni** między dwoma z odpowiedzi promotora K-2: „cały graf jak kompletny G” (każda nieznana
  para uznana za niezależną, brak weryfikacji) i „pary nieznane, weryfikacja 1/x” (eLyMPuS). Droga (ii) pomija weryfikację
  tylko dla zmiennych, których wszystkie pary mają źródło. [MÓJ WNIOSEK]
- **(iii) linkage piramidy P3:** pary znane z VIG dostają karę +1 w odległości linkage (E-4, `vig_known`, l. 243–247), więc
  krawędzie z wiedzy wpływają też na mixing. [DEFINICJA]

Wiedza o **zależności** działa przez (i) i (iii). Wiedza o **niezależności** działa tylko przez (ii). [MÓJ WNIOSEK]

## B.2 Nasze przestrzenie (kod `implementation/experiments/`; tabela w `chapters/setup/main.tex`)

| Przestrzeń | Zmienne (liczba wartości) | f1 w tej przestrzeni | f2 w tej przestrzeni | Dane |
|---|---|---|---|---|
| **JAHS** (C10, CRC, FMN) | 6 krawędzi komórki (5: none, skip, conv1×1, conv3×3, avg_pool); LR (8, 1e-3…1 log); WD (6, 1e-5…1e-2 log); aktywacja (3: relu, hardswish, mish); TrivialAugment (2) | 100 − valid acc po 200 epokach, surogat | liczba parametrów liczona z komórki (C = 16, N = 5); HP nie wchodzą | surogat XGBoost, deterministyczny, bez seedów |
| **NHB** | 6 krawędzi (4: conv3×3, avg_pool, skip, none — nazwy wywnioskowane z kosztu, `nas_hpo_bench_ii_genotype.py`); LR (8, 0.003125…0.4); batch (6, 16…512) | 100 − valid acc po 12 epokach, **jeden seed (222)** | czas treningu + walidacji (`total_trainval_time`), seed 222 | tablica, 3 seedy w danych |
| **FCNet** (4 zbiory) | units ×2 (6), aktywacja ×2 (2), dropout ×2 (3), init LR (6), schedule (2), batch (4) | valid MSE po 100 epokach, średnia z 4 seedów | czas treningu, średnia z 4 seedów | tablica, 4 seedy |
| **NB201** | 6 krawędzi (5 jak JAHS), bez HP | 100 − valid acc `cifar10-valid` po 200 epokach, średnia z seedów | energia Edge GPU z HW-NAS-Bench (Jetson TX2) | tablica (f1 per seed), f2 jedna liczba na komórkę |

**Skąd jeden seed na NHB.** Nie jest to świadomy wybór: adapter (`substrates/nas_hpo_bench_ii.py`, l. 93–98) wywołuje
`query_by_key` bez seeda, więc API benchmarku bierze domyślne `self.seed = self.seeds[0]` (`nashpobench2api/api.py`, l. 50),
czyli najmniejszy z seedów 222, 555, 888. Audyt v004 i prerejestracja v005 zapisują to tylko jako fakt („ziarno
`seeds[0]` API”, „the first seed of each benchmark”); uzasadnienia nie znalazłem. Na FCNet i NB201 f1 to średnia z seedów
(`fcnet.py:28-31`: „Averaging over the seeds makes the benchmark deterministic”). Średnia też zawiera szum, tylko
mniejszy — wszystkie tablice to f_noised (R6). Zmiana NHB na średnią zmieniłaby funkcję celu względem v005. [DEFINICJA]

Komórki bez ścieżki wejście→wyjście są odrzucane we wszystkich metodach (`chapters/setup/main.tex`). [DEFINICJA] **Korekta 2026-11-21:** z wyjątkiem P3-eLyMPuS — `_compute` i RecursiveLL oceniają też komórki niepoprawne (`v006-g0-elympus-report.md` §6, `v006-g1-decisions.md` G0-6; Setup poprawiony).
Konwolucje w komórce NB201 (więc też JAHS) to ReLU-Conv-BN [ŹRÓDŁO: Dong, Yang 2020, §2] — ważne dla stosowalności
van Laarhovena (normalizacja) i ograniczeń Chena (normalizacja).

## B.3 Kto badał nasze przestrzenie i co z tego wiadomo

| Przestrzeń | Kto badał **tę** przestrzeń | Co zbadał | Czego nie zbadał (dla nas istotne) |
|---|---|---|---|
| JAHS | Bansal i in. 2022 (autorzy) | łączna optymalizacja lepsza niż osobna (R2); korelacje metryk | żadnych par zmiennych; brak analizy LR–WD, LR–komórka |
| JAHS (komórka) | Chen i in. 2024 — komórki NB201, **ale z własnym protokołem treningu**, nie surogat JAHS | maks. LR zależy od topologii komórki (R1-b) | WD, aktywacja, TrivialAugment; protokół JAHS |
| NHB | Hirose i in. 2021 (autorzy) | LR–batch (R1-a), LR/batch–architektura w 3 grupach (R1-b), szum (R6) — na test accuracy, średnia z 3 seedów, 12 epok | pary krawędź–krawędź; czas (nasze f2); valid accuracy jednego seeda (nasze f1) |
| FCNet | Klein, Hutter 2019 (autorzy) | fANOVA: interakcje wyższego rzędu, top pary z init LR (R2); otoczenie optimum (R3); szum (R6); czas zależy od liczby parametrów (R5) | które pary zmieniają **najlepszą wartość**; struktura czasu |
| FCNet | Pushak, Hoos 2022 | unimodalność, jedno przejście ≈ optimum (R3); udział interakcji wysokiego rzędu (R2) | pary zmiennych wprost; czas |
| NB201 | Dong, Yang 2020 (autorzy) | jeden zestaw HP; przypuszczenie, że optymalne HP zależą od architektury (R1-b) | zależności krawędź–krawędź |
| NB201 | Chen i in. 2024 | ranking komórek zmienia się z LR dobranym pod architekturę | nasze NB201 nie ma LR jako zmiennej |
| NB201 f2 | Li i in. 2021 (HW-NAS-Bench) | pomiar energii całej sieci (R5) | czy energia jest sumą wkładów krawędzi |

---

# CZĘŚĆ C. Zestawienie

## C.1 Przełożenie: jak rodzaj stwierdzenia z literatury przekłada się na zależność w sensie eLyMPuS

Zależność eLyMPuS (B.1): zmiana v potrafi odwrócić porównanie dwóch wartości g, **w tej konkretnej funkcji celu, na tych
danych** — zależność non-monotoniczna, nie nieliniowa (A.3). Rodzaje stwierdzeń z A.2 przekładają się na nią tak [MÓJ
WNIOSEK — logika; **sprawdzone i zatwierdzone przez autora 2026-11-21**; rozróżnienie nieliniowa / non-monotoniczna: ŹRÓDŁO GECCO'26 §2.1]:

| Rodzaj | Co z niego wynika dla zależności eLyMPuS | Dlaczego |
|---|---|---|
| R1 „najlepsza wartość g zależy od v” | **zależność** (wystarcza) | zmiana najlepszej wartości to szczególny przypadek odwrócenia porównania |
| R2 „interakcja g×v” (fANOVA) | **tylko możliwa** zależność | interakcja = część zmienności nieaddytywna, czyli zależność nieliniowa; może zmieniać skalę różnic bez odwracania porównań (np. f = a(g)·b(v), b > 0; por. (onemax)², A.3) |
| R2 „brak interakcji g×v” (f addytywna w g i v) | brak zależności g←v **przez tę parę** — ale tylko gdy addytywność obejmuje też pozostałe zmienne | fANOVA pary mierzy średnio po reszcie; zależność eLyMPuS jest w każdym kontekście |
| R2 „ważność g” | **nic** o zależności | ważność to wielkość efektu, nie jego zmienność z innymi zmiennymi |
| R3 „jedno przejście ≈ optimum” | **nie** jest niezależnością | mówi, że interakcje słabną blisko optimum, nie że porównania się nie odwracają |
| R4 „X niezależne od Y” | **niezależność** — jeśli dotyczy naszej funkcji celu i jest w sensie porządku; Pushak, Hoos: słabsza („optymalizacja osobno dochodzi do optimum”) ⇒ nie wystarcza | wprost |
| R5 struktura f2 (sumowalność) | f2 addytywna po zmiennych ⇒ brak zależności dla f2 (warunek **wystarczający**); brak sumowalności ⇒ **tylko możliwa** zależność (nieaddytywność to zależność nieliniowa, nie non-monotoniczna) | f2 = iloczyn dodatnich wkładów nie jest sumą, a porządki się nie zmieniają |
| R6 szum | w tablicy szum **jest** częścią funkcji, którą widzi eLyMPuS (czyta jeden seed lub średnią) — może tworzyć „zależności”, których nie ma w f_true | eLyMPuS porównuje liczby z tablicy, nie prawdę o sieci; autorzy eLyMPuS uważają takie zależności za zbędne dla optymalizacji (R6, GECCO'26) |

**Napięcie przy szumie** [MÓJ WNIOSEK]: wiedza dziedzinowa mówi o f_true (sieci „w ogóle”), a gwarancja eLyMPuS dotyczy
funkcji takiej, jaką widzi (f_noised: jeden seed na NHB, średnia z 2–4 seedów na FCNet i NB201). Dla drogi (i) fałszywa
krawędź kosztuje tylko trafienia; dla drogi (ii) niezależność prawdziwa dla f_true, a fałszywa dla f_noised, daje błędne
odpowiedzi z pamięci. Stanowisko robocze autora (pytanie c) do M. Przewoźniczka): niezależność = wiedza o f_true, błędy z
szumu = koszt. Zastrzeżenie: GECCO'26 konstruuje szum z założeniem I1 (§4: f_noise ≪ f_true, dobre optima lokalne się nie
przesuwają), a u nas szum bywa porównywalny z różnicami między konfiguracjami (NHB: > 1 pp w 63 % konfiguracji, R6) —
założenie I1 może nie zachodzić.

Dodatkowe warunki przełożenia, które sprawdzam przy każdym mapowaniu w C.3:
- **ten sam cel**: stwierdzenia o dokładności dotyczą f1, nie f2;
- **ta sama przestrzeń i protokół** (liczba epok, który seed, valid vs test);
- **zakres**: źródło często mówi „średnio po architekturach”; eLyMPuS potrzebuje zależności w poszczególnych kontekstach.

## C.2 Lekkie eksperymenty kontrolne (2026-11-18)

**Po co.** Tam, gdzie źródło nie opisuje naszej przestrzeni, celu albo protokołu, sprawdzamy na danych v005, czy
przełożenie ma pokrycie. Pomiar jest symetryczny: pokazuje zarówno zależności, jak i ich brak.

**Miary** [MÓJ WNIOSEK — projekt pomiaru; skrypty w `notes/plans/v006-g0-checks/`]:
- dla uporządkowanej pary zmiennych (g, v): bierzemy każdy kontekst (ustalone pozostałe zmienne) i każdą parę wartości v;
  - **D_argmin(g←v)** = odsetek przypadków, w których zmienia się najlepsza wartość g;
  - **D_rank(g←v)** = odsetek przypadków, w których zmienia się **którekolwiek** porównanie dwóch wartości g — to jest
    pojęcie z B.1;
- **szum N(g)**: to samo porównanie między dwiema niezależnymi powtórkami tej samej konfiguracji (inne seedy), w pełnym
  kontekście;
- odczyt: D > N + 0,10 — zmiana, której szum nie tłumaczy; D ≤ N — nieodróżnialne od szumu; D = 0 — w całej tablicy
  porównania g nigdy się nie zmieniają;
- **addytywność f2**: dopasowanie f2 ≈ stała + suma wkładów wartości zmiennych (MNK); R² = 1 oznacza dokładną sumę, a więc
  brak zależności dla f2. **Uwaga (wersja 3):** to test zależności **nieliniowej**, czyli warunku wystarczającego dla
  niezależności, nie koniecznego (C.1, R5). R² < 1 nie dowodzi zależności w sensie eLyMPuS; o tym rozstrzyga D_rank.
- D_rank sprawdza **wszystkie** pary wartości g — pełny porządek; weryfikacja w v005 sprawdza tylko porządek względem
  wartości 0 (B.1), więc wykrywa część tego, co mierzy D_rank.

**Ograniczenia pomiaru:**
- FCNet: D liczę na średniej z 4 seedów, N na połówkach (2 + 2) → N raczej zawyżony.
- NHB: D na seedzie 222 (jak v005), N między seedami 555 i 888.
- NB201: f2 to jedna liczba na komórkę → brak N dla f2.
- Komórki bez ścieżki: w NHB i FCNet liczę na pełnej tablicy; w NB201 dodatkowo bez nich.
- JAHS: **niewykonane** (§C.2-L4).
- Koszt L1–L3: sekundy do minut CPU, zero udziału w głównych runach.

**L1. FCNet** (`fcnet_dep.py`, `fcnet_dep.out`; 72 uporządkowane pary na zbiór).

| Zbiór | f1 = valid MSE: D_argmin > N+0,1 / ≤ N | f1: D_rank > N+0,1 / ≤ N | f2 = czas: D_argmin > N+0,1 / ≤ N / = 0 | f2: D_rank > N+0,1 / ≤ N / = 0 |
|---|---|---|---|---|
| protein | 26 / 3 | 24 / 5 | 0 / 56 / 8 | 4 / 55 / 8 |
| naval | 27 / 1 | 14 / 1 | 3 / 41 / 8 | 2 / 33 / 0 |
| parkinsons | 30 / 1 | 25 / 5 | 0 / 44 / 8 | 0 / 36 / 0 |
| slice | 41 / 3 | 29 / 6 | 36 / 23 / 8 | 31 / 28 / 8 |

- f1: najwyższe D w wierszu init LR; np. protein D_argmin(batch←init LR) = 0,663 przy N(batch) = 0,326. Wiele par jest
  jednak tylko trochę powyżej szumu (np. n_units_1: D = 0,50–0,72 przy N = 0,445). [POMIAR L1]
- f2: najlepszy batch dla czasu nie zmienia się nigdy (8 par „D = 0” to wiersz batch). [POMIAR L1]
- f2 a addytywność: log(czas) ≈ suma wkładów zmiennych z R² = 0,95–0,99 (sam czas: 0,70–0,96). [POMIAR L1]
- Powtórzenie procedury Pushaka i Hoosa na naszej tablicy (średnia z seedów, start od najgorszej konfiguracji, 2000
  losowych kolejności): mediana rangi wyniku 1014–2088 z 62 208 (górne 1,6–3,4 %); górny 1 % w 35–39 % kolejności.
  [POMIAR L1]

**L2. NHB** (`nhb_dep.py`, `nhb_dep.out`; 56 uporządkowanych par).

| Cel | D_argmin > N+0,1 / ≤ N | D_rank > N+0,1 / ≤ N |
|---|---|---|
| f1 = 100 − valid acc @12, seed 222 | 30 / 4 | 32 / 9 |
| f2 = czas trening + walidacja | 27 / 13 | 28 / 17 |

- f1, LR–batch: najlepszy LR (średnia z 3 seedów i 4096 komórek) dla batch 16, 32, 64, 128, 256, 512 = 0,00625, 0,0125,
  0,025, 0,05, 0,1, 0,1 — podwaja się z batchem do 256; D_argmin(LR←batch) = 0,82 przy N(LR) = 0,50. [POMIAR L2]
- f1, LR–krawędzie (N(LR) = 0,50): D_argmin(LR←e3) = 0,80 (e3 = krawędź 0→3, wejście→wyjście; `_cell_graph.py`); e0
  0,63 i e5 0,62 ponad szumem; e1, e4 0,51 ≈ N; e2 (1→2) 0,35 < N. [POMIAR L2]
- f1, krawędź–krawędź: D_argmin 0,12–0,48 przy N = 0,09–0,12. [POMIAR L2]
- f2: D(LR←·) = 0,51–0,70 przy N(LR) = 0,61 → nieodróżnialne od szumu; D(batch←·) = 0,11–0,15 przy N(batch) = 0,22 →
  jw.; **krawędź–krawędź ponad szumem** (np. D(e0←e4) = 0,58 przy N(e0) = 0,21). [POMIAR L2]
- f2 a addytywność: log(czas) ≈ suma wkładów, R² = 0,93 (sam czas 0,87). [POMIAR L2]

**L3. NB201** (`nb201_dep.py`, `nb201_dep.out`; 30 uporządkowanych par; 7456 komórek ma 2 seedy, 8169 — 3; 15 284 z 15 625
komórek ma ścieżkę wejście→wyjście).

| Cel | D_argmin > N+0,1 / ≤ N | D_rank > N+0,1 / ≤ N |
|---|---|---|
| f1 = 100 − valid acc, wszystkie komórki | 11 / 0 | 18 / 1 |
| f1, komórki bez ścieżki wyłączone | 12 / 0 | 18 / 1 |
| f2 = energia (brak N: jedna liczba na komórkę) | D_argmin 0,005–0,52; D = 0: 0 par | D_rank 0,58–0,81 |

- f1: żadna para nie ma D_argmin ≤ N; najsłabsze wiersze to e01 (D = 0,21–0,31 przy N = 0,20) i e03 (0,17–0,38 przy
  N = 0,14). [POMIAR L3]
- f2: najlepsza operacja na e23 prawie się nie zmienia (D_argmin = 0,005 na wszystkich komórkach), na e13 rzadko
  (0,06), na e01, e02, e03 często (0,29–0,52). Pełne porównania zmieniają się często dla każdej krawędzi (0,58–0,81). Bez
  powtórzeń pomiaru nie wiemy, ile z tego to szum pomiaru energii (HW-NAS-Bench uśrednia 50 przebiegów, R5). [POMIAR L3]
- f2 a addytywność: energia ≈ suma wkładów krawędzi z R² = 0,88; maksymalna reszta 20,3 przy zakresie 2,06–48,78 mJ.
  **Energia nie jest sumą wkładów krawędzi** (zgodne z R5). Samo to nie przesądza o zależności w sensie eLyMPuS (C.1);
  przesądza D_rank = 0,58–0,81 — porządki operacji zmieniają się często, ale bez N nie wiemy, jaka część to szum
  pomiaru. [POMIAR L3]

**L4. JAHS — niewykonane.** Projekt: ten sam pomiar dla f1 na próbie kontekstów, dla par z literatury (LR–WD, LR–krawędź,
WD–TrivialAugment, WD–krawędź) i dla par bez źródła (aktywacja–·, TrivialAugment–krawędź, krawędź–krawędź). f2 na JAHS nie
wymaga pomiaru (F-6: dokładna suma wkładów krawędzi, sprawdzone 2026-11-17). Surogat jest deterministyczny, więc nie ma N
z seedów; drzewa XGBoost dają funkcję schodkową [ŹRÓDŁO: Hirose i in. 2026, §IV.E: „produce step-function outputs”], co
może tworzyć remisy. Koszt: załadowanie jednego zbioru ≈ 12 GB RAM [ŹRÓDŁO: docstring
`vendor/jahsbench-env/query_server.py`, pomiar na Linuksie] i minuty; czasu zapytania nie zmierzyłem.

**L5. Transfer struktury NB201 → NHB** (`nb201_to_nhb.py`, `nb201_to_nhb.out`; 2026-11-18; dyskusja G1 blok 1, źródło bazy
dla NHB, które nie ma drugiego zbioru). **Do powtórzenia w G3**, gdy będziemy liczyć bazę właściwą (protokół G1-6); odniesienie szumu na rozłącznych seedach (NHB 555 vs 888), nie 222 vs średnia 3 seedów [P8, 2026-11-22].
- **Pytanie:** czy NB201 (te same komórki, inne zbiory danych) może być źródłem bazy zależności dla NHB?
- **Dane:** NB201/NATS, wyniki po 12 epokach (`x-valid@11`), tylko 4 operacje wspólne z NHB (bez conv 1×1), 4096
  komórek; zbiory cifar10-valid (seedy 111, 777, średnia), cifar100 i ImageNet16-120 (seed 111). NHB: `valid_acc_11`,
  wycinek lr = 0,1, batch = 256 (jedyne ustawienie NHB równe treningowi NB201), średnia 3 seedów; dodatkowo widok v005
  (wszystkie konteksty LR i batcha, seed 222). Mapowanie cyfr operacji NHB: nor_conv_3x3 = 0, avg_pool_3x3 = 1,
  skip_connect = 2, none = 3 (wnioskowane wcześniej z czasu treningu; Test 1 je potwierdza).
- **Test 1 — ta sama sieć?** Spearman dokładności walidacyjnej po komórkach, NB201 vs NHB: cifar10-valid 0,996,
  cifar100 0,981, ImageNet16-120 0,946 (komórki ze ścieżką: 0,995 / 0,978 / 0,939). [POMIAR L5]
- **Test 2 — ta sama struktura krawędź–krawędź?** D na 30 uporządkowanych parach krawędzi, korelacja Pearsona z NHB:
  D_rank 0,682 (cifar10-valid), 0,653 (cifar100), 0,645 (ImageNet16); D_argmin 0,680 / 0,762 / 0,672; średnia |różnica|
  D_rank 0,13–0,14. Względem widoku v005: 0,700 / 0,671 / 0,665. Odniesienie (ten sam NHB, seed 222 vs średnia 3 seedów):
  0,993 — zawyżone, bo dane nie są niezależne. [POMIAR L5]
- **Odczyt:** cifar100 i ImageNet16 zgadzają się z NHB prawie tak samo jak cifar10-valid (ten sam zbiór co NHB) — różnice
  wynikają głównie z szumu i drobnych różnic protokołu, nie ze zbioru danych → struktura krawędź–krawędź jest w dużej części
  **wspólna dla rodziny** (obrazy, ta sama komórka). [MÓJ WNIOSEK z L5]
- **Ograniczenia:** tylko pary krawędź–krawędź (15 par nieuporządkowanych); NB201 ma stałe lr = 0,1 i batch = 256 → dla 13
  par z LR i batchem brak źródła; 1 seed na cifar100 i ImageNet16; NB201 nie ma conv 1×1 w wycinku, NHB ma inną komórkę
  redukcji (suma dwóch ścieżek). Koszt: ~2,5 min CPU.

**L6. Czy graf z pomiaru jest pełny przy progu D_rank > 0 (stara G1-7, zmieniona 2026-11-18)?** (`nhb_full_graph.py`, `nhb_full_graph.out` dla NHB na
średniej 3 seedów; pozostałe wiersze z L1–L3 i L5; 2026-11-18).

| Przestrzeń | Cel | Tablica | Uporządkowane pary z D_rank = 0 |
|---|---|---|---|
| NHB | f1 | seed 222 / średnia 3 seedów | 0 / 56 (min D = 0,26) |
| NHB | f2 | seed 222 / średnia 3 seedów | 0 / 56 (min D = 0,11) |
| FCNet (4 zbiory) | f1 | średnia 4 seedów | 0 / 72 |
| FCNet | f2 | średnia 4 seedów | 8 / 72 (protein, slice; wiersz batch), 0 / 72 (naval, parkinsons) |
| NB201 | f1 / f2 | średnia seedów / 1 pomiar | 0 / 30 |
| NB201 → NHB (L5) | f1 | 12 epok, 3 zbiory | 0 / 30 (min D = 0,29–0,31) |

- **Odczyt:** przy progu starej G1-7 (D_rank > 0) graf zależności z pomiaru jest pełny (lub prawie) wszędzie, także na średniej z seedów;
  baza liczona przy tym progu mówi tylko „wszystko zależy od wszystkiego”. Zgodne z GECCO'26 §2.4: „even a very low noise
  volume may raise dependencies between all variable pairs”. [POMIAR L6 + ŹRÓDŁO]
- **Skutek:** eksperyment „wycinek kontekstów vs pełna tablica” przy starej G1-7 może zmierzyć tylko recall w funkcji liczby
  kontekstów (precision trywialna) — ~~wstrzymany do decyzji o progu~~ próg ustalony 2026-11-21 (G1-7: ważony graf + D > θ; θ z G1-14) → eksperyment do G3.

## C.3 Mapowanie: każda przestrzeń, każda grupa par

Kolumna „Stan” mówi, **skąd** wiemy, nie czy to dobre dla nas: **wprost** = źródło opisuje naszą przestrzeń i cel;
**dedukcja** = źródło o innej przestrzeni lub ogólne, przeniesienie uzasadnione; **definicja** = z kodu/wzoru; **pomiar** =
tylko nasze L1–L3; **brak** = nic.

### JAHS (10 zmiennych, 45 par)

| Pary | f1: co mówi literatura | f1: stan | f2 (liczba parametrów) |
|---|---|---|---|
| LR–WD (1) | R1-c van Laarhoven: η* ∝ 1/λ przy normalizacji; komórka ma BN (B.2) | dedukcja (inna sieć, inny trening) | brak zależności — definicja (F-6) |
| LR–krawędź (6) | R1-b Chen: maks. LR zależy od topologii komórek NB201; ograniczenie: normalizacja | dedukcja (ta sama rodzina komórek, inny protokół) | jw. |
| WD–krawędź (6) | R1-d Hernández-García: WD trzeba stroić pod architekturę (bez kierunku) | dedukcja, słaba | jw. |
| WD–TrivialAugment (1) | R1-d: augmentacja może zastąpić regularyzację jawną — [MÓJ WNIOSEK] stąd optymalne WD może zależeć od augmentacji | dedukcja, słaba | jw. |
| LR–TrivialAugment, LR–aktywacja (2) | brak | brak | jw. |
| aktywacja–· (8) | brak dla CNN; na FCNet (MLP) para aktywacja–init LR w top fANOVA (R2) | brak (FCNet to inna sieć) | jw. |
| TrivialAugment–krawędź (6), WD–aktywacja, TA–aktywacja (2) | brak | brak | jw. |
| krawędź–krawędź (15) | R1-b Chen: wzór na LR zależy od wszystkich ścieżek łącznie; `none` odcina ścieżki | dedukcja ze wzoru i definicji | brak zależności — definicja (F-6) |

Pomiar L4 niewykonany, więc dla JAHS żaden wiersz f1 nie ma potwierdzenia na danych.

### NHB (8 zmiennych, 28 par)

| Pary | f1: literatura | f1: stan | f1: pomiar L2 | f2 (czas): literatura | f2: pomiar L2 |
|---|---|---|---|---|---|
| LR–batch (1) | R1-a Hirose §4.1–4.2, Goyal | **wprost** (test acc, 3 seedy) | ponad szumem; reguła odtworzona | brak | nieodróżnialne od szumu |
| LR–krawędź (6) | R1-b Hirose §4.3 (grupy topologii) | **wprost** dla architektury jako całości; [MÓJ WNIOSEK] grupa 1 to m.in. e3 = skip lub ścieżka z samych skip | e3 najsilniej (0,80); e2 poniżej szumu | brak; [MÓJ WNIOSEK] LR fizycznie nie zmienia czasu | nieodróżnialne od szumu |
| batch–krawędź (6) | R1-b Hirose §4.3 | wprost (jw.) | D_argmin(batch←·) przy N(batch) = 0,45: e3 0,64 (ponad szumem); e0, e5 0,54 (tuż ponad N); e1, e4 0,44, e2 0,30 (≤ N) | brak | nieodróżnialne od szumu |
| krawędź–krawędź (15) | brak wprost; grupy Hirose są cechą całej topologii | dedukcja | część ponad szumem | brak; nn-Meter (inne sieci): koszt nie jest sumą operacji | ponad szumem; log(czas) R² = 0,93 |

### FCNet (9 zmiennych, 36 par)

| Pary | f1: literatura | f1: stan | f1: pomiar L1 | f2 (czas): literatura | f2: pomiar L1 |
|---|---|---|---|---|---|
| init LR–· (8) | R2 Klein, Hutter: 5–6 z top-10 par fANOVA zawiera init LR; R3 Pushak, Hoos | **wprost** jako interakcja (R2), nie jako zmiana optimum | najwyższe D; ponad szumem | brak | nieodróżnialne od szumu |
| pozostałe (28) | R2: interakcje wyższego rzędu, pary pojedynczo małe | wprost jako interakcja | 14–41 z 72 uporządkowanych ponad szumem (zależnie od zbioru i miary) | R5: czas zależy od liczby parametrów | najlepszy batch stały; log(czas) R² = 0,95–0,99; slice: wiele par ponad szumem |

### NB201 (6 zmiennych, 15 par)

| Pary | f1: literatura | f1: stan | f1: pomiar L3 | f2 (energia): literatura | f2: pomiar L3 |
|---|---|---|---|---|---|
| krawędź–krawędź (15) | brak wprost; Chen: przy stałym HP ranking komórek zależy od protokołu | brak / dedukcja ze struktury ścieżek | żadna para ≤ szum; 11–12 z 30 (argmin) i 18 z 30 (rank) ponad szumem | R5: energia mierzona dla całej sieci; nn-Meter: nie suma operacji | nie jest sumą (R² 0,88); najlepsza op. na e23 i e13 prawie stała, na e01–e03 zmienna; brak N |

---

# CZĘŚĆ D. Wnioski (do dyskusji, krok po kroku)

1. **Jaką wiedzę daje literatura.** Głównie stwierdzenia rodzaju R1 (najlepsza wartość zależy od innej zmiennej) i R2
   (interakcje, ważność). R4 (niezależność): dwa zdania, oba nie o f1, plus Pushak i Hoos §2.9 — jedyne badanie
   niezależności wprost, w słabszym sensie niż nasz; żadne źródło nie wyjaśnia, czemu niezależności się nie bada.
   [MÓJ WNIOSEK z A.2]
2. **Jak to się przekłada na zależność eLyMPuS** (C.1): nasze pojęcie to zależność non-monotoniczna (A.3, B.1). R1
   przekłada się wprost na zależność; R2 tylko na „możliwą zależność” (interakcja = nieliniowość); R3 nie przekłada się na
   niezależność; R5: brak sumy f2 to tylko możliwa zależność; R6: tablica może mieć zależności, których nie ma w f_true,
   a autorzy eLyMPuS uważają je za zbędne dla optymalizacji. [MÓJ WNIOSEK + ŹRÓDŁO GECCO'26]
3. **Gdzie przełożenie jest wprost (przypadek idealny).** Tylko NHB, f1: LR–batch i LR/batch–architektura (Hirose).
   Nasz pomiar L2 to potwierdza, z dwiema różnicami protokołu: my czytamy valid acc jednego seeda, oni test acc średnią z
   3 seedów. FCNet, f1: wprost jako interakcje (R2), co według C.1 daje tylko „możliwą zależność”; L1 pokazuje, że wiele
   z tych par rzeczywiście zmienia porównania ponad szum. [ŹRÓDŁO + POMIAR]
4. **Gdzie tylko dedukcja.** JAHS, f1: wszystkie pary ze źródłem to przeniesienie z innych sieci lub innego protokołu
   (van Laarhoven, Chen, Hernández-García); bez L4 żadna nie jest sprawdzona na danych JAHS. NB201, f1: brak źródła o
   parach krawędzi. [MÓJ WNIOSEK]
5. **f2.** Pewna wiedza tylko z definicji: JAHS (liczba parametrów to dokładna suma wkładów krawędzi, F-6). Dla czasu
   (NHB, FCNet) i energii (NB201) literatura mówi tylko, że koszt nie musi być sumą operacji (R5, inne sieci). Pomiar:
   log(czas) jest blisko sumy (R² 0,93–0,99), ale nie dokładnie, a szum czasu jest duży; energia na NB201 nie jest sumą
   (R² 0,88), a porównania operacji na większości krawędzi zmieniają się z innymi krawędziami (D_rank). Brak sumy sam w
   sobie nie dowodzi zależności (C.1); rozstrzyga D_rank. [DEFINICJA + POMIAR]
6. **Co to znaczy dla trzech dróg z B.1.** Decyzja autora G1-5: drogi (i)+(iii) i droga (ii) jako **osobne warianty**
   eksperymentu (P3-eLyMPuS-knowledge_graph i P3-eLyMPuS-negative_knowledge_graph). Materiał:
   - droga (i) — krawędzie z wiedzy o zależnościach: f1 na NHB (wprost), FCNet (interakcje + pomiar), JAHS (dedukcja);
   - droga (ii) — pominięcie weryfikacji: wymaga kompletnej listy par zmiennej; ze źródłem pewnym tylko f2 na JAHS
     (definicja); dla f1 nigdzie. Literatura nie daje źródeł niezależności (R4), a niezależności nie da się empirycznie
     potwierdzić (FOGA'25, A.3) — wariant negatywny opiera się więc na definicji przestrzeni albo na pomiarze L1–L4;
   - droga (iii) — linkage piramidy: ta sama wiedza co (i); precedens u autorów eLyMPuS (suplement LyMPuS S-II, A.3).
   Konsultacja z M. Przewoźniczkiem (`v006-g1-decisions.md`, K-1, K-2): pomysł zasiewania prawdziwej, niekompletnej
   wiedzy — „bardzo fajny”; dla par bez wiedzy — **„do both”**: wariant „graf jak kompletny G, bez weryfikacji” i
   „pary nieznane, weryfikacja 1/x”, porównane na naszych instancjach.
7. **Pytania otwarte** (stan 2026-11-21: przyjęte robocze stanowiska, G0 zamknięte):
   - **do M. Przewoźniczka** (mail z 2026-11-18; pytania a–d, każde jako nasze stanowisko + pytanie o jego
     doświadczenie): a) wystarcza niezależność w sensie G_NM, nie strukturalna (GECCO'21 Def. 1); b) pomijanie weryfikacji
     per zmienna niczego nie psuje; c) niezależność = wiedza o f_true, błędy z szumu = koszt, z zastrzeżeniem I1 (C.1);
     d) weryfikacja pełnego porządku wartości zmiennych k-arnych (B.1);
8. **Pełnej tablicy nie policzymy sami (dopisane 2026-11-18, z dyskusji G1 blok 1).** Tablice benchmarkowe powstają
   na klastrach z dużymi zasobami obliczeniowymi; bez takiego sprzętu pełnej tablicy dla nowego zbioru nie da się policzyć. Źródła:
   - [ŹRÓDŁO: Hirose i in. 2021 (`hirose2021nashpobenchii`), §3.2 i Acknowledgments] NHB: „We use a single NVIDIA V100
     GPU to train each model”; „We used the computational resource of AI Bridging Cloud Infrastructure (ABCI) provided
     by the National Institute of Advanced Industrial Science and Technology (AIST)”. Łącznego kosztu w paperze nie
     znalazłem; z czasów w tablicy: 145 584 treningi × ~260 s ≈ ~440 GPU-dni V100 [MÓJ SZACUNEK].
   - [ŹRÓDŁO: Ying i in. 2019 (`ying2019nasbench101`), §1] NAS-Bench-101: „utilizing over 100 TPU years of computation
     time”.
   - [ŹRÓDŁO: Duan i in. 2021 (`duan2021transnasbench101`), §1] TransNAS-Bench-101: „Generating the benchmark takes
     193,760 GPU hours, i.e., 22.12 years of computation on one NVIDIA V100 GPU”.
   - [ŹRÓDŁO: Bansal i in. 2022 (`bansal2022jahsbench`), §1] tablice pozwalają symulować w sekundach na jednym rdzeniu
     CPU runy, „that would have otherwise taken multiple days on a powerful GPU cluster. The availability of these
     benchmarks democratized NAS research, enabling small academic labs to work on NAS”.
   - Nasz sprzęt [MÓJ SZACUNEK; czasy: mediana 312 s z retreningów v005, `results/retraining/runs/nhb__*.json`]: pełna
     tablica jak NHB dla nowego zbioru (48 528 treningów, 1 seed) ≈ ~11 miesięcy na RTX 3050 Ti, ~10 lat na Hetznerze
     (CPU); 3 seedy ≈ ~2,8 roku / ~30 lat.
   Skutek dla G1-10(b) („pełny pomiar innej tablicy jako górna granica”): dla NHB odpada; zostaje wycinek kontekstów
   (do bazy zależności wystarcza, §C.2 i DLED: zależność sprawdza się na pojedynczych rozwiązaniach — GECCO'22 §2) albo
   istniejące źródła (NB201, JAHS, PD1). **Rozstrzygnięte 2026-11-18 (`v006-g1-decisions.md` G1-15):** własny wycinek
   na CIFAR-100; NB201 (1 seed przy 12 epokach na cifar100 / ImageNet16) i JAHS + PD1 odrzucone.
9. **Zależności ogólne dla rodziny vs specyficzne dla problemu (dopisane 2026-11-18; podstawa decyzji G1-13).** Literatura
   pokazuje oba rodzaje: reguły przenoszące się między sieciami i zbiorami (Goyal 2017 §2 + Hirose 2021 §4.1–4.2;
   pomiar L5 [P2, 2026-11-22: Klein, Hutter §4.3 init LR usunięte — porównanie między zbiorami, R1-e]) oraz reguły zależne od architektury i zbioru (Hirose 2021 §4.3; Klein, Hutter
   2019 §4.3 — aktywacje, rozmiary warstw; Hernández-García, König 2018). **⚠️ ZASTRZEŻENIE DO WERYFIKACJI:** żadne
   przeczytane źródło nie formułuje wprost podziału na zależności „ogólne dla rodziny problemów” i „specyficzne dla
   instancji” — to **nasza interpretacja** zebrana z kilku prac. Przy weryfikacji pracy i przed tekstem: (a) szukać źródła
   wprost (plan v006, C.3); (b) bez źródła — w artykule jako założenie, opisane w Limitations (plan v006, G9);
   (c) nie przedstawiać jako ustalenia literatury. [MÓJ WNIOSEK z R1 + L5]
