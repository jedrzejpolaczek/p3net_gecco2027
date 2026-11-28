# v006 — recenzja 3B: zależności decyzji, interakcje, łańcuchy skutków

Recenzent niezależny (Claude, sesja 2026-11-28). Zakres: jak decyzje od siebie zależą, jakie skutki dają razem, co się
dzieje, gdy któraś jest błędna. Nie czytano `v006-review-3A.md` ani `-3C.md`. Nic poza tym plikiem i
`review/scripts/r3b_censoring_toy.py` nie zostało zmienione; nic nie commitowano.

Oznaczenia: [SPR] sprawdzone w pliku · NIESPRAWDZONE · [WNIOSEK] mój wniosek · [SZACUNEK] · [RACHUNEK] · „źródło wtórne”.
Skróty: `rej` = `notes/plans/v006/g1/v006-g1-decisions.md`, `g2` = `notes/plans/v006/g2/v006-g2-decisions.md`,
`karta` = `v006-sources/elympus-domain-graph.md`, `int` = `g3/v006-interfaces.md`, `plan` = `v006-plan.md`,
`ad5` = `g1/v006-g1-validation-fixes-4-addendum-5.md`, `f3`/`f4` = `g1/v006-g1-validation-fixes-3.md` / `-4.md`.
Kod: `lib` = `implementation/lib/src/p3net/v006/`, `exp` = `implementation/experiments/`.

---

## 1. Podsumowanie

**Gotowość do G6a: nie.** **Gotowość do G6b: nie.** Projekt jest gęsto udokumentowany i większość warstw (karta ↔
interfejs ↔ kod ↔ test ↔ claim) jest zgodna, ale w jednym miejscu o największym wpływie na pytanie badawcze warstwy się
rozjechały, a kilka elementów potrzebnych w G6a nie istnieje jeszcze w kodzie.

**Trzy największe ryzyka**

1. **R3B-01 (krytyczne, nowe).** Kod, test, interfejs i własność W-G12 robią z ramienia KG-losowy **kopię KG**, gdy
   q_r\* = q\*. Rejestr R2-D20 mówi coś innego: przy q_r\* = q\* identyczne są **dwa ramiona losowe** (losowy(q_r\*)
   i „losowa” z G1-V7 przy q\*), a nie KG i losowy. Skutek: tam, gdzie q_r\* = q\* (na syntetyku 9/16 krajobrazów, `f3:588`),
   H2′ porównuje KG z samym sobą. Ta warstwa wypada wtedy z testu, a gdy dotyczy wszystkich warstw, H2′ daje p = 1
   i zdanie §9 wiersz 2, choć kontroli treści grafu w ogóle nie było. Zdegenerowane są też kontrasty KG–KG-losowy
   w EX2 i s^los w EX4 (tam q jest wspólne, więc zawsze).
2. **R3B-03 / R3B-04 (ważne).** Przed G6a muszą istnieć i być przetestowane: test (B), TOST, Y, reguła mocy EX4, miara
   z horyzontem 100 (brak celu = 101), strażnik manifestu EX1–EX6 i `v006-selection.yaml`. W `lib` jest tylko miara
   z horyzontem 350 (`measures.py:14-17`), a testu (B) nie ma poza skryptem syntetycznym `g2/calc/h1p_power.py`.
   Zamknięta lista wyjątków A11 nie została przepisana pod plan (b-1): EX1 ma tam nadal NKG i b = 100
   (`rej:356`). Odwołanie „wg planu (b-1)” nie jest listą.
3. **R3B-02 (ważne).** Rachunek MDE dla H1′ (G2-D13) zakłada jedną zmienną z cenzurą 10,8 %, przeniesioną z modelu
   pod horyzont 100. Miara D-G12 ma trzeci składnik z celem @350 = mediana kanonicznego P3 po 350 ewaluacjach. Z samej
   definicji mediany ten składnik jest ocenzurowany w ok. połowie runów ramienia równego P3, a w większej części runów
   ramienia wolniejszego. W modelu zabawkowym wyszło 47–89 % [RACHUNEK]. Raportowane MDE nie opisuje więc miary, na
   której stoi H1′.

---

## 2. Tabela znalezisk

Wagi wg promptu: krytyczne = zmienia odpowiedź na pytanie badawcze albo łamie zakaz wycieku; ważne = zmiana decyzji
lub kodu przed G6b; drobne = tylko opis.

| ID | Waga | Typ | Miejsce | Dowód | Skutek | Rekomendacja | Koszt poprawki | Nowe / ujawnione |
|---|---|---|---|---|---|---|---|---|
| **R3B-01** | **krytyczne** | FAKT + WNIOSEK | `int:107`; `karta:150` (W-G12); `lib/arms.py:137-138`; test `lib/tests/v006/level1/test_arms.py:239-246`; claim C-V17 (`v006-claims.md:59`) | `rej:569` [SPR]: „Komparator H2 = ramię losowy(q_r\*). »Losowa« z G1-V7 przy q\* zostaje opisowo. Gdy q_r\* = q\*, **oba ramiona** są identyczne”. Źródło zdania, `f3:596-597` i `f4:694-695` [SPR]: „Gdy q_r\* = q\*, **oba ramiona losowe** są identyczne przy tym samym strumieniu”. Kod: `if q_r_star == q_star: return kg` (`arms.py:137-138`) [SPR]. Test: „konfiguracja KG-losowego = konfiguracja KG” (`test_arms.py:239-246`) [SPR]. Claim C-V17: „KG-random uses a uniformly random graph with the edge count of q_r\*” — przy q_r\* = q\* kod temu przeczy | H2′ w warstwach z q_r\* = q\* = KG vs KG: Φ_i = 0, δ_k = 0, V_k = 0 (A1 kroki 1–2) [RACHUNEK], więc warstwa nie wnosi informacji. Gdy dotyczy wszystkich warstw: SE = 0, T = 0, p = 1, zdanie §9 wiersz 2 („nie wykazano, że decyduje treść grafu”). Kontrola treść ↔ obecność krawędzi (`karta:113`) znika. NHB i II-Plus dziedziczą równość przez `transfer_q` (te same liczności P⁺, `graph.py:356-371`). EX2: kontrast KG–KG-losowy przy wspólnym q zawsze zdegenerowany; EX4: s^los = s | Zmienić W-G12, `int:107`, `arms.py:137-138`, test (autor testów) i C-V17: KG-losowy zawsze losuje k(q_r\*) krawędzi; zdanie R2-D20 o „liczone raz” przy b-1 nie ma przedmiotu (ramienia „losowa przy q\*” nie ma w Plan (b-1), `rej:678`). Decyzja autora przez AskUserQuestion (pyt. P1) | kod: minuty; runda autora testów; bez kosztu runów (runy jeszcze nie ruszyły) | **nowe** |
| **R3B-02** | ważne | FAKT + RACHUNEK | `g2:215-233` (G2-D13), `g2/calc/h1p_power.py:9, 23` | Skrypt: „Assumption carried from A1 model: CENS = 0.108 … not re-estimated for horizon 350” [SPR]. Model ma jedną zmienną 1..350. D-G12: średnia trzech budżetów, cel @350 = mediana P3 po 350 ewaluacjach (`karta:72`). Model zabawkowy `review/scripts/r3b_censoring_toy.py` (seed 20261128, < 2 s): składnik @350 ocenzurowany w **0,47–0,89** runów, wszystkie trzy w 0,00–0,07, pary z remisem ≤ 0,007 [RACHUNEK, model nasz, bez źródła] | MDE 0,024–0,098 (`karta:86`) i ich tekst w prerejestracji dotyczą innej miary. Kierunek błędu MDE: NIESPRAWDZONE. Przełożenie MDE na ewaluacje jest otwarte (`g2:231-232`), więc „najmniejszy efekt, który ma znaczenie” (`CLAUDE.md` §3) nie jest wyrażony w surowej wielkości | Policzyć MDE na modelu z trzema celami i medianą referencji (syntetycznie) przed G6a; podać MDE także w ewaluacjach | CPU syntetyczne, rząd godzin (G2-D13 trwało ~5 h, `g2:233`); start na „uruchom” | **nowe** (CENS ujawnione w docstringu, niezgodność z D-G12 nie) |
| **R3B-03** | ważne | FAKT | `lib/measures.py:14-17, 49-51`; `lib/analysis.py` (cały plik); brak modułu testu (B) | `measures.py` zna tylko HORIZON = 350, MISSING = 351 i cele {100, 200, 350} [SPR]. Rejestr potrzebuje przed G6a miary z horyzontem 100 (EX2: `rej:335`; EX3/Y: `rej:522`; TOST: `karta:84`). Test (B) z A1 (`rej:214-224`) i TOST (`rej:378-385`) są tylko w syntetycznym `g2/calc/h1p_power.py`. Grep `studentized\|permutac` w `lib`, `exp/scripts/*v006*`: 0 trafień [SPR]. Listy odroczeń w `plan:33` wymieniają I2-16, `v006-selection.yaml`, `v006-nhb2plus-baselines.yaml`, `p3net.v006.oracle`, ale nie skrypty analiz | G6a hashuje „analizy” (R2-D4, `rej:458`), a EX5 ma sprawdzić skrypty analiz na pilotażu (`rej:360`, Z-4). Bez kodu i testów W (Z-1, Z-6) G6a nie może się zamknąć. EX2 i EX3 (przed G6a) nie mają miary | Dopisać do planu G4 rundę: interfejs analiz (test (B), TOST + B̄/M1, Y, moc EX4, A10 θ, miara h = 100), W, autor testów, implementacja | 1–2 dni + runda testów | **nowe** (luka w listach odroczeń) |
| **R3B-04** | ważne | FAKT | `rej:352-371` (A11); `karta:105`; `ad5:398-401`; `karta:179-183` | Tabela A11 po b-1 bez zmian: EX1 „NKG-zamknięty, graf losowy … b = 100 … ≤ 7 200” (`rej:356`), EX2 „8 konfiguracji, 480”, EX5 „12 ramion”, EX6 „10 ramion” [SPR]. Plan (b-1) wymienia A11 wśród zmienianych (`rej:684`), karta odsyła „wg planu (b-1)” (`karta:105`). Selekcja przy b-1: KG i KG-losowy, b = 350 (`ad5:398`, `arms.py:229-242`) | `CLAUDE.md` „Przed G6b” wymaga **zamkniętej listy**; strażnik („odmawia ramienia, instancji, seeda lub układu spoza pozycji”, `rej:370`) zbudowany z dzisiejszej tabeli odrzuci EX1 przy b-1, a zbudowany „po swojemu” będzie decyzją w cieniu. EX2 po b-1 (`karta:182-183`, zatwierdzone) nie ma liczby runów | Przepisać tabelę A11 pod b-1 (ramiona, b, liczby runów: EX1 = 20 konfiguracji × 6 q × 30 × 2 = 7 200 przy b = 350; EX2 = 2 × 30 × 5 = 300; EX5, EX6 bez NKG i oracle) jako decyzję autora | ~1 h | częściowo ujawnione (odwołanie „wg planu (b-1)”); brak listy — **nowe** |
| **R3B-05** | ważne | FAKT | `exp/scripts/run_experiment_v006.py:175-183`; `exp/configs/methods/v006_oracle_kg.yaml`; `lib/arms.py:134-135`; `lib/graph.py:286` (`load_base_strengths`) | Wszystkie ramiona z grafem, także oracle-KG, czytają ten sam plik `base_strengths_path(instance)`, a `arm_config` daje oracle-KG ten sam graf co KG (`arms.py:134-135`) [SPR]. `load_base_strengths` odrzuca źródło = cel (`int:396-397, 419-423`, I-B4/I-B6), czyli właśnie bazę oracle | Uruchomiony dziś potok policzy oracle-KG = KG bez błędu (600 z 4 620 runów, C-V39). Ramię-miarka G1-O10 (strata transferu) dałoby z konstrukcji „zero straty” | Strażnik w `run_single_v006`: oracle-KG bez pliku z `p3net.v006.oracle` → `ValueError`; test W | minuty + test | moduł oracle odroczony jawnie (`plan:33`, `int:377-383`); **brak strażnika — nowe** |
| **R3B-06** | ważne | FAKT | `rej:569` vs `rej:678`, `karta:81` (D-G14), `ad5:410-411`, `g2:224-226` | R2-D20: „Na II-Plus H2 nie obowiązuje” [SPR] (z czasów NKG, R2-D3). Plan (b-1) daje KG-losowego na II-Plus (`rej:678`), D-G14 nie podaje K dla H2′ (`karta:81`), a FWER H2′ w G2-D13 policzono przy K = 10 (`g2:219`) | Liczba warstw H2′ (9 czy 10) nie jest ustalona przed danymi (`CLAUDE.md` §3); wynik H2′ może zależeć od tego, czy warstwa z krawędzią z definicji (R3-N6) wchodzi | Decyzja autora: K dla H2′; poprawka R2-D20 jako nowy wpis (nie przepisanie) | minuty | **nowe** |
| R3B-07 | drobne | FAKT | `karta:113`, `karta:120`; `lib/analysis.py:93-95` | §9: „H2′ (graf losowy o gęstości z q_r\*) oddziela treść od gęstości”; wiersz 3: „graf losowy **o tej samej gęstości**” [SPR]. Przy q_r\* ≠ q\* gęstości się różnią (R2-D20: osobna selekcja; `f3:592`: „H2 porównuje różne gęstości”) | Zdanie w prerejestracji i w tekście mówi więcej, niż mierzy test | Wiersz 3: „graf losowy z gęstością dobraną tą samą procedurą”; wstęp §9 analogicznie | minuty | ryzyko ujawnione w `f3:592`, zdanie §9 — **nowe** |
| R3B-08 | drobne | FAKT | `karta:73` (D-G13); `rej:308` (A8-I) | D-G13 wymienia cele tylko dla źródeł NB201 i II-Plus. Cele @100 / @200 / @350 dla 9 przestrzeni v005 (ramiona główne) i dla źródeł JAHS / FCNet w selekcji (D-G8 używa miary D-G12) wynikają tylko pośrednio z G1-V2 i `ad5:427` („R2-D6, A8-I: cele @200 i @350”); treść A8-I mówi o @50–@100 | Selekcja na źródłach JAHS / FCNet potrzebuje celów z rekordów `c674c91e` — zależność niezapisana wprost (lista P11 obejmuje rekordy jako stałe, `rej:85`) | Dopisać do D-G13: cele 9 przestrzeni v005 i źródeł selekcji z rekordów `c674c91e` (62–91), b = 100 / 200 / 350 | minuty | **nowe** (opis) |
| R3B-09 | drobne | OCENA | `rej:697` (EX4), `rej:676`, `karta:83` | Klasa mocy EX4 decyduje o tym, czy H1′ jest potwierdzająca, a liczy się ją tylko na 2 źródłach NB201, przy q ∈ {10, 30} zamiast q\*, z T_q z pilotażu | Ekstrapolacja z jednej rodziny na 10 warstw (JAHS 3, FCNet 4) — założenie niezapisane jako założenie | Zdanie w prerejestracji: EX4 zakłada, że efekt na źródłach NB201 przy q ∈ {10, 30} reprezentuje 10 warstw | minuty | **nowe** (opis) |
| R3B-10 | drobne | OCENA | `rej:233-237` (A1, zakres FWER) | FWER (B) sprawdzono przy wspólnym σ we wszystkich warstwach; „We did not check strata with different σ” [SPR] | H1′ łączy NB201, JAHS, FCNet, NHB, II-Plus — różne σ między warstwami to przypadek typowy, nie skrajny [WNIOSEK] | Jedna konfiguracja syntetyczna z różnym σ per warstwa przed G6a albo zdanie w Limitations już teraz | CPU syntetyczne | ograniczenie ujawnione; ocena typowości — nowe |

**Druga kontrola znalezisk krytycznych i ważnych**

- **R3B-01.** Przeczytany pełny wpis R2-D20 (`rej:565-572`) i jego pochodzenie: `f3:585-598` (opcja (a), algorytm),
  `f4:688-698` (wersja końcowa), `ad5:216` (D20 ↔ L5, L6: „oba ramiona losowe są tym samym runem”). We wszystkich
  trzech „oba ramiona” to dwa ramiona losowe. Druga metoda: kod `arms.py:136-142` i test `test_arms.py:239-246` czytają
  regułę jako KG = losowy. Rachunek z A1 kroki 1–2 przy a_i = b_i: U_i = −W_i, więc Φ_i = 0 i V_k = 0; C = 0
  z antysymetrii [RACHUNEK]. Przy b-1 ramienia „losowa przy q\*” nie ma (`rej:678`), więc zdanie R2-D20 straciło
  przedmiot i zostało odczytane inaczej. Sprawdziłem, czy ktoś to rozstrzygał: `g3/v006-test-answers.md` Q1-06,
  `g4/v006-g4-answers.md` I2-12 — nie dotyczą tej reguły [SPR, grep `R2-D20\|q_r`].
- **R3B-02.** Pełny wpis G2-D13 (`g2:208-234`), docstring i stałe skryptu (`h1p_power.py:1-30`). Druga metoda: model
  zabawkowy (wyżej), w którym cel @350 = mediana referencji z 30 runów. Ograniczenie: model trajektorii jest mój, bez
  źródła, i nie liczy MDE.
- **R3B-03.** Grep w `lib/src/p3net/v006`, `exp/scripts/*v006*`, `exp/methods/v006_adapter.py` (komendy w załączniku);
  lista plików `g2/calc/`. Przeczytany wiersz G4 planu (`plan:33`) z listą odroczeń.
- **R3B-04.** Przeczytany wpis A11 (`rej:348-372`), Plan (b-1) (`rej:668-687`), `ad5` §4.2–§4.4 (`ad5:394-433`).
  W kodzie nie ma strażnika EX (grep `EX1\|b_class\|"item"`: tylko etykiety w `analysis.py`) [SPR].
- **R3B-05.** Przeczytane `run_experiment_v006.py:110-200`, `v006_adapter.py:55-74`, `arms.py:127-143`.
- **R3B-06.** Przeczytane R2-D3 (`rej:445-452`), R2-D20, Plan (b-1), `ad5:427` („K = 10” dla H1′), D-G14.

---

## 3. Spis pozycji w zakresie i mapa zależności

### 3.1 Spis (ID + miejsce)

| Grupa | Pozycje (miejsce) |
|---|---|
| Hipotezy i test | Plan (b-1) `rej:668-687`; D-G14 `karta:81`; A1 `rej:210-240`; R2-D9 `rej:509-516`; T/T′, R3-T `rej:389-396, 849-859`; EX4 `rej:689-702`; TOST, M1 `rej:374-407`; R2-D10 `rej:518-525`; A9 + §9 `karta:109-129, 179`; R2-D16 `rej:767-773`; G2-D13 `g2:208-234` |
| Miara | D-G12, D-G12a `karta:72, 191`; G1-V2 `rej:134`; R3-PAR `rej:741-748`; G1-V3 `rej:135`; D-G13 `karta:73`; R2-D6 `rej:482-489`; A8-I `rej:304-311` |
| Ramiona | `karta:26-42`; G1-T3 `rej:82`; R2-D8 `rej:500-507`; R2-D15 `rej:605-612`; R2-D20 `rej:565-572`; R2-D12 `rej:538-545`; G1-V7 `rej:139`; G1-O10, A7 `rej:110, 295-302`; G2-D1 `g2:20-42`; W-G12, W-G18–W-G22 `karta:150-160`; `int:96-110`; `lib/arms.py` |
| Budżet | G1-V3; `arms.py:42`; Koszt toru G `rej:713-717`; `ad5:403-408`; N-4 `rej:409-416`; R3-V `rej:809-812`; R2-D11 `rej:527-536` |
| Seedy | G1-V11 `rej:143`; R2-D13 `rej:547-554`; A8-I, A8-II `rej:304-320`; `karta:102-103`; `CLAUDE.md` „Bieżąca wersja” |
| Baza wiedzy | G1-9, G1-10, G1-13 `rej:45-49`; G1-O7 `rej:102`; G1-V5, V6 `rej:137-138`; D-G1–D-G10 `karta:48-57`; D-G4, D-G4b `karta:51, 201`; R2-D21 `rej:574-581`; A3 `rej:254-267`; G1-O11–O13 `rej:111, 122-123`; R3-N6 `rej:788-794`; G1-15, SP2 `rej:51, 418-425`; R2-D5 `rej:473-480`; R2-D18 `rej:614-621`; D-G15, D-G16 `karta:92-93` |
| Kolejność | R2-D4 `rej:454-471`; A4, R2-P7 `rej:269-276, 623-630`; A11 `rej:348-372`; `karta:99-101` |

### 3.2 Mapa zależności (decyzja → od czego zależy → co od niej zależy)

| Decyzja | Zależy od | Od niej zależą |
|---|---|---|
| **Plan (b-1)** | b_class (U-3a, autor 2026-11-24), cytat Przewoźniczka | H1′/H2′, lista 7 ramion, miara @100/@200/@350, selekcja na KG przy b = 350, EX4, A11, §9, 4 620 runów, koszt 20–24 worker-h, C-V16, C-V39 |
| **D-G12 (miara)** | G1-V2, Plan (b-1), R3-PAR, D-G13 (cele) | H1′, H2′, selekcja q\* i q_r\* (D-G8), EX4 (s, moc), MDE (G2-D13), §9; **ukryte:** jakość celów @350 = liczba runów V0 z 351 (R3B-02) |
| **D-G13 / R2-D6 / A8-I (cele)** | rekordy `c674c91e` (9 przestrzeni; P11), runy 182–211 (źródła NB201), N-5 (II-Plus) | D-G12 w ramionach, selekcja na źródłach, EX2–EX5; **ukryte:** selekcja na JAHS/FCNet używa celów z rekordów v005 źródeł (R3B-08) |
| **D-G8 (selekcja q\*, q_r\*)** | baza per fold (D-G3–D-G6), filtr B (D-G4), cele źródeł, seedy 1–30, b = 350 | KG, słaba, zła, oracle (q\*), KG-losowy (q_r\*), `transfer_q` dla NHB/II-Plus, plik sił (`int:419-423`), hash G6b |
| **R2-D20 (q_r\*)** | D-G8, \|P⁺\| bazy (R2-D21) | H2′, EX2 (kontrast), EX4 (s^los), W-G12, C-V17; **ukryte:** gęstość grafu losowego zależy od filtra B i c, bo k = k(q_r\*, \|P⁺\|) |
| **A3 transfer_q** | q\*, q_r\* foldu NB201, liczności P⁺ źródeł NB201 | grafy NHB i II-Plus (2 z 10 warstw H1′); **ukryte:** równość q\* = q_r\* na NB201 przenosi się na NHB i II-Plus |
| **D-G4/D-G4b (filtr B, c)** | szum źródeł (777/888, A/B połówki FCNet), α = 0,05 (U-4 (1)) | D na źródłach → P⁺ → k → graf KG i gęstość KG-losowego; stop D-G4a |
| **G1-15 + SP2 (n)** | A5 (czas), `budget_gpu_h` = 168 (R3-V), n_kal (G1-V15 na NB201) | baza NHB i II-Plus; ujawnienie „n < n_kal” |
| **R3-N6 (krawędź z definicji)** | R2-D14, Hirose 2026 s. 4 | KG, KG-losowy, oracle na II-Plus; przewaga informacyjna w H1′ (1 z 10 warstw) |
| **A1 (test B)** | Konietschke i Pauly 2012 (1 warstwa), nasza adaptacja K warstw, O1 (próg 0,060) | H1′, H2′, EX2 (B̄), EX4 (V), MDE |
| **EX4 (moc)** | baza NB201 z drugiego źródła, cele A8-I, miara D-G12, V0/KG/KG-losowy przy q ∈ {10, 30} | status H1′ (potwierdzająca / eksploracyjna), prefiks zdań §9 |
| **R2-D4 (kolejność)** | A4, R2-P7, A11, SP1 | wszystko w G6a/G6b; **ukryte:** kolejność wewnątrz kroku 1 (niżej) |

### 3.3 Zależności ukryte (niezapisane wprost w żadnym wpisie)

| # | Zależność | Gdzie powinna być zapisana |
|---|---|---|
| U1 | Kolejność wewnątrz kroku 1 R2-D4: kalibracja n (G1-V15) → kalibracja c (D-G4b, NB201) → D na źródłach → baza z drugiego źródła → cele A8-I (182–211, b = 350) → dopiero EX2, EX3, EX4. Krok 1 wymienia je jako listę (`rej:459`) | R2-D4 krok 1 |
| U2 | Gęstość KG-losowego zależy od filtra B przez \|P⁺\| (R2-D20 „czyta wyłącznie \|P⁺\|”). Zmiana c zmienia więc oba ramiona H2′ | D-G4 / R2-D20 |
| U3 | q\* = q_r\* na NB201 ⇒ równość na NHB i II-Plus (te same liczności w `transfer_q`, `graph.py:366-371`) | A3 / R2-D20 |
| U4 | Selekcja na źródłach JAHS i FCNet używa celów z rekordów `c674c91e` tych źródeł (R3B-08) | D-G13, P11 |
| U5 | EX4 potrzebuje KG-losowego innego niż KG przy wspólnym q; dziś kod daje KG (R3B-01) | EX4, W-G12 |
| U6 | Oracle-KG wymaga innej ścieżki pliku sił niż KG; dziś ta sama (R3B-05) | `int` §12.1, W-H3 |
| U7 | Status potwierdzający H1′ zależy od EX4, które działa tylko na rodzinie NB201 (R3B-09) | EX4, prerejestracja |

---

## 4. Interakcje i łańcuchy skutków

### 4.1 Interakcje (skutki, których żadna decyzja nie daje osobno)

| # | Decyzje | Skutek razem | Ocena |
|---|---|---|---|
| I1 | R2-D20 (osobna selekcja q_r\*) × reguła remisu „mniejsze q” (R2-D2) × odczyt „KG-losowy = KG przy q_r\* = q\*” | Remis → mniejsze q w obu selekcjach zwiększa szansę q_r\* = q\* (obie zbiegają do q = 5 przy płaskich krzywych) [WNIOSEK], a każda równość wyłącza warstwę z H2′ | krytyczne przez R3B-01 |
| I2 | H1′ = pakiet (treść + gęstość + wyłączenie reguły „VIG pusty”, R2-D15) × H2′ jako jedyna kontrola treści | Bez działającego H2′ wynik H1′ „KG szybszy” nie odróżnia treści od wyłączenia reguły (`karta:112-113`) | wynika z R3B-01 |
| I3 | Miara @350 (D-G12) × cel = mediana kanonicznego P3 × przesłanka „V0 gorszy od P3 w 33/36” (`plan:11`) | Składnik @350 dla V0 zwykle = 351, więc efekt KG na późnym etapie runu jest obcięty, a H1′ opiera się głównie na @100 i @200 [WNIOSEK, R3B-02] | ważne |
| I4 | H1′ dwustronnie przy horyzoncie 350 × TOST przy horyzoncie 100 (karta `:84`) × selekcja q\* pod horyzont 350 | Możliwe „KG szybszy” (H1′) i „equivalent” (TOST) naraz. To nie jest sprzeczność (inne horyzonty), ale §9 dopisuje TOST „obok” bez zdania na tę kombinację | drobne; zdanie do §9 |
| I5 | K = 10 warstw × II-Plus z krawędzią z definicji (R3-N6) × q z `transfer_q` | Jedna warstwa H1′ różni się dodatkowym czynnikiem (przewaga informacyjna) i innym pochodzeniem q; efekt łączny miesza dwa mechanizmy. Ujawnione w R3-N6, ale nie jako ograniczenie interpretacji H1′ | drobne; R2-D16 (pominięcie rodziny) częściowo to pokazuje |
| I6 | EX4 przy q ∈ {10, 30} × selekcja q\* × H1′ przy q\* | Moc liczona przy innym q niż test; przy q\* poza {10, 30} klasa mocy nie opisuje testu | drobne (R3B-09) |
| I7 | FWER (B) sprawdzony przy wspólnym σ × 5 rodzin benchmarków w K = 10 | Tolerancja 0,060 nie jest wykazana dla układu, który faktycznie wystąpi | drobne (R3B-10) |
| I8 | Selekcja przy b = 350 (7 200 runów, ≈ 8,8 worker-h, `ad5:405`) × most JAHS (1 zbiór naraz, awarie v005: 360 FAIL) | 2 160 runów selekcji na JAHS [RACHUNEK: 6 konfiguracji × 6 q × 30 × 2] przechodzi przez most; awaria w selekcji = powtórka foldu i wszystkich zależnych ramion (R2-D19) | ryzyko kosztu; ujawnione w `plan:36` dla G7, nie dla EX1 |

### 4.2 Łańcuchy skutków: „co, jeśli decyzja jest błędna?”

| # | Decyzja | Jeśli błędna | Co zmienia się dalej |
|---|---|---|---|
| 1 | **R2-D20 / W-G12** (KG-losowy = KG przy q_r\* = q\*) | już błędna (R3B-01) | H2′ w części lub całości zdegenerowane → §9 wiersz 2 bez podstawy → claim „efekt zależy od treści” niesprawdzalny; EX2 i EX4 bez kontrastu losowego; po poprawce: 0 nowych runów (G7 nie ruszył), runda testów, zmiana C-V17 |
| 2 | **Plan (b-1) / b_class** | gdyby odpowiedź była (b-2) albo „tak” | wracają NKG, H1–H3 (R2-D1), 12 ramion i 6 720 runów; karta, kod (`guard_no_nkg`), claimy C-V16, C-V39, W-C6 do zmiany; klasyfikacja z ustnej notatki (`rej:925`), nie pisemnej — ryzyko ujawnione |
| 3 | **D-G12** (cele @100/@200/@350, kara 351) | np. cel @350 zbyt surowy | H1′ słabsza (I3), MDE nieaktualne (R3B-02), selekcja q\* optymalizuje inną wielkość, Y i TOST bez zmian (horyzont 100); zmiana po G6a = odstępstwo |
| 4 | **A1** (test B, K warstw) | FWER > 0,06 przy różnych σ | werdykty H1′/H2′ mniej wiarygodne; zdanie FWER w prerejestracji do korekty; MDE i EX4 (V_k) liczone tym samym wzorem |
| 5 | **D-G8** (selekcja na KG, 30 seedów, b = 350) | q\* niestabilne między foldami | grafy KG i pochodnych (słaba, zła, oracle), `transfer_q` dla NHB/II-Plus; częstsze q_r\* = q\* (I1); koszt metody (BP12) |
| 6 | **D-G4/D-G4b** (filtr B, c) | c za małe / za duże | P⁺ → k → grafy KG **i** gęstość KG-losowego (U2); stop D-G4a blokuje bazę foldu; D-G15 tylko opisowo, bez stopu (`g2:68`) |
| 7 | **A3 transfer_q = max(plateau)** | gdyby min(plateau) albo q° było trafniejsze | grafy na 2 z 10 warstw H1′ (NHB, II-Plus); KG-losowy tamże; reguła bez źródła (`rej:266`) |
| 8 | **EX4** (moc ≥ 0,8 na NB201) | klasa mocy niereprezentatywna | status H1′ (potwierdzająca ↔ eksploracyjna), prefiks każdego zdania §9; po G6a zmiana = odstępstwo |
| 9 | **R3-N6** (krawędź momentum–optymalizator) | gdyby odpowiedź na pytanie 6 była zastrzeżeniem | powrót do R2-D14; grafy II-Plus (KG, losowy, oracle), W-G18, C-V19; jedna warstwa H1′ |
| 10 | **G1-15 + SP2** (n z budżetu GPU) | n < n_kal | baza NHB/II-Plus niestabilna (Jaccard < 0,9); 2 warstwy H1′; ujawnienie wymagane przez SP2 |

---

## 5. Pięć zarzutów recenzenta GECCO

1. **„Kontrola treści grafu nie kontroluje niczego.”** Przy q_r\* = q\* KG-losowy jest KG (R3B-01). **Dziś projekt tego
   nie odpiera;** po poprawce R3B-01 odpiera (H2′ z osobno strojonym grafem losowym to uczciwe porównanie, `f3:585`).
2. **„KG jest strojony, V0 nie.”** KG ma selekcję q\* (7 200 runów), V0 nie ma parametru do strojenia. Projekt liczy
   koszt selekcji w koszcie metody (G1-V4, BP12) i stroi też KG-losowego (R2-D20). **Odpiera częściowo:** porównanie z
   kanonicznym P3 i MO-LS jest porównaniem strojonej metody z niestrojonymi (MO-LS tylko eksploracyjnie, G2-D1).
3. **„To nie transfer, tylko informacja z tej samej rodziny benchmarków.”** Bazy pochodzą z sąsiednich zbiorów tej
   samej przestrzeni, na II-Plus jest krawędź z definicji. Projekt nazywa to „przeniesioną strukturą” (G1-11), ujawnia
   przewagę (R3-N6, C-V08) i ogranicza wniosek do badanych przestrzeni (§9). **Odpiera**, o ile tytuł/abstrakt trzymają
   się A9 i §13.
4. **„Moc i błąd I rodzaju są pokazane dla innej miary niż ta, na której stoi hipoteza.”** MDE z CENS 0,108 (R3B-02),
   FWER przy wspólnym σ (R3B-10), brak MDE w ewaluacjach. **Nie odpiera** do czasu przeliczenia.
5. **„Wynik H1′ to pakiet.”** KG różni się od V0 treścią, gęstością i wyłączeniem reguły „VIG pusty” (R2-D15).
   Projekt to ujawnia i loguje udział ewaluacji z wywołań ≥ 3 (R2-D15 W). **Odpiera częściowo:** rozdział treści od
   reszty daje dopiero H2′ (zob. zarzut 1), a wyłączenia reguły od obecności krawędzi nie rozdziela żaden test.

---

## 6. Pytania do autora

- **P1 (R3B-01).** Zakładam, że R2-D20 znaczy: KG-losowy zawsze losuje k(q_r\*) krawędzi (także przy q_r\* = q\*),
  a „liczone raz” dotyczyło dwóch ramion losowych, z których przy b-1 zostało jedno. Czy tak? Jeśli tak: nowy wpis
  zastępujący R2-D20 w tej części, poprawka W-G12, `int:107`, kodu i testu (autor testów), C-V17.
- **P2 (R3B-06).** H2′: K = 10 (z II-Plus) czy K = 9? Od tego zależy zdanie R2-D20 „Na II-Plus H2 nie obowiązuje”.
- **P3 (R3B-04).** Przepisać tabelę A11 pod b-1 (EX1: KG i KG-losowy, b = 350, 7 200; EX2: 300; EX5, EX6 bez NKG)?
- **P4 (R3B-02).** Przeliczyć MDE H1′ na modelu syntetycznym z trzema celami i medianą referencji, z przełożeniem na
  ewaluacje? Koszt rzędu godzin CPU; start tylko na „uruchom”.
- **P5 (R3B-03).** Dodać rundę G4 (interfejs → W → autor testów → kod) dla analiz potrzebnych w G6a: test (B), TOST,
  Y, moc EX4, θ z A10, miara z horyzontem 100?
- **P6 (R3B-05).** Strażnik „oracle-KG bez pliku oracle → odmowa” już teraz, przed modułem `p3net.v006.oracle`?

## 7. Rozliczenie pokrycia

| Pozycja | Stan |
|---|---|
| R2-D20, W-G12, C-V17, `arms.py` KG-losowy | ze znaleziskiem (R3B-01, R3B-06) |
| D-G12, G2-D13 (MDE/FWER) | ze znaleziskiem (R3B-02) |
| A1 | ze znaleziskiem drobnym (R3B-10); wzór SE dla EX4 sprawdzony [RACHUNEK]: SE_d = √(V̄·(30/60)/10) = √(ΣV_k)/K przy K = 10, n = 60 — bez uwag |
| Miary i analizy w kodzie (`measures.py`, `analysis.py`) | ze znaleziskiem (R3B-03); jednostki: 1-based, 351, 3M całkowite — bez uwag |
| A11, Plan (b-1), EX1–EX6 | ze znaleziskiem (R3B-04); liczby runów 4 020 i 4 620 przeliczone [RACHUNEK: 7·9·60 + 4·60 = 4 020; (4·10 + 3·9)·60 + 10·60 = 4 620] — bez uwag |
| Oracle-KG (G1-O10, A7) w potoku | ze znaleziskiem (R3B-05) |
| §9, A9, §13 | ze znaleziskiem drobnym (R3B-07) |
| D-G13, A8-I, R2-D6 | ze znaleziskiem drobnym (R3B-08) |
| EX4 | ze znaleziskiem drobnym (R3B-09); formuła mocy (1,282 = z₀,₉; 1,96 dwustronnie) — bez uwag |
| Koszt selekcji przy b = 350 | bez uwag: 8,83 worker-h w `ad5:405` zgadza się z moim rachunkiem rzędu 7 worker-h z czasów `plan:36` [RACHUNEK] |
| R2-D21, A3, R2-D12 (wzory k, transfer, s_zam) | bez uwag (arytmetyka całkowita zgodna z sufitem i zaokrągleniem połówkowym) |
| Jednostki f1/f2 (II-Plus 100 − valid_acc w %; NB201 źródła i cel: `edgegpu_energy`) | bez uwag [SPR: `nashpobench2plus.md:88`, `v005/benchmarks.py:79, 113`] |
| `SOURCE_ONLY_GUARD`, „Wykluczone wszędzie” | bez uwag: `analysis.py:23-46` = `rej:186` |
| Seedy (rozłączność pul) | bez uwag dla ramion; P4 na 122–151 ⊂ seedów testowych po G6b — zgodne z R2-D13 |
| R3-N6, D-G9 na II-Plus | bez uwag w kodzie (`arms.py:91-102, 140-142`); interpretacja — I5 |
| D-G4/D-G4b, D-G15, D-G16 | sprawdzone na poziomie karty i sygnatur; kod `graph.py:108-211` niesprawdzony linia po linii |
| Bramka kwantylowa (karta Q, `gate.py`) | niesprawdzone poza kartą — poza głównym torem H1′/H2′; brak czasu |
| Tabela par (`pairs.py`) | niesprawdzone poza kartą — nie wpływa na bazę (R2-P22) |
| `elympus.py` (D-G11, D-G11a, leniwa dominacja) | niesprawdzone linia po linii; zgodność opieram na claimach C-V11–C-V14 i ich testach, których nie uruchamiałem |
| Aneksy walidacyjne `f0`–`ad7` | przeczytane tylko fragmenty cytowane wyżej |

## 8. Ograniczenia

- Nie uruchamiałem testów poziomu 1 ani potoku. Stany „✅” w claimach przyjmuję z `v006-claims.md:116-118`.
- R3B-02 opiera się na modelu zabawkowym trajektorii (mój wybór, bez źródła); nie liczy MDE, tylko udział cenzury.
- Nie czytałem w całości aneksów G1 (`f0`–`ad7`, ~12 000 linii) ani `elympus.py`, `gate.py`, `pairs.py`.
- Żadnych wartości instancji docelowych nie odczytywano.

## 9. Załącznik: komendy

```bash
# R3B-01: śledzenie reguły R2-D20 przez warstwy
grep -rn "q_r_star == q_star\|liczone raz\|computed once" notes/plans/v006 implementation/lib
sed -n 585,600p notes/plans/v006/g1/v006-g1-validation-fixes-3.md
sed -n 688,698p notes/plans/v006/g1/v006-g1-validation-fixes-4.md
sed -n 230,250p implementation/lib/tests/v006/level1/test_arms.py
# R3B-03: brak testu (B) / miary h = 100 w kodzie v006
grep -rln "studentized\|studentyz" implementation/lib/src/p3net/v006 implementation/experiments/scripts/*v006*
grep -n "HORIZON\|MISSING" implementation/lib/src/p3net/v006/measures.py
# R3B-04: strażnik EX
grep -rn "EX1\|b_class\|\"item\"" implementation/lib/src/p3net/v006 implementation/experiments/scripts
# R3B-05: ścieżka pliku sił dla oracle-KG
sed -n 110,200p implementation/experiments/scripts/run_experiment_v006.py
# R3B-02: model zabawkowy (syntetyczny, < 2 s)
implementation/experiments/.venv/Scripts/python.exe -I notes/plans/v006/review/scripts/r3b_censoring_toy.py
```

Wynik modelu zabawkowego (seed 20261128; s = rozrzut log τ, m = spowolnienie względem referencji):

```text
s=0.3 m=1.0: @350 censored 0.465; >=1 comp censored 0.465; all 3 censored 0.000; tied pairs 0.003
s=0.3 m=1.2: @350 censored 0.796; >=1 comp censored 0.796; all 3 censored 0.000; tied pairs 0.004
s=0.3 m=1.5: @350 censored 0.888; >=1 comp censored 0.888; all 3 censored 0.001; tied pairs 0.003
s=0.6 m=1.0: @350 censored 0.583; >=1 comp censored 0.583; all 3 censored 0.028; tied pairs 0.003
s=0.6 m=1.2: @350 censored 0.548; >=1 comp censored 0.548; all 3 censored 0.028; tied pairs 0.002
s=0.6 m=1.5: @350 censored 0.736; >=1 comp censored 0.736; all 3 censored 0.074; tied pairs 0.007
```
