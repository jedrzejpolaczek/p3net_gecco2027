# v006 G1: drugi aneks do `v006-g1-validation-fixes-4.md`

Data: 2026-11-23. Aneks niczego nie wdraża i nie zmienia żadnego istniejącego pliku.

**Status.** Pozycje oznaczone **[wybór autora, niezapisany w rejestrze]** autor wybrał, ale nie ma ich jeszcze w `v006-g1-decisions.md`. Wszystko inne pozostaje **[otwarte]**.

Wejście: `v006-g1-validation-fixes-4.md` (**fixes-4**, MD5 `59034e1be2056bfc088155ef3b43729f`), `v006-g1-validation-fixes-4-addendum.md` (**addendum**, MD5 `b85a1264621aa119a74d67c37898edf5`), `v006-g1-paired-test-comparison-3.md` (**porównanie-3**, MD5 `6f6050ad1ca41b0ee17e56d8846e7b54`). Każda zmiana wskazuje linię `addendum:N` albo `fixes-4:N`. Skróty `rej:N` i `plan:N` jak w fixes-4. Oznaczenia: [SPR] · NIESPRAWDZONE · [WNIOSEK] · [SZACUNEK] · [RACHUNEK] · „źródło wtórne”.

Pojęcia używane niżej:
- **(A)** = T-δ′, test z rozkładem normalnym. **(B)** = studentyzowany test permutacyjny z tą samą statystyką z = T / SE.
- **s_k** = udział par z identyczną miarą w warstwie k. **B_k = 1 − s_k²**, a **B̄** = średnia B_k po warstwach.
- **T** = średnie δ Cliffa ze wszystkich n² porównań. **T′** = ta sama wielkość bez porównań wewnątrz par.
- **θ** = populacyjny Spearman miary dyskretnej między dwoma ramionami na tym samym seedzie (§6).

**NIESPRAWDZONE:**
- Wartości ρ, θ, s i σ na benchmarkach. Wszystkie nowe rachunki są syntetyczne.
- FWER i tabele mocy transferu z R2-D1 **dla (B)**. Zostają przybliżeniem z (A), a koszt przeliczenia podaje §1.4.
- T′ w teście (B) i w bootstrapie.
- Błąd TOST między s = 0,85 a 0,90 oraz między 0,90 a 0,924.
- Treść źródeł statystycznych. Konietschke i Pauly (2012) oraz Munzel (1999) nadal **wymagają PDF-u**.

## 0. Podsumowanie

| Punkt | Stan | Co zmienia ten aneks |
|---|---|---|
| A1 | [wybór autora, niezapisany w rejestrze] | O1 z progiem 0,060, test główny (B), (A) jako analiza wrażliwości. MDE i moce przeliczone dla (B) |
| TOST | [wybór autora, niezapisany w rejestrze] | Bootstrap wspólny, przedział T-δ jako wrażliwość, R1 + R2 + R5, trzy etykiety według B̄ |
| T′ | [wybór autora, niezapisany w rejestrze] | Raportowane opisowo przy każdym kontraście, bez wpływu na werdykt |
| Tekst | [wybór autora, niezapisany w rejestrze] | Zdanie dla „equivalent”, gdy CI wyklucza 0 |
| Z2.1 | [wybór autora, niezapisany w rejestrze] | Zakaz bez zawężenia, z zamkniętą listą dwóch wyjątków |
| A10 | [otwarte], z trzema poleceniami autora | Nowy estymand θ, ujawnienie poza P11, raport bez wartości per q |
| **A11 (nowe)** | **[otwarte], blokuje** | **Lista z Z2.1 nie obejmuje selekcji q na JAHS i FCNet ani pilotażu Y** (§5) |

**Dwa wyniki wymagają uwagi.**
1. Zamknięta lista z punktu 5, zapisana dosłownie, zabrania selekcji q* w 7 z 8 foldów z rotacją (§5).
2. Reguła etykiet trzyma błąd zwykłego „equivalent” (maks. 0,050), ale **B̄ może ukryć warstwy z s bliskim 1**: układ z 7 z 10 warstw przy s = 0,97 dostaje zwykłe „equivalent” (§2.3).

## 1. A1: test główny (B)

**[wybór autora, niezapisany w rejestrze]** Odstępstwo O1 z progiem 0,060, test główny (B) z regułą SE = 0, (A) = T-δ′ jako zadeklarowana analiza wrażliwości. Wariant z Bonferronim zostaje wyłącznie rachunkiem poza regułą.

### 1.1 Wszystkie wyniki reguł

| Reguła | Krok 1 | Wynik |
|---|---|---|
| **Pierwotna**, 4 procedury, próg 0,0544 | żadna nie odpada | **(d)**, min. moc 0,344 |
| **Druga bez zmiany**, próg 0,0638 na 175 komórkach | (A) odpada w 3, (B) w 10 | **nic (krok 4)** |
| **Druga po O1, próg 0,060 [wybór autora]** | kontrola 10 komórek, R = 10 000: (A) maks. 0,0527, (B) maks. 0,0577; obie przechodzą | **(B)**: min. moc (A) 0,242, (B) 0,240, różnica 0,002 ≤ 0,02 (krok 3) |
| **Druga po O1, próg 0,0544** (0,05 + 2 błędy MC przy R = 10 000) | (B) odpada w jednej komórce (0,0577), (A) przechodzi | **(A)** |
| Bonferroni, **tylko rachunek poza regułą** | próg 0,076 na 167 komórkach z porównania-2: obie przechodzą | (B), bez statusu wyniku reguły |

**Jawne zastrzeżenie do O1.** Krok 1 zmieniono po obejrzeniu częściowych wyników, a próg 0,060 ustalono po zobaczeniu wartości 0,0635. To nasza konwencja bez źródła. (B) mieści się w progu z zapasem 0,0023, czyli około 1 błędu MC. Przy progu 0,0544 wynik byłby inny, dlatego prerejestracja podaje oba wyniki, a (A) biegnie obok jako analiza wrażliwości.

### 1.2 Przed/po

#### Y1.1 · `addendum:18`
**Przed:**
> | A1 | Żadna reguła nie wskazuje T-δ. Algorytm dostaje poprawkę SE = 0, a MDE zależy także od σ i remisów | **T-δ′ jako test główny + (B) jako zadeklarowana analiza wrażliwości**, zapisane jako odstępstwo |

**Po:**
> | A1 | Po odstępstwie O1 (próg 0,060) reguła wybiera (B). Przy progu 0,0544 wybrałaby (A) | **[wybór autora, niezapisany w rejestrze] (B) jako test główny + (A) = T-δ′ jako zadeklarowana analiza wrażliwości** |

#### Y1.2 · `addendum:25`
**Przed:**
> **Najważniejsza rzecz do decyzji.** Gdyby krok 1 reguły z porównania-2 poprawić na wielokrotne testowanie (Bonferroni), obie procedury przechodzą, a krok 3 wybiera **(B), nie T-δ** (§1.1). Moja rekomendacja T-δ′ nie jest więc wynikiem żadnej reguły.

**Po:**
> **Stan A1.** Autor wybrał O1 z progiem 0,060, więc test główny to **(B)**. Próg ustalono po obejrzeniu danych, a (B) mieści się w nim z zapasem około 1 błędu MC. Przy progu 0,0544 reguła wybrałaby (A). Wariant z Bonferronim jest tylko rachunkiem poza regułą.

#### Y1.3 · `addendum:31`
**Przed:**
> **Odstępstwo O-A1 [otwarte].** Pierwotna reguła wyboru (`v006-g1-paired-test-comparison.md` §3) wybrała **(d)**, test permutacyjny bez studentyzacji. Rekomendacja T-δ′ odchodzi od tego wyniku. Jeśli autor ją przyjmie, odstępstwo trafia do prerejestracji razem z obydwoma wynikami z tabeli.

**Po:**
> **Odstępstwo O1 [wybór autora, niezapisany w rejestrze].** Pierwotna reguła wyboru (`v006-g1-paired-test-comparison.md` §3) wybrała **(d)**. Druga reguła nie wybrała niczego. Krok 1 drugiej reguły zmieniono po obejrzeniu częściowych wyników: każdą komórkę powyżej 0,0638 liczymy ponownie (R = 10 000), a procedura przechodzi przy rozmiarze ≤ 0,060. Wynik to **(B)**. Odstępstwo trafia do prerejestracji ze wszystkimi wynikami z tabeli w drugim aneksie §1.1.

#### Y1.4 · `addendum:35-38`
**Przed:**
> | **Pierwotna** (4 procedury) | … | **Wrażliwość, poza regułą** [RACHUNEK R] |

**Po:**
> Tabela z drugiego aneksu §1.1, która podaje także próg 0,060 → (B) i próg 0,0544 → (A).

#### Y1.5 · `addendum:41-45`
**Przed:**
> 1. Pierwotna reguła nie obejmowała różnego rozrzutu ramion. … 3. Między (A) i (B) rozstrzyga diagnostyka: … **Dlaczego to nadal słabszy dowód niż reguła [WNIOSEK].**

**Po:**
> 1. Pierwotna reguła nie obejmowała różnego rozrzutu ramion. Przy δ = 0 i σ = 2 rozmiar (d) sięga 0,125–0,129, więc (d) nie testuje δ = 0.
> 2. Krok 1 drugiej reguły odrzuciłby procedurę o dokładnym rozmiarze 0,05 z prawdopodobieństwem 0,994 przy 175 komórkach (porównanie-3 §2).
> 3. Po O1 obie procedury przechodzą, a krok 3 rozstrzyga remis mocy na korzyść (B).
>
> **Dlaczego to słabszy dowód niż reguła ustalona z góry [WNIOSEK].** Próg 0,060 powstał po wynikach, a kontrola R = 10 000 objęła tylko 10 komórek z przekroczeniem. Pozostałe 165 komórek ma R = 1 000, więc rozmiar rzędu 0,055–0,060 mógł w nich pozostać niewykryty.

#### Y1.6 · `addendum:54-70`
**Przed:**
> **Algorytm T-δ′ (opcja a).** Wejście: … 8. Analiza wrażliwości, zadeklarowana przed danymi: dla H1–H3 liczymy także (B)

**Po:**
> **Algorytm testu głównego (B).** Wejście: K warstw, w każdej n_k ≥ 2 par (a_i, b_i), mniejsza miara = lepiej. Znaki liczymy na całkowitej sumie trzech budżetów (3m). Wyjście: T, SE, z, p, kierunek, flaga SE = 0.
> 1. S_ij = sign(b_j − a_i), remis = 0. U_i = Σ_j S_ij, W_i = Σ_j S_ji, C = Σ_ij S_ij.
> 2. δ_k = C / n_k². Φ_i = n_k(U_i + W_i) − 2C jest liczbą całkowitą, φ_i = Φ_i / n_k², V_k = Σφ_i² / (n_k(n_k − 1)).
> 3. T = średnia δ_k po warstwach, SE = √(ΣV_k) / K. SE = 0 oznacza, że wszystkie Φ_i = 0.
> 4. z = T / SE, gdy SE > 0. Gdy SE = 0: z = 0 przy T = 0, a z = sign(T)·∞ przy T ≠ 0.
> 5. Gdy SE = 0 i T = 0: p = 1, bez permutacji.
> 6. W przeciwnym razie, dla r = 1, …, 1 999: w każdej warstwie i dla każdego seeda zamień ramiona z prawdopodobieństwem ½, niezależnie, strumieniem `default_rng([20261122, id kontrastu])`. Policz T\* i SE\* od nowa. z\* = T\* / SE\* przy SE\* > 0; z\* = 0 przy SE\* = 0 i T\* = 0; z\* = sign(T\*)·∞ przy SE\* = 0 i T\* ≠ 0.
> 7. c = #{r : |z\*| ≥ |z|}, porównanie z tolerancją względną 10⁻⁹, a ±∞ liczy się jako |z\*| ≥ |z|. p = (1 + c) / 2 000.
> 8. Odrzucenie przy p ≤ α z rodziny Holma (R2-D1). Kierunek = znak T. W analizie liczymy pełne 1 999 zamian, bo Holm potrzebuje p. Wczesne przerwanie dopuszczalne jest tylko w symulacjach mocy.
> 9. Jeśli n_k < 2 w którejkolwiek warstwie, kontrast nie ma wyniku i wraca do decyzji autora.
>
> **Analiza wrażliwości (A) = T-δ′, zadeklarowana przed danymi.** Te same T i SE. Gdy SE > 0: p = 2Φ_N(−|z|). Gdy SE = 0 i T = 0: p = 1. Gdy SE = 0 i T ≠ 0: p z 1 999 zamian samej statystyki T. Każda niezgodność decyzji (A) i (B) jest raportowana i nie zmienia werdyktu.

#### Y1.7 · `addendum:72`
**Przed:**
> W siatce porównania-2 SE = 0 nie wystąpiło ani razu, **więc wszystkie dotychczasowe wartości T-δ pozostają ważne**.

**Po:**
> W pełnej siatce (525 komórek) SE = 0 nie wystąpiło ani razu. Reguła (B) dla SE = 0 daje p = 0,0005 przy pełnym rozdzieleniu 9 warstw, p = 1 przy warstwach zremisowanych oraz p = 1 przy czterech warstwach rozdzielonych w każdą stronę (porównanie-3 §3). W tym ostatnim przypadku T = 0, więc różnicę pokazuje dopiero raport δ per warstwa. Dotychczasowe wartości T-δ są ważne **dla analizy wrażliwości (A)**.

#### Y1.8 · `addendum:79`
**Przed:**
> | **(a)** | **T-δ′ + wspólny bootstrap + (B) jako analiza wrażliwości** |

**Po:**
> | (a) | T-δ′ jako test główny + wspólny bootstrap. **Nie wybrana:** wynik reguły tylko przy progu 0,0544 |

#### Y1.9 · `addendum:87`
**Przed:**
> | (b′) | **Permutacja studentyzowana (B)** + wspólny bootstrap (wynik drugiej reguły **po** korekcie Bonferroniego kroku 1) | jw.; H0 bliższe δ = 0; korekta kroku 1 byłaby odstępstwem | pomijalny | w kontroli 2 z 9 komórek ponad progiem, maks. 0,0635 przy ρ = 0,95, σ = 2 |

**Po:**
> | **(b′)** | **[wybór autora, niezapisany w rejestrze] Permutacja studentyzowana (B) + wspólny bootstrap + (A) jako analiza wrażliwości** (wynik drugiej reguły po O1, próg 0,060) | nowy wpis zastępuje test w G1-V1 i bootstrap w G1-V19; G1-V20 odsyła do niego; O1 w prerejestracji | pomijalny, 0 runów | próg ustalony po wynikach; w kontroli R = 10 000 maks. 0,0577 |

#### Y1.10 · `addendum:94-109`
**Przed:**
> | 0,85 | **0,042** | 0,041 | 0,080 | ≈ 70 | 0,037 | … **Tabela dotyczy σ = 1 i naturalnych remisów.** … Nie oznacza to, że remisy są korzystne dla badania.

**Po:**
> **MDE testu (B), 80 %, dwustronnie, K = 9, n = 60** [RACHUNEK B: na tych samych zbiorach liczone (A) i (B), 300 zbiorów na punkt; MDE(B) = MDE(A) − Δ / nachylenie krzywej mocy (A); seed 20261122]. To poprawka pierwszego rzędu, a nie pełna krzywa mocy (B). Największa różnica względem (A) to 0,0018.
>
> | ρ modelu | σ = 1, remisy naturalne | σ = 1,3 | σ = 2 | σ = 1, remisy 30 % | σ = 1, remisy 70 % | Seedy na ramię dla δ = 0,04: σ = 1 / σ = 2 [przeskalowanie 1/√n] | MDE jednostronnie, σ = 1 [przeskalowanie] |
> |---|---|---|---|---|---|---|---|
> | 0 | **0,099** | 0,098 | 0,102 | 0,082 | 0,056 | ≈ 370 / ≈ 390 | 0,088 |
> | 0,5 | **0,074** | 0,074 | 0,081 | 0,063 | 0,042 | ≈ 210 / ≈ 250 | 0,066 |
> | 0,7 | **0,056** | 0,059 | 0,072 | 0,051 | 0,033 | ≈ 120 / ≈ 190 | 0,049 |
> | 0,85 | **0,041** | 0,046 | 0,061 | 0,035 | 0,025 | ≈ 60 / ≈ 140 | 0,037 |
> | 0,95 | **0,025** | 0,030 | 0,054 | 0,023 | 0,016 | ≈ 25 / ≈ 110 | 0,022 |
>
> Wartość ≈ 25 seedów leży poza zakresem n = 60, więc jest tylko orientacją. Remisy obniżają MDE, bo przy stałym δ efekt skupia się w parach bez remisu. Tabela van Elterena i (d) z `fixes-4:767-772` zostaje jako porównanie historyczne.

#### Y1.11 · `addendum:116-124`
**Przed:**
> **Moc pojedynczego testu** [RACHUNEK P, σ = 1]. Tabela niżej obowiązuje dla T-δ′, … | 0,95 | 0,997 | 0,554 | 0,999 |

**Po:**
> **Moc testu (B) przy δ = 0,04** [RACHUNEK B: moc (A) z 2 000 zbiorów + różnica (B) − (A) na 300 wspólnych zbiorach; błąd MC różnicy ≤ 0,012].
>
> | ρ modelu | σ = 1 | σ = 2 | σ = 1, remisy 30 % |
> |---|---|---|---|
> | 0 | 0,206 | 0,210 | 0,264 |
> | 0,5 | 0,329 | 0,288 | 0,445 |
> | 0,7 | 0,522 | 0,376 | 0,647 |
> | 0,85 | 0,818 | 0,490 | 0,889 |
> | 0,95 | 0,997 | 0,594 | 0,999 |
>
> Tabela mocy dla δ = 0,02 i 0,10 w `fixes-4:776-781` dotyczy (A) i (d). Dla (B) jest przybliżeniem: w 45 komórkach przy δ = 0,04 różnica (B) − (A) wynosi od −0,010 do +0,040, średnio +0,010.

#### Y1.12 · `addendum:131`
**Przed:**
> **Szersza siatka z porównania-2** (167 komórek, R = 1 000): rozmiar 0,019–0,066, mediana 0,045, 3 komórki ponad progiem 0,0638. W kontroli R = 4 000 te komórki mają ≤ 0,054.

**Po:**
> **Pełna siatka z porównania-3** (175 komórek, R = 1 000): (B) 0,036–0,072, mediana 0,051, 10 komórek ponad 0,0638; (A) 0,019–0,066, mediana 0,045, 3 komórki. W kontroli R = 10 000 maks. (B) = 0,0577, a (A) = 0,0527. Warstwy mieszane: (B) 0,0450–0,0563. Zamiany na `mech.csv`: (B) 0,0423–0,0580, przy czym przy zamianach (B) jest testem randomizacyjnym, więc 0,0580 przypisujemy szumowi MC [WNIOSEK z porównania-3].

#### Y1.13 · `addendum:168`
**Przed:**
> **FWER i tabele mocy R2-D1 zostają bez zmian**, bo T-δ′ daje to samo z na danych niezdegenerowanych, ale obowiązują dla σ = 1. Zależność od σ i remisów podaje Z1.5–Z1.6.

**Po:**
> **FWER i tabele mocy transferu z R2-D1 (`fixes-4:240-326`) policzono dla (A), więc dla testu głównego (B) są przybliżeniem** i obowiązują dla σ = 1. Koszt przeliczenia: drugi aneks §1.4. MDE i moc pojedynczego testu dla (B) podają Y1.10–Y1.11.

#### Y1.14 · `addendum:175`
**Przed:**
> - **W:** (i) implementacja T-δ′ zgodna z rachunkiem bezpośrednim δ; … (x) raport TOST zawiera h_k, s_k, B_k, a na danych sztucznych h_k ≤ s_k i |δ̂_k| ≤ B_k.

**Po:**
> - **W:** (i) T, SE i z zgodne z rachunkiem bezpośrednim; (ii) rozmiar (B) na danych sztucznych przy σ = 1 i σ = 2; (iii) statystyka permutacyjna liczona macierzowo = liczona wprost po zamianie ramion (tolerancja 10⁻⁶); (iv) SE\* liczone od nowa w każdej permutacji; (v) zamiany niezależne między seedami i warstwami, determinizm przy tym samym id kontrastu; (vi) przypadki SE = 0 z porównania-3 §3 dają podane p; (vii) analiza główna wykonuje pełne 1 999 zamian; (viii) Φ_i w liczbach całkowitych, znaki na 3m; (ix) n_k < 2 zatrzymuje kontrast bez wyniku; (x) para niepełna usuwa seed z obu ramion i jest logowana; (xi) bootstrap losuje te same indeksy dla obu ramion; (xii) analiza (A) nie zmienia werdyktu i loguje niezgodność; (xiii) raport TOST spełnia W z drugiego aneksu §2.4.

#### Y1.15 · `addendum:189`
**Przed:**
> - **Rekomendacja: (a) z T-δ′, jako jawne odstępstwo O-A1.** … a korektę kroku 1 zapisać jako odstępstwo.

**Po:**
> - **[wybór autora, niezapisany w rejestrze]: (b′), czyli (B) z regułą SE = 0, po odstępstwie O1 z progiem 0,060; (A) = T-δ′ jako zadeklarowana analiza wrażliwości.** Bez O1 reguła nie wybiera niczego, a przy progu 0,0544 wybiera (A). Prerejestracja podaje wszystkie te wyniki.

#### Y1.16 · `addendum:196`
**Przed:**
> - **A1.** Rekomenduję T-δ′ z analizą wrażliwości (B), jako jawne odstępstwo. … Strata mocy T-δ wobec (d) wynosi ≤ 0,027.

**Po:**
> - **A1 [wybór autora, niezapisany w rejestrze].** Test główny (B), (A) = T-δ′ jako analiza wrażliwości, odstępstwo O1 z progiem 0,060. W kontroli R = 10 000 (B) ma rozmiar do 0,0577. Przy progu 0,0544 reguła wybrałaby (A).

#### Y1.17 · `addendum:203`
**Przed:**
> 80 % przy δ = 0,04 wymaga z T-δ′ od ≈ 70 (ρ = 0,85) do ≈ 370 seedów na ramię (ρ = 0) przy σ = 1, a przy σ = 2 od ≈ 140 do ≈ 380.

**Po:**
> 80 % przy δ = 0,04 wymaga z (B) od ≈ 60 (ρ = 0,85) do ≈ 370 seedów na ramię (ρ = 0) przy σ = 1, a przy σ = 2 od ≈ 140 do ≈ 390.

#### Y1.18 · `addendum:210`
**Przed:**
> | MDE H1, 80 %, dwustronnie | 0,099 | **T-δ′, σ = 1: 0,099 / 0,072 / 0,056 / 0,042 / 0,026** przy ρ = 0 / 0,5 / 0,7 / 0,85 / 0,95. **σ = 2: 0,101 / 0,081 / 0,072 / 0,062 / 0,055.**

**Po:**
> | MDE H1, 80 %, dwustronnie | 0,099 | **(B), σ = 1: 0,099 / 0,074 / 0,056 / 0,041 / 0,025** przy ρ = 0 / 0,5 / 0,7 / 0,85 / 0,95. **σ = 2: 0,102 / 0,081 / 0,072 / 0,061 / 0,054.**

#### Y1.19 · `addendum:217`
**Przed:**
> (≈ 70–370 seedów na ramię przy σ = 1 i ρ ≤ 0,85, ≈ 140–380 przy σ = 2; A1)

**Po:**
> (≈ 60–370 seedów na ramię przy σ = 1 i ρ ≤ 0,85, ≈ 140–390 przy σ = 2; test (B), A1)

#### Y1.20 · `addendum:225-226`
**Przed:**
> - **T-δ′:** wzór jest moim wyprowadzeniem, … Brakuje 24 komórek przy ρ = 0,95, rozmiaru na `mech.csv` i warstw mieszanych.

**Po:**
> - **(A) i (B):** wzór wariancji jest moim wyprowadzeniem, bez źródła w repozytorium. (A) używa przybliżenia normalnego.
> - **(B):** policzone w porównaniu-3 na pełnej siatce, warstwach mieszanych i `mech.csv`. FWER i moc transferu R2-D1 dla (B): niepoliczone.

#### Y1.21 · `addendum:233`
**Przed:**
> | **A1 ↔ reguły autora** | Pierwotna reguła wybrała (d), druga nic, druga z Bonferronim (B), a rekomenduję T-δ′ | Decyzja autora, odstępstwo O-A1. Przy (d) zmienia się H0 i etykieta testu (moce ≤ 0,027). Przy (B) trzeba przeliczyć MDE |

**Po:**
> | **A1 ↔ reguły autora** | Pierwotna reguła wybrała (d), druga nic, druga po O1 (0,060) wybrała (B), a przy 0,0544 wybrałaby (A) | Wybór autora: (B) po O1, niezapisany w rejestrze. (A) jako analiza wrażliwości |

### 1.3 Trzy zarzuty recenzenta

1. *„Próg 0,060 dobrano tak, by (B) przeszło.”* Ryzyko jest realne. Odpowiedź: O1 jest ujawnione, podajemy wynik przy 0,0544 i raportujemy (A) przy każdej hipotezie.
2. *„Kontrola objęła tylko komórki z przekroczeniem.”* Tak. Pozostałe komórki mają R = 1 000.
3. *„Moc (B) wyliczono poprawką, a nie wprost.”* Tak. Różnica (B) − (A) jest mierzona na wspólnych zbiorach, a błąd MC różnicy to ≤ 0,012. Pełna krzywa kosztowałaby więcej (§1.4).

### 1.4 Czego nie przeliczono dla (B) i ile to kosztuje

FWER i tabele mocy transferu R2-D1 (`fixes-4:240-326`) dotyczą (A) i **są dla (B) przybliżeniem**.

| Zakres | Liczba decyzji testu | Koszt [SZACUNEK z 5,6–14,7 CPU-ms na zbiór] |
|---|---|---|
| FWER: 20 układów × 20 000 zbiorów × 3 kontrasty | 1 200 000 | 1,9–4,9 CPU-h |
| Moc transferu: 128 komórek × 5 000 × 3 | 1 920 000 | 3,0–7,8 CPU-h |
| **Razem, ta sama precyzja** | **3 120 000** | **≈ 4,9–12,7 CPU-h** |
| Razem przy R / 10 | 312 000 | ≈ 0,5–1,3 CPU-h |

To przekracza limit 15 CPU-min, więc tego nie uruchomiłem. Wynik nie wchodzi do artykułu i nie wymaga serwera. Można to pominąć, jeśli autor przyjmie tabele (A) jako przybliżenie.

## 2. TOST KG vs V0

**[wybór autora, niezapisany w rejestrze]** Bootstrap wspólny, przedział T-δ jako analiza wrażliwości, raport R1 + R2 + R5, trzy etykiety według B̄.

### 2.1 Reguła

*Wejście:* 10 warstw, pary po regule dla niepełnych par, 90 % przedział percentylowy z bootstrapu wspólnego (4 000 powtórzeń), m = 0,147.

1. Werdykt bazowy jak w `analysis_v005/tests.py:65-66`: „equivalent”, gdy −m < lo i hi < m; inaczej „different”, gdy lo > 0 lub hi < 0; inaczej „inconclusive”.
2. Etykieta tylko przy werdykcie „equivalent”. c_k = liczba par z identyczną miarą, B̄ = (1/K) Σ (1 − (c_k / n_k)²), **liczone w ułamkach dokładnych**.

| B̄ | Werdykt raportowany |
|---|---|
| B̄ < 0,147 | **mechanically equivalent** |
| 0,147 ≤ B̄ ≤ 0,2775 | **equivalent, low information** |
| B̄ > 0,2775 | **equivalent** |

3. Przedział T-δ = T ± 1,645·SE daje werdykt wrażliwości tą samą regułą. Niezgodność jest raportowana i nie zmienia werdyktu.

**Pochodzenie progu, do ujawnienia.** 0,2775 = 1 − 0,85². Próg pochodzi z syntetyku: s = 0,85 to ostatni punkt siatki bez przekroczenia dopuszczalnego błędu fałszywej równoważności (porównanie-3 §4). Ustalono go po obejrzeniu tych wyników i nie ma źródła w literaturze. Rozdzielczość siatki nie wskazuje progu między 0,85 a 0,90.

**Ułamki dokładne są konieczne [RACHUNEK K].** W liczbach zmiennoprzecinkowych 1 − (51/60)² = 0,2775000000000001, więc 10 warstw z s = 51/60 trafiłoby do zwykłego „equivalent”. Dokładnie wypada „low information”. Przy n = 60 i równych warstwach „mechanically equivalent” zaczyna się od 56 identycznych par (s = 0,933).

### 2.2 Zdania w tekście

**[wybór autora, niezapisany w rejestrze]** Gdy werdykt należy do rodziny „equivalent”, a przedział **wyklucza 0**, zdanie ma brzmieć:

> The difference between KG and V0 lies within the equivalence margin (|δ| < 0.147) but is not zero: δ = {δ}, 90% CI [{lo}, {hi}], median raw difference {r} evaluations ({arm} needed fewer). This result does not show that KG has no effect.

Po polsku: różnica mieści się w marginesie, ale nie jest zerowa, z δ i surową różnicą w ewaluacjach. **Z takiego wyniku nie wolno wnioskować, że KG nie działa.** Etykieta z §2.1 stoi przed tym zdaniem. Gdy CI obejmuje 0, zostaje zdanie o równoważności w marginesie, także z δ i surową różnicą.

### 2.3 Sprawdzenie reguły na warstwach o różnych s

[RACHUNEK T: 10 warstw, n = 60, δ̄ = 0,147 (granica), ρ ∈ {0,5; 0,85}, 300 zbiorów na komórkę, bootstrap 4 000, seed 20261122.] Efekt rozdzielono dwojako: proporcjonalnie do B_k albo tylko w warstwach z s < 0,9. Policzono 24 komórki, 4 są niemożliwe, a 4 nie mają zastosowania. Próg szumu: 0,05 + 2 błędy MC = 0,0752. Tabela podaje maksimum po ρ i sposobie rozdziału.

| Układ s | B̄ | Fałszywa równoważność | w tym „mechanically” | w tym „low information” | w tym zwykłe „equivalent” |
|---|---|---|---|---|---|
| 10 × 0,85 | 0,278 | 0,073 | 0,000 | 0,073 | 0,000 |
| 10 × 0,90 | 0,190 | **0,100** | 0,033 | 0,067 | 0,000 |
| 5 × 0,70 + 5 × 0,95 | 0,304 | 0,070 | 0,000 | 0,057 | 0,033 |
| 7 × 0,50 + 3 × 0,99 | 0,531 | 0,047 | 0,000 | 0,000 | **0,047** |
| 2 × 0,50 + 8 × 0,95 | 0,228 | 0,057 | 0,000 | 0,057 | 0,000 |
| 1 × 0,30 + 9 × 0,95 | 0,179 | **0,087** | 0,023 | 0,063 | 0,000 |
| 3 × 0,30 + 7 × 0,97 | 0,314 | 0,050 | 0,000 | 0,003 | **0,050** |
| 4 × 0,60 + 6 × 0,98 | 0,280 | 0,067 | 0,000 | 0,067 | 0,000 |

Kolumny są maksimami osobno, więc nie muszą sumować się w wierszu.

**Wynik [WNIOSEK, syntetyk].**
- **Etykiety łapią zawyżony błąd.** Wszystkie 3 komórki powyżej 0,0752 mają B̄ ≈ 0,18–0,19, a błąd rozkłada się tam tylko na „mechanically” i „low information”. Zwykłe „equivalent” niesie błąd najwyżej 0,050.
- **B̄ rzeczywiście ukrywa warstwy z s bliskim 1.** Układ 3 × 0,30 + 7 × 0,97 ma B̄ = 0,314, więc dostaje zwykłe „equivalent”, choć w **7 z 10 warstw** ramiona prawie się nie różnią. Podobnie 7 × 0,50 + 3 × 0,99. Takie układy z co najmniej 3 warstwami s ≥ 0,924 i niezerowym udziałem zwykłego „equivalent” stanowią 11 z 24 komórek. Błąd nie rośnie, ale **zdanie „equivalent” obejmuje wtedy przestrzenie, które nie niosą informacji**.

**Sprawa do decyzji [otwarte].**

| Opcja | Treść | Skutek | Ryzyko |
|---|---|---|---|
| **M1 (rekomendacja)** | Etykieta bez zmian. Przy każdym werdykcie N_B = #{k : B_k < 0,147}. Gdy N_B > 0, obowiązkowe zdanie: „w N_B z 10 przestrzeni ramiona prawie się nie różnią, więc werdykt opiera się głównie na pozostałych” | nie zmienia wybranej reguły | czytelnik sam waży zdanie |
| M2 | Gdy N_B ≥ 3, etykieta najwyżej „low information” | blokuje mylące zwykłe „equivalent” | stała 3 z syntetyku, kolejna decyzja po wynikach |
| M3 | Etykieta według mediany B_k zamiast średniej | odporniejsza na mieszanie | zmienia regułę wybraną przez autora |

### 2.4 Przed/po

#### Y2.1 · `addendum:142-161`
**Przed:**
> **Raport przy każdym werdykcie TOST KG vs V0 (opcje R1 + R5 z porównania-2; werdykt się nie zmienia).** … **Opcje R2–R4 pozostają [otwarte].**

**Po:**
> **Raport przy każdym werdykcie TOST KG vs V0 (R1 + R2 + R5) [wybór autora, niezapisany w rejestrze].** Reguła, etykiety, próg i zdania: drugi aneks §2.1–§2.2.
> *Historia* = uporządkowana lista genotypów obciążających budżet, do b = 100, jako SHA-256 kanonicznego kodowania. Horyzont 350 osobno.
> Dla każdej z 10 warstw i zbiorczo: n_k; h_k (odsetek seedów z identyczną historią); s_k; B_k; δ_k; T, T′, 90 % CI z bootstrapu; przedział T-δ; surowa różnica (mediana, IQR, liczba par). Zbiorczo: mediana i IQR h_k i s_k, B̄ oraz liczba warstw z h_k = 1. Przy M1 także N_B.
> Warstwa z h_k = 1 to w KG i V0 ten sam przebieg, więc nie niesie informacji o równoważności efektu.
> Syntetyk [RACHUNEK H]: pełny KG ma medianę h = 0,000, s = 0,433, B = 0,812. Opcje R3 i R4 nie są wybrane.

#### Y2.2 · `addendum:138`
**Przed:**
> **Porównanie-2:** przy 90 % remisów fałszywa równoważność wyniosła 0,070 (ρ = 0) i 0,082 (ρ = 0,5), powyżej progu 0,0694. **Dla ρ ≥ 0,85 z remisami i dla ρ = 0,7 z remisami ≥ 50 % wyniku nie ma**, a syntetyczne KG–V0 ma ρ ≈ 0,945. Tabela niżej nie obejmuje więc najważniejszego zakresu.

**Po:**
> **Porównanie-3 (dokończona siatka):** przy s = 0,90 fałszywa równoważność wynosi 0,070–0,086 z bootstrapu i 0,068–0,086 z przedziału T-δ, a przy s ≤ 0,85 żadna komórka nie przekracza 0,0694. Przy ρ = 0,95 i s = 0,3–0,5 bootstrap ma tylko 0,001–0,003, bo δ̂ jest zawyżone od zera (porównanie-3 §5). Szerokość przedziału T-δ to średnio 0,98 szerokości bootstrapu. Przy ρ = 0,95 i δ = 0,10 P(equivalent) wynosi 0,980–1,000, a CI wyklucza 0, więc rzeczywisty efekt 0,10 bywa raportowany jako równoważność (zdanie z drugiego aneksu §2.2).

**W dla raportu TOST:**
- (i) B̄ i etykieta liczone w ułamkach dokładnych: 10 warstw z c = 51/60 daje „low information”, a z c = 56/60 „mechanically equivalent”.
- (ii) Etykieta istnieje tylko przy werdykcie bazowym „equivalent”. „Different” i „inconclusive” nie zmieniają się.
- (iii) Przedział T-δ, T′ i etykieta nie zmieniają werdyktu bazowego.
- (iv) Przy „equivalent” i CI wykluczającym 0 szablon zawiera δ, surową różnicę oraz zdanie o braku wniosku, że KG nie działa.
- (v) Na danych sztucznych h_k ≤ s_k i |δ̂_k| ≤ B_k.

## 3. Estymator T i T′

**[wybór autora, niezapisany w rejestrze]** Werdykty powstają na T. **T′ = (n·T − D)/(n − 1)** jest raportowane obok, opisowo, przy każdym kontraście i nie zmienia żadnego werdyktu.

**Algorytm przy nierównych n_k.** Warstwy mogą mieć różne n po usunięciu par, więc wzór stosujemy per warstwa. D_k = średnia sign(b_i − a_i), δ′_k = (n_k·δ_k − D_k)/(n_k − 1), T′ = średnia δ′_k. Przy równych n to dokładnie wzór z porównania-3. Sprawdzenie [RACHUNEK K]: wzór = średnia po i ≠ j, 200 zbiorów o nierównych n, największa różnica 1,1·10⁻¹⁶.

**Skąd potrzeba.** Przy ρ = 0,95 T jest zawyżone o 0,005–0,006, czyli 0,5–0,6 SE, a T′ ma obciążenie ≤ 0,0005 (porównanie-3 §5). Wpływu T′ na (B) i bootstrap nie policzono, a skoro T′ nie wchodzi do werdyktu, nie jest to potrzebne do reguły.

- **W:** (i) T′ = średnia po i ≠ j; (ii) usunięcie T′ z raportu nie zmienia żadnego p, CI ani werdyktu; (iii) kolumna T′ występuje przy H1, H2, H3 i TOST KG vs V0; (iv) n_k < 2: bez T′, jak w §1.

## 4. Lista wyjątków od zakazu przed G6b

**[wybór autora, niezapisany w rejestrze]** Zakaz nie jest zawężany do instancji docelowych.

#### Y4.1 · `addendum:308`
**Przed:**
> Żadnego ramienia G na instancjach docelowych przed G6b. Wyjątki na źródłach NB201: selekcja q między G6a i G6b oraz, jeśli autor wybierze A10 (a), pomiar ρ przed G6a

**Po:**
> Żadnego ramienia G przed G6b. Zamknięta lista wyjątków: (1) selekcja q na źródłach NB201 między G6a i G6b; (2) pomiar A10, jeśli autor go wybierze.

#### Y4.2 · `addendum:529`
**Przed:**
> | **A10 ↔ R2-D4** | `fixes-4:402` mówi „żadnego ramienia G przed G6b”, a A10 uruchamia ramiona na źródłach NB201 przed G6a | Z2.1 ogranicza zakaz do instancji docelowych; wymaga też dopisania A10 do listy wyjątków w `plan:35`. Bez tego A10 jest niedopuszczalne |

**Po:**
> | **A10 ↔ R2-D4** | `fixes-4:402` mówi „żadnego ramienia G przed G6b”, a A10 uruchamia ramiona na źródłach NB201 przed G6a | Y4.1 zostawia zakaz i dopisuje A10 do zamkniętej listy; wymaga też dopisania A10 do `plan:35`. Bez tego A10 jest niedopuszczalne |

## 5. A11 (nowa decyzja): luki w zamkniętej liście

**Kontekst.** Y4.1 zapisuje listę dosłownie według polecenia. Porównanie z rejestrem i fixes-4 pokazuje dwa inne przebiegi ramion G przed G6b, których lista nie obejmuje.

1. **Selekcja q na JAHS i FCNet.** G1-V4 wybiera q\* per fold na źródłach foldu (`rej:134`). Rotacja obejmuje 3 foldy JAHS, 4 FCNet i 1 NB201 (`rej:177-181`). R2-D4 umieszcza selekcję między G6a i G6b (`fixes-4:410`). **Lista „na źródłach NB201” zabrania więc selekcji w 7 z 8 foldów** [SPR].
2. **Pilotaż Y.** R2-D10 uruchamia **V0** na NB201 cifar100 i ImageNet16-120, seedy 31–60, przed G6a (`fixes-4:407, 522`). V0 jest jednym z 12 ramion (`fixes-4:1024`).
3. **Pilotaż s**, jeśli autor go wybierze (`plan:35`, `fixes-4:434`). Jakie ramiona uruchamia: NIESPRAWDZONE, bo plan przy (b-1) jest otwarty.

| Opcja | Treść | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|---|
| **(a)** | **Lista: (1) selekcja q na źródłach każdego foldu wg G1-V4, między G6a i G6b; (2) A10, jeśli wybrany; (3) pilotaż Y na V0, NB201, seedy 31–60; (4) pilotaż s, tylko jeśli autor go wybierze i poda ramiona** | Y4.1, R2-D4, `plan:35` | 0 nowych runów | lista dłuższa, ale nadal zamknięta |
| (b) | Lista jak w Y4.1; q\* dla JAHS i FCNet z NB201, jak dla NHB | G1-V4, G1-O11, R2-D2, A3 | selekcja mniejsza | **zmienia zamkniętą G1-V4**; transfer q między rodzinami |
| (c) | Lista jak w Y4.1; Y po G6b albo bez Y | R2-D10; selekcja JAHS i FCNet nadal nierozwiązana | 0 | Y nie trafia do hasha G6a; **nie usuwa punktu 1** |

- **W przy (a):** manifest każdego przebiegu przed G6b ma identyfikator pozycji z listy, a skrypt odmawia uruchomienia ramienia G bez niego. Selekcja JAHS i FCNet nadal używa tylko S ≠ T.
- **Literatura:** brak.
- **Zależność:** R2-D2, R2-D4, R2-D10, A4. Nie zależy od a–d.
- **Rekomendacja: (a).** Jako jedyna zachowuje G1-V4 i R2-D10 przy zamkniętej liście. **Blokuje zamknięcie G1.**

**Zarzuty.** (1) *„Selekcja na JAHS to oglądanie celów.”* Fold T używa tylko S ≠ T, a log selekcji jest niewidoczny do G6b (R2-D4). (2) *„Długa lista to furtka.”* Jest zamknięta i egzekwowana manifestem. (3) *„V0 to baseline, nie ramię G.”* W fixes-4 V0 jest na liście 12 ramion, więc bez wyjątku zakaz go obejmuje.

## 6. A10: estymand

### 6.1 Co mierzymy

Pierwszy aneks porównywał przedział Spearmana na mierze dyskretnej z ρ ukrytym w modelu. To dwie różne wielkości.

**Definicja.** Dla kontrastu c, źródła S i pilotażowego q:

- **θ_{c,S,q}** = populacyjna korelacja Spearmana miary G1-V2 dwóch ramion na tym samym seedzie, z midrangami dla remisów i cenzurą 101: θ = Corr(F̃_a(M_a), F̃_b(M_b)), gdzie F̃(x) = P(M < x) + ½P(M = x).
- **θ_{c,q}** = średnia θ_{c,S,q} z dwóch źródeł.

Estymator θ̂ to średnia z dwóch próbkowych współczynników Spearmana. Wartości populacyjne w modelu liczę kwadraturą z dokładnego rozkładu łącznego pary [RACHUNEK Θ]. Zgodność z 2 mln losowań: różnice ≤ 0,0004 w 4 sprawdzonych komórkach.

**θ w modelu syntetycznym:**

| ρ modelu | σ = 1, remisy nat. | σ = 1, 30 % | σ = 1, 70 % | σ = 2, remisy nat. | σ = 2, 30 % | σ = 2, 70 % |
|---|---|---|---|---|---|---|
| 0 | 0,000 | 0,286 | 0,694 | 0,000 | 0,207 | 0,616 |
| 0,5 | 0,480 | 0,617 | 0,836 | 0,469 | 0,557 | 0,779 |
| 0,7 | 0,680 | 0,759 | 0,897 | 0,667 | 0,712 | 0,852 |
| 0,85 | 0,836 | 0,873 | 0,946 | 0,824 | 0,841 | 0,914 |
| 0,95 | 0,944 | 0,955 | 0,981 | 0,933 | 0,933 | 0,958 |

**Remisy same podnoszą θ:** przy ρ = 0 i 70 % identycznych par θ = 0,694. Dlatego θ nie może być odczytywane jako ρ modelu.

### 6.2 Przedział

Przedział percentylowy z pierwszego aneksu ma przy θ = 0,944 pokrycie 0,865. Proponuję **przedział Fishera z SE z bootstrapu**: tanh(atanh(θ̂) ± 1,645·SE\*), SE\* = odchylenie atanh(θ̂\*) w 4 000 replikacjach, seedy losowane w obrębie źródła, `default_rng([20261122, 730, id])`. Reguła powstała po tym porównaniu na syntetyku i przed danymi z benchmarków.

**Precyzja względem θ** [RACHUNEK C2: dwa źródła × 30 seedów, jedna wartość q, 400 zbiorów, 1 000 replikacji, seed 20261122, błąd MC pokrycia ≈ 0,015]:

| Model (ρ, σ, remisy) | θ | Mediana θ̂ | Pokrycie: percentyl | **Pokrycie: Fisher** | Szerokość, Fisher | P(W) | P(P) | P(N) | P(A) |
|---|---|---|---|---|---|---|---|---|---|
| 0; 1; nat. | 0,000 | 0,029 | 0,910 | **0,912** | 0,439 | 0,000 | 0,015 | 0,962 | 0,022 |
| 0,5; 2; nat. | 0,469 | 0,461 | 0,922 | **0,912** | 0,363 | 0,015 | 0,890 | 0,095 | 0,000 |
| 0,5; 1; nat. | 0,480 | 0,464 | 0,915 | **0,910** | 0,370 | 0,022 | 0,895 | 0,082 | 0,000 |
| 0,5; 1; 30 % | 0,617 | 0,613 | 0,910 | **0,910** | 0,328 | 0,250 | 0,748 | 0,002 | 0,000 |
| 0,7; 1; nat. | 0,680 | 0,674 | 0,945 | **0,935** | 0,274 | 0,558 | 0,442 | 0,000 | 0,000 |
| 0,85; 2; nat. | 0,824 | 0,813 | 0,918 | **0,908** | 0,178 | 0,995 | 0,005 | 0,000 | 0,000 |
| 0,85; 1; nat. | 0,836 | 0,825 | 0,898 | **0,905** | 0,171 | 0,995 | 0,005 | 0,000 | 0,000 |
| 0,85; 1; 30 % | 0,873 | 0,861 | 0,905 | **0,892** | 0,153 | 0,998 | 0,002 | 0,000 | 0,000 |
| 0,95; 1; nat. | 0,944 | 0,934 | 0,865 | **0,902** | 0,078 | 1,000 | 0,000 | 0,000 | 0,000 |

Duża część niskiego pokrycia 0,728 z pierwszego aneksu wynikała ze złego punktu odniesienia. Przedział Fishera ma pokrycie 0,892–0,935 we wszystkich 9 komórkach. θ̂ jest przy n = 30 lekko zaniżone (średnio o 0,009–0,022 przy θ > 0). Tabela dotyczy jednej wartości q, a strefa „najgorsza po q” jest ostrzejsza: **jej rozkładu dla dwóch q nie policzyłem**.

### 6.3 Przejście od θ do wierszy tabel MDE

Pomiar nie mierzy σ, więc θ nie wyznacza jednego wiersza. Przejście jest stałe i ustalone przed pomiarem.

**Krzywe odniesienia dla testu (B)** [RACHUNEK B, interpolacja liniowa po θ]:

| | Punkty (θ → MDE) |
|---|---|
| **σ = 1 (krzywa dolna)** | 0,000 → 0,099; 0,480 → 0,074; 0,680 → 0,056; 0,836 → 0,041; 0,944 → 0,025 |
| **σ = 2 (krzywa górna)** | 0,000 → 0,102; 0,469 → 0,081; 0,667 → 0,072; 0,824 → 0,061; 0,933 → 0,054 |

Żadna z 45 komórek siatki nie leży nad krzywą σ = 2. Pod krzywą σ = 1 o więcej niż 0,003 leżą 2 komórki (maks. 0,009), więc dolna krzywa jest orientacyjna, a **górna służy jako wartość zachowawcza**.

**Strefy i przejście** (L, U = granice 90 % przedziału Fishera dla θ):

| Strefa | Warunek | Znaczenie | Zakres MDE (B) w komórkach siatki | Wartość zachowawcza |
|---|---|---|---|---|
| **W** | L ≥ 0,5 | θ prawdopodobnie ≥ 0,5 | θ ≥ 0,5: 0,016–0,073 (36 komórek) | **≤ 0,080** (krzywa σ = 2 przy θ = 0,5) |
| **P** | L < 0,5 ≤ U | θ nieustalone; dopuszczalny zakres θ ≈ 0,06–0,94 (największa szerokość przedziału 0,44) | 0,027–0,091 (34 komórki) | **≤ 0,102** |
| **N** | 0 ≤ U < 0,5 | θ prawdopodobnie < 0,5; nie cytujemy mocy z wierszy o θ ≥ 0,5 | θ < 0,5: 0,074–0,102 (9 komórek) | **≤ 0,102** |
| **A** | U < 0 | anomalia: sprawdzić wspólny strumień seedów i log | nie dotyczy | stop do decyzji autora |
| nieokreślone | miara stała w ramieniu | brak strefy dla tej wartości | nie dotyczy | jak N |

Przy prawdziwym θ = 0 strefa A wypada w 2,2 % zbiorów, więc alarm może być fałszywy i jest tylko powodem do sprawdzenia kodu.

#### Y6.1 · `addendum:256`
**Przed:**
> **Reguła wyniku, ustalona przed pomiarem.** L i U to granice 90 % przedziału. Strefa kontrastu to najgorsza strefa po q, w kolejności A < N < P < W.

**Po:**
> **Reguła wyniku, ustalona przed pomiarem.** Wielkość mierzona to θ_{c,q}: średnia z dwóch źródeł populacyjnego Spearmana miary dyskretnej (drugi aneks §6.1). L i U to granice 90 % przedziału Fishera z SE z bootstrapu. Strefa kontrastu to najgorsza strefa po q, w kolejności A < N < P < W. Nieokreślone traktujemy w planie mocy jak N.

#### Y6.2 · `addendum:260-263`
**Przed:**
> | **W** | L ≥ 0,5 | parowanie prawdopodobnie daje zysk mocy; raport podaje MDE przy ρ = L | nic | … | **A** | U < 0 | anomalia: sprawdzić wspólny strumień seedów i log | nic; stop do decyzji autora |

**Po:**
> Tabela stref z drugiego aneksu §6.3. Raport podaje dla strefy **stały** zakres MDE (B) i wartość zachowawczą, a nie MDE przy zmierzonym L. W żadnej strefie nic nie zmienia się automatycznie.

#### Y6.3 · `addendum:270-280`
**Przed:**
> **Precyzja przy 30 seedach na źródło** … | Prawdziwe ρ | … **nie nadaje się do precyzyjnej oceny ρ w zakresie KG–V0**.

**Po:**
> Tabela precyzji względem θ z drugiego aneksu §6.2. Pomiar odróżnia θ ≈ 0 od θ ≥ 0,82. Przy θ ≈ 0,5–0,7 najczęściej daje strefę P. Przedział Fishera ma pokrycie 0,892–0,935.

## 7. A10: ujawnienie poza P11

**Poprawka.** P11 w `rej:83` to zamknięta lista wcześniejszych spojrzeń na dane docelowe: rekordy `c674c91e` oraz pomiary G0 L1–L6 na tablicach testowych. A10 biegnie na źródłach NB201 i do tej listy nie należy, więc usuwam z niego wszystkie wpisy do P11.

#### Y7.1 · `addendum:268`
**Przed:**
> Każda zmiana wymaga osobnej decyzji autora przed G6a, z wpisem w P11 i obydwoma wariantami w raporcie.

**Po:**
> Każda zmiana wymaga osobnej decyzji autora przed G6a, z wpisem w sekcji „Pomiary projektowe przed G6a” prerejestracji i obydwoma wariantami w raporcie.

#### Y7.2 · `addendum:287`
**Przed:**
> **nie wchodzi do wyników artykułu**, ujawniony w prerejestracji i P11.

**Po:**
> **nie wchodzi do wyników artykułu**, ujawniony w sekcji „Pomiary projektowe przed G6a” prerejestracji.

#### Y7.3 · `addendum:292`
**Przed:**
> | nowy wpis; R2-D4 (wyjątek), R2-D5 (W), `plan:35` (lista pomiarów), P11 |

**Po:**
> | nowy wpis; R2-D4 (zamknięta lista), R2-D5 (W), `plan:35` (lista pomiarów), sekcja „Pomiary projektowe przed G6a” w prerejestracji |

#### Y7.4 · `addendum:538`
**Przed:**
> | reguła wyniku i W(v); każda zmiana to decyzja autora z P11 |

**Po:**
> | reguła wyniku i W(v); każda zmiana to decyzja autora, ujawniona w sekcji „Pomiary projektowe przed G6a” |

**Proponowany tekst do prerejestracji [otwarte]:**

> **Pomiary projektowe przed G6a.** Po G4 i przed zamrożeniem G6a uruchomiono pomiar korelacji i udziału identycznych wyników między ramionami na NB201 cifar100 i ImageNet16-120 (seedy 31–60, 480 runów). Instancje te nie są celami żadnego foldu. Graf pilotażowy pochodził z drugiego źródła i nie wszedł do baz końcowych. Autor widział wyłącznie najgorszą strefę po q dla każdego kontrastu oraz B̄. Wartości per q pozostały w surowym logu objętym hashem G6a. Pomiar nie zmienił automatycznie testu, hipotez, n, marginesu, ramion ani seedów. Zmiany podjęte po pomiarze: {brak / lista z uzasadnieniem i obydwoma wariantami}. Wyniki pomiaru nie są wynikami badania.

## 8. A10: co widzi autor

**[polecenie autora, opis jako wymaganie A10; A10 pozostaje otwarte]** Przed G6a autor nie może widzieć s, h ani ρ̂ osobno dla każdego q, bo to te same instancje, na których później wybieramy q\*.

**Raport dla autora zawiera wyłącznie:**
1. Dla każdego z 4 kontrastów: **strefę najgorszą po q** (A, N, P, W albo „nieokreślone”).
2. **B̄\* = min po q z B̄(q)** dla KG–V0, gdzie B̄(q) to średnia (1 − s²) z dwóch źródeł. Bez wskazania, które q je dało.
3. Łączną liczbę runów i awarii, bez podziału na q.

Wszystko inne (θ̂, L, U, s, h, wartości per q i per źródło) trafia tylko do surowego logu objętego hashem G6a. Stałe zakresy MDE dla stref są już w §6.3, więc raport nie musi ich liczyć z danych.

**Interpretacja B̄\*, ustalona przed pomiarem.** Wartość najmniejsza po q jest najbardziej ostrożna, bo wskazuje najgorszy przypadek dla TOST. B̄\* < 0,147: raport ostrzega, że TOST może dawać „mechanically equivalent”. 0,147 ≤ B̄\* ≤ 0,2775: ostrzeżenie o „low information”. B̄\* > 0,2775: bez ostrzeżenia. Etykiety TOST z §2.1 dotyczą runów testowych, a nie pomiaru. Pomiar niczego nie zmienia automatycznie.

#### Y8.1 · `addendum:254`
**Przed:**
> **Wyjście (wyłącznie te pola).** Dla każdej trójki (kontrast, źródło, q): Spearman ρ̂, … **Median, δ ani p-value ramion skrypt nie wypisuje.** Surowy log idzie do pliku objętego hashem G6a.

**Po:**
> **Surowy log (objęty hashem G6a, przed G6a nikt go nie otwiera).** Dla każdej trójki (kontrast, źródło, q): Spearman, s, dla KG–V0 także h, liczba par, liczba awarii. Zbiorczo dla (kontrast, q): θ̂, L i U (przedział Fishera, 4 000 replikacji, `default_rng([20261122, 730, id])`).
> **Raport dla autora (wyłącznie te pola):** strefa najgorsza po q dla każdego z 4 kontrastów, B̄\* = min po q z B̄(q) dla KG–V0 bez etykiety q, łączna liczba runów i awarii. **Median, δ, p-value, θ̂, L, U, s, h ani wartości per q skrypt nie wypisuje.**

#### Y8.2 · `addendum:266`
**Przed:**
> Dla KG–V0 dodatkowo liczymy B̄ = średnia (1 − s²) z dwóch źródeł. Gdy **B̄ < m = 0,147**, autor dostaje przed G6a pytanie, którą opcję R1–R5 przyjąć. Gdy B̄ ≥ m, zostaje rekomendacja R1 + R5.

**Po:**
> Dla KG–V0 liczymy B̄(q) = średnia (1 − s²) z dwóch źródeł, a raport podaje tylko B̄\* = min po q. B̄\* < 0,147 i 0,147 ≤ B̄\* ≤ 0,2775 dają ostrzeżenie o możliwej etykiecie TOST (drugi aneks §8). Reguła R1 + R2 + R5 pozostaje bez zmian.

#### Y8.3 · `addendum:296`
**Przed:**
> (iv) plik wyjściowy ma wyłącznie pola z whitelisty; … (vii) log surowy jest objęty hashem G6a.

**Po:**
> (iv) raport ma wyłącznie pola z whitelisty, bez identyfikatora q i źródła; (v) test, hipotezy, n, m, ramiona i seedy w konfiguracji G6a są bajtowo identyczne przy pustym i niepustym wyniku pomiaru; (vi) strefy na danych sztucznych zgadzają się z tabelą reguły, także dla wartości nieokreślonej; (vii) log surowy jest objęty hashem G6a; (viii) **niezmienniczość:** dwa sztuczne logi o różnych wartościach per q, lecz tych samych strefach najgorszych, B̄\* i liczbach runów dają bajtowo identyczny raport; (ix) zamiana etykiet q w logu nie zmienia raportu; (x) stdout, stderr i pliki pośrednie skryptu nie zawierają wartości per q; (xi) skrypty selekcji q\* i q_r\* odmawiają otwarcia surowego logu A10 przed G6b; (xii) θ liczone z midrangami, zgodne z wartością populacyjną na danych sztucznych w granicach błędu MC.

#### Y8.4 · `addendum:299`
**Przed:**
> a jedyny odczyt ramion to korelacje.

**Po:**
> a autor widzi tylko najgorszą strefę po q i B̄\*.

#### Y8.5 · `addendum:301`
**Przed:**
> *„Oglądacie ramiona przed zamrożeniem.”* Tylko ρ, remisy i identyczność historii, na instancjach, które nie są celem, i bez δ.

**Po:**
> *„Oglądacie ramiona przed zamrożeniem.”* Autor widzi tylko najgorszą strefę po q i B̄\*, na instancjach, które nie są celem, bez δ i bez wartości per q, bo na tych instancjach później wybieramy q\*.

## 9. Podsumowanie

### 9.1 Liczby zmienione względem pierwszego aneksu

| Liczba | Pierwszy aneks | Ten aneks |
|---|---|---|
| Test główny | T-δ′ (rekomendacja) | **(B)** [wybór autora, niezapisany w rejestrze] |
| Maks. rozmiar testu głównego, kontrola | (A) ≤ 0,054, R = 4 000 | **(B) 0,0577**, R = 10 000; (A) 0,0527 |
| Maks. rozmiar, siatka | (A) 0,066, 167 komórek | **(B) 0,072**, 175 komórek |
| Próg kroku 1 | 0,0638 | **0,060 po O1**; przy 0,0544 → (A) |
| MDE σ = 1, ρ = 0 / 0,5 / 0,7 / 0,85 / 0,95 | 0,100 / 0,074 / 0,057 / 0,042 / 0,026 | **0,099 / 0,074 / 0,056 / 0,041 / 0,025** |
| MDE σ = 2 | 0,101 / 0,081 / 0,072 / 0,062 / 0,055 | **0,102 / 0,081 / 0,072 / 0,061 / 0,054** |
| Moc przy δ = 0,04, σ = 1 | 0,212 / 0,332 / 0,505 / 0,778 / 0,997 | **0,206 / 0,329 / 0,522 / 0,818 / 0,997** |
| Moc przy δ = 0,04, σ = 2 | 0,214 / 0,281 / 0,370 / 0,460 / 0,554 | **0,210 / 0,288 / 0,376 / 0,490 / 0,594** |
| Moc przy δ = 0,04, remisy 30 % | 0,254 / 0,442 / 0,620 / 0,866 / 0,999 | **0,264 / 0,445 / 0,647 / 0,889 / 0,999** |
| Seedy dla δ = 0,04 | ≈ 70–370 (σ = 1), ≈ 140–380 (σ = 2) | **≈ 60–370, ≈ 140–390** |
| Fałszywa równoważność TOST przy s = 0,90 | do 0,082 | **0,070–0,086** |
| Etykiety TOST | R1 + R5, bez progu | **R1 + R2 + R5, progi 0,147 i 0,2775** |
| Pokrycie przedziału A10 przy najwyższym ρ | 0,728 względem ρ modelu | **0,902 względem θ** (Fisher); 0,865 percentyl |
| Estymand A10 | ρ modelu | **θ, populacyjny Spearman miary dyskretnej** |
| Wyjątki od zakazu przed G6b | zawężenie do instancji docelowych | **zamknięta lista 2 pozycji; A11 proponuje 4** |

**Bez zmian:** 12 ramion, 6 720 runów głównych, ≤ 7 200 selekcji, 3 420 runów P4, A10 = 480 runów, ≈ 13,7–15,4 worker-h przy A10 (a), GPU 136–313 GPU-h. Zmiany MDE i mocy między (A) i (B) są rzędu błędu MC.

### 9.2 Pozostałe sprzeczności

| Sprawa | Na czym polega | Stan |
|---|---|---|
| **Lista z Y4.1 ↔ G1-V4, R2-D4** | zabrania selekcji q w 7 z 8 foldów | **realna sprzeczność, A11, blokuje G1** |
| **Lista z Y4.1 ↔ R2-D10** | pilotaż Y uruchamia V0 przed G6a | **realna sprzeczność, A11** |
| **A10 ↔ `plan:35`** | plan nie wymienia A10 wśród pomiarów przed G6 | wymaga dopisania, jeśli autor wybierze A10 |
| **A5 ↔ P11** | A5 nadal kieruje wpływ pilotażu GPU do P11 (`fixes-4:915, 919, 926`), choć dotyczy źródła CIFAR-100, a nie tej listy | [otwarte]; proponuję tę samą sekcję „Pomiary projektowe przed G6a” |
| **Próg 0,060 ↔ `CLAUDE.md` §3** | ustalony po obejrzeniu danych, a wynik od niego zależy | wybór autora; ujawnione jako O1, oba wyniki |
| **Próg 0,2775 ↔ `CLAUDE.md` §3** | ustalony z syntetyku po obejrzeniu wyników | wybór autora; ujawniony |
| **Etykieta B̄ ↔ warstwy z s bliskim 1** | zwykłe „equivalent” przy 7 z 10 warstw o s = 0,97 | [otwarte], M1–M3 |
| **R2-D1 ↔ test (B)** | FWER i moc transferu policzone dla (A) | przybliżenie; koszt w §1.4 |
| **A8-I ↔ A8-II, A2 (b) ↔ b ≤ 100, A3 ↔ A9, A9 (b) ↔ `CLAUDE.md` §3** | jak w `addendum:537-541` | bez zmian |

### 9.3 Czego nadal nie policzono

- FWER i moc transferu R2-D1 dla (B), ≈ 4,9–12,7 CPU-h przy tej samej precyzji.
- Pełna krzywa mocy (B). MDE(B) to poprawka pierwszego rzędu względem (A).
- Rozmiar z R = 10 000 w komórkach, które nie przekroczyły 0,0638.
- T′ w teście (B) i w bootstrapie.
- Błąd TOST między s = 0,85 a 0,90 oraz między 0,90 a 0,924.
- Warstwy o różnych s przy ρ ≠ 0,5 i 0,85 oraz σ ≠ 1 (tu 300 zbiorów na komórkę).
- Rozkład strefy najgorszej po dwóch wartościach q w A10.
- Opcje L3 i L4 z porównania-3 oraz M2 i M3.
- Symulacja KG z leniwą dominacją.
- Wartości ρ, θ, s i σ na benchmarkach.
- Lektura źródeł statystycznych.

## Załącznik: rachunki

Wszystko poza repozytorium, wyłącznie dane syntetyczne, seed główny 20261122. Środowisko: Python 3.13.5, NumPy 2.3.4, SciPy 1.16.2, pandas 2.3.3, `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1`. Katalog roboczy musi zawierać `pt2.py` (SHA-256 `3cfa09ef…`), `pt3.py` (`ca8f29b3…`, oba z porównania-3) oraz `r5_mde.csv` i `r5_mde_cells.csv` (pierwszy aneks).

```
python r6_calc.py pilot  # stawki CPU i prognoza przed startem
python r6_calc.py spop   # Θ: populacyjny Spearman miary dyskretnej
python r6_calc.py cover  # C2: pokrycie i strefy A10
python r6_calc.py tost   # T: etykiety TOST na warstwach o różnych s
python r6_calc.py mdeb   # B: MDE i moc testu (B)
python r6_check.py       # K: progi w ułamkach, T′, tabele przejścia
```

**Koszt: 726 CPU-s ≈ 12,1 CPU-min z limitu 15** (suma po procesach, księga `r6_ledger.json`).

SHA-256: `r6_calc.py` `3ca7dd74762550ca289e6227cce4165c017c9baff86aba53e8127a346d4dbf5c`; `r6_check.py` `c74d91e1e5ff506d21d3a06e9eea4a33fb766c0fa919091ee46151c7fb2199a5`; `r6_spop.csv` `0262ab9d9550c6a40e4189c3cf88a1f3c80a9181c23442b3e78bb572eb98afc8`; `r6_cover.csv` `b74b4315163da5dffdf7331bd423dc0eef5b05d435fb950e47c98f051acca060`; `r6_tost.csv` `bcb1e1fcebffecfcf522fd4112af14391581b6009a93f5ec886ddedbfa665096`; `r6_b_cells.csv` `d79db13897322b34190b58312e2b712d76b8f93a666ca0e23be6be63f8597a83`; `r6_mde_b.csv` `0f3796242524fce9b23b9dc3dc39fb96042820fac918f5cfb3c4b370489421c0`; `r6_map.csv` `91b9e26d70108bd37927387b864eb0aac34c4350ecbb45009e4577704cec4bd9`.

<details><summary>r6_calc.py</summary>

```python
"""Second addendum to fixes-4. SYNTHETIC ONLY. Master seed 20261122. CPU of all processes is summed in r6_ledger.json; limit 900 s.
Usage: r6_calc.py pilot | spop | cover | tost | mdeb
pilot: CPU rates and forecast. spop: population Spearman of the discrete measure. cover: precision of the A10 interval.
tost: label rule on strata with different s. mdeb: MDE and power of test (B), control variate on (A)."""
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd
from scipy.stats import norm, rankdata

import pt2 as P
import pt3

SEED, LIMIT, LEDGER, N = 20261122, 900., 'r6_ledger.json', 60
RHOS, SIGMAS, TIES = (0, .5, .7, .85, .95), (1, 1.3, 2), (0, .3, .7)
M_NUM, LOW_NUM = 1470, 2775  # thresholds * 10^4: B < .147 mechanical, .147 <= B <= .2775 low information


def spent():
    return sum(json.load(open(LEDGER)).values()) if os.path.exists(LEDGER) else 0.


def book(stage, cpu):
    s = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}
    s[f'{stage}_{int(time.time())}'] = cpu
    json.dump(s, open(LEDGER, 'w'))
    print(f'[{stage}] CPU {cpu:.1f} s; total {spent():.1f} of {LIMIT:.0f} s', flush=True)


def pmap(f, jobs, procs):
    with Pool(procs) as p:
        out = p.map(f, jobs, chunksize=1)
    cpu = {}
    for r in out:
        cpu[r['_pid']] = max(cpu.get(r['_pid'], 0), r['_cpu'])
    return [{k: v for k, v in r.items() if not k.startswith('_')} for r in out], sum(cpu.values())


def tag(d):
    d.update(_pid=os.getpid(), _cpu=time.process_time())
    return d


def joint(rho, sg, tau, mu):
    """Exact (quadrature) joint pmf of the discrete pair from pt2.gen."""
    z = np.linspace(-8.5, 8.5, 6001)
    w = norm.pdf(z) * (z[1] - z[0])
    w /= w.sum()
    q = np.r_[P.QC, np.inf]
    if rho == 0:
        pa, pb, ph = np.diff(np.r_[0, norm.cdf((q + mu / 2) / sg)]), np.diff(np.r_[0, norm.cdf(q - mu / 2)]), np.diff(np.r_[0, norm.cdf(q)])
        J = np.outer(pa, pb)
    else:
        sr, cr = np.sqrt(rho), np.sqrt(1 - rho)
        cdf = lambda t: np.diff(np.c_[np.zeros(len(z)), norm.cdf((t[None, :] - sr * z[:, None]) / cr)], axis=1)
        A, B, H = cdf((q + mu / 2) / sg), cdf(q - mu / 2), cdf(q)
        J = (A * w[:, None]).T @ B
        ph = (H * w[:, None]).sum(0)
    return (1 - tau) * J + tau * np.diag(ph)


def spearman_pop(J):
    px, py = J.sum(1), J.sum(0)
    fx, fy = np.cumsum(px) - px / 2, np.cumsum(py) - py / 2
    mx, my = px @ fx, py @ fy
    c = (fx - mx) @ J @ (fy - my)
    return float(c / np.sqrt((px @ (fx - mx) ** 2) * (py @ (fy - my) ** 2)))


def cell_spop(x):
    r, s, t = x
    tau, mu, st, _ = P.calib(r, s, t, 0.)
    J = joint(r, s, tau, mu)
    return tag(dict(rho=r, sigma=s, ties=t, tau=tau, mu=mu, theta=spearman_pop(J), ties_pop=float(np.trace(J))))


def spop():
    if spent() + 60 > LIMIT:
        sys.exit('STOP: limit')
    L = [(r, s, t) for r in RHOS for s in SIGMAS for t in TIES]
    o, cpu = pmap(cell_spop, L, 4)
    d = pd.DataFrame(o)
    d.to_csv('r6_spop.csv', index=False)
    g = np.random.default_rng([SEED, 800])
    chk = []
    for r, s, t in ((.5, 1, 0), (.85, 1.3, .3), (.95, 2, 0), (0, 1, .7)):
        c = d[(d.rho == r) & (d.sigma == s) & (d.ties == t)].iloc[0]
        a, b = P.gen(g, 1, r, s, c.tau, c.mu, 1, 2000000)
        chk.append((r, s, t, round(c.theta, 4), round(float(np.corrcoef(rankdata(a[0, 0]), rankdata(b[0, 0]))[0, 1]), 4)))
    print('quadrature vs 2e6 draws (rho, sigma, ties, theta, MC):', chk)
    print(d.pivot_table(index='rho', columns=['sigma', 'ties'], values='theta').round(3).to_string())
    book('spop', cpu + time.process_time())


def sp(u, w):
    ru, rw = rankdata(u, axis=-1), rankdata(w, axis=-1)
    ru, rw = ru - ru.mean(-1, keepdims=True), rw - rw.mean(-1, keepdims=True)
    with np.errstate(invalid='ignore', divide='ignore'):
        return (ru * rw).sum(-1) / np.sqrt((ru ** 2).sum(-1) * (rw ** 2).sum(-1))


def cell_cover(x):
    i, r, s, t, tau, mu, th = x
    g = np.random.default_rng([SEED, 810, i])
    R, B, n = 400, 1000, 30
    v = []
    for _ in range(R):
        a, b = P.gen(g, 1, r, s, tau, mu, 2, n)
        a, b = a[0], b[0]
        est = np.nanmean(sp(a, b))
        I = g.integers(0, n, (B, 2, n))
        bs = np.nanmean(sp(np.take_along_axis(np.repeat(a[None], B, 0), I, 2), np.take_along_axis(np.repeat(b[None], B, 0), I, 2)), 1)
        lo, hi = np.nanquantile(bs, [.05, .95])
        c = np.clip(est, -.999999, .999999)
        se = np.nanstd(np.arctanh(np.clip(bs, -.999999, .999999)), ddof=1)
        v.append((est, lo, hi, np.tanh(np.arctanh(c) - 1.645 * se), np.tanh(np.arctanh(c) + 1.645 * se)))
    v = np.array(v)
    out = dict(rho=r, sigma=s, ties=t, theta=th, est=np.median(v[:, 0]), bias=v[:, 0].mean() - th)
    for nm, L, U in (('pct', v[:, 1], v[:, 2]), ('fz', v[:, 3], v[:, 4])):
        out.update({f'{nm}_cover': np.mean((L <= th) & (th <= U)), f'{nm}_width': np.median(U - L), f'{nm}_W': np.mean(L >= .5),
                    f'{nm}_P': np.mean((L < .5) & (U >= .5)), f'{nm}_N': np.mean((U < .5) & (U >= 0)), f'{nm}_A': np.mean(U < 0)})
    return tag(out)


def cover():
    if spent() + 150 > LIMIT:
        sys.exit('STOP: limit')
    d = pd.read_csv('r6_spop.csv')
    L = [(r, 1, 0) for r in RHOS] + [(.5, 2, 0), (.85, 2, 0), (.5, 1, .3), (.85, 1, .3)]
    J = []
    for i, (r, s, t) in enumerate(L):
        c = d[(d.rho == r) & (d.sigma == s) & (d.ties == t)].iloc[0]
        J.append((i, r, s, t, c.tau, c.mu, c.theta))
    o, cpu = pmap(cell_cover, J, 6)
    x = pd.DataFrame(o)
    x.to_csv('r6_cover.csv', index=False)
    print(x.round(3).to_string(index=False))
    book('cover', cpu + time.process_time())


DESIGNS = {'D1 10x.85': [.85] * 10, 'D2 10x.90': [.9] * 10, 'D3 5x.70+5x.95': [.7] * 5 + [.95] * 5, 'D4 7x.50+3x.99': [.5] * 7 + [.99] * 3,
           'D5 2x.50+8x.95': [.5] * 2 + [.95] * 8, 'D6 1x.30+9x.95': [.3] + [.95] * 9, 'D7 3x.30+7x.97': [.3] * 3 + [.97] * 7, 'D8 4x.60+6x.98': [.6] * 4 + [.98] * 6}


def labels(a, b):
    n = a.shape[2]
    c = (a == b).sum(2).astype(np.int64)
    num = (n * n - c * c).sum(1) * 10000  # B * K * n^2 * 10^4
    den = a.shape[1] * n * n
    mech = num < M_NUM * den
    low = (num >= M_NUM * den) & (num <= LOW_NUM * den)
    return mech, low, ~(mech | low), num / den / 1e4


def cell_tost(x):
    i, name, rho, alloc, R = x
    s = np.array(DESIGNS[name])
    B = 1 - s * s
    Bb = B.mean()
    if alloc == 'prop':
        d = .147 * B / Bb
    else:
        lo = s < .9
        if not lo.any() or lo.all():
            return tag(dict(design=name, rho=rho, alloc=alloc, status='n/a'))
        d = np.where(lo, .147 * len(s) / lo.sum(), 0.)
    if np.any(d >= B - 1e-3):
        return tag(dict(design=name, rho=rho, alloc=alloc, B=Bb, status='impossible'))
    par = [P.calib(rho, 1, float(t), float(e)) for t, e in zip(s, d)]
    if any(p[0] is None for p in par):
        return tag(dict(design=name, rho=rho, alloc=alloc, B=Bb, status='impossible'))
    tau, mu = np.array([p[0] for p in par], np.float32)[:, None], np.array([p[1] for p in par], np.float32)[:, None]
    g = np.random.default_rng([SEED, 820, i])
    e = np.zeros(4)
    bb = 0.
    for _ in range(R // 50):
        a, b = P.gen(g, 50, rho, 1, tau, mu, 10, N)
        o = P.boot_joint(g, a, b, .147)
        eq = o[:, 1] > 0
        me, lw, pl, Bv = labels(a, b)
        e += [eq.sum(), (eq & me).sum(), (eq & lw).sum(), (eq & pl).sum()]
        bb += Bv.mean()
    R2 = R // 50 * 50
    return tag(dict(design=name, rho=rho, alloc=alloc, status='ok', B=Bb, B_real=bb / (R // 50), hi_strata=int((s >= .924).sum()), R=R2, P_eq=e[0] / R2, mech=e[1] / R2, low=e[2] / R2, plain=e[3] / R2))


def tost(R=300):
    L = [(name, r, al) for name in DESIGNS for r in (.5, .85) for al in ('prop', 'conc')]
    fc = len(L) * R * float(json.load(open('r6_rates.json'))['tost_ms']) / 1000 + 25
    print(f'forecast {fc:.0f} s', flush=True)
    if spent() + fc > LIMIT:
        sys.exit('STOP: limit')
    o, cpu = pmap(cell_tost, [(i, *x, R) for i, x in enumerate(L)], 8)
    d = pd.DataFrame(o)
    d.to_csv('r6_tost.csv', index=False)
    print(d.round(3).to_string(index=False))
    book('tost', cpu + time.process_time())


def cell_b(x):
    i, r, s, t, de, kind, R, pa = x
    tau, mu, st, _ = P.calib(r, s, t, de)
    if tau is None:
        return tag(dict(rho=r, sigma=s, ties=t, d=de, kind=kind, status=st))
    g = np.random.default_rng([SEED, 830, i])
    c = np.zeros(2)
    disc = 0
    for _ in range(R // 50):
        a, b = P.gen(g, 50, r, s, tau, mu)
        T, rA, rB, _, _ = pt3.decide(g, a, b)
        A, Bb = rA & (T > 0), rB & (T > 0)
        c += [A.sum(), Bb.sum()]
        disc += int((A != Bb).sum())
    R2 = R // 50 * 50
    return tag(dict(rho=r, sigma=s, ties=t, d=de, kind=kind, status='ok', R=R2, pA=c[0] / R2, pB=c[1] / R2, diff=(c[1] - c[0]) / R2, se_diff=np.sqrt(disc) / R2, p_A_ref=pa))


def mdeb(R=300):
    M = pd.read_csv('r5_mde.csv')
    C = pd.read_csv('r5_mde_cells.csv')
    J = []
    for _, m in M.iterrows():
        J.append((len(J), m.rho, m.sigma, m.ties, .04, 'd04', R, m.p04))
        J.append((len(J), m.rho, m.sigma, m.ties, float(round(m.mde, 4)), 'mde', R, .8))
    fc = len(J) * R * float(json.load(open('r6_rates.json'))['b_ms']) / 1000 + 25
    print(f'jobs {len(J)}, datasets {len(J) * R}, forecast {fc:.0f} s, spent {spent():.0f} s', flush=True)
    if spent() + fc > LIMIT:
        sys.exit('STOP: limit')
    o, cpu = pmap(cell_b, J, 8)
    d = pd.DataFrame(o)
    d.to_csv('r6_b_cells.csv', index=False)
    rows = []
    for _, m in M.iterrows():
        q = d[(d.rho == m.rho) & (d.sigma == m.sigma) & (d.ties == m.ties)]
        x, y = q[q.kind == 'd04'].iloc[0], q[q.kind == 'mde'].iloc[0]
        c = C[(C.rho == m.rho) & (C.sg == m.sigma) & (C.ties == m.ties)].sort_values('d')
        slope = float(np.interp(m.mde, (c.d.values[1:] + c.d.values[:-1]) / 2, np.diff(c.pw.values) / np.diff(c.d.values)))
        slope = max(slope, 1.)
        rows.append(dict(rho=m.rho, sigma=m.sigma, ties=m.ties, mde_A=m.mde, diff_at_mde=y['diff'], se=y.se_diff, mde_B=m.mde - y['diff'] / slope, p04_A=m.p04, p04_B=x['diff'] + m.p04, diff04=x['diff'], se04=x.se_diff))
    r = pd.DataFrame(rows)
    r.to_csv('r6_mde_b.csv', index=False)
    print(r.round(4).to_string(index=False))
    print('max |MDE_B - MDE_A|', float((r.mde_B - r.mde_A).abs().max()), '; max |power diff at .04|', float(r.diff04.abs().max()))
    book('mdeb', cpu + time.process_time())


def pilot():
    g = np.random.default_rng([SEED, 790])
    tau, mu = P.calib(.7, 1, .3, .06)[:2]
    t = time.process_time()
    for _ in range(2):
        a, b = P.gen(g, 50, .7, 1, tau, mu)
        pt3.decide(g, a, b)
    bms = (time.process_time() - t) / 100 * 1000
    tau, mu = P.calib(.85, 1, .5, .147)[:2]
    t = time.process_time()
    a, b = P.gen(g, 25, .85, 1, tau, mu, 10, N)
    P.boot_joint(g, a, b, .147)
    tms = (time.process_time() - t) / 25 * 1000
    json.dump(dict(b_ms=bms, tost_ms=tms), open('r6_rates.json', 'w'))
    tc = 8 * 2 * 2 * 300 * tms / 1000 + 25
    bc = 45 * 2 * 350 * bms / 1000 + 25
    print(f'(B) {bms:.2f} CPU-ms per dataset, TOST bootstrap {tms:.2f}; forecast: spop 30, cover 90, tost {tc:.0f}, mdeb {bc:.0f}; sum {30 + 90 + tc + bc:.0f} s of {LIMIT:.0f}')
    book('pilot', time.process_time())


if __name__ == '__main__':
    {'pilot': pilot, 'spop': spop, 'cover': cover, 'tost': tost, 'mdeb': mdeb}[sys.argv[1]]()
```

</details>

<details><summary>r6_check.py</summary>

```python
"""Second addendum: cheap exact checks and tables from r6_*.csv. SYNTHETIC ONLY. Seed 20261122. Usage: r6_check.py"""
import json
import sys
import time
from fractions import Fraction as F

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding='utf-8')
SEED = 20261122


def label(c, n):
    """c = identical pairs per stratum, n = pairs per stratum. Exact rational arithmetic."""
    B = sum(1 - F(x, m) ** 2 for x, m in zip(c, n)) / len(c)
    return 'mechanically equivalent' if B < F(147, 1000) else 'equivalent, low information' if B <= F(2775, 10000) else 'equivalent', B


def t_prime(a, b):
    v = []
    for x, y in zip(a, b):
        n = len(x)
        S = np.sign(y[None] - x[:, None])
        v.append((S.sum() - np.trace(S)) / (n * (n - 1)))
    return float(np.mean(v))


print('=== label boundaries, exact')
print('float: 1-(51/60)**2 <= .2775 is', 1 - (51 / 60) ** 2 <= .2775, '; value', repr(1 - (51 / 60) ** 2))
for c in ((51,) * 10, (52,) * 10, (50,) * 10, (55,) * 10, (56,) * 10):
    L, B = label(c, (60,) * 10)
    print(c[0], '/ 60 ->', L, float(B))
print('s*: smallest common c/60 giving B < .147 =', next(c for c in range(61) if label((c,) * 10, (60,) * 10)[0].startswith('mech')))

print('=== T-prime')
g = np.random.default_rng([SEED, 840])
bad = 0.
for _ in range(200):
    n = g.integers(2, 12, 4)
    a = [g.integers(1, 8, k) for k in n]
    b = [g.integers(1, 8, k) for k in n]
    t, D = [], []
    for x, y in zip(a, b):
        t.append(np.sign(y[None] - x[:, None]).mean())
        D.append(np.sign(y - x).mean())
    pr = np.mean([(k * u - d) / (k - 1) for k, u, d in zip(n, t, D)])
    bad = max(bad, abs(pr - t_prime(a, b)))
print('per-stratum (n_k T_k - D_k)/(n_k - 1) vs off-diagonal mean, 200 unequal-n datasets, max diff', bad)

print('=== TOST on mixed strata')
d = pd.read_csv('r6_tost.csv')
o = d[d.status == 'ok']
thr = .05 + 2 * np.sqrt(.05 * .95 / 300)
print('ok cells', len(o), 'of', len(d), '; n/a', int((d.status == 'n/a').sum()), '; impossible', int((d.status == 'impossible').sum()), '; MC threshold', round(thr, 4))
print('P_eq > thr:', o[o.P_eq > thr][['design', 'rho', 'alloc', 'B', 'P_eq', 'mech', 'low', 'plain']].round(3).to_dict('records'))
print('max error carried by label: plain', o.plain.max(), ', low', o.low.max(), ', mech', o.mech.max())
print('cells with plain share > 0 and >= 3 strata s >= .924:', int(((o.plain > 0) & (o.hi_strata >= 3)).sum()))
print(o.groupby('design')[['P_eq', 'mech', 'low', 'plain']].max().round(3).to_string())

print('=== MDE of (B) against theta')
s = pd.read_csv('r6_spop.csv')
m = pd.read_csv('r6_mde_b.csv').merge(s[['rho', 'sigma', 'ties', 'theta']], on=['rho', 'sigma', 'ties'])
m.to_csv('r6_map.csv', index=False)
c1, c2 = m[(m.sigma == 1) & (m.ties == 0)].sort_values('theta'), m[(m.sigma == 2) & (m.ties == 0)].sort_values('theta')
print('sigma 1 curve', [(round(a, 3), round(b, 3)) for a, b in zip(c1.theta, c1.mde_B)])
print('sigma 2 curve', [(round(a, 3), round(b, 3)) for a, b in zip(c2.theta, c2.mde_B)])
f1 = lambda t: np.interp(t, c1.theta, c1.mde_B)
f2 = lambda t: np.interp(t, c2.theta, c2.mde_B)
print('MDE at theta .5: sigma1 %.3f sigma2 %.3f' % (f1(.5), f2(.5)))
print('cells above sigma-2 curve by > .003:', int((m.mde_B > f2(m.theta) + .003).sum()), 'of', len(m), '; max excess', round(float((m.mde_B - f2(m.theta)).max()), 4))
print('cells below sigma-1 curve by > .003:', int((m.mde_B < f1(m.theta) - .003).sum()), '; max deficit', round(float((f1(m.theta) - m.mde_B).max()), 4))
for name, q in (('W theta>=.5', m[m.theta >= .5]), ('N 0<=theta<.5', m[m.theta < .5]), ('P .06<=theta<.94', m[(m.theta >= .06) & (m.theta < .94)])):
    print(name, 'cells', len(q), 'MDE_B min/median/max', round(q.mde_B.min(), 3), round(q.mde_B.median(), 3), round(q.mde_B.max(), 3))
w = m.assign(seeds=lambda t: 60 * (t.mde_B / .04) ** 2)
for lab, q in (('s1', w[(w.sigma == 1) & (w.ties == 0)]), ('s2', w[(w.sigma == 2) & (w.ties == 0)])):
    print(lab, 'seeds for .04', q.seeds.round().astype(int).tolist(), 'one-sided MDE', (q.mde_B * (1.645 + .8416) / (1.96 + .8416)).round(3).tolist())
print('power diff B-A at .04: mean %.4f max %.4f min %.4f' % (m.diff04.mean(), m.diff04.max(), m.diff04.min()), '; MDE diff max', round(float((m.mde_B - m.mde_A).abs().max()), 4), '; mean', round(float((m.mde_B - m.mde_A).mean()), 4))
L = json.load(open('r6_ledger.json'))
L[f'check_{int(time.time())}'] = time.process_time()
json.dump(L, open('r6_ledger.json', 'w'))
print('ledger total CPU s', round(sum(L.values()), 1))
```

</details>
