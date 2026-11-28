# Kandydaci z przesiewu Google Scholar (protokół `domain-graph-lit-protocol.md` §3, Q1–Q12)

Status: lista robocza po przesiewie po tytule i fragmencie (2026-11-25). Wyszukiwanie: autor (Scholar, zrzuty ekranu
z 2026-11-25); przesiew: Claude (G1-12, G2-D6). **Wszystko poniżej to „źródło wtórne”** (tytuł i fragment z Scholara):
żadna praca nie jest jeszcze włączona; włączenie dopiero po pełnym tekście (PDF w `notes/articles`, wpis w `refs.bib`)
i kryteriach G2-D7. Oceny M/S i przypisanie klas par = [MÓJ WNIOSEK]. DBLP: osobno (G2-D6), jeszcze niewykonane.

**Oznaczenia:** **M** — mocny kandydat (po tytule/fragmencie wygląda na pomiar albo regułę dla pary naszych zmiennych);
**S** — słaby (inna dziedzina, RL, LLM, inny model albo tylko przegląd). Klasy par P1–P9: protokół §2.
**E2?** — możliwy pomiar na instancji docelowej (G1-T6), do sprawdzenia w PDF-ie. **„niezależna”?** — fragment sugeruje
stan „niezależna” (G2-D8), do sprawdzenia. Q — zapytania, w których praca się pojawiła.

## 1. Wykluczone przed pełnym tekstem

| Praca | Powód | Q |
|---|---|---|
| Klein, Hutter 2019, *Tabular benchmarks for joint architecture and HPO* (FCNet) | E2 — instancje docelowe FCNet (G2-D7, 2026-11-25) | Q2, Q7 |
| Hirose i in. 2021, NAS-HPO-Bench-II | E2 — NHB-II CIFAR-10 (protokół §7 p. 1) | Q7 |
| Dong, Yang 2020, NAS-Bench-201 | definicja naszej przestrzeni, nie źródło interakcji; tylko kontekst | Q8 |
| Grosse 2021 (notatki z wykładu) | szara literatura | Q4 |
| Hinton 2010; Tieleman, Hinton 2009; Schulz 2010 | RBM, poza zakresem | Q4 |

Pozostałe odrzucone (zastosowania, inna dziedzina, biologia przy „epistasis” w Q12): tylko liczone, nie wypisywane
(protokół §6).

## 2. Kandydaci M

| # | Praca | Klasa | Q | Uwagi |
|---|---|---|---|---|
| 1 | Goyal i in. 2017, *Accurate, large minibatch SGD* | P3 | Q3 | reguła liniowa; G1-13 / protokół §7 p. 1 |
| 2 | Smith i in. 2017, *Don't decay the LR, increase the batch size* | P3 | Q3 | |
| 3 | Masters, Luschi 2018, *Revisiting small batch training* | P3 | Q3, Q4, Q10 | „isolating the interaction between batch size and LR” |
| 4 | Granziol i in. 2022, *LR as a function of batch size* (JMLR) | P3 | Q3, Q10 | reguła pierwiastkowa |
| 5 | You i in. 2017, LARS / *Scaling SGD batch size to 32k* (arXiv 1708.03888) | P3 | Q3 | kilka wpisów Scholara, jedna praca |
| 6 | Golmant i in. 2018 | P3 | Q3 | |
| 7 | McCandlish i in. 2018, *An empirical model of large-batch training* | P3 | Q3 | |
| 8 | Zhang i in. 2019, noisy quadratic model | P3 | Q3 | |
| 9 | Hoffer i in. 2017, *Train longer, generalize better* | P3 | Q3 | |
| 10 | Jastrzębski i in. 2017/2018 (*Three factors…*; *Width of minima… LR to batch size ratio*) | P3 | Q3 | prawdopodobnie dwie wersje jednej pracy |
| 11 | Nado i in. 2021 | P3 | Q3 | |
| 12 | Li i in. 2024, *Surge phenomenon* | P3 | Q3 | |
| 13 | Marek i in. 2026 (Adam, reguła pierwiastkowa) | P3, P5 | Q3 | |
| 14 | Srećković i in. 2025 (optymalizator × batch) | P3, P5 | Q3 | |
| 15 | Li i in. 2026, *Joint scaling laws… batch size schedules* | P3 | Q3 | „niezależna”? („independent of the peak learning rate”) |
| 16 | Dang i in. 2026, *The best optimizer depends on batch size* | P3, P5 | Q3 | |
| 17 | He, Liu, Tao 2019, *Control batch size and learning rate to generalize well* | P3 | Q3 | |
| 18 | Wilson, Martinez 2003, *The general inefficiency of batch training* | P3 | Q3 | |
| 19 | Balles i in. 2016, *Coupling adaptive batch sizes with learning rates* | P3 | Q3, Q10 | |
| 20 | Meterez i in. 2025/2026, *Seesaw* | P3, P8 | Q3, Q10 | arXiv i ICLR — jedna praca |
| 21 | Wang i in. 2026, *Fast catch-up, late switching: batch size scheduling* | P3, P8 | Q10 | |
| 22 | Bergsma i in. 2026, *Power lines* (WD × batch) | P3, P4 | Q4 | |
| 23 | Loshchilov, Hutter 2017, AdamW (arXiv 1711.05101) | P4 | Q4 | dwa wpisy, jedna praca |
| 24 | Kosson i in. 2023, *Rotational equilibrium* | P4 | Q4 | |
| 25 | Li, Lyu, Arora 2020, *intrinsic learning rate* | P4, P8 | Q4, Q10 | |
| 26 | Andriushchenko i in. 2023, *Why do we need weight decay* | P4 | Q4 | wersja warsztatowa (D'Angelo) = duplikat |
| 27 | Kosson i in. 2026, *Weight decay may matter more than μP* | P4, P7 | Q4, Q9, Q10 | |
| 28 | Zhang i in. 2018, *Three mechanisms of weight decay regularization* | P4, P6 | Q4, Q6 | |
| 29 | Brigato i in. 2024, *Twin* | P4 | Q4 | |
| 30 | Van Laarhoven 2017, *L2 regularization versus batch and weight normalization* | P4 | Q4 | |
| 31 | Defazio i in. 2025 (WD × normalizacja × harmonogram) | P4, P8 | Q4 | |
| 32 | Wortsman i in. 2024, *Small-scale proxies* | P4 | Q4 | |
| 33 | Lobacheva i in. 2021, *Periodic behavior… batch normalization and weight decay* | P4 | Q4 | |
| 34 | Bergsma i in. 2025, *Straight to zero* | P4, P8 | Q4, Q10 | „analyzes the interaction between weight decay…” |
| 35 | Wang, Aitchison 2024 (skalowanie WD w AdamW) | P4 | Q3 | |
| 36 | Min i in. 2026 (LR i WD strojone razem z batch) | P3, P4 | Q3 | |
| 37 | Li, Arora 2019, *An exponential learning rate schedule* | P4, P8 | Q3, Q10 | |
| 38 | Golatkar i in. 2019 (WD × augmentacja) | P6 | Q4, Q6 | |
| 39 | Hernández-García, König 2018 (WD × dropout × augmentacja) | P6 | Q4, Q6 | |
| 40 | Hernández-García 2020 (rozprawa) | P6 | Q6 | |
| 41 | Mitliagkas i in. 2016, *Asynchrony begets momentum* | P5 | Q5 | |
| 42 | Hadjis i in. 2016, *Omnivore* | P5 | Q5 | |
| 43 | Everett i in. 2024, *Scaling exponents across parameterizations and optimizers* | P5, P7 | Q5, Q9 | |
| 44 | Schmidt i in. 2021, *Descending through a crowded valley* | P5, P8 | Q5 | |
| 45 | Agarwal i in. 2020, *Disentangling adaptive gradient methods from learning rates* | P5 | Q5 | |
| 46 | Zhao i in. 2025, *Deconstructing what makes a good optimizer* | P5 | Q5 | |
| 47 | Bell i in. 2022, *Modeling the machine learning multiverse* | P3, P5 | Q5 | |
| 48 | Smith 2018, *A disciplined approach to neural network hyper-parameters: Part 1* | P3, P4, P5 | Q10 | |
| 49 | Wang i in. 2026 (momentum przy dużym batch) | P3, P5 | Q3 | |
| 50 | Yang i in. 2021, *Tuning large neural networks via zero-shot HP transfer* (μP) | P7 | Q9 | stan pary zależy od parametryzacji |
| 51 | Bordelon i in. 2024, *Depthwise hyperparameter transfer* | P7 | Q9 | |
| 52 | Fan i in. 2025, *Robust layerwise scaling rules by proper weight decay tuning* | P4, P7 | Q9 | |
| 53 | Mlodozeniec i in. 2026, *Completed hyperparameter transfer* | P7 | Q9 | |
| 54 | Ghosh i in. 2026, *Mechanisms of fast hyperparameter transfer* | P7 | Q9 | |
| 55 | *On fast hyperparameter transfer across width and training horizon* (openreview) | P7 | Q9 | autorzy nieustaleni |
| 56 | Zhang i in. 2025, *How does critical batch size scale in pre-training?* | P3, P7 | Q9 | |
| 57 | Vlassis i in. 2025, *A thorough reproduction and evaluation of μP* | P7 | Q9 | |
| 58 | Dey i in. 2026, *CompleteP* | P7 | Q9 | |
| 59 | Bergsma i in. 2026, *Scaling with collapse* | P7 | Q9 | |
| 60 | Chrabaszcz, Loshchilov, Hutter 2017, *A downsampled variant of ImageNet* | P7 | Q9 | „function of both learning rate and width” |
| 61 | Haas i in. 2026 (duży LR przy skalowaniu szerokości) | P7 | Q3 | |
| 62 | Wu i in. 2019, *Demystifying learning rate policies* | P8 | Q3, Q10 | |
| 63 | Zela i in. 2018, *Towards automated deep learning* | P2 | Q7, Q11 | |
| 64 | Zimmer i in. 2021, *Auto-PyTorch* | P2 | Q7 | |
| 65 | Wever i in. 2025, *HyperSHAP* | metoda | Q7 | |
| 66 | Greff i in. 2016, *LSTM: A search space odyssey* | P2 | Q7 | „niezależna”? (NIESPRAWDZONE, z pamięci) |
| 67 | Dogo i in. 2022, *Relative impact of optimizers… varying depth and width* | P2, P5 | Q9 | |
| 68 | Hutter, Hoos, Leyton-Brown 2014 (fANOVA) | metoda | Q2, Q7 | |
| 69 | Garouani i in. 2025, *… via hyperparameters interaction analysis* | metoda | Q2, Q7 | |
| 70 | Hudson i in. 2026 (krajobraz HP wide-kernel CNN) | metoda | Q2 | |
| 71 | Tindall i in. 2026 (Areas-of-Local-Effect) | metoda | Q1 | |
| 72 | Eldem (praca po turecku; optymalizator × harmonogram LR × inicjalizacja) | P5, P8 | Q1 | |
| 73 | Huang, Li 2023, *On the hyperparameter loss landscapes of ML algorithms* | metoda | Q12 | |
| 74 | Chen i in. 2023 (koewolucja + surogat, HPO CNN, „variable interaction”) | metoda | Q12 | |
| 75 | Hou i in. 2025, *Evolutionary transfer NAS across spaces* | P1 | Q8 | E2? |
| 76 | Mills i in. 2024, *Building optimal neural architectures using interpretable knowledge* | P1 | Q8 | E2? |
| 77 | Liu i in. 2025, *Interpreting cell-based NAS* | P1 | Q8 | E2? |
| 78 | Garcia-Garcia, Derbel 2026, *A fitness landscape analysis of multi-objective NAS* | P1 | Q8 | E2? (komórka 6 krawędzi × 5 operacji = jak NB201) |
| 79 | Dou i in. 2023, *EA-HAS-Bench* | P9 | Q11 | |
| 80 | Wang i in. 2026, *Hyperparameters lead to green deep learning* | P9 | Q11 | |
| 81 | Frey i in. 2022, *Energy-aware neural architecture selection and HPO* | P9 | Q7, Q11 | |
| 82 | Tripp i in. 2024, *Measuring the energy consumption and efficiency of DNNs* | P9 | Q11 | |

## 3. Kandydaci S (do decyzji po streszczeniu)

- **P3:** Shuai 2024; Filatov 2024 (*Time transfer*); Ajroldi 2026; Lewkowycz 2020; AdaScale 2020; Kosson 2024
  (warmup); Hägele 2024; Merrill 2026; Kamo 2025; Wang 2024 (batch-invariant Adam); Devarakonda 2017; Zhang 2026
  (przegląd); Hilton 2022 (RL); Kim 2021 (reguła pierwiastkowa); Umeda 2025; Lee 2023; Zhao 2020; Franchini 2024;
  dos Santos 2024; Usmani 2023.
- **P4:** Chooi 2025; Amin 2026; Shenouda; He 2026 (AlphaDecay); Tian 2022 (Amos); Gotmare 2018; Luo 2025; Kalra
  2024; Zaidi 2023; Nakamura 2021; Liu 2021 (Nero / *Learning by turning*); Xiao 2026; Kolesnikov 2019 (BiT); Omnigrok
  2022; Savarese 2021; Wang 2023 (cykliczny LR, NMT); Saether 2026; Xin 2026; Li 2026 (*Weight-norm criticality*);
  Newhouse 2025.
- **P5:** Xu 2023; Ula 2022; Gilmer 2021; DeepOBS 2019; Roburin 2022; Dremov 2025; Sultankulov 2026; Kumar 2025;
  Johnson 2023; Syaharuddin 2025; Wen 2024; Ding 2018; Gupta 2026; przeglądy (Sun 2020, Murugan 2017, Nwankpa 2020,
  Liu 2025).
- **P6:** Cai 2019; Brigato, Iocchi 2021; Wightman 2021; Hoffer 2020 (*Augment your batch*); Lin 2024; Salehin 2023;
  Hanin, Sun 2021; Samavati 2026; Moradi 2020; Huang 2026; Akbiyik 2023; He 2022 (*Towards automated distillation*);
  Bayer 2022.
- **P7:** Li 2019 (dropout × BN); Haas 2025 (rozprawa); Kaplan 2020; Bello 2021; Tan, Le 2019 (EfficientNet); Noci
  2026; Ishikawa 2024; Zhou 2023; Dey 2024 (SμP); Molchanov 2017; Brock 2021 (NFNet); Xu 2025.
- **P8:** Shen 2024 (*Power scheduler*, „niezależna”?); Lewkowycz 2021; Defazio 2023; Luo 2025, 2026; Alrashed 2024;
  Bordelon, Mori 2026; Wu, Liu 2023; Lau 2024; Senior 2013; Sandler 2023.
- **P2 / NAS:** White 2023; Feurer, Hutter 2019; Eimer 2023; Dooley 2022; Zhang 2026; Zhang, Wallace 2017; Krebs
  2016; Grushetskaya 2024; Zhang 2021 (MBRL); przeglądy NAS (Liu 2021, Wistuba 2019, Benmeziane 2021, Elsken 2019).
- **P1:** Xue 2024; Mills 2021; Qin 2021 (GQNAS); Li 2020; Nayman 2019 (XNAS); Svoboda 2026.
- **P9:** Dong 2020 (AutoHAS); Liao 2022; Strubell 2019; Geißler 2025; Karl 2023; Franchini 2024 (GreenNAS); Parsa
  2020; Atiénzar 2026; Ali 2023; Nguyen 2026; Klein 2017 (FABOLAS); Akhauri 2024.
- **Metody / krajobraz:** Rakesh 2026; Hwangbo 2020; Al Qathrady 2026; Moosbauer 2023; ARLBench 2024; Huang 2026;
  Mercer 2023 (czasopismo wątpliwe); Shiri 2026; Ksouri 2026; Wang 2026 (IAS, GIF); Dapaah 2025; Töpperwien 2026;
  Zou 2026; DiPietro 2019; Hutter, Lücke, Schmidt-Thieme 2015; Goldbraikh 2022; Osmani 2018; Borra 2022; Magdefrau
  2021; Malan 2021; Waibel 2019, 2020; Pikalov 2021, 2022, 2023.

## 3a. DBLP (autor w przeglądarce, zrzuty z 2026-11-25; przesiew po tytułach: Claude)

Źródło wtórne (tytuły ze zrzutów); oceny [MÓJ WNIOSEK]. Wyniki przyjęte tak, jak są (decyzja autora 2026-11-25).

| Q | Wyników | Uwagi |
|---|---|---|
| Q1 | 10 | same duplikaty lub zastosowania |
| Q2 | 0 | |
| Q3 | 25 | |
| Q4 | 9 | |
| Q5 | 0 | w polu widać „momentum learning rate” |
| Q6 | 0 | |
| Q7 | 18 | |
| Q8 | 0 | |
| Q9 | 5 | |
| Q10 | 105 | |
| Q11 | 0 | |
| Q12 | 15 | |
| **Razem** | **187** | |

- **Nowe M:** Umeda, Iiduka 2025, *Increasing both batch size and learning rate accelerates SGD* (TMLR) — P3, Q3;
  Brigato, Mougiakakou 2024, *Tune without validation: searching for learning rate and weight decay on training sets*
  — P4, Q4.
- **Wykluczone (E2, tylko kontekst):** Hirose i in. 2026, *NAS-HPO-Bench-II-Plus* (instancja docelowa II-Plus), Q7;
  Bansal i in. 2022, *JAHS-Bench-201* (instancje docelowe JAHS), Q7.
- **Nowe S:** P3: Kondo, Iiduka 2026; Tsukada, Iiduka 2025; Umeda, Iiduka 2025 (dwie prace o harmonogramach SFO);
  Harada, Iiduka 2024; Alrashed 2024; Douglas, Wang 2022. P4: Zhao, Liu 2026; Xu i in. 2026; Richemond, Guo 2019.
  P2: Tran 2026; AutoEJS 2026; Shin 2025; Wu i in. AutoCTS+ / AutoCTS++; Wen i in. 2023; Cai i in. 2021 (ST-NAS);
  Egele i in. 2021 (AgEBO-tabular); Guerrero-Viu i in. 2021 (*Bag of baselines*). P7: Xu, Li, Lu 2026; Bordelon,
  Pehlevan 2025. P8: Naganuma i in. 2026; Wen i in. 2026; Yu i in. 2026 (też P4); Singh i in. 2026 (też P5);
  Morgan, Hougen 2024; Iyer i in. 2023; Ge i in. 2019. Krajobraz: Eshima, Yamada 2026 (P7, P4); Mahadik i in. 2026;
  Mohan i in. 2023; Schneider i in. 2022; Duesterwald i in. 2019.
- Pozostałe wyniki to duplikaty kandydatów ze Scholara albo odrzucone (schedulery dla zastosowań, inna dziedzina).

## 4. Pokrycie klas par (po przesiewie) [MÓJ WNIOSEK]

P3, P4, P5, P8 — dobre; P7 — dobre dla LR × szerokość, słabe dla dropout × szerokość; P2, P6, P9 — kilka źródeł;
**P1 — praktycznie brak źródeł spoza instancji docelowych** (wszystkie M z flagą E2?).

## 5. Następne kroki

1. ~~DBLP (autor w przeglądarce; Claude przesiewa) i scalenie z tą listą.~~ → zrobione 2026-11-25 (§3a).
2. Streszczenia: decyzja M/S → pełny tekst; PDF-y do `notes/articles`, wpisy w `refs.bib`.
3. Snowballing jeden poziom (protokół §3).
4. Ekstrakcja (protokół §5).
