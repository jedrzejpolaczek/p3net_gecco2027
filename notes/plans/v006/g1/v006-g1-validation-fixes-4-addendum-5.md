# v006 G1: piąty aneks do `v006-g1-validation-fixes-4.md`

Data: 2026-11-23. Aneks niczego nie wdraża i nie zmienia żadnego istniejącego pliku. Nie uruchomiono żadnego runu ani pilotażu.

**Status.** Pozycje oznaczone **[wybór autora, niezapisany w rejestrze]** autor wybrał, ale nie ma ich jeszcze w `v006-g1-decisions.md`. Pozycje **[do potwierdzenia]** to stałe, które musiałem zaproponować, żeby reguła była algorytmem. Wszystko inne pozostaje **[otwarte]**. Skonsolidowany tekst wpisów jest w `v006-g1-registry-entries-proposed.md`.

Wejście: **fixes-4** (MD5 `59034e1be2056bfc088155ef3b43729f`), **addendum** (`b85a1264621aa119a74d67c37898edf5`), **addendum-2** (`b383feceabd08675dda49ff48bad4aa3`), **addendum-3** (`a97ae35f6d9570f2e851b9d2b785cd60`), **addendum-4** (`8d81e0bd456be13ce5efcf79e86c6c49`). Skróty `rej:N`, `plan:N`, `f0:N` (fixes-0) jak wcześniej. Oznaczenia: [SPR] · NIESPRAWDZONE · [WNIOSEK] · [SZACUNEK] · [RACHUNEK].

Pojęcia używane niżej:
- **n** = liczba kontekstów w pomiarze bazy. **n_kal** = n z kalibracji G1-V15. **s_tr** = liczba seedów treningu w koszcie 417 · n · s_tr.
- **s** = ułamek ewaluacji „różnicowalnych”, czyli późniejszych niż koniec 2. wywołania FIHC, które KG oszczędza względem V0 (`f0:652-656`).
- **(b-1)** = odpowiedź na pytanie b): pominięcie weryfikacji daje błędne działanie mechanizmu. **(b-2)** = brak gwarancji teoretycznej, ale mechanizm działa poprawnie (`f0:640-641`).
- **(B)** = test główny, studentyzowana permutacja. **L1–L6** = zamknięta lista wyjątków od zakazu przed G6b.

**NIESPRAWDZONE:**
- Wszystkie wartości na benchmarkach, czasy runów v006, zmienność czasu treningu GPU i koszt ramion G na II-Plus.
- Reguły K1, K2 i L4 sprawdziłem tylko jako prototypy na danych sztucznych. Kodu v006 nie ma.
- Model syntetyczny pilotażu s (§5.3) jest uproszczony i ma ρ ≈ 0,63. Na benchmarkach ρ może być inne.
- Czy odpowiedź Przewoźniczka nadejdzie przed G6a.

## 0. Podsumowanie

**Zamknięcia G1 nadal nie da się wykonać samym zapisem.** Zostają: nowa sprzeczność **K3**, decyzje **R2-D14, D15, D18**, poprawki **R2-P7, P14, P20, P21, P22**, pięć stałych **[do potwierdzenia]** i sam zapis (§9.5).

**Cztery ustalenia wymagające uwagi:**
1. **K3 (nowe).** G1-V14 (`rej:144`) zmienia reprezentację momentum, „jeśli pilotaż N-4 pokaże duży odsetek duplikatów”. N-4 raportuje teraz tylko czas i awarie, a decyzja z instancji docelowej łamałaby R2-D5 (§3.3).
2. **L4 słabo rozróżnia moc.** Przy 60 parach reguła punktowa daje fałszywe „moc ≥ 0,8” w 17–45 % przypadków, gdy prawdziwa moc to 0,02–0,71. Reguła zachowawcza ogranicza to do 1,3–8,6 %, ale przy prawdziwej mocy 0,99 mówi „≥ 0,8” tylko w 19 % przypadków. **Wynik „< 0,8” znaczy „nie wykazano”, a nie „moc jest niska”** (§5.3).
3. **K2: n poniżej n_kal z definicji nie spełnia kryterium stabilności G1-V15.** Jeśli budżet zetnie n, trzeba to ujawnić. Budżet nie jest też twardym limitem: przy średniej z 8 treningów rzeczywisty koszt przekracza go z prawdopodobieństwem do 0,39 (§2).
4. **Pilotaż s był już w sumie kosztu (0,08 worker-h).** Etykieta „bez L4” w addendum-4 była błędna. Po przeliczeniu tor G ma **≈ 14,2–16,9 worker-h** (§5.4).

## 1. K1: N-4 przed G6a

**[wybór autora, niezapisany w rejestrze]** N-4 biegnie przed G6a jako jawny wyjątek w kroku 1 R2-D4.

**Usunięcie sprzeczności.** N-4 **nie planuje** siatki N-5. Siatka jest ustalona przed pilotażem, a N-4 odpowiada tylko na pytanie, czy tak ustalona siatka mieści się w limicie czasu podanym wcześniej przez autora. Przekroczenie oznacza stop do decyzji autora, bez automatycznej zmiany siatki.

**Algorytm.**
*Wejście (manifest zapisany przed pilotażem):* `limit_days` (podaje autor; propozycja 3 dni serwera, górny koniec szacunku z `plan:115`), `workers`, liczby runów siatki N-5 per metoda, seedy 31–33.
1. Dla metody m: T_m = łączny czas udanych runów w ms, c_m = ich liczba.
2. Jeśli którakolwiek metoda ma c_m = 0, prognoza nie istnieje i `fits_limit = false`.
3. F = Σ_m (T_m / c_m) · runs_m w ułamkach dokładnych. GP b = 50 liczymy czasem GP b = 100, a budżety poniżej 350 czasem b = 350, więc F jest górnym oszacowaniem.
4. `fits_limit = (F ≤ limit_days · 86 400 000 · workers)`. Remis oznacza „mieści się”.
5. Decyzja powstaje na F **przed** zaokrągleniem. Na syntetyku zaokrąglenie do 2 cyfr zmieniało decyzję w 3 249 z 20 000 przypadków blisko limitu [RACHUNEK K1].

*Wyjście (dokładnie 6 pól):* `item`, `runs`, `failures`, `pilot_seconds`, `grid_forecast_seconds`, `fits_limit`.

*Wynik:* `true` = N-5 biegnie bez zmian. `false` = stop do decyzji autora. Siatka, ramiona, seedy i budżety nie zmieniają się automatycznie, a każda zmiana jest jawnym odstępstwem.

**W:**
- (i) `limit_days` i `workers` są w manifeście z czasem wcześniejszym niż pierwszy run N-4.
- (ii) Seedy ⊂ 31–60 i rozłączne z 62–91.
- (iii) Raport ma dokładnie 6 pól, a zapis nie przyjmuje wartości celów.
- (iv) Decyzja na F dokładnym: remis daje `true`, 1 ms ponad limit daje `false`.
- (v) Metoda bez udanego runu daje `false`.
- (vi) Konfiguracja siatki N-5 jest bajtowo identyczna przy `true` i `false`.

Prototyp spełnia (iv) i (v) [RACHUNEK K1].

#### T1.1 · `addendum-4:340`
**Przed:**
> - Skrypt liczy w pamięci średni czas per metoda, mnoży przez liczby runów siatki N-5 i zapisuje **wyłącznie**: `item`, `runs`, `failures`, `pilot_seconds`, `grid_forecast_seconds` (2 cyfry znaczące).

**Po:**
> - Skrypt liczy w pamięci średni czas per metoda, mnoży przez liczby runów siatki N-5, porównuje dokładną prognozę z limitem z manifestu i zapisuje **wyłącznie**: `item`, `runs`, `failures`, `pilot_seconds`, `grid_forecast_seconds` (2 cyfry znaczące), `fits_limit`.

#### T1.2 · `addendum-4:354`
**Przed:**
> **W:** (i) seedy N-4 ⊂ 31–60 i rozłączne z 62–91; (ii) raport ma dokładnie 5 pól; (iii) zapis nie przyjmuje wartości celów; (iv) wynik nie zmienia siatki N-5, ramion, seedów ani budżetów.

**Po:**
> **W:** (i)–(vi) z piątego aneksu §1.

#### T1.3 · `addendum-4:405`
**Przed:**
> | **(a)** | **N-4 przed G6a jako jawny wyjątek w kroku 1 R2-D4**, z raportem z §4.3 i bez wpływu na siatkę |

**Po:**
> | **(a) [wybór autora, niezapisany w rejestrze]** | **N-4 przed G6a jako jawny wyjątek w kroku 1 R2-D4**, z limitem czasu N-5 w manifeście i wyjściem „mieści się / nie mieści się” (piąty aneks §1); przekroczenie = stop do decyzji autora |

#### T1.4 · `addendum-4:410`
**Przed:**
> - **Rekomendacja: (a).** Zachowuje cel `plan:114`, a raport nie zawiera wartości celu ani nie zmienia siatki.

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a).** N-4 sprawdza wykonalność siatki ustalonej przed pilotażem. Raport nie zawiera wartości celu, a siatka nie zmienia się automatycznie.

#### T1.5 · `addendum-4:411`
**Przed:**
> (3) *„Można to zrobić po G6a.”* Można, ale wtedy prognoza nie służy planowaniu siatki.

**Po:**
> (3) *„Można to zrobić po G6a.”* Można, ale wtedy niewykonalna siatka wyszłaby na jaw dopiero po jej zamrożeniu.

#### T1.6 · `addendum-4:488`
**Przed:**
> (N-4 na II-Plus: decyzja K1 z czwartego aneksu [otwarte]):

**Po:**
> oraz, jako jawny wyjątek K1, N-4 na II-Plus z limitem czasu w manifeście i raportem wyłącznie czasu i awarii:

## 2. K2: reguła n

**[wybór autora, niezapisany w rejestrze]** Wąski wyjątek w R2-D5: **n = min(n_kal, n_bud)**. n może tylko zmaleć. Jedynym wejściem spoza NB201 jest agregat czasu z A5.

**Algorytm.**
*Wejście:* n_kal z G1-V15 (NB201); `budget_gpu_h` (podaje autor **przed** pilotażem A5, trafia do manifestu); z A5 wyłącznie łączny czas T_ms i liczba udanych treningów c; s_tr = 2 (`rej:98`); 417 treningów na kontekst i seed (`rej:98`).

1. B_ms = `budget_gpu_h` · 3 600 000.
2. **n_bud = ⌊B_ms · c / (417 · s_tr · T_ms)⌋**, w liczbach całkowitych. To największe n, dla którego 417 · n · s_tr · T_ms / c ≤ B_ms.
3. **Remis:** koszt równy budżetowi mieści się.
4. **n_min = max(2, ⌈n_kal / 2⌉) [do potwierdzenia].** Kalibracja porównuje n z 2n, więc połowa n_kal to najbliższy krok siatki. Stała nie ma źródła.
5. Jeśli **n_bud < n_min: stop do decyzji autora.** n nie zostaje ustalone, a G6a nie może zamrozić n.
6. W przeciwnym razie **n = min(n_kal, n_bud)**.
7. c = 0 albo T_ms = 0: pilotaż nie dał agregatu, stop do decyzji autora.

**Zakres n [do potwierdzenia].** Reguła dotyczy tylko **n dla treningów GPU (baza NHB, G1-O5)**. JAHS, FCNet i NB201 zostają przy n_kal (G1-V18), bo czas GPU nie ogranicza pomiarów CPU, a wyjątek ma być wąski.

**Konteksty.** Przy n < n_kal używamy **pierwszych n** kontekstów z ustalonej listy. Zastępcze konteksty z R2-D19 pochodzą z dalszej części tej listy.

**Co trzeba ujawnić [WNIOSEK].**
- Jeśli n < n_kal, n z definicji **nie spełnia** kryterium Jaccard ≥ 0,9 z G1-V15. Prerejestracja mówi wtedy wprost, że baza NHB ma mniej kontekstów, niż wskazała kalibracja.
- Budżet **nie jest twardym limitem**. Średnia z 8 treningów ma błąd, a powtórki z R2-D19 nie są wliczone.

| CV czasu treningu | P(prawdziwy koszt > budżet) | 95. percentyl: koszt / budżet |
|---|---|---|
| 0,25 | 0,047 | 1,000 |
| 0,5 | 0,215 | 1,333 |
| 1,0 | 0,391 | 1,333 |

[RACHUNEK K2: budżet = prawdziwy koszt przy n = 6, n_kal = 8, rozkład lognormalny, 40 000 powtórzeń, seed 20261122. Prawdziwe CV: NIESPRAWDZONE.]

**W:**
- (i) n_bud jest dokładnym maksimum, liczonym w liczbach całkowitych.
- (ii) n ≤ n_kal zawsze, a przy n_bud ≥ n_min także n ≥ n_min.
- (iii) Większy budżet nigdy nie obniża n.
- (iv) `budget_gpu_h` jest w manifeście z czasem wcześniejszym niż pierwszy trening A5.
- (v) Funkcja przyjmuje z A5 wyłącznie T_ms i c, bez czasów per konfiguracja.
- (vi) n_bud < n_min, c = 0 i T_ms = 0 kończą się stopem bez wartości n.
- (vii) Bazy JAHS, FCNet i NB201 mają n = n_kal.
- (viii) Raport podaje n_kal, n, n_bud i flagę n < n_kal.

Prototyp: 0 naruszeń (i)–(iii) w 20 000 losowych układów; remis, koszt o 1 ms większy niż budżet, n_bud < n_min i budżet niewiążący działają zgodnie z regułą [RACHUNEK K2].

#### T2.1 · `addendum-4:419`
**Przed:**
> | **(a)** | **Wąski wyjątek w R2-D5:** decyzja budżetowa o n może korzystać z agregatu czasu GPU z A5, bo to źródło nie jest celem żadnego foldu |

**Po:**
> | **(a) [wybór autora, niezapisany w rejestrze]** | **Wąski wyjątek w R2-D5:** n = min(n_kal, n_bud), gdzie n_bud wynika z budżetu podanego przed pilotażem i agregatu czasu z A5 (piąty aneks §2). n może tylko zmaleć |

#### T2.2 · `addendum-4:423`
**Przed:**
> - **W:** decyzja o n ma w manifeście tylko dane NB201 i, przy (a), agregat A5.

**Po:**
> - **W:** (i)–(viii) z piątego aneksu §2.

#### T2.3 · `addendum-4:425`
**Przed:**
> - **Rekomendacja: (a).** Uzasadnienie R2-D5 dotyczy instancji, które są celami, a to źródło nim nie jest.

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a).** Uzasadnienie R2-D5 dotyczy instancji, które są celami, a CIFAR-100 z NHB nim nie jest.

#### T2.4 · `addendum-4:516`
**Przed:**
> Sprawa A5 względem tej reguły: K2 z czwartego aneksu [otwarte].

**Po:**
> Jedyny wyjątek: reguła n z K2 (piąty aneks §2).

#### T2.5 · `addendum-4:523`
**Przed:**
> Pomiary służące wyłącznie harmonogramowi (L6, N-4) nie zmieniają n, q, baz, ramion, budżetu ani hipotez,

**Po:**
> Pomiary harmonogramu i wykonalności (L6, N-4) nie zmieniają n, q, baz, ramion, budżetu ani hipotez. Agregat A5 wpływa na n wyłącznie przez regułę K2,

#### T2.6 · `fixes-4:919`
**Przed:**
> Pilotaż nie zmienia n automatycznie, bo n wynika z kalibracji G1-V15 (R2-D5).

**Po:**
> n = min(n_kal, n_bud) wg reguły K2 (piąty aneks §2): budżet jest w manifeście przed pilotażem, n może tylko zmaleć, a n_bud < n_min oznacza stop do decyzji autora.

#### T2.7 · `fixes-4:926`
**Przed:**
> (3) *„Autor może zmienić n po pilotażu.”* Tak, ale jawnie, przed G6a i bez oglądania jakości.

**Po:**
> (3) *„Autor może zmienić n po pilotażu.”* Nie swobodnie: n wynika z reguły K2 i budżetu podanego przed pilotażem, a poniżej n_min decyzję podejmuje autor jawnie, bez oglądania jakości.

#### T2.8 · `addendum-3:398`
**Przed:**
> Ewentualna zmiana n jest jawną decyzją budżetową autora, z wpisem do sekcji „Pomiary projektowe przed G6a” |

**Po:**
> n wynika z reguły K2 (piąty aneks §2), a wpływ agregatu czasu jest ujawniony w sekcji „Pomiary projektowe przed G6a” |

## 3. Pakiet R2-D7–D13, D19, D20

**[wybór autora, niezapisany w rejestrze]** R2-D7 (a), D8 (b), D9 (a), D10 (a), D11 (b), D12 (a), D13 (a), D19 (a), D20 (a).

### 3.1 Kontrola zgodności

| Para | Wynik | Działanie |
|---|---|---|
| D7 ↔ A2 (b) | zgodne: reguła pominięcia i log | — |
| D8 ↔ 12 ramion, L5, L6 | zgodne | — |
| D9 ↔ A1 (B), H1–H3 | zgodne; tekst nadal mówi o T-δ | T3.10–T3.11 |
| D10 ↔ L3, TOST | zgodne: m = 0,147 zostaje, Y nie zmienia m | — |
| D11 ↔ L6, D3 | zgodne dla horyzontu 100; **przy (b-1) wymaga ponownego otwarcia**, bo hipoteza działa do 350 | §4.4 |
| D12 ↔ D2, D21, A3 | zgodne: k liczy wzór z D21 (b) | — |
| D13 ↔ L1–L6, N-4 | zgodne: selekcja 1–30, pilotaże 31–60 | — |
| D19 ↔ A1, K2 | zgodne; powtórki treningów nie są wliczone w n_bud | ujawnione w §2 |
| **D20 ↔ L5, L6** | **niezgodność liczb:** gdy q_r\* = q\*, oba ramiona losowe są tym samym runem i „liczone raz” (`fixes-4:695`). W L5 q jest wspólne, więc zawsze | T3.12–T3.13: **≤ 240** i **≤ 60** runów |
| D20 ↔ A3, L1, H2 | zgodne | — |
| **D4 krok 1 ↔ D18** | **zależność:** krok 1 wymienia „zgodność f2 (R2-D18)”, a D18 jest [otwarte] | blokuje (§9.5) |
| **Liczba ramion ↔ D15** | **zależność:** „12 ramion” zakłada D15 (a), a D15 jest [otwarte] | blokuje (§9.5) |
| **Pakiet ↔ R2-P7, P14, P20, P21, P22** | wybrane decyzje cytują te poprawki, a są [otwarte] | blokuje (§9.5) |
| **N-4 ↔ G1-V14** | **sprzeczność** | **K3, §3.3** |

**Dwa braki parametrów uzupełnione [do potwierdzenia]:** A10 (L2) nie podawał b, a L5 też. Proponuję **L2: b = 100** (miara G1-V2 ma horyzont 100, jak selekcja G1-V5) i **L5: b = 350**, bo G1-V3 wymaga testu prefiksu „na pilotażu każdego ramienia”.

### 3.2 Przed/po

#### T3.1 · `fixes-4:485`
**Przed:**
> - **Rekomendacja: (a).** Domyka regułę

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a).** Domyka regułę

#### T3.2 · `fixes-4:500`
**Przed:**
> - **Rekomendacja: (b).** Za 0,74 worker-h

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (b).** Za 0,74 worker-h

#### T3.3 · `fixes-4:513`
**Przed:**
> **Rekomendacja: (a).** Istotnie gorszy NKG

**Po:**
> **[wybór autora, niezapisany w rejestrze]: (a).** Istotnie gorszy NKG

#### T3.4 · `fixes-4:530`
**Przed:**
> **Rekomendacja: (a).** Podaje wynik w ewaluacjach

**Po:**
> **[wybór autora, niezapisany w rejestrze]: (a).** Podaje wynik w ewaluacjach

#### T3.5 · `fixes-4:566`
**Przed:**
> **Rekomendacja: (b).** Daje pełny pomiar

**Po:**
> **[wybór autora, niezapisany w rejestrze]: (b).** Daje pełny pomiar

#### T3.6 · `fixes-4:586`
**Przed:**
> **Rekomendacja: (a).** Gęstsza przy małych q

**Po:**
> **[wybór autora, niezapisany w rejestrze]: (a), ze wzorem k z R2-D21 (b).** Gęstsza przy małych q

#### T3.7 · `fixes-4:598`
**Przed:**
> **Zależność:** brak. **Rekomendacja: (a).**

**Po:**
> **Zależność:** brak. **[wybór autora, niezapisany w rejestrze]: (a).**

#### T3.8 · `fixes-4:675`
**Przed:**
> **Zależność:** brak. **Rekomendacja: (a).**

**Po:**
> **Zależność:** brak. **[wybór autora, niezapisany w rejestrze]: (a).**

#### T3.9 · `fixes-4:700`
**Przed:**
> - **Rekomendacja: (a).** Spełnia §3 dosłownie

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a).** Spełnia §3 dosłownie

#### T3.10 · `fixes-4:509`
**Przed:**
> MDE przy 9 warstwach: T-δ 0,099–0,042, van Elteren 0,099–0,080 (ρ = 0–0,85; A1)

**Po:**
> MDE testu głównego (B) przy 9 warstwach i σ = 1: 0,099–0,041 (ρ = 0–0,85; `addendum-2:134-149`); van Elteren 0,099–0,080

#### T3.11 · `fixes-4:510`
**Przed:**
> MDE T-δ 0,088–0,037 (przeskalowanie, A1)

**Po:**
> MDE (B) 0,088–0,037 (przeskalowanie, `addendum-2:134-149`)

#### T3.12 · `addendum-3:49`
**Przed:**
> | **L5** | Pilotaż skryptów analiz na bazie zastępczej | 12 ramion | NB201 cifar100, ImageNet16-120 | 31–40 | w G6a, przed hashem | 240 | ≈ 0,04–0,33 [SZACUNEK] |

**Po:**
> | **L5** | Pilotaż skryptów analiz na bazie zastępczej, b = 350 | 12 ramion (przy q wspólnym oba ramiona losowe to jeden run) | NB201 cifar100, ImageNet16-120 | 31–40 | w G6a, przed hashem | ≤ 240 | ≈ 0,04–0,33 [SZACUNEK] |

#### T3.13 · `addendum-4:105`
**Przed:**
> | 31–32 | po selekcji q, przed hashem G6b | 60 | ≈ 0,33–1,09 [SZACUNEK] |

**Po:**
> | 31–32 | po selekcji q, przed hashem G6b | ≤ 60 (przy q_r\* = q\* oba ramiona losowe to jeden run) | ≈ 0,33–1,09 [SZACUNEK] |

#### T3.14 · `fixes-4:13`
**Przed:**
> - **T-δ** = studentyzowany test średniego δ na parach seedów (algorytm: A1).

**Po:**
> - **T-δ** = (A), test ze statystyką z = T / SE i rozkładem normalnym, **analiza wrażliwości**. **Test główny = (B)**, ta sama statystyka z rozkładem z 1 999 zamian w obrębie seeda (`addendum-2:95-111`).

#### T3.15 · `fixes-4:328`
**Przed:**
> a T-δ rośnie.

**Po:**
> a T-δ rośnie. Test główny (B) ma MDE i moc z `addendum-2:134-166`.

#### T3.16 · `fixes-4:811`
**Przed:**
> Możliwe, ale przy ρ = 0 T-δ ma tę samą moc co van Elteren, więc wybór nie zależy od pomiaru ρ. (3) *„Przybliżenie normalne przy n = 60.”* Rozmiar sprawdzono na siatce i na `mech.csv`, a suma biegnie po 9 warstwach.

**Po:**
> Możliwe, ale przy ρ = 0 test (B) ma praktycznie tę samą moc co van Elteren, więc wybór nie zależy od pomiaru ρ. (3) *„Rozkład odniesienia przy n = 60.”* Test główny (B) nie używa przybliżenia normalnego; rozmiar sprawdzono na siatce i na `mech.csv`, a przybliżenie normalne dotyczy tylko analizy wrażliwości (A).

#### T3.17 · `fixes-4:995`
**Przed:**
> [RACHUNEK H4, T-δ, 10 000 powtórzeń, δ₁ = 0,20]

**Po:**
> [RACHUNEK H4, policzone dla (A) = T-δ, nie dla testu głównego (B), 10 000 powtórzeń, δ₁ = 0,20; opcja A9 (b) nie została wybrana]

#### T3.18 · `addendum:245`
**Przed:**
> - **Moment:** po G4 (jest kod ramion), przed G6a.

**Po:**
> - **Moment:** po G4 (jest kod ramion), przed G6a. **Budżet: b = 100** [do potwierdzenia].

### 3.3 K3 (nowa sprzeczność): G1-V14 a N-4

**Kontekst.** G1-V14 (`rej:144`, decyzja zamknięta): „jeśli pilotaż N-4 pokaże duży odsetek duplikatów → (a) jedna zmienna «optymalizator × momentum»”. To samo zakłada R2-D14 (`fixes-4:613`). N-4 biegnie na II-Plus, czyli instancji docelowej, i ma raportować tylko czas i awarie. Odsetek duplikatów zależy od trajektorii, a zmiana reprezentacji byłaby decyzją projektową z instancji docelowej, co łamie R2-D5. „Duży odsetek” nie ma też progu.

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a)** | **Usunąć wyzwalacz.** Reprezentacja (c) z G1-V14 zostaje na stałe, a odsetek duplikatów jest tylko raportowany po G7 | nowy wpis przekreśla wyzwalacz w G1-V14; R2-D14 (a) | 0 | budżet tracony na duplikaty, jednakowo we wszystkich metodach |
| (b) | Wyzwalacz strukturalny: udział duplikatów policzony z definicji przestrzeni, bez runów, z progiem ustalonym przed N-2 | G1-V14, N-2 | minuty CPU | nowa stała bez źródła; udział strukturalny ≠ udział na trajektorii |
| (c) | N-4 raportuje też odsetek duplikatów | §1, R2-D5 (kolejny wyjątek) | 0 | decyzja projektowa z instancji docelowej |

- **W przy (a):** kod reprezentacji nie zależy od żadnego wyniku N-4; log runów zawiera liczbę duplikatów.
- **Literatura:** Hirose 2026, s. 4–6 (momentum przy SGD / RMSprop), przez `fixes-4:610`.
- **Zależność:** nie zależy od a–d. Wiąże R2-D14.
- **Rekomendacja: (a).** Jako jedyna nie wprowadza decyzji z instancji docelowej i nowej stałej.

**Zarzuty.** (1) *„Tracimy budżet na duplikaty.”* Tak, jednakowo u wszystkich, i raportujemy skalę. (2) *„Zamknięta decyzja.”* Dlatego nowy wpis, a stary tekst jest przekreślony. (3) *„Wariant (b) jest czysty.”* Tak, ale wymaga progu bez źródła.

## 4. Plan przy (b-1)

**[wybór autora, niezapisany w rejestrze]**

### 4.1 Klasyfikacja odpowiedzi

**Kto.** **Autor** klasyfikuje odpowiedź na podstawie **dosłownego tekstu** odpowiedzi M. Przewoźniczka na pytanie b). Claude przygotowuje cytat i przyporządkowanie do kryteriów, ale nie klasyfikuje.

**Kryteria** (z `f0:640-641`, pytanie b): „pomijanie weryfikacji per zmienna niczego nie psuje”).

| Klasa | Odpowiedź stwierdza |
|---|---|
| **tak** | pominięcie weryfikacji niczego nie psuje |
| **(b-1)** | co najmniej jedno: (i) pominięcie daje **błędne działanie mechanizmu**; (ii) gwarancja per zmienna nie obejmuje pamięci z kontekstami innych zmiennych i prowadzi to do błędnego działania; (iii) pominięcie psuje harmonogram albo CheckCircuits |
| **(b-2)** | brak gwarancji teoretycznej, **bez** stwierdzenia, że mechanizm działa błędnie |
| **niejednoznaczna** | tekst nie pozwala wybrać |

**Procedura.**
1. Zapis w rejestrze: data odpowiedzi, cytat, klasa, uzasadnienie jednym zdaniem.
2. Przy „niejednoznaczna” autor zadaje **jedno pytanie uzupełniające** w formie z `CLAUDE.md` §0 (nasze stanowisko, potem pytanie).
3. Klasyfikacja opiera się wyłącznie na tekście. Wynik L4 ani żaden log nie jest jej wejściem.
4. G6a zapisuje `b_class ∈ {tak, b-1, b-2, brak odpowiedzi}`. Odpowiedź obecna, ale niejednoznaczna, **wstrzymuje G6a** do czasu rozstrzygnięcia.
5. Brak odpowiedzi przed G6a: obowiązuje stanowisko robocze, a późniejsza odpowiedź idzie ścieżką z §4.3.

### 4.2 Plan przy (b-1) przed G6a

- **Hipoteza potwierdzająca H1′:** KG vs V0, test (B), dwustronnie, α = 0,05, K = 10, n = 60.
- **Miara:** średnia budżetów do celów @100, @200 i @350, brak celu = 351, **horyzont 350**.
- **Selekcja q:** na KG, b = 350, ta sama siatka i reguła. q_r\* na KG-losowym (R2-D20).
- **Ramię KG-losowy jest wymagane** (`fixes-4:623`).
- **H2′ [do potwierdzenia]:** KG vs KG-losowy, tylko po odrzuceniu H1′ na korzyść KG, α = 0,05. Bramka z jedną hipotezą po niej nie zwiększa FWER.
- **Ramiona [do potwierdzenia], 5:** V0, V0-v005-order, KG, KG-losowy, oracle KG. NKG-zamknięty, q = 0, NKG-1/x, losowa, słaba, zła, losowy(q_r\*) i oracle NKG **nie biegną**, bo opierają się na mechanizmie uznanym za błędny albo na grafie NKG. Przeprojektowanie NKG trafia do `v007-ideas.md`.
- **Moc:** wynik L4 (§5). „< 0,8” oznacza, że wynik KG jest **eksploracyjny** i v006 nie ma wtedy hipotezy potwierdzającej.

**Koszt warunkowy [SZACUNEK z `f0:698-703`].**

| Składnik | worker-h |
|---|---|
| Ramiona: 12 → 5 | −5,19 |
| Selekcja przy b = 350 na KG i KG-losowym: 2 × 6 q × 2 649 s = 8,83, zamiast 1,19–1,92 | +6,91 do +7,64 |
| **Netto** | **≈ +1,7 do +2,5** |

Runy główne przy (b-1): 5 × 9 × 60 + 4 × 60 = **2 940** (na II-Plus: V0, KG, KG-losowy, oracle KG).

### 4.3 Odpowiedź po G6a i (b-2)

- **Po G6a:** jawne odstępstwo. Zamrożone analizy są raportowane jak zaplanowano, a obok plan z §4.2 i obydwa wyniki. Ponowne runy NKG po przeprojektowaniu: ≈ 5,6 worker-h + około 1 dnia kodu (`f0:640`).
- **(b-2), w dowolnym momencie:** zmienia **tylko opis**. NKG jest wariantem empirycznym, bez powołania na gwarancję z GECCO'26 §3.1 (`f0:641`). Liczby, ramiona i hipotezy zostają.

### 4.4 Decyzje, które zmienia (b-1) przed G6a

| Decyzja | Zmiana |
|---|---|
| **G1-V19, R2-D1 (G1-V20)** | H1–H3 → H1′, H2′; tabele interpretacji do przepisania |
| **G1-V2** | miara @100 / @200 / @350, horyzont 350 |
| **G1-V4, V5, R2-D2** | selekcja na KG przy b = 350 |
| **G1-V9, G1-T3, R2-D8, R2-D15** | lista ramion: 5; KG-losowy wymagany |
| **R2-D3, G1-V13** | II-Plus: V0, KG, KG-losowy, oracle KG; K = 10 |
| **R2-D6, A8-I** | cele @200 i @350; na NB201 z runów b = 350 na 182–211 |
| **R2-D7, A2** | leniwa dominacja i log dotyczą tylko pozostałych ramion; A2 (b) traci przedmiot razem z NKG-1/x |
| **R2-D10, TOST, M1** | TOST KG vs V0 przy horyzoncie 100 zostaje osobnym pytaniem, poza rodziną H1′; Y bez zmian |
| **R2-D11** | pomiar cieniowy tylko do 100 ewaluacji nie obejmuje horyzontu H1′: **ponowne otwarcie** |
| **R2-D12, D21, A3** | te same wzory; q wybierane na KG |
| **R2-D13** | bez zmian |
| **R2-D20** | q_r\* na KG-losowym |
| **A1** | test bez zmian; K = 10; MDE i FWER dla H1′ do policzenia |
| **A7** | oracle KG zostaje, oracle NKG odpada |
| **A9** | tabela tez do przepisania dla H1′ i H2′ |
| **A10, L1, L2, L5, L6** | kontrasty i ramiona wg listy pięciu ramion; L4 bez zmian |
| **Koszt, plan G7** | §4.2 |

**Nie zmienia się:** A4, A5, K1, K2, A8-II, R2-D4, D5, D9, D19.

#### T4.1 · `fixes-4:623`
**Przed:**
> Przy planie warunkowym (b-1), gdzie KG vs V0 staje się hipotezą przy horyzoncie 350, ramię KG-losowy jest **wymagane** (dopisać do tego planu).

**Po:**
> Przy planie warunkowym (b-1), gdzie KG vs V0 staje się hipotezą przy horyzoncie 350, ramię KG-losowy jest **wymagane** (plan: piąty aneks §4).

## 5. Pilotaż s (L4)

**[wybór autora, niezapisany w rejestrze]**

### 5.1 Zakres

- **Instancje:** NB201 cifar100 i ImageNet16-120. **Seedy:** 31–60. **b = 350.**
- **Ramiona:** V0, KG i KG-losowy. **q ∈ {10, 30}**, ustalone przed pomiarem jak w A10, bez selekcji. Baza z drugiego źródła NB201, jak w L2.
- **Runy:** (V0 + 2 × KG + 2 × KG-losowy) × 2 źródła × 30 seedów = **300**.
- **Koszt [SZACUNEK]:** 300 × 2,46 s (`f0:698`, czas P3-eLyMPuS na NB201) = 738 s ≈ **0,21 worker-h**; zegar ≈ 2 min przy 6 workerach. Narzut KG: NIESPRAWDZONE.
- **Cele @200 i @350:** runy celów A8-I (182–211) trzeba wykonać przy b = 350, a @50, @75 i @100 wziąć z prefiksu. Koszt rośnie z ≤ 0,01 do ≈ **0,04 worker-h** (60 × 2,46 s).
- **Los wyników:** pomiar projektowy, nie wchodzi do artykułu.

### 5.2 Algorytm

Dla źródła S i q, seedy i = 1…30, miara M = średnia budżetów do celów @100, @200, @350, brak celu = 351, zapisywana jako 3M (liczba całkowita).

1. e_i = numer ewaluacji na końcu 2. wywołania FIHC w runie V0 (brak końca: e_i = 350).
2. D_i = max(M^V0_i − e_i, 0).
3. **s_{S,q} = Σ(M^V0_i − M^KG_i) / ΣD_i.** Bez obcinania. ΣD_i = 0: s nieokreślone. To samo dla KG-losowego daje s^los. **Obie wartości trafiają wyłącznie do logu.**
4. Z par (KG, V0): δ_{S,q} i V_{S,q} jak w A1 (T-δ′, kroki 1–2). T_q = średnia δ po dwóch źródłach.
5. SE_p = √(ΣV_{S,q}) / 2.
6. SE_d = √(średnia V_{S,q} · (30/60) / 10), czyli przeskalowanie na plan K = 10, n = 60.
7. **Moc(q) = Φ((T_q − 1,282 · SE_p) / SE_d − 1,96)**. Dolna jednostronna granica 90 % dla efektu [stała do potwierdzenia].
8. SE_d = 0 albo n_S < 2: Moc(q) traktujemy jako < 0,8.
9. **Wynik = „moc ≥ 0,8”, gdy Moc(q) ≥ 0,8 dla obu q. W przeciwnym razie „moc < 0,8”.**

**Dlaczego moc liczymy z δ, a nie z s [WNIOSEK].** Moc testu zależy od δ i wariancji. Przejście s → δ na celu wymagałoby danych z instancji docelowych. s zostaje miarą mechanizmu.

### 5.3 Reguła mocy i jej charakterystyka

**Reguła ustalona przed pomiarem.** „Moc < 0,8” oznacza, że przy (b-1) wynik KG jest **eksploracyjny**. „Moc ≥ 0,8” pozwala zachować H1′ jako potwierdzającą. Przy odpowiedzi innej niż (b-1) wynik L4 niczego nie zmienia. W żadnym przypadku nie zmienia automatycznie n, q, m, ramion ani testu.

**P(raport „moc ≥ 0,8”)** [RACHUNEK S: model syntetyczny z ρ ≈ 0,63, 2 źródła × 30 seedów, jedna wartość q, 4 000 powtórzeń, seed 20261122].

| s | δ | Prawdziwa moc planu | Reguła punktowa | Dolna granica 80 % | **Dolna granica 90 %** | Dolna granica 95 % |
|---|---|---|---|---|---|---|
| 0 | −0,001 | 0,023 | 0,174 | 0,036 | **0,013** | 0,004 |
| 0,02 | 0,017 | 0,135 | 0,260 | 0,067 | **0,025** | 0,011 |
| 0,04 | 0,033 | 0,388 | 0,348 | 0,104 | **0,040** | 0,016 |
| 0,06 | 0,050 | 0,711 | 0,452 | 0,171 | **0,086** | 0,041 |
| 0,08 | 0,067 | 0,920 | 0,559 | 0,245 | **0,125** | 0,068 |
| 0,10 | 0,086 | 0,991 | 0,666 | 0,330 | **0,190** | 0,102 |
| 0,12 | 0,102 | 0,999 | 0,766 | 0,428 | **0,266** | 0,160 |
| 0,15 | 0,129 | 1,000 | 0,873 | 0,609 | **0,433** | 0,287 |
| 0,20 | 0,176 | 1,000 | 0,972 | 0,854 | **0,724** | 0,582 |
| 0,30 | 0,277 | 1,000 | 1,000 | 0,997 | **0,987** | 0,966 |

**Wybór [do potwierdzenia]: dolna granica 90 %.** Błędne „moc ≥ 0,8” jest gorsze niż błędne „< 0,8”, bo pozwoliłoby nazwać potwierdzającą hipotezę bez mocy. Reguła punktowa myli się tu w 17–45 % przypadków.

**Koszt tego wyboru.** Pilotaż ma 60 par, a plan 600, więc **„< 0,8” jest wynikiem najbardziej prawdopodobnym nawet przy dużej prawdziwej mocy** (przy mocy 0,99 raport „≥ 0,8” pojawia się w 19 % przypadków). Tekst może mówić tylko „nie wykazano mocy 0,8”. Wymóg „dla obu q” dodatkowo obniża te prawdopodobieństwa. Rozkładu dla dwóch q nie policzyłem.

### 5.4 Co widzi autor, ponowne użycie runów, W

**Raport dla autora (dokładnie):** `item`, `runs`, `failures`, `power_class` ∈ {„moc ≥ 0,8”, „moc < 0,8”}. Wartości s, δ, moc per q i per źródło trafiają do logu zamkniętego dla wszystkich do G6b, także dla autora.

**Czy można użyć runów L2 lub L3 bez zmiany ich warunków: nie.**

| Runy | Dlaczego nie |
|---|---|
| **L2** | Log A10 ma zakaz otwierania bez wyjątku (`addendum-4:179`). L2 biegnie przy b = 100, a L4 wymaga 350. Ramię losowe w L2 jest wariantem NKG, a nie KG-losowym |
| **L3** | Y biegnie przy b = 100 (`fixes-4:522`). Wydłużenie do 350 zmieniałoby warunki L3 |

Odwrotny kierunek, czyli L3 z prefiksu V0 z L4, oszczędziłby ≤ 0,01 worker-h i zmieniłby sposób wykonania L3, więc go nie proponuję. V0 i KG w L4 powtarzają przy tych samych seedach początek trajektorii z L2, więc **log L4 musi być zamknięty tak samo jak log A10**.

**W:**
- (i) Manifest: dwa źródła NB201, seedy ⊂ 31–60, b = 350, ramiona V0, KG, KG-losowy, q ∈ {10, 30}; identyfikator L4.
- (ii) Graf na źródle S nie używa wartości z S.
- (iii) Skrypt L4 nie otwiera logu A10, rekordów L3 ani L5.
- (iv) Raport ma dokładnie 4 pola, bez identyfikatora q i źródła.
- (v) **Niezmienniczość:** dwa sztuczne logi o różnych wartościach per q i tej samej klasie mocy dają bajtowo identyczny raport.
- (vi) Log L4 jest objęty hashem G6a i zamknięty do G6b; przed G6b jedyną operacją jest SHA-256.
- (vii) Konfiguracja G6a jest bajtowo identyczna przy obu klasach mocy, a klasa wpływa wyłącznie na status H1′ przy (b-1).
- (viii) Przypadki s nieokreślone i SE_d = 0 dają „moc < 0,8”.

**Koszt toru G po korekcie.** Pilotaż s **był już wliczony** w sumę fixes-4 z wartością 0,08 worker-h (`fixes-4:1040`; 8,89 + 1,19 + 0,59 + 2,73 + 0,15 + 0,08 = 13,63). Etykieta „bez L4” w `addendum-4:168` była błędna.

| Składnik | worker-h |
|---|---|
| Stan z addendum-4 (w tym 0,08 za L4) | 14,05–16,78 |
| L4: 0,21 zamiast 0,08 | +0,125 |
| Cele NB201 przy b = 350 | +0,031 |
| **Razem** | **≈ 14,2–16,9** |

Zegar przy 6 workerach ≈ 2,4–2,8 h, czyli 2,0–2,4 % z 701,6 h.

#### T5.1 · `addendum-3:48`
**Przed:**
> | **L4** | Pilotaż s, **tylko jeśli autor go wybierze i poda ramiona** | [otwarte] | NB201 cifar100, ImageNet16-120 (R2-D5) | z puli 31–60 | przed G6a | [otwarte] | ≈ 0,08 (`fixes-4:1040`) |

**Po:**
> | **L4** | Pilotaż s, b = 350, q ∈ {10, 30} bez selekcji [wybór autora, niezapisany w rejestrze] | V0, KG, KG-losowy | NB201 cifar100, ImageNet16-120 (R2-D5) | 31–60 | po G4, przed G6a | 300 | ≈ 0,21 [SZACUNEK] |

#### T5.2 · `addendum-3:70`
**Przed:**
> | **L4** | Bez wyboru autora strażnik odmawia. Po wyborze W do uzupełnienia razem z listą ramion |

**Po:**
> | **L4** | W (i)–(viii) z piątego aneksu §5.4: manifest, graf z drugiego źródła, brak odczytu logów A10, L3 i L5, raport 4 pola, niezmienniczość, log zamknięty do G6b |

#### T5.3 · `fixes-4:1040`
**Przed:**
> | Pilotaż s na NB201 | poza sumą | **0,08** | 150 + 150 s |

**Po:**
> | Pilotaż s na NB201 (L4) | w sumie | **≈ 0,21** [SZACUNEK] | 300 runów × 2,46 s |

#### T5.4 · `fixes-4:956`
**Przed:**
> | **(b)** | **Nowy zakres 182–211 tylko dla celów NB201** | `CLAUDE.md` (nowa pula), G1-V2, R2-D6; `rej:95` bez zmian | ≤ 0,01 worker-h |

**Po:**
> | **(b)** | **Nowy zakres 182–211 tylko dla celów NB201**, runy przy b = 350, cele @50–@100 z prefiksu | `CLAUDE.md` (nowa pula), G1-V2, R2-D6; `rej:95` bez zmian | ≈ 0,04 worker-h |

#### T5.5 · `addendum-4:168`
**Przed:**
> **≈ 14,1–16,8 worker-h** (z A10, L5 i L6; bez L4); zegar ≈ 2,3–2,8 h przy 6 workerach; 2,0–2,4 % z 701,6 h

**Po:**
> **≈ 14,2–16,9 worker-h** (z L2, L3, L4, L5 i L6; bez kosztu II-Plus i bez scenariusza (b-1)); zegar ≈ 2,4–2,8 h przy 6 workerach; 2,0–2,4 % z 701,6 h

## 6. FWER: zakres twierdzenia

**Nie wolno pisać, że (B) kontroluje FWER na poziomie 0,05 we wszystkich układach.**

**Zdanie do prerejestracji:**

> In the checked synthetic configurations (common σ ∈ {1, 2} across strata, ρ ≤ 0.95, K = 9, n = 60), the familywise error of the gate-and-Holm procedure with the studentized permutation test stayed within the pre-specified tolerance of deviation O1 (≤ 0.060). It is not controlled at 0.05 in all configurations: at σ = 2 and ρ = 0.95 the test shows a real inflation, 0.0580 (95% CI [0.0548, 0.0612], R = 20,000). The tolerance of 0.060 is our convention, set after inspecting synthetic results.

**Zdanie do Limitations:**

> The studentized permutation test does not hold the nominal 5% familywise error everywhere. In synthetic checks it stayed within our tolerance of 0.060, but with unequal spread between arms (σ = 2) and very high pairing (ρ = 0.95) the error rate was 0.0580 (95% CI [0.0548, 0.0612]). We did not check strata with different σ.

Po polsku: w sprawdzonych układach (B) mieści się w tolerancji O1 (≤ 0,060), a przy σ = 2 i ρ = 0,95 ma realną inflację do 0,0580 (95 % CI [0,0548; 0,0612]).

#### T6.1 · `addendum-4:248`
**Przed:**
> **Zakres wniosku [WNIOSEK].** Test (B) mieści się w tolerancji O1 w sprawdzonych układach przy jednakowym σ we wszystkich warstwach. Przy σ = 2 i ρ = 0,95 ma małą, realną inflację.

**Po:**
> **Zakres wniosku [WNIOSEK].** Test (B) **nie kontroluje FWER na poziomie 0,05 we wszystkich układach**. W sprawdzonych układach, przy jednakowym σ we wszystkich warstwach, mieści się w tolerancji O1 (≤ 0,060). Przy σ = 2 i ρ = 0,95 ma realną inflację do 0,0580 (95 % CI [0,0548; 0,0612]). Zdania do prerejestracji i Limitations: piąty aneks §6.

#### T6.2 · `addendum-4:269`
**Przed:**
> z realną inflacją do 0,0580 przy σ = 2 i ρ = 0,95.

**Po:**
> z realną inflacją do 0,0580 (95 % CI [0,0548; 0,0612]) przy σ = 2 i ρ = 0,95. Nie wolno pisać, że (B) kontroluje FWER na poziomie 0,05 we wszystkich układach.

## 7. Plik wpisów do rejestru

`v006-g1-registry-entries-proposed.md` zawiera jeden skonsolidowany tekst dla każdej pozycji z `addendum-4:559-588`, listę fragmentów do przekreślenia, zmiany w planie i `CLAUDE.md`. Nic nie zostało wpisane. Wynik automatycznej kontroli: **35 wpisów, 30 faktów liczbowych zgodnych z ostatnim aneksem, który je zmienia, 81 różnych ID i 64 różnych liczb odnalezionych w łańcuchu plików, 18 nieaktualnych wartości nieobecnych, 11 fragmentów do przekreślenia znalezionych dosłownie w rejestrze. 0 błędów.**

## 8. Stan decyzji

| ID | Stan | Obowiązująca treść | Blokuje G1 |
|---|---|---|---|
| **A1** | wybór autora, niezapisany | `addendum-2:95-111`; zakres FWER: §6 | do zapisu |
| **A2** | wybór autora, niezapisany | `fixes-4:813-857`, `addendum:390-413` | do zapisu |
| **A3** | wybór autora, niezapisany | `addendum:324-388` | do zapisu |
| **A4** | wybór autora, niezapisany | `fixes-4:893-907` | do zapisu |
| **A5** | wybór autora, niezapisany | `fixes-4:909-926`, K2 w §2 | do zapisu; n_min |
| **A6** | nie jest decyzją | `fixes-4:195-212` | nie; blokuje użycie w tekście |
| **A7** | wybór autora, niezapisany | `fixes-4:928-945` | do zapisu |
| **A8-I** | wybór autora, niezapisany | `fixes-4:947-966`, T5.4 | do zapisu |
| **A8-II** | wybór autora, niezapisany | `addendum:419-446` | do zapisu |
| **A9** | wybór autora, niezapisany | `fixes-4:968-1004`, `addendum:476-501` | do zapisu |
| **A10** | wybór autora, niezapisany | `addendum:240-301`, `addendum-2:394-568`, `addendum-3:118-235`, T3.18 | do zapisu; b = 100 |
| **A11** | wybór autora, niezapisany | `addendum-3:35-116`, `addendum-4:31-201`, §5 dla L4 | do zapisu |
| **TOST** | wybór autora, niezapisany | `addendum-2:258-343` | do zapisu |
| **T/T′** | wybór autora, niezapisany | `addendum-2:345-353` | do zapisu |
| **M1** | wybór autora, niezapisany | `addendum-3:237-284`, `addendum-4:295-331` | do zapisu |
| **N-4 / K1** | wybór autora, niezapisany | §1, `addendum-4:333-363` | do zapisu |
| **K2** | wybór autora, niezapisany; n_min i zakres n [do potwierdzenia] | §2 | **tak**, potwierdzenie i zapis |
| **K3** | **[otwarte]** | §3.3 | **tak** |
| **R2-D1–D6, D21** | wybór autora, niezapisany | `fixes-4:216-461, 706-736`, poprawki z addendum-4 | do zapisu |
| **R2-D7–D13, D19, D20** | wybór autora, niezapisany | `fixes-4:463-601, 668-704`, T3 | do zapisu |
| **R2-D14** | **[otwarte]** | `fixes-4:603-614`; wiąże się z K3 | **tak** |
| **R2-D15** | **[otwarte]** | `fixes-4:616-628` | **tak** (lista ramion) |
| **R2-D16, D17** | [otwarte] | `fixes-4:630-653` | nie; D17 blokuje G6 |
| **R2-D18** | **[otwarte]** | `fixes-4:655-666` | **tak** (krok 1 R2-D4) |
| **R2-P7, P14, P20, P21, P22** | **[otwarte]** | `fixes-4:151-178` | **tak** |
| Pozostałe R2-Pn | [otwarte] | `fixes-4:151-178` | nie |
| **Plan (b-1)** | wybór autora, niezapisany; ramiona i H2′ [do potwierdzenia] | §4 | **tak**, potwierdzenie i zapis |
| **L4 (pilotaż s)** | wybór autora, niezapisany; reguła 90 % [do potwierdzenia] | §5 | **tak**, potwierdzenie i zapis |

## 9. Podsumowanie

### 9.1 Liczby zmienione względem addendum-4

| Liczba | addendum-4 | Ten aneks |
|---|---|---|
| Koszt toru G | ≈ 14,1–16,8 worker-h | **≈ 14,2–16,9 worker-h** |
| Zegar przy 6 workerach | ≈ 2,3–2,8 h | **≈ 2,4–2,8 h** |
| Koszt L4 | ≈ 0,08 worker-h | **≈ 0,21 worker-h** |
| Runy L4 | [otwarte] | **300** |
| Koszt celów NB201 | ≤ 0,01 worker-h | **≈ 0,04 worker-h** |
| Runy L5 | 240 | **≤ 240** |
| Runy L6 | 60 | **≤ 60** |
| Pola raportu N-4 | 5 | **6** (`fits_limit`) |
| Runy główne przy (b-1) | nie dotyczy | **2 940** |
| Koszt netto (b-1) | nie dotyczy | **≈ +1,7 do +2,5 worker-h** |
| Decyzje [otwarte] blokujące | K1, K2, R2-D7–D13, D19, D20, (b-1), L4 | **K3, R2-D14, D15, D18, R2-P7, P14, P20, P21, P22** |

**Bez zmian:** 12 ramion, 6 720 runów głównych, ≤ 7 200 selekcji, 3 420 runów P4, FWER (B) i MDE (B), GPU 136–313 GPU-h przy n = 8, s_tr = 2.

### 9.2 Pozostałe sprzeczności

| Sprawa | Na czym polega | Stan |
|---|---|---|
| **N-4 ↔ G1-V14** | wyzwalacz z odsetka duplikatów kontra raport tylko czasu; decyzja z celu | **K3, blokuje** |
| **„12 ramion” ↔ R2-D15** | D15 (b) dodałoby ramię | **blokuje** |
| **R2-D4 krok 1 ↔ R2-D18** | krok cytuje decyzję otwartą | **blokuje** |
| **Wybory ↔ R2-P7, P14, P20, P21, P22** | wybory cytują poprawki otwarte | **blokuje** |
| **n < n_kal ↔ G1-V15** | zmniejszone n nie spełnia kryterium stabilności | wybór autora; ujawnić |
| **Budżet GPU ↔ błąd średniej z 8 treningów** | budżet może zostać przekroczony | ujawnione; bez automatycznej zmiany |
| **L4 ↔ użyteczność** | „< 0,8” jest prawdopodobne także przy dużej mocy | ujawnione; stała do potwierdzenia |
| **(b-1) ↔ R2-D11** | pomiar cieniowy do 100 nie pokrywa horyzontu 350 | otwiera się tylko przy (b-1) |
| **R2-D17 ↔ `CLAUDE.md` „bajty hashowane”** | dwa pliki v005 różnią się w docstringu | [otwarte]; blokuje G6, nie G1 |
| **N-3 ↔ brak wartości celów, Q-3 ↔ N-4, koszt G na II-Plus** | jak w `addendum-4:607-623` | [otwarte] |
| **L6 ↔ `CLAUDE.md` §3** | każdy zbiór JAHS jest celem innego foldu | wybór autora; jedna suma |
| **Progi 0,060, 0,2775, k ≥ 3 i dolna granica 90 %** | stałe ustalone po wynikach syntetycznych | ujawnione |
| **R2-D1, D3, D4, A9 ↔ a), b)** | odpowiedź negatywna wymaga powrotu | czeka na odpowiedź; §4 |

### 9.3 Czego nie policzono

- MDE i FWER dla H1′ przy (b-1), K = 10, horyzont 350.
- Rozkład klasy mocy L4 przy wymogu „dla obu q”.
- Zmienność czasu treningu GPU, która decyduje o ryzyku przekroczenia budżetu.
- FWER (B) przy różnym σ między warstwami i błąd kierunku przy σ ≠ 1.
- Moc transferu dla (B), pełna krzywa mocy (B), rozmiar R = 10 000 poza komórkami z przekroczeniem.
- T′ w teście (B) i w bootstrapie.
- Błąd TOST między s = 0,85 a 0,90 oraz między 0,90 a 0,924 (tu s = udział identycznych par).
- Rozkład strefy najgorszej po dwóch wartościach q w A10.
- Czas runów v006, ładowanie mostu w L6, koszt ramion G na II-Plus i ramienia z Q-3.
- Symulacja KG z leniwą dominacją, wartości na benchmarkach, lektura źródeł statystycznych.

### 9.4 Stałe [do potwierdzenia]

| # | Stała | Propozycja | Gdzie |
|---|---|---|---|
| C1 | n_min | max(2, ⌈n_kal / 2⌉) | §2 |
| C2 | zakres reguły n | tylko treningi GPU (NHB); JAHS, FCNet, NB201 = n_kal | §2 |
| C3 | reguła mocy L4 | dolna granica 90 % | §5.3 |
| C4 | plan (b-1) | 5 ramion i H2′ z bramką | §4.2 |
| C5 | budżety pilotaży | L2: b = 100, L5: b = 350 | §3.1 |

Wartości `limit_days`, `workers` i `budget_gpu_h` autor podaje przed pilotażami. Nie blokują zamknięcia G1.

### 9.5 Dokładna lista tego, co blokuje zamknięcie G1

1. **K3:** wyzwalacz G1-V14 a N-4.
2. **R2-D14** (rozstrzygany razem z K3), **R2-D15** (lista ramion), **R2-D18** (krok 1 R2-D4).
3. **R2-P7, P14, P20, P21, P22**, bo cytują je wybrane decyzje.
4. **Potwierdzenie stałych C1–C5.**
5. **Zapis do rejestru** po poleceniu autora: wszystkie pozycje z `v006-g1-registry-entries-proposed.md`, razem z przekreśleniami.
6. **Zmiany w planie i `CLAUDE.md`** po poleceniu autora (ten sam plik).

Odpowiedzi a)–d) **nie blokują** zamknięcia G1 (`plan:39`). Plan przy (b-1) określa teraz, co się dzieje po odpowiedzi.

Nie blokują G1, ale blokują dalsze etapy: R2-D16, D17 (G6), PDF-y źródeł przed użyciem w tekście, pozostałe R2-Pn.

## Załącznik: rachunki

Tylko prototypy reguł na danych sztucznych, poza repozytorium, seed główny 20261122. Nie uruchomiono żadnego runu, pilotażu ani odczytu benchmarku. Środowisko: Python 3.13.5, NumPy 2.3.4, SciPy 1.16.2, `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1`.

```
python r9_proto.py all    # K1, K2, S: reguły N-4, n i mocy L4 (≈ 5 CPU-s)
python r9_check.py        # kontrola liczb i ID pliku wpisów
```

Łączny koszt prototypów i kontroli jest poniżej 1 CPU-min z limitu 5.

SHA-256: `r9_proto.py` `fa85c3a0b022c95769533d4d415d4b23cdff28c88a7f1a6daefb1f5840de06fa`; `r9_check.py` `d17c2cccada3fd56af5efd0cf8c59dead647f863bb953248d0bc214e773dd980`; `r9_s.json` `9951e7a10e0a889a7ad5544388ded0dc975ddff31d5cce4eb247084af1af8b26`.

<details><summary>r9_proto.py</summary>

```python
"""Fifth addendum: prototypes of rules on SYNTHETIC data only. No benchmark, no run, no pilot. Master seed 20261122. CPU limit 300 s.
Usage: r9_proto.py k1 | k2 | s | all"""
import json
import sys
import time
from fractions import Fraction as F

import numpy as np
from scipy.stats import norm, rankdata

sys.stdout.reconfigure(encoding='utf-8')
SEED, LIMIT = 20261122, 300.


def two_sig(x):
    return float(f'{float(x):.2g}')


def n4_report(ms_total, counts, grid_runs, limit_days, workers, failures, runs):
    """ms_total, counts: per method, integer ms and successful runs. Decision on the exact forecast, before rounding."""
    measured = all(counts.get(m, 0) > 0 for m in grid_runs)
    fc = sum(F(ms_total[m], counts[m]) * grid_runs[m] for m in grid_runs) if measured else None
    fits = measured and fc <= limit_days * 86_400_000 * workers
    return dict(item='N-4', runs=runs, failures=failures, pilot_seconds=two_sig(sum(ms_total.values()) / 1000),
                grid_forecast_seconds=None if fc is None else two_sig(fc / 1000), fits_limit=bool(fits))


def n_rule(n_kal, budget_ms, total_ms, c, seeds, n_min, per=417):
    """n_bud = max{n : per * n * seeds * total_ms / c <= budget_ms}, integer arithmetic. Returns (status, n, n_bud)."""
    n_bud = (budget_ms * c) // (per * seeds * total_ms)
    if n_bud < n_min:
        return 'stop', None, n_bud
    return 'ok', min(n_kal, n_bud), n_bud


def k1():
    g = np.random.default_rng([SEED, 1200])
    base = dict(ms_total={'P3': 6000, 'GP': 150000}, counts={'P3': 3, 'GP': 3}, grid_runs={'P3': 1000, 'GP': 100})
    fc = F(6000, 3) * 1000 + F(150000, 3) * 100           # 7 000 000 ms
    eq = n4_report(**base, limit_days=F(7000000, 86400000 * 6), workers=6, failures=0, runs=6)
    over = n4_report(**base, limit_days=F(6999999, 86400000 * 6), workers=6, failures=0, runs=6)
    miss = n4_report(ms_total={'P3': 6000, 'GP': 0}, counts={'P3': 3, 'GP': 0}, grid_runs={'P3': 1000, 'GP': 100}, limit_days=3, workers=6, failures=3, runs=6)
    print('forecast ms', int(fc), '; equal to the limit ->', eq['fits_limit'], '; 1 ms over ->', over['fits_limit'], '; method without a successful run ->', miss['fits_limit'], miss['grid_forecast_seconds'])
    print('fields', sorted(eq))
    flip = tot = 0
    for _ in range(20000):
        ms = {m: int(g.integers(1000, 10 ** 7)) for m in ('P3', 'GP', 'V')}
        c = {m: 3 for m in ms}
        runs = {m: int(g.integers(50, 2000)) for m in ms}
        f = sum(F(ms[m], 3) * runs[m] for m in ms)
        lim = f * F(int(g.integers(980, 1021)), 1000)     # limit within +-2 % of the forecast
        exact = f <= lim
        rounded = two_sig(f / 1000) * 1000 <= float(lim)
        flip += exact != rounded
        tot += 1
    print(f'decision on the 2-significant-digit value differs from the exact one in {flip}/{tot} cases near the limit')


def k2():
    g = np.random.default_rng([SEED, 1210])
    bad = mono = 0
    N = 20000
    for _ in range(N):
        total = int(g.integers(10 ** 5, 10 ** 8))
        c = int(g.integers(1, 9))
        seeds = int(g.integers(1, 4))
        budget = int(g.integers(10 ** 7, 10 ** 12))
        nk = int(g.integers(2, 33))
        st, n, nb = n_rule(nk, budget, total, c, seeds, 2)
        ok = 417 * nb * seeds * total <= budget * c < 417 * (nb + 1) * seeds * total
        bad += not ok
        if st == 'ok':
            bad += not (n <= nk and n >= 2)
        st2, n2, _ = n_rule(nk, budget * 2, total, c, seeds, 2)
        if st == 'ok':
            mono += not (st2 == 'ok' and n2 >= n)
    print(f'n_bud exact maximum, n <= n_kal, n >= n_min: {bad} violations in {N}; larger budget never lowers n: {mono} violations')
    t = 1000
    b = 417 * 6 * 2 * t
    print('tie: cost exactly = budget ->', n_rule(8, b, t * 8, 8, 2, 4), '; 1 ms less ->', n_rule(8, b - 1, t * 8, 8, 2, 4), '; below n_min ->', n_rule(8, 417 * 3 * 2 * t, t * 8, 8, 2, 4), '; budget not binding ->', n_rule(8, 417 * 20 * 2 * t, t * 8, 8, 2, 4))
    rows = []
    for cv in (.25, .5, 1.):
        sg = np.sqrt(np.log(1 + cv * cv))
        x = g.lognormal(-sg * sg / 2, sg, (40000, 8))          # true mean 1
        tbar = x.mean(1)
        B = 417 * 6 * 2 * 1.                                   # budget = true cost at n = 6
        nb = np.floor(B / (417 * 2 * tbar))
        n = np.minimum(8, nb)
        rows.append((cv, round(float(np.mean(417 * n * 2 > B)), 3), round(float(np.quantile(n * 417 * 2 / B, .95)), 3), round(float(np.mean(n < 3)), 4)))
    print('A5 mean of 8 trainings, budget = true cost at n = 6, n_kal = 8: (CV, P(true cost > budget), 95th percentile of true cost / budget, P(n < 3))', rows)


def stats(a, b):
    """a, b: (R, S, n). Returns T and per-source V of the studentized statistic."""
    n = a.shape[2]
    r = rankdata(np.concatenate([a, b], 2), axis=2)
    ra, rb = r[:, :, :n], r[:, :, n:]
    A = 1 - 2 * (ra - rankdata(a, axis=2)) / n
    B = 2 * (rb - rankdata(b, axis=2)) / n - 1
    dk = A.mean(2)
    phi = A + B - 2 * dk[:, :, None]
    return dk.mean(1), (phi ** 2).sum(2) / (n * (n - 1))


def gen(g, R, s_true, S=2, n=30, tau=.4):
    """Paired runs share the part before the end of the 2nd FIHC call (e2) and the base length after it; the remainder diverges."""
    e2 = np.ceil(g.uniform(30, 70, (R, S, n)))
    base = np.exp(g.normal(np.log(80), .55, (R, S, n)))
    v0 = np.minimum(351, np.ceil(e2 + base * np.exp(g.normal(-tau * tau / 2, tau, base.shape))))
    kg = np.minimum(351, np.ceil(e2 + (1 - s_true) * base * np.exp(g.normal(-tau * tau / 2, tau, base.shape))))
    return v0, kg, np.maximum(v0 - e2, 0)


def s_pilot():
    g = np.random.default_rng([SEED, 1220])
    rows = []
    for st in (0, .02, .04, .06, .08, .10, .12, .15, .20, .30):
        a, b, d = gen(g, 2000, st, 2, 200)
        T0, V0 = stats(b, a)                         # evaluated arm = KG; positive = KG faster
        tr = T0.mean()
        Vn = V0.mean() * 200 / 60                    # variance of one stratum at n = 60
        pi = 0. if Vn <= 1e-15 else float(norm.cdf(tr / np.sqrt(Vn / 10) - norm.isf(.025)))
        a, b, d = gen(g, 4000, st)
        T, V = stats(b, a)
        sp = np.sqrt(V.sum(1)) / 2
        sd = np.sqrt(V.mean(1) * (30 / 60) / 10)
        s_hat = (a - b).sum((1, 2)) / np.maximum(d.sum((1, 2)), 1)
        rho = float(np.mean([np.corrcoef(rankdata(a[i, 0]), rankdata(b[i, 0]))[0, 1] for i in range(200)]))
        o = dict(s_true=st, delta=round(float(tr), 4), rho=round(rho, 3), power_true=round(pi, 3), s_hat_median=round(float(np.median(s_hat)), 3))
        for nm, z in (('point', 0.), ('L80', norm.isf(.2)), ('L90', norm.isf(.1)), ('L95', norm.isf(.05))):
            ph = np.zeros(len(T))                    # SE = 0: power is reported as < .8
            w = sd > 1e-12
            ph[w] = norm.cdf((T[w] - z * sp[w]) / sd[w] - norm.isf(.025))
            o[nm] = round(float(np.mean(ph >= .8)), 3)
        rows.append(o)
        print(o, flush=True)
    json.dump(rows, open('r9_s.json', 'w'))


if __name__ == '__main__':
    t = time.process_time()
    m = sys.argv[1]
    if m in ('k1', 'all'):
        k1()
    if m in ('k2', 'all'):
        k2()
    if m in ('s', 'all'):
        s_pilot()
    c = time.process_time() - t
    print('CPU s', round(c, 1))
    assert c <= LIMIT
```

</details>

<details><summary>r9_check.py</summary>

```python
"""Consistency check of v006-g1-registry-entries-proposed.md against the latest addendum that changes each number or ID.
Reads only notes in notes/plans/v006. Usage: r9_check.py <registry.md> <addendum5.md>"""
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
G1 = r'C:\Workspace\Uczelnia\p3net_gecco2027\notes\plans\v006\g1'
P = 'v006-g1-validation-fixes-4'
CHAIN = [('addendum-4', P + '-addendum-4.md'), ('addendum-3', P + '-addendum-3.md'), ('addendum-2', P + '-addendum-2.md'), ('addendum', P + '-addendum.md'), ('fixes-4', P + '.md'),
         ('fixes-0', 'v006-g1-validation-fixes-0.md'), ('rej', 'v006-g1-decisions.md'), ('plan', r'..\v006-plan.md')]
ROWS = ['A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7', 'A8-I', 'A8-II', 'A9', 'A10', 'A11', 'TOST', 'T/T′', 'M1', 'N-4', 'K2', 'R2-D1', 'R2-D2', 'R2-D3', 'R2-D4', 'R2-D5', 'R2-D6', 'R2-D7', 'R2-D8',
        'R2-D9', 'R2-D10', 'R2-D11', 'R2-D12', 'R2-D13', 'R2-D19', 'R2-D20', 'R2-D21', 'Plan (b-1)', 'L4']
FIELDS = ('**Stan:**', '**Treść', '**Źródło:**', '**Data:**')
FACTS = {  # name: (exact string, must be in the latest source named)
    'cost G': ('14,2–16,9 worker-h', 'addendum-5'), 'clock': ('2,4–2,8 h', 'addendum-5'), 'share': ('2,0–2,4 %', 'addendum-5'), 'L4 runs': ('300', 'addendum-5'), 'L4 cost': ('0,21 worker-h', 'addendum-5'),
    'targets cost': ('0,04 worker-h', 'addendum-5'), 'b-1 runs': ('2 940', 'addendum-5'), 'b-1 net': ('+1,7 do +2,5', 'addendum-5'), 'L6 cost': ('0,33–1,09', 'addendum-4'), 'FWER recheck': ('0,0580', 'addendum-4'),
    'FWER CI': ('[0,0548; 0,0612]', 'addendum-4'), 'O1 threshold': ('0,060', 'addendum-2'), 'TOST low': ('0,2775', 'addendum-2'), 'TOST m': ('0,147', 'fixes-4'), 'MDE s1': ('0,099 / 0,074 / 0,056 / 0,041 / 0,025', 'addendum-2'),
    'MDE s2': ('0,102 / 0,081 / 0,072 / 0,061 / 0,054', 'addendum-2'), 'seed pool': ('182–211', 'fixes-4'), 'A3 cfg': ('393 210', 'addendum'), 'A10 runs': ('480', 'addendum'), 'runs': ('6 720', 'fixes-4'),
    'selection': ('7 200', 'fixes-4'), 'P4': ('3 420', 'fixes-4'), 'GPU': ('136–313', 'fixes-4'), 'GPU pilot': ('0,16–0,38', 'fixes-4'), 'oracle': ('3 336', 'fixes-4'), 'A10 cost': ('0,08–0,66', 'addendum'),
    'L90': ('1,282', 'addendum-5'), 'wrong sign': ('24 000', 'addendum-4'), 'zones W': ('0,080', 'addendum-2'), 'zones P': ('0,102', 'addendum-2')}
STALE = ['13,6–14,7', '13,7–15,4', '14,0–16,0', '14,1–16,8', '≈ 0,31', '0,0585', '0,099 / 0,072 / 0,056 / 0,042', '0,100 / 0,074', '2,3–2,7', '2,3–2,8', 'T-δ jako test główny', 'test główny = T-δ', 'do G6a nikt',
         'P11 i', 'z wpisem w P11', '0,101 / 0,081', 'K2 z czwartego', '[otwarte], K1']
ID_RE = re.compile(r'(?<![\w-])(R2-D\d+|R2-P\d+|G1-[A-Z]{0,2}\d+|A\d{1,2}(?:-I{1,2})?|L[1-6]|C[1-5]|K[123]|N-[1-6]|Q-[1-4])(?![\w])')
NUM_RE = re.compile(r'(?<![\w.,])\d{1,3}(?: \d{3})+(?:,\d+)?(?![\d])|(?<![\w.,])\d+,\d+(?![\d])')


def main(reg_path, ad5_path):
    reg = open(reg_path, encoding='utf-8').read()
    body = reg.split('## 2. Fragmenty do przekreślenia')[0] + reg[reg.index('## 3. Pozycje bez wpisu'):]
    body = body.split('## 6. Automatyczna kontrola')[0]
    ad5 = open(ad5_path, encoding='utf-8').read()
    src = {'addendum-5': ad5}
    for k, f in CHAIN:
        src[k] = open(rf'{G1}\{f}', encoding='utf-8').read()
    order = ['addendum-5'] + [k for k, _ in CHAIN]
    out = dict(errors=[])
    heads = re.findall(r'^### (.+)$', body, re.M)
    blocks = re.split(r'^### ', body, flags=re.M)[1:]
    bykey = {}
    for r in ROWS:
        m = [b for b in blocks if b.startswith(r + '.') or b.startswith(r + '\n') or b.startswith(r + ' ')]
        if len(m) != 1:
            out['errors'].append(f'entry {r}: {len(m)} blocks')
        else:
            bykey[r] = m[0]
            for fd in FIELDS:
                if fd not in m[0]:
                    out['errors'].append(f'entry {r}: no field {fd}')
            if '2026-11-23' not in m[0] or 'Zależność a–d' not in m[0]:
                out['errors'].append(f'entry {r}: no date or a–d dependency')
            if r != 'A6' and '**W:**' not in m[0]:
                out['errors'].append(f'entry {r}: no W')
    out['entries'] = len(bykey)
    for w in ('**Przed:**', '**Po:**'):
        if w in reg:
            out['errors'].append('before/after chain in registry file: ' + w)
    for n, (s, where) in FACTS.items():
        if s not in reg:
            out['errors'].append(f'fact {n}: {s} missing in registry')
        if s not in src[where]:
            out['errors'].append(f'fact {n}: {s} missing in {where}')
    out['facts'] = len(FACTS)
    for s in STALE:
        if s in body:
            out['errors'].append('stale value in registry: ' + s)
    out['stale_patterns'] = len(STALE)
    ids = sorted(set(ID_RE.findall(body)))
    unknown = [i for i in ids if not any(re.search(r'(?<![\w-])' + re.escape(i) + r'(?!\w)', src[k]) for k in order)]
    out['ids'] = len(ids)
    if unknown:
        out['errors'].append('unknown IDs: ' + ', '.join(unknown))
    nums = sorted(set(NUM_RE.findall(body)))
    miss = [x for x in nums if not any(x in src[k] for k in order)]
    out['numbers'] = len(nums)
    if miss:
        out['errors'].append('numbers not in any source: ' + ', '.join(miss))
    out['ok'] = not out['errors']
    return out


if __name__ == '__main__':
    r = main(sys.argv[1], sys.argv[2])
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r['ok'] else 1)
```

</details>
