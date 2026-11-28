# v006 — recenzja 3C: wyciek, seedy, foldy, kolejność etapów (2026-11-28)

Recenzent niezależny (sesja bez dostępu do 3A / 3B). Zakres wg `v006-review-3C-prompt.md`. Oznaczenia jak w
`CLAUDE.md` §1: [SPR] sprawdzone w pliku / kodzie, NIESPRAWDZONE, [WNIOSEK] mój wniosek, [RACHUNEK] mój rachunek.
Wartości instancji docelowych: nie otwierałem żadnej; w `implementation/experiments/results/` czytałem tylko listę
katalogów. Jedyny uruchomiony kod: `review/scripts/review3c_paths.py` (bez danych benchmarków, załącznik B).

## 0. Spis pozycji w zakresie

| # | Pozycja | Gdzie |
|---|---|---|
| Z1 | Pochodzenie każdej wielkości bazy, parametrów metody (c, n, q\*, q_r\*, k), miary (cele, granice HV) i projektu analizy | §2 |
| Z2 | Strażniki wycieku: `SOURCE_ONLY_GUARD`, `load_base_strengths` / `save_base_strengths`, `nb201_source`, `run_single_v006`, oracle | §3 C-01, C-02, C-03 |
| Z3 | Ujawnione spojrzenia: P11 (G1-T6), A11 EX1–EX6, D-N8a, „Bieżąca wersja” `CLAUDE.md` | §3 C-04, C-10, C-11 |
| Z4 | Pule seedów i ich rozłączność; powtórzenia benchmarków (NB201 777/888, FCNet A/B, wycinek NHB 1/2, JAHS N = 0) | §2, §3 C-12, C-13, C-14, C-16 |
| Z5 | Foldy: rotacja źródło → cel (`rej:173-186`), foldy zagnieżdżone (T, S), kalibracja c, selekcja q, budowa bazy | §3 C-01, C-08, C-09 |
| Z6 | Kolejność G6a → G7 (R2-D4, karta §8, plan:25): czy wejścia istnieją w chwili kroku | §4, §3 C-05, C-06, C-07 |
| Z7 | Kolizje nazw i ścieżek: pliki bazy, run rooty, pliki wyników | §3 C-01, C-02, C-15 |
| Z8 | Liczności: runy główne, EX1, foldy | §2 (rozliczenie liczb) |

## 1. Podsumowanie

**G6a: niegotowe z perspektywy wycieku i kolejności.** Decyzje o wycieku są przemyślane i w kodzie metody spójne
(strażnik źródeł z odmową domyślną, adapter NB201 bez `cifar10` / `cifar10-valid`, rotacja i fold (T, S) w
`selection_config`). Ale **żaden ze strażników, które mają egzekwować zakaz przed G6a i przed G6b, nie istnieje w kodzie
ani w testach**: A4 (odmowa JAHS / FCNet przed G6a), A11 (manifest pozycji EX), zamknięcie logów A10 / EX4, SP2, N-4, A5,
R2-D18 (C-03). Kroki z listy R2-D4 pkt 1 nie mają skryptów pomiaru, list kontekstów ani manifestów. Do tego dwie
sprzeczności kolejności (C-05, C-06) i nieaktualna po b-1 zamknięta lista A11 (C-04).

**G6b: niegotowe.** Obecna ścieżka plików bazy jest kluczowana instancją runu, nie foldem. Run selekcji na S
wczytałby bazę główną S, która zawiera cel foldu T, a strażnik to przepuszcza (C-01, sprawdzone kodem). Ramię oracle
w `v006.yaml` czyta ten sam plik co KG (C-02).

**3 największe ryzyka.**
1. **C-01:** wyciek celu T do q\*(T) przy EX1 puszczonym przez obecny `run_single_v006` (JAHS i FCNet). Dziś to błąd
   utajony, bo EX1 nie ma jeszcze konfiguracji. Strażnik nie wykryje go z zasady: plik ma `target = S`.
2. **C-03:** zakaz wycieku przed G6a opiera się na strażnikach, których nie ma. Każdy krok R2-D4 pkt 1 uruchomiony
   dziś byłby chroniony tylko dyscypliną operatora.
3. **C-05 / C-06 / C-07:** trzy wejścia nie istnieją w chwili kroku, który ich wymaga: q\* dla walidacji D-G15 / D-G16
   przed G6a, zamrożona siatka N-5 dla N-4 przed G6a, hash celów z rekordów v005 dla 9 przestrzeni.

## 2. Tabela pochodzenia wielkości (zadanie 1)

Ocena wycieku: **OK** = tylko dane dozwolone w foldzie; **UJAWN.** = wpływ instancji docelowej ujawniony na zamkniętej
liście; **LUKA** = znalezisko w §3.

| Wielkość | Pochodzenie (instancje, seedy / powtórzenia) | Moment | Dowód | Wyciek |
|---|---|---|---|---|
| D f1, NB201 (cel `cifar10-valid`) | cifar100 i ImageNet16-120, 200 epok, powtórzenie 777 | po G6a (R2-D4 pkt 3) | `rej:183`, `nb201_source.py:25-27, 115-121` | OK |
| D f2, NB201 | energia HW-NAS-Bench per zbiór źródła | jw. | `rej:101`; tablice `results/benchmark_tables/nb201_energy_{cifar100,ImageNet16-120}.json` (tylko nazwy) | OK |
| D, JAHS (cel T) | 2 pozostałe zbiory JAHS, wycinek n × 713 | po G6a (A4) | `rej:179-181, 150`; `arms.py:64-73` | OK; F-6 → C-11 |
| D, FCNet (cel T) | 3 pozostałe tablice, połówka A (seedy 0, 1) | po G6a | `rej:182, 138`; `graph.py:51-52` | OK |
| D, NHB i II-Plus | wycinek G1-15 CIFAR-100, 12 epok, trening seed 1 (N: 1 vs 2), RTX 4090; II-Plus tylko 28 par wspólnych | po treningach | `rej:51, 122, 138`; `arms.py:91-102` | OK |
| N (opis szumu) | jak D, drugie powtórzenie (888 / połówka B / seed 2; JAHS N = 0) | jw. | `rej:138`; `graph.py:149-171` | OK; nie wchodzi do decyzji (W-G9) |
| σ filtra B | rozrzut powtórzeń tej samej konfiguracji na źródle | jw. | karta D-G4 (`elympus-domain-graph.md:51`) | OK |
| c filtra B | NB201: szum 777/888 jednego źródła, walidacja na drugim; FCNet: A vs B **pierwszego źródła foldu**; NHB / II-Plus: z NB201 | NB201: przed G6a (dla EX2/EX4, jeśli z filtrem — pyt. P-3); FCNet: po G6a | karta `:201`; `graph.py:190-206`; wynik skryptu (zał. B) | OK wobec T; **LUKA wobec S** (C-08), niejednoznaczność (C-09) |
| n (konteksty) | n_kal: NB201 cifar100 / ImageNet16-120 (Jaccard n vs 2n); n_bud: czas z A5 (8 treningów CIFAR-100) | przed G6a | `rej:147, 422, 282` | OK (R2-D5) |
| Listy kontekstów | „losowane jednostajnie”, „ustalona lista”, A5 „osobny strumień” | przed A5 | `rej:100, 282, 422` | OK; seed strumienia nieokreślony (C-16) |
| q\*, q_r\* (NB201, JAHS, FCNet) | KG / KG-losowy na źródłach foldu (T, S), baza = źródła \ {S, T}, seedy 1–30, b = 350 | EX1, między G6a i G6b | karta D-G8; `arms.py:229-242`; `rej:137` | OK w projekcie; **LUKA w potoku** (C-01) |
| q dla NHB / II-Plus | `transfer_q` z q\* NB201, czyta tylko liczności \|P⁺\| źródeł NB201 | po EX1 | `rej:258-266`; `graph.py:356-371` | UJAWN. (decyzja q z NB201 oparta na L5 z tablicy NHB — P11) |
| k | wzór R2-D21 z \|P⁺\|; stała 3 z danych syntetycznych | — | `graph.py:305-310`; `rej:578` | OK |
| Krawędź momentum–optymalizator | definicja przestrzeni II-Plus | — | `rej:596`; `arms.py:101-102` | OK (przewaga informacyjna ujawniana, karta §2) |
| Grafy KG-losowy, słaba, zła | strumień seed + 10⁶ z \|P⁺\| / grafu KG | per run | `graph.py:378-420`; `arms.py:136-143` | OK |
| Baza oracle | ta sama procedura na instancji docelowej, przy q\* | po G6b | `rej:110`; interfejsy `:377-385` | wyłączona z W z założenia; **LUKA ścieżki** (C-02) |
| Cele NB201 (źródła) | kanoniczne P3, seedy 182–211, b = 350, prefiksy @50/@75/@100 | przed G6a, hash G6a | `rej:308`; ad5 `:428, 460` | OK |
| Cele 9 przestrzeni docelowych | mediany kanonicznego P3 z rekordów `c674c91e`, seedy 62–91 | stałe przed runami | `rej:134` (G1-V2), P11 (2) `rej:85` | UJAWN. (P11); **LUKA hasha i @200/@350** (C-07) |
| Cele JAHS / FCNet jako źródła S w EX1 | te same rekordy v005 instancji S | przed EX1 | [WNIOSEK z G1-V2 + D-G8; wprost nigdzie] | UJAWN. pośrednio; C-07 |
| Cele II-Plus | kanoniczne P3 z N-5, seedy 62–91, nowy run root | po G6a, przed G6b | `rej:486`; A8-II `rej:317` | nowe spojrzenie na cel, decyzja autora R2-D6; **lista spojrzeń niepełna** (C-10) |
| Granice HV II-Plus | min / max `total_time` z danych surogatu (Zenodo), f1 = [0, 100] | wykonane 2026-11-27 | `nashpobench2plus.md:147-148`; `nhb2plus.py:77-78` | UJAWN. (D-N8a); C-10 |
| Granice HV / fronty IGD+ pozostałych przestrzeni | fronty v005 z pełnych tablic instancji docelowych (`results/reference_fronts/oracle__*_v005.json`, tylko nazwy) | v005 | lista katalogu | infrastruktura miary wspólna dla ramion; brak w P11 (C-11) |
| Fronty IGD+ źródeł NB201 | „front IGD+ z tablicy” źródła | przed celami NB201 | `rej:486` | OK; plik nie istnieje (§4) |
| Y | V0 na NB201 źródłach, seedy 31–60, b = 100 | przed G6a | `rej:522` | OK; seedy wspólne z EX2/EX4 (C-12) |
| Strefy ρ (EX2), klasa mocy (EX4) | NB201 źródła, seedy 31–60, q ∈ {10, 30} | przed G6a | `rej:335, 695` | OK |
| m = 0,147; O1 = 0,060; 0,2775 | konwencja Romano; dane syntetyczne | — | `rej:225, 380, 522` | OK (brak danych benchmarków) |
| Hipoteza „b ≤ 100”, przesłanka | rekordy v005 Q7 | G0 | `plan:11`; P11 (1) | UJAWN. |
| G1-13, G1-7, G1-O11/O13 | pomiary G0 L1–L6 na tablicach testowych; literatura mierzona na NHB i FCNet | G0–G1 | P11 `rej:85`; `rej:49` | UJAWN. częściowo (C-11) |
| Reprezentacja II-Plus, kodowanie „inactive” | kod API (`api.py:406`), PDF | G2 | `nashpobench2plus.md:57` | OK |

**Rozliczenie liczb [RACHUNEK].** Runy główne: (V0, KG, KG-losowy, oracle) × 10 + (V0-v005-order, słaba, zła) × 9 =
67 ramion × przestrzeni × 60 seedów = 4 020; + MO-LS 10 × 60 = 600 → **4 620** = `v006.yaml:5-6` i W-C6 (`interfejsy:368`)
[SPR]. EX1: foldy JAHS 3 × 2 + FCNet 4 × 3 + NB201 1 × 2 = 20 (= G1-V5, `rej:137`); 20 × 6 q × 30 seedów × 2 ramiona =
**7 200** = limit A11 (`rej:356`) [SPR]. Pule seedów: selekcja 1–30, pilotaże 31–60, v005 / N-5 / Q-3 62–91, ramiona
122–181, P4 122–151 ⊂ ramion (po G6b), cele NB201 182–211 — parami rozłączne poza zamierzonym P4 [SPR: `rej:551, 308,
317`; `CLAUDE.md` „Bieżąca wersja”].

## 3. Znaleziska

Waga wg promptu: **K** krytyczne, **W** ważne, **D** drobne. „Druga kontrola” = pełny wpis i późniejsze zmiany + kod.

| ID | Waga | Typ | Miejsce | Dowód | Skutek | Rekomendacja | Koszt | Nowe / ujawnione |
|---|---|---|---|---|---|---|---|---|
| **C-01** | **W** (K, jeśli EX1 pójdzie przez obecny potok) | wyciek / foldy / kolizja ścieżek | `run_experiment_v006.py:117-122, 175-182`; `graph.py:286-298`; `arms.py:64-73, 229-242` | Plik sił = `base_strengths_path(instance)`, jeden na instancję runu. Dla foldu (T = JAHS/cifar10, S = colorectal) run na S otwiera `JAHS-Bench-201__colorectal.json` = bazę główną S ze źródłami (cifar10, fashion), czyli **z T**. `load_base_strengths(target=S)` ją przyjmuje. To samo dla FCNet (T = protein, S = slice). Sprawdzone skryptem, zał. B. NB201 bezpieczne: źródło nie ma bazy głównej, więc brak pliku = błąd | q\*(T) wybrane z bazą zawierającą T: łamie G1-T6, G1-V5 i W-G10 w 18 z 20 konfiguracji EX1 [RACHUNEK: JAHS 6 + FCNet 12; NB201 2 kończą się błędem braku pliku] | Plik sił **per fold**: nazwa z (T, S), w manifeście `fold_target`; loader odmawia, gdy `fold_target` ∈ `sources`, albo gdy run selekcji nie podał foldu; test od autora testów. Przed EX1 | ~0,5 dnia + runda testów | częściowo ujawnione (`g4:188`: „na później: plik sił per fold”); **nowe:** obecna ścieżka po cichu przyjmuje zły plik |
| **C-02** | **W** | kolizja ścieżek / oracle | `v006.yaml:41`; `run_experiment_v006.py:175-182`; `arms.py:134-135`; `graph.py:272-283` | oracle-KG czyta ten sam `base_strengths_path(instance)` co KG, a `_kg_graph` jest wspólny, więc **oracle = KG** bez błędu. Bazy oracle (źródło = cel) nie da się zapisać przez `save_base_strengths` (odmowa, zał. B). Obejście przez zapis do `results/v006/base/` dałoby KG dane celu | Dziś: ramię-miarka mierzy KG, a wynik nie wskazuje błędu. Przy obejściu: wyciek do KG | Do czasu `p3net.v006.oracle`: `arm_config("oracle-KG")` → `ValueError`. Osobny katalog i flaga `"oracle": true`, a loader KG odmawia pliku z tą flagą; test. Przed G7 | ~0,5 dnia | częściowo ujawnione (Q-G4b-2 `interfejsy:377-385`, `g4:188`); **nowe:** ramię jest w `v006.yaml` i biegnie po cichu |
| **C-03** | **W** | kolejność / strażniki | brak kodu i testów: `grep` za EX1–EX6, `item`, `b_class`, `G6a` w `p3net/v006`, `scripts/*v006*` (zał. A, kom. 3); w `COVERAGE_1–3.md` tylko W-G / W-Q / W-N / W-P / W-B / W-C / W-H | Karta §10 (`elympus-domain-graph.md:133-135`) mówi, że W z A4, A8-I, A10, A11, EX4 i innych „obowiązują”. Kodu nie ma: odmowy JAHS / FCNet przed G6a (A4 W, `rej:274`), manifestu i strażnika A11 (`rej:363, 370`), zamknięcia logu A10 / EX4 (`rej:343, 699`), raportu SP2 / N-4 / A5 (`rej:423, 414, 283`), R2-D18 W (`rej:619`). Nie istnieją też skrypty pomiaru D / N, list kontekstów, kalibracji n i celów | Pierwszy krok R2-D4 pkt 1 nie ma ochrony z kodu; W bez testu łamie Z-1 / Z-6 | Runda G4d: interfejsy §13 (manifest EX, strażnik etapu, pomiar bazy, konteksty, cele), testy niezależne, implementacja; dopiero potem pierwszy job | 1–2 dni + runda testów | częściowo (plan G4 `plan:33`: „odroczone: I2-16 i `v006-selection.yaml` przed G6a”); **nowe:** brak strażników i W bez testów |
| **C-04** | **W** | niepełne / nieaktualne listy | A11 `rej:354-361, 372`; R2-D4 pkt 7 `rej:465`; ad5 §4.4 `:441` | Po b-1 A11 jest „do zmiany” (Plan (b-1) `rej:684`), ale tabela A11 nadal ma EX1 = „NKG-zamknięty, graf losowy, b = 100”, EX5 = „12 ramion”, EX6 = „10 ramion”. Karta D-G8 każe selekcję na KG przy b = 350. Dopisek „przy (b-1) ramiona wg planu (b-1)” nie obejmuje b ani liczby runów. R2-D4 pkt 7 „sprawdzenie NKG-1/x ≈ KG” traci przedmiot | Strażnik zamkniętej listy (C-03) nie ma jednoznacznych wartości; ryzyko złego zakresu EX1 / EX5 / EX6 | Nowy wpis zastępujący tabelę A11 po b-1: ramiona, b, seedy, liczba runów (EX1 7 200 przy b = 350, EX5 = 7 ramion + MO-LS?, EX6 = 7 bez oracle?), pkt 7 R2-D4 przekreślony | decyzja, minuty | **nowe** (ad5 §4.4 zapowiada zmianę, zapisu brak) |
| **C-05** | **W** | kolejność | karta §8 `:99-101`, `plan:25`; G2-D2a `:68`; G2-D2b `:81`; A4 `rej:273` | D-G15 i D-G16 są przed G6a, a ich miary to „krawędzie **top q\***”. q\* powstaje w EX1, między G6a i G6b. D-G16 dla JAHS / FCNet potrzebuje baz, które powstają po G6a | Walidacji nie da się wykonać w zapisanym miejscu; ryzyko zmiany miary po obejrzeniu | Decyzja: (a) D-G15 / D-G16 po EX1, przed G6b (interpretacja zapisana w G6a); albo (b) przed G6a przy stałym q z siatki {10, 30} jak EX2, tylko NB201 | decyzja | **nowe** |
| **C-06** | **W** | kolejność | N-4 `rej:413-414` (W: „konfiguracja N-5 bajtowo identyczna przy obu wynikach”); `plan:33`, `interfejsy:385` | N-4 biegnie przed G6a i sprawdza „siatkę N-5 ustaloną przed pilotażem”. Plik `v006-nhb2plus-baselines.yaml` jest odroczony do „przed G6b / G7” | Wejście N-4 nie istnieje w chwili N-4; prognoza F bez zamrożonej siatki | Spisać plan N-5 (ramiona, budżety, seedy 62–91, run root) przed N-4; hash w manifeście N-4 | ~2 h | **nowe** |
| **C-07** | **W** | kolejność / projekt analizy | R2-D4 `rej:458` (G6a: „celów NB201”; G6b: „celów II-Plus”); D-G13 karta `:73`; P11 (2) `rej:85`; ad5 `:428` | Cele z rekordów `c674c91e` dla 9 przestrzeni docelowych (i dla JAHS / FCNet jako S w EX1) nie są w żadnej liście hasha ani w D-G13. P11 (2) wymienia cele @50 / @75 / @100, a po b-1 potrzebne są też @200 i @350 (wymienione tylko pośrednio w P11 (5)) | `CLAUDE.md` §3 wymaga stałych „ustalonych przed runami” z zamkniętej listy; dziś brak momentu i hasha. EX1 nie ma celów na S | Dopisać do G6a: cele @50, @75, @100, @200, @350 z rekordów v005 (9 przestrzeni), z hashem; poprawić P11 (2) i D-G13 | minuty CPU + decyzja | **nowe** |
| **C-08** | **W** | foldy zagnieżdżone | `graph.py:200-203`; zał. B; `g4:191`; G1-V5 `rej:137` | FCNet: c foldu T kalibrowane na `sources[0]`. Dla T = protein to slice, dla pozostałych T to protein. W 4 z 12 konfiguracji (T, S) FCNet źródło kalibracji = S [RACHUNEK z wyniku skryptu]. Baza selekcji na S jest więc filtrowana c z szumu S. NB201: zależy od P-3 | Nie wyciek z T. Łamie higienę „baza = źródła \ {S, T}” w selekcji q\*(T) | Decyzja: c dla foldu (T, S) liczone na źródłach \ {S, T} (FCNet: 2 źródła zostają; NB201: brak — wtedy c z drugiego zbioru, jak D-G15), albo przyjęcie i ujawnienie w prerejestracji | decyzja | ujawnione jako obserwacja [MÓJ WNIOSEK] w `g4:191`, **bez decyzji autora** (decyzja w cieniu) |
| **C-09** | D (pytanie) | foldy / niejednoznaczność | `graph.py:196-206`; zał. B | NB201 ma dwa wpisy kalibracji dla jednego celu (c_A z cifar100, c_B z ImageNet16-120). Nie wiadomo, które c filtruje D którego źródła. NHB / II-Plus mają `c_from = "NB201/cifar10-valid"` bez wskazania c_A / c_B | Implementujący rozstrzygnie sam (Z-3) | Pytanie P-3 | — | **nowe** |
| **C-10** | D (opis; obowiązkowe przed G6b) | niepełna lista spojrzeń | `nashpobench2plus.md:147` („jedyne ujawnione spojrzenie”); P11 `rej:85` (L2, L5 ⊂ dane II-Plus); D-N8a schemat i liczności NaN `:148`; W-N3–W-N7 na prawdziwym surogacie `interfejsy:216`; N-4 na II-Plus `rej:413`; cele z N-5 przed G6b `rej:486` | Zdanie „jedyne” jest fałszywe: spojrzeń na II-Plus jest ≥ 6 | Prerejestracja z niepełną listą łamie `CLAUDE.md` §3 („jawne”) | Jedna lista „spojrzenia na NHB-II-Plus przed G6b” w prerejestracji; poprawić zdanie D-N8a | ~1 h | **nowe** (pozycje ujawnione osobno, sprzeczność nowa) |
| **C-11** | D | niepełna lista P11 | G1-13 `rej:49` (Hirose 2021 §4.1–4.3 — wyniki na NHB; Klein, Hutter 2019 §4.3 — na FCNet); G2-D7 `g2:134-139` (te prace wykluczone z tabeli par); F-6 `g0-options:69-72` (liczby wag na 3 zbiorach JAHS) → `rej:179`, R2-D7 `rej:495` | Projekt (G1-13, oczekiwanie „graf f2 JAHS pusty”, „zysk JAHS = 0”) korzysta z wyników z instancji docelowych spoza P11. F-6 wynika z definicji f2 (F-5), więc wpływ zerowy [WNIOSEK]. Fronty IGD+ / granice HV v005 z pełnych tablic celów też nie są w P11 | Lista „zamknięta” niekompletna | Dopisać do P11: (8) literatura z wynikami na NHB / FCNet w G1-13; (9) F-6 jako własność definicji; zdanie o frontach v005 jako infrastrukturze miary | ~1 h | **nowe** |
| **C-12** | D | powtórne użycie seedów | EX2 `rej:335`, EX3 `rej:522`, EX4 `rej:695, 699`; karta §13 pyt. 2 `:182`; G1-V3 `rej:135` | Po b-1 EX2 (b = 100) i EX4 (b = 350) mają te same ramiona (V0, KG, KG-losowy), q ∈ {10, 30}, instancje i seedy 31–60. EX3 to V0 przy b = 100 na tych seedach. Przy determinizmie i własności prefiksu (G1-V3) runy EX2 i EX3 = prefiksy runów EX4. „Runów EX2 ani EX3 nie używamy ponownie” jest formalnie prawdą, ale dane są te same [WNIOSEK] | Nie wyciek (źródła NB201). Trzy pomiary projektowe nie są niezależne; 540 runów zbędnych [RACHUNEK: 480 + 60] | Zapisać wprost; albo liczyć EX2 i EX3 z prefiksów EX4, albo rozdzielić podpule seedów, jeśli niezależność ma znaczenie | decyzja | **nowe** |
| **C-13** | D | to samo powtórzenie do dwóch celów | G2-D2a `g2:49` | W D-G15 wzorzec to graf ze średniej po seedach (777, 888), a porównywany graf liczony jest z 777. Wzorzec zawiera porównywane powtórzenie, więc Jaccard jest zawyżony [WNIOSEK] | Walidacja filtra optymistyczna | Ujawnić; obok porównanie z grafem samego 888 | minuty | **nowe** |
| **C-14** | D (pytanie) | te same runy jako cel i komparator | G1-V1 `rej:133`; G1-V2 `rej:134`; R2-D6 `rej:486` | Cele miary = mediany kanonicznego P3 z runów 62–91 (v005; II-Plus N-5). Jeśli porównania „z kanonicznym P3 na 30 rekordach v005” używają miary D-G12 z tych samych runów, wynik P3 jest zdeterminowany konstrukcją (mediana) | Opisowe porównania z P3 bez treści | Pytanie P-6: jaką miarą porównujemy z P3; przy D-G12 — zdanie w prerejestracji | — | **nowe** |
| **C-15** | D | kolizje run rootów i plików | `run_pipeline.py:1176, 1264, 346-353`; `v005.yaml:6-7`; `plan:35`; `run_experiment_v006.py:47` | Domyślny run root = `results/runs/<commit>`. Drugi plan na tym samym commicie jest odrzucany (zmiana `plan_hash`), więc kolizja kończy się błędem, nie danymi. Plany v006 (selekcja, EX, N-5 przed G6b i reszta N-5 w G7, główny) powstają na różnych commitach, czyli w różnych run rootach. Prerejestracja ma powiedzieć, „jak łączone run rooty”. `results/v006/base/` leży poza run rootem i można go nadpisać | Ryzyko pomieszania wersji baz i N-5 | Konwencja nazw `--run-root` per pozycja (`<commit>-ex1` itd.); baza w katalogu z hashem G6b; tylko do odczytu po G6b | ~1 h | częściowo (`plan:35`) |
| **C-16** | D | seedy losowości | G1-O5 `rej:100`, G1-V18 `rej:150`, A5 `rej:282`, SP2 `rej:422` | Seed strumienia list kontekstów (NB201, JAHS, G1-15, A5) nie jest zapisany; `CLAUDE.md` §2 wymaga seeda. Seedy treningów G1-15 (1, 2) mają te same numery co seedy selekcji (inna dziedzina RNG, kolizja tylko nazw) | Odtwarzalność bazy; rozłączność A5 ↔ baza (W A5) niesprawdzalna | Zapisać seed i generator list kontekstów w G6a; inne nazwy seedów treningów (np. `train_seed`) | minuty | **nowe** |
| **C-17** | D | hash | R2-D4 `rej:458` | Wartości c (NB201 przed G6a; FCNet po G6a) nie są wymienione w hashu G6a ani G6b. Działają przez bazy | Ślad parametru metody | Dopisać c (i σ) do G6b, a c NB201 — do G6a, jeśli EX2 / EX4 używają filtra | minuty | **nowe** |
| **C-18** | D (pytanie) | seedy | `plan:90`; `CLAUDE.md` „Bieżąca wersja” | Q-3 na 9 przestrzeniach v005 biegnie na seedach 62–91. „Bieżąca wersja” wymienia wyjątek 62–91 tylko dla II-Plus. Wariant z bramką nie był uruchamiany, więc reguła „seedy testowe nie były wcześniej uruchamiane” jest spełniona [WNIOSEK] | Spójność `CLAUDE.md` z planem | Pytanie P-7 | — | **nowe** |

**Druga kontrola znalezisk W** (pełny wpis, łańcuch zmian, kod):
- C-01: G1-V5 (`rej:137`) i W-G10 (karta `:148`) wymagają bazy bez T. `selection_config` (`arms.py:229-242`) zwraca poprawne
  `sources`, ale nic ich nie przekazuje do runu: `run_single_v006` przyjmuje tylko `instance` (`:201-202`). Zmiany:
  I2-12 (`g4:100`, `:188`) odkłada plik per fold; po tej odpowiedzi nie ma zmiany w kodzie. Potwierdzone skryptem.
- C-02: Q-G4b-2 (`interfejsy:377-382`) przyjmuje osobny moduł, a `v006.yaml` już zawiera `v006_oracle_kg`. Potwierdzone
  skryptem: ta sama ścieżka; zapis bazy z `source = target` jest odrzucany.
- C-03: przeszukanie kodu i testów (zał. A, kom. 3–4). W `COVERAGE_*` nie ma W z A4, A10, A11, EX4.
- C-04: Plan (b-1) `rej:684` wymienia A11 wśród zmienianych. Tabela A11 (`rej:354-361`) nie ma przekreśleń.
- C-05: G2-D2a i G2-D2b po zmianie b-1 (`g2:68, 81`) mówią „top q\*”; karta §8 (`:99-101`) i `plan:25` umieszczają je
  przed G6a. Brak późniejszej zmiany.
- C-06: N-4 W (`rej:414`) i `plan:33` / `interfejsy:385` — bez późniejszych zmian.
- C-07: R2-D4 (`rej:458`) bez zmian po b-1 („nie zmienia się”, `rej:684`). D-G13 karta `:73`.
- C-08: D-G4b (karta `:201`) wybiera „pierwsze źródło” jako [MÓJ WNIOSEK: reguła wyboru]; `g4:191` to tylko obserwacja.

## 4. Graf kolejności etapów z blokadami

`✔` istnieje [SPR]; `✘` nie istnieje [SPR: przeszukanie]; `?` nieokreślone. Strzałka = „wymaga”.

```
PRZED G6a (R2-D4 pkt 1)
 P0  strażniki i manifesty EX / A4 / A10 / SP2 / N-4 / A5 ............ ✘  (C-03)  ── blokuje wszystko niżej
 P1  configs źródeł NB201 (I2-16) ....................................... ✘  (`run_experiment_v006.py:60`)
 P2  fronty IGD+ i granice HV źródeł NB201 ............................. ✘  ← P1
 P3  cele NB201: kanoniczne P3, 182–211, b = 350 ....................... ✘  ← P1, P2, P0
 P4  lista kontekstów + seed ............................................ ✘ / ?  (C-16)
 P5  skrypt pomiaru D / N + kalibracja c NB201 ......................... ✘  ← P4  (funkcje `graph.py` ✔)
 P6  kalibracja n (G1-V15) ............................................. ✘  ← P5
 P7  A5 (8 treningów GPU) → SP2 → n ................................... ✘  ← P4, P0;  `budget_gpu_h` ✔ (R3-V)
 P8  EX2, EX3, EX4 (b_class = b-1 ✔ 2026-11-24) ........................ ✘  ← P3, P5/P6 (baza z kalibracji), P0  (C-12)
 P9  R2-D18 (zgodność grafu f2 NB201) .................................. ✘  ← P5
 P10 D-G15 / D-G16 ...................................................... ✘  ← q* (krok 4!)  SPRZECZNOŚĆ (C-05)
 P11 N-4 (II-Plus, 31–33) ............................................... ✘  ← plan N-5 ✘ (C-06), adapter II-Plus ✔, P0
 P12 cele 9 przestrzeni z rekordów v005 → hash ......................... ✘  (C-07; rekordy `runs/c674c91e` ✔)
G6a  hash: kod, procedury, siatki, reguła q*, seedy, analizy, n, Y, cele NB201 (+ P12), log EX2/EX4, b_class
      EX5 (w G6a) — lista ramion po b-1 ? (C-04)
PO G6a
 S1  treningi G1-15 (RunPod) → baza NHB / II-Plus ..................... ← n (G6a)
 S2  bazy JAHS, FCNet, NB201 (+ c FCNet per fold) ...................... ← G6a (A4), P5;  C-08, C-09
 S3  pliki sił per fold (T, S) .......................................... ✘  (C-01)  ── blokuje S4
 S4  EX1: q*, q_r* (KG / KG-losowy, b = 350, 1–30) ...................... ← S2, S3, P3, P12, `v006-selection.yaml` ✘, A11 po b-1 (C-04)
 S5  transfer_q → q dla NHB / II-Plus .................................. ← S4 (NB201), S1
 S6  [D-G15 / D-G16, jeśli wariant (a) z C-05] ......................... ← S4
 S7  EX6 (JAHS, 31–32) .................................................. ← S4, S2
 S8  N-5 część 1: kanoniczne P3 na II-Plus → cele II-Plus .............. ← plan N-5 ✘, granice HV ✔ (D-N8a), osobny run root (C-15)
 S9  kappa (autor + promotor) ........................................... ← S1, S2 (kolumny D, N), literatura ✔
G6b  hash: bazy, q*, q_r*, q_transfer, plateau, cele II-Plus (+ c, C-17); zawiera hash G6a
PO G6b
 T1  moduł p3net.v006.oracle + bazy oracle .............................. ✘  (C-02)  ── blokuje ramię oracle w G7
 T2  G7: checks (karty v006 ✔ I2-19/I2-20, determinizm NHB-II seed 1) → main 4 620 → N-5 reszta, Q-3
 T3  P4 (122–151), G1-L5R (po G7), G8
```

Ścieżka krytyczna do G6a: P0 → P1 → P2 → P3 → P8, z gałęzią P4 → P5 → P6 i P7. Do G6b dochodzi S3 → S4.

## 5. Pytania do autora

- **P-1 (C-05).** Zakładam, że D-G15 i D-G16 mają mierzyć krawędzie przy q\* foldu, więc biegną po EX1, a przed G6b
  (interpretacja zapisana w G6a). Czy tak, czy wolisz wersję przed G6a ze stałym q ∈ {10, 30}?
- **P-2 (C-08).** Czy c dla foldu zagnieżdżonego (T, S) ma pochodzić ze źródeł \ {S, T}? Dla NB201 to niemożliwe. Czy
  wtedy przyjmujemy c z S i ujawniamy to w prerejestracji?
- **P-3 (C-09).** NB201 ma dwa c (kalibracja na cifar100 i na ImageNet16-120). Które c filtruje D którego źródła w bazie
  `cifar10-valid`? Które c dostaje NHB / II-Plus (`c_from`)? Czy kalibracja n (G1-V15) i bazy EX2 / EX4 liczą D
  z filtrem B?
- **P-4 (C-04).** Jaka jest tabela A11 po b-1: ramiona i b dla EX1, EX5, EX6 (np. EX5 = 7 ramion + MO-LS, EX6 = 7 bez
  oracle)?
- **P-5 (C-12).** Czy EX2 i EX3 mają być liczone z prefiksów runów EX4 (oszczędność 540 runów), czy na rozłącznych
  podpulach seedów?
- **P-6 (C-14).** Jaką miarą porównujemy ramiona G z kanonicznym P3 (rekordy v005, N-5)? Przy D-G12 cele pochodzą
  z tych samych runów P3.
- **P-7 (C-18).** Czy Q-3 na 9 przestrzeniach na seedach 62–91 ma być dopisany do „Bieżącej wersji” w `CLAUDE.md` jako
  jawny wyjątek?

## 6. Rozliczenie pokrycia

| Pozycja | Sprawdzone bez uwag | Ze znaleziskiem | Niesprawdzone (powód) |
|---|---|---|---|
| Z1 pochodzenie | D, N, σ, k, transfer_q, grafy ramion, krawędź z definicji, Y, m / O1 / 0,2775, n | c (C-08, C-09, C-17), q\* w potoku (C-01), cele (C-07, C-14), oracle (C-02), konteksty (C-16) | czy surogaty JAHS są osobne per zbiór (NIESPRAWDZONE; kodu substratu JAHS nie czytałem) |
| Z2 strażniki | `SOURCE_ONLY_GUARD` z odmową domyślną i listą „Wykluczone wszędzie” (`analysis.py:23-48`); `nb201_source` odmawia `cifar10` / `cifar10-valid` i seedów spoza (777, 888) (`:42-53`); `base_sources` (`arms.py:64-73`); `selection_config` wyklucza T i S; `v006.yaml` bez instancji źródłowych (W-C4) | C-01, C-02, C-03 | treść testów W-B7 / W-G17 (czytałem tylko COVERAGE i grep) |
| Z3 ujawnienia | P11 (1)–(7) wobec plan:11, G1-V2, G1-V3, G1-V10, G1-V19, G0-6 | C-04, C-10, C-11 | — |
| Z4 seedy i powtórzenia | rozłączność pul; NB201 777 / 888; FCNet A / B po poprawce D-G4b (`graph.py:51`); NHB 1 / 2; JAHS N = 0; strumień seed + 10⁶ | C-12, C-13, C-14, C-16, C-18 | czy v005 FCNet / NB201 na celach używa średniej z powtórzeń (nieistotne dla wycieku, inne zbiory) |
| Z5 foldy | rotacja `rej:173-186` = `arms.py:64-73`; 20 konfiguracji EX1 | C-01, C-08, C-09 | — |
| Z6 kolejność | R2-D4 pkt 1–8 w całości (§4) | C-05, C-06, C-07, C-03 | koszt kroków (poza zakresem 3C) |
| Z7 ścieżki | nazwy plików bazy celów rozłączne (10 instancji); run root odrzuca zmianę planu (`run_pipeline.py:346-353`) | C-01, C-02, C-15 | — |
| Z8 liczności | 4 620, 7 200, 20 foldów [RACHUNEK] | — | — |
| Poza zakresem (3A / 3B) | — | — | miara TOST przy horyzoncie 100 (`measures.py` ma tylko 350 / 351); test (B), FWER; mechanizm eLyMPuS; bramka Q |

## 6a. Samoweryfikacja: 3 zarzuty wobec tej recenzji

1. *„C-01 to nie błąd, bo `v006-selection.yaml` jeszcze nie istnieje.”* Zgoda, że błąd jest utajony; dlatego waga to W,
   a nie K. Strażnik z zasady go nie wykryje: plik ma `target = S`, a S nie jest celem foldu T. Dlatego poprawka musi
   zmienić format pliku, nie tylko konfigurację.
2. *„C-03 to po prostu G6a, które jeszcze się nie zaczęło.”* Karta §10 i plan G4 mówią, że W rejestru obowiązują
   i mają test. Plan G4 wymienia jako odroczone tylko I2-16 i `v006-selection.yaml`. Brak strażników etapu nie jest
   nigdzie zapisany, a pierwszy job R2-D4 pkt 1 można by uruchomić już teraz.
3. *„C-12 / C-13 to kosmetyka.”* Tak: żadne z nich nie łamie zakazu wycieku. Zostawiam je jako D, bo dotyczą listy
   kontrolnej nr 1 i są tanie do opisania przed zamrożeniem.

## 7. Ograniczenia recenzji

- Nie czytałem w całości aneksów `validation-fixes-4*` (tylko ad5 §4.4–§5) ani plików backup. Łańcuch zmian sprawdzałem
  przez wpisy rejestru, kartę §14 i `g4`.
- Nie czytałem `elympus.py`, `gate.py`, `pairs.py`, `_nhb2plus_server.py`, `run_pipeline_v006.py` w całości. Sprawdzałem
  tylko ścieżki danych (grep).
- Treści testów nie oceniałem (część A / B); pokrycie W wnioskuję z `COVERAGE_*.md` i grep.
- C-01 i C-02 pokazałem na atrapach plików w katalogu tymczasowym, nie na prawdziwych bazach (te jeszcze nie istnieją).

## Załącznik A — komendy

1. `grep -n "^#\|^\*\*" notes/plans/v006/g1/v006-g1-decisions.md` — indeks rejestru.
2. `sed -n 405,470p notes/plans/v006/g1/v006-g1-validation-fixes-4-addendum-5.md` — zmiany po b-1.
3. `grep -rn "EX[1-6]\|A11\|\"item\"\|fold_target\|b_class\|G6a\|G6b" --include=*.py lib/src/p3net/v006
   experiments/scripts/*v006* experiments/methods/v006_adapter.py experiments/substrates/v006_substrates.py` → tylko
   `EX4_CLASSES` w `analysis.py` i komentarz `OPEN I2-16`.
4. `grep -rln "A11\|EX1\|EX6\|A10\|SP2\|N-4" lib/tests/v006 experiments/tests/v006` → tylko EX4 w testach W-G16.
5. `ls implementation/experiments/results/{,reference_fronts,runs,benchmark_tables}` — tylko nazwy.
6. `grep -n "run-root\|RUNS_DIR\|plan_hash" implementation/experiments/scripts/run_pipeline.py`.

## Załącznik B — skrypt `review/scripts/review3c_paths.py`

Uruchomienie: `implementation/experiments/.venv/Scripts/python.exe notes/plans/v006/review/scripts/review3c_paths.py`.
Nie czyta danych benchmarków; zapisuje atrapy plików sił w katalogu tymczasowym. Wynik (skrót):

```
fold T=JAHS-Bench-201/cifar10, S=JAHS-Bench-201/colorectal
  fold needs sources    : ['JAHS-Bench-201/fashion']
  run_single_v006 opens : JAHS-Bench-201__colorectal.json -> sources = ('JAHS-Bench-201/cifar10', 'JAHS-Bench-201/fashion')
  fold target T in file?: True
  load_base_strengths(target=S) on main base of S: ACCEPTED (guard does not know T)
fold T=FCNet/protein, S=FCNet/slice   -> T in file: True; ACCEPTED
fold T=NB201/cifar10-valid, S=NB201/cifar100 -> no main base of S (file missing -> error)
oracle-KG -> same path as KG; oracle base (source = target) refused by save_base_strengths
calibration_plan: NB201 2 entries for one target; FCNet calibrate_on = slice (T = protein), protein (T = slice, naval,
parkinsons); NHB / II-Plus c_from = "NB201/cifar10-valid"
```
