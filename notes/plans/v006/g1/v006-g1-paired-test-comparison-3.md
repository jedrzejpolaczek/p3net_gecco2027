# v006 G1: porównanie testów dla A1, część 3

Data: 2026-11-23. Status: **wszystko [otwarte]**, nic nie wdrożono. Dokańcza `v006-g1-paired-test-comparison-2.md` (dalej: część 2). Przy rozbieżności obowiązuje ta część.

**WSZYSTKIE WYNIKI SĄ SYNTETYCZNE** (model kopuły normalnej, `mech.csv`, `mech_sim`). Nie czytano instancji docelowych ani rekordów v005. Addendum do fixes-4 nie było wejściem. Jego nagłówek zobaczyłem przy szukaniu tego pliku, żadnej liczby z niego nie użyłem.

**NIESPRAWDZONE:**
- Wartości ρ, udziału remisów i σ na benchmarkach v006.
- Komórki rozmiaru, które nie przekroczyły 0,0638, mają tylko R = 1 000 (warstwy i `mech.csv`: R = 3 000).
- Wpływ estymatora bez składników i = j (T′, §5) na test (B) i na bootstrap. Zmierzono go tylko dla przedziału T-δ i testu normalnego.
- Przejście błędu TOST między s = 0,85 a 0,90 oraz zakres s od 0,90 do 0,924.
- Treść źródeł z części 2 §5. Wszystkie nadal **wymagają PDF-u**.

## 1. Wynik

1. **Reguła po zmianie kroku 1 wybiera (B), studentyzowany test permutacyjny.** Obie procedury przechodzą próg 0,060. (A) ma minimalną moc o 0,002 większą, a przy różnicy ≤ 0,02 krok 3 wybiera (B).
2. **Reguła bez zmiany kroku 1 nie wybiera niczego.** To wynik z części 2 i dokończenie siatki go nie zmienia.
3. **Wybór (B) zależy od progu ustalonego po obejrzeniu danych.** Maksimum (B) w kontroli to 0,0577, czyli o 1 błąd MC poniżej 0,060. Przy progu 0,05 + 2 błędy MC (0,0544) (B) by odpadło, a wybrane zostałoby (A).
4. **SE = 0 jest rozwiązane w obu procedurach.** Pełne rozdzielenie daje p = 0,0005 zamiast p = 1.
5. **TOST: bootstrap wspólny i przedział T-δ dają prawie to samo.** Szerokość T-δ to średnio 0,98 szerokości bootstrapu. Oba przekraczają dopuszczalny błąd fałszywej równoważności dopiero przy **s = 0,90**.
6. **R2 nie obejmuje tej strefy.** R2 działa od s ≈ 0,924, a zawyżony błąd pojawia się już przy s = 0,90 (§6).
7. **Nowe: δ̂ jest obciążone przy wspólnych seedach.** Przy ρ = 0,95 zawyżenie wynosi 0,005–0,006, czyli 0,5–0,6 SE. Dlatego TOST przy ρ = 0,95 jest bardzo zachowawczy (§5).

## 2. Dokończona siatka i reguła wyboru

**Zakres.** 525 komórek: 400 zgodnych z zadanym udziałem remisów, 100 z remisami poniżej naturalnej podłogi (policzone z faktycznym udziałem) i 25 niemożliwych (δ = 0,10 przy 95% remisów, bo 1 − 0,95² = 0,0975). Dokończone 24 komórki nie przekroczyły 0,0638. SE = 0 nie wystąpiło w żadnym zbiorze siatki.

**Rozmiar przy δ = 0** (175 komórek, R = 1 000, błąd MC 0,0069):

| | Min | Mediana | Maks. | Komórki > 0,0638 |
|---|---|---|---|---|
| (A) T-δ | 0,019 | 0,045 | 0,066 | 3 |
| (B) permutacja studentyzowana | 0,036 | 0,051 | 0,072 | 10 |

Procedura o dokładnym rozmiarze 0,05 przekracza ten próg średnio w 4,97 ze 175 komórek, a w co najmniej jednej z prawdopodobieństwem 0,994 [MÓJ RACHUNEK].

**Odstępstwo O1 (krok 1 reguły) [otwarte].** Krok 1 zmieniono **po obejrzeniu częściowych wyników**.
- Przed: odrzuć procedurę, której rozmiar przekracza 0,05 o więcej niż 2 błędy MC w którejkolwiek komórce.
- Po: każdą komórkę z (A) lub (B) > 0,0638 policz ponownie na nowym seedzie, R = 10 000. Procedura przechodzi, gdy w każdej z nich rozmiar ≤ **0,060**.
- Próg 0,060 to **nasza konwencja, ustalona po obejrzeniu wartości 0,0635** z kontroli R = 4 000 w części 2. Nie ma źródła w literaturze.
- Kroki 2–4 bez zmian.

**Kontrola: 10 komórek, R = 10 000, błąd MC 0,0022, seed `[20261122, 21, 300000 + idx]`.**

| ρ | Remisy (faktyczne) | σ | (A): R = 1 000 → 10 000 | (B): R = 1 000 → 10 000 |
|---|---|---|---|---|
| 0 | 30% | 1,3 | 0,064 → 0,0527 | 0,064 → 0,0531 |
| 0,5 | 10% | 1,3 | 0,060 → 0,0420 | 0,066 → 0,0443 |
| 0,5 | 30% | 1 | 0,060 → 0,0473 | 0,065 → 0,0493 |
| 0,5 | 95% | 1 | 0,061 → 0,0434 | 0,067 → 0,0496 |
| 0,7 | 30% | 1,3 | 0,066 → 0,0473 | 0,067 → 0,0516 |
| 0,85 | 90% | 1,5 | 0,054 → 0,0433 | 0,069 → 0,0524 |
| 0,95 | 13% (cel 0) | 1 | 0,049 → 0,0335 | 0,065 → 0,0498 |
| 0,95 | 12% (cel 0) | 2 | 0,057 → 0,0469 | 0,066 → **0,0577** |
| 0,95 | 12% (cel 10) | 2 | 0,064 → 0,0444 | 0,072 → 0,0531 |
| 0,95 | 30% | 2 | 0,056 → 0,0438 | 0,072 → 0,0540 |
| **Maks.** | | | **0,0527** | **0,0577** |

**Oba wyniki reguły:**

| Krok | Bez zmiany (część 2) | Po odstępstwie O1 |
|---|---|---|
| 1 | (A) i (B) odpadają (3 i 10 komórek) | obie przechodzą (0,0527 i 0,0577 ≤ 0,060) |
| 2 | nie dotyczy | min. moc przy δ = 0,04, ρ > 0 (140 komórek, R = 500): (A) **0,242**, (B) 0,240 |
| 3 | nie dotyczy | różnica 0,002 ≤ 0,02, więc **(B)** |
| 4 | **nic nie wybrano** | nie dotyczy |

**Wrażliwość na próg.** Próg 0,060 przepuszcza (B) z zapasem 0,0023, czyli około 1 błędu MC. Przy progu 0,0544 (0,05 + 2 błędy MC dla R = 10 000) (B) odpada w jednej komórce (0,0577), (A) przechodzi i reguła wybiera **(A)**.

**Moc przy δ = 0,04, ρ > 0** (140 komórek): średnia (A) 0,777, (B) 0,785; największa różnica w komórce 0,044 (R = 500, błąd MC ≤ 0,022). Mediana po ρ = 0,5 / 0,7 / 0,85 / 0,95: (A) 0,522 / 0,696 / 0,900 / 0,998, (B) 0,530 / 0,704 / 0,910 / 0,998.

**Warstwy o różnych ρ, σ i remisach** (δ = 0: R = 3 000, błąd MC 0,004; δ = 0,04: R = 1 000):

| Układ warstw | Rozmiar (A) | Rozmiar (B) | Moc (A), δ = 0,04 | Moc (B) |
|---|---|---|---|---|
| H1: różne ρ (0; 0,5; 0,85) | 0,0540 | 0,0563 | 0,296 | 0,302 |
| H2: różne σ (1; 1,3; 2) | 0,0450 | 0,0473 | 0,423 | 0,430 |
| H3: różne remisy (0; 30; 90%) | 0,0453 | 0,0473 | 0,683 | 0,696 |
| H4: różne ρ, σ i remisy | 0,0520 | 0,0540 | 0,360 | 0,367 |
| H5: H4 z δ_k = +0,1 / −0,1 / 0, średnio 0 | 0,0443 | 0,0450 | nie dotyczy | nie dotyczy |

**Zamiany w obrębie seeda na `mech.csv`** (36 krajobrazów × 30 seedów, S = 3 000, błąd MC 0,004):

| Kontrast | (A) | (B) |
|---|---|---|
| NKG–V0 | 0,0377 | 0,0473 |
| NKG–losowy | 0,0447 | 0,0580 |
| NKG–q = 0 | 0,0393 | 0,0423 |

Żadna z tych wartości nie przekracza 0,0638, więc nie było kontroli. Wartość 0,0580 leży minimalnie powyżej własnego progu 2 błędów MC (0,05796). Przy zamianach dane są wymienne, a (B) jest wtedy testem randomizacyjnym o rozmiarze ≤ 0,05, więc to szum MC [MÓJ WNIOSEK].

## 3. Reguła dla SE = 0

- **(A):** SE > 0 jak w A1. SE = 0 i T = 0 daje p = 1. SE = 0 i T ≠ 0 daje p z permutacji samej T w obrębie seeda, B = 1 999, p = (1 + #{|T\*| ≥ |T|}) / 2 000.
- **(B):** reguła z części 2 §2.

| Przypadek | T | p w A1 | p (A) nowe | p (B) |
|---|---|---|---|---|
| Pełne rozdzielenie, 9/9 warstw, n = 60 | 1,000 | 1 | 0,0005 | 0,0005 |
| 1 rozdzielona + 8 zremisowanych (stała miara) | 0,111 | 1 | 0,0005 | 0,0005 |
| 1 rozdzielona + 8 zremisowanych (pary identyczne, różne wartości) | 0,111 | 1 | 0,0005 | 0,0005 |
| 5 rozdzielonych + 4 zremisowane | 0,556 | 1 | 0,0005 | 0,0005 |
| Wszystkie 9 zremisowanych | 0 | 1 | 1 | 1 |
| 4 rozdzielone +, 4 rozdzielone −, 1 zremisowana | 0 | 1 | 1 | 1 |
| K = 1, n = 3, rozdzielenie | 1,000 | 1 | 0,258 | 0,248 |
| K = 1, n = 5, rozdzielenie | 1,000 | 1 | 0,063 | 0,060 |
| K = 1, n = 6, rozdzielenie | 1,000 | 1 | 0,031 | 0,026 |

Dwa zastrzeżenia:
- Przy warstwach rozdzielonych w przeciwnych kierunkach T = 0 i p = 1. To zgodne z H0 (średnie δ = 0), ale test nie wykryje takiej różnicy. Pokazuje ją dopiero raport δ per warstwa.
- Część 2 miała usterkę w `perm_b`: zbiór z T = 0 i SE > 0 w jednej paczce ze zbiorem SE = 0 dostałby zbyt małe p. W części 2 SE = 0 nie wystąpiło, więc wyniki się nie zmieniają. Wersja poprawiona daje te same decyzje w 100 ze 100 zbiorów przy 95% remisów.

## 4. TOST KG vs V0: bootstrap wspólny a T-δ

**Procedura.** 10 warstw, n = 60, m = 0,147, σ = 1. Bootstrap: 90% przedział percentylowy, 4 000 powtórzeń, te same seedy dla obu ramion. T-δ: T ± 1,645·SE. Werdykt dla obu jak w `tests.py:65-66`. R = 150 dla δ < m, R = 500 dla δ = m (błąd MC 0,0097, próg 0,0694). Oba przedziały liczono na tych samych danych. Dla komórek z części 2 dane odtworzono z tego samego seeda, a udział remisów zgadza się co do 10⁻⁹.

**Fałszywa równoważność przy δ = 0,147, bootstrap / T-δ.** Pogrubienie oznacza przekroczenie 0,0694.

| ρ \ s | 0 | 0,3 | 0,5 | 0,7 | 0,8 | 0,85 | **0,9** |
|---|---|---|---|---|---|---|---|
| 0 | 0,048 / 0,050 | 0,042 / 0,040 | 0,058 / 0,052 | 0,038 / 0,044 | 0,068 / 0,068 | 0,058 / 0,056 | **0,070** / 0,068 |
| 0,5 | 0,050 / 0,054 | 0,044 / 0,050 | 0,044 / 0,046 | 0,064 / 0,068 | 0,038 / 0,042 | 0,064 / 0,064 | **0,082 / 0,076** |
| 0,7 | 0,030 / 0,032 | 0,038 / 0,044 | 0,028 / 0,034 | 0,032 / 0,046 | 0,050 / 0,062 | 0,034 / 0,042 | **0,082 / 0,074** |
| 0,85 | 0,010 / 0,024 | 0,012 / 0,026 | 0,018 / 0,028 | 0,032 / 0,046 | 0,046 / 0,056 | 0,066 / 0,060 | **0,086 / 0,086** |
| 0,95 | 0,000 / 0,006 | 0,004 / 0,016 | 0,002 / 0,020 | 0,022 / 0,040 | 0,040 / 0,054 | 0,058 / 0,064 | **0,082 / 0,086** |

Przy s = 0,95 δ = 0,147 jest niemożliwe (granica 0,0975).

**Najmniejsze s z przekroczeniem: 0,90.** Bootstrap przekracza próg przy wszystkich 5 wartościach ρ, a T-δ przy 4 (przy ρ = 0 ma 0,068). Przy s ≤ 0,85 żadna komórka nie przekracza progu. Rozdzielczość siatki nie pozwala wskazać progu między 0,85 a 0,90.

**ρ = 0,95, remisy 30–50%** (R = 2 000, błąd MC 0,0049 przy 0,05):

| s | Fałszywa równoważność, bootstrap | T-δ | Szerokość CI, bootstrap | T-δ |
|---|---|---|---|---|
| 0,3 | 0,0020 | 0,0110 | 0,0333 | 0,0322 |
| 0,4 | 0,0010 | 0,0135 | 0,0333 | 0,0323 |
| 0,5 | 0,0025 | 0,0160 | 0,0340 | 0,0331 |

**P(equivalent) i szerokość CI przy δ = 0, bootstrap / T-δ** (R = 150; w tych wierszach przy δ = 0 i 0,05 P(eq) = 1,000 dla obu):

| ρ | s | P(eq), δ = 0,10 | Szerokość CI, δ = 0 |
|---|---|---|---|
| 0,7 | 0,5 | 0,887 / 0,927 | 0,048 / 0,048 |
| 0,85 | 0,3 | 0,893 / 0,947 | 0,043 / 0,042 |
| 0,85 | 0,5 | 0,980 / 0,980 | 0,037 / 0,036 |
| 0,95 | 0,3 | 0,993 / 1,000 | 0,029 / 0,027 |
| 0,95 | 0,5 | 0,993 / 1,000 | 0,024 / 0,023 |

Stosunek szerokości T-δ do bootstrapu przy δ = 0 (35 komórek): średnio 0,981, zakres 0,942–1,006.

## 5. Obciążenie δ̂ przy wspólnych seedach (diagnostyka spoza zlecenia)

δ̂ z zakresu n² porównań zawiera n porównań wewnątrz par (i = j). Przy wspólnych seedach mają one inną wartość oczekiwaną niż porównania między seedami, więc δ̂ jest obciążone o rząd 1/n. Estymator T′ = (n·T − D)/(n − 1), gdzie D to średni znak wewnątrz par, pomija te składniki.

| ρ | s | δ | Obciążenie T | Obciążenie T′ | Obciążenie T w SE | Fałszywa równ. / P(eq), T ± 1,645·SE | To samo z T′ |
|---|---|---|---|---|---|---|---|
| 0 | 0,3 | 0,147 | +0,0006 | +0,0006 | 0,02 | 0,0535 | 0,0540 |
| 0,5 | 0,3 | 0,147 | +0,0013 | +0,0004 | 0,06 | 0,0395 | 0,0405 |
| 0,85 | 0,3 | 0,147 | +0,0031 | −0,0002 | 0,22 | 0,0270 | 0,0450 |
| 0,95 | 0,3 | 0,147 | +0,0060 | −0,0001 | 0,61 | 0,0135 | 0,0480 |
| 0,95 | 0,5 | 0,147 | +0,0050 | +0,0001 | 0,50 | 0,0125 | 0,0520 |
| 0,95 | 0,3 | 0,10 | +0,0046 | −0,0001 | 0,51 | 0,9980 | 0,9995 |
| 0,95 | 0,9 | 0,147 | −0,0003 | +0,0005 | −0,02 | 0,0735 | 0,0690 |

R = 2 000 na wiersz, 10 warstw.

Wnioski [MÓJ WNIOSEK, syntetyk]:
- Niski błąd TOST przy ρ = 0,95 to skutek obciążenia T od zera, a nie większa precyzja. Po jego usunięciu błąd wraca do ≈ 0,05.
- T′ **nie** naprawia strefy s = 0,90 (0,0690), więc to osobny problem: przy s = 0,90 zostaje około 6 par różniących się na warstwę.
- Obciążenie zawyża raportowany |δ| o ≈ 0,005 przy ρ = 0,95. Przy H0 ten składnik nie podniósł rozmiaru: w komórce ρ = 0,95, σ = 2 test normalny ma 0,0459 z T i 0,0429 z T′ (R = 10 000).

## 6. Raportowanie: R1 + R2 + R5

**Treść [otwarte].** Przy każdym TOST:
- **R1:** s_k per warstwa (mediana, IQR), udział identycznych historii ewaluacji, granica B̄ = średnia po warstwach z (1 − s_k²).
- **R2:** gdy B̄ < m, werdykt brzmi „mechanically equivalent” zamiast „equivalent”.
- **R5:** surowa różnica w ewaluacjach (mediana, IQR, liczba par).

**Luka R2.** R2 działa przy B̄ < 0,147, czyli przy równych warstwach od s ≈ **0,924**. Zawyżony błąd pojawia się już przy **s = 0,90** (bootstrap 0,070–0,086, T-δ 0,068–0,086), gdzie B̄ = 0,19. W strefie około 0,90 ≤ s < 0,924 werdykt „equivalent” pozostaje zwykłym werdyktem, choć jego błąd przekracza nominalny. Dolny koniec strefy leży gdzieś między 0,85 a 0,90.

**Drugie ograniczenie, niezależne od remisów.** Przy ρ = 0,95 i δ = 0,10 P(eq) z bootstrapu wynosi 0,980–1,000 (remisy 0–90%), a CI wyklucza 0 w 100% zbiorów. Werdykt „equivalent” ma pierwszeństwo (`tests.py:65-66`), więc rzeczywisty efekt 0,10 jest raportowany jako równoważność. R5 pokazuje jego wielkość, ale werdyktu nie zmienia.

**Opcje dla luki (bez rozstrzygania):**

| Opcja | Treść | Plus | Minus |
|---|---|---|---|
| L1 | R2 bez zmian; strefa opisana w Limitations, s widoczne z R1 | brak nowej reguły | werdykt w strefie ma zawyżony błąd |
| L2 | Etykieta „mechanically equivalent” także przy B̄ ≤ 0,19 (s ≥ 0,90) | obejmuje strefę | stała z syntetyku, ustalona po obejrzeniu wyników |
| L3 | Werdykt „inconclusive”, gdy w warstwie jest mniej niż ustalona liczba par różnych | wiąże regułę z ilością informacji | liczbę trzeba ustalić i sprawdzić |
| L4 | W strefie inna procedura przedziału, np. dokładna dla par | może przywrócić poziom | niepoliczone, wymaga źródła |

## 7. Rekomendacja [MÓJ WNIOSEK, otwarte]

**A1: (B), studentyzowany test permutacyjny, z regułą SE = 0 z §3; (A) jako zadeklarowana analiza wrażliwości.** To wynik reguły po O1. (B) ma tę samą statystykę co (A), a różnica mocy jest pomijalna. Warunek: autor akceptuje O1 i próg 0,060. Bez O1 reguła nie wybiera niczego, a przy progu 0,0544 wybiera (A).

**TOST: bootstrap wspólny z G1-V19 oraz R1 + R2 + R5; przedział T-δ jako analiza wrażliwości.** Oba przedziały są praktycznie równoważne, więc zmiana procedury niczego nie daje. Przed zamrożeniem autor powinien rozstrzygnąć dwie sprawy: lukę R2 (L1–L4) oraz to, czy raportować T czy T′.

**Trzy najmocniejsze zarzuty recenzenta:**
1. *„Próg 0,060 dobrano tak, by (B) przeszło.”* Ryzyko jest realne: próg ustalono po obejrzeniu 0,0635, a (B) mieści się w nim z zapasem 1 błędu MC. Odpowiedź: O1 jest ujawnione, podano oba wyniki i wynik przy progu 0,0544. (A) jest obok jako analiza wrażliwości.
2. *„Kontrola objęła tylko komórki z przekroczeniem.”* Tak. Pozostałe 165 komórek ma R = 1 000, więc rozmiar rzędu 0,055–0,060 mógł w nich pozostać niewykryty.
3. *„Estymator δ jest obciążony, więc i wnioski o mocy.”* Na syntetyku obciążenie sięga 0,6 SE przy ρ = 0,95, a do mocy przy δ > 0 wchodzi na korzyść testu. Wpływu T′ na moc (B) nie policzono.

## 8. Liczby zmienione względem części 2

| Wielkość | Część 2 | Część 3 |
|---|---|---|
| Komórki siatki policzone | 501 z 525 | 525 z 525 (25 niemożliwych) |
| Komórki rozmiaru | 167 | 175 |
| Oczekiwane fałszywe przekroczenia; P(≥ 1) | 4,75; 0,992 | 4,97; 0,994 |
| Komórki mocy, ρ > 0 | 132 | 140 |
| Średnia moc (A) / (B) | 0,764 / 0,772 | 0,777 / 0,785 |
| Maks. rozmiaru (B) w kontroli | 0,0635 (R = 4 000) | **0,0577** (R = 10 000) |
| Ta sama komórka: ρ = 0,95, σ = 2, remisy 30% | 0,0635 | 0,0540 |
| Maks. rozmiaru (A) w kontroli | 0,0538 (9 komórek) | 0,0527 (10 komórek) |
| Wynik reguły | nic | nic bez O1; **(B)** po O1 |
| Fałszywa równoważność przy s = 0,90 | 0,070–0,082 (2 wartości ρ) | 0,070–0,086 (5 wartości ρ) |
| P(eq) przy 95% remisów | „1,000 dla każdego δ” | **błąd części 2:** 0,947–0,973 przy δ = 0,09 |
| Szerokość CI przy 95% remisów | 0,018–0,035 | 0,007–0,051 (wszystkie ρ i δ) |

## 9. Czego nadal nie policzono

- Rozmiar z R = 10 000 w komórkach, które nie przekroczyły 0,0638.
- T′ w teście (B) i w bootstrapie.
- Błąd TOST między s = 0,85 a 0,90 i między 0,90 a 0,924.
- Opcje L3 i L4.
- Symulacja KG z leniwą dominacją (`mech_sim` jej nie ma).
- Wartości ρ, s i σ na benchmarkach.
- Lektura źródeł, w tym Konietschke i Pauly (2012) oraz Munzel (1999).

## 10. Odtworzenie

Koszt: **615 s ≈ 10,3 CPU-min** z limitu 25 (pilotaż 5 s, dokończenie siatki, warstwy, `mech.csv` i SE = 0: 151 s, kontrola 233 s, TOST 218 s, diagnostyka ≈ 7 s), BLAS na 1 wątku. Kolejność: `python pt3.py pilot`, `s1`, `s3`, `s2`, potem `python pt3_diag.py`, `python pt3_an.py`. Katalog roboczy poza repozytorium musi zawierać `pt2.py`, `mech_sim.py`, `mech.csv` oraz CSV z części 2.

**SHA-256 wejść i wyników (syntetyczne):**

- `mech.csv`: `bf956106d11a7e8915aa0a2ae0cc6d33a7a568589e182828afc48456ec2b4211`
- `pt2.py`: `3cfa09efc382cfd411281b0862e04301024a764e56574665d5c87caa7b667c45`
- `pt2_grid.csv`: `d7e434d509d604de8c51bb64f91dfc0cd1f1646b8478e1e64e7ba986ccf8cd7d`
- `pt2_tost.csv`: `a7b1d30e3716ea10a50da2b449b88bb220a18849e1086982fa436c9e2ed14e48`
- `pt3_grid_rest.csv`: `ebb8f2f7dc5c0ad0025cc8d770de9583a6c6edc20e72189b07b3c5396caf9008`
- `pt3_het.csv`: `9d95845efb3aa4441242f8071d0327310faa86c0d433558cfa92cc9a28172491`
- `pt3_mech.csv`: `86c7222c2752a42f1ae0005d8c3f2320fbd9e0329dbd92a193668e5bec0d8b5a`
- `pt3_edge.csv`: `d28cc3209e49035acf6145bf0eb0f18c8cd9debbc1fcc304bc2729c08128b4c1`
- `pt3_recheck.csv`: `6d92c8cc6df1660e67ca806c0afee4bc4872a9fbc2389882f1c4872b64c53eac`
- `pt3_tost.csv`: `c35c01affddde4dac9ba11c6050c5b093b011cd20edfa3e8777ac7442eb7ebf1`
- `pt3_diag.csv`: `4568da529a6a918069a0d0337674edbdb008384b4356ce9d7d02f5946343394c`

<details><summary>pt3.py</summary>

```python
"""A1 comparison, part 3. SYNTHETIC ONLY. Seed 20261122. Imports pt2.py (part 2) unchanged; part-2 CSVs are read-only.
Usage: pt3.py pilot | s1 | s3 | s2.  CPU of all pt3 processes is summed in pt3_ledger.json; hard limit 1500 s.
s1: 24 missing grid cells, heterogeneous strata, mech.csv swaps, SE = 0 cases. s3: recheck of cells > .0638. s2: TOST."""
import atexit
import json
import os
import sys
import time

import numpy as np
import pandas as pd
from scipy.stats import rankdata

import pt2 as P

sys.stdout.reconfigure(encoding='utf-8')
SEED, ZC, LIMIT, LEDGER = P.SEED, P.ZC, 1500., 'pt3_ledger.json'
THR = .05 + 2 * np.sqrt(.05 * .95 / 1000)
BLOCK = 125


def spent():
    return json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}


def start(stage):
    done = sum(spent().values())
    P.CAP = LIMIT - done
    print(f'[{stage}] spent before {done:.0f} s, process cap {P.CAP:.0f} s', flush=True)

    def close():
        s = spent()
        s[f'{stage}_{int(time.time())}'] = time.process_time()
        json.dump(s, open(LEDGER, 'w'))
    atexit.register(close)


def core(a, b):
    n = a.shape[2]
    Sab = np.sign(b[:, :, None, :] - a[:, :, :, None])
    Saa = np.sign(a[:, :, None, :] - a[:, :, :, None])
    Sbb = np.sign(b[:, :, None, :] - b[:, :, :, None])
    Sba = np.sign(a[:, :, None, :] - b[:, :, :, None])
    W = .5 * (Sab - Saa + Sbb - Sba)
    gv = .5 * ((Saa + Sab).sum(3) - (Sba + Sbb).sum(3))
    psi = (W.sum(3) + gv).astype(np.float64)
    dl = psi.sum(2) / (2 * n * n)
    V = np.maximum((psi ** 2).sum(2) / (n * n) - 4 * n * dl * dl, 0) / (n * (n - 1))
    return W, gv, dl.sum(1), V.sum(1)  # sT = K T, sV = K^2 SE^2


def perm3(g, W, gv, sT, sV, B=P.B_PERM, block=BLOCK, early=True):
    """(B). SE = 0: T = 0 -> p = 1; T != 0 -> z = +-inf. In a permutation: T* = 0 -> z* = 0, T* != 0 -> z* = +-inf."""
    r, k, n = W.shape[:3]
    zero, t0 = sV <= 1e-12, np.abs(sT) < 1e-9
    zo = np.zeros(r)
    zo[~zero] = sT[~zero] / np.sqrt(sV[~zero])
    zo[zero & ~t0] = np.sign(sT[zero & ~t0]) * np.inf
    cnt = np.zeros(r, int)
    cnt[zero & t0] = B
    act = np.where(~(zero & t0))[0]
    done = 0
    while done < B and len(act):
        q = min(block, B - done)
        aT, aV = np.zeros((len(act), q)), np.zeros((len(act), q))
        for s in range(k):
            E = (2 * g.integers(0, 2, (n, q), dtype=np.int8) - 1).astype(np.float32)
            psi = W[act, s] @ E + gv[act, s][:, :, None] * E
            dl = psi.sum(1).astype(np.float64) / (2 * n * n)
            s2 = np.einsum('ijk,ijk->ik', psi, psi).astype(np.float64)
            aT += dl
            aV += np.maximum(s2 / (n * n) - 4 * n * dl * dl, 0) / (n * (n - 1))
        with np.errstate(divide='ignore', invalid='ignore'):
            zs = np.where(aV > 1e-12, aT / np.sqrt(aV), np.where(np.abs(aT) < 1e-9, 0., np.sign(aT) * np.inf))
        cnt[act] += (np.abs(zs) >= np.abs(zo[act])[:, None] * (1 - 1e-9)).sum(1)
        done += q
        if early:
            act = act[cnt[act] < 100]
    return cnt


def perm_t(g, a, b, B=P.B_PERM):
    """(A) when SE = 0 and T != 0: within-seed swaps of T only. a, b: (K, n)."""
    n = a.shape[1]
    r = rankdata(np.concatenate([a, b], 1), axis=1)
    D = np.rint(2 * (r[:, n:] - r[:, :n])).astype(np.float32).ravel()
    S = (2 * g.integers(0, 2, (B, D.size), dtype=np.int8) - 1).astype(np.float32)
    return (1 + int((np.abs(S @ D) >= abs(D.sum()) - .25).sum())) / (B + 1)


def decide(g, a, b):
    W, gv, sT, sV = core(a, b)
    K = a.shape[1]
    T, SE = sT / K, np.sqrt(sV) / K
    zero, t0 = sV <= 1e-12, np.abs(sT) < 1e-9
    z = np.divide(T, SE, out=np.zeros_like(T), where=~zero)
    rA = (~zero) & (np.abs(z) >= ZC)
    for i in np.where(zero & ~t0)[0]:
        rA[i] = perm_t(g, a[i], b[i]) <= .05
    rB = perm3(g, W, gv, sT, sV) <= 99
    return T, rA, rB, int(zero.sum()), int((zero & ~t0).sum())


def run3(key, rho, sg, tau, mu, R, k=P.K, n=P.N, batch=100):
    g = np.random.default_rng([SEED, *key])
    x = np.zeros(4)
    tie = 0.
    s0 = s1 = 0
    for i in range(0, R, batch):
        m = min(batch, R - i)
        a, b = P.gen(g, m, rho, sg, tau, mu, k, n)
        T, rA, rB, u, v = decide(g, a, b)
        x += [rA.sum(), rB.sum(), (rA & (T > 0)).sum(), (rB & (T > 0)).sum()]
        tie += float((a == b).mean()) * m
        s0 += u
        s1 += v
        P.guard()
    return dict(rej_A=x[0] / R, rej_B=x[1] / R, pow_A=x[2] / R, pow_B=x[3] / R, ties_real=tie / R, n_se0=s0, n_se0_Tne0=s1, R=R)


def mech3(q, nm, x, y, S, tag):
    d = pd.read_csv('mech.csv')
    Pv = d.pivot_table(index=['land', 'seed'], columns='arm', values='m')
    g = np.random.default_rng([SEED, tag, q])
    Am, Bm = Pv[x].unstack().values.astype(np.float32), Pv[y].unstack().values.astype(np.float32)
    ra = rb = 0
    for _ in range(S // 100):
        f = g.random((100, 36, 30)) < .5
        a, b = np.where(f, Bm[None], Am[None]), np.where(f, Am[None], Bm[None])
        _, rA, rB, _, _ = decide(g, a, b)
        ra += rA.sum()
        rb += rB.sum()
        P.guard()
    return dict(contrast=nm, S=S, size_A=ra / S, size_B=rb / S)


MECH = (('NKG-V0', 'NKG_true', 'V0'), ('NKG-losowy', 'NKG_true', 'NKG_rand'), ('NKG-q0', 'NKG_true', 'NKG_q0'))


def edge():
    g = np.random.default_rng([SEED, 81])
    sep = lambda n, sgn=1: (np.arange(1, n + 1.), np.arange(1, n + 1.) + n) if sgn > 0 else (np.arange(1, n + 1.) + n, np.arange(1, n + 1.))
    tie = lambda n: (np.arange(1, n + 1.), np.arange(1, n + 1.))
    con = lambda n: (np.ones(n), np.ones(n))
    cases = [('pełne rozdzielenie, 9/9 warstw, n = 60', [sep(60)] * 9),
             ('1 warstwa rozdzielona + 8 zremisowanych (stała miara)', [sep(60)] + [con(60)] * 8),
             ('1 rozdzielona + 8 zremisowanych (pary identyczne, różne wartości)', [sep(60)] + [tie(60)] * 8),
             ('5 rozdzielonych + 4 zremisowane', [sep(60)] * 5 + [tie(60)] * 4),
             ('wszystkie 9 zremisowanych', [tie(60)] * 9),
             ('4 rozdzielone +, 4 rozdzielone −, 1 zremisowana', [sep(60)] * 4 + [sep(60, -1)] * 4 + [tie(60)]),
             ('K = 1, n = 3, rozdzielenie', [sep(3)]), ('K = 1, n = 5, rozdzielenie', [sep(5)]), ('K = 1, n = 6, rozdzielenie', [sep(6)])]
    rows = []
    for nm, c in cases:
        a = np.array([x[0] for x in c], np.float32)[None]
        b = np.array([x[1] for x in c], np.float32)[None]
        W, gv, sT, sV = core(a, b)
        K = a.shape[1]
        zero, t0 = sV[0] <= 1e-12, abs(sT[0]) < 1e-9
        pA = 1. if t0 else (perm_t(g, a[0], b[0]) if zero else np.nan)
        cnt = perm3(g, W, gv, sT, sV, early=False)[0]
        rows.append(dict(case=nm, T=sT[0] / K, SE=np.sqrt(sV[0]) / K, p_A1_old=1. if zero else np.nan, p_A_new=pA, p_B=(1 + cnt) / 2000 if not (zero and t0) else 1.))
    pd.DataFrame(rows).to_csv('pt3_edge.csv', index=False)
    print(pd.DataFrame(rows).round(5).to_string(index=False), flush=True)


TCELLS = [(r, t, d) for r in P.RHOS for t in P.TIES for d in (0, .05, .10, .147)] + [(r, .95, .09) for r in P.RHOS]


def tost_cell(key, r, t, d, R, boot=True, m=.147):
    tau, mu, st, _ = P.calib(r, 1, t, d)
    q = dict(rho=r, ties=t, delta=d, status=st, bound=1 - t * t)
    if tau is None:
        return q
    g = np.random.default_rng([SEED, *key])
    x, y = np.zeros(3), np.zeros(3)
    tie = 0.
    nb = R // 50
    for _ in range(nb):
        a, b = P.gen(g, 50, r, 1, tau, mu, 10, P.N)
        if boot:
            x += P.boot_joint(g, a, b, m).sum(0)
        else:
            g.integers(0, P.N, (4000, 10, P.N))  # advances the stream exactly as part 2 did
        T, SE, _, _ = P.t_delta(a, b)
        lo, hi = T - 1.645 * SE, T + 1.645 * SE
        y += [(hi - lo).sum(), ((-m < lo) & (hi < m)).sum(), ((lo > 0) | (hi < 0)).sum()]
        tie += float((a == b).mean()) / nb
        P.guard()
    q.update(R=R, ties_real=tie, width_td=y[0] / R, p_eq_td=y[1] / R, p_diff_td=y[2] / R)
    if boot:
        q.update(width=x[0] / R, p_eq=x[1] / R, p_diff=x[2] / R)
    return q


def s1():
    rows = []
    cells = P.grid_cells()
    for i in range(501, len(cells)):
        c = cells[i]
        tau, mu, st, t0 = P.calib(c['rho'], c['sigma'], c['ties'], c['delta'])
        q = dict(idx=i, **c, status=st, tau=tau, mu=mu, nat_ties=t0)
        if tau is not None:
            R = {0: 1000, .04: 500, .10: 100}[c['delta']]
            q.update(run3((21, i), c['rho'], c['sigma'], tau, mu, R))
        rows.append(q)
        pd.DataFrame(rows).to_csv('pt3_grid_rest.csv', index=False)
    print('grid rest done, CPU', round(time.process_time()), flush=True)
    het = []
    for j, h in enumerate(P.HET):
        for d, R in ((0, 3000), (.04, 1000)):
            p = P.het_params(h, d)
            het.append(dict(design=h, delta=d, statuses=';'.join(sorted(set(p[4]))), **run3((21, 20000 + 10 * j + (d > 0)), p[0], p[1], p[2], p[3], R)))
            pd.DataFrame(het).to_csv('pt3_het.csv', index=False)
    p = P.het_params('H4 all', .10, [1, -1, 0] * 3)
    het.append(dict(design='H5 opposite signs', delta=0, statuses=';'.join(sorted(set(p[4]))), **run3((21, 20100), p[0], p[1], p[2], p[3], 3000)))
    pd.DataFrame(het).to_csv('pt3_het.csv', index=False)
    print('het done, CPU', round(time.process_time()), flush=True)
    pd.DataFrame([mech3(q, *c, 3000, 31) for q, c in enumerate(MECH)]).to_csv('pt3_mech.csv', index=False)
    print('mech done, CPU', round(time.process_time()), flush=True)
    edge()


def flagged():
    d = pd.concat([pd.read_csv('pt2_grid.csv'), pd.read_csv('pt3_grid_rest.csv')])
    h = d[(d.delta == 0) & d.R.notna()]
    return h[(h.rej_A > THR) | (h.rej_B > THR)]


def s3():
    f = flagged()
    het = pd.read_csv('pt3_het.csv')
    hh = het[(het.delta == 0) & ((het.rej_A > THR) | (het.rej_B > THR))]
    mm = pd.read_csv('pt3_mech.csv')
    mf = mm[(mm.size_A > THR) | (mm.size_B > THR)]
    print('flagged grid', len(f), 'het', len(hh), 'mech', len(mf), flush=True)
    rows = []
    for _, c in f.iterrows():
        o = run3((21, 300000 + int(c.idx)), c.rho, c.sigma, c.tau, c.mu, 10000)
        rows.append(dict(where='grid', idx=int(c.idx), rho=c.rho, ties=c.ties, sigma=c.sigma, first_A=c.rej_A, first_B=c.rej_B, A=o['rej_A'], B=o['rej_B'], ties_real=o['ties_real'], n_se0=o['n_se0'], R=10000))
        pd.DataFrame(rows).to_csv('pt3_recheck.csv', index=False)
        print(len(rows), 'CPU', round(time.process_time()), flush=True)
    names = list(P.HET)
    for _, c in hh.iterrows():
        if c.design in names:
            p = P.het_params(c.design, 0)
            key = 310000 + names.index(c.design)
        else:
            p = P.het_params('H4 all', .10, [1, -1, 0] * 3)
            key = 310099
        o = run3((21, key), p[0], p[1], p[2], p[3], 10000)
        rows.append(dict(where=c.design, first_A=c.rej_A, first_B=c.rej_B, A=o['rej_A'], B=o['rej_B'], ties_real=o['ties_real'], n_se0=o['n_se0'], R=10000))
        pd.DataFrame(rows).to_csv('pt3_recheck.csv', index=False)
    for _, c in mf.iterrows():
        q = [x[0] for x in MECH].index(c.contrast)
        o = mech3(q, *MECH[q], 10000, 71)
        rows.append(dict(where='mech ' + c.contrast, first_A=c.size_A, first_B=c.size_B, A=o['size_A'], B=o['size_B'], R=10000))
        pd.DataFrame(rows).to_csv('pt3_recheck.csv', index=False)
    print('recheck done, CPU', round(time.process_time()), flush=True)


def s2():
    old = pd.read_csv('pt2_tost.csv')
    rows = []
    for i, (r, t, d) in enumerate(TCELLS):
        Rt = 500 if d == .147 else 150
        if i < len(old):
            q = tost_cell((41, i), r, t, d, Rt, boot=False)
            o = old.iloc[i]
            if 'R' in q:
                assert abs(q['ties_real'] - o.ties_real) < 1e-9, (i, q['ties_real'], o.ties_real)
                q.update(width=o.width, p_eq=o.p_eq, p_diff=o.p_diff)
            q['source'] = 'part2 data replayed'
        else:
            q = tost_cell((41, i), r, t, d, Rt)
            q['source'] = 'new'
        q['kind'] = 'grid'
        rows.append(q)
        pd.DataFrame(rows).to_csv('pt3_tost.csv', index=False)
    print('TOST grid done, CPU', round(time.process_time()), flush=True)
    extra = [(.95, s, 2000) for s in (.3, .4, .5)] + [(r, s, 500) for r in P.RHOS for s in (.8, .85)]
    for j, (r, s, R) in enumerate(extra):
        q = tost_cell((61, j), r, s, .147, R)
        q.update(kind='focus' if R == 2000 else 'fine s', source='new')
        rows.append(q)
        pd.DataFrame(rows).to_csv('pt3_tost.csv', index=False)
    print('S2 DONE, CPU', round(time.process_time()), flush=True)


def pilot():
    g = np.random.default_rng([SEED, 91])
    a, b = P.gen(g, 100, .7, 1, *P.calib(.7, 1, .95, 0)[:2])
    T, SE, _, S = P.t_delta(a, b)
    W, gv, sT, sV = core(a, b)
    print('T, SE equal to part 2 routine:', bool(np.allclose(sT / 9, T) and np.allclose(np.sqrt(sV) / 9, SE, atol=1e-7)))
    c1 = P.perm_b(np.random.default_rng(5), a, b, T, SE, S, early=False)
    c2 = perm3(np.random.default_rng(5), W, gv, sT, sV, block=250, early=False)
    print('part-2 vs fixed permutation (95 % ties, 100 datasets, same swaps): equal decisions', int(((c1 <= 99) == (c2 <= 99)).sum()), '/ 100; max count difference', int(np.abs(c1 - c2).max()))
    t = time.process_time()
    tau, mu = P.calib(.7, 1.3, .3, 0)[:2]
    run3((92,), .7, 1.3, tau, mu, 100)
    h0 = (time.process_time() - t) / 100
    t = time.process_time()
    tau, mu = P.calib(.85, 1, .1, .04)[:2]
    run3((93,), .85, 1, tau, mu, 50, batch=50)
    h1 = (time.process_time() - t) / 50
    t = time.process_time()
    tost_cell((94,), .85, .5, .147, 50)
    tb = (time.process_time() - t) / 50
    t = time.process_time()
    tost_cell((95,), .5, .3, .05, 50, boot=False)
    tr = (time.process_time() - t) / 50
    print(f'rates, CPU-ms per dataset: H0 {h0 * 1e3:.2f}, H1 {h1 * 1e3:.2f}, TOST+boot {tb * 1e3:.2f}, TOST replay {tr * 1e3:.2f}')
    cells = P.grid_cells()[501:]
    gr = sum({0: 1000 * h0, .04: 500 * h1, .10: 100 * h1}[c['delta']] for c in cells if not (c['delta'] == .10 and c['ties'] >= .95))
    het = 15000 * h0 + 4000 * h1
    me = 9000 * h0
    rec = 12 * 10000 * h0
    new = sum((500 if d == .147 else 150) for i, (r, t_, d) in enumerate(TCELLS) if i >= 68 and d < 1 - t_ * t_)
    old = sum((500 if d == .147 else 150) for i, (r, t_, d) in enumerate(TCELLS) if i < 68 and d < 1 - t_ * t_)
    foc = 3 * 2000 + 10 * 500
    est = dict(grid_rest=gr, het=het, mech=me, recheck_12_cells=rec, tost_new=new * tb, tost_replay=old * tr, tost_focus=foc * tb)
    so_far = sum(spent().values()) + time.process_time()
    print({k: round(v) for k, v in est.items()})
    print(f'forecast {sum(est.values()):.0f} s + spent {so_far:.0f} s = {sum(est.values()) + so_far:.0f} s of {LIMIT:.0f} s ({(sum(est.values()) + so_far) / 60:.1f} CPU-min)')


if __name__ == '__main__':
    start(sys.argv[1])
    {'pilot': pilot, 's1': s1, 's2': s2, 's3': s3}[sys.argv[1]]()
```

</details>

<details><summary>pt3_diag.py</summary>

```python
"""Diagnostic, SYNTHETIC: does the i = j (within-pair) term of Cliff's delta bias T when arms share the seed?
T' = (n T - D) / (n - 1), D = mean within-pair sign (off-diagonal estimator, unbiased for the population delta). Not part of the author's rule."""
import sys

import numpy as np
import pandas as pd

import pt2 as P
import pt3

sys.stdout.reconfigure(encoding='utf-8')
pt3.start('diag')
m, n = .147, P.N
rows = []
for j, (r, t, d) in enumerate(((0, .3, .147), (.5, .3, .147), (.85, .3, .147), (.95, .3, .147), (.95, .5, .147), (.95, .3, .10), (.95, .9, .147))):
    tau, mu, _, _ = P.calib(r, 1, t, d)
    g = np.random.default_rng([P.SEED, 101, j])
    Ts, Tu, SEs = [], [], []
    for _ in range(40):
        a, b = P.gen(g, 50, r, 1, tau, mu, 10, n)
        T, SE, _, _ = P.t_delta(a, b)
        D = np.sign(b - a).astype(np.float64).mean((1, 2))
        Ts.append(T); Tu.append((n * T - D) / (n - 1)); SEs.append(SE)
        P.guard()
    T, U, SE = map(np.concatenate, (Ts, Tu, SEs))
    eq = lambda x: np.mean((-m < x - 1.645 * SE) & (x + 1.645 * SE < m))
    rows.append(dict(rho=r, ties=t, delta=d, R=len(T), mean_T=T.mean(), bias_T=T.mean() - d, mean_Tprime=U.mean(), bias_Tprime=U.mean() - d,
                     sd_T=T.std(ddof=1), mean_SE=SE.mean(), bias_in_SE=(T.mean() - d) / SE.mean(), p_eq_T=eq(T), p_eq_Tprime=eq(U)))
x = pd.DataFrame(rows)
x.to_csv('pt3_diag.csv', index=False)
print(x.round(4).to_string(index=False))
c = pd.concat([pd.read_csv('pt2_grid.csv'), pd.read_csv('pt3_grid_rest.csv')])
c = c[c.idx == 432].iloc[0]
g = np.random.default_rng([P.SEED, 102])
rt = ru = 0
for _ in range(100):
    a, b = P.gen(g, 100, c.rho, c.sigma, c.tau, c.mu)
    T, SE, _, _ = P.t_delta(a, b)
    D = np.sign(b - a).astype(np.float64).mean((1, 2))
    U = (n * T - D) / (n - 1)
    rt += (np.abs(T / SE) >= P.ZC).sum(); ru += (np.abs(U / SE) >= P.ZC).sum()
    P.guard()
print('cell 432 (rho .95, sigma 2, delta 0), 10000 datasets: size of normal test with T %.4f, with T-prime %.4f' % (rt / 1e4, ru / 1e4))
t = pd.read_csv('pt3_tost.csv')
print(t[(t.kind == 'grid') & (t.delta == .10) & (t.rho >= .85) & (t.ties <= .5)][['rho', 'ties', 'p_eq', 'p_diff', 'p_eq_td', 'p_diff_td']].round(3).to_string(index=False))
```

</details>

<details><summary>pt3_an.py</summary>

```python
import json, sys
import numpy as np, pandas as pd
from scipy.stats import binom
sys.stdout.reconfigure(encoding='utf-8')
pd.set_option('display.width', 260); pd.set_option('display.max_rows', 500); pd.set_option('display.max_columns', 40)
L = json.load(open('pt3_ledger.json')); print('ledger', {k.rsplit('_', 1)[0]: round(v) for k, v in L.items()}, 'total', round(sum(L.values())), 's =', round(sum(L.values()) / 60, 1), 'min')
THR = .05 + 2 * np.sqrt(.05 * .95 / 1000)
old, rest = pd.read_csv('pt2_grid.csv'), pd.read_csv('pt3_grid_rest.csv')
d = pd.concat([old, rest]); print('cells', len(d), d.status.value_counts().to_dict(), 'rest', rest.status.value_counts().to_dict(), 'se0', d.n_se0.sum())
r = d[d.R.notna()]; h = r[r.delta == 0]
print('rest flagged:'); x = rest[(rest.delta == 0)]; print(x[['idx', 'rho', 'ties', 'sigma', 'status', 'ties_real', 'rej_A', 'rej_B']].round(4).to_string(index=False))
for p in 'AB':
    print(p, 'H0 n', len(h), 'min/med/max', h[f'rej_{p}'].min(), h[f'rej_{p}'].median(), h[f'rej_{p}'].max(), 'over .0638:', int((h[f'rej_{p}'] > THR).sum()))
pf = binom.sf(int(np.floor(THR * 1000)), 1000, .05); print('chance per cell', round(pf, 4), 'expected', round(len(h) * pf, 2), 'P>=1', round(1 - (1 - pf) ** len(h), 3))
c = pd.read_csv('pt3_recheck.csv'); print(c.round(4).to_string(index=False))
print('recheck max A', c.A.max(), 'B', c.B.max(), 'A>.06', int((c.A > .06).sum()), 'B>.06', int((c.B > .06).sum()), 'MC SE .0022; A>.05+2SE', int((c.A > .05436).sum()), 'B', int((c.B > .05436).sum()), 'n', len(c))
p = r[(r.delta == .04) & (r.rho > 0)]; print('power cells', len(p))
for q in 'AB':
    i = p[f'pow_{q}'].idxmin() if p.index.is_unique else None
    v = p.reset_index(drop=True); i = v[f'pow_{q}'].idxmin(); print(q, 'min', v.loc[i, f'pow_{q}'], v.loc[i, ['rho', 'ties', 'sigma', 'ties_real']].to_dict(), 'mean', round(v[f'pow_{q}'].mean(), 4))
print('max |A-B|', (p.pow_A - p.pow_B).abs().max())
print(r[r.delta == .04].groupby('rho')[['pow_A', 'pow_B']].median().round(3).to_string())
print('impossible', d[d.status == 'delta_impossible'].groupby(['ties', 'delta']).size().to_dict(), 'below floor', (d.status == 'ties_below_floor').sum())
print(pd.read_csv('pt3_het.csv').drop(columns=['statuses']).round(4).to_string(index=False))
print(pd.read_csv('pt3_mech.csv').round(4).to_string(index=False))
print(pd.read_csv('pt3_edge.csv').round(5).to_string(index=False))
t = pd.read_csv('pt3_tost.csv'); print(t.groupby(['kind', 'source']).size().to_dict(), t.status.value_counts().to_dict())
g = t[t.kind == 'grid']
for de in (0, .05, .10, .147, .09):
    for col in ('p_eq', 'p_eq_td'):
        print(col, 'delta', de); print(g[g.delta == de].pivot(index='rho', columns='ties', values=col).round(3).to_string())
for col in ('width', 'width_td'):
    print(col, 'delta 0'); print(g[g.delta == 0].pivot(index='rho', columns='ties', values=col).round(3).to_string())
print('FOCUS/FINE (delta .147)'); print(t[t.kind != 'grid'][['kind', 'rho', 'ties', 'R', 'ties_real', 'p_eq', 'p_eq_td', 'width', 'width_td']].round(4).to_string(index=False))
m = t[(t.delta == .147) & t.R.notna()].copy(); m['thr'] = .05 + 2 * np.sqrt(.05 * .95 / m.R)
for col in ('p_eq', 'p_eq_td'):
    f = m[m[col] > m.thr]
    print(col, 'exceed', f[['rho', 'ties', 'R', col, 'thr']].round(4).values.tolist())
    print(' smallest s by rho', f.groupby('rho').ties.min().to_dict(), 'overall', f.ties.min() if len(f) else None)
    print(' max at ties<=.7', m[m.ties <= .7][col].max(), 'max overall', m[col].max())
print('mean width ratio td/boot (delta 0)', (g[g.delta == 0].width_td / g[g.delta == 0].width).describe().round(3).to_dict())
print('bound<m rows run:', t[(t.bound < .147) & t.R.notna()][['rho', 'ties', 'delta', 'p_eq', 'p_eq_td', 'width', 'width_td']].round(3).to_string(index=False))
```

</details>
