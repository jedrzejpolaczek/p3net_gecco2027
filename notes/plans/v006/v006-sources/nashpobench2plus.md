# NAS-HPO-Bench-II-Plus — karta benchmarku (N-1, N-6)

Status: **ZATWIERDZONA** (2026-11-24, autor projektu). Decyzje D-N1–D-N9, własności W-N1–W-N12.
Plan: `../v006-plan.md` N-1, N-6 (wiersz G2). Decyzje wejściowe: `../g1/v006-g1-decisions.md` G1-O12, G1-O15, G1-V13,
R2-D14, R3-N3, R3-N6, U-1 (a), U-2 (a), U-4 (3); `../g2/v006-g2-decisions.md` G2-D12.

## 1. Źródła

- **Artykuł:** Hirose, Uchida, Shirakawa, *NAS-HPO-Bench-II-Plus: A Surrogate Benchmark Dataset Toward Practical
  Scenarios in Joint Neural Architecture Search and Hyperparameter Optimization*, IEEE Access 14 (2026),
  doi 10.1109/ACCESS.2026.3712818; klucz `hirose2026nashpobenchiiplus` (`refs.bib`); PDF:
  `notes/articles/NAS/NAS-HPO-Bench-II-Plus_A_Surrogate_Benchmark_Dataset_Toward_Practical_Scenarios_in_Joint_Neural_Architecture_Search_and_Hyperparameter_Optimization.pdf`.
  Licencja artykułu: CC BY 4.0 (s. 1) [SPR].
- **Kod API:** `https://github.com/yoichii/nashpobench2plus-api`, commit `3aaec678b6c14ba9be8526be6d9a21171ad42c85`
  (2026-06-16), przeczytany 2026-11-24 (klon tylko do odczytu, nic nie uruchamiano). Plik `src/nashpobench2api/api.py`
  (565 linii), `download.py`. Licencja kodu: MIT (`LICENSE`) [SPR].
- **Dane:** modele surogatu i tablica latencji z Hugging Face, `yoichii/nashpobench2api` (dataset; `download.py:9-14`,
  wzorce `*.pt`, `*.json`, `*.parquet`) [SPR]. Pełny zbiór danych treningowych, kod i modele zarchiwizowane na Zenodo
  (rekordy 20721221, 20721374, 20721534; PDF s. 3: „the API code, the complete dataset, and all surrogate models are
  permanently archived on Zenodo”) [SPR, cytat]. Zawartość i licencja danych: NIESPRAWDZONE (nie pobierano).

## 2. Benchmark według artykułu i kodu

### 2.1 Przestrzeń (PDF Tabela 2, s. 5; Tabela 3, s. 5) [SPR]

| Zmienna | Tabela 2 (przestrzeń ciągła) | Tabela 3 (siatka danych) |
|---|---|---|
| Architektura | 4 096 typów: 6 krawędzi komórki × 4 operacje (konwolucja, average pooling, skip, zero; s. 4–5) | 1 011 unikalnych po usunięciu równoważnych (s. 5) |
| Initial learning rate | 0,003125–0,4 | 0,003125, 0,00625, 0,0125, 0,025, 0,05, 0,1, 0,2, 0,4 |
| Batch size | {16, 32, 64, 128, 256, 512} | — (dyskretna) |
| Weight decay | 1·10⁻⁴–5·10⁻³ | 1·10⁻⁴, 5·10⁻⁴, 1·10⁻³, 5·10⁻³ |
| Random flip prob. | 0,25–0,75 | 0,25, 0,5, 0,75 |
| Optimizer | SGD, RMSprop, Adam | — |
| Momentum | 0,7–0,9 dla SGD i RMSprop; „Inactive” dla Adama | 0,7, 0,8, 0,9 |

- Dane: CIFAR-10 (25 000 trening, 25 000 walidacja, 10 000 test), jeden V100, 12 i 200 epok, 3 seedy; cel surogatu =
  średnia z 3 seedów (s. 5, s. 6) [SPR].
- Dla każdej z 1 011 architektur 8 konfiguracji HP losowanych z siatki bez zwracania, plus dane NHB-II (48 HP × 1 011
  przy 12 epokach) (s. 5) [SPR].

### 2.2 Surogaty (s. 3, s. 6; `api.py`) [SPR]

- **Dokładność:** MLP z ranking loss (PyTorch), osobny model dla `valid_acc` i `test_acc` i budżetu 12 / 200 epok
  (`api.py:282-332`); dropout 0,204, BatchNorm (s. 12; `api.py:32-68`). Predykcja przycięta do `output_range`
  (`api.py:378-379`; s. 6: minimum z danych treningowych i 1).
- **Czas treningu:** XGBoost, model `xgboost_total_time_epoch{12,200}` (`api.py:290-342`), wejście z `epoch = 0`
  (`api.py:464-471`).
- **Latencja:** tablica pomiarów na 4 urządzeniach (`onnx_combined_data.parquet`, `api.py:346-356`, `444-456`) — **nie
  używamy** (f2 = czas treningu, G1-V13 (i)).
- **Rozbieżność z planu rozstrzygnięta:** plan N-1 mówił „surogat MLP”, G1-V13 (i) „XGBoost”. Oba poprawne: MLP dla
  dokładności (f1), XGBoost dla czasu treningu (f2) (s. 3, s. 6) [SPR].

### 2.3 Kodowanie wejścia (`api.py:404-442`) [SPR]

- Kolejność cech: 6 kodów komórki (liczby 0–3), batch, LR, WD, flip, momentum, epoka, one-hot optymalizatora.
  LR, WD i batch w log10 (`api.py:29`, `413-415`).
- **Stan „inactive”:** `df.loc[df["optimizer"] == "Adam", "momentum"] = 0.0` (`api.py:406`). Kod benchmarku sam zeruje
  momentum przy Adamie, niezależnie od podanej wartości.

### 2.4 Determinizm (`api.py`) [SPR, wniosek z kodu; test w W-N7]

- MLP w trybie `model.eval()` (`api.py:330`), predykcja pod `torch.no_grad()` (`api.py:371-372`): dropout wyłączony,
  BatchNorm na statystykach zapisanych. XGBoost `predict` bez losowości.
- Urządzenie inferencji domyślnie `cuda`, gdy dostępne (`api.py:101-102`); CPU i GPU mogą dawać różne bity float32
  [MÓJ WNIOSEK].
- `get_random_key` używa globalnego `random` (`api.py:251-271`); nie wołamy go.

### 2.5 Nazwa pakietu

- Pakiet importuje się jako `nashpobench2api` (`src/nashpobench2api/`) — **ta sama nazwa** co API NAS-HPO-Bench-II
  używane w v005 (`implementation/experiments/.venv/Lib/site-packages/nashpobench2api/api.py`) [SPR]. Oba nie zmieszczą
  się w jednym środowisku Pythona.

### 2.6 Zgodność z NAS-HPO-Bench-II (pary wspólne, G1-O12)

- Siatka LR v005 = Tabela 3 (`implementation/experiments/search_spaces/nas_hpo_bench_ii_genotype.py:55`) [SPR]; batch
  identyczny (`:56`) [SPR].
- Kolejność operacji v005: `nor_conv_3x3`, `avg_pool_3x3`, `skip_connect`, `none` = cyfry 0–3 (`:50`); artykuł II-Plus
  wymienia operacje w tej samej kolejności (s. 4–5); format `A|BC|DEF` w II-Plus (`api.py:482-492`) taki sam jak v005
  (`nas_hpo_bench_ii_genotype.py:111-117`) [SPR]. Czy cyfra k oznacza tę samą operację w obu tablicach: NIESPRAWDZONE
  (v005 ustaliło porządek empirycznie, docstring `:30-34`) → W-N10.

## 3. Decyzje

| ID | Decyzja | Źródło |
|---|---|---|
| **D-N1** | Genotyp: 12 zmiennych — 6 krawędzi (4 wartości), LR (8), batch (6), WD (4), flip (3), optymalizator (3), momentum (3); 66 par | U-1 (a); Tabele 2–3 |
| **D-N2** | ~~f1 = 100 · (1 − `valid_acc`)~~ f1 = 100 − `valid_acc` (poprawka 2026-11-27, decyzja autora, I2-11: API zwraca dokładność w %, wyjście MLP przycięte do `output_range` = [6, 100], `api.py:376-377` (~~376-377~~ → 378-379 w wersji z `vendor/nashpobench2plus-env` (poprawka opisowa 2026-11-28, decyzja autora; recenzja 3), 3A F14), `mlp_config_epoch{12,200}.json` [SPR]) z MLP przy `epoch = 12` (odczyt po 12 epokach, `mode = "valid"`), w punktach procentowych jak f1 na NHB-II w v005 | G1-O15 (a); `api.py:458-469`; v005 `benchmarks.md` §1 |
| **D-N3** | f2 = predykcja XGBoost `total_time` przy `epoch = 12` | G1-V13 (i); `api.py:471` |
| **D-N4** | Momentum zwykła zmienna genotypu; adapter zawsze podaje wartość z genotypu, a stan „inactive” przy Adamie nadaje kod API (`api.py:406`); genotypy różne tylko momentum przy Adamie = osobne ewaluacje o identycznych celach | R2-D14; `api.py:406` |
| **D-N5** | Para momentum–optymalizator = krawędź z definicji przestrzeni w ramionach z grafem, poza P⁺ i k; przewaga informacyjna ujawniona | R3-N6 |
| **D-N6** | Adapter: `API(need_inference_time=False, inference_device="cpu")`, wywołanie `query_by_key(epoch=12, mode="valid", enable_log=False, **key)`; własny cache v005 kluczowany genotypem | U-4 (3), G2-D12 C2; `api.py:72-123`, `458-502` |
| **D-N7** | Środowisko: osobne środowisko Pythona z mostem procesowym, jak JAHS w v005 (`implementation/experiments/substrates/jahs_bench_201.py:1-12`), z powodu kolizji nazwy pakietu (§2.5); kod i dane przypięte: commit API, hashe plików modeli | §2.5; R2-D17 (kod v005 bez zmian) |
| **D-N8** | Metryka: HV jak JAHS — f1 w [0, 100], f2 w zakresie czasu treningu z opublikowanych danych treningowych (Zenodo), punkt (1,1; 1,1) / 1,21; granice zapisane z hashem przed pierwszym runem; brak danych → G2-D12 C1 | U-2 (a); G2-D12 C1 |
| **D-N9** | Baza wiedzy (N-6): 28 par wspólnych z NHB-II z wycinka CIFAR-100 (G1-15), tylko jako zależności (KG), dla NKG „nieznana”; 38 par z nowymi HP „nieznana”; para momentum–optymalizator wg D-N5 | G1-O12 (A), G1-V13 (ii), R3-N6 |

## 4. Własności do sprawdzenia testami (poziom 1)

| ID | Własność |
|---|---|
| W-N1 | Domeny w adapterze = dokładnie wartości z D-N1; wartość spoza siatki → odmowa bez wywołania surogatu (U-1 W (iv)) |
| W-N2 | 12 zmiennych, 66 par; 28 par wspólnych z NHB-II identyfikowanych tymi samymi nazwami co w NHB-II |
| W-N3 | f1 ∈ [0, 100]; ~~f1 = 100 · (1 − wartość MLP `valid_acc`, epoka 12)~~ f1 = 100 − wartość MLP `valid_acc` (epoka 12; I2-11, 2026-11-27) |
| W-N4 | f2 = wartość XGBoost `total_time`, epoka 12; f2 > 0 |
| W-N5 | Trzy genotypy różne tylko momentum przy Adamie: trzy klucze cache, trzy ewaluacje, identyczne f1 i f2 (R2-D14 W) |
| W-N6 | Przy SGD i RMSprop zmiana momentum zmienia wejście surogatu (wartość momentum trafia do cech) |
| W-N7 | Determinizm: to samo zapytanie dwa razy w procesie i w dwóch nowych procesach daje bitowo równe f1, f2 (CPU); niepowodzenie = stop do decyzji autora (U-4 (3), G2-D12 C2) |
| W-N8 | Test zakresów celów zwraca tylko pass/fail, bez wartości (R3-N3) |
| W-N9 | Most procesowy: zapytanie przez most = zapytanie bezpośrednie w środowisku II-Plus; awaria mostu = błąd, nie wartość domyślna |
| W-N10 | Kod komórki: ta sama cyfra = ta sama operacja co w NHB-II (porównanie na definicjach obu pakietów lub na dokumentacji; bez odczytu wartości celów) |
| W-N11 | Granice HV (D-N8) zapisane z hashem przed pierwszym runem; niezależne od wyników ramion |
| W-N12 | Przypięcie: commit API i hashe plików modeli w manifeście runu; inny hash = odmowa |

## 5. Ryzyka i ograniczenia (do Limitations)

- Surogat to estymacja, nie trening (s. 10); τ Kendalla średnio 0,940 dla ośmiu modeli (s. 3) [SPR].
- Ciągłe HP próbkowane dyskretnie przy zbieraniu danych (s. 10); ~~nasza siatka = punkty danych (U-1 (a)), więc nie
  korzystamy z interpolacji surogatu.~~ → **poprawka 2026-11-28 (decyzja autora; recenzja 3A F4):** siatka = wartości z Tabeli 3, ale kombinacje są danymi uczącymi tylko w ≈ 1,4 % (56 z 4 032 funkcjonalnie różnych ustawień HP na architekturę) [rachunek recenzenta 3A, nieprzeliczony przeze mnie]; reszta zapytań to uogólnienie MLP — do Limitations. Czy SGD w II-Plus = SGD z Nesterovem z NHB-II: NIESPRAWDZONE.
- Duplikaty funkcjonalne przy Adamie (D-N4) — odsetek raportowany po G7 (R2-D14).
- f2 to czas na V100 z danych twórców; baza f2 z wycinka G1-15 pochodzi z innego sprzętu (G1-15: transfer między
  sprzętami).

- **Komórki równoważne (S23-A+, decyzja autora 2026-11-30).** Dane uczące: 4 096 kodów [SPR, S23], treningi dla 1 011
  unikalnych architektur (s. 5) [SPR]. Wejście surogatu: sześć cech „through label encoding” (s. 6) [SPR]; czy równoważne
  komórki dostają te same wartości: NIESPRAWDZONE, po G7 opisowo. Adapter bez kanonizacji. Wnioski dotyczą funkcji
  benchmarku, nie prawdziwych treningów; sztucznych zależności między krawędziami nie można wykluczyć (V0 może je odkryć,
  KG ma graf z G1-15) [MÓJ WNIOSEK].

## 6. Do sprawdzenia przed zatwierdzeniem lub przy N-3 (fakty, nie decyzje)

1. **Definicja `total_time`:** czy obejmuje walidację (NHB-II v005 używał `total_trainval_time`) — NIESPRAWDZONE;
   wymaga kolumn danych z Zenodo. Wpływa tylko na opis f2, nie na D-N3.
   → **Sprawdzone częściowo 2026-11-26:** artykuł nazywa cel „training time” / „total training time” („We define four
   performance metrics: training accuracy, validation accuracy, test accuracy, and training time”; „For the prediction
   of total training time, XGBoost achieved the best results”; tekst PDF `scratchpad/iiplus.txt`, sekcja IV, wiersze
   427 i 574) [SPR]; plik surogatu `xgboost_total_time_epoch{12,200}.json` (Zenodo 20721534, `api.py:291, 334`) [SPR].
   Czy obejmuje czas walidacji: **nadal NIESPRAWDZONE** — artykuł tego nie mówi, a schematu danych nie otwierano
   (II-Plus to instancja docelowa; odczyt danych = nowe spojrzenie, `CLAUDE.md` §3). Do opisu f2: „czas treningu wg
   surogatu XGBoost (definicja walidacji nieopisana w źródle)”.
2. **Dostęp do danych treningowych na Zenodo i ich licencja** (D-N8) — NIESPRAWDZONE; brak → G2-D12 C1.
   → **Sprawdzone 2026-11-26** (Zenodo API, metadane): rekordy 20721221 (API v1.0.0), 20721374 (zbiór
   `nashpobench2plus-surrogate-dataset`, pliki parquet), 20721534 (modele surogatu) — wszystkie `access_right: open`,
   licencja **MIT** [SPR]. G2-D12 C1 nie jest potrzebne z powodu dostępu. Danych nie pobierano.
3. **Kody komórki** (W-N10) — NIESPRAWDZONE.
   → **Sprawdzone częściowo 2026-11-26:** API II-Plus koduje komórkę jako `cellcode_0..5` z wartościami 0–3
   (`api.py:14-19, 252`) [SPR]; artykuł: kandydaci operacji „convolution, average pooling, skip connection, or zero
   operation”, dane II-Plus łączone z tablicą NAS-HPO-Bench-II („combined them with the existing NAS-HPO-Bench-II
   tabular dataset”, `iiplus.txt` 334–340) [SPR]; NHB-II v005: `CELL_OPERATIONS = (nor_conv_3x3, avg_pool_3x3,
   skip_connect, none)` = cyfry 0–3 (`nas_hpo_bench_ii_genotype.py:50`) [SPR]. Ta sama kolejność w obu źródłach
   i wspólny zbiór danych → ta sama mapa cyfra → operacja [MÓJ WNIOSEK]; jawnej tabeli mapowania w kodzie II-Plus brak.
   ~~Do potwierdzenia testem W-N10 w G3 (zgodność wartości dla wspólnych konfiguracji, bez danych instancji docelowej).~~ → Test W-N10 w G3: porównanie **definicji** obu pakietów (krotki operacji, cyfra w kluczu API = indeks operacji), bez odczytu wartości celów (Q2-14, 2026-11-26).

- **D-N8a (2026-11-26, decyzja autora; I2-05):** plik granic HV II-Plus powstaje w **osobnym kroku przed zamrożeniem prerejestracji (G6b)**, tylko na „uruchom” autora: z danych treningowych Zenodo (rekord 20721374, 237,4 MB [SPR, metadane]) czytane są wyłącznie min i max kolumny f2 (czas treningu) — bez f1 i bez żadnych wyników metod; plik zapisany z sha256, a prerejestracja cytuje go ~~jako jedyne ujawnione spojrzenie~~ jako jedno z ujawnionych spojrzeń (lista niżej, poprawka 2026-11-28) na dane tej instancji (`CLAUDE.md` §3).
  - **Wykonanie D-N8a (2026-11-27, polecenie autora „wykonajmy”).** Dane: Zenodo 20721374, 32 pliki parquet, md5 32 / 32 zgodne z metadanymi [SPR]. Schemat (tylko nazwy kolumn, przed odczytem wartości): `group_id, epoch, max_epoch, …, total_time, …` [SPR]. **Reguła ustalona przed odczytem wartości:** f2 = kolumna `total_time` (ta sama wielkość co model `xgboost_total_time_epoch12`, D-N3); ~~wiersze z `max_epoch = 12`, po jednym na `group_id` — wiersz z największym `epoch` (czas pełnego treningu 12-epokowego niezależnie od tego, czy `total_time` jest stały w runie, czy narasta [MÓJ WNIOSEK]).~~ → **reguła zmieniona przed odczytem wartości (decyzja autora 2026-11-27):** pierwsza reguła dała 0 / 56 615 wartości (`total_time` jest NaN poza wierszami `epoch = 0`; liczności: 229 376 niepustych wierszy przy `max_epoch = 12`, wszystkie przy `epoch = 0`, każdy run ma ≥ 1 [SPR, same liczności]); obowiązuje: **wszystkie niepuste wiersze `max_epoch = 12`, `epoch = 0`** — dane uczące XGBoost (wejście `epoch = 0`, `api.py` `query_by_key`). Granice f2 = min i max tej kolumny; f1 = [0, 100]; punkt odniesienia (1,1; 1,1). Odczytywane są wyłącznie `group_id`, `epoch`, `max_epoch`, `total_time`; wypisywane tylko min, max i liczba runów.

- **Spojrzenia na dane NAS-HPO-Bench-II-Plus przed G6b (lista do prerejestracji; poprawka 2026-11-28, decyzja autora; recenzje 3A F6, 3C C-10).** Zdanie „jedyne ujawnione spojrzenie” (D-N8a) było nieprawdziwe — mój błąd. (1) P11 L2, L5: tablica NHB-II czytana w G0 (część danych surogatu II-Plus); (2) I2-11 (2026-11-27): `output_range` = [6, 100] z `mlp_config_epoch{12,200}.json`; (3) D-N8a: schemat parquet (nazwy kolumn) i liczności NaN `total_time` per epoka; (4) D-N8a: min i max `total_time` (`max_epoch = 12`, `epoch = 0`) → plik granic HV; (5) testy W-N3–W-N7, W-N9 na prawdziwym surogacie (wyłącznie pass / fail, R3-N3); (6) planowane: pilotaż N-4 (przed G6a) i cele z N-5 (przed G6b, R2-D6). Żadne nie dotyczy wyników metod.
