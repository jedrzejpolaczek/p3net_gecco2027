# v006 G1: czwarty aneks do `v006-g1-validation-fixes-4.md`

Data: 2026-11-23. Aneks niczego nie wdraża i nie zmienia żadnego istniejącego pliku.

**Status.** Pozycje oznaczone **[wybór autora, niezapisany w rejestrze]** autor wybrał, ale nie ma ich jeszcze w `v006-g1-decisions.md`. Wszystko inne pozostaje **[otwarte]**. Plan przy (b-1) i pilotaż s pozostają **[otwarte]**.

Wejście: `v006-g1-validation-fixes-4.md` (**fixes-4**, MD5 `59034e1be2056bfc088155ef3b43729f`), `-addendum.md` (**addendum**, `b85a1264621aa119a74d67c37898edf5`), `-addendum-2.md` (**addendum-2**, `b383feceabd08675dda49ff48bad4aa3`), `-addendum-3.md` (**addendum-3**, `a97ae35f6d9570f2e851b9d2b785cd60`). Skróty `rej:N` i `plan:N` jak w fixes-4. Oznaczenia: [SPR] · NIESPRAWDZONE · [WNIOSEK] · [SZACUNEK] · [RACHUNEK].

Pojęcia używane niżej:
- **Fold T** = układ, w którym instancja T jest celem. **Źródło S** = instancja, na której w foldzie T biegnie selekcja. **Baza R** = instancja, z której pochodzi graf dla runu na S.
- **L1–L6** = pozycje zamkniętej listy wyjątków od zakazu „żadnego ramienia G przed G6b” (`addendum-3:39-61`).
- **(B)** = test główny, studentyzowana permutacja. **σ** = stosunek odchyleń ramion. **ρ** = korelacja ukryta w modelu syntetycznym.
- **B_k = 1 − s_k²**, gdzie s_k to udział par z identyczną miarą w warstwie k. **N_B** = liczba warstw z B_k < 0,147.

**NIESPRAWDZONE:**
- Wartości ρ, σ, s i wszystkie efekty na benchmarkach. Nowe rachunki są wyłącznie syntetyczne.
- Czas runów w kodzie v006, koszt ładowania mostu JAHS w L6 (stąd przedział) i koszt ramion G na II-Plus.
- FWER (B) przy jednoczesnym różnym σ w warstwach oraz błąd kierunku przy σ ≠ 1.
- Układ L6, strażnik manifestu, kontrola L5, M1 i raport N-4 działają jako prototypy na tablicach syntetycznych. Kodu v006 jeszcze nie ma.
- Odpowiedzi a)–d) M. Przewoźniczka.

## 0. Podsumowanie

**Zamknięcia G1 nie da się dziś wykonać samym zapisem wyborów.** Dokładna lista: §7.4. Główne przyczyny:
1. **Wybrane D1–D6, D21 i A1–A11 opierają się na dziewięciu decyzjach, które nadal są [otwarte]:** R2-D7, D8, D9, D10, D11, D12, D13, D19 i D20 (§5.3).
2. **Dwie nowe sprzeczności wymagają Twojej decyzji** (§5.2): N-4 kontra R2-D4 (moment) oraz A5 kontra R2-D5 (zmiana n na podstawie czasu spoza NB201).
3. Plan przy (b-1) i pilotaż s pozostają [otwarte].

**FWER (B), rozszerzenie.** 1 z 30 układów przekroczył 0,0597 (σ = 2, ρ = 0,95: 0,0650). Ponowny rachunek R = 20 000 dał **0,0580, czyli „w tolerancji O1”**. Ta wartość jest jednak istotnie wyższa od 0,05, a jej 95 % przedział [0,0548; 0,0612] obejmuje też wartości powyżej 0,060 (§3). Odrzuceń ze złym znakiem przy δ = 0,04: **0** w 12 układach.

## 1. L6: układ wewnętrzny foldu

**[wybór autora, niezapisany w rejestrze]**

### 1.1 Reguła przypisania

Run ramienia G biegnie na JAHS wyłącznie jako na **źródle foldu**, z bazą z pozostałego źródła, tak jak w L1 (`rej:177-179`). Porządek zbiorów jest stały: (cifar10, colorectal, fashion), indeksy 0, 1, 2.

Dla runu na zbiorze o indeksie i: **baza R = (i + 1) mod 3, fold T = (i + 2) mod 3.**

| Run na S | Baza R | Fold T (cel, nieużywany) |
|---|---|---|
| cifar10 | colorectal | fashion |
| colorectal | fashion | cifar10 |
| fashion | cifar10 | colorectal |

W każdym wierszu S, R i T są różne, a każdy zbiór występuje raz w każdej roli. Baza foldu T nigdy nie obsługuje T, a baza nigdy nie zawiera instancji, na której biegnie run.

### 1.2 Graf każdego ramienia

Wejście dla wszystkich ramion: **tablica D i szum N wyłącznie z R**, wartości q\*(T) i q_r\*(T) z wyjścia L1, seed runu. Dla każdego celu osobno, najpierw f1, potem f2, wspólnym strumieniem.

| Ramię | Graf |
|---|---|
| V0, V0-v005-order, q = 0 | pusty |
| KG, NKG-zamknięty | top q\*(T) par wg D_R, z k wg R2-D21, remis na progu wg G1-V6 (iv) |
| NKG-1/x | pary uznane za niezależne: D_R ≤ N_R |
| słaba (f = 0,1), zła (f = 0,5) | graf z rankingu D_R przy q\*(T), zepsuty algorytmem R2-D12, strumień `seed + 10⁶` |
| losowy(q\*) | k krawędzi jak w grafie z rankingu przy q\*(T), jednostajnie ze wszystkich par, strumień `seed + 10⁶` |
| losowy(q_r\*) | to samo przy q_r\*(T) |
| oracle KG, oracle NKG | **nie biegną w L6** |

Gdy |P⁺| = 0 w R dla obu celów, ramiona z grafem biegną z pustym grafem, a zdarzenie trafia do logu (`fixes-4:371`).

q\*(T) powstało z runów na S i R, więc zależy od S. Nie zależy od T. Graf na S nie korzysta jednak z tablicy D zbioru S ani T.

**Sprawdzenie [RACHUNEK P]:** 18 000 przypadków (300 tablic × 3 układy × 10 ramion × 2 seedy). Podmiana tablic S i T nie zmieniła **żadnego** grafu, a graf jest deterministyczny. Kontrola czułości: podmiana tablicy R zmieniła 5 400 z 5 400 grafów KG, NKG-zamkniętego i NKG-1/x.

### 1.3 Parametry, koszt i zgodność z R2-D5

- **Ramiona:** 10, bez oracle. **b = 350. Seedy:** 31–32. **Runy:** 10 × 3 × 2 = 60.
- **Moment:** po selekcji L1, przed hashem G6b.
- **Raport:** `item`, `runs`, `failures`, `worker_seconds_total` (2 cyfry znaczące). Jedna suma czasu po ramionach, seedach i instancjach.
- **Użycie wyniku:** wyłącznie harmonogram G7. **Nie zmienia n, q, baz, ramion, budżetu ani hipotez.** Dlatego nie jest „decyzją globalną” z R2-D5.

**Koszt poprawiony [SZACUNEK].** Poprzedni rachunek rozkładał ładowanie mostu proporcjonalnie na runy. Przy 6 runach na ramię to zaniżało koszt, bo ładowanie jest stałe.

| Składnik | Rachunek | CPU-s |
|---|---|---|
| Runy JAHS bez ładowania | (1 246 − 301) s / 90 runów = 10,5 s × 60 | 630 |
| Pomiar cieniowy | 4,5 s × 60 | 270 |
| Ładowanie mostu, dolna granica | jedno ładowanie na cały pilotaż: 301 s | 301 |
| Ładowanie mostu, górna granica | osobno dla 10 ramion: 3 010 s | 3 010 |
| **Razem** | | **1 201–3 910 s ≈ 0,33–1,09 worker-h** |

Zegar przy 6 workerach: ≈ 3–11 min. Można pominąć, wtedy harmonogram G7 opiera się na szacunku. Ryzyko: awaria mostu JAHS, a ochrona to zatrzymanie po pierwszej awarii (`plan:46`). Wynik nie wchodzi do artykułu.

**W dla L6:**
- (i) `base = (run + 1) mod 3`, `fold = (run + 2) mod 3`; strażnik odmawia każdego innego układu.
- (ii) Funkcja grafu dostaje tylko D i N z R, q\*(T), q_r\*(T) i seed; podmiana tablic S i T nie zmienia grafu.
- (iii) Ramiona zepsute i losowe używają strumienia `seed + 10⁶`, kolejność f1, f2.
- (iv) b = 350, seedy ⊂ {31, 32}, bez oracle.
- (v) Zapis raportu nie przyjmuje wartości celów; historia i wartości celów nie trafiają na dysk; raport ma dokładnie 4 pola.
- (vi) Konfiguracja G6b jest bajtowo identyczna przy pustym i niepustym raporcie L6.

Prototyp strażnika: 11 przypadków, w tym baza = instancja runu, baza = cel foldu, b = 100, seed 33, oracle, FCNet; 0 błędnych decyzji [RACHUNEK P].

### 1.4 Przed/po

#### U1.1 · `addendum-3:50`
**Przed:**
> | **L6** | Pilotaż kosztu, tylko czas i awarie | 10 ramion, bez dwóch oracle | **JAHS cifar10, colorectal, fashion (instancje docelowe)** | 31–32 | po selekcji q, przed hashem G6b | 60 | ≈ 0,31 [SZACUNEK] |

**Po:**
> | **L6** | Pilotaż kosztu w układzie wewnętrznym foldu, tylko czas i awarie, b = 350 | 10 ramion, bez dwóch oracle | **JAHS jako źródło foldu: run na S, baza z R = (S + 1) mod 3, fold T = (S + 2) mod 3** | 31–32 | po selekcji q, przed hashem G6b | 60 | ≈ 0,33–1,09 [SZACUNEK] |

#### U1.2 · `addendum-3:54`
**Przed:**
> - L6: 13,84 s/run JAHS (1 246 s / 90 runów, `plan:46`) + 4,5 s/run pomiaru cieniowego (2,7 worker-h / 2 160 runów, `fixes-4:552`), razem 60 × 18,34 s ≈ 1 100 s.

**Po:**
> - L6: 60 × (10,5 s/run JAHS bez ładowania + 4,5 s/run pomiaru cieniowego) = 900 s, plus ładowanie mostu 301–3 010 s (`plan:46`), razem 1 201–3 910 s ≈ 0,33–1,09 worker-h.

#### U1.3 · `addendum-3:57`
**Przed:**
> `item` (L1–L6), `arms`, `instances`, `seeds`, `stage`, hash kodu.

**Po:**
> `item` (L1–L6), `arms`, `instances`, `seeds`, `stage`, hash kodu; dla L1 i L6 także `run_instance`, `base_source`, `fold_target`, a dla L6 także `b`.

#### U1.4 · `addendum-3:72`
**Przed:**
> | **L6** | (i) zapis funkcją, która **nie przyjmuje wartości celów jako argumentu**; … (v) wynik nie zmienia q, n, baz, ramion ani hipotez |

**Po:**
> | **L6** | W (i)–(vi) z czwartego aneksu §1.3: układ S, R, T, graf tylko z R, strumienie ramion zepsutych i losowych, b = 350, seedy 31–32, bez oracle, raport 4 pola, brak wpływu na G6b |

#### U1.5 · `addendum-3:78`
**Przed:**
> **Wymagana instancja docelowa: JAHS cifar10, colorectal i fashion.** JAHS odpowiada za 1 246 z 1 334 s kosztu ramienia (`plan:46`), a ryzyko awarii dotyczy mostu JAHS. Żadne źródło spoza JAHS nie zmierzy tego kosztu, a każdy zbiór JAHS jest celem swojego foldu (`rej:177-179`).

**Po:**
> **L6 biegnie na JAHS w układzie wewnętrznym foldu.** JAHS odpowiada za 1 246 z 1 334 s kosztu ramienia (`plan:46`), a ryzyko awarii dotyczy mostu JAHS. Żadne źródło spoza JAHS nie zmierzy tego kosztu. Run na S traktuje S jako źródło foldu T, z bazą z R. **S jest jednak celem własnego foldu** (`rej:177-179`), więc wynik służy wyłącznie harmonogramowi G7.

#### U1.6 · `addendum-3:84`
**Przed:**
> Czas per ramię zdradzałby więc zachowanie ramienia na instancji docelowej.

**Po:**
> Czas per ramię zdradzałby więc zachowanie ramienia na zbiorze JAHS, który w innym foldzie jest celem.

#### U1.7 · `addendum-3:86`
**Przed:**
> Oracle jest wyłączone, bo jego baza pochodzi z instancji docelowej. Koszt oracle przyjmujemy jak KG i NKG-zamkniętego.

**Po:**
> Oracle jest wyłączone, bo jego baza pochodzi z instancji, na której biegnie run, a tego układ L6 zabrania. Koszt oracle przyjmujemy jak KG i NKG-zamkniętego.

#### U1.8 · `addendum-3:29`
**Przed:**
> - **L6 wymaga JAHS, czyli instancji docelowej.** Raport nie zawiera wartości celu, ale **czas zależy pośrednio od trajektorii**, więc wolno go podać tylko łącznie po ramionach (§1.3).

**Po:**
> - **L6 biegnie na JAHS w układzie wewnętrznym foldu** (czwarty aneks §1). Raport nie zawiera wartości celu, ale **czas zależy pośrednio od trajektorii**, więc wolno go podać tylko łącznie po ramionach.

#### U1.9 · `addendum-3:95`
**Przed:**
> (L6) pilotaż kosztu przed G7, seedy 31–60, zapisuje wyłącznie czas i awarie, bez miar.

**Po:**
> (L6) pilotaż kosztu przed G7, układ wewnętrzny foldu na JAHS (run na S, baza z pozostałego źródła R, nigdy baza zawierająca S), b = 350, seedy 31–32, bez oracle, zapisuje wyłącznie czas i awarie, bez miar; wynik służy tylko harmonogramowi G7.

#### U1.10 · `addendum-3:116`
**Przed:**
> **≈ 14,0–16,0 worker-h** (z A10, L5 i L6; bez L4); zegar ≈ 2,3–2,7 h przy 6 workerach; 2,0–2,3 % z 701,6 h

**Po:**
> **≈ 14,1–16,8 worker-h** (z A10, L5 i L6; bez L4); zegar ≈ 2,3–2,8 h przy 6 workerach; 2,0–2,4 % z 701,6 h

#### U1.11 · `addendum-3:480`
**Przed:**
> | **L6 ↔ `CLAUDE.md` §3 (nowe spojrzenia na instancje docelowe)** | L6 uruchamia ramiona na JAHS przed G6b.

**Po:**
> | **L6 ↔ `CLAUDE.md` §3 (nowe spojrzenia na instancje docelowe)** | L6 uruchamia ramiona na zbiorach JAHS jako źródłach foldu, ale każdy z nich jest celem innego foldu.

## 2. L5: co czytają skrypty analiz

**Doprecyzowanie.** Skrypty analiz czytają rekordy L5 **wyłącznie po to, by zwrócić pass/fail i listę brakujących pól**. **Zakaz otwierania logu A10 pozostaje bez wyjątku**, także wtedy, gdy rekord L5 i rekord A10 mają ten sam seed i ramię.

**W dla L5, dopisane:**
- (vi) Skrypt przyjmuje tylko ścieżki wewnątrz katalogu L5. Ścieżka do A10, obejście przez `..` i każda inna ścieżka kończą się odmową.
- (vii) Wyjście ma dokładnie pola `status` i `missing`.
- (viii) **Niezmienniczość:** dwa zbiory rekordów o tym samym schemacie i innych wartościach dają bajtowo identyczne wyjście.
- (ix) Stdout, stderr i pliki pośrednie nie zawierają wartości z rekordów.

**Sprawdzenie [RACHUNEK P].** Te same schematy i inne wartości dały identyczne wyjście w 200 z 200 prób. Brak pola zwraca `fail` z nazwą pola. Ścieżka A10, obejście przez `..` i ścieżka spoza L5 zostały odrzucone (3 z 3).

#### U2.1 · `addendum-3:71`
**Przed:**
> (iii) **wyjście tylko: pass/fail każdego skryptu i lista brakujących pól, bez δ, p, median i werdyktów**; (iv) **rekordy L5 zamknięte do G6b jak log A10**;

**Po:**
> (iii) **skrypty czytają rekordy L5 wyłącznie po to, by zwrócić pass/fail i listę brakujących pól, bez δ, p, median i werdyktów**; (iv) **rekordy L5 są dla ludzi zamknięte do G6b jak log A10; skrypty L5 nigdy nie otwierają logu A10**; W (vi)–(ix) z czwartego aneksu §2;

#### U2.2 · `addendum-3:74`
**Przed:**
> Bez tego zamknięcia pass/fail dałoby się obejść zwykłym otwarciem pliku.

**Po:**
> Bez tego zamknięcia pass/fail dałoby się obejść zwykłym otwarciem pliku. Jedynym czytelnikiem rekordów L5 przed G6b jest skrypt zwracający pass/fail. Zakaz otwierania logu A10 nie ma wyjątku.

## 3. FWER i błąd kierunku dla (B), rozszerzenie

**[wybór autora, niezapisany w rejestrze]**

**Reguła ustalona przed danymi.** Układ z błędem > 0,0597 liczymy ponownie na nowym seedzie, R = 20 000. Wynik ≤ 0,060 to „w tolerancji O1”. Wynik > 0,060 to stop do decyzji autora, bez automatycznej zmiany testu. Jeśli ponowny rachunek nie mieści się w limicie, podajemy koszt i nie rozstrzygamy.

**Procedura.** Kopuła normalna, K = 9, n = 60. Oceniane ramię ma odchylenie σ, komparatory 1. Przesunięcia rozwiązują dokładne dyskretne δ, także δ = 0 przy σ = 2. Bramka H1, potem Holm {H2, H3}, każdy test (B) z 1 999 zamian. Seedy: `[20261122, 950, id]`, ponowny rachunek `[20261122, 960, id]`.

**Koszt.** Pilotaż 54 CPU-s, prognoza 1 655 s (× 1,25 = 2 069 s). Pełny rachunek 1 710 s, ponowny 51 s. **Razem 1 814 s ≈ 30,2 CPU-min z limitu 40.**

### 3.1 FWER, R = 2 000, błąd MC 0,0049

Fałszywe hipotezy mają δ = 0,20. Kolumny to układy prawdziwych hipotez zerowych.

| σ | ρ | H1, H2, H3 | H2, H3 | H2 | H3 | H1 |
|---|---|---|---|---|---|---|
| 2 | 0 | 0,0530 | 0,0375 | 0,0455 | 0,0500 | 0,0495 |
| 2 | 0,5 | 0,0475 | 0,0375 | 0,0450 | 0,0520 | 0,0555 |
| 2 | 0,7 | 0,0400 | 0,0410 | 0,0455 | 0,0470 | 0,0440 |
| 2 | 0,85 | 0,0540 | 0,0455 | 0,0540 | 0,0565 | 0,0530 |
| 2 | 0,95 | **0,0650** | 0,0345 | 0,0590 | 0,0585 | 0,0520 |
| 1 | 0,95 | 0,0540 | 0,0475 | 0,0500 | 0,0500 | 0,0555 |

**Maksimum 0,0650. Przekroczenia 0,0597: 1 z 30.**

**Ponowny rachunek tego układu** (σ = 2, ρ = 0,95, wszystkie hipotezy prawdziwe, R = 20 000, błąd MC 0,0017): **FWER = 0,0580, czyli ≤ 0,060: „w tolerancji O1”.**

**Zastrzeżenie [RACHUNEK F].** Reguła patrzy na wartość punktową. 95 % przedział to [0,0548; 0,0612], więc:
- rozmiar jest **istotnie wyższy od 0,05**, czyli inflacja w tym układzie jest realna;
- wartości nieco powyżej 0,060 nie są wykluczone.

Wynik zgadza się z porównaniem-3, gdzie (B) miało 0,0577 przy ρ = 0,95 i σ = 2. Przy prawdziwych H1, H2 i H3 FWER to w praktyce rozmiar samego testu H1, bo H2 i H3 liczą się dopiero po bramce.

### 3.2 Błąd kierunku, δ = 0,04, σ = 1, R = 2 000

Układ „H1, H2, H3” nie ma fałszywych hipotez, więc nie wchodzi do tej tabeli. Komórka: błąd łączny (odrzucenie prawdziwej hipotezy albo fałszywej ze złym znakiem) / **odrzucenia ze złym znakiem**.

| ρ | Prawdziwe H2, H3 | Prawdziwa H2 | Prawdziwa H3 | Prawdziwa H1 |
|---|---|---|---|---|
| 0,5 | 0,0235 / **0** | 0,0115 / **0** | 0,0155 / **0** | 0,0590 / **0** |
| 0,85 | 0,0285 / **0** | 0,0270 / **0** | 0,0285 / **0** | 0,0480 / **0** |
| 0,95 | 0,0445 / **0** | 0,0455 / **0** | 0,0470 / **0** | 0,0495 / **0** |

**Maksimum błędu łącznego 0,0590, przekroczenia 0 z 12.** Odrzuceń ze złym znakiem: **0 na 24 000 zbiorów**. Dla pojedynczego układu oznacza to górną granicę ≈ 0,0015 (reguła trzech, 3/2 000). Maksimum 0,0590 pochodzi z odrzucenia prawdziwej H1, a nie ze złego znaku.

**Zakres wniosku [WNIOSEK].** Test (B) mieści się w tolerancji O1 w sprawdzonych układach przy jednakowym σ we wszystkich warstwach. Przy σ = 2 i ρ = 0,95 ma małą, realną inflację. Błąd kierunku sprawdzono tylko dla σ = 1.

#### U3.1 · `addendum-3:16`
**Przed:**
> - FWER (B) dla σ ≠ 1 i ρ > 0,85. Układy z R2-D1 mają σ = 1 i ρ ≤ 0,85, a znana inflacja (B) dotyczyła ρ = 0,95 i σ = 2.

**Po:**
> - FWER (B) przy różnym σ między warstwami. Dla σ = 2 przy ρ ≤ 0,95 i σ = 1 przy ρ = 0,95: czwarty aneks §3, maks. po ponownym rachunku 0,0590, a jedyny układ ponad progiem dał 0,0580 przy R = 20 000.

#### U3.2 · `addendum-3:17`
**Przed:**
> - Błąd kierunku przy małych efektach. W układach R2-D1 fałszywe hipotezy mają δ = 0,20, więc zerowy błąd znaku niewiele tu mówi.

**Po:**
> - Błąd kierunku przy σ ≠ 1. Dla δ = 0,04, σ = 1 i ρ ∈ {0,5; 0,85; 0,95}: 0 odrzuceń ze złym znakiem na 24 000 zbiorów (czwarty aneks §3.2).

#### U3.3 · `addendum-3:310`
**Przed:**
> **Zakres wniosku [WNIOSEK].** FWER (B) mieści się w tolerancji O1 **dla układów R2-D1**, czyli σ = 1 i ρ ≤ 0,85.

**Po:**
> **Zakres wniosku [WNIOSEK].** FWER (B) mieści się w tolerancji O1 **dla układów R2-D1** (σ = 1, ρ ≤ 0,85) **oraz w rozszerzeniu z czwartego aneksu §3** (σ = 2 przy ρ ≤ 0,95, σ = 1 przy ρ = 0,95), z realną inflacją do 0,0580 przy σ = 2 i ρ = 0,95.

## 4. Doprecyzowania

**[wybór autora, niezapisany w rejestrze]**

### 4.1 (a) Zakres zakazu

Zakaz „żadnego ramienia G przed G6b” dotyczy **prawdziwych instancji benchmarków**. Testy na krajobrazach syntetycznych nie wymagają pozycji z listy. Test na prawdziwej tablicy wymaga pozycji z listy.

**Interpretacja do potwierdzenia [WNIOSEK].** „Test na prawdziwej tablicy” rozumiem jako **test uruchamiający ramię G**. Test samego adaptera, który czyta tablicę bez ramienia (G4, N-3), nie jest objęty zakazem. Lista L1–L6 nie ma dziś pozycji dla testu ramienia na prawdziwej tablicy, więc **taki test jest dziś zabroniony**.

#### U4.1 · `addendum-3:59`
**Przed:**
> **Do potwierdzenia [otwarte].** Rozumiem zakaz jako dotyczący **prawdziwych instancji benchmarków**. Testy poziomu 1 na krajobrazach syntetycznych (G3, G4) uruchamiają ramiona i nie mogą wymagać pozycji z listy. Jeśli test miałby uruchomić ramię na prawdziwej tablicy, potrzebowałby siódmej pozycji.

**Po:**
> **[wybór autora, niezapisany w rejestrze]** Zakaz dotyczy **prawdziwych instancji benchmarków**. Testy na krajobrazach syntetycznych nie wymagają pozycji z listy. Test uruchamiający ramię G na prawdziwej tablicy wymaga pozycji z listy, a dziś takiej pozycji nie ma. Test adaptera bez ramienia nie jest objęty zakazem.

#### U4.2 · `addendum-3:484`
**Przed:**
> | **Testy poziomu 1 ↔ zakaz** | zakaz literalnie obejmowałby uruchamianie ramion w testach | do potwierdzenia: dotyczy tylko prawdziwych instancji (§1.1) |

**Po:**
> | **Testy poziomu 1 ↔ zakaz** | zakaz dotyczy prawdziwych instancji | rozstrzygnięte wyborem autora (czwarty aneks §4.1) |

### 4.2 (b) M1 przy N_B = 10

**Zdanie:**

> w 10 z 10 przestrzeni |δ| nie mogło osiągnąć marginesu, bo ramiona prawie się nie różnią; równoważność wynika z tej konstrukcji i nie jest niezależnym dowodem neutralności wiedzy

**Wersja angielska:**

> In 10 of the 10 spaces |δ| could not reach the margin because the arms barely differ; the equivalence follows from this construction and is not independent evidence that the knowledge is neutral.

**W:**
- (vi) Przy werdykcie z rodziny „equivalent” i N_B = 10 szablon używa tego zdania, a nie zdania o „pozostałych”.
- (vii) Przy 0 < N_B < 10 obowiązuje zdanie z `addendum-3:241`. Przy N_B = 0 albo poza rodziną „equivalent” nie ma zdania.
- (viii) N_B = 10 implikuje B̄ < 0,147, czyli etykietę „mechanically equivalent”.

**Sprawdzenie [RACHUNEK P].** Szablon działa dla N_B = 10, 9, 0 i poza rodziną „equivalent”. Implikacja z (viii) wynika ze średniej, a na 20 000 losowych tablicach o nierównych n nie było naruszeń.

#### U4.3 · `addendum-3:249`
**Przed:**
> **Luka [otwarte].** Przy **N_B = 10** nie ma „pozostałych” przestrzeni, więc druga część zdania jest fałszywa.

**Po:**
> **Przypadek N_B = 10 [wybór autora, niezapisany w rejestrze].** Nie ma wtedy „pozostałych” przestrzeni, więc obowiązuje zdanie z czwartego aneksu §4.2.

#### U4.4 · `addendum-3:269`
**Przed:**
> Przypadek N_B = 10: trzeci aneks §4 [otwarte] |

**Po:**
> Przypadek N_B = 10: czwarty aneks §4.2 [wybór autora, niezapisany w rejestrze] |

#### U4.5 · `addendum-3:485`
**Przed:**
> | **M1 przy N_B = 10** | „pozostałe” przestrzenie nie istnieją | [otwarte], wariant w §4 |

**Po:**
> | **M1 przy N_B = 10** | „pozostałe” przestrzenie nie istnieją | rozstrzygnięte wyborem autora (czwarty aneks §4.2) |

### 4.3 (c) N-4 na instancjach docelowych

**Reguła.** Seedy deweloperskie z puli 31–60, raport tylko czas i awarie, bez wartości celów.

**Proponowany algorytm [otwarte w szczegółach].**
- Instancja: NHB-II-Plus, jedyna przestrzeń toru N (`plan:111-115`).
- Metody i budżety: jak `plan:114` (b = 350, GP b = 100). Seedy: **31–33**, bo plan mówi „kilka runów”. Liczba 3 to nasza stała.
- Skrypt liczy w pamięci średni czas per metoda, mnoży przez liczby runów siatki N-5 i zapisuje **wyłącznie**: `item`, `runs`, `failures`, `pilot_seconds`, `grid_forecast_seconds` (2 cyfry znaczące).
- Średnie per metoda nie trafiają na dysk ani na wyjście, z tego samego powodu co czas per ramię w L6.

**Zgodność z planem [SPR].**

| Punkt | Wynik |
|---|---|
| `plan:114`, seedy | plan ich nie podaje, więc 31–33 nie są z nim sprzeczne |
| `plan:115`, N-5 na 62–91 | zbiory seedów są rozłączne; N-4 nie tworzy rekordów baseline'ów |
| `plan:115`, „dokładny z N-4” | spełnione przez `grid_forecast_seconds` |
| `plan:127`, Q-3 „dokładnie z pilotażu N-4” | **częściowo:** N-4 nie mierzy ramienia z bramką kwantylową, więc koszt Q-3 pozostaje NIESPRAWDZONY |
| `plan:113`, N-3 „zakresy celów” | **do uwagi:** asercje czytają wartości celów II-Plus. Proponuję, by test zwracał tylko pass/fail [otwarte] |
| **R2-D4 (a), krok 1, `fixes-4:407`** | **sprzeczność:** przed G6a dozwolone jest tylko NB201, a `plan:114` i `plan:143` umieszczają N-4 przed prerejestracją (§5.2, K1) |

**W:** (i) seedy N-4 ⊂ 31–60 i rozłączne z 62–91; (ii) raport ma dokładnie 5 pól; (iii) zapis nie przyjmuje wartości celów; (iv) wynik nie zmienia siatki N-5, ramion, seedów ani budżetów.

Prototyp raportu sprawdza listę pól [RACHUNEK P].

#### U4.6 · `addendum-3:482`
**Przed:**
> | **N-4 (`plan:114`) ↔ zakres listy** | N-4 uruchamia „każdą metodę” na II-Plus, czyli instancji docelowej, przed prerejestracją. Lista obejmuje tylko ramiona G, więc N-4 nie ma ograniczenia wyjścia | **[otwarte]**; proponuję ten sam raport co L6 |

**Po:**
> | **N-4 (`plan:114`) ↔ R2-D4** | N-4 biegnie na II-Plus, czyli instancji docelowej, przed prerejestracją, a R2-D4 dopuszcza przed G6a tylko NB201 | ograniczenie wyjścia: wybór autora (czwarty aneks §4.3). **Moment: [otwarte], K1** |

## 5. Decyzje R2 i kontrola sprzeczności

**[wybór autora, niezapisany w rejestrze]** R2-D1 (a), D2 (a), D3 (a), D4 (a), D5 (a), D6 (a), D21 (b).

**Zależność od pytań do M. Przewoźniczka.**
- **R2-D3 (a) zależy od odpowiedzi a) i b)** (`fixes-4:392`). Odpowiedź negatywna na a) zmienia wariant NKG. Odpowiedź negatywna na b) może wymagać przeprojektowania NKG. W obu przypadkach trzeba wrócić do decyzji o II-Plus.
- Ta sama zależność dotyczy też **R2-D1 (b)** (`fixes-4:352`) oraz użycia bazy NKG w **R2-D4** (`fixes-4:419`). Przy (b-1) H1 i pakiet NKG wymagają przeprojektowania.

**Ujawnienie progu R2-D21.** Próg 3 to **nasza stała, wybrana po obejrzeniu wyników syntetycznych** (rozkład k\* z `fixes-4:710-718`). Nie ma źródła w literaturze. Proponowane zdanie do prerejestracji:

> The minimum of three edges for q > 0 is our own constant, chosen after inspecting synthetic results only; it has no source in the literature and no benchmark value was used to set it.

### 5.1 Wynik kontroli

| Para | Wynik | Działanie |
|---|---|---|
| R2-D1 ↔ A1 | **niezgodność tekstu:** `fixes-4:230` nadal wskazuje T-δ | poprawka U5.1 |
| R2-D1 ↔ A9, TOST, M1 | zgodne | — |
| R2-D2 ↔ A3 | **niezgodność W:** „q\* ∉ {0, 100}” nie ma sensu dla foldu bez grafu | poprawka U5.4 |
| R2-D2 ↔ L1 | zgodne | — |
| R2-D3 ↔ A7, A8-II, TOST | zgodne: H1–H3 na 9 warstwach, TOST KG na 10 | — |
| R2-D4 ↔ L1–L3, L5, L6 | zgodne po liście L1–L6; L6 wymaga wpisania do kolejności | poprawka U5.7 |
| **R2-D4 ↔ N-4** | **sprzeczność** | **K1** |
| R2-D4 ↔ A5 | zgodne: wyjątek jest jawny w A5 | — |
| R2-D5 ↔ L6, N-4 | zgodne po rozróżnieniu „decyzja globalna” i „harmonogram” | poprawka U5.10 |
| **R2-D5 ↔ A5** | **sprzeczność** | **K2** |
| R2-D5 ↔ A4, A10, L2, L3, L5 | zgodne: przed G6a tylko NB201 | — |
| R2-D6 ↔ A8-I, A8-II | zgodne | — |
| R2-D6 ↔ `plan:115, 144` | plan uruchamia N-5 razem z G7, a R2-D6 wymaga kanonicznego P3 z N-5 przed G7 | zmiana planu po poleceniu |
| R2-D21 ↔ A3, A10 | zgodne: ten sam wzór k | — |
| **D1–D6, D21, A1–A11 ↔ R2-D7–D13, D19, D20** | **wybrane decyzje używają treści decyzji otwartych** | **§5.3** |

### 5.2 Dwie sprzeczności do decyzji autora

**K1. Moment N-4 względem R2-D4 (a).**

*Kontekst.* R2-D4 dopuszcza przed G6a tylko CPU na NB201 (`fixes-4:407`). `plan:114` chce prognozy N-4 przed prerejestracją, a `plan:143` umieszcza N-4 przed zamrożeniem.

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a)** | **N-4 przed G6a jako jawny wyjątek w kroku 1 R2-D4**, z raportem z §4.3 i bez wpływu na siatkę | R2-D4, `plan:35` | < 1 h (`plan:114`) | run na instancji docelowej przed zamrożeniem; jedna liczba czasu |
| (b) | N-4 po G6a, przed G6b | `plan:114, 143` | jw. | prognoza N-5 dopiero po zamrożeniu siatki |
| (c) | N-4 na II-Plus po G6b | `plan:114, 143, 144` | jw. | cele II-Plus z N-5 są potrzebne przed G6b, więc koszt ich runów pozostaje nieznany |

- **W:** jak §4.3. **Literatura:** brak. **Zależność:** R2-D4, R2-D5.
- **Rekomendacja: (a).** Zachowuje cel `plan:114`, a raport nie zawiera wartości celu ani nie zmienia siatki.
- **Zarzuty.** (1) *„To run na celu przed zamrożeniem.”* Tak, jawnie, z wyjściem ograniczonym do czasu. (2) *„Czas zależy od trajektorii.”* Dlatego zapisujemy jedną prognozę. (3) *„Można to zrobić po G6a.”* Można, ale wtedy prognoza nie służy planowaniu siatki.

**K2. A5 (a) a R2-D5 (a).**

*Kontekst.* R2-D5 (a): decyzje globalne tylko z NB201 cifar100 i ImageNet16-120. A5 (a) pozwala autorowi zmienić n po pilotażu czasu GPU na **CIFAR-100 z NHB** (`fixes-4:919`). To decyzja globalna spoza NB201. CIFAR-100 z NHB nie jest celem żadnego foldu, ale reguła R2-D5 tego wyjątku nie przewiduje.

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a)** | **Wąski wyjątek w R2-D5:** decyzja budżetowa o n może korzystać z agregatu czasu GPU z A5, bo to źródło nie jest celem żadnego foldu | R2-D5, A5 | 0 | czas to f2 na NHB; agregat zdradza skalę f2 źródła |
| (b) | A5 nie może zmienić n. Przekroczenie budżetu oznacza tylko zatrzymanie treningów i osobne odstępstwo po G6a | A5 | 0 | n zamrożone w G6a mimo znanego kosztu |
| (c) | Pilotaż GPU po G6a | A5 (b), G1-O4 | 0 | koszt nieznany przy zamrażaniu n |

- **W:** decyzja o n ma w manifeście tylko dane NB201 i, przy (a), agregat A5.
- **Literatura:** brak. **Zależność:** A5, R2-D4, R2-D5, G1-V15.
- **Rekomendacja: (a).** Uzasadnienie R2-D5 dotyczy instancji, które są celami, a to źródło nim nie jest.
- **Zarzuty.** (1) *„Czas to f2.”* Tak, dlatego tylko agregat. (2) *„Wyjątek osłabia regułę.”* Jest wąski i ma jedno źródło. (3) *„Lepiej w ogóle nie zmieniać n.”* To opcja (b), kosztem ryzyka budżetowego.

### 5.3 Otwarte decyzje, na których stoją wybory

Wybrane pozycje cytują treść tych decyzji, więc bez nich rejestr byłby niespójny.

| Decyzja | Co od niej zależy | Rekomendacja z fixes-4 |
|---|---|---|
| **R2-D7** | A2 (b): reguła leniwej dominacji i licznik | (a), `fixes-4:485` |
| **R2-D8** | ramię V0-v005-order, czyli liczba 12 ramion, L5, L6 | (b), `fixes-4:500` |
| **R2-D9** | D1 (a): test dwustronny | (a), `fixes-4:513` |
| **R2-D10** | L3 (pilotaż Y), margines i Y w hashu G6a | (a), `fixes-4:530` |
| **R2-D11** | pomiar cieniowy w ramionach i koszcie L6 | (b), `fixes-4:566` |
| **R2-D12** | siatka q i algorytm zepsucia: D2, D21, A3, L1, L6 | (a), `fixes-4:586` |
| **R2-D13** | pule seedów 1–30 i 31–60: L1–L6, A10 | (a), `fixes-4:598` |
| **R2-D19** | polityka awarii: reguła niepełnej pary w A1 | (a), `fixes-4:675` |
| **R2-D20** | ramię i selekcja q_r\*: D1 (H2), A3, L1, L5, L6 | (a), `fixes-4:700` |

### 5.4 Przed/po

#### U5.1 · `fixes-4:230`
**Przed:**
> Każdy test: test wybrany w A1 (rekomendacja: T-δ), **dwustronny**, kierunek = znak średniego δ.

**Po:**
> Każdy test: **(B), studentyzowana permutacja, wg A1** (`addendum-2:95-111`), **dwustronny**, kierunek = znak T.

#### U5.2 · `fixes-4:353`
**Przed:**
> - **Rekomendacja: (a).** Nie zwiększa FWER

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a), zależne od b).** Nie zwiększa FWER

#### U5.3 · `fixes-4:377`
**Przed:**
> - **Rekomendacja: (a).** Jedyna opcja, przy której KG, wersje zepsute i oracle mają

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a).** Jedyna opcja, przy której KG, wersje zepsute i oracle mają

#### U5.4 · `fixes-4:374`
**Przed:**
> - **W:** q\* ∉ {0, 100}; deterministyczny wybór przy remisie.

**Po:**
> - **W:** gdy fold ma |P⁺| > 0 dla co najmniej jednego celu, q\* ∉ {0, 100}; gdy |P⁺| = 0 dla obu celów, q\* nie istnieje, ramię = kontrola q = 0 i zdarzenie jest logowane; deterministyczny wybór przy remisie.

#### U5.5 · `fixes-4:392-393`
**Przed:**
> - **Zależność:** a), b).
> - **Rekomendacja: (a).** Na II-Plus nie mamy wiedzy o niezależności,

**Po:**
> - **Zależność: odpowiedzi a) i b) M. Przewoźniczka.** Odpowiedź negatywna wymaga powrotu do tej decyzji.
> - **[wybór autora, niezapisany w rejestrze]: (a), zależne od a) i b).** Na II-Plus nie mamy wiedzy o niezależności,

#### U5.6 · `fixes-4:407`
**Przed:**
> 1. Przed G6a, tylko CPU na NB201 cifar100 / ImageNet16-120:

**Po:**
> 1. Przed G6a, tylko CPU na NB201 cifar100 / ImageNet16-120 (N-4 na II-Plus: decyzja K1 z czwartego aneksu [otwarte]):

#### U5.7 · `fixes-4:410-413`
**Przed:**
> 4. Selekcja q\* i q_r\* na źródłach (R2-D2, D20).
> 5. Kanoniczne P3 na II-Plus → cele II-Plus (R2-D6).
> 6. Kappa na pełnej tabeli, sprawdzenie „NKG-1/x ≈ KG” (G1-V9).
> 7. **G6b** → G7.

**Po:**
> 4. Selekcja q\* i q_r\* na źródłach (R2-D2, D20), pozycja L1.
> 5. Pilotaż kosztu L6 w układzie wewnętrznym foldu; wynik służy tylko harmonogramowi G7.
> 6. Kanoniczne P3 na II-Plus → cele II-Plus (R2-D6).
> 7. Kappa na pełnej tabeli, sprawdzenie „NKG-1/x ≈ KG” (G1-V9).
> 8. **G6b** → G7.

#### U5.8 · `fixes-4:420`
**Przed:**
> - **Rekomendacja: (a).** Jedyna opcja zgodna jednocześnie z G1-O4,

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a).** Jedyna opcja zgodna jednocześnie z G1-O4,

#### U5.9 · `fixes-4:441`
**Przed:**
> - **Rekomendacja: (a).** Spełnia G1-T6 bez wyjątków i kosztuje mniej.

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a).** Spełnia G1-T6. Sprawa A5 względem tej reguły: K2 z czwartego aneksu [otwarte].

#### U5.10 · `fixes-4:438`
**Przed:**
> - **W:** każdy pilotaż globalny ma w manifeście tylko dozwolone instancje.

**Po:**
> - **W:** każdy pilotaż, którego wynik może zmienić decyzję globalną, ma w manifeście tylko dozwolone instancje. Pomiary służące wyłącznie harmonogramowi (L6, N-4) nie zmieniają n, q, baz, ramion, budżetu ani hipotez, a ich konfiguracja G6a i G6b jest bajtowo niezależna od wyniku.

#### U5.11 · `fixes-4:458`
**Przed:**
> - **Rekomendacja: (a).** Jedyna opcja spełniająca dosłownie G1-T6.

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a).** Jedyna opcja spełniająca dosłownie G1-T6.

#### U5.12 · `fixes-4:733`
**Przed:**
> - **Rekomendacja: (b).** Jedna stała usuwa grafy nieodróżnialne od q = 0

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (b). Próg 3 to nasza stała, wybrana po obejrzeniu wyników syntetycznych, bez źródła; ujawniona w prerejestracji.** Jedna stała usuwa grafy nieodróżnialne od q = 0

#### U5.13 · `fixes-4:1134`
**Przed:**
> Zamknięcie G1 blokuje: R2-D1–D6, D21, A1, A4, A8 i A9.

**Po:**
> Zamknięcie G1 blokuje lista z czwartego aneksu §7.4.

## 6. Propozycje zmian poza tymi plikami, tylko po poleceniu autora

| Plik | Zmiana |
|---|---|
| `v006-g1-decisions.md` | wpisy wszystkich wyborów z §7.1, wpis G1-V20, odsyłacze w G1-V1, V19, O4 |
| `plan:35` | lista wyjątków przed G6: A5, A10 / L2, L3, L5, ewentualnie L4 i N-4 (K1) |
| `plan:45-46` | dwuetapowe G6a / G6b, L6 przed G6b |
| `plan:114` | seedy 31–33, raport tylko czas i awarie |
| `plan:115, 144` | kanoniczne P3 z N-5 na II-Plus przed G6b |
| `CLAUDE.md`, „Bieżąca wersja” | pula 182–211 (A8-I) i drugi wyjątek dla 62–91 (A8-II) |

## 7. Podsumowanie

### 7.1 ID → stan → obowiązująca treść

| ID | Stan | Obowiązująca treść (plik:linia) | Blokuje G1 |
|---|---|---|---|
| **A1** | wybór autora, niezapisany | (B) po O1: `addendum-2:95-111`, reguły `addendum-2:42-52`, MDE `addendum-2:134-149`; FWER `addendum-3:286-338`, `addendum-4:203-269` | tak, do zapisu |
| **A2** | wybór autora, niezapisany | (b): `fixes-4:813-857`, log `addendum:390-413` | do zapisu; wymaga R2-D7 |
| **A3** | wybór autora, niezapisany | `addendum:324-388`; R2-D21 (b) wybrane | do zapisu; wymaga R2-D12, D20 |
| **A4** | wybór autora, niezapisany | (a): `fixes-4:893-907` | tak, do zapisu |
| **A5** | wybór autora, niezapisany | (a): `fixes-4:909-926`, X6.4–X6.8 w `addendum-3:365-398` | **tak, K2** |
| **A6** | nie jest decyzją | cytaty: `fixes-4:195-212`; PDF-y do uzupełnienia | nie; blokuje użycie w tekście |
| **A7** | wybór autora, niezapisany | (a): `fixes-4:928-945` | do zapisu |
| **A8-I** | wybór autora, niezapisany | (b), 182–211: `fixes-4:947-966` | tak, do zapisu |
| **A8-II** | wybór autora, niezapisany | (a), 62–91: `addendum:419-446` | tak, do zapisu |
| **A9** | wybór autora, niezapisany | (a): `fixes-4:968-1004`, `addendum:476-501` | tak, do zapisu |
| **A10** | wybór autora, niezapisany | `addendum:240-301`, `addendum-2:394-568`, `addendum-3:118-235` | do zapisu; wymaga R2-D13 |
| **A11** | wybór autora, niezapisany; L4 [otwarte] | `addendum-3:35-116`, L5 i L6 `addendum-4:31-175`, `addendum-4:177-201`, zakres `addendum-4:275-293` | **tak**, do zapisu |
| **TOST** | wybór autora, niezapisany | `addendum-2:258-343` | do zapisu |
| **T/T′** | wybór autora, niezapisany | `addendum-2:345-353` | do zapisu |
| **M1** | wybór autora, niezapisany | `addendum-3:237-284`, N_B = 10: `addendum-4:295-331` | do zapisu |
| **N-4** | ograniczenie wyjścia: wybór autora; **moment [otwarte]** | `addendum-4:333-363`, K1 w `addendum-4:397-426` | **tak, K1** |
| **R2-D1** | wybór autora, niezapisany: (a); zależne od b) | `fixes-4:216-357`, U5.1 | tak, do zapisu |
| **R2-D2** | wybór autora, niezapisany: (a) | `fixes-4:359-380`, U5.4 | tak, do zapisu |
| **R2-D3** | wybór autora, niezapisany: (a); **zależne od a) i b)** | `fixes-4:382-396` | tak, do zapisu |
| **R2-D4** | wybór autora, niezapisany: (a) | `fixes-4:398-422`, U5.6–U5.7 | tak, do zapisu |
| **R2-D5** | wybór autora, niezapisany: (a) | `fixes-4:424-444`, U5.10 | tak, do zapisu; K2 |
| **R2-D6** | wybór autora, niezapisany: (a) | `fixes-4:446-461` | tak, do zapisu |
| **R2-D21** | wybór autora, niezapisany: (b); próg 3 ujawniony | `fixes-4:706-736`, U5.12 | tak, do zapisu |
| **R2-D7–D13, D19, D20** | **[otwarte]** | §5.3 | **tak** |
| R2-D14–D18, R2-Pn | [otwarte] | fixes-4 §3–§4 | nie |
| **Plan (b-1), pilotaż s (L4)** | **[otwarte]** | `fixes-4:1066`, `plan:35` | **tak** |

### 7.2 Liczby zmienione względem trzeciego aneksu

| Liczba | Trzeci aneks | Ten aneks |
|---|---|---|
| Koszt L6 | ≈ 0,31 worker-h | **≈ 0,33–1,09 worker-h** |
| Koszt toru G | ≈ 14,0–16,0 worker-h | **≈ 14,1–16,8 worker-h** |
| Zegar przy 6 workerach | ≈ 2,3–2,7 h | **≈ 2,3–2,8 h** |
| Udział w 701,6 h | 2,0–2,3 % | **2,0–2,4 %** |
| Układy FWER (B) | 20 | **50** (20 + 30), plus 12 układów błędu kierunku |
| Maks. FWER (B) w pierwszym przebiegu | 0,0585 | **0,0650** (σ = 2, ρ = 0,95) |
| Ten układ przy R = 20 000 | brak | **0,0580**, 95 % CI [0,0548; 0,0612] |
| Odrzucenia ze złym znakiem, δ = 0,04 | niepoliczone | **0 na 24 000 zbiorów** |
| Kolejne kroki R2-D4 przed G6b | 7 | **8** (dodany L6) |
| Decyzje blokujące | R2-D1–D6, D21 | **R2-D7–D13, D19, D20, K1, K2, (b-1), pilotaż s** |

**Bez zmian:** 12 ramion, 6 720 runów głównych, ≤ 7 200 selekcji, 3 420 runów P4, 60 runów L6, MDE i moce (B).

### 7.3 Pozostałe sprzeczności

| Sprawa | Na czym polega | Stan |
|---|---|---|
| **N-4 ↔ R2-D4** | N-4 na celu przed G6a, a R2-D4 dopuszcza tylko NB201 | **K1, blokuje** |
| **A5 ↔ R2-D5** | decyzja o n na podstawie czasu spoza NB201 | **K2, blokuje** |
| **Wybory ↔ R2-D7–D13, D19, D20** | wybrane decyzje używają treści otwartych | **blokuje** (§5.3) |
| **`plan:35, 45-46, 114, 115, 144`, `CLAUDE.md` ↔ wybory** | tekst planu i standardu nie zawiera wyborów | po poleceniu (§6) |
| **L6 ↔ `CLAUDE.md` §3** | każdy zbiór JAHS jest celem innego foldu, a czas zależy od trajektorii | wybór autora; jedna suma, tylko harmonogram |
| **N-3 ↔ brak wartości celów** | asercje „zakresy celów” czytają II-Plus | [otwarte] |
| **Q-3 ↔ N-4** | N-4 nie mierzy ramienia z bramką kwantylową | [otwarte] |
| **Koszt ramion G na II-Plus** | L6 mierzy tylko JAHS, N-4 tylko baseline'y | NIESPRAWDZONE |
| **Test ramienia na prawdziwej tablicy** | wymaga pozycji z listy, a takiej pozycji nie ma | zabroniony, chyba że autor doda pozycję |
| **Próg 0,060 ↔ FWER 0,0580** | wynik w tolerancji, ale przedział sięga 0,0612 | wybór autora; ujawnić |
| **Progi 0,060, 0,2775 i k ≥ 3 ↔ `CLAUDE.md` §3** | ustalone po obejrzeniu wyników syntetycznych | wybór autora; ujawnione |
| **R2-D3, D1, D4 ↔ a), b)** | odpowiedź negatywna wymaga powrotu do decyzji | czeka na odpowiedź |
| **A8-I ↔ A8-II, A2 (b) ↔ b ≤ 100, A3 ↔ A9** | jak w `addendum:537-541` | bez zmian |

### 7.4 Dokładna lista tego, co blokuje zamknięcie G1

1. **[otwarte]** Plan przy (b-1).
2. **[otwarte]** Pilotaż s (L4): czy jest, a jeśli tak, to z jakimi ramionami.
3. **[otwarte]** K1: moment N-4 względem R2-D4.
4. **[otwarte]** K2: A5 względem R2-D5.
5. **[otwarte]** R2-D7, D8, D9, D10, D11, D12, D13, D19 i D20.
6. **Zapis do rejestru** wszystkich wyborów: R2-D1–D6, D21, A1–A5, A7, A8-I, A8-II, A9, A10, A11, TOST, T/T′, M1 i ograniczenie wyjścia N-4.

Odpowiedzi a)–d) **nie blokują** zamknięcia G1, bo plan przewiduje korektę G1 po odpowiedzi (`plan:39`). Odpowiedź negatywna na a) lub b) oznacza powrót do R2-D1, D3 i pakietu NKG.

Poza G1: PDF-y źródeł przed użyciem w tekście, zmiany w planie i `CLAUDE.md` (§6), R2-D14–D18 i R2-Pn.

### 7.5 Czego nadal nie policzono

- FWER (B) przy różnym σ między warstwami.
- Błąd kierunku (B) przy σ ≠ 1 i przy ρ < 0,5.
- Moc transferu dla (B), z wyboru autora.
- Pełna krzywa mocy (B). MDE(B) to poprawka pierwszego rzędu.
- Rozmiar z R = 10 000 w komórkach siatki, które nie przekroczyły 0,0638.
- T′ w teście (B) i w bootstrapie.
- Błąd TOST między s = 0,85 a 0,90 oraz między 0,90 a 0,924.
- Rozkład strefy najgorszej po dwóch wartościach q w A10.
- Czas runów v006, ładowanie mostu w L6, koszt ramion G na II-Plus i ramienia z Q-3.
- Symulacja KG z leniwą dominacją.
- Wartości ρ, θ, s i σ na benchmarkach.
- Lektura źródeł statystycznych.

## Załącznik: rachunki

Wszystko poza repozytorium, wyłącznie dane syntetyczne, seed główny 20261122. Żaden benchmark nie został otwarty. Środowisko: Python 3.13.5, NumPy 2.3.4, SciPy 1.16.2, pandas 2.3.3, `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1`. Katalog roboczy musi zawierać `pt2.py` (SHA-256 `3cfa09ef…`), `pt3.py` (`ca8f29b3…`) i `r4_power.py` (`c6e3cd5c…`).

```
python r8_fwer.py pilot     # pilotaż kosztu i prognoza
python r8_fwer.py full      # F: FWER i błąd kierunku, 42 układy, R = 2 000
python r8_fwer.py recheck   # reguła R = 20 000 dla układów > 0,0597
python r8_proto.py          # P: układ L6, grafy, strażnik, kontrola L5, M1, raport N-4
```

**Koszt:** FWER 1 814 CPU-s ≈ 30,2 CPU-min z limitu 40 (księga `r8_ledger.json`), `r8_proto.py` ≈ 3 CPU-s.

SHA-256: `r8_fwer.py` `0dec141db39b9c36cc9a3e06619c14b63ee19199bc95efc961f3bebdcb39e918`; `r8_proto.py` `0aad5191f8c46e5e492bc54d60ce8570ac17b7854eaed4ef7896b1fc1be85e14`; `r8_fwer.csv` `3792b37f262f4da4fcd3ac8d3497530ac760993720a2878cdcfe224666660dbb`; `r8_fwer_recheck.csv` `1597f795833429f25322c481d2e22ee124756ab6c7934d0bee940e46ac3c6e72`.

<details><summary>r8_fwer.py</summary>

```python
"""Extended FWER and directional error of gate H1 -> Holm{H2,H3} with test (B). SYNTHETIC ONLY (Gaussian copula, K = 9, n = 60, measure 1..100 + censoring 101).
Evaluated arm has latent sd sigma, comparators sd 1; the shift solves the exact discrete delta. Master seed 20261122.
CPU of all processes is summed in r8_ledger.json; limit 2400 s. Usage: r8_fwer.py pilot | full | recheck
Rule fixed before the data: error > .0597 at R = 2 000 -> new seed, R = 20 000; <= .060 'within O1 tolerance'; > .060 stop; recheck over the limit -> report cost, no verdict."""
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd

import pt3
import r4_power as Q

SEED, LIMIT, LEDGER, FLAG, TOL = 20261122, 2400., 'r8_ledger.json', .0597, .060
K, N = 9, 60
CFG = [('H1,H2,H3', (1, 2, 3)), ('H2,H3', (2, 3)), ('H2', (2,)), ('H3', (3,)), ('H1', (1,))]
GRID_F = [(2., r) for r in (0, .5, .7, .85, .95)] + [(1., .95)]
GRID_D = [(1., r) for r in (.5, .85, .95)]
CELLS = [('fwer', s, r, n, u, .20) for s, r in GRID_F for n, u in CFG] + [('dir', s, r, n, u, .04) for s, r in GRID_D for n, u in CFG[1:]]
CELLS = [(i, *c) for i, c in enumerate(CELLS)]


def spent():
    return sum(json.load(open(LEDGER)).values()) if os.path.exists(LEDGER) else 0.


def book(stage, cpu):
    s = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}
    s[f'{stage}_{int(time.time())}'] = cpu
    json.dump(s, open(LEDGER, 'w'))
    print(f'[{stage}] CPU {cpu:.1f} s; total {spent():.1f} of {LIMIT:.0f} s', flush=True)


def arms(g, m, rho, sg, shifts):
    Z = g.standard_normal((m, K, N))
    sr, cr = np.sqrt(rho), np.sqrt(1 - rho)
    a = Q.disc(sg * (sr * Z + cr * g.standard_normal(Z.shape))).astype(np.float32)
    return a, [Q.disc(sr * Z + cr * g.standard_normal(Z.shape) + s).astype(np.float32) for s in shifts]


def counts(g, a, b):
    W, gv, sT, sV = pt3.core(a, b)
    return pt3.perm3(g, W, gv, sT, sV), sT


def batch(g, rho, sg, sh, nulls, m):
    a, bs = arms(g, m, rho, sg, sh)
    c1, t1 = counts(g, a, bs[0])
    r1 = c1 <= 99
    gate = r1 & (t1 > 0)
    r2, r3 = np.zeros(m, bool), np.zeros(m, bool)
    t2, t3 = np.zeros(m), np.zeros(m)
    idx = np.where(gate)[0]
    if len(idx):
        c2, u2 = counts(g, a[idx], bs[1][idx])
        c3, u3 = counts(g, a[idx], bs[2][idx])
        t2[idx], t3[idx] = u2, u3
        r2[idx] = ((c2 <= c3) & (c2 <= 49)) | ((c3 <= c2) & (c3 <= 49) & (c2 <= 99))
        r3[idx] = ((c3 <= c2) & (c3 <= 49)) | ((c2 <= c3) & (c2 <= 49) & (c3 <= 99))
    R, T = {1: r1, 2: r2, 3: r3}, {1: t1, 2: t2, 3: t3}
    fw, wrong = np.zeros(m, bool), np.zeros(m, bool)
    for j in (1, 2, 3):
        if j in nulls:
            fw |= R[j]
        else:
            wrong |= R[j] & (T[j] < 0)
    return int(fw.sum()), int((fw | wrong).sum()), int(wrong.sum())


def cell(x):
    i, kind, sg, rho, name, nulls, d, R, key = x
    t0 = time.process_time()
    s0, s1 = Q.shift_for(0., sg), Q.shift_for(d, sg)
    sh = [s0 if j in nulls else s1 for j in (1, 2, 3)]
    g = np.random.default_rng([SEED, key, i])
    e = np.zeros(3, int)
    for k in range(0, R, 50):
        e += batch(g, rho, sg, sh, nulls, min(50, R - k))
    return dict(cell=i, kind=kind, sigma=sg, rho=rho, nulls=name, d_false=d, R=R, fwer=e[0] / R, dir_err=e[1] / R, wrong_sign=e[2] / R,
                _pid=os.getpid(), _cpu=time.process_time(), _dt=time.process_time() - t0)


def run(jobs, procs=8):
    with Pool(procs) as p:
        o = p.map(cell, jobs, chunksize=1)
    cpu = {}
    for r in o:
        cpu[r['_pid']] = max(cpu.get(r['_pid'], 0), r['_cpu'])
    return o, sum(cpu.values()) + time.process_time()


def pilot():
    if spent() > 0:
        sys.exit('ledger not empty')
    o, cpu = run([(*c, 50, 949) for c in CELLS])
    rate = {x['cell']: x['_dt'] / 50 for x in o}
    full = sum(rate.values()) * 2000
    json.dump(rate, open('r8_rate.json', 'w'))
    print(f'cells {len(CELLS)}; mean {np.mean(list(rate.values())) * 1000:.2f} CPU-ms per dataset; forecast of full run {full:.0f} s (x1.25 = {full * 1.25:.0f} s)')
    book('pilot', cpu)
    print(f'spent + forecast x1.25 = {spent() + full * 1.25:.0f} s of {LIMIT:.0f}')


def full():
    rate = json.load(open('r8_rate.json'))
    fc = sum(rate.values()) * 2000 * 1.25 + 30
    if spent() + fc > LIMIT:
        sys.exit(f'STOP before full run: {spent():.0f} + {fc:.0f} s > {LIMIT:.0f} s')
    o, cpu = run([(*c, 2000, 950) for c in CELLS])
    d = pd.DataFrame([{k: v for k, v in x.items() if not k.startswith('_')} for x in o])
    d['ms'] = [x['_dt'] / 2 for x in o]
    d['error'] = np.where(d.kind == 'fwer', d.fwer, d.dir_err)
    d['flag'] = d.error > FLAG
    d.to_csv('r8_fwer.csv', index=False)
    pd.set_option('display.width', 200)
    print(d.drop(columns=['R', 'd_false']).round(4).to_string(index=False))
    for k, q in d.groupby('kind'):
        print(k, 'max error', q.error.max(), '; flagged', int(q.flag.sum()), 'of', len(q), '; max wrong sign', q.wrong_sign.max())
    book('full', cpu)


def recheck():
    d = pd.read_csv('r8_fwer.csv')
    f = d[d.flag]
    if f.empty:
        print('no cell above .0597: no recheck')
        return
    fc = float((f.ms / 1000 * 20000).sum() * 1.15 + 30)
    print(f'{len(f)} flagged cells; forecast {fc:.0f} s; spent {spent():.0f} s; limit {LIMIT:.0f} s', flush=True)
    if spent() + fc > LIMIT:
        print('RECHECK DOES NOT FIT: no verdict. Cost per cell (CPU-s):', {int(c): round(m / 1000 * 20000) for c, m in zip(f.cell, f.ms)})
        return
    M = {c[0]: c for c in CELLS}
    o, cpu = run([(*M[int(c)], 20000, 960) for c in f.cell], procs=min(8, 2 * len(f)) if len(f) > 1 else 1)
    x = pd.DataFrame([{k: v for k, v in r.items() if not k.startswith('_')} for r in o])
    x['error'] = np.where(x.kind == 'fwer', x.fwer, x.dir_err)
    x['verdict'] = np.where(x.error <= TOL, 'within O1 tolerance', 'STOP: author decision')
    x.to_csv('r8_fwer_recheck.csv', index=False)
    print(x.round(4).to_string(index=False))
    book('recheck', cpu)


if __name__ == '__main__':
    {'pilot': pilot, 'full': full, 'recheck': recheck}[sys.argv[1]]()
```

</details>

<details><summary>r8_proto.py</summary>

```python
"""Fourth addendum: prototypes on SYNTHETIC tables only (no benchmark is opened). L6 fold-internal layout and graphs, L5 checker, manifest guard, M1, N-4 report.
Master seed 20261122. Usage: r8_proto.py"""
import itertools
import json
import os
import posixpath
import random
import sys
import time
from fractions import Fraction as F

import numpy as np

sys.stdout.reconfigure(encoding='utf-8')
SEED = 20261122
JAHS = ('cifar10', 'colorectal', 'fashion')
ARMS10 = ('V0', 'V0-v005-order', 'KG', 'NKG-z', 'q0', 'NKG-1/x', 'los-q', 'slaba', 'zla', 'los-qr')
PAIRS = list(itertools.combinations(range(10), 2))


def layout(run):
    """Run on JAHS[i] = source of fold JAHS[(i+2)%3], with the base from JAHS[(i+1)%3]."""
    i = JAHS.index(run)
    return dict(run=run, base=JAHS[(i + 1) % 3], fold=JAHS[(i + 2) % 3])


def kq(q, P):
    return 0 if q == 0 else max((q * P + 99) // 100, min(3, P))


def half_up(f, n):
    a, b = f
    return (2 * a * n + b) // (2 * b)


def top(D, q):
    P = [p for p in PAIRS if D[p] > 0]
    k = kq(q, len(P))
    if k == 0:
        return set()
    o = sorted(P, key=lambda p: (-D[p], p))
    thr = D[o[k - 1]]
    return {p for p in P if D[p] >= thr}          # ties at the threshold: all pairs with D >= D_threshold (G1-V6 iv)


def corrupt(E, f, rng):
    non = [p for p in PAIRS if p not in E]
    E2 = sorted(E)
    if not E2 or not non:
        return set(E)
    s = max(1, min(half_up(f, len(E2)), len(E2), len(non)))
    out = set(rng.sample(E2, s))
    inn = set(rng.sample(non, s))
    return (set(E) - out) | inn


def graph(arm, Dbase, N, q, qr, seed):
    """Graph of one objective from the single-source base. Only Dbase, N, q, qr and the seed stream are inputs."""
    rng = random.Random(seed + 10 ** 6)
    if arm in ('V0', 'V0-v005-order', 'q0'):
        return frozenset()
    E = top(Dbase, q)
    if arm in ('KG', 'NKG-z'):
        return frozenset(E)
    if arm == 'NKG-1/x':
        return frozenset(p for p in PAIRS if Dbase[p] <= N)     # declared independent
    if arm == 'slaba':
        return frozenset(corrupt(E, (1, 10), rng))
    if arm == 'zla':
        return frozenset(corrupt(E, (1, 2), rng))
    P = sum(Dbase[p] > 0 for p in PAIRS)
    k = len(E) if arm == 'los-q' else len(top(Dbase, qr))
    return frozenset(rng.sample(PAIRS, min(k, len(PAIRS))))


def table(g):
    v = g.random(len(PAIRS))
    v[g.random(len(PAIRS)) < .3] = 0
    return {p: float(x) for p, x in zip(PAIRS, v)}


def check_l6():
    print('layout:', [tuple(layout(r).values()) for r in JAHS])
    L = [layout(r) for r in JAHS]
    assert all(x['run'] != x['base'] and x['run'] != x['fold'] and x['base'] != x['fold'] for x in L)
    assert {x['run'] for x in L} == {x['base'] for x in L} == {x['fold'] for x in L} == set(JAHS)
    g = np.random.default_rng([SEED, 1100])
    n = bad_taint = bad_det = changed = content = 0
    for rep in range(300):
        D = {j: table(g) for j in JAHS}
        Nz = {j: float(g.uniform(.02, .2)) for j in JAHS}
        q, qr = int(g.choice((5, 10, 20, 30, 50, 75))), int(g.choice((5, 10, 20, 30, 50, 75)))
        for x in L:
            for arm in ARMS10:
                for seed in (31, 32):
                    n += 1
                    a = graph(arm, D[x['base']], Nz[x['base']], q, qr, seed)
                    bad_det += a != graph(arm, D[x['base']], Nz[x['base']], q, qr, seed)
                    Dx = dict(D)
                    Dx[x['run']], Dx[x['fold']] = table(g), table(g)   # replace the tables of the run instance and of the fold target
                    bad_taint += a != graph(arm, Dx[x['base']], Nz[x['base']], q, qr, seed)
                    if arm in ('KG', 'NKG-z', 'NKG-1/x'):
                        content += 1
                        changed += a != graph(arm, table(g), Nz[x['base']], q, qr, seed)
    print(f'L6 graphs: {n} (arm, instance, seed, table) cases; graph changed after replacing tables of the run instance and fold target: {bad_taint}; non-deterministic: {bad_det}; control: replacing the base table changed {changed}/{content} content graphs')


def check_guard():
    def guard(m):
        if m.get('after_g6b') or not m.get('real_instance', True):
            return True
        if m.get('item') != 'L6':
            return False
        if m.get('b') != 350 or not set(m['seeds']) <= {31, 32} or not set(m['arms']) <= set(ARMS10):
            return False
        return m.get('run') in JAHS and {'run': m['run'], 'base': m.get('base'), 'fold': m.get('fold')} == layout(m['run'])
    ok = dict(item='L6', b=350, seeds=[31, 32], arms=['KG'], run='cifar10', base='colorectal', fold='fashion')
    T = [('poprawny', ok, True), ('baza = instancja runu', dict(ok, base='cifar10'), False), ('baza = cel foldu', dict(ok, base='fashion', fold='colorectal'), False), ('cel foldu = instancja runu', dict(ok, fold='cifar10'), False),
         ('b = 100', dict(ok, b=100), False), ('seed 33', dict(ok, seeds=[33]), False), ('oracle', dict(ok, arms=['oracle-KG']), False), ('FCNet', dict(ok, run='slice'), False), ('bez pozycji', {k: v for k, v in ok.items() if k != 'item'}, False),
         ('test na krajobrazie syntetycznym', dict(real_instance=False), True), ('test ramienia na prawdziwej tablicy bez pozycji', dict(real_instance=True, arms=['KG']), False)]
    print('manifest L6:', len(T), 'cases; wrong decisions', sum(guard(m) != e for _, m, e in T))


ROOT_L5, ROOT_A10 = 'runs/pilot/L5', 'runs/pilot/A10'
FIELDS = ('space', 'arm', 'seed', 'measure', 'history_sha', 'failures')


def check_l5(path, records):
    p = posixpath.normpath(path)
    if p == ROOT_A10 or p.startswith(ROOT_A10 + '/') or not (p == ROOT_L5 or p.startswith(ROOT_L5 + '/')):
        raise PermissionError('path outside L5')
    miss = sorted({f for r in records for f in FIELDS if f not in r})
    return json.dumps(dict(status='pass' if not miss else 'fail', missing=miss), sort_keys=True)


def check_l5_cases():
    g = np.random.default_rng([SEED, 1110])
    mk = lambda: [dict(space='nb201', arm='KG', seed=int(s), measure=float(g.uniform(1, 101)), history_sha=f'{int(g.integers(1 << 60)):x}', failures=0) for s in range(31, 41)]
    same = all(check_l5(ROOT_L5 + '/a.jsonl', mk()) == check_l5(ROOT_L5 + '/a.jsonl', mk()) for _ in range(200))
    r = mk()
    del r[3]['measure']
    bad = 0
    for x in (ROOT_A10 + '/log.jsonl', ROOT_L5 + '/../A10/log.jsonl', 'runs/pilot/other.jsonl'):
        try:
            check_l5(x, mk())
            bad += 1
        except PermissionError:
            pass
    print('L5: same schema, other values -> identical output in 200/200:', same, '; missing field ->', check_l5(ROOT_L5 + '/a.jsonl', r), '; A10 / traversal / other path not refused:', bad)


def m1(c, n, family=True):
    if not family:
        return None
    N_B = sum(1 - F(x, y) ** 2 < F(147, 1000) for x, y in zip(c, n))
    if N_B == 0:
        return None
    if N_B == len(c):
        return f'w {N_B} z {len(c)} przestrzeni |δ| nie mogło osiągnąć marginesu, bo ramiona prawie się nie różnią; równoważność wynika z tej konstrukcji i nie jest niezależnym dowodem neutralności wiedzy'
    return f'w {N_B} z {len(c)} przestrzeni |δ| nie mogło osiągnąć marginesu, bo ramiona prawie się nie różnią; werdykt opiera się głównie na pozostałych'


def check_m1():
    a = m1([56] * 10, [60] * 10)
    b = m1([56] * 9 + [55], [60] * 10)
    Bb = sum(1 - F(x, 60) ** 2 for x in [56] * 10) / 10
    worst = 1 - F(56, 60) ** 2
    print('M1 N_B=10:', 'pozostałych' not in a, 'neutralności' in a, '; N_B=9 uses the other sentence:', 'pozostałych' in b, '; verdict outside family:', m1([56] * 10, [60] * 10, False), '; no stratum:', m1([30] * 10, [60] * 10))
    g = np.random.default_rng([SEED, 1120])
    viol = 0
    for _ in range(20000):
        n = g.integers(20, 61, 10)
        c = [int(g.integers(int(np.ceil(k * .9239)), k + 1)) for k in n]
        B = [1 - F(x, int(y)) ** 2 for x, y in zip(c, n)]
        if all(v < F(147, 1000) for v in B):
            viol += not (sum(B) / 10 < F(147, 1000))
    print('N_B = 10 implies B-bar < .147: violations in 20 000 random tables', viol)


def n4_report(mean_seconds, grid_runs, pilot_seconds, failures, runs):
    forecast = sum(mean_seconds[m] * grid_runs[m] for m in grid_runs)
    return dict(item='N-4', runs=int(runs), failures=int(failures), pilot_seconds=float(f'{pilot_seconds:.2g}'), grid_forecast_seconds=float(f'{forecast:.2g}'))


def check_n4():
    r = n4_report({'P3': 2., 'GP': 50.}, {'P3': 120, 'GP': 60}, 512., 1, 21)
    print('N-4 report fields:', sorted(r), '; example', r)


if __name__ == '__main__':
    t = time.process_time()
    check_l6()
    check_guard()
    check_l5_cases()
    check_m1()
    check_n4()
    print('CPU', round(time.process_time() - t, 1))
```

</details>
