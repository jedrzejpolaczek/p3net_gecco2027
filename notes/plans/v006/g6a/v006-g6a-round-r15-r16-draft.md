# §13.26 (R15) i §13.27 (R16) — SZKIC

Szkic 2026-12-01 (na polecenie autora); niezatwierdzony, nie w `v006-interfaces.md`. Robocze ID I-D54…; pytania na końcu każdej części.
R14: `v006-g6a-round-r14-draft.md`.

---

# §13.26 R15: EX5, analizy główne, hash G6a / G6b, koszty (S12–S15)

## S13. Analizy główne (najpierw, bo S12 sprawdza ich skrypty)

Zakres = zaplanowane analizy z prerejestracji §7; każda ma jeden skrypt, jeden plik wejścia i wyjścia, hash w G6a. Wszystkie czytają **wyłącznie** rekordy runów
i bazy z manifestem; wyniki zapisują atomowo do `results/v006/analysis/<nazwa>.json` z `code_hash`, sumą wejść i wersją prerejestracji.

- **I-D54 — `analysis_v006/main_tests.py`:** H1′ (KG vs V0), H2′ (KG vs KG-losowy, tylko po odrzuceniu H1′ na korzyść KG; `h2_mode`), KG vs V0 TOST (horyzont 100),
  10 warstw (9 przestrzeni v005 + II-Plus), n = 60 par (seedy 122–181), miara D-G12: suma trzech budżetów (`main_measure_sum`, R8-A); `test_b`, `tost`, `h2_report`,
  `interpretation_sentence`; raport: T, p, SE, CI, δ per warstwa, surowa różnica (mediana i średnia, IQR), liczba runów i runów z wynikiem, h_k, N_B, B̄, T′ obok.
- **I-D55 — `analysis_v006/exploratory.py`:** V0-v005-order, słaba, zła, oracle, KG-f1 / KG-f2, KG vs MO-LS, efekt per rodzina i bez każdej rodziny (R2-D16), krzywe P4 (R2-D13),
  PAR2 / PAR10 (R3-PAR). Opisowe: bez p-value poza tam, gdzie rejestr każe; wynik każdego kontrastu osobno, z n i IQR.
- **I-D56 — `analysis_v006/p3_comparison.py`:** HV / IGD+ przy 100 / 200 / 350 (S18) ramion v006 vs kanoniczne P3 (v005 rekordy, N-5 na II-Plus); opisowo; Q-3 i Q-4
  (§13.24) w osobnym pliku `q3_report.py` (Q-4: Holm w komórce, TOST, jak Q2 v005; R12-B).
- **I-D57 — wejście:** `analysis_v006/records.py`: jedna funkcja wczytania runów (manifest → lista plików; kwarantanna pominięta; brak runu = `missing`, nigdy cicho pominięty);
  ramię, przestrzeń, seed, b z rekordu, nie z nazwy pliku.
- **W-D46:** na syntetycznych rekordach (atrapa) każdy skrypt odtwarza wartości z `test_b` / `tost`; brakujący run → `missing` w raporcie (nie wyjątek, nie ciche pominięcie);
  odmowa rekordów spoza manifestu i spoza listy ramion; determinizm bajtowy; p-value tylko w dozwolonych miejscach (`_is_p_value_key`).

## S12. EX5: pass / fail skryptów (I-D58)

`analysis_v006/ex5_check.py`: uruchamia wszystkie skrypty S13 na runach EX5 (160 runów, NB201 źródła, seedy 31–40) i zwraca przez `closed_report("EX5", …)` **wyłącznie** `status`
(`pass` / `fail`) i `missing` (lista brakujących pól i analiz). Wartości nie trafiają do wyjścia ani do logów czytelnych (A11). **W-D47:** pola raportu dokładnie dwa; te same schematy
→ bajtowo identyczne wyjście; skrypty czytają tylko EX5; `fail` gdy którykolwiek skrypt rzuci wyjątek albo brakuje pola.

## S14. Hash G6a i G6b (I-D59, I-D60)

- **I-D59 — `scripts/v006_freeze.py --stage g6a`:** lista plików i katalogów do hashu (kod `lib/src/p3net/v006`, `experiments/scripts|methods|analysis_v006|configs` z pliku
  `configs/pipeline/v006-freeze-g6a.txt`; prerejestracja; karty v006; cele NB201 i v005; D-G4c; logi EX2 / EX4 zamknięte; c, σ, n; raport EX5) → `results/v006/freeze/G6A.json`
  (`{"files": {ścieżka: sha256}, "hash", "created_at", "commit"}`), odmowa `-dirty` i brakujących plików, `created_at` = moment zamrożenia w ISO 8601 ze strefą. **G6b:** `--stage g6b`
  + sumy baz, q\*, q_r\*, celów II-Plus, hash G6a; potem `freeze_base_dir`. Raport różnic: plik z listą → aktualny stan (`--check`).
- **W-D48:** zmiana jednego bajtu w liście zmienia hash; plik spoza listy → brak wpływu; `--check` wykrywa zmianę; G6b zawiera hash G6a (R2-D4 W); pierwszy run G7 później niż G6b.

## S15. Koszty i awarie (I-D61)

`scripts/v006_cost_report.py`: czyta runy N-4, EX6 i Q3COST, liczy `seconds_total`, `runs`, `failures`; N-4: F = Σ (T_m / c_m) · runs_m w ułamkach dokładnych, 2 cyfry znaczące,
`fits_limit` (N-4); raport przez `closed_report` (6, 4 i 4 pola). **W-D49:** tabela N-4 zgodna z rejestrem na atrapie; remis = mieści się; metoda bez udanego runu = nie mieści się.

**Pytania R15:** (1) katalog wyjść i nazwy plików (propozycja `results/v006/analysis/`)? (2) Czy runy `exploration_collapse` w Q-3 wchodzą do Q-4 z liczbą ewaluacji < b? (Rekomenduję: tak, raport
odsetka; miary do celu z brakiem = 351 tak jak w innych runach.) (3) Czy w G6a zamrażamy skrypty S13 **przed** runem EX5 i dopuszczamy poprawkę błędu znalezionego przez EX5 (z datą
i nowym hashem), czy EX5 musi przejść bez zmian? (Rekomenduję: EX5 jest przed hashem; poprawka → EX5 od nowa.)

---

# §13.27 R16: treningi GPU i baza NHB (S3, S4)

Źródła: G1-15, G1-O4, G1-O5, SP2, R11-B, R11-F, A5; istniejący kod `scripts/retrain_v005.py` (protokół NAS-HPO-Bench-II z xautodl; jego znane różnice: jeden seed, sieć z xautodl,
augmentacja walidacji).

- **I-D62 — `train_nhb/` (nowe, poza `lib/` i `experiments/scripts`, żeby nie blokować strażnika `-dirty`):** `train_one(config, *, data, device, seed) -> dict`: jeden trening 12 epok
  CIFAR-100 (NHB-II: 8 LR × 6 batch, 4 operacje na krawędź, momentum 0,9, WD 5·10⁻⁴, cosine na epokę, xautodl jak w `retrain_v005.py`); zapisuje czas treningu (f2), dokładność
  walidacyjną (f1 = 100 − valid acc), stan sprzętu i bibliotek, seed; atomowo, wznawialne, jeden plik na trening; nazwa pliku = hash konfiguracji.
- **I-D63 — `plan_trainings(contexts, *, seeds, n) -> list`:** 417 treningów na kontekst i seed (pełne siatki 28 par przez punkt bazowy), bez powtórzeń konfiguracji
  wspólnych dla kontekstów; lista zapisana w G6a z sumą; liczba treningów = 417 · n · s (po usunięciu duplikatów podać realną).
- **I-D64 — A5 (`--mode a5`):** 8 treningów z osobnego strumienia kontekstów (rozłącznego z bazą), wynik tylko: suma i średnia czasu, liczba awarii; surowy log w pliku objętym hashem.
- **I-D65 — `scripts/v006_nhb_base.py` (S4):** wyniki treningów → substraty repliki (seed 1 / seed 2) → `measure_source` z listą kontekstów (n_bud, seed 6062), c_A z cifar100 (D-G4d), N dla f1 i f2;
  bootstrap po kontekstach: B = 1 000 losowań kontekstów ze zwracaniem → odsetek zgodności krawędzi top-q z pełną listą (raport błędu grafu, R11-B); zapis plików jak I-D26.
- **W-D50:** `plan_trainings` pokrywa wszystkie pary i wartości (na małej przestrzeni porównane z siłą brutalną), brak duplikatów; `train_one` na atrapie modelu (bez GPU) zapisuje pola i wznawia;
  A5: pola wyjścia tylko czas i awarie, konteksty rozłączne z bazą; baza z atrapy wyników: D i N zgodne z `measure_source` na tych samych wartościach; awaria treningu → powtórka z tym samym seedem,
  po 3 próbach kontekst wymieniany i ujawniany (R2-D19).

**Protokół G1-15, do decyzji autora (CIFAR-100; zbiór docelowy NHB to CIFAR-10):**

| # | Pytanie | Opcje | Rekomendacja |
|---|---|---|---|
| G1 | Podział i f1 | (a) 25 000 / 25 000 z CIFAR-100 (jak NHB na CIFAR-10: połowa treningu), f1 = błąd walidacji po 12 epokach; (b) trening 45 000 / walid. 5 000 | (a): ten sam schemat co NHB-II; podział stały, zapisany z seedem |
| G2 | Seedy treningów (≥ 2) | (a) 222 i 555 (dwa z trzech benchmarku: 222, 555, 888); (b) 1 i 2 | (a): zgodne z NHB; N liczone jako seed 222 vs 555 |
| G3 | f2 = czas treningu | (a) czas samego pętli treningowej na epokę × 12 (bez walidacji), (b) z walidacją, (c) jak NHB v1 (`total_train_time` benchmarku) | (c): najbliższe definicji NHB (API `total_train_time`); wymaga sprawdzenia kodu API autorów (NIESPRAWDZONE) |
| G4 | Augmentacja walidacji | NHB augmentuje także walidację (`retrain_v005.py`, sprawdzone 2026-11-16) | zachować jak NHB (zgodność) |
| G5 | Liczba podów i dostęp | autor ma konto RunPod? (agent nie może się logować) | potrzebna odpowiedź |
| G6 | Koszt i licencja | GPU ok. 168 GPU-h; licencja CIFAR-100: używana wyłącznie do treningów, bez publikacji danych | [do potwierdzenia przez autora] |

**Ryzyka R16:** (1) sieć z xautodl, nie z modułu autorów (różnice w detalach warstw, już ujawnione w v005); (2) czas na RTX 4090 ≠ V100 benchmarku (f2 to transfer sprzętu, G1-15); (3) OOM / przerwanie
poda: zapis per trening, wznawianie; (4) koszt podany po A5.
