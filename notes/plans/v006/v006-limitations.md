# v006 — ograniczenia (lista robocza do Limitations w G9)

Zestawienie z rejestru, kart i rund (stan 2026-11-30, na polecenie autora). Każda pozycja ma źródło; **treść tekstu artykułu powstaje w G9**, z wersji
angielskiej zdań tam, gdzie rejestr je podaje. [P] = do sprawdzenia przed użyciem.

## 1. Projekt i dane

| # | Ograniczenie | Źródło |
|---|---|---|
| L1 | Wcześniejsze spojrzenia na instancje docelowe (G0 L1–L6, m1, m4; rekordy v005) wpłynęły na projekt (lista P11, hipoteza „b ≤ 100”). | G1-T6 (P11), CLAUDE.md |
| L2 | Pilotaże i decyzje globalne pochodzą tylko z NB201 cifar100 i ImageNet16-120; FCNet, JAHS, NHB, II-Plus nie były użyte do wyborów projektu. | R2-D5 |
| L3 | Reguły filtra c i liczby kontekstów zmieniono po obejrzeniu wyników kalibracji na źródłach (odstępstwo). | R11, runda 41 |
| L4 | Kwantyl 0,99, próg n_bud ≥ 4, q = 30 w EX5 i seedy kontekstów to wybory autora kart bez źródła. | R11-A, R11-B, R12-C |
| L5 | Przewaga informacyjna KG wobec V0 (graf z innych instancji; na II-Plus także krawędź z definicji przestrzeni). | C-V08 |

## 2. Baza wiedzy i źródła

| # | Ograniczenie | Źródło |
|---|---|---|
| L6 | NB201: tylko dwa źródła i dwie repliki (777 / 888); D na jednej replice, runy na średniej; σ i c z tej samej pary replik. | R7-A, D-G4c, D-G4d |
| L7 | Grube ogony szumu NB201 (kurtoza nadmiarowa 6 / 73); reguła c ma stałą formę kwantyla, ~~przeniesienie c_A z cifar100 na NHB i II-Plus~~ → c na NHB z własnych treningów (R13-N). | runda 41, ~~D-G4d~~ → R13-N |
| L8 | Pary prawie remisowe: krawędzie top-k nie są stabilne nawet przy wielu kontekstach; grafy z replik 777 / 888 bez filtra zgadzają się tylko częściowo. | runda 41 |
| L9 | Baza NHB i II-Plus z n_bud ≈ 4–10 kontekstów [SZACUNEK], budżet 168 GPU-h; niepewność z bootstrapu po kontekstach; q z NB201, nie z NHB. | R11-B, SP2, G1-O11, G1-O13 |
| L10 | G1-13 („zależności ogólne vs specyficzne dla instancji”) to nasza interpretacja bez bezpośredniego źródła. | G1-13, CLAUDE.md |
| L11 | Niezależność źródeł: zgodność f2 cifar100 ↔ ImageNet16-120 sprawdzana opisowo, NHB ↔ NB201 tylko na poziomie protokołów. | R2-D18 [do uzupełnienia] |
| L12 | Różnica sprzętu i protokołu: f2 NHB to czas treningu z RTX 4090 wobec V100 benchmarku; szum treningów G1-15 z 2 seedów. | G1-15, G1-T2 |
| L13 | NB201: f2 (energia) wspólna dla zbiorów z definicji benchmarku; KG-f1 / KG-f2 eksploracyjne. | S22 [do uzupełnienia po R2-D18] |

## 3. Benchmarki i surogaty

| # | Ograniczenie | Źródło |
|---|---|---|
| L14 | II-Plus: surogat (MLP + XGBoost) jest funkcją celu; τ Kendalla średnio 0,940 (Hirose 2026 s. 11), wartości dla naszych dwóch celów nieodczytane. | karta N-1, runda 40 |
| L15 | II-Plus: równoważne komórki mogą mieć różne wartości; opisowe sprawdzenie po G7 (S23-A+); Hirose 2021 / 2026 traktują je jako tożsame. | S23-A+ |
| L16 | II-Plus: ok. 1,4 % ustawień HP w danych uczących (rachunek recenzenta, nieprzeliczony), reszta = interpolacja. | karta N-1 [P] |
| L17 | JAHS: surogat, szumu nie da się zmierzyć (σ = 0); f2 JAHS bez zależności porządkowych w D. | G1-V6, S26 |
| L18 | FCNet: domeny 2–6, pary ważą nierówno w kwantylu c. | R11-G |
| L19 | NHB-II: klucz tabeli zawiera hash komórki (kody równoważne prawdopodobnie współdzielą wynik; [MÓJ WNIOSEK]). | runda 44 |
| L20 | Siatki II-Plus i innych przestrzeni dyskretne (Tabela 3); brak ciągłej optymalizacji HP. | U-1, N-2 |

## 4. Testy i wnioski

| # | Ograniczenie | Źródło |
|---|---|---|
| L21 | Test (B) nie kontroluje FWER 5 % we wszystkich układach (σ = 2, ρ = 0,95: 0,058–0,060); rozmiar w jednym nowym układzie 0,048. | A1, R8-F |
| L22 | MDE i moc: model syntetyczny z założonymi s, τ; EX4 = ekstrapolacja z NB201 na 10 warstw. | S15, S26, EX4 |
| L23 | Estymator T obciążony przy silnie skorelowanych runach (ok. 0,005 przy ρ = 0,95). | R3-T, T / T′ |
| L24 | Wniosek o badanych przestrzeniach i b ≤ 350; uogólnienie = ekstrapolacja. K = 10 warstw, w tym 3 surogaty JAHS i 1 surogat II-Plus. | CLAUDE.md §3 |
| L25 | H2′ oddziela treść od gęstości tylko do gęstości z q_r\*; próg „min 3 krawędzi” z syntetyku. | R2-D20a, R2-D21 |
| L26 | Margines równoważności 0,147 / 0,33 to konwencja. | TOST, R3-ROM |
| L27 | Strojenie własnej metody (baza, q\*) liczone w jej koszcie; baseline'y v005 niestrojone na nowo. | CLAUDE.md §3, G1 wiersz 12 |

## 5. Porównania z v005 i Q-3

| # | Ograniczenie | Źródło |
|---|---|---|
| L28 | Baseline'y v005 z rekordów `c674c91e` (seedy 62–91, wcześniej obejrzane); 2 pliki z różnicą tylko w docstringach; W-H9 wobec `f6925d70b`. | R2-D17, R9-I |
| L29 | Q-3: pomysł bramki kwantylowej po obejrzeniu wyników v005; łączny efekt kwantyla i przeuczania. | S19, karta Q-1 §6 |
| L30 | Q-3: runy skrócone przez `exploration_collapse` raportowane, nie powtarzane. | R12-D |

## 6. Implementacja i niezależność testów (do tekstu o oprogramowaniu)

| # | Ograniczenie | Źródło |
|---|---|---|
| L31 | Testy poziomu 1 niezależne tylko częściowo: karty i prompty pisze autor kart; od R11-2 testerzy i implementujący to agenci tego samego modelu. | runda 36, 43 |
| L32 | Wyjścia poza zakaz czytania: T3 (G4d-12) wyświetlił fragment `v005/common.py`; T3 (R11-1) wypisał sygnatury i linie 185–200 sterownika do `/dev/null`; reguły I2-30 i I2-31 przepisano do karty z opisu wdrożenia. | rundy 36, 43 |
| L33 | C-V09 i C-V10 (pomijanie komórek niepoprawnych, pełny porządek wartości dla k > 2) bez niezależnego testu. | v006-claims |
| L34 | Odtwarzalność dawnych wyników pomocniczych (D-G4c, diagnoza) z commitów, nie z bieżącego kodu. | R11-E |
| L35 | Awarie infrastruktury: awaria systemu podczas S15 / S21 (powtórzony od zera); most JAHS; pełna liczba w raporcie. | helper-spec, R2-D19 |
| L36 | NHB-II / II-Plus: c i σ z tych samych dwóch seedów treningów (222 i 555), z których powstaje D, i z ok. 4–10 kontekstów [SZACUNEK]; niepewność c i σ poza bootstrapem. | R13-N, R13-M |
| L37 | NHB-II / II-Plus: konteksty z treningami nieudanymi po 3 próbach wymieniane na następne z listy (selekcja kontekstów nieudanych); lista wymian w pliku wyniku. | R2-D19, R13-M |
| L38 | A5: 8 treningów do szacunku czasu; nieudane nie wchodzą do czasu, więc koszt może być zaniżony; próg 64 i seed 6064 to wybory autora kart bez źródła. | R13-K, R13-M |
| L39 | Run krótszy niż budżet w EX2 / EX4: cel nieosiągnięty = h + 1, liczba takich runów w zamkniętym logu. | R13-L |
| L40 | Reguły „stop” G6.5 (n_bud < 4, FCNet > 3 h, brak kontekstów zapasowych), seedy 6069 / 6070 i 2 048 kontekstów to wybory autora kart bez źródła; test na 8 warstwach bez analizy mocy przed danymi. | R13-P |

## 7. Literatura do zacytowania (wymaga PDF-u / `refs.bib`)

Nichols i Hayasaka 2003; Kuncheva 2007; Nogueira i in. 2018; NAS-Bench-301 (Siems i in.); NATS-Bench (Dong 2021); Dahi 2026 (tylko suplement); Pushak i Hoos 2022,
Thierens i Bosman 2012 (S24, Related Work). Przed Related Work: powtórka Scholar / DBLP pod bieżącą tezę (CLAUDE.md §1).
