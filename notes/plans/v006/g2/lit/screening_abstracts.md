# Przesiew po streszczeniu (protokół `domain-graph-lit-protocol.md`, etap 2)

Status: roboczy (2026-11-25). Zakres: wszystkie M i S z `../../v006-sources/domain-graph-lit-candidates.md`
(decyzja autora 2026-11-25). Streszczenia: `abstracts/` (OpenAlex, fallback arXiv; skrypt `fetch_abstracts.py`).
Przesiew: Claude; kontrola: autor, losowa próbka 20 % (seed zapisany przy losowaniu), kappa. **Źródło wtórne**
(streszczenia z API); każda decyzja = [MÓJ WNIOSEK].

**Kryteria (G2-D7):** PT (do pełnego tekstu) — streszczenie wskazuje pomiar interakcji albo regułę analityczną dla
pary *naszych* zmiennych (protokół §2) i nie wyklucza się E2 na tym etapie; W — brak pary naszych zmiennych, szara
literatura, E2 pewne. **Flagi:** LLM — tylko transformery/LLM (dopuszczone z flagą, decyzja autora 2026-11-25);
E2? — możliwy pomiar na instancji docelowej, do sprawdzenia w pełnym tekście. **N** — nierozstrzygnięte (brak
właściwego rekordu albo streszczenia) → druga runda.

## M (84): ~~PT 60, W 5, N 19~~ → ~~PT 61, W 5, N 18 (M14 rozstrzygnięty 2026-11-25)~~ → PT 66, W 6, N 12 (druga runda 2026-11-25)

| ID | Praca (skrót) | Decyzja | Klasa | Flagi | Uzasadnienie (ze streszczenia) |
|---|---|---|---|---|---|
| M01 | Goyal 2017, Large minibatch SGD | PT | P3 | | duże minibatche + reguła skalowania LR (ImageNet) |
| M02 | Smith 2017, Don't decay the LR | PT | P3, P8 | | „increasing the learning rate ε and scaling the batch size” |
| M03 | Masters, Luschi 2018 | PT | P3 | | „review common assumptions on learning rate scaling” vs batch |
| M04 | Granziol 2022, LR as function of batch | PT | P3 | | „analytical expressions for the maximal learning rates as a function of batch size” |
| M05 | You 2017, LARS | ~~N~~ → PT | P3 | | ~~inna praca~~ → druga runda 2026-11-25 (arXiv): „linear learning rate scaling with warm-up is not general enough”; LR warstwowy przy dużym batch |
| M06 | Golmant 2018 | ~~N~~ → PT | P3, P9 | | ~~inna praca~~ → druga runda 2026-11-25 (arXiv): batch size a czas do zbieżności i całkowity koszt |
| M07 | McCandlish 2018 | PT | P3 | | empiryczny model krytycznego batch size |
| M08 | Zhang 2019, NQM | PT | P3, P5 | | krytyczny batch size zależy od optymalizatora (Adam, K-FAC vs SGD) |
| M09 | Hoffer 2017 | PT | P3 | | luka uogólnienia przy dużym batch, faza wysokiego LR |
| M10 | Jastrzębski 2018 | ~~N~~ → PT | P3 | | ~~brak streszczenia~~ → druga runda 2026-11-25 (arXiv): (arXiv 1711.04623) „ratio of learning rate to batch size is a key determinant” |
| M11 | Nado 2021 | PT | P3, P5 | | standardowe optymalizatory vs LARS/LAMB w różnych batch size |
| M12 | Li 2024, Surge | PT | P3 | LLM? | optymalny LR vs batch dla optymalizatorów typu Adam |
| M13 | Marek 2026 | N | | | inna praca |
| M14 | Srećković 2025 | ~~N~~ → PT | P3, P5 | LLM | ~~dopasowanie niepewne~~ → właściwy rekord znaleziony pod S010 (2026-11-25): *Is your batch size the problem? Revisiting the Adam–SGD gap in language modeling* |
| M15 | Joint scaling laws, batch size schedules | PT | P3, P8 | LLM | „joint effect of learning rate and batch size” |
| M16 | Best optimizer depends on batch size | PT | P3, P5 | LLM | „best optimizer … depends on batch size”; reguły skalowania |
| M17 | He, Liu, Tao 2019 | PT | P3 | | „ratio of batch size to learning rate not too large” |
| M18 | Wilson, Martinez 2003 | N | | | rekord właściwy, brak streszczenia |
| M19 | Balles 2017 | PT | P3 | | sprzężenie adaptacyjnego batch size z LR |
| M20 | Seesaw | ~~N~~ → PT | P3, P8 | LLM | ~~inna praca~~ → druga runda 2026-11-25 (arXiv): „doubling the batch size can be equivalent to halving the learning rate” (SGD); 1/√2 dla Adama |
| M21 | Fast catch-up, late switching | W | | | tylko harmonogram batch size; brak pary naszych zmiennych |
| M22 | Bergsma 2025, Power lines | PT | P3, P4 | LLM | „optimal λ scales linearly with B”; skala τ = B/(ηλD) |
| M23 | Loshchilov, Hutter, AdamW | PT | P4, P5 | | odsprzężenie WD od LR; różnica SGD vs Adam |
| M24 | Kosson, Rotational equilibrium | PT | P4, P5 | | WD równoważy efektywny LR (Adam, Lion, SGD+momentum) |
| M25 | Li, Lyu, Arora 2020 | PT | P4, P8 | | normalizacja + WD + LR (intrinsic LR) |
| M26 | Andriushchenko 2023 | PT | P4 | | WD zmienia dynamikę optymalizacji (wizja, LLM) |
| M27 | Kosson 2026, WD vs μP | PT | P4, P7 | LLM? | transfer LR między szerokościami zależy od WD |
| M28 | Zhang 2018, Three mechanisms of WD | PT | P4, P5 | | WD dla SGD, Adam, K-FAC i różnych architektur |
| M29 | Brigato 2026, Twin | PT | P4 | | wspólne strojenie LR i WD |
| M30 | Van Laarhoven 2017 | PT | P4 | | „regularization has an influence on … the effective learning rate” |
| M31 | Defazio 2025 | PT | P4, P8 | LLM | „unintended interaction between weight decay, normalization layers, and the learning rate schedule” |
| M32 | Wortsman 2024 | PT | P4 | LLM | niestabilności, wrażliwość na LR (do sprawdzenia: WD) |
| M33 | Lobacheva 2021 | PT | P4 | | BN + WD → okresowe zachowanie; LR i WD |
| M34 | Bergsma 2025, Straight to zero | PT | P4, P8 | LLM | harmonogram LR × szczytowy LR × WD (AdamW jako EMA) |
| M35 | Wang, Aitchison 2025 | PT | P4 | LLM? | skalowanie WD w AdamW (skala EMA), zależność od LR |
| M36 | Min 2026 | N | | | inna praca |
| M37 | Li, Arora 2019 | PT | P4, P8 | | BN + WD + momentum ↔ wykładniczy harmonogram LR |
| M38 | Golatkar 2019 | PT | P6 | | WD i augmentacja wpływają na wczesną dynamikę |
| M39 | Hernández-García, König 2018 | PT | P6 | | augmentacja vs WD i dropout („interplay … not well understood”) |
| M40 | Hernández-García 2020 (rozprawa) | N | | | zwrócono artykuł z 2018 (= M39) |
| M41 | Mitliagkas 2016 | W | | | momentum × asynchroniczność; asynchroniczność nie jest naszą zmienną |
| M42 | Omnivore 2016 | W | | | jw. (system wielourządzeniowy) |
| M43 | Everett 2024 | PT | P5, P7 | LLM | optymalizator × parametryzacja × szerokość × LR |
| M44 | Schmidt 2021, Crowded valley | PT | P5, P8 | | 15 optymalizatorów, harmonogramy, budżety strojenia |
| M45 | Agarwal 2020 | PT | P5, P8 | | „adaptive gradient methods interact with the learning rate schedule” |
| M46 | Zhao 2025 | PT | P5 | LLM | optymalizatory × HP (stabilność względem LR) |
| M47 | Bell 2022, ML multiverse | PT | P3, P5 | | analiza multiwersum (do sprawdzenia: LR × batch × optymalizator) |
| M48 | Smith 2018, Disciplined approach | PT | P3, P4, P5 | | LR, batch, momentum, WD razem |
| M49 | Wang 2026, momentum, duży batch | N | | | inna praca |
| M50 | Yang 2021, μP | PT | P7 | | optymalne HP stabilne względem szerokości w μP (Transformer, ResNet) |
| M51 | Bordelon 2024 | PT | P7 | | transfer HP względem szerokości i głębokości (ResNet) |
| M52 | Fan 2025 | PT | P4, P7 | LLM? | reguła skalowania WD zachowująca transfer LR między szerokościami |
| M53 | Mlodozeniec 2026 | PT | P3, P7 | LLM | transfer HP: szerokość, głębokość, batch, czas treningu |
| M54 | Ghosh 2026 | PT | P7 | LLM? | ramy szybkiego transferu HP między skalami |
| M55 | Fast HP transfer, width and horizon | N | | | dopasowanie niepewne |
| M56 | Zhang 2025, critical batch size | PT | P3 | LLM | przeszukania batch size, momentum, LR |
| M57 | Vlassis 2025, reprodukcja μP | N | | | inna praca |
| M58 | Dey 2026, CompleteP | W | | | transfer LR względem głębokości; głębokość nie jest naszą zmienną |
| M59 | Bergsma 2026, Scaling with collapse | N | | | inna praca |
| M60 | Chrabaszcz 2017 | PT | P7 | | (fragment Scholara: wydajność jako funkcja LR i szerokości) |
| M61 | Haas 2025 | PT | P7 | | optymalny LR przy standardowym skalowaniu szerokości |
| M62 | Wu 2019 | PT | P8 | | 13 polityk LR; init_lr × lr_schedule (jak w FCNet) |
| M63 | Zela 2018 | PT | P2 | | „architectural choices and other hyperparameter settings interact” |
| M64 | Zimmer 2021, Auto-PyTorch | PT | P2 | | wspólna optymalizacja architektury i HP treningu |
| M65 | Wever 2026, HyperSHAP | PT | metoda | E2? | interakcje Shapleya dla HPO (sprawdzić benchmarki) |
| M66 | Greff 2016, LSTM odyssey | PT | P2 | | analiza HP (fANOVA); możliwy stan „niezależna” |
| M67 | Dogo 2022 | PT | P2, P5, P7 | | optymalizatory × szerokość/głębokość CNN |
| M68 | Hutter 2014, fANOVA | PT | metoda | | interakcje HP; sprawdzić, czy są pomiary na sieciach |
| M69 | Garouani 2025, MetaSHAP | W | | | pipeline'y klasycznego ML; brak sieci |
| M70 | Hudson 2026 | PT | metoda | | krajobraz HP CNN z szerokim jądrem |
| M71 | Tindall 2026 | N | | | inna praca |
| M72 | Eldem | N | | | brak trafień |
| M73 | Huang, Li 2025 | PT | metoda | | krajobrazy HP (podobieństwa między scenariuszami) |
| M74 | Chen 2023, SHCHO | PT | P1? | | dekompozycja CNN na nakładające się podsieci (interakcja zmiennych) |
| M75 | Hou 2025 | N | | | inna praca |
| M76 | Mills 2024, AutoBuild | PT | P1 | E2? | ważność operacji i modułów architektury |
| M77 | Liu 2025 | N | | | inna praca |
| M78 | Garcia-Garcia 2026 | PT | P1 | E2? | przestrzeń topologii NATS-Bench (= NB201); E2, jeśli cifar10 |
| M79 | Dou 2023, EA-HAS-Bench | PT | P9 | | energia × architektura × HP |
| M80 | Wang 2026, green DL | ~~N~~ → PT | P9 | | ~~do odczytu~~ → trafienie nr 1 (2026-11-25): wpływ HP (epoki, LR) na energię; para — do sprawdzenia |
| M81 | Frey 2022 | PT | P9 | | energia, szacowanie czasu treningu (para — do sprawdzenia) |
| M82 | Tripp 2026, BUTTER-E | PT | P9 | | energia vs rozmiar, kształt, głębokość MLP |
| M83 | Umeda, Iiduka 2025 | PT | P3 | | schedulery batch size × LR (teoria SGD) |
| M84 | Brigato 2024 | ~~N~~ → W | | | ~~inna praca~~ → druga runda 2026-11-25 (arXiv): arXiv 2403.05532 = wcześniejsza wersja Twin → duplikat M29 |

## S (182): ~~PT 31, W 84, N 67~~ → PT 35, W 85, N 62 (druga runda 2026-11-25, §S-R2)

Zapytania S często bez tytułu („Autor + słowa kluczowe”) → dużo N. Decyzje [MÓJ WNIOSEK], źródło wtórne.

**PT (31)**

| ID | Praca (skrót) | Klasa | Flagi | Uzasadnienie |
|---|---|---|---|---|
| S002 | Time Transfer (optymalny LR i batch) | P3 | LLM | LR η i batch B, transfer |
| S003 | OpenEuroLLM scaling laws | P3 | LLM | wspólnie optymalne LR i batch size |
| S005 | AdaScale SGD | P3 | | „learning rates must adapt to new batch sizes” |
| S011 | AdaBatch | P3 | | „careful choice of both learning rate and batch size” |
| S013 | Batch size-invariance for policy optimization | P3 | RL | batch kompensowany innymi HP (LR) |
| S014 | Automated LR scheduler for large-batch training | P3, P8 | | harmonogram LR dla dużego batch |
| S018 | Automatic setting of LR and mini-batch size (momentum, Adam) | P3, P5 | | wspólny dobór LR i batch |
| S022 | Batch size vs liczba kroków, LR Armijo | P3 | | teoria + numeryka |
| S025 | SmolTulu | P3 | LLM | stosunek LR do batch size |
| S042 | Cykliczny LR w NMT | P4, P8 | | interakcje LR (fragment Scholara: z WD) |
| S045 | Weight-norm criticality | P4 | | normalizacja × WD przy stałym LR |
| S049 | LR decay + WD (Richemond, Guo) | P4, P8 | | „complex interplay” LR decay i L2 |
| S050 | Xu 2023 (EHR, przeuczenie) | P5 | | wpływ LR i momentum (do sprawdzenia: para) |
| S059 | LR i momentum w MLP (Syaharuddin) | P5 | | LR × momentum (× liczba neuronów) |
| S067 | Cai 2019, dropout w CNN | P6 | | dropout × inne regularyzacje (fragment Scholara) |
| S069 | ResNet strikes back | P6 | | ablacje procedury treningu |
| S070 | Augment your batch | P3, P6 | | augmentacja batcha × duży batch |
| S073 | Augmentacja a optymalizacja (regresja liniowa) | P6 | model liniowy | „interact with optimization hyperparameters such as learning rate” |
| S083 | Revisiting ResNets | P2, P7 | | metody treningu × strategie skalowania |
| S088 | SμP | P7 | LLM? | stabilne HP względem szerokości i rzadkości |
| S092 | Width scaling of neural optimizers | P7 | | stabilność optymalizatorów wraz z szerokością |
| S093 | Deep linear network: width, depth, HP transfer | P7 | | teoria transferu HP |
| S094 | Power Scheduler | P3, P8 | LLM | „complicated correlation between learning rate, batch size…”; możliwy stan „niezależna” |
| S095 | ABEL (How to decay your LR) | P4, P8 | | harmonogram LR a norma wag (WD) |
| S101 | Selecting and composing LR policies | P8 | | polityki LR (init_lr × schedule) |
| S103 | LR w DNN do rozpoznawania mowy | P8 | | schematy harmonogramu LR |
| S107 | Effective LR in weight-normalized training | P4, P8 | LLM | efektywny LR vs WD |
| S108 | Same loss, same noise, opposite schedules | P5, P8 | LLM? | normalizacja optymalizatora × cooldown LR |
| S130 | Joint HP and architecture search, CF | P2 | | architektura i HP przeszukiwane razem |
| S149 | Wpływ HP na TCN | P2 | | HP architektury i treningu |
| S178 | Width-dependent HP i ℓ2 (ReLU) | P4, P7 | | szerokość × WD |

**W (84), według powodu**

- *Przegląd / rozdział:* S060, S063, S064, S065, S075, S079, S112, S113, S121, S122, S123, S124, S139, S144, S172.
- *Metoda bez pomiaru pary:* S026, S030, S031, S037, S038, S041, S046, S047, S048, S053, S109, S134, S136, S138,
  S140, S145, S148, S150, S174.
- *Para spoza naszych zmiennych:* S004 (LR × krzywizna), S006 i S032 i S034 (warmup), S017 i S024 i S102
  (harmonogram batch size), S052, S080 (dropout × BN), S084 (głębokość), S090, S096, S100, S104, S105, S106 (harmonogram
  danych), S110, S111, S179 (β w DPO).
- *Inna dziedzina / brak pary:* S007, S027, S062 (prywatność różnicowa), S039, S040, S068, S077, S078, S082, S089,
  S091, S114, S115, S117, S120, S129, S132, S133, S142, S151, S156, S170, S173, S175, S176, S177, S180, S181, S182.
- *Bez pomiaru (perspektywa):* S147.
- *Duplikat:* S135 (= M76).

**N (67):** S001, S008, S009, S010 (pod tym id rekord M14), S012, S015, S016, S019, S020, S021, S023, S028, S029,
S033, S035, S036, S043, S044, S051, S054, S055, S056, S057, S058, S061, S066, S071, S072, S074, S076, S081, S085,
S086, S087, S097, S098, S099, S116, S118, S119, S125, S126, S127, S128, S131, S137, S141, S143, S146, S152, S153,
S154, S155, S157, S158, S159, S160, S161, S162, S163, S164, S165, S166, S167, S168, S169, S171.

**S-R2. Druga runda (arXiv, 2026-11-25; skrypt `fetch_abstracts_r2.py`, wyniki `abstracts/raw_r2/`)** — zmienia N na:

| ID | Praca | Decyzja | Klasa | Flagi | Uzasadnienie |
|---|---|---|---|---|---|
| S015 | Adaptive batch size and LR scheduler (SFO) | PT | P3 | | batch i LR dopasowywane razem |
| S021 | Accelerating SGDM via LR and batch size schedules | PT | P3, P5 | | harmonogramy LR i batch przy momentum (teoria) |
| S023 | Optimal growth schedules for batch size and LR | PT | P3 | | wspólny wzrost batch i LR |
| S055 | Cooldown stage in WSD | PT | P4, P8 | LLM | kształt cooldown × WD (fragment Scholara) |
| S097 | Multi-power law across LR schedules | W | | LLM | prawo krzywej straty; brak pary |

Bez trafienia w arXiv: M57, S016, S119, S125, S126, S127, S128, S131, S165 → autor (Scholar).

**N po drugiej rundzie (74) → autor w Scholarze** (tytuł + streszczenie albo „nie znaleziono”): M13, M18, M36, M40,
M49, M55, M57, M59, M71, M72, M75, M77; S001, S008, S009, S010, S012, S016, S019, S020, S028, S029, S033, S035,
S036, S043, S044, S051, S054, S056, S057, S058, S061, S066, S071, S072, S074, S076, S081, S085, S086, S087, S098,
S099, S116, S118, S119, S125, S126, S127, S128, S131, S137, S141, S143, S146, S152, S153, S154, S155, S157, S158,
S159, S160, S161, S162, S163, S164, S165, S166, S167, S168, S169, S171.

**Trafienia spoza listy kandydatów** (do snowballingu, decyzja później): *Interactive effect of learning rate and batch
size to implement transfer learning for brain tumor…* (pod S020); *The marginal value of momentum for small learning
rate SGD* (pod S057); *On the nonlinearity of learning rate scaling for LLM training* (pod S087); *Increasing batch
size improves convergence of SGD with momentum* (pod S015).

## Razem (M + S): ~~PT 92, W 89, N 85~~ → ~~PT 101, W 91, N 74 (po drugiej rundzie 2026-11-25)~~ → ~~PT 116, W 111, N 39 (po trzeciej rundzie 2026-11-25, §R3)~~ → ~~PT 124, W 142, N 0 (po wyszukiwaniu autora 2026-11-25, §R4)~~ → **PT 125, W 141** (po kontroli 2026-11-25, §Kontrola)

N: druga runda po dokładnym tytule (Claude, gdzie tytuł znany), reszta — autor w Scholarze (decyzja autora 2026-11-25).

## R3. Trzecia runda (OpenAlex z kluczem autora: tytuł albo nazwisko + rok + słowa kluczowe; 2026-11-25)

Skrypt `fetch_abstracts_r3.py`, wyniki `abstracts/raw_r3/`. Każde trafienie sprawdzone ręcznie (przy popularnych
nazwiskach filtr zwracał cudze prace). Decyzje [MÓJ WNIOSEK], źródło wtórne. Rozstrzygnięte: 35 z 74.

| ID | Trafienie | Decyzja | Klasa | Flagi | Uzasadnienie |
|---|---|---|---|---|---|
| M18 | Wilson, Martinez 2003 (rekord bez streszczenia) | PT | P3 | | fragment Scholara (Q3): „combinations of learning rate and batch size” |
| M36 | S. Min 2026, *Scaling repeated-data pretraining: batch size, regularization, and GPU-time tradeoffs* | PT | P3, P4 | LLM | batch size × regularyzacja |
| M40 | Hernández-García 2020, *Data augmentation and image understanding* (rozprawa) | PT | P6 | | rozwinięcie M39 |
| M49 | Wang 2026, *Momentum in large-batch training: Polyak enlarges the critical batch size…* | PT | P3, P5 | | momentum × krytyczny batch (teoria) |
| M75 | Hou 2025, *Evolutionary transfer NAS across spaces via representation learning* | PT | P1 | E2? | (fragment Scholara) zależności operacyjne i topologiczne |
| S001 | Shuai 2024, *Scaling law for language models training considering batch size* | PT | P3 | LLM | batch size jako krytyczny HP |
| S009 | Kamo, Iiduka 2025, *Increasing batch size improves convergence of SGDM* | PT | P3, P5 | | LR i waga momentum vs batch (teoria) |
| S020 | Usmani 2023, *Interactive effect of learning rate and batch size…* | PT | P3 | zastosowanie | wprost interakcja LR × batch |
| S028 | Amin 2026, *When does scale-invariant optimization become unstable?…* | PT | P4, P8 | | „learning-rate schedules and weight decay interact through the parameter norm” |
| S043 | Saether 2026, *Does weight decay enhance training stability?* | PT | P4 | | WD a edge of stability (LR) |
| S044 | Xin 2026, *Tune the baseline first…* (Muon, skalowany WD) | PT | P4, P5 | LLM | wspólne strojenie LR i WD |
| S076 | Huang 2026, *When data augmentation hurts small CNN generalization* | PT | P6, P7 | | augmentacja × pojemność modelu |
| S081 | Haas 2025, *How width scaling affects neural networks…* (rozprawa) | PT | P7 | | optymalne HP vs szerokość |
| S086 | Ishikawa 2024, *On the parameterization of second-order optimization… infinite width* | PT | P5, P7 | | optymalizator 2. rzędu × szerokość |
| S152 | Rakesh 2026, *Analysis of hyperparameter optimization effects on lightweight deep models…* | PT | P2 | | słaby; wrażliwość na HP |
| S029 | PathProx 2022 | W | | | metoda optymalizacji z WD; brak pary |
| S035 | Zaidi 2023, *When does re-initialization work?* | W | | | brak pary naszych zmiennych |
| S051 | Ula 2022, MLP, zapalenie płuc | W | | | zastosowanie |
| S056 | Sultankulov 2026, YOLOv9 | W | | | zastosowanie |
| S058 | Johnson 2023, ps-CALR | W | | | metoda harmonogramu |
| S066 | Li, Liu 2025, przegląd optymalizatorów | W | | | przegląd |
| S072 | Salehin 2023, przegląd dropoutu | W | | | przegląd |
| S074 | Samavati 2026, teledetekcja | W | | | zastosowanie |
| S098 | Luo 2026, LR decay w LLM z curriculum | W | | | harmonogram danych nie jest naszą zmienną (~ S106) |
| S099 | SmolTulu | W | | | duplikat S025 |
| S116 | Zhang 2026, BO dla zagnieżdżonych HP | W | | | metoda HPO |
| S118 | Krebs, Paperno 2016 | W | | | modele semantyki dystrybucyjnej, nie sieci |
| S137 | Li 2020, *Neural graph embedding for NAS* | W | | | metoda NAS |
| S143 | Geißler 2025, SM2 | W | | | metoda HPO |
| S146 | Parsa 2020, BO wielokryterialna | W | | | metoda HPO |
| S161 | Wang 2026, *Importance-aware scheduling for HPO* | W | | | metoda HPO |
| S163 | Dapaah 2025 | W | | | inna dziedzina |
| S164 | Töpperwien 2026, offline GCRL | W | | | RL, brak pary |
| S168 | Goldbraikh 2022 | W | | | zastosowanie |
| S171 | Magdefrau 2021 | W | | | zastosowanie |

**N po trzeciej rundzie (39) → autor w Scholarze, wszystkie 39 (decyzja autora 2026-11-25):**
- rekord bez streszczenia (13): S016, S019, S054, S061, S119, S125, S126, S127, S128, S131, S159, S165, S167;
- znany tytuł, brak rekordu (4): M55, M57, S158, S166;
- niezidentyfikowane, tylko autor i rok (22): M13, M59, M71, M72, M77, S008, S010, S012, S033, S036, S057, S071,
  S085, S087, S141, S153, S154, S155, S157, S160, S162, S169.

## R4. Wyszukiwanie autora (strony wydawców / repozytoria, wklejone 2026-11-25)

Streszczenia dostarczone przez autora (źródło wtórne); decyzje [MÓJ WNIOSEK]. Pozycje znane tylko z autora i roku
usunięte decyzją autora 2026-11-25 („niemożliwe do sprawdzenia”) — W z powodem „nie zidentyfikowano pracy”.

| ID | Praca | Decyzja | Klasa | Flagi | Uzasadnienie |
|---|---|---|---|---|---|
| M55 | *On fast hyperparameter transfer across width and training horizon* | PT | P7 | | strojenie LR przy rosnącej szerokości i horyzoncie (teoria, μP) |
| M57 | Vlassis i in., *A thorough reproduction and evaluation of μP* | PT | P7 | LLM? | μP „make[s] the optimal value of various hyperparameters independent of width” vs SP |
| M59 | Bergsma i in., *Scaling with collapse* (tytuł pełny niepewny) | PT | P3, P4, P7 | LLM | „width, depth, learning rate, batch size, and weight decay are scaled jointly” |
| M72 | Eldem, *Hafif evrişimli sinir ağlarında hiperparametre etkileşimlerinin ampirik analizi* | PT | P5, P8 | | 240 runów, 3-czynnikowa ANOVA: inicjalizacja × optymalizator × harmonogram LR; interakcje dominują (p < 0,001) |
| S016 | Lee, He, Avestimehr, Hessian-aware LR | PT | P3 | | LR dostosowywany przy batch 16 384 (ResNet20) |
| S054 | Roburin i in., *Spherical perspective on learning with normalization layers* | PT | P4, P5 | | efektywny LR Adama przy normalizacji; SGD ≡ wariant Adama |
| S153 | Suh, Song, Park 2020, *Systematic investigation of hyperparameters on performance of DNNs…* | PT | P2, P6, P7 | | „main effects, and interaction effects” 6 HP MLP; autorstwo „Hwangbo” niepotwierdzone |
| S158 | Mercer 2023, *Hyperparameter Landscape Geometry* | PT | P3, P4, P5 | czasopismo wątpliwe | LR, batch, momentum, regularyzacja „jointly shape” krajobraz |
| S019 | dos Santos i in., batch size w ResNet-50 | W | | | tylko batch size; brak pary |
| S061 | Ding i in., Adacom | W | | | metoda optymalizatora |
| S119 | Grushetskaya i in., HPExplorer | W | | | metoda XAI |
| S125 | Tran i in., EB-HPO | W | | | metoda HPO |
| S126 | Yan i in., AutoEJS | W | | | metoda; „sprzężenie” twierdzone, nie mierzone |
| S127 | Shin i in., BCI joint search | W | | | metoda; „intertwined” twierdzone, nie mierzone |
| S128 | Wu i in., AutoCTS++ | W | | | metoda |
| S131 | Cai i in., ST-NAS | W | | | metoda |
| S159 | Gholami Shiri i in., fANOVA (teledetekcja) | W | | | interakcje architektura × strategia uczenia; nie nasze zmienne |
| S165 | Zou, Fan, PPO | W | | RL | HP PPO spoza naszych zmiennych |
| S166 | DiPietro, rozprawa | W | | | brak pary |
| S167 | Hutter, Lücke, Schmidt-Thieme 2015 | W | | | przegląd |

**Usunięte jako niezidentyfikowane (19, W):** M13, M71, M77, S008, S010, S012, S033, S036, S057, S071, S085, S087,
S141, S154, S155, S157, S160, S162, S169.

**Bilans 266:** PT 124, W 142 (w tym 19 niezidentyfikowanych), N 0. Następny krok: kontrola próbki 20 % (protokół, decyzja
autora 2026-11-25).

## Kontrola (próbka 20 %, 2026-11-25)

- **Procedura:** `control_sample.py`, seed 20261125; pula = decyzje ze streszczeniem zapisanym na dysku (PT 114, W 107;
  bez 19 niezidentyfikowanych, bez R4 i rekordów bez streszczenia); próbka 53 (PT 27, W 26), kolejność losowa.
  Autor oceniał niezależnie (`control_sample.md`, streszczenia przetłumaczone na polski przez Claude'a — częściowa
  niezależność, do Limitations); klucz `control_key.csv`, oceny autora `control_author.txt`.
- **Zgodność przed dyskusją:** 45/53 (84,9 %), kappa Cohena 0,699, 95 % CI 0,497–0,883 (bootstrap 10 000, seed
  20261125) [MÓJ RACHUNEK]. Kierunek: Claude łagodniejszy (PT 27 vs 21; 7 rozbieżności PT/W, 1 W/PT).
- **Rozbieżności i rozstrzygnięcia autora (AskUserQuestion, 2026-11-25):** nr 3 S056 (Claude W, autor PT) → **PT**
  (zmiana decyzji); nr 7 S130, nr 17 M60, nr 30 S067, nr 33 M74, nr 40 S018, nr 49 M40, nr 50 M44 (Claude PT, autor W)
  → **PT** (wszystkie; przy nr 7, 33, 40, 49 wbrew rekomendacji Claude'a „W”). Kappa liczona przed dyskusją
  (rozstrzygnięcia jej nie zmieniają).
- **Skutek:** S056 W → PT. Stan końcowy przesiewu po streszczeniach: **PT 125, W 141** (266).

## Pełne teksty (2026-11-25)

- **Pobrane automatycznie (105/125):** `fetch_pdfs.py` (OpenAlex z kluczem autora, arXiv), log `fetch_pdfs_log.csv`
  (100 z arXiv, 5 z innych źródeł otwartych). Folder `notes/articles/HPO/hyperparameter interactions/v006-fulltext/`,
  nazwy `<ID> <tytuł>.pdf`. Weryfikacja: zgodność tytułu z tekstem 2 pierwszych stron — 105/105 (S070 wersja arXiv
  o innym tytule; M72 sprawdzony ręcznie).
- **Dostarczone przez autora (10):** M55, M59, M67, M78, M79, M81, S013, S018, S020, S042 — z `notes/articles/todo/`,
  skopiowane do `v006-fulltext/` z prefiksem ID; zgodność tytułu 0,71–1,00.
- **Wykluczone — brak dostępu do pełnego tekstu (10):** M18, M57, M75, S016, S059, S081, S103, S149, S153, S158
  (decyzja autora 2026-11-25: „nie mam dostępu i mieć nie będę, można je pominąć”; protokół §4 „wymaga PDF-u”).
- **Do przesiewu pełnego tekstu: 115.** Kolejność: klasy P1, P2, P6, P9, potem pozostałe.

## Przesiew pełnego tekstu (2026-11-25/26)

- **Wykonanie:** 10 agentów (decyzja autora „uruchom” 2026-11-25; wznowienia po limitach użycia), instrukcja
  `fulltext/agent_prompt.md`, wyniki `fulltext/batch_0..9.json`, zestawienie `fulltext/fulltext_summary.md`.
- **Weryfikacja cytatów:** `fulltext/verify_quotes.py` — 267/276 dosłownie na wskazanej stronie, 9 różnic wyłącznie
  typograficznych (symbole, ligatury, apostrofy; zgodne po normalizacji), 1 parafraza (M45 s. 8) zastąpiona dosłownym
  cytatem przez Claude'a (nota w `batch_2.json`).
- **Podmienione PDF-y z `todo` (4):** M55 (= M53), M78 (= *Fitness Landscape Footprint*), M81 (= EC-NAS), S018 (= S015)
  → **brak dostępu do pełnego tekstu** (decyzje autora 2026-11-26). Razem brak dostępu: 14.
- **Bilans:** przesiane 111; **włączone 96**; **wykluczone 15**: M29 (method_only), M63 (no_pair), M64 (claim_without_evidence), M68 (other), M70 (no_pair), M73 (no_pair), M74 (claim_without_evidence), M76 (method_only), M79 (claim_without_evidence), M80 (no_pair), S043 (claim_without_evidence), S045 (other), S056 (claim_without_evidence), S130 (other), S152 (claim_without_evidence).
- **Twierdzenia:** 252 poza instancjami docelowymi (105 reguł analitycznych, 70 tylko transformery/LLM, f2: 11); 1
  odrzucone przez E2 (M65 na JAHS-Bench-201). Luki: P1 (operacje komórki), aktywacja.
- **Ograniczenia (do Limitations):** lektura w całości ok. 30 % prac; w pozostałych tekst główny w całości, dodatki
  przeszukane słowami kluczowymi (`pages_read`); stan pary = interpretacja agenta, do kontroli próbki.
- **Następny krok:** kontrola próbki 20 % przez Claude'a (decyzje + interpretacje), potem snowballing (luki P1,
  aktywacja, f2).

## Kontrola pełnego tekstu (Claude, 2026-11-26)

- **Próbka:** 22/111 (20 %), seed 20261126, `fulltext/control_ft_sample.json`; celowo: M29, S056, S130, M62, M66;
  losowo 17. Sprawdzenie: kontekst każdego cytatu (±350 znaków na stronie) i przeszukanie pełnego tekstu wykluczonych.
- **Decyzje:** 22/22 zgodne (17 włączonych, 6 wykluczonych; M29 graniczny — siatki LR × WD bez twierdzenia w tekście;
  rachunek agenta dla S056 z tab. II NIESPRAWDZONY, wykluczenie niezależne od niego).
- **Interpretacja stanu pary:** 39/43 twierdzeń poprawnych (91 %). Problemy: M15 (3 twierdzenia „niezależna” dotyczą
  harmonogramu batch size, nie stałego batch); M66 (szum gaussowski wejścia zakodowany jako augmentacja).
- **Wniosek [MÓJ WNIOSEK]:** przy mapowaniu do tabeli par twierdzenia o harmonogramach i zmiennych zastępczych dostają
  flagę „przełożenie niebezpośrednie” (reguła do zaproponowania w ramach R-1–R-5, G2-D8) i nie są kodowane wprost.

## Snowballing (2026-11-26)

- **Wykonanie:** `snowball.py` (OpenAlex z kluczem autora), log `snowball.log`, dane `snowball/raw/`, kandydaci
  `snowball/candidates.csv`. Nasiona: 96 włączonych; 85 zidentyfikowanych w OpenAlex (bez: S070, S021, S050, M46, S023,
  S055, M20, M59, S178, M72, S015). Wstecz 3491 pozycji (całe bibliografie), w przód 2826 (≤ 50 cytujących na pracę,
  wg liczby cytowań).
- **Odstępstwo od protokołu §3 (do raportu):** zamiast przesiewu wszystkich pozycji — filtr słów kluczowych pod luki
  P1 (operacje komórki), aktywacja, f2; po filtrze 14 nowych tytułów. Brak danych dla 11 nasion.
- **Przesiew po tytule [MÓJ WNIOSEK]:** P1 — 0 kandydatów; aktywacja — 0; f2 — 5 do PT: *Energy Efficiency of Training
  Neural Network Architectures: An Empirical Study* (2023, W4391904442); *EC-NAS* (2024, W4392909858; NAS-Bench-101, nie
  instancja docelowa); *Estimating Deep Learning energy consumption based on model architecture and training
  environment* (2026, W4384261717); *Modeling Energy Consumption in Deep Learning Architectures Using Power Laws* (2025,
  W4415195800); *Energy Variation in Training Modern Computer Vision Architectures* (2026, W7220727147). Pozostałe 9 — W
  (zastosowania, sprzęt, aktywacja × głębokość).
- **Wniosek:** luki P1 i aktywacji pozostają → „brak źródła” w tabeli par (G2-D5).

### Snowballing — przesiew pełnego tekstu 5 kandydatów f2 (Claude, 2026-11-26)

PDF-y: `v006-fulltext/SB1..SB5 *.pdf` (SB2 = kopia pliku omyłkowo dostarczonego jako M81); metadane
`snowball/sb_candidates.json`. Przeszukanie pełnego tekstu (zmienne × energia/czas) + lektura abstraktu i wstępu.

| ID | Praca | Decyzja | Powód |
|---|---|---|---|
| SB1 | Xu i in. 2023, *Energy Efficiency of Training NN Architectures* | W | energia vs architektura i lokalizacja; brak pary naszych zmiennych |
| SB2 | Bakhtiarifard i in. 2024, *EC-NAS* | W | benchmark (NAS-Bench-101); energia per architektura, bez analizy par |
| SB3 | del Rey i in. 2025, *Estimating DL energy consumption…* | W | GLM z interakcjami batch × rozmiar wejścia × zbiór (p. 19); rozmiar wejścia i zbiór nie są naszymi zmiennymi; batch tylko jako efekt główny |
| SB4 | Zoubeirou a Mayaki, Charpenay 2025, *…Power Laws* | W | energia jako suma po elementarnych operacjach GPU (p. 4) — nie nasze zmienne |
| SB5 | Cortes i in. 2026, *Energy Variation…* | W | porównanie architektur przy stałym batch (p. 5) |

**Wynik:** 0 włączonych; luka f2 bez zmian (11 twierdzeń z przesiewu głównego). Decyzje [MÓJ WNIOSEK].

## Mapowanie na kolumnę literatury tabeli par (2026-11-26)

- **Reguły:** G2-D8 (R-1–R-5) + G2-D14 (większość prac, flaga sprzeczności, remis → brak źródła; R-6; R-3 analityczna;
  LLM z flagą + stan bez LLM). Skrypt `map_pairs.py`; wyniki `pairs_literature.csv` (98 wierszy: przestrzeń × para klas
  zmiennych × cel) i `pairs_literature.md` (wiersze z innym stanem niż „brak źródła”).
- **R-6:** 51 twierdzeń oznaczonych automatycznie (`r6_candidates.txt`), przegląd ręczny Claude'a: 13 to twierdzenia
  bezpośrednie (SP, stały batch) → przywrócone (`r6_overrides.json`); 38 pozostaje „tylko kontekst” (μP, harmonogramy
  batch size, szum wejścia).
- **Wynik:** 28 par-celów „zależna (nieliniowo)”, 1 „zależna”, 1 „niezależna” (II-Plus BS × WD dla f2, jedno źródło,
  tylko LLM; bez LLM → brak źródła), 68 „brak źródła” (m.in. wszystkie pary z operacjami komórki, z aktywacją,
  z dropoutem). Flagi sprzeczności: BS × LR (~~1 z 39~~ 1 z 38 (zmiana 2026-11-26: remis w obrębie pracy → praca się wstrzymuje, Q2-18 (b))), LR × W (2 z 10), LR × SCHED (1 z 8), BS × WD (1 z 9),
  BS × MOM (1 z 6), AUG × WD (1 z 3).
- **Uwaga:** poziom klas zmiennych (np. W = n_units_1 i n_units_2 w FCNet); rozwinięcie na wiersze zmiennych genotypu —
  przy skrypcie listy par (`domain-graph-pairs.md` §4, G3/G4). Stan = odczyt agentów + reguły; kodowanie autorów
  i kappa — krok 5 (między G6a i G6b).
