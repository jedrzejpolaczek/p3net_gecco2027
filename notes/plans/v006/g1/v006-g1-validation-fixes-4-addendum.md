# v006 G1: aneks do `v006-g1-validation-fixes-4.md`

Data: 2026-11-23. Status: **wszystko [otwarte]**. Aneks niczego nie wdraża i nie zmienia żadnego istniejącego pliku. Każda zmiana ma postać przed/po ze wskazaniem linii fixes-4 (`fixes-4:N`, MD5 `59034e1be2056bfc088155ef3b43729f`).

Wejście: `v006-g1-validation-fixes-4.md` oraz `v006-g1-paired-test-comparison-2.md` (**porównanie-2**, MD5 `791681c6bcb3fb24c9fa958ef30e2016`). Skróty `rej:N`, `plan:N` i `elympus.py:N` jak w fixes-4. Oznaczenia: [SPR] · NIESPRAWDZONE · [WNIOSEK] · [SZACUNEK] · [RACHUNEK] · „źródło wtórne”.

**NIESPRAWDZONE:**
- **TOST KG vs V0 przy ρ ≥ 0,85 z remisami i przy ρ = 0,7 z remisami ≥ 50 %.** Porównanie-2 zatrzymało się przed tym zakresem, a syntetyczne KG–V0 ma ρ ≈ 0,945. Dokończenie to decyzja autora (porównanie-2 §6.1; TOST ≈ 290 s, całość ≈ 9 CPU-min) i tu go nie uruchomiłem.
- Rozmiar T-δ przy zamianach na `mech.csv` i przy warstwach o różnych ρ, σ i remisach **w siatce porównania-2** (w fixes-4:793 jest tylko wcześniejsze, mniejsze sprawdzenie).
- Wartości ρ, remisów i σ na benchmarkach. Nowe rachunki są wyłącznie syntetyczne.
- Zgodność wzoru wariancji T-δ z literaturą. Konietschke i Pauly (2012) oraz Munzel (1999) znam tylko ze źródła wtórnego; **wymagają PDF-u**.
- Czas runu NB201 w kodzie v006 (koszt pilotażu A10 jest przedziałem).

## 0. Podsumowanie

| Punkt | Zmiana | Rekomendacja [otwarte] |
|---|---|---|
| A1 | Żadna reguła nie wskazuje T-δ. Algorytm dostaje poprawkę SE = 0, a MDE zależy także od σ i remisów | **T-δ′ jako test główny + (B) jako zadeklarowana analiza wrażliwości**, zapisane jako odstępstwo |
| A10 (nowe) | Pomiar ρ i remisów na źródłach NB201, 480 runów, ≈ 0,08–0,66 worker-h | przyjąć; wynik niczego nie zmienia automatycznie |
| A3 | Plateau wymaga równych (k_f1, k_f2) w każdym źródle selekcji | przyjąć algorytm z §3 |
| A2 (b) | Log niezgodności świeżej wartości z pamięcią, tylko do odczytu | przyjąć; **przy b ≤ 100 log był pusty z powodu harmonogramu** |
| A8-II (nowe) | N-5 na II-Plus to osobna decyzja | **jawny wyjątek dla 62–91** |
| A9 | H4 w opcji (b) byłaby raczej kontrolą mechanizmu | rekomendacja (a) bez zmian |

**Najważniejsza rzecz do decyzji.** Gdyby krok 1 reguły z porównania-2 poprawić na wielokrotne testowanie (Bonferroni), obie procedury przechodzą, a krok 3 wybiera **(B), nie T-δ** (§1.1). Moja rekomendacja T-δ′ nie jest więc wynikiem żadnej reguły.

## 1. A1: test przy wspólnych seedach

### 1.1 Wynik i jawne odstępstwo

**Odstępstwo O-A1 [otwarte].** Pierwotna reguła wyboru (`v006-g1-paired-test-comparison.md` §3) wybrała **(d)**, test permutacyjny bez studentyzacji. Rekomendacja T-δ′ odchodzi od tego wyniku. Jeśli autor ją przyjmie, odstępstwo trafia do prerejestracji razem z obydwoma wynikami z tabeli.

| Reguła | Dane | Wynik | Rozmiar | Minimalna moc, δ = 0,04, ρ > 0 |
|---|---|---|---|---|
| **Pierwotna** (4 procedury) | 16 scenariuszy, R = 10 000, próg 0,0544 | **(d)** | (d) ≤ 0,052 | (d) 0,344; Wilcoxon 0,333; Pratt 0,334; van Elteren 0,017 |
| **Druga** (A = T-δ, B = permutacja studentyzowana) | 167 komórek, R = 1 000, próg 0,0638 | **brak wyboru (krok 4)** | (A) 3 komórki ponad progiem, maks. 0,066; (B) 10 komórek, maks. 0,072 | (A) 0,242; (B) 0,240 |
| Kontrola poza regułą | 9 komórek z przekroczeniem, R = 4 000, próg 0,0569 | nie zmienia wyniku reguły | (A) 0 z 9; (B) 2 z 9, maks. 0,0635 | — |
| **Wrażliwość, poza regułą** [RACHUNEK R] | krok 1 z progiem Bonferroniego dla 167 komórek = 0,076 | **(B)**, bo różnica mocy 0,002 ≤ 0,02 (krok 3) | (A) 0 i (B) 0 komórek ponad progiem | (A) 0,242; (B) 0,240 |

**Powód odstępstwa.**
1. Pierwotna reguła nie obejmowała różnego rozrzutu ramion. Przy δ = 0 i σ = 2 rozmiar (d) sięga 0,125–0,129, więc (d) nie testuje δ = 0, a tę wielkość raportuje TOST.
2. Druga reguła nie wybiera niczego, a jej krok 1 odrzuciłby także procedurę o dokładnym rozmiarze 0,05 z prawdopodobieństwem 0,992 (porównanie-2 §2).
3. Między (A) i (B) rozstrzyga diagnostyka: w kontroli R = 4 000 (A) nie przekracza progu, a (B) przekracza go przy ρ = 0,95 i σ = 2. Mediana mocy (A) jest niższa o ≤ 0,010 przy każdym ρ > 0.

**Dlaczego to nadal słabszy dowód niż reguła [WNIOSEK].** Kontrola objęła tylko komórki z przekroczeniem i powstała po obejrzeniu pierwszego przebiegu. Poprawienie kroku 1 teraz także byłoby decyzją po wyniku. Dlatego proponuję raportować oba testy (§1.2, krok 8), a o teście głównym decyduje autor.

### 1.2 Zmiany w tekście A1

#### Z1.1 · `fixes-4:746`
**Przed:**
> **Algorytm T-δ (opcja a).** Wejście: w każdej z K warstw n_k par (a_i, b_i), mniejsza miara = lepiej.

**Po:**
> **Algorytm T-δ′ (opcja a).** Wejście: w każdej z K warstw n_k ≥ 2 par (a_i, b_i), mniejsza miara = lepiej. Miara G1-V2 jest średnią trzech budżetów, więc znaki liczymy na całkowitej sumie trzech budżetów (3m), aby remis nie zależał od zaokrąglenia. Wyjście: T, SE, z, p, kierunek i flaga przypadku zdegenerowanego.

#### Z1.2 · `fixes-4:747-749`
**Przed:**
> 1. A_i = średnia po j z sign(b_j − a_i), B_i = średnia po j z sign(b_i − a_j). Remis ma znak 0.
> 2. δ_k = średnia A_i. φ_i = A_i + B_i − 2δ_k. V_k = Σφ_i² / (n_k(n_k − 1)).
> 3. T = średnia δ_k po warstwach. SE = √(ΣV_k) / K. z = T / SE, p = 2Φ(−|z|). Gdy SE = 0: z = 0, p = 1.

**Po:**
> 1. S_ij = sign(b_j − a_i), remis = 0. U_i = Σ_j S_ij, W_i = Σ_j S_ji, C = Σ_ij S_ij. Wtedy A_i = U_i / n_k i B_i = W_i / n_k.
> 2. δ_k = C / n_k². Φ_i = n_k(U_i + W_i) − 2C jest liczbą całkowitą, a φ_i = Φ_i / n_k². V_k = Σφ_i² / (n_k(n_k − 1)).
> 3. T = średnia δ_k po warstwach. SE = √(ΣV_k) / K.
> 4. Jeśli choć jedno Φ_i ≠ 0: z = T / SE, p = 2Φ_N(−|z|), gdzie Φ_N to dystrybuanta normalna.
> 5. Jeśli wszystkie Φ_i = 0 i T = 0: z = 0, p = 1.
> 6. Jeśli wszystkie Φ_i = 0 i T ≠ 0 (przypadek zdegenerowany): z = sign(T)·∞, a p pochodzi z 1 999 zamian ramion w obrębie seeda dla statystyki T, p = (1 + #{|T\*| ≥ |T|}) / 2 000, strumień `default_rng([20261122, id kontrastu])`. Zdarzenie jest logowane.
> 7. Jeśli n_k < 2 w którejkolwiek warstwie: kontrast nie ma wyniku i wraca do decyzji autora. Nie usuwamy warstwy automatycznie.
> 8. Analiza wrażliwości, zadeklarowana przed danymi: dla H1–H3 liczymy także (B) z regułą SE = 0 z porównania-2 §2. Werdykt daje krok 4–6. Każda niezgodność decyzji (A) i (B) jest raportowana i niczego nie zmienia.

**Sprawdzenie [RACHUNEK S].** Pełne rozdzielenie: T = 1, p = 0,0005 (w A1 było p = 1). Identyczne ramiona: p = 1. SE = 0 bez pełnego rozdzielenia (n = 2, przesunięcie o 1): p = 0,0005. Jedna warstwa rozdzielona i 8 identycznych: p = 0,0005. Na 400 zbiorach niezdegenerowanych z zgadza się ze starym algorytmem z dokładnością ≤ 10⁻⁶. W siatce porównania-2 SE = 0 nie wystąpiło ani razu, **więc wszystkie dotychczasowe wartości T-δ pozostają ważne**.

#### Z1.3 · `fixes-4:760`
**Przed:**
> | **(a)** | **T-δ + wspólny bootstrap** | nowy wpis zastępuje test w G1-V1 i bootstrap w G1-V19; G1-V20 odsyła do niego | analiza: pomijalny, 0 runów | rozkład normalny jako przybliżenie; brak źródła w repozytorium |

**Po:**
> | **(a)** | **T-δ′ + wspólny bootstrap + (B) jako analiza wrażliwości** | nowy wpis zastępuje test w G1-V1 i bootstrap w G1-V19; G1-V20 odsyła do niego; odstępstwo O-A1 w prerejestracji | analiza: pomijalny, 0 runów | rozkład normalny jako przybliżenie; brak źródła w repozytorium; żadna reguła nie wybrała tej opcji |

#### Z1.4 · `fixes-4:761`
**Przed:**
> | (b) | Permutacja w obrębie seeda, średnie δ, 1 999 zamian + wspólny bootstrap (wynik reguły autora) | jw.; H0 = **wymienność ramion**, nie δ = 0 | pomijalny | odrzucenie może wynikać z różnicy rozrzutu |

**Po:**
> | (b) | Permutacja w obrębie seeda, średnie δ, 1 999 zamian + wspólny bootstrap (wynik **pierwotnej** reguły) | jw.; H0 = **wymienność ramion**, nie δ = 0 | pomijalny | odrzucenie może wynikać z różnicy rozrzutu |
> | (b′) | **Permutacja studentyzowana (B)** + wspólny bootstrap (wynik drugiej reguły **po** korekcie Bonferroniego kroku 1) | jw.; H0 bliższe δ = 0; korekta kroku 1 byłaby odstępstwem | pomijalny | w kontroli 2 z 9 komórek ponad progiem, maks. 0,0635 przy ρ = 0,95, σ = 2 |

#### Z1.5 · `fixes-4:772`
**Przed:**
> | 0,85 | **0,042** | 0,041 | 0,080 | ≈ 70 | 0,037 |

**Po:**
> | 0,85 | **0,042** | 0,041 | 0,080 | ≈ 70 | 0,037 |
> | 0,95 | **0,026** [RACHUNEK M] | nie liczono | nie liczono | ≈ 25 [przeskalowanie, poza zakresem n = 60] | 0,023 |

Pod tabelą dopisać:

> **Tabela dotyczy σ = 1 i naturalnych remisów.** MDE T-δ′ zależy także od rozrzutu i remisów [RACHUNEK M: K = 9, n = 60, 2 000 zbiorów na punkt, δ ∈ {0,01; …; 0,20}, interpolacja liniowa, stałe δ, seed 20261122]:
>
> | ρ | σ = 1, remisy naturalne | σ = 1,3 | σ = 2 | σ = 1, remisy 30 % | σ = 1, remisy 70 % | Seedy na ramię dla δ = 0,04 przy σ = 2 [przeskalowanie] |
> |---|---|---|---|---|---|---|
> | 0 | 0,100 | 0,098 | 0,101 | 0,082 | 0,056 | ≈ 380 |
> | 0,5 | 0,074 | 0,075 | 0,081 | 0,064 | 0,042 | ≈ 250 |
> | 0,7 | 0,057 | 0,059 | 0,072 | 0,052 | 0,033 | ≈ 190 |
> | 0,85 | 0,042 | 0,048 | 0,062 | 0,037 | 0,026 | ≈ 140 |
> | 0,95 | 0,026 | 0,032 | 0,055 | 0,024 | 0,017 | ≈ 110 |
>
> Pierwsza kolumna odtwarza wartości z tabeli wyżej z różnicą ≤ 0,002. Remisy obniżają MDE, bo przy stałym δ efekt skupia się w parach bez remisu. Nie oznacza to, że remisy są korzystne dla badania.

#### Z1.6 · `fixes-4:774`
**Przed:**
> **Moc pojedynczego testu** [RACHUNEK P].

**Po:**
> **Moc pojedynczego testu** [RACHUNEK P, σ = 1]. Tabela niżej obowiązuje dla T-δ′, bo na danych niezdegenerowanych daje on to samo z. Zależność mocy przy δ = 0,04 od σ i remisów [RACHUNEK M, 2 000 zbiorów, błąd MC ≤ 0,011]:
>
> | ρ | σ = 1 | σ = 2 | σ = 1, remisy 30 % |
> |---|---|---|---|
> | 0 | 0,212 | 0,214 | 0,254 |
> | 0,5 | 0,332 | 0,281 | 0,442 |
> | 0,7 | 0,505 | 0,370 | 0,620 |
> | 0,85 | 0,778 | 0,460 | 0,866 |
> | 0,95 | 0,997 | 0,554 | 0,999 |

#### Z1.7 · `fixes-4:793`
**Przed:**
> Dodatkowe sprawdzenie T-δ [RACHUNEK V]: remisy 10 % i 30 % przy σ ∈ {1; 1,3; 2}: rozmiar ≤ 0,052.

**Po:**
> Dodatkowe sprawdzenie T-δ [RACHUNEK V]: remisy 10 % i 30 % przy σ ∈ {1; 1,3; 2}: rozmiar ≤ 0,052. **Szersza siatka z porównania-2** (167 komórek, R = 1 000): rozmiar 0,019–0,066, mediana 0,045, 3 komórki ponad progiem 0,0638. W kontroli R = 4 000 te komórki mają ≤ 0,054.

#### Z1.8 · `fixes-4:795`
**Przed:**
> W porównaniu przy 9 warstwach i 30 % remisów jedna komórka dała 0,066, czego nie rozstrzygam.

**Po:**
> W porównaniu przy 9 warstwach i 30 % remisów jedna komórka dała 0,066, czego nie rozstrzygam. **Porównanie-2:** przy 90 % remisów fałszywa równoważność wyniosła 0,070 (ρ = 0) i 0,082 (ρ = 0,5), powyżej progu 0,0694. **Dla ρ ≥ 0,85 z remisami i dla ρ = 0,7 z remisami ≥ 50 % wyniku nie ma**, a syntetyczne KG–V0 ma ρ ≈ 0,945. Tabela niżej nie obejmuje więc najważniejszego zakresu.

Pod tabelą TOST (po `fixes-4:802`) dopisać:

> **Raport przy każdym werdykcie TOST KG vs V0 (opcje R1 + R5 z porównania-2; werdykt się nie zmienia).**
> *Historia* = uporządkowana lista genotypów obciążających budżet, do b = 100, zapisana jako SHA-256 kanonicznego kodowania. Horyzont 350 raportujemy osobno.
> Dla każdej z 10 warstw i zbiorczo:
>
> | Pole | Definicja |
> |---|---|
> | n_k | liczba par po regule z `fixes-4:754` |
> | **h_k** | **odsetek seedów z identyczną historią KG i V0** |
> | s_k | odsetek seedów z identyczną miarą |
> | B_k = 1 − s_k² | górna granica \|δ̂_k\| wynikająca z identycznych par |
> | δ, 90 % CI, surowa różnica | w jednostkach ewaluacji |
>
> Zbiorczo: mediana i IQR h_k, średnia h̄, liczba warstw z h_k = 1 oraz B̄ = średnia B_k.
>
> **Zdania ustalone przed danymi:**
> - B̄ ≥ m: „equivalent” opisujemy zwykłym zdaniem, obok podając h̄ i s̄.
> - B̄ < m: werdykt zostaje, ale tekst mówi, że |δ| nie mogło osiągnąć m z konstrukcji, bo ramiona rzadko się różnią. Tekst nie mówi o neutralności transferu.
> - Warstwa z h_k = 1: KG i V0 są w niej tym samym przebiegiem, więc warstwa nie niesie informacji o równoważności efektu.
>
> **Syntetyk [RACHUNEK H, 36 krajobrazów × 30 seedów]:** pełny KG ma medianę h = 0,000 (maks. 0,133), s = 0,433, B = 0,812. W 0 z 36 krajobrazów B < 0,147. KG z połową krawędzi: h = 0,033 (maks. 0,633), a B < 0,147 w 2 z 36. Identyczna historia zawsze dawała identyczną miarę (0 naruszeń). **Opcje R2–R4 pozostają [otwarte].**

#### Z1.9 · `fixes-4:804`
**Przed:**
> **Zależne liczby.** MDE 0,099 i 0,088 (R2-D3, D9), moce z R2-D1, „≈ 360 seedów” (R2-D1) i P(equivalent) z R2-D10 zależą od A1 i nieznanego ρ. Wartości dla każdego ρ podają tabele wyżej.

**Po:**
> **Zależne liczby.** MDE 0,099 i 0,088 (R2-D3, D9), moce z R2-D1, „≈ 360 seedów” (R2-D1) i P(equivalent) z R2-D10 zależą od A1 oraz nieznanych ρ, σ i remisów. **FWER i tabele mocy R2-D1 zostają bez zmian**, bo T-δ′ daje to samo z na danych niezdegenerowanych, ale obowiązują dla σ = 1. Zależność od σ i remisów podaje Z1.5–Z1.6.

#### Z1.10 · `fixes-4:806`
**Przed:**
> - **W:** (i) implementacja T-δ zgodna z rachunkiem bezpośrednim δ; (ii) rozmiar na danych sztucznych przy σ = 1 i σ = 2; (iii) bootstrap losuje te same indeksy dla obu ramion; (iv) para niepełna usuwa seed z obu ramion i jest logowana.

**Po:**
> - **W:** (i) implementacja T-δ′ zgodna z rachunkiem bezpośrednim δ; (ii) rozmiar na danych sztucznych przy σ = 1 i σ = 2; (iii) bootstrap losuje te same indeksy dla obu ramion; (iv) para niepełna usuwa seed z obu ramion i jest logowana; (v) cztery przypadki SE = 0 z Z1.2 dają oczekiwane p, a zdegenerowany jest logowany; (vi) Φ_i liczone w liczbach całkowitych, znaki na 3m; (vii) n_k < 2 zatrzymuje kontrast bez wyniku; (viii) na danych niezdegenerowanych z = z algorytmu z fixes-4 (tolerancja 10⁻⁶); (ix) analiza (B) nie zmienia werdyktu i loguje niezgodność; (x) raport TOST zawiera h_k, s_k, B_k, a na danych sztucznych h_k ≤ s_k i |δ̂_k| ≤ B_k.

#### Z1.11 · `fixes-4:807`
**Przed:**
> - **Literatura:** van Elteren, Wilcoxon, Pratt, Cliff, Romano i procedura studentyzowana: **wymagają PDF-u**.

**Po:**
> - **Literatura:** van Elteren, Wilcoxon, Pratt, Cliff, Romano i procedura studentyzowana: **wymagają PDF-u**. Kandydaci z porównania-2 §5, „źródło wtórne”, NIESPRAWDZONE: Konietschke i Pauly (2012) dla (B), Munzel (1999) dla (A). Przed użyciem trzeba sprawdzić, czy ich estymator wariancji jest tym z kroku 2.

#### Z1.12 · `fixes-4:809`
**Przed:**
> - **Rekomendacja: (a).** T-δ testuje dokładnie δ = 0 i trzyma rozmiar ≤ 0,054 we wszystkich sprawdzonych scenariuszach, a kosztuje ≤ 0,027 mocy względem (b). Reguła autora wskazuje (b), ale nie obejmowała scenariusza z różnym rozrzutem. Jeśli autor trzyma się reguły, H0 trzeba zapisać jako wymienność ramion.

**Po:**
> - **Rekomendacja: (a) z T-δ′, jako jawne odstępstwo O-A1.** T-δ′ testuje δ = 0 i poprawia przypadek SE = 0. W pierwszym przebiegu 3 ze 167 komórek przekroczyły próg (maks. 0,066), czego należy oczekiwać przy szumie MC, a w kontroli R = 4 000 żadna (maks. 0,054). Względem (B) mediana mocy jest niższa o ≤ 0,010. **Pierwotna reguła wskazuje (b), druga nie wskazuje niczego, a druga z Bonferronim wskazałaby (b′).** Jeśli autor trzyma się pierwotnej reguły, H0 trzeba zapisać jako wymienność ramion. Jeśli woli (b′), MDE i moce trzeba przeliczyć dla (B), a korektę kroku 1 zapisać jako odstępstwo.

#### Z1.13 · `fixes-4:28`
**Przed:**
> - **A1.** Rekomenduję T-δ, a nie test permutacyjny (d). Reguła autora wybiera (d), ale przy różnym rozrzucie ramion (d) ma rozmiar do 0,125, a T-δ do 0,054. Strata mocy T-δ wobec (d) wynosi ≤ 0,027.

**Po:**
> - **A1.** Rekomenduję T-δ′ z analizą wrażliwości (B), jako jawne odstępstwo. Pierwotna reguła wybiera (d), ale przy różnym rozrzucie ramion (d) ma rozmiar do 0,125. Druga reguła nie wybiera niczego. T-δ ma w siatce rozmiar do 0,066, a w kontroli R = 4 000 do 0,054. Strata mocy T-δ wobec (d) wynosi ≤ 0,027.

#### Z1.14 · `fixes-4:355`
**Przed:**
> 80 % przy δ = 0,04 wymaga z T-δ od ≈ 70 (ρ = 0,85) do ≈ 370 seedów na ramię (ρ = 0), a ρ na benchmarkach jest nieznane.

**Po:**
> 80 % przy δ = 0,04 wymaga z T-δ′ od ≈ 70 (ρ = 0,85) do ≈ 370 seedów na ramię (ρ = 0) przy σ = 1, a przy σ = 2 od ≈ 140 do ≈ 380. ρ i σ na benchmarkach są nieznane.

#### Z1.15 · `fixes-4:1034`
**Przed:**
> | MDE H1, 80 %, dwustronnie | 0,099 | **T-δ: 0,099 / 0,072 / 0,056 / 0,042** przy ρ = 0 / 0,5 / 0,7 / 0,85. Van Elteren: 0,099 / 0,090 / 0,085 / 0,080 | A1 |

**Po:**
> | MDE H1, 80 %, dwustronnie | 0,099 | **T-δ′, σ = 1: 0,099 / 0,072 / 0,056 / 0,042 / 0,026** przy ρ = 0 / 0,5 / 0,7 / 0,85 / 0,95. **σ = 2: 0,101 / 0,081 / 0,072 / 0,062 / 0,055.** Van Elteren, σ = 1: 0,099 / 0,090 / 0,085 / 0,080 (ρ ≤ 0,85) | A1, aneks Z1.5 |

#### Z1.16 · `fixes-4:1074`
**Przed:**
> (≈ 70–370 seedów na ramię, zależnie od ρ; A1)

**Po:**
> (≈ 70–370 seedów na ramię przy σ = 1 i ρ ≤ 0,85, ≈ 140–380 przy σ = 2; A1)

#### Z1.17 · `fixes-4:1083-1084`
**Przed:**
> - **T-δ:** wzór jest moim wyprowadzeniem, a rozkład normalny przybliżeniem. Sprawdzony na siatce syntetycznej; źródła w repozytorium brak.
> - **Wariant permutacyjny T-δ:** nie liczyłem. T-δ używa rozkładu normalnego.

**Po:**
> - **T-δ′:** wzór jest moim wyprowadzeniem, a rozkład normalny przybliżeniem. Sprawdzony na siatce syntetycznej; źródła w repozytorium brak.
> - **Wariant permutacyjny T-δ (B):** policzony w porównaniu-2 na 501 z 525 komórek. Brakuje 24 komórek przy ρ = 0,95, rozmiaru na `mech.csv` i warstw mieszanych.

#### Z1.18 · `fixes-4:1142`
**Przed:**
> | **A1 ↔ reguła autora** | Reguła wybrała (d), a rekomenduję T-δ | Decyzja autora. Przy wyborze (d) zmienia się tylko H0 i etykieta testu; moce różnią się o ≤ 0,027 |

**Po:**
> | **A1 ↔ reguły autora** | Pierwotna reguła wybrała (d), druga nic, druga z Bonferronim (B), a rekomenduję T-δ′ | Decyzja autora, odstępstwo O-A1. Przy (d) zmienia się H0 i etykieta testu (moce ≤ 0,027). Przy (B) trzeba przeliczyć MDE |

**Trzy zarzuty recenzenta do aktualizacji A1.**
1. *„Wybraliście test po obejrzeniu, że reguła nie działa.”* Tak, i dlatego jest to jawne odstępstwo z obydwoma wynikami. Dane to wyłącznie syntetyk, a analiza (B) jest zadeklarowana przed runami.
2. *„Korekta Bonferroniego wskazuje (B), więc wybór T-δ′ jest arbitralny.”* Częściowo trafne. Za T-δ′ przemawia tylko kontrola R = 4 000, która nie była częścią reguły. Decyzja należy do autora.
3. *„TOST nie jest policzony tam, gdzie leży KG.”* Trafne. Dokończenie kosztuje ≈ 290 s TOST i czeka na polecenie.

## 2. A10 (nowa decyzja): pomiar ρ i udziału remisów przed G6a

**Kontekst.** MDE i moce H1–H3 zależą od ρ, σ i remisów, a TOST KG–V0 także od udziału identycznych par. Na benchmarkach tych wartości nie znamy. Pomiar ma pokazać, który wiersz tabel mocy jest realistyczny, **i niczego nie zmienia automatycznie**.

**Algorytm (opcja a).**
- **Moment:** po G4 (jest kod ramion), przed G6a.
- **Instancje:** tylko NB201 cifar100 i ImageNet16-120, które nigdy nie są celem (R2-D5).
- **Seedy:** 31–60, pula pilotażowa (`fixes-4:1026`), te same dla wszystkich ramion. Rozłączne z 1–30, 62–121, 122–181 i pulą celów.
- **Graf pilotażowy:** baza z **drugiego** źródła, policzona przy kalibracji G1-V15 (cifar100 ← ImageNet16-120 i odwrotnie). Ta baza nie wchodzi do baz końcowych.
- **q pilotażowe:** stałe q ∈ {10, 30}. Bez selekcji i bez wyboru na podstawie wyniku.
- **Ramiona (8):** V0, q = 0 oraz KG, NKG-zamknięty i graf losowy (ta sama liczba krawędzi) przy każdym q.
- **Cele miary:** cele NB201 z A8 (rekomendacja: seedy 182–211).
- **Kontrasty:** H1 = NKG–V0, H2 = NKG–losowy, H3 = NKG–(q = 0), KG–V0, dla każdej pary (źródło, q).

**Wyjście (wyłącznie te pola).** Dla każdej trójki (kontrast, źródło, q): Spearman ρ̂, udział par z identyczną miarą s, dla KG–V0 także h, liczba par, liczba awarii. Zbiorczo dla (kontrast, q): średnia ρ̂ z dwóch źródeł i 90 % przedział percentylowy (bootstrap seedów w źródle, 4 000 powtórzeń, `default_rng([20261122, 730, id])`). **Median, δ ani p-value ramion skrypt nie wypisuje.** Surowy log idzie do pliku objętego hashem G6a.

**Reguła wyniku, ustalona przed pomiarem.** L i U to granice 90 % przedziału. Strefa kontrastu to najgorsza strefa po q, w kolejności A < N < P < W.

| Strefa | Warunek | Znaczenie | Co wolno zrobić automatycznie |
|---|---|---|---|
| **W** | L ≥ 0,5 | parowanie prawdopodobnie daje zysk mocy; raport podaje MDE przy ρ = L | nic |
| **P** | L < 0,5 ≤ U | ρ nieustalone; raport podaje zakres MDE od ρ = U do ρ = L | nic |
| **N** | 0 ≤ U < 0,5 | nie cytujemy mocy z wierszy ρ ≥ 0,5; plan mocy = wiersz ρ = 0 | nic |
| **A** | U < 0 | anomalia: sprawdzić wspólny strumień seedów i log | nic; stop do decyzji autora |
| ρ̂ nieokreślone | miara stała w ramieniu | raport liczby takich komórek | nic |

Dla KG–V0 dodatkowo liczymy B̄ = średnia (1 − s²) z dwóch źródeł. Gdy **B̄ < m = 0,147**, autor dostaje przed G6a pytanie, którą opcję R1–R5 przyjąć. Gdy B̄ ≥ m, zostaje rekomendacja R1 + R5.

**Pomiar nie zmienia automatycznie testu, hipotez, n, marginesu, ramion ani seedów w żadnej strefie.** Każda zmiana wymaga osobnej decyzji autora przed G6a, z wpisem w P11 i obydwoma wariantami w raporcie.

**Precyzja przy 30 seedach na źródło** [RACHUNEK C: dwa źródła, jedna para q, 500 zbiorów, 1 000 powtórzeń bootstrapu, seed 20261122].

| Prawdziwe ρ | Mediana ρ̂ | Mediana szerokości 90 % CI | Pokrycie | P(W) | P(P) | P(N lub A) |
|---|---|---|---|---|---|---|
| 0 | −0,001 | 0,434 | 0,912 | 0,000 | 0,004 | 0,996 |
| 0,5 | 0,479 | 0,363 | 0,908 | 0,022 | 0,908 | 0,070 |
| 0,7 | 0,671 | 0,275 | 0,892 | 0,508 | 0,492 | 0,000 |
| 0,85 | 0,823 | 0,178 | 0,848 | 0,990 | 0,010 | 0,000 |
| 0,95 | 0,932 | 0,091 | **0,728** | 1,000 | 0,000 | 0,000 |

Pomiar odróżnia ρ ≈ 0 od ρ ≥ 0,85, ale przy ρ = 0,7 trafia do W lub P mniej więcej po równo. Przy ρ = 0,95 przedział ma zbyt małe pokrycie, więc **nie nadaje się do precyzyjnej oceny ρ w zakresie KG–V0**.

**Koszt, przed startem.** 2 źródła × 30 seedów × 8 ramion = **480 runów**.
- **Worker-h:** ≈ 0,08 przy 0,6 s/run (górna granica z `fixes-4:955`: ≤ 0,01 worker-h na 60 runów celów) do ≈ 0,66 przy 4,93 s/run (średnia ramienia ze wszystkich przestrzeni, 0,74 worker-h / 540 runów) [SZACUNEK]. Czas w kodzie v006: NIESPRAWDZONE.
- **Zegar:** ≈ 1–7 min przy 6 workerach.
- **Udział:** 0,5–4,9 % toru G, ≤ 0,1 % z 701,6 h.
- **Ryzyko awarii:** małe, odczyt z tablicy, bez mostu JAHS. Commit w trakcie przebiegu tworzy nowy run root.
- **Los wyników:** pomiar projektowy, **nie wchodzi do wyników artykułu**, ujawniony w prerejestracji i P11.
- **Można pominąć:** tak, wtedy ρ pozostaje nieznane do G7.

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a)** | **Pomiar jak wyżej** | nowy wpis; R2-D4 (wyjątek), R2-D5 (W), `plan:35` (lista pomiarów), P11 | 480 runów, ≈ 0,08–0,66 worker-h | pomiar może pokusić do zmiany n; NB201 nie reprezentuje wszystkich przestrzeni |
| (b) | Tylko H1 i KG–V0 (bez losowego) | jw. | 360 runów | brak ρ dla H2 |
| (c) | Bez pomiaru | brak | 0 | moce pozostają warunkowe względem nieznanego ρ |

- **W:** (i) manifest zawiera tylko dwa źródła NB201 i seedy 31–60; (ii) skrypt odmawia odczytu JAHS, FCNet, NHB i II-Plus; (iii) graf na źródle S nie używa wartości z S; (iv) plik wyjściowy ma wyłącznie pola z whitelisty; (v) test, hipotezy, n, m, ramiona i seedy w konfiguracji G6a są bajtowo identyczne przy pustym i niepustym wyniku pomiaru; (vi) strefy na danych sztucznych zgadzają się z tabelą reguły, także dla ρ̂ nieokreślonego; (vii) log surowy jest objęty hashem G6a.
- **Literatura:** brak bezpośredniego źródła.
- **Zależność:** A1, A8, R2-D4, R2-D5, G1-V15; nie zależy od a–d, ale przeprojektowanie NKG przy (b-1) unieważnia pomiar.
- **Rekomendacja: (a).** Za ułamek kosztu toru G mówi, które tabele mocy są realistyczne, a jedyny odczyt ramion to korelacje.

**Zarzuty.** (1) *„Oglądacie ramiona przed zamrożeniem.”* Tylko ρ, remisy i identyczność historii, na instancjach, które nie są celem, i bez δ. (2) *„ρ z NB201 nie przenosi się na JAHS.”* Tak, dlatego wynik jest opisem planu mocy i nie zmienia projektu. (3) *„30 seedów to za mało.”* Przy ρ = 0,7 i 0,95 tak, co pokazuje tabela precyzji; strefy są celowo szerokie.

#### Z2.1 · `fixes-4:402`
**Przed:**
> Żadnego ramienia G przed G6b

**Po:**
> Żadnego ramienia G na instancjach docelowych przed G6b. Wyjątki na źródłach NB201: selekcja q między G6a i G6b oraz, jeśli autor wybierze A10 (a), pomiar ρ przed G6a

#### Z2.2 · `fixes-4:407`
**Przed:**
> Do tego pilotaż czasu GPU, jeśli autor wybierze A5 (a).

**Po:**
> Do tego pilotaż czasu GPU, jeśli autor wybierze A5 (a), oraz po G4 pomiar ρ i remisów, jeśli autor wybierze A10 (a). Pomiar wymaga celów NB201, więc biegnie po nich.

#### Z2.3 · `fixes-4:1041`
**Przed:**
> | **Tor G bez awarii, bez II-Plus** | ≈ 13,8 | **≈ 13,6–14,7 worker-h** | zegar ≈ 2,3–2,5 h przy 6 workerach; 1,9–2,1 % z 701,6 h |

**Po:**
> | **Tor G bez awarii, bez II-Plus** | ≈ 13,8 | **≈ 13,6–14,7 worker-h; z A10 (a): ≈ 13,7–15,4** | zegar ≈ 2,3–2,5 h przy 6 workerach, z A10 ≈ 2,3–2,6 h; 1,9–2,1 % z 701,6 h, z A10 1,9–2,2 % |

## 3. A3: algorytm plateau przy wielu źródłach selekcji

**Problem.** NB201 ma dwa źródła selekcji z osobnymi bazami, więc |P⁺| i k mogą się w nich różnić. Definicja z `fixes-4:863` zakłada jedną parę (k_f1, k_f2).

**Algorytm `transfer_q`.**

*Wejście:* siatka Q = (5, 10, 20, 30, 50, 75); wybrane q° ∈ Q (q\* albo q_r\*); zbiór źródeł selekcji 𝒮; dla każdego S ∈ 𝒮 i celu c ∈ {f1, f2} liczba P_{S,c} = |P⁺| (tylko liczność, S4).

*Wyjście:* q_transfer ∈ Q albo „brak grafu”, oraz zbiór plateau zapisany w hashu G6b.

1. Dla q ∈ Q: k_{S,c}(q) = max(⌊(q·P_{S,c} + 99) / 100⌋, min(3, P_{S,c})). To jest ⌈q·P/100⌉ w liczbach całkowitych, z progiem z R2-D21.
2. Jeśli P_{S,c} = 0 dla **wszystkich** S i c: wynik „brak grafu”; ramię = kontrola q = 0, zapis w logu (R2-D2, `fixes-4:371`).
3. Plateau = {q ∈ Q : dla każdego S ∈ 𝒮 para (k_{S,f1}(q), k_{S,f2}(q)) = (k_{S,f1}(q°), k_{S,f2}(q°))}.
4. q_transfer = max(Plateau).

*Remisy:* max po zbiorze liczb jest jednoznaczny. Remis przy wyborze q° rozstrzyga wcześniej reguła „mniejsze q” (R2-D2).

*|P⁺| = 0 w jednym źródle:* dla tego źródła i celu k = 0 przy każdym q, więc ta współrzędna **nie zawęża** plateau. O plateau decydują pozostałe współrzędne. Selekcja q° nadal uśrednia po obu źródłach, a log zapisuje źródło z pustym P⁺. Pusty P⁺ dla obu celów w jednym źródle działa tak samo.

*Ta sama reguła dla q_r\*:* wejściem jest q° = q_r\*. Algorytm czyta tylko liczności, więc nie zna tożsamości ani siły par (S4).

**Przykład liczbowy** [RACHUNEK A3]. Źródło S1: P = (15, 12) dla (f1, f2). Źródło S2: P = (16, 0).

| q | S1: k_f1 | S1: k_f2 | S2: k_f1 | S2: k_f2 | Równe q\* = 5? | k na 28 parach |
|---|---|---|---|---|---|---|
| 5 | 3 | 3 | 3 | 0 | tak (q\*) | 3 |
| 10 | 3 | 3 | 3 | 0 | **tak** | **3** |
| 20 | 3 | 3 | **4** | 0 | nie | 6 |
| 30 | 5 | 4 | 5 | 0 | nie | 9 |
| 50 | 8 | 6 | 8 | 0 | nie | 14 |
| 75 | 12 | 9 | 12 | 0 | nie | 21 |

Dla q\* = 5: Plateau = {5, 10}, **q_transfer = 10, k = 3 na 28 parach**. Gdyby patrzeć tylko na S1, plateau = {5, 10, 20} i k = 6. Dla q\* = 30: Plateau = {30}, k = 9. Gdy S2 ma P = (0, 0): Plateau = {5, 10, 20}, q_transfer = 20. Gdy oba źródła są puste: „brak grafu”.

**Sprawdzenie wyczerpujące** [RACHUNEK A3, arytmetyka dokładna]. Wszystkie P ∈ {0, …, 15}⁴ i 6 wartości q°, razem 393 210 układów: **0 naruszeń** własności (q° ∈ Plateau, ciągłość w siatce, niezależność od kolejności źródeł). Reguła różni się od reguły „jedno źródło” w 19,8 % układów. Jest to udział w pełnej siatce, nie częstość na benchmarkach. W tych układach transfer ma na 28 parach o 3–15 krawędzi mniej (mediana 5).

#### Z3.1 · `fixes-4:863`
**Przed:**
> **Plateau** = wszystkie q z siatki selekcji dające tę samą parę (k_f1, k_f2) na NB201, bo jedno q\* działa osobno na ranking f1 i f2 (S8).

**Po:**
> **Plateau** = wszystkie q z siatki selekcji, dla których para (k_f1, k_f2) jest równa parze dla q° **w każdym źródle selekcji** (cifar100 i ImageNet16-120 mają osobne bazy). Algorytm `transfer_q`: aneks §3. Tabela niżej dotyczy przypadku równych |P⁺| w obu źródłach.

#### Z3.2 · `fixes-4:880`
**Przed:**
> **Na NHB i II-Plus przenosić największe q z plateau**

**Po:**
> **Na NHB i II-Plus przenosić największe q z plateau wyznaczonego wspólnie dla obu źródeł (`transfer_q`)**

#### Z3.3 · `fixes-4:884`
**Przed:**
> Ta sama reguła obowiązuje dla q_r\* grafu losowego, bo NHB bierze je z NB201 tak samo jak q\* (R2-D20).

**Po:**
> Ten sam algorytm `transfer_q` obowiązuje dla q_r\* grafu losowego, z wejściem q° = q_r\*, bo NHB bierze je z NB201 tak samo jak q\* (R2-D20).

#### Z3.4 · `fixes-4:886`
**Przed:**
> - **W:** q_transfer = max{q : (k_f1(q), k_f2(q)) = (k_f1(q\*), k_f2(q\*))}, osobno dla q\* i q_r\*; q_transfer ≥ q wybranego; deterministyczne; zapisane w hashu G6b.

**Po:**
> - **W:** (i) q_transfer = max{q ∈ Q : ∀S ∀c k_{S,c}(q) = k_{S,c}(q°)}, osobno dla q\* i q_r\*; (ii) q° ∈ Plateau i q_transfer ≥ q°; (iii) plateau jest spójnym odcinkiem siatki; (iv) wynik nie zależy od kolejności źródeł; (v) P = 0 w jednym źródle nie zawęża plateau, a P = 0 we wszystkich daje „brak grafu” i ramię q = 0; (vi) k liczone w liczbach całkowitych; (vii) funkcja czyta wyłącznie liczności |P⁺|; (viii) deterministyczne, plateau i q_transfer w hashu G6b.

**Zarzuty.** (1) *„Wspólne plateau jest węższe, więc k na NHB maleje.”* Tak, o 3–15 krawędzi w układach, gdzie reguły się różnią. Jest to konsekwencja żądania, by q były nierozróżnialne w obu źródłach. (2) *„Różnica jednej krawędzi w jednym źródle zmienia transfer.”* Tak; reguła jest ostra, ale deterministyczna i ustalona przed danymi. (3) *„Puste źródło powinno unieważniać fold.”* Nie unieważnia, bo drugie źródło nadal ma treść, a zdarzenie jest logowane.

## 4. A2 (b): log niezgodności świeżej wartości z pamięcią

**Zdarzenie.** W kroku v₁ ≠ v₂ cel niezweryfikowany c dostaje znak r_fresh ze świeżo policzonych wartości. Log sprawdza, co powiedziałaby pamięć tego celu.

**Algorytm logu (czysty odczyt, po obliczeniu r_fresh).**
1. `reads[arm, c] += 1`.
2. e = `find` na pamięci celu c dla (x, g, v), ta sama funkcja i kolejność wpisów co w `_pc_gen`. Brak wpisu: koniec.
3. `hits[arm, c] += 1`, r_mem = sign(e.f[x_g] − e.f[v]).
4. Jeśli r_mem ≠ r_fresh: `mismatch[arm, c] += 1`. **To jest zdarzenie „świeża wartość celu bez weryfikacji jest niezgodna z wpisem w pamięci”.**
5. Jeśli podstawienie r_mem zmieniłoby przyjęcie ruchu: `decision[arm, c] += 1`. To wartość kontrfaktyczna, nigdy nie używana do decyzji.

Klucz zapisu: (przestrzeń, seed, ramię, cel). Pola: `reads`, `hits`, `mismatch`, `decision`. Ramiona bez kroku v₁ ≠ v₂ zapisują `reads = 0`. Raport podaje udział `mismatch / hits` razem z `hits`, bo przy małym `hits` udział nic nie mówi.

**Wynik** [RACHUNEK L3: 48 krajobrazów, 10 seedów, u ∈ {0,1; 0,5}, b ∈ {25, 100, 350}, 2 880 par runów z logiem i bez, seed 20261122].
- **W:** historia, wpisy, VIG, liczba RLL, budżet, liczba świeżych odczytów i stan RNG były identyczne w **2 880 z 2 880** par.
- **b ≤ 100: 32 103 odczyty, 0 trafień.** Log jest tu pusty z powodu harmonogramu. Pierwsze dwa wywołania FIHC zawsze weryfikują (`elympus.py:149-160`), a opcja (b) nie tworzy wpisu dla celu niezweryfikowanego. **Zero zdarzeń przy b ≤ 100 nie jest więc dowodem zgodności.**
- **b = 350: 80 153 odczyty, 6 583 trafienia, 6 niezgodności (0,09 % trafień), w tym 1 zmieniłaby decyzję.** Wszystkie 6 dotyczą f1.

#### Z4.1 · `fixes-4:829`
**Przed:**
> - **(b):** świeży odczyt nie zwiększa liczby ewaluacji; drugi cel nie dostaje RLL ani wpisu; przy v₁ ≠ v₂ przyjęty ruch ma znaki równe prawdziwym wartościom obu celów. Na syntetyku wszystkie **32 197** świeżych odczytów dotyczyły genotypów już ocenionych [RACHUNEK L2].

**Po:**
> - **(b):** świeży odczyt nie zwiększa liczby ewaluacji; drugi cel nie dostaje RLL ani wpisu; przy v₁ ≠ v₂ przyjęty ruch ma znaki równe prawdziwym wartościom obu celów. Na syntetyku wszystkie **32 197** świeżych odczytów dotyczyły genotypów już ocenionych [RACHUNEK L2]. **Log niezgodności (aneks §4), per cel i ramię: `reads`, `hits`, `mismatch`, `decision`. W(log): włączenie logu nie zmienia historii, wpisów, VIG, RLL, budżetu ani stanu RNG (test: para runów z logiem i bez, równość bajtowa); log nie wywołuje ewaluacji; ramiona bez kroku v₁ ≠ v₂ mają `reads = 0`; `mismatch ≤ hits ≤ reads` i `decision ≤ mismatch`.**

## 5. A8: rozdzielenie na A8-I i A8-II

Dotychczasowa rekomendacja (b), pula 182–211, dotyczy tylko **celów na źródłach NB201**. Nazywamy ją **A8-I** i nie zmieniamy. Nie rozwiązuje ona N-5, bo baseline'y na II-Plus to nowe runy na seedach 62–91. To osobna decyzja **A8-II**.

### A8-II. Seedy baseline'ów N-5 na NHB-II-Plus

**Kontekst.** `plan:115` uruchamia N-5 na seedach 62–91, `plan:45` to powtarza, a `plan:127` (Q-3) dokłada II-Plus na tych samych seedach. G1-V11 (`rej:141`) mówi „Q-3 i N-5 bez zmian”. Adapter II-Plus to nowy kod, więc te runy powstaną w nowym run roocie (`plan:118-119`). Wyjątek w `CLAUDE.md:126-127` mówi jednak tylko o **rekordach v005**, a na II-Plus takich rekordów nie ma. `rej:95` zakazuje 62–121 dla seedów **deweloperskich**, więc N-5 go nie narusza [SPR].

Konfiguracje nie zawierają II-Plus (0 plików), a w katalogu wyników nie ma run rootu z tą nazwą, więc nie ma śladu wcześniejszych runów na tej przestrzeni [SPR, wyszukanie po nazwach, rekordów nie czytałem]. Zakres **242–271** nie występuje w konfiguracjach ani jako seed w planach v006 [SPR]. Pominąłem 212–241, bo etykieta 222 to już seed treningu NHB w notatkach G0.

| | **(a) jawny wyjątek dla 62–91** | (b) nowa pula 242–271 |
|---|---|---|
| **G1-V11** | bez zmian treści | **ponowne otwarcie**: nowy wpis zastępuje „N-5 bez zmian” dla II-Plus |
| **R2-D6** | (a) bez zmian, z odsyłaczem do A8-II | seedy celów II-Plus = 242–271 |
| **`plan:115`** | bez zmian | zmiana seedów dla II-Plus |
| **`plan:45`, `plan:127`** | bez zmian | zmiana N-5 i Q-3 dla II-Plus |
| **`CLAUDE.md`** | nowe zdanie: drugi jawny wyjątek | nowa pula w „Bieżąca wersja” |
| **Koszt** | 0 dodatkowych runów; N-5 jak w planie, 1–3 dni serwera [SZACUNEK z `plan:115`] | taki sam |
| **Ryzyko** | ta sama etykieta 62–91 oznacza rekordy v005 i nowe runy | różne etykiety baseline'ów między przestrzeniami; otwarcie zamkniętej decyzji bez nowych danych |

**Proponowane zdanie do `CLAUDE.md` przy (a), tylko po poleceniu autora:**

> Drugi jawny wyjątek: baseline'y N-5 i Q-3 na NHB-II-Plus to **nowe runy** na seedach 62–91, w nowym run roocie (adapter = nowy kod); nie są rekordami v005 i nie były wcześniej oglądane.

**Ryzyko wspólne obu opcji [WNIOSEK].** Na II-Plus cele miary G1-V2 powstają z kanonicznego P3 z N-5 (R2-D6), a ten sam run jest baseline'em. Tak samo jest na pozostałych przestrzeniach z rekordami v005. Nowa pula tego nie usuwa, chyba że cele i baseline pochodziłyby z rozłącznych seedów, czego żadna opcja nie proponuje.

- **W:** (i) manifest N-5 oznacza runy II-Plus jako nowe i podaje run root; (ii) przed N-5 nie istnieje run root II-Plus z tymi seedami; (iii) seedy N-5 na II-Plus są rozłączne z 1–60, 122–181 i pulą A8-I; (iv) przy (b) dodatkowo rozłączne z 62–121.
- **Literatura:** brak.
- **Zależność:** R2-D6, N-2, N-4. Nie zależy od a–d.
- **Rekomendacja: (a).** G1-V11 i plan już ustalają te seedy, więc brakuje tylko jawnego zapisu wyjątku. Opcja (b) otwierałaby zamkniętą decyzję i nie usuwa ryzyka wspólnego.

**Zarzuty.** (1) *„Dla celów NB201 chcecie nowej puli, a tu nie.”* Cele na źródłach NB201 nie są baseline'ami testowymi, a plan ich nie przewidywał. N-5 jest w planie i w G1-V11 z tymi seedami. (2) *„62–91 sugeruje rekordy v005.”* Dlatego manifest i zdanie w `CLAUDE.md` nazywają je nowymi runami. (3) *„Cel z tych samych runów co baseline.”* Trafne, ale to własność całego G1-V2, a nie tej decyzji.

#### Z5.1 · `fixes-4:959`
**Przed:**
> **Osobna uwaga: II-Plus.** N-5 (`plan:115`) uruchamia baseline'y na seedach 62–91 w nowym run roocie. Plan to dopuszcza, ale wyjątek w `CLAUDE.md` mówi tylko o rekordach v005. Przy każdej opcji potrzebne jest jedno zdanie: „baseline'y N-5 na II-Plus to nowe runy na seedach 62–91”.

**Po:**
> **II-Plus to osobna decyzja A8-II (aneks §5).** Opcje tej tabeli (A8-I) dotyczą tylko celów na źródłach NB201 i nie rozwiązują N-5. A8-II: jawny wyjątek dla 62–91 (rekomendacja) albo nowa pula 242–271.

#### Z5.2 · `fixes-4:450`
**Przed:**
> **II-Plus:** kanoniczne P3 z N-5 (seedy 62–91, nowe runy, A8)

**Po:**
> **II-Plus:** kanoniczne P3 z N-5 (seedy wg A8-II, rekomendacja: 62–91, nowe runy)

#### Z5.3 · `fixes-4:1026`
**Przed:**
> cele kanoniczne z rekordów v005 62–91; **cele NB201 182–211 (A8)**;

**Po:**
> cele kanoniczne z rekordów v005 62–91; **cele NB201 182–211 (A8-I)**; **baseline'y i cele II-Plus: nowe runy na 62–91 (A8-II, rekomendacja)**; pomiar ρ 31–60 (A10);

#### Z5.4 · `fixes-4:1134`
**Przed:**
> Zamknięcie G1 blokuje: R2-D1–D6, D21, A1, A4, A8 i A9.

**Po:**
> Zamknięcie G1 blokuje: R2-D1–D6, D21, A1, A4, A8-I, A8-II i A9. A10 blokuje kartę pilotaży.

## 6. A9: zastrzeżenie do opcji (b)

#### Z6.1 · `fixes-4:992`
**Przed:**
> | (b) | Jak (a) + **H4: q = 0 vs V0** w rodzinie Holma {H2, H3, H4} po bramce H1 | zmienia rodzinę z R2-D1 | 0 runów | zmienia rodzinę wskazaną przez autora; mimo H4 przyczyna zostaje nierozdzielona |

**Po:**
> | (b) | Jak (a) + **H4: q = 0 vs V0** w rodzinie Holma {H2, H3, H4} po bramce H1 | zmienia rodzinę z R2-D1 | 0 runów | zmienia rodzinę wskazaną przez autora; mimo H4 przyczyna zostaje nierozdzielona. **`CLAUDE.md:68` („Hipoteza ≠ test implementacji”): przewaga q = 0 nad V0 może wynikać z konstrukcji, bo brak weryfikacji oszczędza ewaluacje. H4 byłaby więc raczej kontrolą mechanizmu niż hipotezą** |

Pod tabelą opcji dopisać:

> **Zastrzeżenie do (b) [WNIOSEK].** Kontrola q = 0 z definicji nie płaci za weryfikację, a V0 płaci. Odrzucenie H4 na korzyść q = 0 potwierdzałoby więc głównie, że mechanizm oszczędza ewaluacje przy tym budżecie. Nie byłoby niezależnym dowodem, że model separowalny jest lepszą metodą. Wynik nie jest w pełni przesądzony, bo fałszywa niezależność może też pogorszyć ruchy. Zgodnie z `CLAUDE.md` §3 najpierw trzeba wskazać, gdzie mechanizm w ogóle działa, na podstawie logu oszczędzonych ewaluacji. Jeśli autor wybierze (b), tekst nazywa H4 „kontrolą mechanizmu w rodzinie Holma”, a nie hipotezą o przewadze metody.

#### Z6.2 · `fixes-4:1002`
**Przed:**
> Jeśli autor chce móc twierdzić, że brak grafu bije V0, musi wybrać (b) przed G6a.

**Po:**
> Jeśli autor chce móc twierdzić, że brak grafu bije V0, musi wybrać (b) przed G6a, a twierdzenie będzie dotyczyć działania mechanizmu oszczędzania ewaluacji, nie przewagi metody.

#### Z6.3 · `fixes-4:1004`
**Przed:**
> Możliwe, ale v006 nie projektuje jej jako metody, a jej przewagę nad V0 trzeba by testować (opcja b).

**Po:**
> Możliwe, ale v006 nie projektuje jej jako metody. Opcja (b) sprawdziłaby jej przewagę nad V0, lecz byłaby to raczej kontrola mechanizmu, bo przewaga może wynikać z braku kosztu weryfikacji.

## 7. Podsumowanie zmian

### 7.1 Liczby zmienione względem fixes-4

| Liczba | fixes-4 | Aneks | Status |
|---|---|---|---|
| Maks. rozmiar T-δ | ≤ 0,054 (`:28`, `:809`) | **0,066** w siatce 167 komórek; ≤ 0,054 w kontroli R = 4 000 | zmiana po porównaniu-2 |
| Wynik T-δ przy SE = 0, T ≠ 0 | p = 1 (`:749`) | **p z 1 999 zamian** (np. 0,0005) | poprawka błędu |
| MDE T-δ przy ρ = 0,95 | brak | **0,026** (σ = 1), 0,055 (σ = 2) | nowe |
| MDE T-δ przy σ = 2, ρ = 0 / 0,5 / 0,7 / 0,85 | brak | **0,101 / 0,081 / 0,072 / 0,062** | nowe |
| Seedy na ramię dla δ = 0,04 | ≈ 70–370 (`:355`, `:1074`) | ≈ 70–370 przy σ = 1; **≈ 140–380 przy σ = 2** | zawężenie warunku |
| Moc δ = 0,04 przy ρ = 0,85 | 0,770 (`:781`) | 0,778 przy σ = 1 (inny przebieg, różnica w błędzie MC); **0,460 przy σ = 2** | nowe dla σ = 2 |
| Fałszywa równoważność TOST | do 0,066 (`:795`) | **do 0,082** przy 90 % remisów | zmiana po porównaniu-2 |
| Koszt toru G | ≈ 13,6–14,7 worker-h | **≈ 13,7–15,4 przy A10 (a)**; bez A10 bez zmian | warunkowe |
| Runy pilotażowe | — | **+480 przy A10 (a)**, poza runami głównymi | warunkowe |
| q_transfer w przykładzie 2 źródeł | 20 (reguła jednego źródła) | **10**; k na 28 parach 6 → 3 | zmiana definicji |
| Seedy II-Plus | 62–91 | **62–91 (A8-II a)** albo 242–271 (A8-II b) | decyzja |

**Bez zmian:** 12 ramion, 6 720 runów głównych, ≤ 7 200 selekcji, 3 420 runów P4, tabele FWER i mocy R2-D1 przy σ = 1, GPU 136–313 GPU-h.

### 7.2 Sprzeczności między rekomendacjami

**Jedna realna sprzeczność z fixes-4, usunięta tylko przy przyjęciu Z2.1:**

| Sprawa | Na czym polega | Rozwiązanie |
|---|---|---|
| **A10 ↔ R2-D4** | `fixes-4:402` mówi „żadnego ramienia G przed G6b”, a A10 uruchamia ramiona na źródłach NB201 przed G6a | Z2.1 ogranicza zakaz do instancji docelowych; wymaga też dopisania A10 do listy wyjątków w `plan:35`. Bez tego A10 jest niedopuszczalne |

**Napięcia do świadomego przyjęcia:**

| Napięcie | Na czym polega | Stanowisko |
|---|---|---|
| **A1 ↔ obie reguły** | T-δ′ nie jest wynikiem żadnej reguły, a poprawiona druga reguła wskazałaby (B) | decyzja autora, odstępstwo O-A1, (B) raportowane obok |
| **A1 ↔ brakujący TOST** | rekomendacja bootstrapu wspólnego nie ma wyniku w zakresie ρ KG–V0 | dokończyć przed zamrożeniem A1 albo przyjąć ryzyko jawnie |
| **A8-I ↔ A8-II** | nowa pula dla celów NB201, a stara dla II-Plus | różna rola runów i zamknięta G1-V11 |
| **A10 ↔ „bez automatycznych zmian”** | pomiar może skłaniać do zmiany n | reguła wyniku i W(v); każda zmiana to decyzja autora z P11 |
| **A2 (b) ↔ b ≤ 100** | log jest w głównym horyzoncie pusty na syntetyku | raport pokazuje `hits`; zero zdarzeń nie jest dowodem zgodności |
| **A3 ↔ A9** | węższe plateau daje mniej krawędzi na NHB, a R2-D21 wymusza minimum 3 | H3 nadal mierzy koszt wymuszenia, teza z A9 bez zmian |
| **A9 (b) ↔ `CLAUDE.md` §3** | H4 w rodzinie Holma byłaby raczej kontrolą mechanizmu | rekomendacja (a) bez zmian |

### 7.3 Kolejność decyzji

Bez zmian względem `fixes-4:1125-1132`, z trzema dopiskami: **A8-II** razem z A8; **A10** po A1, A8 i R2-D4; rozstrzygnięcie **dokończenia TOST** przed przyjęciem A1.

## Załącznik: rachunki

Wszystko poza repozytorium, tylko dane syntetyczne, seed główny 20261122. Środowisko: Python 3.13.5, NumPy 2.3.4, SciPy 1.16.2, pandas 2.3.3, `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1`. Katalog roboczy musi zawierać `pt2.py`, `pt2_grid.csv`, `pt2_kg.csv` (porównanie-2 §7), `r4_lazy.py` (fixes-4), a `../r2` plik `mech_sim.py`. `r5_log.py` importuje kod v005 tylko do odczytu (`PYTHONPATH=implementation/lib/src`).

```
python r5_calc.py rule   # R: krok 1 reguły z progiem Bonferroniego, na pt2_grid.csv
python r5_calc.py se0    # S: przypadki SE = 0, zgodność z algorytmem A1
python r5_calc.py a3     # A3: plateau, sprawdzenie wyczerpujące, przykład
python r5_calc.py hist   # H: h, s, B dla KG vs V0, na pt2_kg.csv
python r5_calc.py rho    # C: precyzja pomiaru rho, 30 seedów na źródło
python r5_calc.py mde    # M: MDE i moc T-delta przy rho, sigma, remisach (≈ 1 min zegara, 10 procesów)
python r5_log.py         # L3: log A2 (b), W: identyczność runów z logiem i bez
```

Łączny czas nowych rachunków: ≈ 2 min zegara, do 10 procesów naraz. Górna granica ≈ 15 CPU-min (zegar × liczba procesów), bez dokładnego pomiaru CPU. Dokończenia porównania-2 (≈ 9 CPU-min) nie uruchomiłem.

SHA-256: `r5_calc.py` `45a13d53714960f47a5d13e20a52fd49a99ed3221f583f6341c00e8e354cb72c`; `r5_log.py` `467fb8de7bb3ab5f1fc400ba8335cc643a61c279ef81b7df245093ea4338f8b0`; `r5_mde.csv` `a1830919b65eb396c969f4da6385ed7165df4719e055cd88e426f3c2744a314a`; `r5_log.csv` `abaf6a487f6214986b3bfa0eb230266ce8580f1b5da707b0be63ede050dcd9bc`.

<details><summary>r5_calc.py</summary>

```python
"""Addendum to fixes-4. SYNTHETIC ONLY. Master seed 20261122. Usage: r5_calc.py rule|se0|mde|hist|rho|a3|all"""
import itertools
import json
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd
from scipy.stats import binom, norm, rankdata

import pt2

SEED, K, N = 20261122, 9, 60
ZC = norm.ppf(.975)
GRID = (5, 10, 20, 30, 50, 75)


def midranks(x):
    s = x.shape
    m = s[-1]
    g = np.arange(int(np.prod(s[:-1])))
    idx = np.repeat(g, m) * 102 + x.ravel()
    c = np.bincount(idx, minlength=g.size * 102).reshape(g.size, 102)
    before = np.cumsum(c, 1) - c
    return (before[idx // 102, idx % 102] + (c[idx // 102, idx % 102] + 1) / 2).reshape(s)


def zt(a, b):
    a, b = a.astype(np.int64), b.astype(np.int64)
    n = a.shape[2]
    r = midranks(np.concatenate([a, b], 2))
    ra, rb = r[:, :, :n], r[:, :, n:]
    A = 1 - 2 * (ra - midranks(a)) / n
    B = 2 * (rb - midranks(b)) / n - 1
    dk = A.mean(2)
    phi = A + B - 2 * dk[:, :, None]
    se = np.sqrt((phi ** 2).sum(2).sum(1) / (n * (n - 1))) / a.shape[1]
    return dk.mean(1), se, np.divide(dk.mean(1), se, out=np.zeros(len(se)), where=se > 0)


def t_delta_new(a, b, rng, B=1999):
    """a, b: K integer arrays, paired within a stratum. Returns T, SE, z, p, degenerate."""
    dk, vk, zero = [], [], True
    for x, y in zip(a, b):
        x, y = np.asarray(x, np.int64), np.asarray(y, np.int64)
        n = len(x)
        if n < 2:
            raise ValueError('n_k < 2')
        S = np.sign(y[None] - x[:, None])
        ia, ib, tot = S.sum(1), S.sum(0), int(S.sum())
        num = n * (ia + ib) - 2 * tot  # phi_i * n^2, exact integer
        zero = zero and not num.any()
        dk.append(tot / n ** 2)
        vk.append(float((num.astype(float) ** 2).sum()) / n ** 4 / (n * (n - 1)))
    T = float(np.mean(dk))
    SE = float(np.sqrt(sum(vk)) / len(dk))
    if not zero:
        z = T / SE
        return T, SE, z, float(2 * norm.sf(abs(z))), False
    if T == 0:
        return T, 0., 0., 1., True
    c = 0
    for _ in range(B):
        ds = []
        for x, y in zip(a, b):
            e = rng.random(len(x)) < .5
            u, v = np.where(e, y, x), np.where(e, x, y)
            ds.append(np.sign(v[None] - u[:, None]).mean())
        c += abs(np.mean(ds)) >= abs(T) - 1e-12
    return T, 0., float(np.sign(T)) * np.inf, (1 + c) / (B + 1), True


def rule():
    d = pd.read_csv('pt2_grid.csv')
    r = d[d.R.notna()]
    h = r[r.delta == 0]
    m = len(h)
    se = np.sqrt(.05 * .95 / 1000)
    p = r[(r.delta == .04) & (r.rho > 0)]
    out = {'size cells': m, 'power cells': len(p), 'n_se0': int(r.n_se0.sum()), 'size max A,B': [float(h.rej_A.max()), float(h.rej_B.max())]}
    for name, thr in (('2MC', .05 + 2 * se), ('Bonferroni binomial', (binom.isf(.05 / m, 1000, .05) + 1) / 1000)):
        out[name] = dict(thr=float(thr), A_over=int((h.rej_A > thr).sum()), B_over=int((h.rej_B > thr).sum()),
                         P_exact_any=float(1 - binom.cdf(int(np.floor(thr * 1000)), 1000, .05)) * m,
                         min_power_A=float(p.pow_A.min()), min_power_B=float(p.pow_B.min()))
    print(json.dumps(out, indent=1))


def se0():
    g = np.random.default_rng([SEED, 700])
    mk = lambda v: [np.array(v)] * 9
    cases = {'complete separation': (mk([1] * 60), mk([2] * 60)),
             'identical arms': (mk(list(range(1, 61))), mk(list(range(1, 61)))),
             'shift n=2 (SE=0, T!=0, no separation)': ([np.array([1, 2])] * 9, [np.array([2, 3])] * 9),
             'one separated stratum, 8 identical': ([np.ones(60, int)] + [np.arange(1, 61)] * 8, [2 * np.ones(60, int)] + [np.arange(1, 61)] * 8)}
    for k, (a, b) in cases.items():
        T, s, z, p, deg = t_delta_new(a, b, g)
        print(f'{k}: T={T:.4f} SE={s:.4f} z={z} p={p:.5f} degenerate={deg}')
    cfg = [(.7, 1.3, .3, .04), (.95, 2, .9, 0), (.5, 1, .5, .1), (0, 1, 0, 0)]
    bad, mx = 0, 0.
    for i in range(400):
        c = cfg[i % 4]
        tau, mu, _, _ = pt2.calib(*c)
        a, b = pt2.gen(g, 1, c[0], c[1], tau, mu)
        _, _, z0, _ = pt2.t_delta(a, b)
        _, _, z, _, deg = t_delta_new(list(a[0].astype(int)), list(b[0].astype(int)), g)
        _, _, z2 = zt(a, b)
        mx = max(mx, abs(z - z0[0]), abs(z2[0] - z0[0]))
        bad += deg
    print('400 datasets: degenerate', bad, '; max |z| difference between A1, new and fast implementation', mx)


def cell_mde(x):
    i, rho, sg, ti, d, R = x
    tau, mu, st, t0 = pt2.calib(rho, sg, ti, d)
    if tau is None:
        return dict(rho=rho, sg=sg, ties=ti, d=d, pw=np.nan, real=np.nan)
    g = np.random.default_rng([SEED, 710, i])
    h, tie = 0, 0.
    for _ in range(R // 200):
        a, b = pt2.gen(g, 200, rho, sg, tau, mu)
        _, _, z = zt(a, b)
        h += int((z >= ZC).sum())
        tie += float((a == b).mean())
    return dict(rho=rho, sg=sg, ties=ti, d=d, pw=h / (R // 200 * 200), real=tie / (R // 200))


def mde():
    L = list(itertools.product((0, .5, .7, .85, .95), (1, 1.3, 2), (0, .3, .7), (.01, .02, .03, .04, .06, .08, .10, .12, .15, .20)))
    with Pool(10) as P:
        d = pd.DataFrame(P.map(cell_mde, [(i, *x, 2000) for i, x in enumerate(L)], chunksize=5))
    d.to_csv('r5_mde_cells.csv', index=False)
    rows = []
    for (r, s, t), q in d.groupby(['rho', 'sg', 'ties']):
        q = q.sort_values('d')
        x, y = q.d.values, np.maximum.accumulate(q.pw.fillna(0).values)
        j = int(np.argmax(y >= .8))
        m = np.nan if y.max() < .8 else (x[0] if j == 0 else x[j - 1] + (.8 - y[j - 1]) * (x[j] - x[j - 1]) / max(y[j] - y[j - 1], 1e-9))
        rows.append(dict(rho=r, sigma=s, ties=t, real_ties=q.real.mean(), mde=m, below_grid=bool(j == 0 and y[0] >= .8), p04=float(q[q.d == .04].pw.iloc[0])))
    o = pd.DataFrame(rows)
    o.to_csv('r5_mde.csv', index=False)
    print(o.round(3).to_string(index=False))


def hist():
    k = pd.read_csv('pt2_kg.csv')
    out = []
    for a in ('KG', 'KG_half'):
        for l, g in k[k.arm.isin(['V0', a])].groupby('land'):
            P = g.pivot(index='seed', columns='arm', values='m')
            H = g.pivot(index='seed', columns='arm', values='hist')
            same = H[a] == H['V0']
            s, h = (P[a] == P['V0']).mean(), same.mean()
            out.append(dict(arm=a, land=l, s=s, h=h, viol=int((same & (P[a] != P['V0'])).sum()), bound=1 - s * s, bh=1 - h * h))
    o = pd.DataFrame(out)
    print(o.groupby('arm')[['s', 'h', 'bound', 'bh']].agg(['median', 'min', 'max']).round(3).to_string())
    print('h>s:', int((o.h > o.s + 1e-12).sum()), '; identical history with different measure:', int(o.viol.sum()), '; landscapes per arm:', len(o) // 2)
    print('landscapes with 1-s^2 < .147:', o[o.bound < .147].groupby('arm').size().to_dict())


def sp(u, w):
    ru, rw = rankdata(u, axis=-1), rankdata(w, axis=-1)
    ru, rw = ru - ru.mean(-1, keepdims=True), rw - rw.mean(-1, keepdims=True)
    with np.errstate(invalid='ignore', divide='ignore'):
        return (ru * rw).sum(-1) / np.sqrt((ru ** 2).sum(-1) * (rw ** 2).sum(-1))


def cell_rho(x):
    i, rho = x
    g = np.random.default_rng([SEED, 720, i])
    R, B, n = 500, 1000, 30
    v = []
    for _ in range(R):
        z = g.standard_normal((2, n))
        a = pt2.disc(np.sqrt(rho) * z + np.sqrt(1 - rho) * g.standard_normal(z.shape))
        b = pt2.disc(np.sqrt(rho) * z + np.sqrt(1 - rho) * g.standard_normal(z.shape))
        est = sp(a, b).mean()
        I = g.integers(0, n, (B, 2, n))
        ba = np.take_along_axis(np.repeat(a[None], B, 0), I, 2)
        bb = np.take_along_axis(np.repeat(b[None], B, 0), I, 2)
        lo, hi = np.nanquantile(np.nanmean(sp(ba, bb), 1), [.05, .95])
        v.append((est, lo, hi))
    v = np.array(v)
    L, U = v[:, 1], v[:, 2]
    return dict(rho=rho, est=np.median(v[:, 0]), width=np.median(U - L), cover=np.mean((L <= rho) & (rho <= U)),
                P_high=np.mean(L >= .5), P_mid=np.mean((L < .5) & (U >= .5)), P_low=np.mean(U < .5))


def rhop():
    with Pool(5) as P:
        print(pd.DataFrame(P.map(cell_rho, list(enumerate((0, .5, .7, .85, .95))))).round(3).to_string(index=False))


def kq(q, P):
    return 0 if q == 0 else max((q * P + 99) // 100, min(3, P))


def plateau(qs, sources):
    if all(p == 0 for s in sources for p in s):
        return None, ()
    key = lambda q: tuple(kq(q, p) for s in sources for p in s)
    Pl = tuple(q for q in GRID if key(q) == key(qs))
    return max(Pl), Pl


def a3():
    n = bad = diff = 0
    extra = []
    for a, b, c, d in itertools.product(range(16), repeat=4):
        if a + b + c + d == 0:
            assert plateau(5, ((a, b), (c, d)))[0] is None
            continue
        for qs in GRID:
            n += 1
            t, Pl = plateau(qs, ((a, b), (c, d)))
            t2, Pl2 = plateau(qs, ((c, d), (a, b)))
            i = [GRID.index(q) for q in Pl]
            bad += not (qs in Pl and t >= qs and t == t2 and Pl == Pl2 and i == list(range(i[0], i[-1] + 1)))
            single = max(q for q in GRID if (kq(q, a), kq(q, b)) == (kq(qs, a), kq(qs, b)))
            if t != single:
                diff += 1
                extra.append(kq(single, 28) - kq(t, 28))
    print('configurations', n, '; property violations', bad, '; differs from first-source-only rule', diff, f'({diff / n:.3f})',
          '; edges on 28 pairs removed by the rule, median/max', int(np.median(extra)), max(extra), '; min', min(extra))
    S = ((15, 12), (16, 0))
    print('example k per q (S1 f1, S1 f2, S2 f1, S2 f2):', {q: [kq(q, p) for s in S for p in s] for q in GRID})
    print('q*=5 ->', plateau(5, S), 'k on 28:', kq(plateau(5, S)[0], 28), '; first source only: q=20, k on 28:', kq(20, 28))
    print('q*=30 ->', plateau(30, S), 'k on 28:', kq(plateau(30, S)[0], 28))
    print('one source empty', plateau(5, ((15, 12), (0, 0))), '; all empty', plateau(5, ((0, 0), (0, 0))))


if __name__ == '__main__':
    m = sys.argv[1]
    for name, f in (('rule', rule), ('se0', se0), ('a3', a3), ('hist', hist), ('rho', rhop), ('mde', mde)):
        if m in (name, 'all'):
            print('=====', name, flush=True)
            f()
```

</details>

<details><summary>r5_log.py</summary>

```python
"""A2 (b): read-only log 'fresh value of the unverified objective disagrees with the memory entry'. SYNTHETIC ONLY, v005 ELyMPuS read-only.
W: the log changes neither history, entries, RLL, budget nor RNG state. Seed 20261122. Usage: r5_log.py"""
import hashlib
import random
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

import r4_lazy as R
from r4_lazy import DOM, EL, Genotype, _sign, comp, ok

ORIG = R.fihc


def fihc_log(x, els, rng, lazy, st, opt, U, sched, truth):
    """Copy of r4_lazy.fihc for option b; only the block marked LOG is new."""
    n = len(DOM)
    call = sched.start_call(all(not any(e.vig.values()) for e in els))
    for e in els:
        e.found = 0
    order = list(range(n))
    rng.shuffle(order)
    cur, traj, vis, quiet, pos = x, [], [x], 0, 0
    while quiet < n:
        i = order[pos % n]
        pos += 1
        changed = False
        for v in [v for v in range(DOM[i]) if v != cur.values[i]]:
            cand = cur.with_values(indices=[i], new_values=[v])
            if not ok(tuple(cand.values)):
                continue
            v1, v2 = call and i in U[0], call and i in U[1]
            xv = tuple(cur.values)
            if lazy and not v2 and not v1:
                e2 = els[1].find2(xv, i, v)
                if e2 is not None and _sign(e2.f[xv[i]] - e2.f[v]) < 0:
                    st['skip'] += 1
                    st['event'] += els[0].find2(xv, i, v) is None
                    continue
            if v1 != v2:
                k = 0 if v1 else 1
                rk = yield from comp(els[k]._pc_gen(cur, i, v, True), k)
                st['fresh'] += 1
                fx = yield cur
                fc = yield cand
                ro = _sign(fx[1 - k] - fc[1 - k])
                res = [rk, ro] if k == 0 else [ro, rk]
                if st.get('log') is not None:  # LOG: pure read of the unverified objective's memory
                    c = 1 - k
                    em = els[c].find2(xv, i, v)
                    L = st['log'][c]
                    L['reads'] += 1
                    if em is not None:
                        L['hits'] += 1
                        rm = _sign(em.f[xv[i]] - em.f[v])
                        if rm != ro:
                            L['mismatch'] += 1
                            alt = [rk, rm] if k == 0 else [rm, rk]
                            acc = all(r >= 0 for r in res) and any(r > 0 for r in res)
                            acc2 = all(r >= 0 for r in alt) and any(r > 0 for r in alt)
                            L['decision'] += acc != acc2
            else:
                res = []
                for k, e in enumerate(els):
                    res.append((yield from comp(e._pc_gen(cur, i, v, v1 if k == 0 else v2), k)))
            if all(r >= 0 for r in res) and any(r > 0 for r in res):
                tx, tc = truth(tuple(cur.values)), truth(tuple(cand.values))
                st['acc'] += 1
                st['false'] += not (tc[0] <= tx[0] and tc[1] <= tx[1] and (tc[0] < tx[0] or tc[1] < tx[1]))
                traj.append((cur, i, v))
                cur = cand
                changed = True
                if cur in vis:
                    yield from EL._check_circuits(traj, els, comp)
                    traj, vis = [], [cur]
                else:
                    vis.append(cur)
        quiet = 0 if changed else quiet + 1
    rep = cur in els[0].optima
    els[0].optima.add(cur)
    sched.end_call(sum(e.found for e in els) > 0, rep)
    return cur


class Cap(dict):
    pass


def run_capture(L, f2, E2, seed, u, b, log):
    """r4_lazy.run with a capture of final memory and RNG state."""
    cap = {}
    orig_o3 = R.O3
    made = []

    class O3C(orig_o3):
        def __init__(self, *a, **k):
            super().__init__(*a, **k)
            made.append(self)
            if log and len(made) == 1:
                pass

    R.O3 = O3C
    st_holder = {}
    base = fihc_log

    def wrapped(x, els, rng, lazy, st, opt, U, sched, truth):
        if log and st.get('log') is None:
            st['log'] = [dict(reads=0, hits=0, mismatch=0, decision=0), dict(reads=0, hits=0, mismatch=0, decision=0)]
        st_holder['st'] = st
        st_holder['rng'] = rng
        return (yield from (base if log else ORIG)(x, els, rng, lazy, st, opt, U, sched, truth))

    R.fihc = wrapped
    try:
        H, st, Y = R.run(L, f2, E2, seed, True, 'b', u, b)
    finally:
        R.O3, R.fihc = orig_o3, ORIG
    h = hashlib.sha256()
    for e in made:
        for var in sorted(e.entries):
            for c in e.entries[var]:
                h.update(repr((var, tuple(c.solution), tuple(c.f))).encode())
        h.update(repr(sorted((k, sorted(v)) for k, v in e.vig.items())).encode())
    return dict(H=tuple(H), mem=h.hexdigest(), rll=st['rll'], n=len(H), fresh=st['fresh'], log=st.get('log'), rng=hash(st_holder['rng'].getstate()) if 'rng' in st_holder else None)


def land_job(a):
    li, scen = a
    L = R.Land(20261122 + li, [.1, .3, .6][li % 3], [0, .3][(li // 3) % 2])
    if scen == 'additive':
        r = np.random.default_rng(li)
        c = [r.uniform(size=k) for k in DOM]
        f2 = lambda v: float(sum(c[i][o] for i, o in enumerate(v)))
        E2 = []
    else:
        L2 = R.Land(20261122 + 1000 + li, [.1, .3, .6][li % 3], 0)
        f2 = lambda v: L2(Genotype(values=v))[0]
        E2 = L2.E
    rows = []
    for u in (.1, .5):
        for b in (25, 100, 350):
            for s in range(10):
                x = run_capture(L, f2, E2, 5000 + s, u, b, False)
                y = run_capture(L, f2, E2, 5000 + s, u, b, True)
                same = all(x[k] == y[k] for k in ('H', 'mem', 'rll', 'n', 'fresh', 'rng'))
                lg = y['log'] or [dict(reads=0, hits=0, mismatch=0, decision=0)] * 2
                for obj in (0, 1):
                    rows.append(dict(scen=scen, u=u, b=b, obj=f'f{obj + 1}', same=same, **lg[obj]))
    return rows


if __name__ == '__main__':
    jobs = [(li, sc) for sc in ('additive', 'epistatic') for li in range(24)]
    with Pool(10) as P:
        d = pd.DataFrame([r for x in P.map(land_job, jobs) for r in x])
    d.to_csv('r5_log.csv', index=False)
    print('runs', len(d) // 2, '; identical history, memory, RLL, budget, fresh reads, RNG:', int(d.same.sum()) // 2)
    g = d.groupby(['scen', 'b', 'obj'])[['reads', 'hits', 'mismatch', 'decision']].sum()
    g['mismatch/hits'] = (g.mismatch / g.hits.clip(lower=1)).round(4)
    print(g.to_string())
    print('total', d[['reads', 'hits', 'mismatch', 'decision']].sum().to_dict())
```

</details>
