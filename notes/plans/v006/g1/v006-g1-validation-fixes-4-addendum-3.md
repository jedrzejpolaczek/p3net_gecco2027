# v006 G1: trzeci aneks do `v006-g1-validation-fixes-4.md`

Data: 2026-11-23. Aneks niczego nie wdraża i nie zmienia żadnego istniejącego pliku.

**Status.** Pozycje oznaczone **[wybór autora, niezapisany w rejestrze]** autor wybrał, ale nie ma ich jeszcze w `v006-g1-decisions.md`. Wszystko inne pozostaje **[otwarte]**.

Wejście: `v006-g1-validation-fixes-4.md` (**fixes-4**, MD5 `59034e1be2056bfc088155ef3b43729f`), `v006-g1-validation-fixes-4-addendum.md` (**addendum**, MD5 `b85a1264621aa119a74d67c37898edf5`), `v006-g1-validation-fixes-4-addendum-2.md` (**addendum-2**, MD5 `b383feceabd08675dda49ff48bad4aa3`). Każda zmiana wskazuje linię jednego z tych plików. Skróty `rej:N` i `plan:N` jak w fixes-4. Oznaczenia: [SPR] · NIESPRAWDZONE · [WNIOSEK] · [SZACUNEK] · [RACHUNEK].

Pojęcia używane niżej:
- **Ramię G** = jedno z 12 ramion toru G (`fixes-4:1024`), także V0. **G6a** zamraża procedurę, **G6b** zamraża bazy i q.
- **(B)** = test główny, studentyzowana permutacja. **θ** = populacyjny Spearman miary dyskretnej między ramionami na tym samym seedzie.
- **B_k = 1 − s_k²**, gdzie s_k to udział par z identyczną miarą w warstwie k. **N_B** = liczba warstw z B_k < 0,147.
- **L1–L6** = pozycje zamkniętej listy wyjątków (§1).

**NIESPRAWDZONE:**
- FWER (B) dla σ ≠ 1 i ρ > 0,85. Układy z R2-D1 mają σ = 1 i ρ ≤ 0,85, a znana inflacja (B) dotyczyła ρ = 0,95 i σ = 2.
- Błąd kierunku przy małych efektach. W układach R2-D1 fałszywe hipotezy mają δ = 0,20, więc zerowy błąd znaku niewiele tu mówi.
- Czas runów w kodzie v006, koszt ramion G na II-Plus oraz wszystkie wartości ρ, θ, s i σ na benchmarkach.
- Strażnik manifestu i raport L6 sprawdziłem na prototypach. Kodu v006 jeszcze nie ma.

## 0. Podsumowanie

**Co blokuje zamknięcie G1:**
1. **R2-D1, D2, D3, D4, D5, D6 i D21 są nadal [otwarte]** (`fixes-4:1134`), a wybrany pakiet od nich zależy (§8.3).
2. **Plan przy (b-1)** i decyzja o pilotażu s (`fixes-4:1066`).
3. **Zapis wyborów do rejestru**, który wymaga polecenia autora.

**Trzy ustalenia wymagające uwagi:**
- **L6 wymaga JAHS, czyli instancji docelowej.** Raport nie zawiera wartości celu, ale **czas zależy pośrednio od trajektorii**, więc wolno go podać tylko łącznie po ramionach (§1.3).
- **L5 odtworzyłby rekordy A10**, bo używa tych samych seedów i źródeł. Jego rekordy muszą być zamknięte tak samo jak log A10 (§1.2).
- **Zdanie M1 nie ma sensu przy N_B = 10**, bo nie ma wtedy „pozostałych” przestrzeni. Proponuję wariant dla tego przypadku [otwarte] (§4).

**FWER (B):** maksimum **0,0585** w 20 układach, **0 przekroczeń** progu 0,0597, więc ponowny rachunek nie był potrzebny (§5).

## 1. A11: zamknięta lista wyjątków

**[wybór autora, niezapisany w rejestrze]**

### 1.1 Lista

Reguła: **żadnego ramienia G przed G6b**, poza sześcioma pozycjami niżej. Run bez identyfikatora pozycji nie startuje.

| ID | Pozycja | Ramiona | Instancje | Seedy | Moment | Runy | Koszt, worker-h |
|---|---|---|---|---|---|---|---|
| **L1** | Selekcja q wg G1-V4, wyłącznie z W(v) z R2-D4 | NKG-zamknięty (dla q\*), graf losowy (dla q_r\*), 6 wartości q | źródła każdego foldu, `rej:177-181` | 1–30 | między G6a i G6b | ≤ 7 200 | 1,19–1,92 (`fixes-4:1036`) |
| **L2** | Pomiar A10 | V0, q = 0, oraz KG, NKG-zamknięty, losowy przy q ∈ {10, 30} | NB201 cifar100, ImageNet16-120 | 31–60 | po G4, przed G6a | 480 | ≈ 0,08–0,66 [SZACUNEK] |
| **L3** | Pilotaż Y | V0 | NB201 cifar100, ImageNet16-120 | 31–60 | przed G6a | 60 | ≈ 0,01 (`fixes-4:522`) |
| **L4** | Pilotaż s, **tylko jeśli autor go wybierze i poda ramiona** | [otwarte] | NB201 cifar100, ImageNet16-120 (R2-D5) | z puli 31–60 | przed G6a | [otwarte] | ≈ 0,08 (`fixes-4:1040`) |
| **L5** | Pilotaż skryptów analiz na bazie zastępczej | 12 ramion | NB201 cifar100, ImageNet16-120 | 31–40 | w G6a, przed hashem | 240 | ≈ 0,04–0,33 [SZACUNEK] |
| **L6** | Pilotaż kosztu, tylko czas i awarie | 10 ramion, bez dwóch oracle | **JAHS cifar10, colorectal, fashion (instancje docelowe)** | 31–32 | po selekcji q, przed hashem G6b | 60 | ≈ 0,31 [SZACUNEK] |

**Podstawa kosztów.**
- L2 i L5: 0,6–4,93 s/run, jak w `addendum:283`.
- L6: 13,84 s/run JAHS (1 246 s / 90 runów, `plan:46`) + 4,5 s/run pomiaru cieniowego (2,7 worker-h / 2 160 runów, `fixes-4:552`), razem 60 × 18,34 s ≈ 1 100 s.
- L5 i L6 są nowe w sumie kosztu. Pozostałe były już liczone.

**Manifest.** Każdy przebieg ramienia G na prawdziwej instancji przed G6b ma manifest z polami: `item` (L1–L6), `arms`, `instances`, `seeds`, `stage`, hash kodu. Skrypt bez poprawnego `item` albo z ramieniem, instancją lub seedem spoza pozycji **odmawia uruchomienia**. L4 jest zablokowane, dopóki autor go nie wybierze.

**Do potwierdzenia [otwarte].** Rozumiem zakaz jako dotyczący **prawdziwych instancji benchmarków**. Testy poziomu 1 na krajobrazach syntetycznych (G3, G4) uruchamiają ramiona i nie mogą wymagać pozycji z listy. Jeśli test miałby uruchomić ramię na prawdziwej tablicy, potrzebowałby siódmej pozycji.

Prototyp strażnika: 12 przypadków, w tym brak identyfikatora, ramię, instancja i seed spoza pozycji oraz L4 niewybrane, 0 błędnych decyzji [RACHUNEK E].

### 1.2 W dla pozycji

| ID | W |
|---|---|
| **L1** | (i) W(v) z `fixes-4:417`: przed G6b log tylko do pliku objętego hashem, a na wyjściu wyłącznie q\*, q_r\* i liczba awarii; (ii) fold T używa tylko S ≠ T; (iii) selekcja q_r\* czyta z bazy tylko \|P⁺\| (S4); (iv) identyfikator L1 w manifeście |
| **L2** | W z §2 |
| **L3** | (i) tylko V0; (ii) wejście i wyjście jak w R2-D10, Y w hashu G6a; (iii) seedy ⊂ 31–60 |
| **L4** | Bez wyboru autora strażnik odmawia. Po wyborze W do uzupełnienia razem z listą ramion |
| **L5** | (i) baza zastępcza = baza z drugiego źródła NB201, poza bazami końcowymi; (ii) q = 10 dla wszystkich ramion, bez selekcji; (iii) **wyjście tylko: pass/fail każdego skryptu i lista brakujących pól, bez δ, p, median i werdyktów**; (iv) **rekordy L5 zamknięte do G6b jak log A10**; (v) ścieżka K = 9 i K = 10 sprawdzona na danych sztucznych, bo pilotaż ma tylko 2 warstwy |
| **L6** | (i) zapis funkcją, która **nie przyjmuje wartości celów jako argumentu**; (ii) historia i wartości celów nie są zapisywane na dysk; (iii) raport ma dokładnie 4 pola; (iv) czas tylko łącznie po ramionach, seedach i instancjach, 2 cyfry znaczące; (v) wynik nie zmienia q, n, baz, ramion ani hipotez |

**Dlaczego L5 ma zamknięte rekordy [WNIOSEK].** L5 biegnie na tych samych instancjach i seedach 31–40 co A10, a kod jest deterministyczny. Jego rekordy dla wspólnych ramion to więc część surowego logu A10. Bez tego zamknięcia pass/fail dałoby się obejść zwykłym otwarciem pliku.

### 1.3 L6: dlaczego JAHS i co jest w wyniku

**Wymagana instancja docelowa: JAHS cifar10, colorectal i fashion.** JAHS odpowiada za 1 246 z 1 334 s kosztu ramienia (`plan:46`), a ryzyko awarii dotyczy mostu JAHS. Żadne źródło spoza JAHS nie zmierzy tego kosztu, a każdy zbiór JAHS jest celem swojego foldu (`rej:177-179`). Precedens użycia „tylko do kosztu, bez wpływu na wnioskowanie”: `rej:83`.

**Raport L6 ma dokładnie te pola:** `item`, `runs`, `failures`, `worker_seconds_total`.

**Sprawdzenie [RACHUNEK E].** Prototyp zapisu nie dostaje wartości celów. W 200 raportach szukałem 420 000 zapisów wartości celów (pełny, 6 i 4 miejsca po przecinku) i znalazłem **0**.

**Ograniczenie [WNIOSEK].** Raport nie zawiera wartości celu, ale **nie jest od nich statystycznie niezależny**. Ramię podejmuje decyzje na podstawie wartości, więc liczba zapytań pomiaru cieniowego i czas zależą od trajektorii. Średnia liczba zapytań poza budżetem różni się między ramionami od 0 do 929,5 (`fixes-4:543-552`). Czas per ramię zdradzałby więc zachowanie ramienia na instancji docelowej. Dlatego raport podaje jedną sumę po 10 ramionach, 3 instancjach i 2 seedach, z dokładnością do 2 cyfr. Kanał nie znika, ale pozostaje jedna liczba, która służy tylko decyzji budżetowej.

Oracle jest wyłączone, bo jego baza pochodzi z instancji docelowej. Koszt oracle przyjmujemy jak KG i NKG-zamkniętego.

### 1.4 Przed/po

#### X1.1 · `addendum-2:364`
**Przed:**
> Żadnego ramienia G przed G6b. Zamknięta lista wyjątków: (1) selekcja q na źródłach NB201 między G6a i G6b; (2) pomiar A10, jeśli autor go wybierze.

**Po:**
> Żadnego ramienia G przed G6b. Zamknięta lista wyjątków: (L1) selekcja q na źródłach każdego foldu wg G1-V4, między G6a i G6b, wyłącznie z W(v) z R2-D4; (L2) pomiar A10; (L3) pilotaż Y na V0, NB201 cifar100 i ImageNet16-120, seedy 31–60; (L4) pilotaż s, tylko jeśli autor go wybierze i poda ramiona; (L5) pilotaż skryptów analiz w G6a, tylko źródła NB201, seedy 31–60, baza zastępcza; (L6) pilotaż kosztu przed G7, seedy 31–60, zapisuje wyłącznie czas i awarie, bez miar. Manifest każdego przebiegu ma identyfikator pozycji; bez niego skrypt odmawia uruchomienia ramienia G.

#### X1.2 · `addendum-2:387`
**Przed:**
> - **W przy (a):** manifest każdego przebiegu przed G6b ma identyfikator pozycji z listy, a skrypt odmawia uruchomienia ramienia G bez niego. Selekcja JAHS i FCNet nadal używa tylko S ≠ T.

**Po:**
> - **W:** manifest każdego przebiegu przed G6b ma identyfikator L1–L6, a skrypt odmawia uruchomienia ramienia G bez niego albo z ramieniem, instancją lub seedem spoza pozycji. L4 jest zablokowane bez wyboru autora. W poszczególnych pozycji: trzeci aneks §1.2.

#### X1.3 · `addendum-2:390`
**Przed:**
> - **Rekomendacja: (a).** Jako jedyna zachowuje G1-V4 i R2-D10 przy zamkniętej liście. **Blokuje zamknięcie G1.**

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: lista L1–L6 z trzeciego aneksu §1.** Zachowuje G1-V4 i R2-D10. Do zamknięcia G1 potrzebny jest jej zapis w rejestrze.

#### X1.4 · `fixes-4:1041`
**Przed:**
> | **Tor G bez awarii, bez II-Plus** | ≈ 13,8 | **≈ 13,6–14,7 worker-h** |

**Po:**
> | **Tor G bez awarii, bez II-Plus** | ≈ 13,8 | **≈ 14,0–16,0 worker-h** (z A10, L5 i L6; bez L4); zegar ≈ 2,3–2,7 h przy 6 workerach; 2,0–2,3 % z 701,6 h |

## 2. A10: opcja (a) i log zamknięty do G6b

**[wybór autora, niezapisany w rejestrze]** A10 opcja (a). Surowy log jest zamknięty dla wszystkich, także dla autora, **do G6b**.

**Powód [WNIOSEK].** Selekcja q\* i q_r\* odbywa się między G6a i G6b na tych samych źródłach NB201. Otwarcie logu po G6a, a przed selekcją, pokazałoby wartości per q tuż przed wyborem q.

**Algorytm zamknięcia.**
1. Skrypt A10 liczy strefy i B̄\* w pamięci, zapisuje raport i jednorazowo surowy log.
2. Przed G6b wolno wykonać na logu **wyłącznie skrót SHA-256**. Hash G6a go obejmuje.
3. Odczyt logu wymaga manifestu G6b. Pierwsze otwarcie jest zapisywane w dzienniku.

#### X2.1 · `addendum-2:539`
**Przed:**
> **Surowy log (objęty hashem G6a, przed G6a nikt go nie otwiera).**

**Po:**
> **Surowy log (objęty hashem G6a, zamknięty dla wszystkich, także dla autora, do G6b).**

#### X2.2 · `addendum-2:530`
**Przed:**
> Wszystko inne (θ̂, L, U, s, h, wartości per q i per źródło) trafia tylko do surowego logu objętego hashem G6a.

**Po:**
> Wszystko inne (θ̂, L, U, s, h, wartości per q i per źródło) trafia tylko do surowego logu objętego hashem G6a. Log pozostaje zamknięty dla wszystkich, także dla autora, do G6b, bo między G6a i G6b na tych instancjach wybieramy q\*.

#### X2.3 · `addendum-2:523`
**Przed:**
> Przed G6a autor nie może widzieć s, h ani ρ̂ osobno dla każdego q, bo to te same instancje, na których później wybieramy q\*.

**Po:**
> **Przed G6b** nikt, także autor, nie może widzieć s, h ani ρ̂ osobno dla każdego q, bo to te same instancje, na których między G6a i G6b wybieramy q\*.

#### X2.4 · `addendum-2:519`
**Przed:**
> Wartości per q pozostały w surowym logu objętym hashem G6a.

**Po:**
> Wartości per q pozostały w surowym logu objętym hashem G6a i zamkniętym dla wszystkich, także dla autora, do G6b.

#### X2.5 · `addendum-2:554`
**Przed:**
> (vii) log surowy jest objęty hashem G6a; … (xi) skrypty selekcji q\* i q_r\* odmawiają otwarcia surowego logu A10 przed G6b;

**Po:**
> (vii) log surowy jest objęty hashem G6a; (xi) **każdy skrypt, także skrypty selekcji q\* i q_r\* i narzędzia autora, odmawia otwarcia surowego logu A10 przed G6b; jedyną dozwoloną operacją jest SHA-256; pierwsze otwarcie po G6b jest zapisywane w dzienniku**; (xiii) reguła θ̂ z trzeciego aneksu §3 na przypadkach brzegowych. Pozycje (viii), (ix), (x) i (xii) bez zmian.

#### X2.6 · `addendum:299`
**Przed:**
> - **Rekomendacja: (a).** Za ułamek kosztu toru G mówi, które tabele mocy są realistyczne,

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a), pozycja L2 zamkniętej listy.** Za ułamek kosztu toru G mówi, które tabele mocy są realistyczne,

## 3. A10: reguła przedziału dla θ̂

**Problem.** `r6_calc.py` obcina θ̂ do ±0,999999 bez reguły, a `nanmean` pomija źródło bez wariancji. Wtedy θ̂ staje się po cichu korelacją **jednego** źródła, czyli inną wielkością niż zdefiniowana średnia z dwóch źródeł.

**Algorytm.** Wejście: dla kontrastu i q dwa źródła, w każdym n_S par; macierz indeksów bootstrapu; B = 4 000. Wyjście: status, θ̂, L, U, udział ważnych replikacji, liczba obciętych replikacji.

1. **n_S < 3 w którymkolwiek źródle:** status „nieokreślone”.
2. **Źródło bez wariancji** (miara stała w co najmniej jednym ramieniu): status „nieokreślone”. **Nie uśredniamy pozostałego źródła.**
3. θ̂ = średnia ρ̂ z obu źródeł. ρ̂ = ±1 rozpoznajemy dokładnie, porównując rangi, a nie liczby zmiennoprzecinkowe.
4. **θ̂ = +1 albo −1** (oba źródła dokładnie ±1 z tym samym znakiem): status „brzegowy”, L = U = θ̂, bez bootstrapu. +1 daje strefę W, −1 daje A.
5. **Replikacja** jest ważna tylko wtedy, gdy ρ̂\* istnieje w **obu** źródłach. Replikacja stała w jednym lub obu źródłach jest odrzucana w całości.
6. **Mniej niż 95 % ważnych replikacji:** status „nieokreślone”. Próg 95 % to nasza stała, bez źródła.
7. Replikacja z |θ̂\*| ≥ 1 − 10⁻⁶ jest **jawnie** obcinana do ±(1 − 10⁻⁶) przed atanh, a ich liczba trafia do logu.
8. SE\* = odchylenie standardowe atanh(θ̂\*) po ważnych replikacjach. **SE\* = 0: status „nieokreślone”.**
9. L, U = tanh(atanh(θ̂) ∓ 1,645·SE\*).

**Strefa.** „Nieokreślone” ma własne miejsce w kolejności najgorszej strefy po q: **A < nieokreślone < N < P < W**. W planie mocy traktujemy je jak N.

**Przypadki brzegowe** [RACHUNEK E: 2 źródła, n = 30, B = 4 000, seed 20261122].

| Przypadek | Stary kod: θ̂ [L; U] | Nowa reguła | Strefa |
|---|---|---|---|
| oba źródła ρ = +1 | 1,000 [1,000; 1,000] | brzegowy, θ̂ = 1 | W |
| oba źródła ρ = −1 | −1,000 [−1,000; −1,000] | brzegowy, θ̂ = −1 | A |
| ρ = +1 i ρ = −1 | 0,000 [0,000; 0,000] | **nieokreślone (SE\* = 0)** | nieokreślone |
| identyczne ramiona w obu źródłach | 1,000 [1,000; 1,000] | brzegowy, θ̂ = 1 | W |
| jedno źródło: ramię a stałe | **−0,136 [−0,466; 0,227], czyli samo drugie źródło** | **nieokreślone** | nieokreślone |
| jedno źródło: oba ramiona stałe | **−0,136 [−0,468; 0,230], czyli samo drugie źródło** | **nieokreślone** | nieokreślone |
| oba źródła bez wariancji | brak | nieokreślone | nieokreślone |
| jedno źródło: 1 wartość różna od 29 stałych | −0,170 [−0,417; 0,100] | **nieokreślone** (64,0 % ważnych) | nieokreślone |
| jedno źródło: 3 wartości różne od 27 stałych | −0,116 [−0,332; 0,112] | −0,116 [−0,324; 0,102] (96,1 % ważnych) | N |
| jedno źródło: 6 wartości różnych od 24 stałych | 0,021 [−0,208; 0,248] | 0,021 [−0,207; 0,247] (99,8 % ważnych) | N |
| jedno źródło ρ = +1, drugie zwykłe | 0,432 [0,238; 0,593] | bez zmian | P |
| n = 2 | 0,000 [−1,000; 1,000] | **nieokreślone** | nieokreślone |

**Tabela precyzji z `addendum-2:423-435` zostaje bez zmian.** Na tych samych 9 komórkach, tym samym seedzie i pierwszych 100 zbiorach każdej (900 zbiorów) stara i nowa reguła dają identyczne θ̂, L i U (różnica 0), a żadna replikacja nie była nieważna [RACHUNEK E].

**W:**
- (i) Żadne źródło nie jest pomijane przy uśrednianiu ani w θ̂, ani w replikacji.
- (ii) Dwanaście przypadków z tabeli daje podany status i strefę.
- (iii) ρ̂ = ±1 rozpoznawane z rang.
- (iv) Log zawiera status, udział ważnych replikacji i liczbę obciętych replikacji.
- (v) Na danych bez przypadków brzegowych wynik jest równy wynikowi `r6_calc.py` przy tych samych indeksach.
- (vi) Kolejność stref A < nieokreślone < N < P < W, także przy wyborze najgorszej po q.

#### X3.1 · `addendum-2:421`
**Przed:**
> Proponuję **przedział Fishera z SE z bootstrapu**: tanh(atanh(θ̂) ± 1,645·SE\*), SE\* = odchylenie atanh(θ̂\*) w 4 000 replikacjach, seedy losowane w obrębie źródła,

**Po:**
> Proponuję **przedział Fishera z SE z bootstrapu**: tanh(atanh(θ̂) ± 1,645·SE\*), SE\* = odchylenie atanh(θ̂\*) po **ważnych** replikacjach z 4 000, z regułami brzegowymi z trzeciego aneksu §3, seedy losowane w obrębie źródła,

#### X3.2 · `addendum-2:460`
**Przed:**
> | nieokreślone | miara stała w ramieniu | brak strefy dla tej wartości | nie dotyczy | jak N |

**Po:**
> | nieokreślone | n_S < 3, źródło bez wariancji, < 95 % ważnych replikacji albo SE\* = 0 (trzeci aneks §3) | θ nie jest określone; drugie źródło nie zastępuje estymandu | nie dotyczy | jak N; w kolejności najgorszej strefy: A < nieokreślone < N < P < W |

#### X3.3 · `addendum-2:469`
**Przed:**
> Strefa kontrastu to najgorsza strefa po q, w kolejności A < N < P < W. Nieokreślone traktujemy w planie mocy jak N.

**Po:**
> Strefa kontrastu to najgorsza strefa po q, w kolejności A < nieokreślone < N < P < W. Nieokreślone traktujemy w planie mocy jak N.

## 4. TOST: M1

**[wybór autora, niezapisany w rejestrze]** Etykieta według B̄ bez zmian. Gdy N_B > 0, obowiązuje zdanie:

> w N_B z 10 przestrzeni |δ| nie mogło osiągnąć marginesu, bo ramiona prawie się nie różnią; werdykt opiera się głównie na pozostałych

Po angielsku, do tekstu artykułu [propozycja]:

> In {N_B} of the 10 spaces |δ| could not reach the margin because the arms barely differ; the verdict rests mainly on the remaining spaces.

**Algorytm.** B_k = 1 − (c_k / n_k)² w ułamkach dokładnych, N_B = #{k : B_k < 147/1000}. Zdanie jest dołączane przy każdym werdykcie z rodziny „equivalent”. Przy n = 60 warstwa wchodzi do N_B od 56 identycznych par.

**Luka [otwarte].** Przy **N_B = 10** nie ma „pozostałych” przestrzeni, więc druga część zdania jest fałszywa. Wtedy zawsze B̄ < 0,147 i etykieta to „mechanically equivalent”. Proponuję dla tego jednego przypadku: *„w 10 z 10 przestrzeni |δ| nie mogło osiągnąć marginesu, bo ramiona prawie się nie różnią; wynik nie niesie informacji o wielkości efektu”*.

**Sprawdzenie [RACHUNEK E, n = 60].**

| Identyczne pary w warstwach | Etykieta | N_B | B̄ |
|---|---|---|---|
| 10 × 55 | equivalent, low information | 0 | 0,160 |
| 10 × 56 | mechanically equivalent | 10 | 0,129 |
| 3 × 18 + 7 × 58 | equivalent | **7** | 0,319 |
| 7 × 30 + 3 × 59 | equivalent | **3** | 0,535 |
| 9 × 30 + 1 × 56 | equivalent | 1 | 0,688 |
| 10 × 30 | equivalent | 0 | 0,750 |

**W:** (i) N_B liczone w ułamkach dokładnych, także przy nierównych n_k; (ii) zdanie występuje wtedy i tylko wtedy, gdy werdykt należy do rodziny „equivalent” i N_B > 0; (iii) podstawiona liczba N_B jest równa liczbie warstw z B_k < 0,147; (iv) M1 nie zmienia etykiety, werdyktu, CI ani p; (v) przy N_B = 10 szablon nie używa słowa „pozostałych”.

#### X4.1 · `addendum-2:314`
**Przed:**
> | **M1 (rekomendacja)** | Etykieta bez zmian. Przy każdym werdykcie N_B = #{k : B_k < 0,147}. Gdy N_B > 0, obowiązkowe zdanie: „w N_B z 10 przestrzeni ramiona prawie się nie różnią, więc werdykt opiera się głównie na pozostałych” |

**Po:**
> | **M1 [wybór autora, niezapisany w rejestrze]** | Etykieta wg B̄ bez zmian. N_B = #{k : B_k < 0,147}. Gdy N_B > 0, obowiązkowe zdanie: „w N_B z 10 przestrzeni \|δ\| nie mogło osiągnąć marginesu, bo ramiona prawie się nie różnią; werdykt opiera się głównie na pozostałych”. Przypadek N_B = 10: trzeci aneks §4 [otwarte] |

#### X4.2 · `addendum-2:327`
**Przed:**
> Przy M1 także N_B.

**Po:**
> Zawsze także N_B i, gdy N_B > 0, obowiązkowe zdanie M1.

#### X4.3 · `addendum-2:343`
**Przed:**
> - (v) Na danych sztucznych h_k ≤ s_k i |δ̂_k| ≤ B_k.

**Po:**
> - (v) Na danych sztucznych h_k ≤ s_k i |δ̂_k| ≤ B_k.
> - (vi) W dla M1 z trzeciego aneksu §4.

## 5. FWER dla testu (B)

**[wybór autora, niezapisany w rejestrze]** Tylko FWER, bez mocy transferu.

**Reguła ustalona przed danymi.** Układ z FWER > 0,0597 liczymy ponownie na nowym seedzie, R = 20 000. Wynik ≤ 0,060 to „w tolerancji O1”. Wynik > 0,060 to stop do decyzji autora, bez automatycznej zmiany testu.

**Procedura.** Model z R2-D1: kopuła normalna, K = 9, n = 60, σ = 1, fałszywe hipotezy z δ = 0,20. H1 testem (B) przy α = 0,05. Po odrzuceniu H1 na korzyść NKG: Holm dla {H2, H3}. Każdy test (B) ma 1 999 zamian. R = 2 000 na układ, błąd MC 0,0049, seed `[20261122, 900, id układu]`.

**Koszt.** Pilotaż: 25,06 CPU-ms na zbiór, prognoza 1 002 s. Pełny rachunek: 834 s. Razem z pilotażem **876 s ≈ 14,6 CPU-min z limitu 40**.

**FWER [RACHUNEK F].** Kolumny to układy prawdziwych hipotez zerowych.

| ρ | H1, H2, H3 | H2, H3 | H2 | H3 | H1 |
|---|---|---|---|---|---|
| 0 | 0,0490 | 0,0470 | 0,0465 | 0,0560 | 0,0500 |
| 0,5 | 0,0380 | **0,0585** | 0,0550 | 0,0485 | 0,0395 |
| 0,7 | 0,0475 | 0,0420 | 0,0535 | 0,0500 | 0,0460 |
| 0,85 | 0,0560 | 0,0435 | 0,0560 | 0,0555 | 0,0535 |

**Wynik.**
- **Maksimum 0,0585** (ρ = 0,5, prawdziwe H2 i H3).
- **Przekroczenia progu 0,0597: 0 z 20.** Rachunek R = 20 000 z reguły nie był potrzebny, więc nie został uruchomiony.
- **Błąd kierunku: maksimum 0,0585.** Odrzucenia fałszywej hipotezy ze złym znakiem: 0 we wszystkich układach. Przy δ = 0,20 taki błąd jest praktycznie niemożliwy, więc ten wynik nie sprawdza błędu kierunku dla małych efektów.

**Zakres wniosku [WNIOSEK].** FWER (B) mieści się w tolerancji O1 **dla układów R2-D1**, czyli σ = 1 i ρ ≤ 0,85. Inflacja (B) widoczna w porównaniu-3 dotyczyła σ = 2 i ρ = 0,95, a tego zakresu ten rachunek nie obejmuje.

#### X5.1 · `addendum-2:180`
**Przed:**
> **FWER i tabele mocy transferu z R2-D1 (`fixes-4:240-326`) policzono dla (A), więc dla testu głównego (B) są przybliżeniem** i obowiązują dla σ = 1. Koszt przeliczenia: drugi aneks §1.4.

**Po:**
> **FWER dla (B) policzono w trzecim aneksie §5: maks. 0,0585, 0 przekroczeń 0,0597 (σ = 1, ρ ≤ 0,85). Tabele mocy transferu z R2-D1 (`fixes-4:250-326`) są wyznaczone dla (A) i nie są przeliczane** [wybór autora, niezapisany w rejestrze].

#### X5.2 · `fixes-4:250`
**Przed:**
> **Moc wniosku o transferze (H1, H2 i H3 odrzucone na korzyść NKG)** [RACHUNEK P, 5 000 powtórzeń na komórkę, błąd MC ≤ 0,007].

**Po:**
> **Moc wniosku o transferze (H1, H2 i H3 odrzucone na korzyść NKG), wyznaczona dla (A) = T-δ, a nie dla testu głównego (B)** [RACHUNEK P, 5 000 powtórzeń na komórkę, błąd MC ≤ 0,007].

#### X5.3 · `fixes-4:240`
**Przed:**
> **FWER przy wspólnych seedach** [RACHUNEK P, model kopuły normalnej, 9 warstw × 60 par, 20 000 powtórzeń, błąd MC ≈ 0,0015, seed 20261122]. Każda komórka: T-δ / van Elteren.

**Po:**
> **FWER przy wspólnych seedach, dla (A) = T-δ i van Elterena** [RACHUNEK P, model kopuły normalnej, 9 warstw × 60 par, 20 000 powtórzeń, błąd MC ≈ 0,0015, seed 20261122]. Każda komórka: T-δ / van Elteren. **FWER testu głównego (B): trzeci aneks §5.**

#### X5.4 · `addendum-2:247`
**Przed:**
> FWER i tabele mocy transferu R2-D1 (`fixes-4:240-326`) dotyczą (A) i **są dla (B) przybliżeniem**.

**Po:**
> FWER dla (B) policzono w trzecim aneksie §5. Tabele mocy transferu R2-D1 (`fixes-4:250-326`) są wyznaczone dla (A) i z wyboru autora nie są przeliczane. Wiersze „Moc transferu” i „Razem” poniżej pokazują koszt, którego nie poniesiono.

## 6. Pakiet decyzji

**[wybór autora, niezapisany w rejestrze]** A2 (b) z logiem, A3 z `transfer_q`, A4 (a), A5 (a), A7 (a), A8-I (b) z seedami 182–211, A8-II (a), A9 (a).

#### X6.1 · `fixes-4:855`
**Przed:**
> - **Rekomendacja: (b).** Usuwa błąd z punktu 10a

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (b) z logiem niezgodności (`addendum:390-413`).** Usuwa błąd z punktu 10a

#### X6.2 · `fixes-4:889`
**Przed:**
> - **Rekomendacja: (a).** Wszystkie q z plateau są na NB201 nieodróżnialne,

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a) z algorytmem `transfer_q` (`addendum:324-388`), warunkowo względem R2-D21 (b).** Wszystkie q z plateau są na NB201 nieodróżnialne,

#### X6.3 · `fixes-4:905`
**Przed:**
> - **Rekomendacja: (a).** Jest jedyną opcją spełniającą R2-D5 bez wyjątku.

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a).** Jest jedyną opcją spełniającą R2-D5 bez wyjątku.

#### X6.4 · `fixes-4:924`
**Przed:**
> - **Rekomendacja: (a).** Koszt poznajemy przed zamrożeniem n,

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a), z ujawnieniem w sekcji „Pomiary projektowe przed G6a”.** Koszt poznajemy przed zamrożeniem n,

#### X6.5 · `fixes-4:915`
**Przed:**
> | G1-O4, `plan:35` (wyjątek), P11 |

**Po:**
> | G1-O4, `plan:35` (wyjątek), sekcja „Pomiary projektowe przed G6a” w prerejestracji |

#### X6.6 · `fixes-4:919`
**Przed:**
> autor decyduje jawnie przed G6a, a zmiana trafia do P11.

**Po:**
> autor decyduje jawnie przed G6a, a zmiana trafia do sekcji „Pomiary projektowe przed G6a” w prerejestracji.

#### X6.7 · `fixes-4:926`
**Przed:**
> Wpływ ujawniamy w P11.

**Po:**
> Wpływ ujawniamy w sekcji „Pomiary projektowe przed G6a” prerejestracji.

#### X6.8 · `fixes-4:1144`
**Przed:**
> Ewentualna zmiana n jest jawną decyzją budżetową autora, z wpisem do P11 |

**Po:**
> Ewentualna zmiana n jest jawną decyzją budżetową autora, z wpisem do sekcji „Pomiary projektowe przed G6a” |

#### X6.9 · `fixes-4:943`
**Przed:**
> - **Rekomendacja: (a).** Zachowuje znaczenie oracle z G1-O10

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a), 28 par.** Zachowuje znaczenie oracle z G1-O10

#### X6.10 · `fixes-4:964`
**Przed:**
> - **Rekomendacja: (b).** Nie wymaga wyjątku od `rej:95`

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: A8-I (b), seedy 182–211.** Nie wymaga wyjątku od `rej:95`

#### X6.11 · `addendum:444`
**Przed:**
> - **Rekomendacja: (a).** G1-V11 i plan już ustalają te seedy,

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: A8-II (a), jawny wyjątek dla 62–91.** G1-V11 i plan już ustalają te seedy,

#### X6.12 · `fixes-4:1002`
**Przed:**
> - **Rekomendacja: (a).** Trzyma wniosek na poziomie tego, co testujemy,

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a).** Trzyma wniosek na poziomie tego, co testujemy,

**Proponowany wpis do prerejestracji dla A5, w tej samej sekcji co A10 [otwarte]:**

> Przed G6a wykonano 8 treningów pilotażowych na CIFAR-100, z kontekstów spoza listy bazy, wyłącznie w celu oszacowania czasu GPU. Odczytano tylko łączny i średni czas oraz liczbę awarii. Treningi nie weszły do bazy. Zmiany n po pilotażu: {brak / decyzja z uzasadnieniem}.

## 7. Stan decyzji

| ID | Stan | Obowiązująca treść (plik:linia) | Blokuje G1 |
|---|---|---|---|
| **A1** | wybór autora, niezapisany | (B) po O1: `addendum-2:95-111`, wyniki reguł `addendum-2:42-52`, MDE `addendum-2:134-149`; FWER: `addendum-3:286-338` | tak, do zapisu |
| **A2** | wybór autora, niezapisany | (b): `fixes-4:813-857`, log `addendum:390-413` | nie; karta NKG-1/x |
| **A3** | wybór autora, niezapisany, warunkowo od R2-D21 (b) | `addendum:324-388` | nie; karta NHB i II-Plus |
| **A4** | wybór autora, niezapisany | (a): `fixes-4:893-907` | tak, do zapisu |
| **A5** | wybór autora, niezapisany | (a): `fixes-4:909-926` ze zmianami X6.4–X6.8 | nie; start treningów |
| **A6** | nie jest decyzją | cytaty: `fixes-4:195-212`; PDF-y i wpisy nadal do uzupełnienia | nie; blokuje użycie w tekście |
| **A7** | wybór autora, niezapisany | (a): `fixes-4:928-945` | nie; karta oracle |
| **A8-I** | wybór autora, niezapisany | (b), 182–211: `fixes-4:947-966` | tak, do zapisu |
| **A8-II** | wybór autora, niezapisany | (a), 62–91: `addendum:419-446`; zdanie do `CLAUDE.md` po poleceniu | tak, do zapisu |
| **A9** | wybór autora, niezapisany | (a): `fixes-4:968-1004`, `addendum:476-501` | tak, do zapisu |
| **A10** | wybór autora, niezapisany | `addendum:240-301`, `addendum-2:394-568`, `addendum-3:118-169` i `addendum-3:171-235` | nie; karta pilotaży |
| **A11** | wybór autora, niezapisany | lista L1–L6: `addendum-3:35-116` | **tak**, do zapisu; L4 [otwarte] |
| **TOST** | wybór autora, niezapisany | `addendum-2:258-343` | nie |
| **T/T′** | wybór autora, niezapisany | `addendum-2:345-353` | nie |
| **M1** | wybór autora, niezapisany; N_B = 10 [otwarte] | `addendum-3:237-284` | nie |
| **R2-D1–D6, D21** | **[otwarte]** | `fixes-4:216-462, 706-736` | **tak** |
| **Plan (b-1), pilotaż s** | **[otwarte]** | `fixes-4:1066`, `plan:35` | **tak** |
| Pozostałe R2-D7–D20, R2-Pn | [otwarte] | fixes-4 §3–§4 | nie wg `fixes-4:1134` |

„Do zapisu” oznacza, że wybór jest podjęty, ale G1 nie może zostać zamknięte, dopóki autor nie poleci wpisania go do rejestru.

## 8. Podsumowanie

### 8.1 Liczby zmienione względem drugiego aneksu

| Liczba | Drugi aneks | Ten aneks |
|---|---|---|
| FWER testu (B) | niepoliczone | **maks. 0,0585**, 0 z 20 powyżej 0,0597 |
| Błąd kierunku (B) | niepoliczony | **maks. 0,0585**; błąd znaku fałszywej hipotezy 0 |
| Pozycje listy wyjątków | 2 | **6** (L4 warunkowa) |
| Runy przed G6b, poza selekcją | 480 | **840** (480 + 60 + 240 + 60), bez L4 |
| Koszt toru G | ≈ 13,7–15,4 worker-h | **≈ 14,0–16,0 worker-h** (+ L5 ≈ 0,04–0,33, + L6 ≈ 0,31) |
| Zegar przy 6 workerach | ≈ 2,3–2,6 h | **≈ 2,3–2,7 h** |
| Udział w 701,6 h | 1,9–2,2 % | **2,0–2,3 %** |
| Zamknięcie logu A10 | do G6a | **do G6b** |
| Kolejność stref A10 | A < N < P < W | **A < nieokreślone < N < P < W** |
| Status tabel mocy transferu | przybliżenie, koszt przeliczenia ≈ 4,9–12,7 CPU-h łącznie z FWER | **wyznaczone dla (A), bez przeliczenia** |

**Bez zmian:** 12 ramion, 6 720 runów głównych, ≤ 7 200 selekcji, 3 420 runów P4, MDE i moce (B), tabela precyzji A10, GPU 136–313 GPU-h.

### 8.2 Pozostałe sprzeczności

| Sprawa | Na czym polega | Stan |
|---|---|---|
| **L6 ↔ `CLAUDE.md` §3 (nowe spojrzenia na instancje docelowe)** | L6 uruchamia ramiona na JAHS przed G6b. Raport nie ma wartości celu, ale czas zależy pośrednio od trajektorii | wybór autora; ograniczony do jednej sumy; ujawnić w prerejestracji |
| **`plan:35` ↔ L2, L3, L5, L6, A5** | lista pomiarów przed G6 w planie ich nie wymienia | wymaga zmiany planu po poleceniu |
| **N-4 (`plan:114`) ↔ zakres listy** | N-4 uruchamia „każdą metodę” na II-Plus, czyli instancji docelowej, przed prerejestracją. Lista obejmuje tylko ramiona G, więc N-4 nie ma ograniczenia wyjścia | **[otwarte]**; proponuję ten sam raport co L6 |
| **Koszt ramion G na II-Plus** | L6 mierzy tylko JAHS | [otwarte]; bez tego koszt G7 na II-Plus pozostaje NIESPRAWDZONY |
| **Testy poziomu 1 ↔ zakaz** | zakaz literalnie obejmowałby uruchamianie ramion w testach | do potwierdzenia: dotyczy tylko prawdziwych instancji (§1.1) |
| **M1 przy N_B = 10** | „pozostałe” przestrzenie nie istnieją | [otwarte], wariant w §4 |
| **A3 ↔ R2-D21** | A3 ma sens tylko przy progu k ≥ 3; przy R2-D21 (a) sprawa znika (`fixes-4:888`) | R2-D21 [otwarte] |
| **Pakiet ↔ R2-D1–D6** | A4, A5, A7, A8, A9, A10 i A11 opierają się na otwartych decyzjach | wybór warunkowy; blokuje G1 |
| **Próg 0,060 i próg 0,2775 ↔ `CLAUDE.md` §3** | ustalone po obejrzeniu wyników | wybór autora; ujawnione |
| **A5 ↔ R2-D5** | pilotaż czyta czas z CIFAR-100, a decyzje globalne mają pochodzić z NB201 | bez automatycznej zmiany n |
| **A8-I ↔ A8-II, A2 (b) ↔ b ≤ 100, A3 ↔ A9, A9 (a) ↔ recenzent o q = 0 vs V0** | jak w `addendum:537-541` | bez zmian |

### 8.3 Co blokuje zamknięcie G1

1. **Decyzje [otwarte]:** R2-D1, D2, D3, D4, D5, D6, D21.
2. **Plan przy (b-1) i pilotaż s.**
3. **Zapis do rejestru:** A1, A4, A8-I, A8-II, A9 i A11.
4. **Do potwierdzenia przy zapisie A11:** zakres zakazu względem testów syntetycznych.

Nie blokują G1, ale blokują dalsze etapy: A2 (karta NKG-1/x), A3 (karta NHB i II-Plus), A5 (start treningów), A7 (karta oracle), A10 (karta pilotaży), N-4 na II-Plus oraz PDF-y źródeł przed użyciem w tekście.

### 8.4 Czego nadal nie policzono

- FWER (B) przy σ ≠ 1 i ρ > 0,85.
- Błąd kierunku (B) przy małych efektach.
- Moc transferu dla (B), z wyboru autora.
- Pełna krzywa mocy (B). MDE(B) to poprawka pierwszego rzędu.
- Rozmiar z R = 10 000 w komórkach, które nie przekroczyły 0,0638.
- T′ w teście (B) i w bootstrapie.
- Błąd TOST między s = 0,85 a 0,90 oraz między 0,90 a 0,924.
- Rozkład strefy najgorszej po dwóch wartościach q w A10.
- Czas runów w kodzie v006, koszt ramion G na II-Plus.
- Symulacja KG z leniwą dominacją.
- Wartości ρ, θ, s i σ na benchmarkach.
- Lektura źródeł statystycznych.

## Załącznik: rachunki

Wszystko poza repozytorium, wyłącznie dane syntetyczne, seed główny 20261122. Środowisko: Python 3.13.5, NumPy 2.3.4, SciPy 1.16.2, pandas 2.3.3, `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1`. Katalog roboczy musi zawierać `pt2.py` (SHA-256 `3cfa09ef…`), `pt3.py` (`ca8f29b3…`), `r4_power.py` (`c6e3cd5c…`) oraz `r6_spop.csv` (drugi aneks).

```
python r7_fwer.py pilot     # pilotaż kosztu i prognoza
python r7_fwer.py full      # F: FWER (B), 20 układów, R = 2 000
python r7_fwer.py recheck   # reguła R = 20 000; tu bez przekroczeń, więc nic nie liczy
python r7_edge.py           # E: przypadki brzegowe θ̂, M1, strażnik manifestu, raport L6
```

**Koszt:** FWER 876 CPU-s ≈ 14,6 CPU-min z limitu 40 (księga `r7_ledger.json`), `r7_edge.py` ≈ 15 CPU-s na przebieg.

SHA-256: `r7_fwer.py` `894de093b8b7667db2f00727c7700f5898b7f8017d049861cacbdccc02f2dedc`; `r7_edge.py` `f2d1a426c1f88d7824c9a79cc50938bfededa04a77b010bbf8f9a4cfd6a4f740`; `r7_fwer.csv` `96a446402364dcaa77f8c5123327f66fc99229e39cecf568b4a698d759884eba`; `r7_edge.csv` `5418f244ee6252e2c4e9cb3c04d3e41701437e44d7097fdb6e92fa4b214398c4`.

<details><summary>r7_fwer.py</summary>

```python
"""FWER of gate H1 -> Holm{H2,H3} with test (B). SYNTHETIC ONLY (model of fixes-4 R2-D1: Gaussian copula, K = 9, n = 60, shift delta = .20
for false hypotheses). Master seed 20261122. CPU of all processes is summed in r7_ledger.json; limit 2400 s.
Usage: r7_fwer.py pilot | full | recheck
Rule fixed before the data: FWER > .0597 at R = 2 000 -> recompute on a new seed, R = 20 000; <= .060 'within O1 tolerance'; > .060 stop."""
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd

import pt3
import r4_power as Q

SEED, LIMIT, LEDGER = 20261122, 2400., 'r7_ledger.json'
CFG = [('H1,H2,H3', (1, 2, 3)), ('H2,H3', (2, 3)), ('H2', (2,)), ('H3', (3,)), ('H1', (1,))]
RHOS = (0, .5, .7, .85)
CELLS = [(i, r, n, u) for i, (r, (n, u)) in enumerate((r, c) for r in RHOS for c in CFG)]
FLAG, TOL = .0597, .060


def spent():
    return sum(json.load(open(LEDGER)).values()) if os.path.exists(LEDGER) else 0.


def book(stage, cpu):
    s = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}
    s[f'{stage}_{int(time.time())}'] = cpu
    json.dump(s, open(LEDGER, 'w'))
    print(f'[{stage}] CPU {cpu:.1f} s; total {spent():.1f} of {LIMIT:.0f} s', flush=True)


def counts(g, a, b):
    W, gv, sT, sV = pt3.core(a, b)
    return pt3.perm3(g, W, gv, sT, sV), sT


def batch(g, rho, sh, nulls, m):
    a, bs = Q.arms(g, m, rho, sh)
    a = a.astype(np.float32)
    bs = [x.astype(np.float32) for x in bs]
    c1, t1 = counts(g, a, bs[0])
    r1 = c1 <= 99                      # p <= .05
    gate = r1 & (t1 > 0)
    r2, r3 = np.zeros(m, bool), np.zeros(m, bool)
    t2, t3 = np.zeros(m), np.zeros(m)
    idx = np.where(gate)[0]
    if len(idx):
        c2, u2 = counts(g, a[idx], bs[1][idx])
        c3, u3 = counts(g, a[idx], bs[2][idx])
        t2[idx], t3[idx] = u2, u3
        r2[idx] = ((c2 <= c3) & (c2 <= 49)) | ((c3 <= c2) & (c3 <= 49) & (c2 <= 99))  # Holm: p_min <= .025, then p <= .05
        r3[idx] = ((c3 <= c2) & (c3 <= 49)) | ((c2 <= c3) & (c2 <= 49) & (c3 <= 99))
    R, T = {1: r1, 2: r2, 3: r3}, {1: t1, 2: t2, 3: t3}
    fw = np.zeros(m, bool)
    wrong = np.zeros(m, bool)
    for j in (1, 2, 3):
        if j in nulls:
            fw |= R[j]
        else:
            wrong |= R[j] & (T[j] < 0)     # false hypothesis (true effect > 0) rejected with the wrong sign
    return int(fw.sum()), int((fw | wrong).sum()), int(wrong.sum())


def cell(x):
    i, rho, name, nulls, R, key = x
    t0 = time.process_time()
    sh = [0. if j in nulls else Q.shift_for(.20) for j in (1, 2, 3)]
    g = np.random.default_rng([SEED, key, i])
    e = np.zeros(3, int)
    for k in range(0, R, 50):
        e += batch(g, rho, sh, nulls, min(50, R - k))
    return dict(cell=i, rho=rho, nulls=name, R=R, fwer=e[0] / R, dir_err=e[1] / R, wrong_sign=e[2] / R, _pid=os.getpid(), _cpu=time.process_time(), _dt=time.process_time() - t0)


def run(jobs, procs=8):
    with Pool(procs) as p:
        o = p.map(cell, jobs, chunksize=1)
    cpu = {}
    for r in o:
        cpu[r['_pid']] = max(cpu.get(r['_pid'], 0), r['_cpu'])
    return o, sum(cpu.values()) + time.process_time()


def pilot():
    o, cpu = run([(i, r, n, u, 50, 899) for i, r, n, u in CELLS])
    rate = sum(x['_dt'] for x in o) / (len(o) * 50)
    full = rate * 20 * 2000
    per = {x['nulls']: 0 for x in o}
    print(f'pilot: {rate * 1000:.2f} CPU-ms per dataset; full 40 000 datasets {full:.0f} s; one recheck R = 20 000 up to {rate * 20000 * 1.6:.0f} s; spent so far {spent() + cpu:.0f} s of {LIMIT:.0f}')
    json.dump(dict(rate=rate), open('r7_rate.json', 'w'))
    book('pilot', cpu)


def full():
    rate = json.load(open('r7_rate.json'))['rate']
    fc = rate * 40000 * 1.25 + 30
    print(f'forecast {fc:.0f} s', flush=True)
    if spent() + fc > LIMIT:
        sys.exit(f'STOP before full run: forecast {spent() + fc:.0f} s > {LIMIT:.0f} s')
    o, cpu = run([(i, r, n, u, 2000, 900) for i, r, n, u in CELLS])
    d = pd.DataFrame([{k: v for k, v in x.items() if not k.startswith('_')} for x in o])
    d['flag'] = d.fwer > FLAG
    d.to_csv('r7_fwer.csv', index=False)
    print(d.round(4).to_string(index=False))
    print('max FWER', d.fwer.max(), '; flagged', int(d.flag.sum()), '; max directional error', d.dir_err.max(), '; max wrong-sign', d.wrong_sign.max())
    book('full', cpu)


def recheck():
    d = pd.read_csv('r7_fwer.csv')
    f = d[d.flag]
    if f.empty:
        print('no cell above .0597: no recheck')
        return
    rate = json.load(open('r7_rate.json'))['rate']
    fc = rate * 20000 * len(f) * 1.6 + 30
    print(f'{len(f)} flagged cells; forecast {fc:.0f} s', flush=True)
    if spent() + fc > LIMIT:
        sys.exit(f'STOP before recheck: forecast {spent() + fc:.0f} s > {LIMIT:.0f} s')
    M = {i: (r, n, u) for i, r, n, u in CELLS}
    o, cpu = run([(int(c), *M[int(c)], 20000, 910) for c in f.cell], procs=min(8, max(2, len(f) * 2)))
    x = pd.DataFrame([{k: v for k, v in r.items() if not k.startswith('_')} for r in o])
    x['verdict'] = np.where(x.fwer <= TOL, 'within O1 tolerance', 'STOP: author decision')
    x.to_csv('r7_fwer_recheck.csv', index=False)
    print(x.round(4).to_string(index=False))
    book('recheck', cpu)


if __name__ == '__main__':
    {'pilot': pilot, 'full': full, 'recheck': recheck}[sys.argv[1]]()
```

</details>

<details><summary>r7_edge.py</summary>

```python
"""Third addendum: A10 interval rule on boundary cases, M1 sentence rule, pre-G6b manifest guard, position (6) report. SYNTHETIC ONLY.
Master seed 20261122. Usage: r7_edge.py"""
import json
import random
import sys
import time
from fractions import Fraction as F

import numpy as np
import pandas as pd
from scipy.stats import rankdata

import pt2 as P

sys.stdout.reconfigure(encoding='utf-8')
SEED, CLIP, MIN_VALID, MIN_N = 20261122, 1 - 1e-6, .95, 3


def sp(u, w):
    ru, rw = rankdata(u, axis=-1), rankdata(w, axis=-1)
    ru, rw = ru - ru.mean(-1, keepdims=True), rw - rw.mean(-1, keepdims=True)
    with np.errstate(invalid='ignore', divide='ignore'):
        return (ru * rw).sum(-1) / np.sqrt((ru ** 2).sum(-1) * (rw ** 2).sum(-1))


def theta_old(a, b, I):
    """Interval exactly as in r6_calc.cell_cover (nanmean over sources, silent clipping)."""
    B = I.shape[0]
    est = np.nanmean(sp(a, b))
    bs = np.nanmean(sp(np.take_along_axis(np.repeat(a[None], B, 0), I, 2), np.take_along_axis(np.repeat(b[None], B, 0), I, 2)), 1)
    c = np.clip(est, -.999999, .999999)
    se = np.nanstd(np.arctanh(np.clip(bs, -.999999, .999999)), ddof=1)
    return est, np.tanh(np.arctanh(c) - 1.645 * se), np.tanh(np.arctanh(c) + 1.645 * se)


def theta_ci(a, b, I):
    """Rule of the third addendum. a, b: (S, n) paired measures, I: (B, S, n) bootstrap indices."""
    S, n = a.shape
    out = dict(est=np.nan, L=np.nan, U=np.nan, valid=np.nan, clipped=0)
    if n < MIN_N:
        return dict(out, status='undefined', why='n < 3')
    r = sp(a, b)
    if np.isnan(r).any():
        return dict(out, status='undefined', why='source without variance')
    ra, rb = rankdata(a, axis=1), rankdata(b, axis=1)
    plus, minus = (ra == rb).all(1), (ra == n + 1 - rb).all(1)
    r = np.where(plus, 1., np.where(minus, -1., r))
    est = float(r.mean())
    if plus.all() or minus.all():
        return dict(out, est=est, L=est, U=est, valid=1., status='boundary', why='theta = +1' if plus.all() else 'theta = -1')
    B = I.shape[0]
    x = sp(np.take_along_axis(np.repeat(a[None], B, 0), I, 2), np.take_along_axis(np.repeat(b[None], B, 0), I, 2))
    ok = ~np.isnan(x).any(1)
    v = float(ok.mean())
    if v < MIN_VALID:
        return dict(out, est=est, valid=v, status='undefined', why='valid replicates < 95 %')
    t = x[ok].mean(1)
    cl = int((np.abs(t) >= CLIP).sum())
    z = np.arctanh(np.clip(t, -CLIP, CLIP))
    se = float(z.std(ddof=1))
    if se == 0 or se < 1e-12:
        return dict(out, est=est, valid=v, clipped=cl, status='undefined', why='SE* = 0')
    c = np.arctanh(np.clip(est, -CLIP, CLIP))
    return dict(est=est, L=float(np.tanh(c - 1.645 * se)), U=float(np.tanh(c + 1.645 * se)), valid=v, clipped=cl, status='ok', why='')


def zone(q):
    if q['status'] == 'undefined':
        return 'nieokreślone'
    L, U = q['L'], q['U']
    return 'A' if U < 0 else 'W' if L >= .5 else 'P' if U >= .5 else 'N'


ORDER = {'A': 0, 'nieokreślone': 1, 'N': 2, 'P': 3, 'W': 4}


def worst(z):
    return min(z, key=ORDER.get)


def edge():
    g = np.random.default_rng([SEED, 1000])
    n = 30
    up, dn = np.arange(1, n + 1), np.arange(n, 0, -1)
    x1, y1, x2, y2 = (g.integers(1, 90, n) for _ in range(4))
    one = np.ones(n, int)
    near = lambda m: np.r_[np.ones(n - m, int), np.arange(2, m + 2)]
    C = {'oba źródła ρ = +1': ((up, up), (up, up)),   # ((a in S1, a in S2), (b in S1, b in S2))
         'oba źródła ρ = −1': ((up, up), (dn, dn)),
         'ρ = +1 i ρ = −1': ((up, up), (up, dn)),
         'identyczne ramiona (s = 1) w obu źródłach': ((x1, x2), (x1, x2)),
         'jedno źródło: ramię a stałe': ((one, x2), (y1, y2)),
         'jedno źródło: oba ramiona stałe': ((one, x2), (one, y2)),
         'oba źródła bez wariancji': ((one, one), (one, one)),
         'jedno źródło: 1 wartość różna od 29 stałych': ((near(1), x2), (x1, y2)),
         'jedno źródło: 3 wartości różne od 27 stałych': ((near(3), x2), (x1, y2)),
         'jedno źródło: 6 wartości różnych od 24 stałych': ((near(6), x2), (x1, y2)),
         'jedno źródło ρ = +1, drugie zwykłe': ((up, x2), (up, y2)),
         'n = 2': ((np.array([1, 2]), np.array([1, 2])), (np.array([1, 2]), np.array([2, 1])))}
    rows = []
    for k, ((a1, a2), (b1, b2)) in C.items():
        a, b = np.array([a1, a2], float), np.array([b1, b2], float)
        I = np.random.default_rng([SEED, 730, len(rows)]).integers(0, a.shape[1], (4000, 2, a.shape[1]))
        q = theta_ci(a, b, I)
        with np.errstate(all='ignore'):
            import warnings
            with warnings.catch_warnings():
                warnings.simplefilter('ignore')
                e, lo, hi = theta_old(a, b, I)
        rows.append(dict(case=k, old_est=e, old_L=lo, old_U=hi, status=q['status'], why=q['why'], est=q['est'], L=q['L'], U=q['U'], valid=q['valid'], clipped=q['clipped'], zone=zone(q)))
    d = pd.DataFrame(rows)
    d.to_csv('r7_edge.csv', index=False)
    pd.set_option('display.width', 250)
    print(d.round(3).to_string(index=False))


def replay():
    s = pd.read_csv('r6_spop.csv')
    L = [(r, 1, 0) for r in (0, .5, .7, .85, .95)] + [(.5, 2, 0), (.85, 2, 0), (.5, 1, .3), (.85, 1, .3)]
    mx, inv, und = 0., 0, 0
    tot = 0
    for i, (r, sg, t) in enumerate(L):
        c = s[(s.rho == r) & (s.sigma == sg) & (s.ties == t)].iloc[0]
        g = np.random.default_rng([SEED, 810, i])
        for _ in range(100):
            a, b = P.gen(g, 1, r, sg, c.tau, c.mu, 2, 30)
            a, b = a[0], b[0]
            I = g.integers(0, 30, (1000, 2, 30))
            e, lo, hi = theta_old(a, b, I)
            q = theta_ci(a, b, I)
            tot += 1
            if q['status'] != 'ok':
                und += 1
                continue
            inv += q['valid'] < 1
            mx = max(mx, abs(e - q['est']), abs(lo - q['L']), abs(hi - q['U']))
    print(f'replay of the 9 cells of r6 (same seed, first 100 datasets each): {tot} datasets; non-ok status {und}; datasets with an invalid replicate {inv}; max |old - new| {mx:.2e}')


def m1(c, n, m=F(147, 1000)):
    b = [1 - F(x, y) ** 2 for x, y in zip(c, n)]
    N_B = sum(x < m for x in b)
    Bb = sum(b) / len(b)
    lab = 'mechanically equivalent' if Bb < m else 'equivalent, low information' if Bb <= F(2775, 10000) else 'equivalent'
    return lab, N_B, float(Bb)


def m1_check():
    print('M1 (identical pairs per stratum, n = 60 -> label, N_B, B-bar):')
    for nm, c in (('10 x 55', [55] * 10), ('10 x 56', [56] * 10), ('3 x 18 + 7 x 58', [18] * 3 + [58] * 7), ('7 x 30 + 3 x 59', [30] * 7 + [59] * 3), ('10 x 30', [30] * 10), ('9 x 30 + 1 x 56', [30] * 9 + [56])):
        print(' ', nm, '->', m1(c, [60] * 10))
    print('  boundary of B_k < .147 at n = 60: c = 55 ->', float(1 - F(55, 60) ** 2) < .147, '; c = 56 ->', float(1 - F(56, 60) ** 2) < .147)
    print('  unequal n: c/n = 51/55 ->', float(1 - F(51, 55) ** 2), ', counted:', 1 - F(51, 55) ** 2 < F(147, 1000))


NB = {'nb201-cifar100', 'nb201-imagenet16-120'}
TARGET_JAHS = {'jahs-cifar10', 'jahs-colorectal', 'jahs-fashion'}
ALL_ARMS = {'V0', 'V0-v005-order', 'KG', 'NKG-z', 'q0', 'NKG-1/x', 'los-q', 'slaba', 'zla', 'los-qr', 'oracle-KG', 'oracle-NKG'}
LIST = {'L1': dict(arms={'NKG-z', 'los-qr'}, seeds=set(range(1, 31)), inst=None), 'L2': dict(arms={'V0', 'q0', 'KG', 'NKG-z', 'los-q'}, seeds=set(range(31, 61)), inst=NB),
        'L3': dict(arms={'V0'}, seeds=set(range(31, 61)), inst=NB), 'L5': dict(arms=ALL_ARMS, seeds=set(range(31, 41)), inst=NB),
        'L6': dict(arms=ALL_ARMS - {'oracle-KG', 'oracle-NKG'}, seeds={31, 32}, inst=TARGET_JAHS)}


def guard(m, l4_enabled=False):
    """True = the run may start. Before G6b every run of a G arm on a real instance needs a list position."""
    if m.get('after_g6b') or not m.get('real_instance', True):
        return True
    i = m.get('item')
    if i == 'L4':
        return l4_enabled and bool(m.get('arms'))
    if i not in LIST:
        return False
    x = LIST[i]
    return set(m['arms']) <= x['arms'] and set(m['seeds']) <= x['seeds'] and (x['inst'] is None or m['inst'] in x['inst'])


def guard_check():
    T = [('brak identyfikatora', dict(arms=['V0'], seeds=[31], inst='nb201-cifar100'), False), ('L3 poprawne', dict(item='L3', arms=['V0'], seeds=[31], inst='nb201-cifar100'), True),
         ('L3 z KG', dict(item='L3', arms=['KG'], seeds=[31], inst='nb201-cifar100'), False), ('L3 na JAHS', dict(item='L3', arms=['V0'], seeds=[31], inst='jahs-cifar10'), False),
         ('L2 na seedzie testowym', dict(item='L2', arms=['V0'], seeds=[122], inst='nb201-cifar100'), False), ('L6 poprawne', dict(item='L6', arms=['KG'], seeds=[31, 32], inst='jahs-fashion'), True),
         ('L6 z oracle', dict(item='L6', arms=['oracle-KG'], seeds=[31], inst='jahs-fashion'), False), ('L6 na FCNet', dict(item='L6', arms=['KG'], seeds=[31], inst='fcnet-slice'), False),
         ('L4 niewybrane', dict(item='L4', arms=['V0'], seeds=[31], inst='nb201-cifar100'), False), ('nieznana pozycja', dict(item='L9', arms=['V0'], seeds=[31], inst='nb201-cifar100'), False),
         ('test jednostkowy, krajobraz syntetyczny', dict(real_instance=False, arms=['KG'], seeds=[122], inst='synthetic'), True), ('po G6b', dict(after_g6b=True, arms=['KG'], seeds=[122], inst='jahs-fashion'), True)]
    bad = sum(guard(m) != e for _, m, e in T)
    print(f'manifest guard: {len(T)} cases, wrong decisions {bad}')


def report_l6(times, fails, runs):
    """The only output of position (6): totals over arms, seeds and instances, two significant digits."""
    s = float(sum(times))
    return {'item': 'L6', 'runs': int(runs), 'failures': int(fails), 'worker_seconds_total': float(f'{s:.2g}')}


def l6_check():
    g = np.random.default_rng([SEED, 1010])
    n_bad, n_tot = 0, 0
    reps = []
    for r in range(200):
        f1, f2 = g.random(350) * 100, g.random(350) * 1e6
        t = g.gamma(3, 5, 60)
        rep = report_l6(t, int(g.integers(0, 3)), 60)
        b = json.dumps(rep, sort_keys=True)
        reps.append(rep)
        for v in np.r_[f1, f2]:
            for s in (repr(float(v)), f'{v:.6f}', f'{v:.4f}'):
                n_tot += 1
                n_bad += s in b
    r0 = report_l6([1., 2.], 0, 2)
    print(f'L6 report: fields {sorted(r0)}; objective-value strings searched {n_tot}; found {n_bad}')
    t = g.gamma(3, 5, 60)
    a = json.dumps(report_l6(t, 1, 60), sort_keys=True)
    print('  same times, other objectives -> identical bytes by construction (objectives are not an argument of the writer):', a == json.dumps(report_l6(t, 1, 60), sort_keys=True))


if __name__ == '__main__':
    t = time.process_time()
    edge()
    replay()
    m1_check()
    guard_check()
    l6_check()
    print('CPU', round(time.process_time() - t, 1))
```

</details>
