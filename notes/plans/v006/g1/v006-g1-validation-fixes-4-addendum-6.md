# v006 G1: szósty aneks do `v006-g1-validation-fixes-4.md`

Data: 2026-11-23. Aneks niczego nie wdraża i nie zmienia żadnego istniejącego pliku. To nie jest polecenie „zapisz”: rejestr, plan i `CLAUDE.md` są bez zmian. Nie uruchomiono żadnego runu ani pilotażu.

**Status.** Pozycje oznaczone **[wybór autora, niezapisany w rejestrze]** autor wybrał, ale nie ma ich jeszcze w `v006-g1-decisions.md`. Pełny tekst wpisów: `v006-g1-registry-entries-proposed-2.md`, który zastępuje `v006-g1-registry-entries-proposed.md`.

Wejście: **fixes-4** (MD5 `59034e1be2056bfc088155ef3b43729f`), **addendum-5** (`3169dd9a6b833bb001342cf4c76921fe`), `v006-g1-registry-entries-proposed.md` (`90f9ac5e57fa7502fd54c418303f738f`), rejestr (`984945687f78898526d9e10c13a47c9c`), plan (`af99bf283bc90597692484a1020ed372`), PDF Hirose i in. 2026. Skróty `rej:N`, `plan:N`, `f0:N` jak wcześniej. Oznaczenia: [SPR] · NIESPRAWDZONE · [WNIOSEK] · [SZACUNEK] · [RACHUNEK].

Pojęcia używane niżej:
- **Duplikat funkcjonalny** = ewaluacja genotypu, którego wejście surogatu było już w tym runie ocenione. Przy Adamie dotyczy genotypów różniących się tylko nieaktywnym momentum.
- **b_class** = klasa odpowiedzi na pytanie b): tak, b-1, b-2 albo brak odpowiedzi.
- **L1–L6** = zamknięta lista wyjątków od zakazu „żadnego ramienia G przed G6b”.
- **Pytanie 6** = pytanie o zmienne warunkowe w mailu do M. Przewoźniczka. Jest osobne od pytań a–d.

**NIESPRAWDZONE:**
- **Jaką wartość momentum surogat II-Plus dostaje przy Adamie.** Artykuł mówi, że momentum jest wtedy nieaktywne, ale nie podaje kodowania tego stanu w 15-wymiarowym wejściu. Kodu ani wag benchmarku nie ma w repozytorium. To wymaganie wobec N-1 i N-2 (§1.2).
- Czy surogat daje identyczne wyniki dla trzech wartości momentum przy Adamie. Sprawdzi to test adaptera w N-3.
- Czasy runów v006, koszt ramion G na II-Plus, wartości na benchmarkach.
- Strażnik L4, adapter momentum i zepsucie grafu KG działają jako prototypy na danych sztucznych.

## 0. Podsumowanie

**Wszystkie decyzje blokujące G1 są podjęte. Do zamknięcia G1 brakuje tylko polecenia „zapisz” i wykonania zapisu (§9.5).** W pliku wpisów nie ma już pozycji blokujących ze statusem otwartym.

**Co zmienia ten aneks:**
- K3 + R2-D14: momentum jest zwykłą zmienną we wszystkich metodach, a wyzwalacz z N-4 znika.
- L4 biegnie **tylko** przy b_class = b-1 przed G6a.
- Plan (b-1) ma **7 ramion i 4 020 runów głównych**.
- Koszt toru G bez (b-1): **≈ 14,0–16,7 worker-h**. Przy (b-1): **≈ 17,4–20,9 worker-h**.

**Dwa ustalenia wymagające uwagi:**
1. **Kanonizacja ma dwa znaczenia.** Kanonizacja **genotypu** jest sprzeczna z G1-V14 (c) i zostaje przekreślona. Podanie surogatowi stanu „inactive” przy Adamie jest potrzebne i zostaje, ale genotyp i budżet się nie zmieniają (§1.2).
2. **Zepsuty graf KG nie ma „niezależności”.** G1-V7 opisuje zamianę krawędzi na niezależność, a KG zna tylko krawędzie i pary nieznane. Przy (b-1) zamiana przenosi krawędź do par nieznanych, a parę nieznaną do krawędzi (§4).

## 1. K3 i R2-D14

**[wybór autora, niezapisany w rejestrze]** K3 (a) + R2-D14 (a).

### 1.1 Reguła

- Momentum jest **zwykłą zmienną** genotypu we wszystkich metodach, także przy Adamie.
- Ruch po momentum przy Adamie **kosztuje ewaluację**. Żadna metoda go nie pomija.
- Odsetek duplikatów funkcjonalnych raportujemy **po G7**. Nie wpływa na reprezentację, siatkę ani hipotezy.
- Wyzwalacz „jeśli pilotaż N-4 pokaże duży odsetek duplikatów” jest usunięty, a wariant (b′) odpada razem z nim.
- Para momentum–optymalizator zostaje zależna z definicji przestrzeni (G1-O14).

### 1.2 Jak adapter II-Plus traktuje momentum przy Adamie

**Co mówi źródło [SPR, Hirose i in. 2026].**
- s. 4: „when Adam [36] is selected, since recommended values exist for the exponential decay rates, we designed a conditional search space where the momentum becomes inactive”.
- s. 5, Tabela 2: Momentum „0.7 – 0.9 for SGD / RMSprop”, „Inactive for Adam”. Tabela 3: 0.7, 0.8, 0.9.
- s. 6: „The input features for surrogate models consist of 15 dimensions”; momentum należy do cech użytych „without any further mathematical transformations”.

**Czego źródło nie mówi: NIESPRAWDZONE.** Artykuł nie podaje, jaka liczba stoi w cesze momentum przy Adamie. To ważne, bo MLP dostający trzy różne liczby mógłby zwrócić trzy różne wyniki, czyli zmienna nieaktywna w definicji byłaby aktywna w surogacie.

**Wymaganie wobec N-1 i N-2.**
1. Genotyp ma zawsze obie zmienne: optymalizator (3 wartości) i momentum (3 wartości). Adapter **nie zmienia genotypu**.
2. Przy SGD i RMSprop adapter podaje surogatowi wartość momentum z genotypu.
3. Przy Adamie adapter podaje **stan „inactive” dokładnie tak, jak koduje go oficjalny kod benchmarku**. N-1 zapisuje to kodowanie w karcie, z plikiem i linią.
4. Jeśli oficjalny kod nie definiuje tego stanu: **stop do decyzji autora**. Nie wymyślamy wartości.
5. Cache i budżet są kluczowane **pełnym genotypem** (`implementation/lib/src/p3net/v005/common.py:69-110`, `stepper.py:85-95` [SPR]). Adapter działa za nimi, więc (Adam, 0,7) i (Adam, 0,8) to dwa genotypy i dwie ewaluacje. W kodzie v005 i harnessie słowo „momentum” występuje tylko jako wewnętrzny parametr REINFORCE (`baselines/reinforce.py:83`), niezwiązany z tą zmienną [SPR, wyszukanie], więc Z-7 pozostaje nienaruszone.

**W:**
- (i) Trzy genotypy różniące się tylko momentum przy Adamie mają różne klucze cache i są obciążane trzema ewaluacjami.
- (ii) Dla tych genotypów adapter zwraca identyczne wartości obu celów. **Test N-3 na prawdziwym surogacie zwraca wyłącznie pass/fail.** Niepowodzenie oznacza stop do decyzji autora.
- (iii) Żadna metoda nie pomija ruchu po momentum.
- (iv) Brak zdefiniowanego stanu „inactive” kończy się odmową.
- (v) Log runu zawiera liczbę duplikatów funkcjonalnych, a raport po G7 podaje ich odsetek per metoda.
- (vi) Reprezentacja nie zależy od żadnego wyniku N-4.

Prototyp [RACHUNEK P]: 3 klucze, 3 obciążenia, identyczne cele, ponowny genotyp bez kosztu, 2 duplikaty na 3 ewaluacje przy Adamie, 0 przy SGD, odmowa przy braku stanu „inactive”.

### 1.3 Przed/po

#### S1.1 · `addendum-5:359`
**Przed:**
> | **(a)** | **Usunąć wyzwalacz.** Reprezentacja (c) z G1-V14 zostaje na stałe,

**Po:**
> | **(a) [wybór autora, niezapisany w rejestrze]** | **Usunąć wyzwalacz.** Reprezentacja (c) z G1-V14 zostaje na stałe,

#### S1.2 · `addendum-5:363`
**Przed:**
> - **W przy (a):** kod reprezentacji nie zależy od żadnego wyniku N-4; log runów zawiera liczbę duplikatów.

**Po:**
> - **W:** (i)–(vi) z szóstego aneksu §1.2.

#### S1.3 · `addendum-5:366`
**Przed:**
> - **Rekomendacja: (a).** Jako jedyna nie wprowadza decyzji z instancji docelowej i nowej stałej.

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (a).** Jako jedyna nie wprowadza decyzji z instancji docelowej i nowej stałej.

#### S1.4 · `fixes-4:607`
**Przed:**
> Przekreślić G1-O14 w części „pomijany”; `plan:112` → G1-V14 (c)

**Po:**
> Przekreślić w G1-O14 kanonizację genotypu i pomijanie ruchu, a w G1-V14 wyzwalacz z N-4 i wariant (b′); `plan:112` → G1-V14 (c) z wymaganiem z szóstego aneksu §1.2

#### S1.5 · `fixes-4:610`
**Przed:**
> **W:** liczba duplikatów funkcjonalnych w logu.

**Po:**
> **W:** (i)–(vi) z szóstego aneksu §1.2, w tym liczba duplikatów funkcjonalnych w logu.

#### S1.6 · `fixes-4:611`
**Przed:**
> **Rekomendacja: (a).** Te same warunki dla wszystkich metod.

**Po:**
> **[wybór autora, niezapisany w rejestrze]: (a).** Te same warunki dla wszystkich metod.

#### S1.7 · `fixes-4:613`
**Przed:**
> Tak samo u wszystkich; duży odsetek uruchamia wariant (a) z G1-V14.

**Po:**
> Tak samo u wszystkich, a odsetek raportujemy po G7. Nie uruchamia zmiany reprezentacji.

#### S1.8 · `addendum-5:26`
**Przed:**
> 1. **K3 (nowe).** G1-V14 (`rej:144`) zmienia reprezentację momentum,

**Po:**
> 1. **K3, rozstrzygnięte wyborem autora (szósty aneks §1).** G1-V14 (`rej:144`) zmieniał reprezentację momentum,

## 2. R2-D15, R2-D18 i poprawki R2-P

**[wybór autora, niezapisany w rejestrze]** R2-D15 (a), R2-D18 (a), R2-P7, P14, P20, P21, P22.

**Kontrola zgodności.**

| Pozycja | Sprawdzenie | Wynik |
|---|---|---|
| R2-D15 (a) | główna siatka bez KG-losowego; 12 ramion; KG-losowy tylko w L4 i planie (b-1) | zgodne z `fixes-4:623` i §3–§4 |
| R2-D18 (a) | krok 1 R2-D4; tylko NB201 przed G6a; NHB ↔ NB201 przez protokoły z PDF-ów | zgodne z R2-D5, A4 |
| R2-P7 | moment pomiarów w G3 → bazy celów po G6a | zgodne z A4, R2-D4 |
| R2-P14 | jedno q\* na fold | zgodne z R2-D2, A3 |
| R2-P20 | k na II-Plus od P⁺ wśród 28 par | zgodne z A3, A7 |
| R2-P21 | P4 na II-Plus tylko dla KG | zgodne z R2-D3, D13 |
| R2-P22 | kappa między G6a i G6b | zgodne z R2-D4, krok 7 |

#### S2.1 · `fixes-4:624`
**Przed:**
> **Rekomendacja: (a).** Przy horyzoncie 100 flaga dotyczy

**Po:**
> **[wybór autora, niezapisany w rejestrze]: (a).** Przy horyzoncie 100 flaga dotyczy

#### S2.2 · `fixes-4:663`
**Przed:**
> **Rekomendacja: (a).**

**Po:**
> **[wybór autora, niezapisany w rejestrze]: (a).**

#### S2.3 · `fixes-4:163`
**Przed:**
> | P7 | `rej:61, 98, 99` |

**Po:**
> | P7 [wybór autora, niezapisany w rejestrze: A4 (a)] | `rej:61, 98, 99` |

#### S2.4 · `fixes-4:170`
**Przed:**
> | P14 | `rej:136` (iv) |

**Po:**
> | P14 [wybór autora, niezapisany w rejestrze] | `rej:136` (iv) |

#### S2.5 · `fixes-4:176`
**Przed:**
> | P20 | `rej:121` (G1-O13) |

**Po:**
> | P20 [wybór autora, niezapisany w rejestrze] | `rej:121` (G1-O13) |

#### S2.6 · `fixes-4:177`
**Przed:**
> | P21 | `rej:166` (krok 10) |

**Po:**
> | P21 [wybór autora, niezapisany w rejestrze] | `rej:166` (krok 10) |

#### S2.7 · `fixes-4:178`
**Przed:**
> | P22 | `rej:161` (krok 5), kolumna „kiedy” |

**Po:**
> | P22 [wybór autora, niezapisany w rejestrze] | `rej:161` (krok 5), kolumna „kiedy” |

## 3. L4: tylko przy (b-1) przed G6a

**[wybór autora, niezapisany w rejestrze]**

| Stan przed startem L4 | Czy L4 biegnie | Skutek dla KG |
|---|---|---|
| **b_class = b-1, zapisane przed G6a** | **tak** | moc wg reguły 90 % |
| tak | nie | plan główny |
| b-2 | nie | plan główny, zmiana opisu |
| brak odpowiedzi | nie | plan główny |
| niejednoznaczna | nie; G6a czeka na rozstrzygnięcie | po rozstrzygnięciu jak wyżej |
| **odpowiedź po G6a, także b-1** | **nie** | przy (b-1) wynik KG jest **eksploracyjny**, chyba że autor przyjmie jawne odstępstwo |

Strażnik manifestu odmawia każdego runu L4 poza pierwszym wierszem. Jedyny inny przypadek to (b-1) po G6a z zapisanym odstępstwem autora. Prototyp: 11 przypadków, 0 błędnych decyzji [RACHUNEK P].

**Koszt.** L4 (≈ 0,21 worker-h) i cele NB201 przy b = 350 (+0,031 worker-h) są potrzebne **tylko przy (b-1)**, więc przechodzą do kosztu warunkowego. Bez (b-1) cele NB201 biegną przy b = 100, ≤ 0,01 worker-h.

| Składnik | worker-h |
|---|---|
| Stan z addendum-5 | 14,21–16,93 |
| L4 poza sumą | −0,205 |
| Cele NB201 przy b = 350 poza sumą | −0,031 |
| **Tor G bez (b-1)** | **≈ 14,0–16,7** |

Zegar przy 6 workerach ≈ 2,3–2,8 h, czyli 2,0–2,4 % z 701,6 h.

**W dla L4, dopisane:**
- (ix) Manifest L4 zawiera datowany zapis b_class = b-1 wcześniejszy niż pierwszy run L4 i hash G6a.
- (x) Przy każdej innej klasie albo po G6a strażnik odmawia. Wyjątkiem jest (b-1) po G6a z zapisanym odstępstwem autora.
- (xi) Przy (b-1) cele @50, @75 i @100 z runów b = 350 są równe celom z runów b = 100 na tych samych seedach.

#### S3.1 · `addendum-5:456`
**Przed:**
> - **Instancje:** NB201 cifar100 i ImageNet16-120. **Seedy:** 31–60. **b = 350.**

**Po:**
> - **Warunek startu:** b_class = b-1, zapisane przed G6a. W każdym innym przypadku żaden run L4 nie startuje.
> - **Instancje:** NB201 cifar100 i ImageNet16-120. **Seedy:** 31–60. **b = 350.**

#### S3.2 · `addendum-5:460`
**Przed:**
> - **Cele @200 i @350:** runy celów A8-I (182–211) trzeba wykonać przy b = 350, a @50, @75 i @100 wziąć z prefiksu. Koszt rośnie z ≤ 0,01 do ≈ **0,04 worker-h** (60 × 2,46 s).

**Po:**
> - **Cele @200 i @350, tylko przy (b-1):** runy celów A8-I (182–211) wykonujemy przy b = 350, a @50, @75 i @100 bierzemy z prefiksu. Koszt ≈ **0,04 worker-h** (60 × 2,46 s). Bez (b-1) cele biegną przy b = 100, ≤ 0,01 worker-h.

#### S3.3 · `addendum-5:481`
**Przed:**
> Przy odpowiedzi innej niż (b-1) wynik L4 niczego nie zmienia.

**Po:**
> Przy odpowiedzi innej niż (b-1) L4 nie biegnie. Przy (b-1) po G6a L4 nie biegnie, a wynik KG jest eksploracyjny, chyba że autor przyjmie jawne odstępstwo.

#### S3.4 · `addendum-5:529-534`
**Przed:**
> | Stan z addendum-4 (w tym 0,08 za L4) | 14,05–16,78 | … | **Razem** | **≈ 14,2–16,9** | … Zegar przy 6 workerach ≈ 2,4–2,8 h, czyli 2,0–2,4 % z 701,6 h.

**Po:**
> Tabela z szóstego aneksu §3: tor G bez (b-1) ≈ 14,0–16,7 worker-h, zegar ≈ 2,3–2,8 h przy 6 workerach, 2,0–2,4 % z 701,6 h. L4 i cele przy b = 350 są w koszcie warunkowym (b-1).

#### S3.5 · `addendum-5:541`
**Przed:**
> | **L4** | Pilotaż s, b = 350, q ∈ {10, 30} bez selekcji [wybór autora, niezapisany w rejestrze] | V0, KG, KG-losowy | NB201 cifar100, ImageNet16-120 (R2-D5) | 31–60 | po G4, przed G6a | 300 | ≈ 0,21 [SZACUNEK] |

**Po:**
> | **L4** | Pilotaż s, **tylko gdy przed G6a b_class = b-1**, b = 350, q ∈ {10, 30} bez selekcji [wybór autora, niezapisany w rejestrze] | V0, KG, KG-losowy | NB201 cifar100, ImageNet16-120 (R2-D5) | 31–60 | po G4, przed G6a | 0 albo 300 | 0 albo ≈ 0,21 [SZACUNEK], w koszcie warunkowym |

#### S3.6 · `addendum-5:555`
**Przed:**
> | Pilotaż s na NB201 (L4) | w sumie | **≈ 0,21** [SZACUNEK] | 300 runów × 2,46 s |

**Po:**
> | Pilotaż s na NB201 (L4) | **poza sumą, koszt warunkowy (b-1)** | **≈ 0,21** [SZACUNEK] | 300 runów × 2,46 s |

#### S3.7 · `addendum-5:562`
**Przed:**
> | **(b)** | **Nowy zakres 182–211 tylko dla celów NB201**, runy przy b = 350, cele @50–@100 z prefiksu | `CLAUDE.md` (nowa pula), G1-V2, R2-D6; `rej:95` bez zmian | ≈ 0,04 worker-h |

**Po:**
> | **(b)** | **Nowy zakres 182–211 tylko dla celów NB201**, runy przy b = 100; przy (b-1) przy b = 350, a cele @50–@100 z prefiksu | `CLAUDE.md` (nowa pula), G1-V2, R2-D6; `rej:95` bez zmian | ≤ 0,01 worker-h; przy (b-1) ≈ 0,04 worker-h |

#### S3.8 · `addendum-5:569`
**Przed:**
> **≈ 14,2–16,9 worker-h** (z L2, L3, L4, L5 i L6; bez kosztu II-Plus i bez scenariusza (b-1)); zegar ≈ 2,4–2,8 h przy 6 workerach; 2,0–2,4 % z 701,6 h

**Po:**
> **≈ 14,0–16,7 worker-h** (z L2, L3, L5 i L6; bez L4, bez kosztu II-Plus i bez scenariusza (b-1)); zegar ≈ 2,3–2,8 h przy 6 workerach; 2,0–2,4 % z 701,6 h

#### S3.9 · `addendum-5:29`
**Przed:**
> Po przeliczeniu tor G ma **≈ 14,2–16,9 worker-h** (§5.4).

**Po:**
> Po przeniesieniu L4 do kosztu warunkowego tor G bez (b-1) ma **≈ 14,0–16,7 worker-h** (szósty aneks §3).

## 4. Plan przy (b-1)

**[wybór autora, niezapisany w rejestrze]** 7 ramion: **V0, V0-v005-order, KG, KG-losowy, słaba, zła, oracle KG**. Klasyfikacja odpowiedzi, H1′ i H2′ jak w `addendum-5:374-402`.

**Słaba i zła jako wersje grafu KG (G1-V7).** Punkt wyjścia to graf KG przy q\*, per cel, zamiany 10 % i 50 %, strumień `seed + 10⁶`, algorytm liczby zamian z R2-D12. KG ma tylko krawędzie i pary nieznane, więc **zamiana przenosi krawędź do par nieznanych, a parę nieznaną do krawędzi**. Gęstość zostaje stała. Prototyp: 8 000 przypadków, 0 naruszeń gęstości, determinizmu i liczby zamian [RACHUNEK P].

**II-Plus bez zmian względem `addendum-5:412`:** V0, KG, KG-losowy, oracle KG. Słaba i zła biegną na 9 przestrzeniach.

**Runy główne:** 7 × 9 × 60 + 4 × 60 = **4 020**.

**Koszt warunkowy [SZACUNEK z `f0:698-703`].**

| Składnik | worker-h |
|---|---|
| Ramiona: 12 → 7 | −3,71 |
| Selekcja przy b = 350 na KG i KG-losowym: 8,83 zamiast 1,19–1,92 | +6,91 do +7,64 |
| **Netto przed przeniesieniem L4** | **≈ +3,2 do +3,9** |
| L4 | +0,205 |
| Cele NB201 przy b = 350 | +0,031 |
| **Netto względem toru G bez (b-1)** | **≈ +3,4 do +4,2** |
| **Tor G przy (b-1)** | **≈ 17,4–20,9** |

Zegar przy 6 workerach ≈ 2,9–3,5 h, czyli 2,5–3,0 % z 701,6 h. Rachunek nie uwzględnia zmiany kosztu P4 i pomiaru cieniowego, bo R2-D11 trzeba wtedy otworzyć ponownie.

#### S4.1 · `addendum-5:400`
**Przed:**
> - **H2′ [do potwierdzenia]:** KG vs KG-losowy,

**Po:**
> - **H2′ [wybór autora, niezapisany w rejestrze]:** KG vs KG-losowy,

#### S4.2 · `addendum-5:401`
**Przed:**
> - **Ramiona [do potwierdzenia], 5:** V0, V0-v005-order, KG, KG-losowy, oracle KG. NKG-zamknięty, q = 0, NKG-1/x, losowa, słaba, zła, losowy(q_r\*) i oracle NKG **nie biegną**, bo opierają się na mechanizmie uznanym za błędny albo na grafie NKG.

**Po:**
> - **Ramiona [wybór autora, niezapisany w rejestrze], 7:** V0, V0-v005-order, KG, KG-losowy, słaba, zła, oracle KG. Słaba i zła to wersje grafu KG wg G1-V7. NKG-zamknięty, q = 0, NKG-1/x, losowa, losowy(q_r\*) i oracle NKG **nie biegną**, bo opierają się na mechanizmie uznanym za błędny albo na grafie NKG.

#### S4.3 · `addendum-5:402`
**Przed:**
> - **Moc:** wynik L4 (§5). „< 0,8” oznacza, że wynik KG jest **eksploracyjny** i v006 nie ma wtedy hipotezy potwierdzającej.

**Po:**
> - **Moc:** wynik L4 (§5), tylko przy b_class = b-1 zapisanym przed G6a. „< 0,8” oznacza, że wynik KG jest **eksploracyjny** i v006 nie ma wtedy hipotezy potwierdzającej.

#### S4.4 · `addendum-5:408-410`
**Przed:**
> | Ramiona: 12 → 5 | −5,19 | … | **Netto** | **≈ +1,7 do +2,5** |

**Po:**
> Tabela z szóstego aneksu §4: ramiona 12 → 7 = −3,71, netto ≈ +3,2 do +3,9 przed przeniesieniem L4 i ≈ +3,4 do +4,2 po przeniesieniu.

#### S4.5 · `addendum-5:412`
**Przed:**
> Runy główne przy (b-1): 5 × 9 × 60 + 4 × 60 = **2 940** (na II-Plus: V0, KG, KG-losowy, oracle KG).

**Po:**
> Runy główne przy (b-1): 7 × 9 × 60 + 4 × 60 = **4 020** (na II-Plus: V0, KG, KG-losowy, oracle KG).

#### S4.6 · `addendum-5:416`
**Przed:**
> - **Po G6a:** jawne odstępstwo. Zamrożone analizy są raportowane jak zaplanowano, a obok plan z §4.2 i obydwa wyniki.

**Po:**
> - **Po G6a:** jawne odstępstwo. L4 nie biegnie, a wynik KG jest eksploracyjny, chyba że autor przyjmie jawne odstępstwo także dla L4. Zamrożone analizy są raportowane jak zaplanowano, a obok plan z §4.2 i obydwa wyniki.

#### S4.7 · `addendum-5:426`
**Przed:**
> | **G1-V9, G1-T3, R2-D8, R2-D15** | lista ramion: 5; KG-losowy wymagany |

**Po:**
> | **G1-V9, G1-T3, R2-D8, R2-D15** | lista ramion: 7; KG-losowy wymagany |
> | **G1-V7, G1-8, R2-D12** | słaba i zła są wersjami grafu KG, a zamiana przenosi krawędź do par nieznanych; „losowa” przy q\* nie biegnie, a kontrolą jest KG-losowy |

#### S4.8 · `addendum-5:438`
**Przed:**
> | **A10, L1, L2, L5, L6** | kontrasty i ramiona wg listy pięciu ramion; L4 bez zmian |

**Po:**
> | **A10, L1, L2, L5, L6** | kontrasty i ramiona wg listy siedmiu ramion; L4 biegnie tylko przy b_class = b-1 przed G6a |

## 5. Stałe

**[wybór autora, niezapisany w rejestrze]** Wszystkie są **nasze i nie mają źródła**.

| # | Stała | Wartość | Pochodzenie |
|---|---|---|---|
| C1 | n_min | max(2, ⌈n_kal / 2⌉) | nasz wybór; kalibracja porównuje n z 2n |
| C2 | zakres reguły n | tylko treningi GPU (NHB); JAHS, FCNet, NB201 = n_kal | nasz wybór; wąski wyjątek w R2-D5 |
| C3 | reguła mocy L4 | dolna granica 90 % | ustalona na danych syntetycznych (`addendum-5:485-496`) |
| C4 | plan (b-1) | **zastąpione §4 (7 ramion)**, H2′ bez zmian | wybór autora |
| C5 | budżety pilotaży | L2: b = 100, L5: b = 350 | nasz wybór, zgodny z G1-V2, V3 i V5 |

#### S5.1 · `addendum-5:691-695`
**Przed:**
> | C1 | n_min | max(2, ⌈n_kal / 2⌉) | §2 | … | C4 | plan (b-1) | 5 ramion i H2′ z bramką | §4.2 | … | C5 | budżety pilotaży | L2: b = 100, L5: b = 350 | §3.1 |

**Po:**
> Tabela z szóstego aneksu §5. C1, C2, C3 i C5: wybór autora, niezapisany w rejestrze. C4 z 5 ramionami jest zastąpione planem z 7 ramionami.

## 6. Pytanie 6 do M. Przewoźniczka

**Stan faktyczny.** Mail poszedł z pytaniem 6 w **starszej wersji**: nieaktywna zmienna ma stałą wartość, a eLyMPuS jej nie rusza. Obowiązuje wybór z §1: momentum jest zwykłą zmienną, a ruch kosztuje ewaluację. Mail opisuje więc **inny wariant niż wybrany**. Pytania a–d bez zmian.

**Odpowiedź nie potwierdza automatycznie naszego wariantu.**

| Odpowiedź na pytanie 6 | Skutek |
|---|---|
| zgoda na pomijanie, czyli na wariant z maila | **R2-D14 bez zmian**, bo obowiązują równe warunki metod. Pomijanie może trafić do `v007-ideas.md` |
| brak uwag | **R2-D14 bez zmian**; brak uwag do wariantu z maila nie jest zgodą na zwykłą zmienną |
| **zastrzeżenie wobec zwykłej zmiennej** | **powrót do R2-D14** i decyzja autora |

## 7. Plik wpisów

`v006-g1-registry-entries-proposed-2.md` jest pełny i samodzielny. Zawiera wszystkie wpisy, fragmenty do przekreślenia dosłownie z rejestru, zmiany w planie i `CLAUDE.md` oraz osobną listę otwartych pozycji niezależnych od G1. Nie zawiera pozycji „do potwierdzenia” ani otwartych pozycji blokujących G1.

Wynik automatycznej kontroli: **44 wpisów, 35 faktów liczbowych zgodnych z ostatnim aneksem, który je zmienia, 92 różnych ID i 74 różnych liczb odnalezionych w łańcuchu plików, 10 cytatów zgodnych ze źródłem, 25 nieaktualnych wartości nieobecnych, 20 fragmentów do przekreślenia znalezionych dosłownie w rejestrze. 0 błędów.**

## 8. Stan decyzji

| ID | Stan | Obowiązująca treść | Blokuje G1 |
|---|---|---|---|
| **A1–A5, A7–A11** | wybór autora, niezapisany | wpisy w pliku proposed-2 | do zapisu |
| **A6** | nie jest decyzją | `fixes-4:195-212` | nie; blokuje użycie w tekście |
| **TOST, T/T′, M1** | wybór autora, niezapisany | wpisy w pliku proposed-2 | do zapisu |
| **N-4 / K1, K2** | wybór autora, niezapisany | `addendum-5` §1–§2 | do zapisu |
| **K3, R2-D14** | wybór autora, niezapisany | §1 | do zapisu |
| **R2-D1–D13, D15, D18–D21** | wybór autora, niezapisany | wpisy w pliku proposed-2 | do zapisu |
| **R2-P7, P14, P20, P21, P22** | wybór autora, niezapisany | §2 | do zapisu |
| **C1–C3, C5** | wybór autora, niezapisany | §5 | do zapisu |
| **Plan (b-1)** | wybór autora, niezapisany; 7 ramion | §4, `addendum-5:374-402` | do zapisu |
| **L4** | wybór autora, niezapisany; tylko przy b-1 | §3, `addendum-5` §5 | do zapisu |
| R2-D16, R2-D17 | [otwarte] | `fixes-4:630-653` | nie; R2-D17 blokuje G6 |
| Pozostałe R2-Pn | [otwarte] | `fixes-4:151-178` | nie |

## 9. Podsumowanie

### 9.1 Liczby zmienione względem addendum-5

| Liczba | addendum-5 | Ten aneks |
|---|---|---|
| Tor G bez (b-1) | ≈ 14,2–16,9 worker-h | **≈ 14,0–16,7 worker-h** |
| Zegar bez (b-1) | ≈ 2,4–2,8 h | **≈ 2,3–2,8 h** |
| L4 w sumie głównej | ≈ 0,21 worker-h | **0; ≈ 0,21 w koszcie warunkowym** |
| Runy L4 | 300 | **0 albo 300** |
| Cele NB201 | ≈ 0,04 worker-h | **≤ 0,01; przy (b-1) ≈ 0,04** |
| Ramiona przy (b-1) | 5 | **7** |
| Runy główne przy (b-1) | 2 940 | **4 020** |
| Składnik ramion przy (b-1) | −5,19 | **−3,71** |
| Netto (b-1) przed przeniesieniem L4 | ≈ +1,7 do +2,5 | **≈ +3,2 do +3,9** |
| Netto (b-1) względem toru bez (b-1) | nie podano | **≈ +3,4 do +4,2** |
| Tor G przy (b-1) | nie podano | **≈ 17,4–20,9 worker-h**, ≈ 2,9–3,5 h, 2,5–3,0 % |

**Bez zmian:** 12 ramion, 6 720 runów głównych, ≤ 7 200 selekcji, 3 420 runów P4, FWER i MDE (B), GPU 136–313 GPU-h przy n = 8, s_tr = 2.

### 9.2 Pozostałe sprzeczności

Żadna nie blokuje zamknięcia G1.

| Sprawa | Na czym polega | Stan |
|---|---|---|
| **Pytanie 6 ↔ R2-D14** | mail opisuje wariant „eLyMPuS nie rusza”, a wybrano zwykłą zmienną | reguła w §6 |
| **Para momentum–optymalizator: `rej:120` ↔ `rej:122`** | O12 wymienia pary z momentum jako nieznane, a O14 tę parę jako zależną z definicji. Nie wiadomo, czy ta krawędź wchodzi do P⁺ i k na II-Plus | do rozstrzygnięcia w N-6 i karcie G2 |
| **Stan „inactive” w surogacie** | kodowanie nieznane z artykułu | N-1, N-2; brak definicji = stop |
| **N-3 ↔ brak wartości celów** | asercje „zakresy celów” czytają II-Plus; test momentum zwraca tylko pass/fail | zakresy: otwarte, przed N-3 |
| **Q-3 ↔ N-4; koszt G na II-Plus** | N-4 nie mierzy tych ramion | NIESPRAWDZONE |
| **n < n_kal ↔ G1-V15; budżet GPU ↔ średnia z 8 treningów** | jak w `addendum-5:660-673` | ujawnione |
| **L4 ↔ użyteczność** | „< 0,8” jest prawdopodobne także przy dużej mocy | ujawnione |
| **(b-1) ↔ R2-D11** | pomiar cieniowy do 100 nie pokrywa horyzontu 350 | otwiera się tylko przy (b-1) |
| **R2-D17 ↔ `CLAUDE.md` „bajty hashowane”** | dwa pliki v005 różnią się w docstringu | otwarte; blokuje G6 |
| **L6 ↔ `CLAUDE.md` §3** | każdy zbiór JAHS jest celem innego foldu | wybór autora; jedna suma |
| **Progi 0,060, 0,2775, k ≥ 3 i dolna granica 90 %** | ustalone po wynikach syntetycznych | ujawnione |
| **R2-D1, D3, D4, A9 ↔ a), b)** | odpowiedź negatywna wymaga powrotu | czeka na odpowiedź |

### 9.3 Czego nie policzono

- Kodowanie stanu „inactive” i równość wyników surogatu przy Adamie.
- Odsetek duplikatów funkcjonalnych na II-Plus. Pojawi się dopiero po G7.
- MDE i FWER dla H1′ i H2′ przy (b-1), K = 10, horyzont 350.
- Koszt P4 i pomiaru cieniowego przy (b-1).
- Rozkład klasy mocy L4 przy wymogu „dla obu q”.
- Zmienność czasu treningu GPU.
- FWER (B) przy różnym σ między warstwami i błąd kierunku przy σ ≠ 1.
- Moc transferu dla (B), pełna krzywa mocy (B), rozmiar R = 10 000 poza komórkami z przekroczeniem.
- T′ w teście (B) i w bootstrapie.
- Błąd TOST między s = 0,85 a 0,90 oraz między 0,90 a 0,924.
- Rozkład strefy najgorszej po dwóch wartościach q w A10.
- Czas runów v006, ładowanie mostu w L6, koszt ramion G na II-Plus i ramienia z Q-3.
- Symulacja KG z leniwą dominacją, wartości na benchmarkach, lektura źródeł statystycznych.

### 9.4 Wartości, które autor podaje przed pilotażami

| Wartość | Przed czym | Propozycja | Gdzie trafia |
|---|---|---|---|
| `limit_days` | N-4 | 3 dni serwera (`plan:115`) | manifest N-4 |
| `workers` | N-4 | liczba workerów serwera, w rachunkach kosztu 6 | manifest N-4 |
| `budget_gpu_h` | pilotaż GPU A5 | brak propozycji; szacunek treningów 136–313 GPU-h przy n = 8, s_tr = 2 | manifest A5 |
| `b_class` z datą i cytatem | G6a; przy b-1 także L4 | klasyfikuje autor | rejestr i manifest G6a |

### 9.5 Dokładna lista tego, co blokuje zamknięcie G1

1. **Polecenie autora „zapisz”.**
2. **Zapis do `v006-g1-decisions.md`:** nowa sekcja z `v006-g1-registry-entries-proposed-2.md` i przekreślenia z jej §2.
3. **Zmiany w `v006-plan.md` i `CLAUDE.md`** z §4 i §5 tego pliku.

Odpowiedzi a)–d) i na pytanie 6 **nie blokują** zamknięcia G1 (`plan:39`). Negatywna odpowiedź na a) lub b) albo zastrzeżenie w pytaniu 6 oznacza powrót do wskazanych decyzji.

Poza G1: R2-D16, R2-D17 (G6), pozostałe R2-Pn, PDF-y źródeł przed użyciem w tekście oraz kodowanie „inactive” (N-1, N-2).

## Załącznik: rachunki

Tylko prototypy reguł i kontrola spójności, poza repozytorium, seed główny 20261122. Nie uruchomiono żadnego runu, pilotażu ani odczytu benchmarku. Kod v005 (`EvalCache`, `Budget`) zaimportowany tylko do odczytu. Środowisko: Python 3.13.5, `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1`, `PYTHONPATH=implementation/lib/src`.

```
python r10_proto.py                                     # momentum, strażnik L4, zepsuty graf KG (≈ 1 CPU-s)
python r10_check.py <registry-2.md> <addendum-6.md>     # liczby, ID, cytaty
```

Łączny koszt jest poniżej 1 CPU-min z limitu 5.

SHA-256: `r10_proto.py` `97d63559e9f804df2c24901dee64ad52e60ee445a3b03cbdb10cf8de4e9e4416`; `r10_check.py` `04cb0fd076e4556822435fd9263e2c41eeaed2f3dcad7a77f24b34d5a42c077a`.

<details><summary>r10_proto.py</summary>

```python
"""Sixth addendum: rule prototypes on SYNTHETIC data only. No benchmark, no run, no pilot. Master seed 20261122.
v005 EvalCache and Budget are imported read-only. Usage: r10_proto.py"""
import itertools
import random
import sys
import time

from p3net.problem.genotype import Genotype
from p3net.v005.common import Budget, EvalCache

sys.stdout.reconfigure(encoding='utf-8')
SEED = 20261122
OPT = ('SGD', 'RMSprop', 'Adam')
MOM = (.7, .8, .9)
PAIRS = list(itertools.combinations(range(10), 2))


def surrogate_input(g, inactive):
    """g = (arch, optimizer index, momentum index). The genotype is never changed; only the surrogate input is."""
    a, o, m = g
    if OPT[o] == 'Adam':
        if inactive is None:
            raise ValueError('inactive representation not defined by the benchmark: stop (N-1 / N-2)')
        return a, o, inactive
    return a, o, MOM[m]


def f(x):
    a, o, m = x
    return (round((a * 7 + o * 3) % 11 + m, 6), round((a + o) % 5 + .1, 6))


def duplicates(history, inactive):
    seen, d = set(), 0
    for g in history:
        x = surrogate_input(g, inactive)
        d += x in seen
        seen.add(x)
    return d, len(history)


def check_momentum():
    cache, budget = EvalCache(), Budget(100)
    h = []
    for m in range(3):
        g = Genotype(values=(5, 2, m))
        assert budget.charge(g, cache)
        cache.put(g, f(surrogate_input(tuple(g.values), -1.)))
        h.append(tuple(g.values))
    same = len({cache.get(Genotype(values=x)) for x in h}) == 1
    print('Adam, 3 momentum values: distinct cache keys', len(cache), '; evaluations charged', budget.used, '; identical objectives', same)
    used = budget.used
    budget.charge(Genotype(values=(5, 2, 1)), cache)
    print('same genotype again: extra charge', budget.used - used)
    print('duplicates in the Adam history:', duplicates(h, -1.), '; SGD history:', duplicates([(5, 0, m) for m in range(3)], -1.))
    try:
        surrogate_input((5, 2, 0), None)
        print('missing inactive representation: NOT refused')
    except ValueError:
        print('missing inactive representation: refused')


def guard_l4(b_class, stage, deviation=False):
    if stage == 'before_G6a':
        return b_class == 'b-1'
    return bool(deviation and b_class == 'b-1')


def check_l4():
    T = [(c, 'before_G6a', False, c == 'b-1') for c in ('tak', 'b-1', 'b-2', 'brak odpowiedzi', 'niejednoznaczna')]
    T += [(c, 'after_G6a', False, False) for c in ('tak', 'b-1', 'b-2', 'brak odpowiedzi')]
    T += [('b-1', 'after_G6a', True, True), ('b-2', 'after_G6a', True, False)]
    print('L4 guard:', len(T), 'cases; wrong decisions', sum(guard_l4(c, s, d) != e for c, s, d, e in T))


def corrupt_kg(E, f_ab, seed):
    """KG has edges and unknown pairs; a swap turns an edge into unknown and an unknown pair into an edge."""
    rng = random.Random(seed + 10 ** 6)
    a, b = f_ab
    unk = [p for p in PAIRS if p not in E]
    e = sorted(E)
    if not e or not unk:
        return set(E), 0
    s = max(1, min((2 * a * len(e) + b) // (2 * b), len(e), len(unk)))
    return (set(E) - set(rng.sample(e, s))) | set(rng.sample(unk, s)), s


def check_kg():
    r = random.Random(SEED)
    bad = n = 0
    for _ in range(4000):
        E = set(r.sample(PAIRS, r.randint(1, 44)))
        sd = r.randint(122, 181)
        for fr in ((1, 10), (1, 2)):
            x, s = corrupt_kg(E, fr, sd)
            y, _ = corrupt_kg(E, fr, sd)
            n += 1
            bad += not (len(x) == len(E) and x == y and len(E - x) == s and 1 <= s <= min(len(E), len(PAIRS) - len(E)))
    print(f'weak / bad versions of the KG graph: {n} cases, violations of density, determinism and swap count: {bad}')


if __name__ == '__main__':
    t = time.process_time()
    check_momentum()
    check_l4()
    check_kg()
    print('CPU s', round(time.process_time() - t, 2))
```

</details>

<details><summary>r10_check.py</summary>

```python
"""Consistency check of v006-g1-registry-entries-proposed-2.md against the latest addendum that changes each number, ID or quotation.
Reads only notes and one PDF. Usage: r10_check.py <registry-2.md> <addendum-6.md>"""
import glob
import json
import re
import sys

from pypdf import PdfReader

sys.stdout.reconfigure(encoding='utf-8')
ROOT = r'C:\Workspace\Uczelnia\p3net_gecco2027'
G1 = ROOT + r'\notes\plans\v006\g1'
P = 'v006-g1-validation-fixes-4'
CHAIN = [('addendum-5', P + '-addendum-5.md'), ('addendum-4', P + '-addendum-4.md'), ('addendum-3', P + '-addendum-3.md'), ('addendum-2', P + '-addendum-2.md'), ('addendum', P + '-addendum.md'),
         ('fixes-4', P + '.md'), ('fixes-0', 'v006-g1-validation-fixes-0.md'), ('rej', 'v006-g1-decisions.md'), ('plan', r'..\v006-plan.md')]
ROWS = ['A1', 'A2', 'A3', 'A4', 'A5', 'A6', 'A7', 'A8-I', 'A8-II', 'A9', 'A10', 'A11', 'TOST', 'T/T′', 'M1', 'N-4', 'K2', 'K3', 'R2-D1', 'R2-D2', 'R2-D3', 'R2-D4', 'R2-D5', 'R2-D6', 'R2-D7', 'R2-D8',
        'R2-D9', 'R2-D10', 'R2-D11', 'R2-D12', 'R2-D13', 'R2-D14', 'R2-D15', 'R2-D18', 'R2-D19', 'R2-D20', 'R2-D21', 'R2-P7', 'R2-P14', 'R2-P20', 'R2-P21', 'R2-P22', 'Plan (b-1)', 'L4']
FIELDS = ('**Stan:**', '**Treść', '**Źródło:**', '**Data:**')
FACTS = {
    'cost G': ('14,0–16,7 worker-h', 'addendum-6'), 'clock': ('2,3–2,8 h', 'addendum-6'), 'share': ('2,0–2,4 %', 'addendum-6'), 'cost b-1': ('17,4–20,9', 'addendum-6'), 'clock b-1': ('2,9–3,5 h', 'addendum-6'),
    'share b-1': ('2,5–3,0 %', 'addendum-6'), 'runs b-1': ('4 020', 'addendum-6'), 'net b-1': ('+3,2 do +3,9', 'addendum-6'), 'net after L4': ('+3,4 do +4,2', 'addendum-6'), 'L4 runs': ('0 albo 300', 'addendum-6'),
    'L4 cost': ('0,21 worker-h', 'addendum-6'), 'targets b-1': ('0,04 worker-h', 'addendum-6'), 'targets': ('≤ 0,01 worker-h', 'addendum-6'), 'L6 cost': ('0,33–1,09', 'addendum-4'), 'FWER recheck': ('0,0580', 'addendum-5'),
    'FWER CI': ('[0,0548; 0,0612]', 'addendum-5'), 'O1 threshold': ('0,060', 'addendum-2'), 'TOST low': ('0,2775', 'addendum-2'), 'TOST m': ('0,147', 'fixes-4'), 'MDE s1': ('0,099 / 0,074 / 0,056 / 0,041 / 0,025', 'addendum-2'),
    'MDE s2': ('0,102 / 0,081 / 0,072 / 0,061 / 0,054', 'addendum-2'), 'seed pool': ('182–211', 'fixes-4'), 'A3 cfg': ('393 210', 'addendum'), 'A10 runs': ('480', 'addendum'), 'runs': ('6 720', 'addendum-6'),
    'selection': ('7 200', 'addendum-6'), 'P4': ('3 420', 'addendum-6'), 'GPU': ('136–313', 'addendum-6'), 'GPU pilot': ('0,16–0,38', 'fixes-4'), 'oracle': ('3 336', 'fixes-4'), 'A10 cost': ('0,08–0,66', 'addendum'),
    'L90': ('1,282', 'addendum-5'), 'wrong sign': ('24 000', 'addendum-4'), 'zones W': ('0,080', 'addendum-2'), 'zones P': ('0,102', 'addendum-2')}
STALE = ['13,6–14,7', '13,7–15,4', '14,0–16,0', '14,1–16,8', '14,2–16,9', '2,4–2,8', '≈ 0,31', '0,0585', '0,099 / 0,072 / 0,056 / 0,042', '0,100 / 0,074', '2,3–2,7', 'T-δ jako test główny', 'test główny = T-δ', 'do G6a nikt',
         'z wpisem w P11', '0,101 / 0,081', 'K2 z czwartego', '[otwarte], K1', '2 940', '+1,7 do +2,5', '−5,19', 'Ramiona (5)', '5 ramion', 'pięciu ramion', 'do potwierdzenia']
QUOTES = {  # verbatim text that must also be in the named source
    'addendum-5': ['In the checked synthetic configurations (common σ ∈ {1, 2} across strata, ρ ≤ 0.95, K = 9, n = 60), the familywise error of the gate-and-Holm procedure with the studentized permutation test stayed within the pre-specified tolerance of deviation O1 (≤ 0.060).',
                   'The studentized permutation test does not hold the nominal 5% familywise error everywhere.'],
    'addendum-4': ['In 10 of the 10 spaces |δ| could not reach the margin because the arms barely differ; the equivalence follows from this construction and is not independent evidence that the knowledge is neutral.',
                   'The minimum of three edges for q > 0 is our own constant, chosen after inspecting synthetic results only; it has no source in the literature and no benchmark value was used to set it.'],
    'addendum-2': ['The difference between KG and V0 lies within the equivalence margin (|δ| < 0.147) but is not zero'],
    'fixes-4': ['powtórka nieudanych runów, liczba w raporcie', 'seedy **1–30**']}
PDF_QUOTES = ['when Adam [36] is selected, since recommended values exist for the exponential decay rates, we designed a conditional search space where the momentum becomes inactive',
              'The input features for surrogate models consist of 15 dimensions', 'without any further mathematical transformations']
ID_RE = re.compile(r'(?<![\w-])(R2-D\d+|R2-P\d+|G1-[A-Z]{0,2}\d+|A\d{1,2}(?:-I{1,2})?|L[1-6]|C[1-5]|K[123]|N-[1-6]|Q-[1-4])(?![\w])')
NUM_RE = re.compile(r'(?<![\w.,])\d{1,3}(?: \d{3})+(?:,\d+)?(?![\d])|(?<![\w.,])\d+,\d+(?![\d])')


def norm(t):
    return re.sub(r'\s+', ' ', t.replace('dimen- sions', 'dimensions'))


def main(reg_path, ad6_path):
    reg = open(reg_path, encoding='utf-8').read()
    a = reg.index('## 2. Fragmenty do przekreślenia')
    b = reg.index('## 3. Pozycje otwarte niezależne od G1')
    c = reg.index('## 4. Proponowane zmiany w planie')
    d = reg.index('## 6. Automatyczna kontrola')
    entries, section3, rest = reg[:a], reg[b:c], reg[c:d]
    body = entries + section3 + rest
    no_open = entries + rest
    ad6 = open(ad6_path, encoding='utf-8').read()
    src = {'addendum-6': ad6}
    for k, f in CHAIN:
        src[k] = open(rf'{G1}\{f}', encoding='utf-8').read()
    order = ['addendum-6'] + [k for k, _ in CHAIN]
    out = dict(errors=[])
    blocks = re.split(r'^### ', entries, flags=re.M)[1:]
    n = 0
    for r in ROWS:
        m = [x for x in blocks if x.startswith(r + '.') or x.startswith(r + '\n') or x.startswith(r + ' ')]
        if len(m) != 1:
            out['errors'].append(f'entry {r}: {len(m)} blocks')
            continue
        n += 1
        for fd in FIELDS:
            if fd not in m[0]:
                out['errors'].append(f'entry {r}: no field {fd}')
        if '2026-11-23' not in m[0] or 'Zależność a–d' not in m[0]:
            out['errors'].append(f'entry {r}: no date or a–d dependency')
        if r != 'A6' and '**W:**' not in m[0]:
            out['errors'].append(f'entry {r}: no W')
    out['entries'] = n
    for w in ('**Przed:**', '**Po:**'):
        if w in reg:
            out['errors'].append('before/after chain: ' + w)
    if '[otwarte]' in no_open:
        out['errors'].append('[otwarte] outside the section of open items independent of G1')
    if 'do potwierdzenia' in body.lower():
        out['errors'].append('pending confirmation found')
    for k, (s, where) in FACTS.items():
        if s not in reg:
            out['errors'].append(f'fact {k}: {s} missing in registry')
        if s not in src[where]:
            out['errors'].append(f'fact {k}: {s} missing in {where}')
    out['facts'] = len(FACTS)
    for s in STALE:
        if s.lower() in body.lower():
            out['errors'].append('stale value in registry: ' + s)
    out['stale_patterns'] = len(STALE)
    q = 0
    for where, L in QUOTES.items():
        for s in L:
            q += 1
            if s not in reg:
                out['errors'].append('quote missing in registry: ' + s[:60])
            if s not in src[where]:
                out['errors'].append(f'quote missing in {where}: ' + s[:60])
    pdf = glob.glob(ROOT + r'\notes\articles\NAS\NAS-HPO-Bench-II-Plus*')[0]
    txt = norm(' '.join(p.extract_text() or '' for p in PdfReader(pdf).pages)).replace('- ', '')
    for s in PDF_QUOTES:
        q += 1
        if s not in reg:
            out['errors'].append('PDF quote missing in registry: ' + s[:60])
        if s.replace('- ', '') not in txt:
            out['errors'].append('PDF quote not in PDF: ' + s[:60])
    out['quotes'] = q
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
