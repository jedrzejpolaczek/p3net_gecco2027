# Protokół przeglądu literatury do tabeli par (procedura G1-6, krok 1)

Status: **ZATWIERDZONY** (2026-11-25, autor projektu; razem z propozycjami z §7). Decyzje wejściowe: `../g2/v006-g2-decisions.md` G2-D6
(Claude pisze protokół i zapytania, autor uruchamia), G2-D7 (kryteria), G2-D8 (reguły przełożenia R-1–R-5), G2-D5
(rozbieżności); `../g1/v006-g1-decisions.md` G1-6, G1-9, G1-11, G1-12, G1-13, G1-T6. Wzór: Kitchenham, Charters 2007
(§5.4 protokół, §6.2.3 dwie osoby, §6.4.3 kontrola ekstrakcji), `kitchenham2007slr`, PDF
`notes/articles/methodology/Kitchenham, Charters, Guidelines for performing Systematic Literature Reviews in Software Engineering, EBSE-2007-01 v2.3 (2007).pdf` [SPR: plik i wpis istnieją; numery sekcji wg `rej` G1-6, nie sprawdzone ponownie w PDF-ie].

**Przypomnienie (`CLAUDE.md` §1):** wyszukiwanie Scholar / DBLP robione od nowa pod bieżącą tezę (G1-11: „transfer
struktury zależności”), nie przez powtórne użycie listy z G0.

## 1. Pytanie

Dla każdej przestrzeni i każdej pary zmiennych, osobno dla f1 (jakość) i f2 (koszt): czy literatura uznaje parę za
zależną, niezależną, czy nie ma źródła? Wynik służy **wyłącznie kontroli** bazy liczonej (G1-9); nie zmienia bazy, q,
ramion ani hipotez (R2-P22).

## 2. Zmienne i klasy par

| Przestrzeń | Zmienne |
|---|---|
| NB201 | 6 krawędzi komórki (5 operacji) |
| JAHS-Bench-201 | 6 krawędzi; learning rate, weight decay, activation, TrivialAugment |
| FCNet | n_units_1, n_units_2, activation_fn_1, activation_fn_2, dropout_1, dropout_2, init_lr, lr_schedule, batch_size |
| NAS-HPO-Bench-II | 6 krawędzi (4 operacje); learning rate, batch size |
| NAS-HPO-Bench-II-Plus | jak NHB-II + weight decay, random flip, optimizer, momentum |

Źródło nazw: `implementation/experiments/search_spaces/` (`nas_genotype.py:47-52`, `fcnet_genotype.py:41-51`,
`nas_hpo_bench_ii_genotype.py`), karta `nashpobench2plus.md` [SPR].

Klasy par do zapytań: (P1) operacja ↔ operacja w komórce; (P2) architektura ↔ HP treningu; (P3) LR ↔ batch;
(P4) LR ↔ weight decay; (P5) LR ↔ optymalizator / momentum; (P6) regularyzacja ↔ regularyzacja (weight decay,
dropout, augmentacja); (P7) szerokość ↔ dropout / LR; (P8) harmonogram LR ↔ LR / batch; (P9) f2: koszt treningu
(czas) i inferencji (energia, rozmiar) ↔ zmienne.

## 3. Bazy i zapytania (uruchamia autor)

- **Google Scholar:** pierwsze 100 wyników na zapytanie, sortowanie wg trafności.
- **DBLP:** wyszukiwanie po tytułach (DBLP nie przeszukuje streszczeń); wszystkie wyniki.
- Zapis każdego wyszukiwania: data, baza, zapytanie dosłownie, liczba wyników, liczba przejrzanych.

| ID | Scholar | DBLP |
|---|---|---|
| Q1 | `"hyperparameter interaction" neural network` | `hyperparameter interaction` |
| Q2 | `"hyperparameter importance" fANOVA pairwise interaction` | `fanova hyperparameter importance` |
| Q3 | `"learning rate" "batch size" scaling rule` | `learning rate batch size` |
| Q4 | `"learning rate" "weight decay" interaction OR coupling` | `weight decay learning rate` |
| Q5 | `optimizer momentum "learning rate" interaction deep learning` | `momentum learning rate tuning` |
| Q6 | `"data augmentation" "weight decay" OR dropout regularization interaction` | `augmentation regularization weight decay` |
| Q7 | `"architecture" "hyperparameters" dependency OR interaction "joint" search` | `joint architecture hyperparameter` |
| Q8 | `"neural architecture search" operation interaction cell edges` | `NAS cell operations interaction` |
| Q9 | `"width" dropout OR "learning rate" scaling transfer` | `width hyperparameter transfer` |
| Q10 | `"learning rate schedule" "batch size" OR "learning rate" interaction` | `learning rate schedule` |
| Q11 | `"training time" OR "energy" hyperparameters architecture cost model` | `training cost hyperparameters` |
| Q12 | `"variable interaction" OR "epistasis" hyperparameter optimization landscape` | `hyperparameter landscape` |

Snowballing: jeden poziom wstecz (bibliografia prac włączonych) i jeden w przód (Scholar „Cited by”, pierwsze 50).

## 4. Kryteria (G2-D7)

- **Włączamy:** pomiary interakcji par (np. fANOVA, ablacje, analiza krajobrazu) i reguły analityczne łączące dwa HP
  (np. skalowanie LR z batch size, Goyal i in.); typ źródła kodowany w tabeli.
- **Wykluczamy:** szarą literaturę (blogi, zalecenia bez pomiaru); **wyniki zmierzone na instancjach docelowych**
  (NB201 cifar10-valid, JAHS cifar10 / colorectal / fashion, FCNet protein / slice / naval / parkinsons, NHB-II
  CIFAR-10, II-Plus) (G1-T6); prace bez dostępu do pełnego tekstu (zapis „wymaga PDF-u”).
- Każda praca włączona: PDF w `notes/articles`, wpis w `refs.bib` w chwili pierwszego użycia (`CLAUDE.md` §1).

## 5. Ekstrakcja

Formularz na każde twierdzenie (jedna praca może dać wiele wierszy):

| Pole | Treść |
|---|---|
| praca | klucz `refs.bib` |
| strona i cytat | dosłownie |
| para | zmienne w nazwach §2 |
| cel | f1 / f2 / oba |
| typ | pomiar / reguła analityczna |
| model, zbiór | z pracy |
| reguła przełożenia | R-1 … R-5 (G2-D8) |
| stan | zależna (nieliniowo) / zależna / niezależna / brak źródła |

Ekstrakcję robi autor (Claude pomaga, G1-12); kodowanie „pomiar vs literatura” i kappa — krok 5, autor
i M. Przewoźniczek niezależnie, kappa przed dyskusją, nierozstrzygnięte = „brak źródła” (G2-D5).

## 6. Raport

Liczby: znalezione / przejrzane po tytule i streszczeniu / pełny tekst / włączone, per zapytanie i łącznie (w duchu
diagramu przepływu Kitchenham). Lista wykluczeń z powodem.

## 7. Pytania do autora

**Rozstrzygnięte 2026-11-25 (zatwierdzenie protokołu): wszystkie cztery propozycje przyjęte.**

1. **Hirose i in. 2021 (NAS-HPO-Bench-II, §4)** mierzy zależności na NHB-II CIFAR-10, czyli na instancji docelowej.
   G1-13 cytuje §4.1–4.2 jako źródło reguły ogólnej. Kryterium G2-D7 wyklucza tę pracę z tabeli par.
   **Propozycja:** wykluczyć z tabeli; regułę LR ↔ batch kodować z Goyal i in. 2017 (spoza instancji docelowych);
   Hirose 2021 zostaje w tekście tylko jako kontekst, z adnotacją. [MÓJ WNIOSEK]
2. **Okno czasowe.** Propozycja: bez dolnej granicy; Scholar sortowany wg trafności, pierwsze 100 wyników.
3. **Snowballing.** Propozycja: jeden poziom w obie strony, jak w §3.
4. **Klasa P9 (f2).** G0 ocenił źródła f2 poza JAHS jako „NIEZNANE” (`../g0/v006-g0-literature.md` §6.4). Propozycja:
   zapytanie Q11 zostaje; brak wyników = „brak źródła” dla par f2, bez dodatkowych zapytań.
5. **Klein, Hutter 2019 (FCNet)** — rozstrzygnięte 2026-11-25 (decyzja autora): wykluczony z tabeli par jak Hirose
   2021 (pomiar na instancjach docelowych FCNet, E2); w tekście tylko jako źródło benchmarku z adnotacją
   (`../g2/v006-g2-decisions.md` G2-D7, zastosowanie 2026-11-25).
