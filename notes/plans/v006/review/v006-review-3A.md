# v006 — recenzja 3A: decyzje w świetle źródeł (literatura i kod benchmarków)

Recenzent niezależny (sesja Claude, 2026-11-28). Zakres: czy decyzje G0–G5 są poprawne wobec literatury
w `notes/articles/` i kodu benchmarków. Nie czytałem `v006-review-3B.md` ani `-3C.md`. Nie modyfikowałem niczego poza
tym plikiem i `review/scripts/`. Nie odpytywałem danych instancji docelowych; kod benchmarków czytałem jako definicję.

Oznaczenia: [SPR] sprawdzone (plik:linia / PDF strona + cytat), NIESPRAWDZONE, [WNIOSEK] mój wniosek,
[RACHUNEK] mój rachunek (skrypt w załączniku), „źródło wtórne”. Strony PDF = numer strony pliku (nie nadruk), chyba że
napisano inaczej. Skróty: `rej` = `g1/v006-g1-decisions.md`, `g2` = `g2/v006-g2-decisions.md`, karta G =
`v006-sources/elympus-domain-graph.md`, karta N = `nashpobench2plus.md`, karta Q = `p3net-gate-quantile.md`.

---

## 1. Podsumowanie

**Gotowość do G6a (z perspektywy źródeł): warunkowo tak.** Powołania na literaturę w kartach i rejestrze są w zdecydowanej
większości zgodne z kontekstem cytatu (sprawdziłem 41 powołań, 30 bez uwag). Nie znalazłem błędu krytycznego (żadnego,
który zmienia odpowiedź na pytanie badawcze albo łamie zakaz wycieku do bazy lub q). Dwie sprawy dotyczą jednak
pomiarów, które według `plan:25` biegną **przed G6a** (kalibracja c i walidacja D-G15 na NB201), więc trzeba je
rozstrzygnąć przed tymi pomiarami.

**Gotowość do G6b: po rozstrzygnięciu pozycji „ważne” (§2) i pytań (§4).**

**Trzy największe ryzyka:**

1. **Filtr B nie jest w pełni algorytmem, a jego kalibracja nie przenosi się na pomiar D** (nowe, ważne). Brak
   estymatora σ w karcie i kodzie (D-G4: „σ z rozrzutu między seedami tej samej konfiguracji” — bez definicji). Kalibracja
   c liczy przypadki szumu po `kb` wartościach drugiej zmiennej, a pomiar D po C(kb, 2) parach wartości
   (`graph.py:117-136` vs `146-160`) [SPR]; przy NB201 (kb = 5) D ma 2× więcej porównań na parę, przy LR (kb = 8) 3,5×
   [RACHUNEK]. Gwarancja „≤ 5 % par z D > 0 na samym szumie” dotyczy innej statystyki niż ta, którą filtr chroni
   [WNIOSEK, niezmierzone].
2. **Walidacja filtra B (D-G15) porównuje graf z repliki, która jest częścią własnego wzorca** (nowe, ważne; lista
   kontrolna pkt 1). Wzorzec = „graf z wartości uśrednionych po seedach” (`g2:48-49`), badany graf = jeden seed (NB201
   777) albo połówka A (FCNet seedy 0, 1). Ta sama replika wchodzi do obu stron porównania → Jaccard zawyżony [WNIOSEK].
3. **Przewaga informacyjna KG dla f2 na NB201 nie jest ujawniona** (nowe, ważne). f2 = energia HW-NAS-Bench (Jetson
   TX2), funkcja samej architektury; zbiory NB201 różnią się w niej tylko rozmiarami map cech i warstwy końcowej
   (HW-NAS-Bench, PDF s. 4: „varies the feature map sizes and the dimensions of the final fully-connected layer to handle
   its considered three datasets”) [SPR]. Graf f2 ze źródła cifar100 jest więc niemal grafem f2 celu cifar10-valid —
   transfer f2 jest bliski oracle [WNIOSEK]. `CLAUDE.md` §3 wymaga jawnego wykazania takiej przewagi; w rejestrze i karcie
   nie znalazłem tego zdania (grep: brak).

Poza tym: zdanie karty N „nasza siatka = punkty danych, więc nie korzystamy z interpolacji surogatu” jest sprzeczne
z artykułem (dane obejmują ≈ 1,4 % funkcjonalnie różnych ustawień HP na architekturę) — do poprawy przed tekstem; oraz
nierozstrzygnięta kwestia, czy surogat II-Plus daje te same wartości komórkom strukturalnie równoważnym (pytanie P4).

---

## 2. Tabela: decyzja ↔ źródło ↔ cytat ↔ ocena ↔ waga ↔ nowe / ujawnione

Wagi: K = krytyczne, W = ważne, D = drobne, — = bez uwag. „Ujawnione” = problem zapisany już w dokumentach (gdzie).

### 2a. Znaleziska (posortowane wg wagi)

| # | Decyzja | Źródło przypisane | Co mówi źródło (cytat / kod) | Ocena | Waga | Nowe / ujawnione |
|---|---|---|---|---|---|---|
| F1 | D-G4, W-G5, W-G7 (karta G:51, 145); U-4 (1) `rej:979` | własna konstrukcja (U-4: „bezpośredniego źródła reguły c·2σ brak”, `rej:975`) | Kod: kalibracja `_directed_noise` pętla `for bv in range(kb)` (`graph.py:146-160`), pomiar `_directed_strength` pętla `combinations(range(kb), 2)` (`graph.py:117-136`); `calibrate_c` dostaje „elements = \|Δ\|/(2σ)”, para ma D > 0, gdy któryś element > c (`graph.py:174-186`) [SPR]. Estymatora σ nie ma w kodzie (grep `sigma` w `p3net/v006`: tylko parametry) ani w karcie, interfejsach, odpowiedziach G3/G4 [SPR, grep] | **wykracza** (cel „FP ≤ α dla D” nie wynika z procedury); **brak algorytmu** σ (`CLAUDE.md` §4) | **W** | **nowe**. Uwaga: jeśli σ jest jedną stałą na źródło, skala σ się skraca (próg = kwantyl w jednostkach 2σ) i zostaje tylko problem liczby porównań [WNIOSEK] |
| F2 | D-G15 (karta G:92), G2-D2a (`g2:48-49`, zmiana b-1 `g2:68`), W-G7 / Q1-29 | Kitchenham (kontrola), własna konstrukcja | `g2:48`: „Wzorzec: graf z wartości uśrednionych po seedach (to widzi bieg…)”; badany graf: „z jednego seeda” [SPR]. NB201: D na 777 (G1-V6 (v), `rej:138`), wzorzec = średnia 777/888(/999); FCNet: D na połówce A (0, 1), wzorzec = średnia 4 seedów (`fcnet.py:28-31`) [SPR] | **wykracza** — rozłączność (zbiór, seed) z Q1-29 dotyczy kalibracji vs walidacji, nie wzorca vs badanego grafu | **W** | **nowe** (lista kontrolna 1: ta sama replika benchmarku do dwóch celów) |
| F3 | G1-O6 f2 NB201 (`rej:101`), R2-D18 (`rej:614-621`), D-G10 | Li i in. 2021 (HW-NAS-Bench) §3 | PDF s. 4: „varies the feature map sizes and the dimensions of the final fully-connected layer to handle its considered three datasets” [SPR]; tablica v005: `edgegpu_energy`, Jetson TX2 (`v005/benchmarks.py:131-138`) [SPR]; źródła v006: ta sama metryka per zbiór (`v006/benchmarks/nb201_source.py:7-8`) [SPR] | **zgodne co do faktu**; brak wniosku o przewadze informacyjnej (`CLAUDE.md` §3) | **W** (ujawnienie w prerejestracji; ew. analiza H1′ per cel) | **nowe**. R2-D18 porównuje cifar100 ↔ ImageNet16-120, celowo bez celu — słusznie (bez wycieku), ale nie mówi, że f2 celu ma tę samą strukturę z definicji |
| F4 | Karta N §5, punkt 2 („nasza siatka = punkty danych (U-1 (a)), więc nie korzystamy z interpolacji surogatu”) | Hirose i in. 2026, s. 5 | PDF s. 5: „exactly eight hyperparameter configurations are evaluated for each of the 1,011 unique architectures”; „(48 NHB2 HPs + 8 NHB2+ HPs) × 1,011 unique architectures × 12 epochs” [SPR]; NHB-II (48 HP) ma stałe WD 5·10⁻⁴, flip 0,5, SGD z momentum 0,9 (Hirose 2021, PDF s. 6–7: „stochastic gradient descent with Nesterov's momentum of 0.9 … weight decay of 5 × 10⁻⁴ … random horizontal flip with the probability of 0.5”) [SPR] | **sprzeczne**: siatka ma 5 184 ustawień HP, 4 032 funkcjonalnie różnych; dane: 56 na architekturę = 1,39 %, a poza ustawieniami NHB-II tylko 8 = 0,20 % [RACHUNEK]. Prawie każde zapytanie to uogólnienie MLP | **D** (opis; idzie do Limitations) — ale wysoka widoczność | **nowe**. Pochodne: struktura 38 par z nowymi HP na celu jest wyuczona przez MLP z 8 losowych punktów na architekturę [WNIOSEK]; dotyczy też interpretacji oracle KG na II-Plus |
| F5 | D-N1, D-N4, Q2-31 (`g4/v006-g4-answers.md:83`: „równoważność strukturalna komórek nie wchodzi”), `nhb2plus.py:128-131` | Hirose 2026 s. 5; Hirose 2021 s. 6 | Dane zbierano dla 1 011 unikalnych architektur z 4 096 kodów (2026, s. 5) [SPR]; wejście MLP = surowe `cellcode_0..5` (`api.py:13-27`, `404-442`) [SPR]. Czy dane uczące obejmują wszystkie 4 096 kodów (kopie równoważnych), czy tylko reprezentantów: **NIESPRAWDZONE** (nie wynika z artykułu ani z `api.py`) | **założenie niesprawdzone** (lista kontrolna 3) | **W** (jeśli uczono tylko na reprezentantach: komórki równoważne dostają różne f1 → sztuczne zależności między krawędziami i niepełny licznik duplikatów R2-D14) | **nowe** → pytanie P4 |
| F6 | Karta N D-N8a (karta N:147: „jedyne ujawnione spojrzenie na dane tej instancji”) vs D-N2 (karta N:88) | — | D-N2 zapisuje odczyt `output_range` = [6, 100] z `mlp_config_epoch{12,200}.json` (I2-11, 2026-11-27); dolna granica 6 = minimum dokładności w danych uczących II-Plus (artykuł s. 6: „clamped … between the minimum value observed in the training dataset and … one”) [SPR] | zdanie „jedyne spojrzenie” **nieprawdziwe**; odczyt nie wpływa na żadną decyzję (granice f1 = [0, 100] ustalone wcześniej w U-2) [WNIOSEK] | **D** (ujawnienie) | **nowe** → pytanie P5 |
| F7 | G1-13 (`rej:49`) — źródła „reguł specyficznych” | Hirose 2021 §4.3; Hernández-García, König 2018; Klein, Hutter 2019 §4.3 | Hirose 2021, PDF s. 9: „the best-performed ratio differs depending on the architectures, i.e., the best combination of the learning rate and batch size are different” [SPR]; HGK, PDF s. 1: „the hyperparameters are not carefully tuned for the architecture and data set” [SPR] | **wykracza**: obie prace mówią o **wartościach optymalnych** zależnych od instancji, nie o **strukturze zależności** specyficznej dla instancji. Hirose §4.3 dowodzi raczej istnienia zależności architektura × (LR, batch) w ogóle — czyli zależności „ogólnej” w sensie G1-13 [WNIOSEK] | **D** (tekst G9) | ujawnione częściowo (G1-13 = nasza interpretacja, `CLAUDE.md`; Klein–Hutter R1-e); **nowe**: to samo zastrzeżenie dotyczy Hirose §4.3 i HGK |
| F8 | Karta G §1 („Twierdzenie 1 (fałszywa krawędź kosztuje tylko trafienia)”), G2-D2a zmiana b-1 (`g2:68`) | LyMPuS GECCO'26, Tw. 1 | Tw. 1 (wersja ze strony autora, PDF s. 3): przy równości x i x′ na zmiennych sąsiednich g w G wynik porównania jest ten sam [SPR, sens; tekst symboli nieczytelny po ekstrakcji]. W artykule brak zdania o nadmiarowych krawędziach (grep „superset”, „false dependenc…”, „redundant”: 0) [SPR] | **wykracza nieznacznie**: to poprawny wniosek z Tw. 1 (kontekst nadzbioru sąsiadów zawiera kontekst prawdziwy), nie treść twierdzenia [WNIOSEK] | **D** | częściowo ujawnione (`rej` G1-O7: „[MÓJ WNIOSEK]”); karta podaje jako treść twierdzenia |
| F9 | D-G11 (karta G:63: „weryfikacja 1/x **bez zmian jak w publikacji**”), W-G3, W-G4 | LyMPuS GECCO'26 §3.3 | Artykuł opisuje 1/x bez reguły „VIG pusty” (s. 4–5: „We use a simple strategy denoted as 1/x …”) [SPR]; reguły (1) „always verify while the VIG is empty”, (2), (3) pochodzą z kodu referencyjnego (`v005/elympus.py:137-141`, karta v005 Z-E3) [SPR] | **wykracza w opisie**: harmonogram = artykuł + 3 reguły kodu referencyjnego; reguła wyłączana w KG nie jest regułą z publikacji | **D** | **nowe** (sformułowanie); W-G3/W-G4 opisują zachowanie poprawnie |
| F10 | G2-D2a (`g2:51`: „JAHS pominięty (brak szumu, N = 0)”), G1-O9 „deterministyczny surogat JAHS” (`rej:109`) | Bansal i in. 2022 (JAHS) | PDF s. 3: „We also discovered significant noise in the performance dataset for the Colorectal-Histology task”; s. 10: „there is some noise in the performance data for the Colorectal-Histology task. Our surrogate models for this task … underperform” [SPR]. Ewaluacja deterministyczna: `base.py:32-33` (wg `rej:984`) [SPR wtórnie z rejestru] | **wykracza w opisie**: σ = 0, bo szumu nie da się zmierzyć (jedna ewaluacja surogatu), nie dlatego, że go nie ma; szum danych jest „zamrożony” w surogacie (jak szum statyczny w Walsh GECCO'25, PDF s. 5: „the noise distorting each solution is chosen once”) [SPR, WNIOSEK] | **D** (opis; JAHS colorectal jako źródło bazy może wnosić zależności szumowe, których B nie usunie) | **nowe** |
| F11 | G2-D12 D1, G1-V6 (v) (seedy 777/888 dla wszystkich architektur) | NATS-Bench tss (kod `nats_bench`), nie artykuł NB201 | Artykuł NB201 (v1.0), PDF s. 16: „6219 architectures are trained once, 1621 … twice, 7785 … three times” [SPR] — inne wydanie niż NATS-tss używane w kodzie (`nas_bench_201.py:104`); obecność 777 i 888 sprawdzona na próbce 300 architektur (`g2:57-60`) [SPR wg zapisu]. PDF NATS-Bench brak w `notes/articles` (wpis `dong2021natsbench` jest w `refs.bib:44`) [SPR] | **zgodne na próbce**; pełny zbiór NIESPRAWDZONY; źródło pierwotne (artykuł NATS-Bench) niedostępne lokalnie | **D** | **nowe** (zaległość cytowania + ryzyko wyjątku przy losowym kontekście bez 888) |
| F12 | D-Q6 (karta Q:52) | Dushatskiy i in. GECCO'21 §2.4.1 (źródło bramki, karta Q §2) | PDF s. 4: „After evolving one solution in SA-P3-GOMEA, the surrogate model is retrained … The frequency of the model retraining can be potentially adjusted, but we stick to this natural retraining schedule” [SPR] | D-Q6 (przed każdą predykcją bramki, gdy przybyła ewaluacja) = Bartnik B6, **inne niż Dushatskiy** (raz na rozwiązanie) | **D** (ujawnienie: odstępstwo także od pracy źródłowej bramki, nie tylko od kodu v005) | **nowe**; zastrzeżenie „dwie zmiany naraz” jest w karcie Q:80-81 |
| F13 | G1-14 P4 (`rej:50`: „analiza wrażliwości, Kitchenham §6.5.6”) | Kitchenham, Charters 2007 §6.5.6 | PDF s. 38 (§6.5.6): „the results of the analysis should be repeated on various subsets of primary studies” [SPR] | **wykracza**: u Kitchenham to wrażliwość na podzbiory prac w metaanalizie, u nas krzywa po siatce parametru metody — zapożyczenie nazwy | **D** | **nowe** (analogicznie do R2-P13 dla kappy, które jest już oznaczone jako adaptacja) |
| F14 | Karta N D-N2 (karta N:88: `api.py:376-377`), §2.2 (`api.py:378-379`) | kod API II-Plus | przycięcie do `output_range`: `api.py:378-379` w wersji z `vendor/nashpobench2plus-env` [SPR] | niespójne numery linii w jednej karcie | **D** | **nowe** |
| F15 | G2-D1 (`g2:31-33`: „poza rodziną Holma”) | — | po b-1 rodzina H1′/H2′ jest sekwencyjna (karta G D-G14), bez Holma | nieaktualne określenie | **D** (spójność, nie źródło) | **nowe** |

### 2b. Powołania sprawdzone bez uwag (zgodne)

| Decyzja | Źródło | Cytat / dowód | Ocena |
|---|---|---|---|
| G1-7 (`rej:43`) — pełny VIG bezużyteczny | Przewoźniczek i in. GECCO'26 (noised PX) | PDF s. 4: „Full VIGs are useless for PX”; kontekst: maski PX (zastrzeżenie (1) w G1-7 to oddaje) [SPR] | zgodne |
| G1-7 — idealna DSM i próg | jw. | s. 3–4: „A perfect DSM is a matrix that allows recovering VIG G with the following rule: for some threshold θ if D(g,h) > θ then G(g,h) = 1” [SPR]; R2-P10 poprawnie nazywa użycie „naszą adaptacją” | zgodne |
| G1-7 — ML ma pełne VIG | Przewoźniczek i in. GECCO'25 (Walsh) §4.2 | „For every considered real-world problem instance, all considered VIG types were full graphs” (s. 6; instancje kNN / BS / OPS) [SPR]; szum statyczny („chosen once”) — pasuje do tablic deterministycznych [SPR] | zgodne |
| G1-7 — tylko najsilniejsze; trudny próg | jw. §1 | „use only the strongest dependencies … it may be hard to decide what threshold shall we use” (s. 1) [SPR] | zgodne |
| G1-7 — ważony VIG | Tinós i in. GECCO'23 (GAwLL) | „weights indicate the strength of the interaction between variables” (s. 1) [SPR] | zgodne |
| G1-O1 — gęstość = odsetek par | noised PX §2 | „the epistasis of G it uses, i.e., the percentage of pairs marked as dependent”; „the correct value of the threshold cannot be obtained from the DSM, without the knowledge of VIG” (s. 3) [SPR] | zgodne |
| U-3a / karta G §11 — brak ważonego testu niemonotoniczności | noised PX, s. 1 | „However, the weighted non-monotonicity check is not available.” [SPR] | zgodne |
| `rej:31` — dark gray, ELL | Przewoźniczek i in. GECCO'22 | „Dark Gray Optimization refers only to the improvements on the optimizer level”; „are proven never to mark two independent genes as dependent” (s. 1) [SPR] | zgodne |
| G1-T8 — partial VIG | jw. | „it is a partial VIG or complete VIG” (s. 2) [SPR] | zgodne |
| G0-A1, karta G §4 — problem „middle” | FOGA'25 (Empirical Linkage Discovery in BO) | „middle”: niezależne przy λ = 0 i λ = 1, zależne dla λ ∈ (0, 1) (PDF s. 5) [SPR]; FIHC v006 akceptuje na dominancji, cele osobno → argument poprawny [WNIOSEK]; potwierdzone U-3a pyt. 5 | zgodne |
| G1-V7 — Baluja „50 %” | Baluja 2002 | PDF s. 14: „a penalty is applied to a randomly selected 50% of them [edges not in the graph]” [SPR] — rejestr słusznie zabrania cytowania jako precedensu zamian | zgodne |
| G1-O7 — uśrednianie Q_d | Hauschild i in. 2012 | PDF s. 14: „proportion Q_d … when averaging over all available models” [SPR]; R2-P11 „nasza adaptacja” | zgodne |
| G1-V5 — 10-fold CV | jw. | PDF s. 16: „we used 10-fold cross-validation … 9 of these 10 subsets to learn PCM” [SPR]; rejestr podaje „s. 15” (prawdopodobnie nadruk) | zgodne (strona: D, bez znaczenia) |
| G1-13 — reguła ogólna LR ↔ batch | Goyal i in. 2017 §2 | „Linear Scaling Rule: When the minibatch size is multiplied by k, multiply the learning rate by k” (s. 2) [SPR] | zgodne |
| G1-13 — Hirose 2021 §4.2 | Hirose i in. 2021 | PDF s. 8–9: „the scaling rule is also valid in our dataset on average” [SPR]; wykluczenie z tabeli par (protokół §7 pyt. 1) poprawne, bo pomiar na celu NHB | zgodne |
| G1-O5 — silne interakcje z dala od optimum | Pushak, Hoos 2022 | PDF s. 20: „the hyper-parameters tend to interact most strongly in regions of the configuration space that are far from optimal” [SPR] | zgodne (ale zob. §3: ta sama praca jest częściowo przeciwna tezie) |
| G1-V4, G1-14 — BP12, BP13 | Lindauer, Hutter 2020 | PDF s. 10: „Best Practice 13: Report End-to-End Resources Required for the Entire NAS Method”; BP12 o raportowaniu strojenia (s. 9–10) [SPR] | zgodne |
| G1-T6 — cele z algorytmu referencyjnego | Hansen i in. (COCO) 2016 | PDF s. 7: „runlength-based target values … based on a reference data set … a single reference algorithm has generated this data set” [SPR] | zgodne |
| G1-T6 — holdout | Nosek i in. 2018 (manuskrypt) | PDF s. 9: „Sealing a holdout dataset and preregistering the outcomes of the discovery process” [SPR] | zgodne |
| G1-V2, R3-PAR — PAR2 / PAR10 | Bartz-Beielstein i in. 2020 | PDF s. 22: „It penalizes unsuccessful runs with a multiple of the maximum allowed budget – penalty factors ten (PAR10) and two (PAR2)” [SPR] | zgodne |
| G1-6, protokół — sekcje Kitchenham | Kitchenham, Charters 2007 | §5.4 „Developing a Review Protocol”, §6.2.3 „Reliability of inclusion decisions” (kappa), §6.4.3 „Data extraction procedures” (dwie osoby) [SPR: numery i treść] | zgodne; protokół (`domain-graph-lit-protocol.md:7`) pisze „nie sprawdzone ponownie w PDF-ie” — teraz sprawdzone |
| D-G4b — FCNet 4 powtórzenia | Klein, Hutter 2019 | PDF s. 2: „We repeated the training of each configuration 4 independent times with a different seed” [SPR] | zgodne |
| U-4 (3) — FCNet bieg = średnia 4 seedów | kod | `substrates/fcnet.py:28-31`: „f1 = validation MSE … mean over the 4 training seeds; f2 = training time … mean over the 4 seeds” [SPR] | zgodne |
| U-4 (3) — NB201 deterministyczne | kod | `nas_bench_201.py:107-120`: `is_random=False` uśrednia zalogowane triale [SPR] | zgodne |
| D7-1, U-4 (3) — NHB seed stały | kod API NHB-II | `.venv/.../nashpobench2api/api.py:46-50`: `self.seed = self.seeds[0]` [SPR]; Hirose 2021 s. 10: „validation accuracy of 12 epoch training with a specific random seed” [SPR] | zgodne |
| F-6 / `rej:179` — JAHS f2: D_rank = 0 dla 45/45 | kod | f2 = liczba parametrów komórki z tablicy (`jahs_bench_201.py:101-105`, `360-371`) [SPR] — wielkość addytywna po krawędziach, więc brak interakcji jest spodziewany [WNIOSEK] | zgodne |
| G1-V18 — 713 zapytań JAHS; G1-O5 — 417 NHB | rachunek | 1 + Σ(|D_i|−1) + Σ_{i<j}(|D_i|−1)(|D_j|−1): JAHS 713, NHB 417 (domeny z `nas_genotype.py:29-43`, karta N) [RACHUNEK] | zgodne |
| Karta par §2 — liczności | rachunek | C(6,2) = 15, C(10,2) = 45, C(9,2) = 36, C(8,2) = 28, C(12,2) = 66, 66 − 28 = 38 [RACHUNEK] | zgodne |
| Karta N §2.1, §2.3, D-N3, D-N4, D-N6 | Hirose 2026; `api.py` | 3 seedy, cel = średnia (s. 5–6) [SPR]; `df.loc[df["optimizer"] == "Adam", "momentum"] = 0.0` (`api.py:406`) [SPR]; log10 dla LR, WD, batch (`api.py:29`) [SPR]; XGBoost z `epoch = 0`, MLP z `epoch − 1` (`api.py:458-470`) [SPR]; `inference_device` (`api.py:101-104`) [SPR] | zgodne (indeks epoki 0- vs 1-based obsłużony przez API; lista kontrolna 2 — bez uwag) |
| D-N2 — skala procentowa | `api.py:378-379`, artykuł s. 6 | artykuł: dokładność w ułamku („theoretical maximum value, i.e., one”), kod: % (I2-11) [SPR] | zgodne po poprawce I2-11 (już ujawnione) |
| D-Q2, D-Q4, D-Q7 — kierunek kwantyla | Dushatskiy GECCO'21; `bartnik.py:73-87` | Dushatskiy s. 4: maksymalizacja, próg = α-kwantyl, α = 1 na starcie; v006 minimalizuje z (1 − α)-kwantylem (`gate.py:45-48`) [SPR] — przy α = 1 oba = „lepszy od wszystkich” [WNIOSEK] | zgodne |
| G1-15 / G1-O12 — protokół NHB | Hirose 2021 s. 6–7 | „eight initial learning rates and six batch sizes”; SGD Nesterov 0,9, WD 5·10⁻⁴, flip 0,5 [SPR] | zgodne |
| G1-O15 — 200 epok tylko 100 architektur | Hirose 2026 s. 5 | „48 NHB2 HPs × 100 architectures + 8 NHB2+ HPs × 1,011 architectures) × 200 epochs” [SPR] | zgodne |
| Karta N §5 — τ = 0,940 | Hirose 2026 | „mean Kendall rank correlation coefficient of the eight adopted surrogate models … is 0.940” [SPR] | zgodne |
| R3-N6, D-N5 — momentum–optymalizator z definicji | `api.py:406`; Hirose 2026 Tab. 2 („Momentum is a conditional variable that depends on the Optimizer choice”) [SPR] | zgodne; przewaga informacyjna ujawniona (karta G:41-42) |

---

## 3. Źródła przeciwne i decyzje bez źródła

### 3a. Źródła w `notes/articles/` przeciwne decyzji albo jej założeniu

1. **Pushak, Hoos 2022 (AutoML Loss Landscapes)** — częściowo przeciwne **założeniu tezy** (że wiedza o zależnościach
   przyspiesza optymalizację). PDF s. 16: „most of these interactions are relatively benign from the perspective of
   a hyper-parameter optimizer”; s. 21: „a simplistic optimization procedure that naïvely optimizes each hyper-parameter
   independently … was able to find final configurations that were statistically tied with the optimal configuration”
   [SPR]. Badali m.in. **FCNet na wszystkich czterech zbiorach** (Tab. 1, s. 10) [SPR] — to instancje docelowe, więc praca
   słusznie nie wchodzi do tabeli par, ale jako argument przeciw tezie powinna być w Related Work / Limitations.
   W v006 cytowana tylko w G1-O5, w sensie wspierającym. **Nie zmienia decyzji**; wzmacnia sens ramienia MO-LS (G2-D1)
   i interpretację wiersza „nieodrzucona” w §9 karty G [WNIOSEK].
2. **Thierens, Bosman GECCO'12 (Predetermined versus Learned Linkage Models)** — przeciwne naiwnemu oczekiwaniu, że
   zadana z góry struktura pomaga linkage: „for problems with intricate interaction structure – they are actually less
   efficient than LTGA that dynamically learns a hierarchical tree model” (abstrakt, s. 1) [SPR]. KG wprowadza graf do
   linkage piramidy (`vig_known`, kara +1, D-G11), ale nie zastępuje uczenia — ryzyko złagodzone [WNIOSEK]. Praca jest
   omówiona w G0 (`g0/v006-g0-literature.md:33, 150, 201`), **ale nie występuje w rejestrze G1, G2 ani w kartach**
   (grep: 0) — do Related Work i do interpretacji wiersza „V0 szybszy” w §9.
3. **NAS-Bench-201 v1.0 (artykuł)** — stan seedów (6 219 architektur z jednym treningiem, s. 16) przeczy założeniu
   „777 i 888 dla każdej architektury”, jeśli czytelnik zestawi je z cytowanym artykułem NB201; projekt używa NATS-tss,
   gdzie próbka 300 to potwierdza (F11). Do opisu źródła danych.
4. **Wspierające (dla symetrii, `CLAUDE.md` §7):** Hauschild i in. 2012 (transfer struktury między instancjami
   „with similar structure”, s. 1); NB201 (rankingi architektur zgodne między zbiorami, PDF s. 7: „generally consistent ranking
   over the three datasets”) [SPR] — wspiera transfer f1 na NB201.

### 3b. Decyzje bez źródła — czy są oznaczone

| Decyzja | Oznaczenie w dokumentach | Ocena |
|---|---|---|
| G1-13 podział ogólne / specyficzne | „nasza interpretacja — żadne źródło nie formułuje go wprost” (`rej:49`), `CLAUDE.md`, plan G9 | oznaczone; uzupełnić o F7 (cytaty o wartościach optymalnych ≠ struktura). Hauschild 2012 to najbliższe źródło częściowe („problems with similar structure”) |
| U-4 B: reguła c·2σ, kalibracja c | „Bezpośredniego źródła reguły c·2σ brak [MÓJ WNIOSEK]” (`rej:975`) | oznaczone; brak estymatora σ (F1) |
| A3 `transfer_q` | „Reguła jest naszą konstrukcją, bez źródła” (`rej:266`) | oznaczone |
| R2-D21 MIN_EDGES = 3 | „our constant, no literature source” (`graph.py:41`) | oznaczone |
| G1-V7 10 % / 50 % zamian | „nasz wybór” (`rej:139`) | oznaczone |
| G1-V15 Jaccard ≥ 0,9 | „0,9 — nasz wybór” (`rej:147`) | oznaczone |
| A1 próg FWER 0,060 | „nasza konwencja bez źródła” (`rej:225`) | oznaczone |
| G1-V10 / R2-D7 leniwa dominacja | „nasz pomysł” (karta G §11) | oznaczone |
| D-G6 średnia D ze źródeł | adaptacja Hauschilda (R2-P11) | oznaczone |
| D-G7 siatka q, liczba punktów | „nasz wybór, bez źródła” (`rej:96`) | oznaczone |
| Karta par: ocena „niezależna przy D ≤ N = zgodne” | „[MÓJ WNIOSEK], G2-D8 mówi wprost tylko o «zależnej»” (karta par:122) | oznaczone; decyzja autora przy zatwierdzeniu karty 2026-11-25 („dopowiedzenie oceny w §3”) |
| D-Q2–D-Q8 reguła Bartnik | **[Bartnik, G2-D3]** | oznaczone |
| Kara 351 / 101 za brak celu | „[MÓJ WNIOSEK]” + R3-PAR | oznaczone |
| G1-14 P4 jako „analiza wrażliwości Kitchenham” | brak oznaczenia adaptacji | **nieoznaczone** (F13) |
| D-G11 harmonogram „jak w publikacji” | brak rozróżnienia artykuł / kod | **nieoznaczone** (F9) |

---

## 4. Pytania do autora

- **P1 (F1).** Jaki estymator σ obowiązuje w D-G4: jedna wartość na źródło i cel (np. pierwiastek ze średniej
  wariancji różnicy seedów po wszystkich konfiguracjach kontekstów), na konfigurację, czy na komórkę? Na FCNet: σ
  pojedynczego seeda czy połówki (średnia 2 seedów, wariancja σ²/2)? Zakładam, że ma to być jedna stała na (źródło, cel)
  — wtedy skala σ się skraca i zostaje pytanie P2.
- **P2 (F1).** Czy kalibracja c ma odpowiadać liczbie porównań pomiaru D? Dziś szum ma `kb` przypadków na parę wartości
  i kontekst, D ma C(kb, 2). Opcje: (a) kalibracja na tej samej strukturze przypadków co D (pary wartości b, b′ zastąpione
  parą seedów dla każdej z C(kb, 2) par), (b) zostawić i ujawnić, (c) sprawdzić skutek na syntetyku (tanie, CPU) przed
  kalibracją na NB201.
- **P3 (F2).** Wzorzec walidacji D-G15: czy wzorzec ma być rozłączny z repliką badanego grafu (np. NB201: D na 777,
  wzorzec z 888; FCNet: D na A, wzorzec z B), czy zostaje średnia po wszystkich seedach z jawnym zastrzeżeniem, że
  Jaccard jest zawyżony?
- **P4 (F5).** Czy dane uczące surogatu II-Plus zawierają wszystkie 4 096 kodów komórek (kopie równoważnych), czy tylko
  1 011 reprezentantów? Sprawdzenie wymaga odczytu kolumn `cellcode_*` z danych Zenodo (instancja docelowa) albo pytania
  do autorów benchmarku — decyzja autora, czy i jak (bez odczytu wartości celów). Jeśli tylko reprezentanci: czy
  adapter ma kanonizować komórkę przed zapytaniem (jak NHB-II, które ma wartości dla 4K kodów, Hirose 2021, PDF s. 5–6)?
- **P5 (F6).** Czy dopisać odczyt `output_range` = [6, 100] (I2-11) do ujawnień prerejestracji obok D-N8a i poprawić
  zdanie „jedyne ujawnione spojrzenie”?
- **P6 (F3).** Czy przewagę informacyjną f2 na NB201 (energia = funkcja architektury, wspólna dla zbiorów poza
  warstwą końcową i mapami cech) ujawnić tylko w prerejestracji i tekście, czy też raportować efekt H1′ osobno dla
  grafu f1 i f2 (eksploracyjnie)? Podobnie f2 na NHB / II-Plus (czas treningu zależy głównie od architektury i batcha) —
  tam jest już zastrzeżenie o transferze sprzętu (G1-15), ale nie o wspólnej strukturze między zbiorami.
- **P7 (F4).** Zdanie z karty N §5 do poprawy: proponuję „siatka = wartości z Tabeli 3, ale kombinacje są w ≈ 1,4 %
  danymi uczącymi (56 z 4 032 ustawień HP na architekturę), reszta to uogólnienie MLP”. Czy zgadzasz się z rachunkiem
  i z tym, że SGD w II-Plus = SGD z Nesterovem z NHB-II (NIESPRAWDZONE; artykuł 2026 pisze tylko „SGD”)?
- **P8 (§3a).** Czy Pushak–Hoos 2022 i Thierens–Bosman 2012 mają wejść do Related Work v006 jako źródła przeciwne
  (i do listy przed przeszukaniem Scholar/DBLP w C.3)?

---

## 5. Rozliczenie pokrycia

### 5a. Spis pozycji w zakresie (ID + plik:linia)

**Z powołaniem na źródło (literatura / kod benchmarku):** G1-7 `rej:43`, G1-10 `rej:46`, G1-13 `rej:49`, G1-14 `rej:50`,
G1-15 `rej:51`, K-1/K-2 `rej:28-29`, dark gray `rej:31`, D7-1 `rej:62`, G0-6 `rej:65`, G0-A1 `rej:71`, G0-A2 `rej:72`,
G1-T6 `rej:85`, G1-T8 `rej:87`, G1-O1 `rej:96`, G1-O3 `rej:98`, G1-O5 `rej:100`, G1-O6 `rej:101`, G1-O7 `rej:102`,
G1-O8 `rej:108`, G1-O12 `rej:122`, G1-O14 `rej:124`, G1-O15 `rej:125`, G1-V2 `rej:134`, G1-V4 `rej:136`, G1-V5 `rej:137`,
G1-V6 `rej:138`, G1-V7 `rej:139`, G1-V13 `rej:145`, G1-V18 `rej:150`, G1-V19 `rej:151`, A1 `rej:210`, R2-D14 `rej:592`,
R2-D18 `rej:614`, R3-N6 `rej:788`, R3-KP `rej:820`, U-1 `rej:867`, U-2 `rej:885`, U-3a `rej:923`, U-4 `rej:961`;
G2-D1 `g2:20`, G2-D2a `g2:44`, G2-D3 `g2:85`, G2-D7 `g2:129`, G2-D8 `g2:141`, G2-D12 `g2:192`; karta G: §1, D-G3, D-G4,
D-G4b, D-G10, D-G11, §11; karta N: §1–§2, D-N1–D-N9, D-N8a; karta Q: D-Q1–D-Q10; karta par §2; protokół §2, §4, §7;
raport literatury §1–§9.

**Bez źródła (własne):** A3 `rej:254`, R2-D21 `rej:574`, G1-V7 (10/50 %), G1-V15 (0,9), A1 O1 (0,060), G1-V10, D-G7
(siatka), D-G12 (miara, kara 351), U-4 B (c·2σ), karta par ocena „niezależna”, D-G9 (transfer q z NB201).

### 5b. Wynik

| Stan | Pozycje |
|---|---|
| **Sprawdzone bez uwag** (30 powołań) | §2b |
| **Sprawdzone ze znaleziskiem** (15) | F1–F15 (§2a); 0 K, 5 W (F1, F2, F3, F5; F4 opisowo D, ale w ryzykach), 10 D |
| **Niesprawdzone — z powodem** | (1) liczby z rekordów v005 (Q7 33/36, \|δ\| ≤ 0,21, 9/540, 1 620/1 620) — rekordy `c674c91e` to dane testowe v005, poza zakresem „literatura i kod benchmarków”; (2) G1-15 „przy 12 epokach na CIFAR-100 / ImageNet16 tylko 1 seed” i G1-O12 (PD1, Crowded Valley, TaskSet) — wymagają danych / źródeł spoza `notes/articles`; (3) Romano i in. 2006 — PDF to skan bez warstwy tekstu (599 znaków po ekstrakcji), progu 0,147 nie zweryfikowałem; (4) Konietschke–Pauly wzory 2.2–2.3 i Cliff s. 502 — statystyka testu (B), sprawdzałem tylko istnienie PDF-ów (zakres statystyczny raczej 3B); (5) LyMPuS — symbole Tw. 1 nieczytelne po ekstrakcji, sens z tekstu dowodu; suplement nieprzeczytany; (6) Omidvar 2017, Munetomo–Goldberg 1999 — brak PDF (już oznaczone „wymaga PDF-u”, `rej:975`); (7) 96 prac z przeglądu literatury i 252 twierdzenia (`g2/lit/`) — nie powtarzałem ekstrakcji; (8) JAHS: deterministyczność `base.py:32-33` przyjęta z rejestru, bez otwarcia mostu; (9) II-Plus `mlp_config_*.json` (output_range) — nie otwierałem (dane instancji docelowej); (10) Hirose 2026 Tab. 2 (zakres momentum 0,7–0,9) — tabela nie wyekstrahowała się jako tekst; przyjąłem zapis U-1 [SPR autora] |

### 5c. Druga kontrola znalezisk ważnych

- **F1:** kod przeczytany dwukrotnie (pętle `graph.py:127` i `153`); grep `sigma` w całym `p3net/v006` i w `notes/plans/v006`
  (karta, interfejsy, odpowiedzi G3/G4, G2) — brak estymatora. Łańcuch zmian D-G4 (U-4 → U-4 (1) → D-G4b) nie definiuje σ.
- **F2:** pełny wpis G2-D2a z obiema zmianami (`g2:44-69`) — zmiana b-1 zastępuje miary, zostawia wzorzec „ze średniej po
  seedach”; Q1-29 (karta G:198) dotyczy kalibracja ↔ walidacja, nie wzorzec ↔ pomiar.
- **F3:** druga metoda — zamiast argumentu z artykułu: kod źródeł (`nb201_source.py:7-8`) i v005 (`benchmarks.py:131-138`)
  pokazują tę samą metrykę i urządzenie; grep „klasyfikator / fully-connected / architecture-only” w rejestrze i kartach: 0.
- **F5:** sprawdzone, że adapter nie kanonizuje (`nhb2plus.py:128-136`), a decyzja Q2-31 dotyczy tylko momentum; brak
  w artykule zdania o reprezentacji wejścia przy uczeniu.

## 6. Ograniczenia recenzji

- Jedna sesja, jeden recenzent; część PDF-ów czytana przez wyszukiwanie fraz z kontekstem ±200 znaków, nie w całości
  (LyMPuS, noised PX, Walsh, JAHS, II-Plus czytane szerzej).
- Numery stron = strony pliku PDF; nadruk może się różnić (np. Hauschild).
- Znaleziska F1–F2 to [WNIOSEK] o własnościach procedury; skali skutku nie mierzyłem (bez uruchamiania obliczeń).
- Nie sprawdzałem zgodności karta ↔ kod poza miejscami potrzebnymi do oceny źródeł (zakres innych części recenzji).

## 7. Załącznik: komendy

```bash
# ekstrakcja tekstu PDF (scratchpad sesji)
pdftotext -layout "<PDF>" "<scratchpad>/txt/<nazwa>.txt"
python -c "import fitz; ..."   # dla plików z polskimi znakami w ścieżce i uszkodzonych (Baluja, Pushak, Romano, GECCO'20)
# wyszukiwanie frazy z numerem strony PDF
python notes/plans/v006/review/scripts/pdf_find_page.py <plik.txt> "<regex>"
# przykłady użyte w raporcie
python pdf_find_page.py nhb2p.txt ...   ; grep -n "exactly eight\|48 NHB2" nhb2p.txt
grep -n "6219\|trained once" nb201.txt
grep -n "feature map sizes" hwnas.txt
grep -n "benign\|naïvely optimizes" pushak.txt
grep -n "retrained" dush.txt
# kod
sed -n 108,186p implementation/lib/src/p3net/v006/graph.py
sed -n 400,505p implementation/experiments/vendor/nashpobench2plus-env/.venv/Lib/site-packages/nashpobench2api/api.py
grep -rn "sigma" implementation/lib/src/p3net/v006/
# [RACHUNEK] zapytania wycinków, pary, pokrycie siatki II-Plus, liczby porównań kb vs C(kb,2):
python - <<'EOF'
from math import comb
d=[5]*6+[8,6,3,2]; print(1+sum(x-1 for x in d)+sum((d[i]-1)*(d[j]-1) for i in range(10) for j in range(i+1,10)))  # 713
d=[4]*6+[8,6];     print(1+sum(x-1 for x in d)+sum((d[i]-1)*(d[j]-1) for i in range(8) for j in range(i+1,8)))    # 417
distinct=2*8*6*4*3*3+8*6*4*3; print(8*6*4*3*3*3, distinct, 56/distinct, 8/distinct)  # 5184 4032 0.0139 0.0020
print([(kb, comb(kb,2)) for kb in (4,5,6,8)])
EOF
```
