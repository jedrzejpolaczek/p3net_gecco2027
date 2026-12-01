# v006 — prerejestracja (SZKIELET, niezatwierdzona)

**Status:** szkielet z 2026-11-30 (na polecenie autora). Treść decyzji pozostaje w kartach i rejestrze; tu są odwołania do ID.
Pola **[do uzupełnienia]** czekają na wynik pomiaru, **[otwarte]** na decyzję autora. Zamrożenie: hash G6a (kod, procedury, siatki,
reguły, analizy, cele NB201, logi EX2 / EX4) i hash G6b (bazy, q\*, q_r\*, cele II-Plus) wg R2-D4. Przed zamrożeniem: przegląd karta ↔ kod ↔
prerejestracja (Z-2). Zmiany po hashu = odstępstwa w §12.

## 1. Pytania badawcze

| # | Pytanie | Rola | Źródło |
|---|---|---|---|
| Q8 (H1′) | Czy P3-eLyMPuS z grafem zależności przeniesionym z innych instancji (KG) potrzebuje mniej ewaluacji do celu niż V0? | potwierdzająca | D-G14, R2-D1, A1 |
| Q9 (H2′) | Czy decyduje treść grafu: KG vs KG-losowy (gęstość z q_r\*)? | potwierdzająca, tylko po odrzuceniu H1′ na korzyść KG | D-G14, R2-D20a, R2-D20b |
| Q10 | KG vs V0: równoważność przy horyzoncie 100 (TOST) | osobne pytanie, nie w rodzinie H1′ / H2′ | TOST, M1 |
| Q11 | Wyjaśnienia: V0-v005-order, słaba, zła, oracle, KG-f1, KG-f2, KG vs MO-LS, efekt per rodzina, krzywe P4, porównanie z P3 (HV / IGD+) | eksploracyjne, opisowe | D-G14 (tabela „eksploracyjnie”), S18, S22 |
| Q12 (Q-3) | P3Net-gate-q vs P3Net-gate v005, P3Net, kanoniczne P3 | eksploracyjne (domknięcie obietnicy v005) | Q-1, R12-B, S19 |
| Q13 | N-5: baseline'y na NAS-HPO-Bench-II-Plus | opisowe | R7-B, A8-II |

Nie stawiamy progów „zaliczone / niezaliczone”. Raportujemy każdy wynik, także negatywny.

## 2. Ramiona, przestrzenie, budżety

- Ramiona i przestrzenie: karta grafu §2 (V0, V0-v005-order, KG, KG-losowy, słaba, zła, oracle-KG, MO-LS); macierz ramię × przestrzeń W-C6;
  KG-f1, KG-f2 tylko NB201 cifar10-valid (S22). Runy główne: 4 620 + 120 eksploracyjnych = 4 740 [RACHUNEK: rejestr R4 S22].
- Budżet b = 350; wyniki przy 50 / 100 / 200 z prefiksu (G1-V3). N-5: 2 400 runów (b = 50 / 100 / 200 / 350; GP 50 / 100). Q-3: 120 (II-Plus) i 1 080
  (9 przestrzeni). EX1: 7 200. EX2 / EX4 / EX5 / EX6: 150 / 150 / 160 / 42 (A11a).
- **Przewaga informacyjna:** KG dostaje graf zależności (na II-Plus także krawędź momentum–optymalizator z definicji); wykazana jako założenie KG
  w karcie i w C-V08 (CLAUDE.md §3).

## 3. Seedy

| Zbiór | Seedy | Źródło |
|---|---|---|
| ramiona toru G | 122–181 | G1-V11 |
| selekcja q\*, q_r\* | 1–30 | R2-D13 |
| pilotaże EX2 / EX3 · EX4 · EX5 · EX6 | 31–45 · 46–60 · 31–40 · 31–32 | R5-A, A11a |
| EX6′ (R13-O): przed G6a, baza sztuczna, q = 30, tylko czas i awarie | 31–32 | R13-O, A11a |
| krzywe P4 | 122–151 | R2-D13 |
| cele NB201 (kanoniczne P3) | 182–211 | A8-I; policzone 2026-11-30, commit `3568b9627` |
| N-5, Q-3 (II-Plus) | 62–91 (nowe runy) | A8-II |
| Q-3 na 9 przestrzeniach v005 | 62–91 (jawny wyjątek) | S19 |
| R3-Q3 (koszt) | 31–33 | R3-Q3 |
| rekordy v005 (porównania) | 62–91, kod `c674c91e` (wcześniej obejrzane) | P11, A8-II |
| konteksty: JAHS · NHB · oracle II-Plus | 6061 · 6062 · 6063 | §13.22, §13.23 |
| bootstrap TOST · permutacja testu (B) · D-G4c · S15 / S21 | `20261122`, stałe z karty i skryptów | R2-D13, A1, §13.22, helper-spec |

## 4. Miary i cele

- Miara główna D-G12: średnia trzech budżetów do celu (@100 / @200 / @350); do testów (B) i TOST idzie suma całkowita (R8-A); brak celu = 351.
- Wskaźnik na przestrzeń (R6-B): HV (JAHS, II-Plus), IGD+ (pozostałe). Cele: D-G13, D-G13a; NB201 [policzone]: `targets__NB201_sources.json`, sha256
  celów `587a7a7f…bf4cb`. Cele z rekordów v005 (S16): [do uzupełnienia]. Cele II-Plus (z N-5): po G6a, w hashu G6b.
- Wrażliwość: kary PAR2 / PAR10 (D-G12, R3-PAR); Y (R2-D10): [do uzupełnienia po EX3].

## 5. Hipotezy, testy, interpretacja

- Test (B): studentyzowana permutacja na K = 10 warstwach (przestrzeniach), n = 60 par (seedów), dwustronny, α = 0,05 (A1). Nie piszemy, że kontroluje
  FWER na poziomie 0,05 we wszystkich układach (A1). Rozmiar testu w jednym układzie syntetycznym (S21): 0,048 [0,0439; 0,0524] (R8-F).
- Moc: MDE H1′ z modelu trzech celów (S15): `g6a/v006-g6a-helper-jobs-spec.md` §5 (δ 0,030–0,100, w ewaluacjach: różnica median i średnich, R8-G);
  s, τ = założenia. EX4: klasa mocy [do uzupełnienia].
- Interpretacja wszystkich kombinacji: karta grafu §9 (tabela H1′ × H2′); szablony TOST i M1: rejestr TOST, M1. EX4 „moc < 0,8” → prefiks
  „Eksploracyjnie:” (EX4).
- Margines TOST 0,147 = konwencja (Romano), przełożony na surową różnicę median (TOST, R2-D10); 0,33 tylko w suplemencie.

## 6. Baza wiedzy i parametry metody (θ, q)

- Siła pary D-G3; filtr szumu: c = kwantyl 0,99 (R11-A, R11-G), **c własne na każdym źródle** (R13-N, R13-P), σ jak D-G4c; konteksty R11-B / R11-H; źródła D-G10; reguła grafu D-G5, D-G7.
- **Etap G6.5 (R13-K):** po hashu G6a tylko obliczenia: A5 → n, treningi G1-15 → baza NHB, bazy JAHS i FCNet, składanie baz, EX1, cele II-Plus; kod, reguły i listy zamrożone w G6a, wyniki w hashu G6b.
- Dane w hashu G6a: c i σ z NB201 [do uzupełnienia po jobie bazy]; D-G4c (nowa reguła R11-C) [do uzupełnienia]; zestawienie dawnej reguły w §9.
- Selekcja q\* i q_r\*: D-G8 (EX1, foldy zagnieżdżone, remis → mniejsze q); NB201 → NHB / II-Plus: `transfer_q` (A3). [q\* i q_r\* w hashu G6b]
- Walidacja filtra B (D-G15, D-G15a) i leave-one-source-out (D-G16): po EX1, przed G6b, opisowo, bez stopu; interpretacja zapisana w G6a [do uzupełnienia].
- Kodowanie par przez autora i M. Przewoźniczka, kappa przed dyskusją (G1-V16): nie zmienia baz, q, ramion ani hipotez.

## 7. Plan analiz → skrypt → plik (skrypty sprawdzone na pilotażu, Z-4)

| Analiza | Skrypt | Wyjście | Status |
|---|---|---|---|
| H1′, H2′ (test B), TOST, M1, EX4 | S13 (G6a) | [do uzupełnienia] | [do uzupełnienia] |
| Y, strefy A10, moc (EX2–EX4) | S7–S9 | raporty zamknięte do G6b (logi) | [do uzupełnienia] |
| f2 NB201 cifar100 ↔ ImageNet16-120 | S10 (R2-D18) | [do uzupełnienia] | [do uzupełnienia] |
| cele z v005 | S11 | [do uzupełnienia] | [do uzupełnienia] |
| D-G15, D-G16, kappa | S16 | [do uzupełnienia] | [do uzupełnienia] |
| N-4, EX6, R3-Q3 (koszt) | S15 | [do uzupełnienia] | [do uzupełnienia] |
| równoważne komórki II-Plus (S23-A+) | S17 (po G7) | [do uzupełnienia] | [do uzupełnienia] |
| Q-3 (Q-4), N-5 | [do uzupełnienia] | [do uzupełnienia] | [do uzupełnienia] |

## 8. Pomiary projektowe przed G6a (ujawnienie, nie P11)

1. Kalibracja n i c na NB201 cifar100 i ImageNet16-120 (777 / 888): zatrzymana (R9-B, `n_kal = None`); diagnoza (runda 41); reguły zmienione R11 = odstępstwo
   po obejrzeniu wyniku źródeł.
2. D-G4c (syntetyk): dawna reguła n = 8 / 16 / 32 (przeszły), nowa reguła R11-C [do uzupełnienia].
3. S15 / S21 (syntetyk); awaria systemu podczas pierwszego runu S15 / S21 (powtórzony od zera).
4. Cele NB201 (60 runów, 2026-11-30).
5. EX2 / EX3 / EX4 (NB201, zamknięte logi): [do uzupełnienia].
6. EX6′ (R13-O; ramiona na JAHS przed G6a, baza sztuczna, raport 4 pola): [do uzupełnienia]. Smoke adaptera JAHS / II-Plus bez ramienia: [do uzupełnienia]. ~~Pilotaż GPU A5 (8 treningów, tylko czas): [do uzupełnienia].~~ → A5 w G6.5, po G6a (R13-K): opis procedury n w §6, nie w tej sekcji. N-4 (II-Plus, koszt): [do uzupełnienia]. R3-Q3: [do uzupełnienia].
7. S23: odczyt kolumn `cellcode_*` II-Plus (siódme ujawnione spojrzenie; lista w karcie N-1) i decyzja A+.

## 9. Lista ujawnień (zebrana z R4–R12; każda pozycja → tekst)

- **Projekt analizy i dane:** P11 (G1-T6; rekordy v005, pomiary G0 L1–L6), „b ≤ 100” z Q7 v005 (CLAUDE.md), R2-D5 (decyzje globalne tylko z NB201), S19
  (seedy Q-3 i pomysł bramki po obejrzeniu v005), R6-B (jeden wskaźnik na przestrzeń), R7-A (runy na średniej 777 / 888, D na replice 777).
- **Zmiany po obejrzeniu źródeł:** R11 (c, n); wynik kalibracji i diagnozy podane razem z regułami odrzuconymi; 0,99 i próg 4 = wybór autora kart (źródło brak);
  q = 30 w EX5 (R12-C); seedy kontekstów 6061 / 6062 / 6063.
- **Test i moc:** A1 (zakres FWER; zdanie do Limitations w rejestrze), R8-F (S21 = rozmiar), R8-C (s, τ założenia), S15 bez przełożenia na ewaluacje do czasu
  runu, margines 0,147 konwencja (R3-ROM), q_r\* i gęstość losowa (R2-D20a), próg „min 3 krawędzi” z syntetyku (R2-D21).
- **Baza wiedzy:** bazy z 777 / 888 przy σ z tej samej pary replik; ~~c_A z cifar100 dla NHB i II-Plus (D-G4d)~~ → c NHB i II-Plus z własnych treningów (R13-N, reguła zamrożona w G6a); kalibracja i walidacja D-G15 na tych samych
  źródłach (D-G4e); G1-13 = nasza interpretacja bez źródła; NHB i II-Plus: baza z n_bud kontekstów (ok. 4–10 [SZACUNEK]), błąd z bootstrapu.
- **II-Plus:** surogat benchmarku, S23-A+ (komórki równoważne), τ 0,940 (Hirose 2026 s. 11), porównanie z API; ok. 1,4 % ustawień HP w danych uczących.
- **Wykonanie:** awarie infrastruktury (R2-D19; liczba w raporcie), powtórzenia S15 / S21, W-H9 wg `f6925d70b` (R9-I), fronty NB201 przebudowane po `3568b9627`.
- **Niezależność testów i kodu:** częściowa (§6 w `v006-limitations.md`).

## 10. Zaplanowane ograniczenia wniosku

Pełna lista: `v006-limitations.md`. Zakres wniosku: badane przestrzenie, budżet ≤ 350, miara D-G12; inne uogólnienie = ekstrapolacja (CLAUDE.md §3).

## 11. Awarie i odstępstwa

Awarie: R2-D19 (przyczyna i liczba w raporcie; żaden run nie znika). Odstępstwo: data, powód, oba wyniki. Rejestr odstępstw (pusty do G6b):

| # | Data | Odstępstwo | Powód | Wynik przed / po | Zgoda autora |
|---|---|---|---|---|---|
| O-1 | 2026-11-30 | reguły c i n (R11) | stop kalibracji (R9-B) | zob. §8 pkt 1, §9 | R11 (AskUserQuestion) |

## 12. Pola do uzupełnienia przed hashem G6a (lista kontrolna)

- [ ] q\* i progi selekcji → G6b · [ ] c, σ, n (R11) · [ ] D-G4c (R11-C) · [ ] EX2 / EX3 / EX4 (raporty) · [ ] S15 raport MDE (jest) · [ ] S21 (jest)
- [ ] R2-D18 · [ ] cele z v005 (S16) · [ ] ~~A5, n_bud,~~ reguła n i manifest budżetu, SP2 (R11-B; A5 w G6.5, R13-K) · [ ] N-4, R3-Q3 · [ ] interpretacja D-G15 / D-G16 · [ ] lista plików hashowanych (S14)
- [ ] przegląd karta ↔ kod ↔ prerejestracja · [ ] C-V03 i inne claimy po R11–R13 · [ ] zgoda autora
