# v006 G0: możliwości do dyskusji na G1 (2026-11-18)

Ten plik to mapa możliwości na G1, a nie decyzje. Omawiamy go punkt po punkcie: jeden temat (T1, T2, …) na raz.
Decyzje zapisujemy w `v006-g1-decisions.md`.

**Cel (sformułowanie autora).** Zmniejszyć budżet ewaluacji potrzebny P3Net, gdy połączymy go z eLyMPuS i grafem
wiedzy dziedzinowej. Skuteczność ma pozostać taka sama albo wzrosnąć, w obu celach (f1 = błąd, f2 = rozmiar / koszt) i
w całej przestrzeni zmiennych.

**Oznaczenia pochodzenia.** Każde twierdzenie ma jedną z etykiet:
- **[ŹRÓDŁO: …]** — z artykułu; cytaty i strony są w `v006-g0-literature.md` (§ podany przy etykiecie);
- **[KOD: …]** — przeczytane w naszym kodzie (ścieżka podana);
- **[POMIAR: …]** — policzone na naszych danych lub wynikach v005;
- **[MÓJ WNIOSEK]** — moje rozumowanie; może być błędne i wymaga dyskusji;
- **[NIESPRAWDZONE]** — przypuszczenie, które trzeba zweryfikować przed użyciem.

Decyzje już podjęte (`v006-g1-decisions.md`):
- G1-1: wariant „graf pewny” jest w v006;
- G1-2: wariant „graf jako hipoteza” = harmonogram 1/x bez zmian;
- G1-3: trzy stany na parę i cel: zależna / niezależna / nieznana;
- G1-4: zależności są zawsze pewne.

(Stan 2026-11-21: lista sprzed tego pliku; pełny, aktualny rejestr — `v006-g1-decisions.md`.)

~~Otwarte: G1-1′.~~ Zamknięte 2026-11-21 przez K-2 (`v006-g1-decisions.md`).

---

## 1. Słownik (żeby nie było skrótów)

- **FIHC** (*First-Improvement Hill Climber*) — lokalne przeszukiwanie w P3. Każde nowe, losowe rozwiązanie przechodzi
  przez FIHC, zanim trafi do piramidy. FIHC bierze zmienne w losowej kolejności. Dla każdej zmiennej próbuje każdej
  innej jej wartości. Ruch przyjmuje, gdy nowe rozwiązanie **dominuje** bieżące (nie gorsze w f1 i f2, lepsze w co
  najmniej jednym). Kończy, gdy n kolejnych zmiennych z rzędu nic nie zmieniło. [KOD: `v005/p3/fihc.py`,
  `v005/elympus.py::_fihc_elympus_gen`]
- **Zależność (w sensie eLyMPuS)** — zmienna g zależy od v, jeśli najlepsza wartość g (dokładniej: kolejność wartości g
  według celu) zmienia się, gdy zmieniamy v. Interakcja addytywna albo taka, która nie zmienia kolejności wartości g,
  **nie jest** zależnością. [ŹRÓDŁO: warunki C1–C6, FOGA'25 §2.1; LyMPuS §3]
- **Graf zależności (VIG)** — dla każdej zmiennej lista zmiennych, od których zależy. eLyMPuS trzyma osobny graf dla f1
  i osobny dla f2. [KOD: `elympus.py`, E-2 a]
- **Wpis** — zapamiętany wynik: dla rozwiązania x i zmiennej g wartości celu dla **wszystkich** wartości g (kosztuje to
  k ewaluacji, k = liczba wartości g). [KOD: `ELyMPuS._compute`, `_Entry`]
- **Trafienie** — przy kolejnym pytaniu „czy zmiana g na wartość a poprawi x?” eLyMPuS szuka wpisu, którego rozwiązanie
  ma **te same wartości wszystkich sąsiadów g w grafie** co x. Jeśli taki wpis istnieje, odpowiedź bierze z niego, bez
  ewaluacji. Jeśli graf jest poprawny i pełny, ta odpowiedź jest gwarantowanie prawidłowa. [KOD: `ELyMPuS._find`,
  `_pc_gen`; ŹRÓDŁO: gwarancja per zmienna, LyMPuS §3.1, `v006-g0-literature.md` §1]
- **Weryfikacja** — eLyMPuS uczy się grafu sam, więc nie ufa trafieniom. W wybranych wywołaniach FIHC ocenia wszystko
  naprawdę i porównuje z pamięcią. Różnica oznacza brakującą zależność; szuka jej wtedy przez połowienie zbioru
  zmiennych (RecursiveLL), co też kosztuje ewaluacje. [KOD: `_pc_gen`, `_rll_gen`]
- **Harmonogram 1/x** — które wywołania FIHC są weryfikowane: 1, 2, 4, 7, 11, … oraz zawsze, gdy graf jest pusty, i w
  wywołaniu po odkryciu zależności. [KOD: `OneOverX`, sprawdzone ręcznie na kodzie]
- **Linkage piramidy** — drzewo grup zmiennych, którego P3 używa do mieszania (mixing) rozwiązań. W P3-eLyMPuS para
  zmiennych **nieznana** grafowi dostaje karę +1 do odległości (E-4). Zasiany graf wpływa więc też na linkage.
  [KOD: `v005/p3/linkage.py::_penalty`, `elympus.py::vig_known`]

## 2. Fakty o punkcie startowym

- **F-1.** Przestrzeń JAHS w naszym kodowaniu ma 10 zmiennych: 6 krawędzi komórki (po 5 operacji), LR (8 wartości), WD
  (6), aktywacja (3), TrivialAugment (2). Jedno pełne przejście FIHC to 6·4 + 7 + 5 + 2 + 1 = 39 ewaluacji.
  [KOD: `experiments/search_spaces/nas_genotype.py`]
- **F-2.** W v005 przy b = 50 P3-eLyMPuS na JAHS nie kończy ani jednego wywołania FIHC (mediana z 30 seedów). Przy
  b = 100 też 0, przy b = 200 kończy 1. Kanoniczne P3 kończy 0 / 0–1 / 1–2. [POMIAR: raport G0 §3, rekordy `c674c91e`]
- **F-3.** W v005 P3-eLyMPuS był gorszy od kanonicznego P3 w 33 z 36 komórek (Q7) co do znaku δ (opisowe); różnica istotna (MWU, p < 0,05, bez korekty) w 3/36, przy b ≤ 100 w 0/18 (|δ| ≤ 0,21) [P14, 2026-11-22]. Przyczyna: ewaluacje wydane na
  weryfikację i RecursiveLL. [POMIAR: raport G0 §3]
- **F-4.** Harmonogram 1/x zawsze weryfikuje wywołania 1 i 2, a przy b ≤ 100 innych wywołań prawie nie ma. Zasiany graf
  wyłącza tylko regułę „weryfikuj, gdy graf pusty”. [KOD: `OneOverX`]
- **F-5. f2 na JAHS to liczba wag sieci liczona przez nas z 6 operacji komórki** (sieć C = 16, N = 5 stała). LR, WD,
  aktywacja i augmentacja nie wchodzą do wzoru. [KOD: `jahs_bench_201.py::param_count`]
- **F-6. f2 na JAHS jest dokładnie addytywne względem krawędzi.** Sprawdziłem dziś na wszystkich 15 625 architekturach
  i trzech zbiorach danych: f2 = stała + suma wkładów krawędzi, błąd = 0. [POMIAR: `jahs_param_counts.json`, skrypt
  w tej sesji] Wniosek z definicji zależności: dla f2 **żadna para zmiennych nie jest zależna**. Graf f2 na JAHS jest
  pusty i jest to pewne, a nie przypuszczenie. Najlepsza wartość każdej krawędzi dla f2 nie zależy od niczego.
- **F-7.** Wynik FIHC jest zawsze oceniany prawdziwą ewaluacją, zanim trafi do piramidy (E-3 a), a powrót do już
  odwiedzonego rozwiązania wymusza ponowne sprawdzenie ruchów (CheckCircuits). [KOD: docstring `elympus.py`,
  `_check_circuits`]
- **F-8.** W v005 `_compute` ocenia też komórki spoza przestrzeni (bez `is_valid`): 0,2–1,9 % ewaluacji zależnie od
  przestrzeni. [POMIAR: raport G0 §6] ~~Decyzja o opisie tego w v005 jest Twoja i otwarta.~~ Rozstrzygnięte 2026-11-21 (`v006-g1-decisions.md` G0-6).

---

## 3. Tematy do dyskusji

### T1. Co może zawierać graf wiedzy i skąd ją wziąć

| Wiedza | Pochodzenie | Pewność |
|---|---|---|
| f2 na JAHS: brak zależności (graf pusty) | [POMIAR: F-6] | pewna, udowodniona na całej przestrzeni |
| f1: optimum LR przesuwa się z WD (sieci z BN) | [ŹRÓDŁO: van Laarhoven 2017, `literature` §6.2] | mocna, ale dla innych modeli niż JAHS |
| f1: LR skaluje się z batch size | [ŹRÓDŁO: Goyal 2017, §6.2] | mocna; batch jest w NHB, nie ma go w JAHS |
| f1: WD trzeba stroić pod architekturę i dane | [ŹRÓDŁO: Hernández-García 2018, §6.2] | umiarkowana, słowna |
| f1: LR zależy od architektury | [ŹRÓDŁO: Chen i in. 2024, test na NB201, §5.3] | umiarkowana |
| f1: zależności między krawędziami komórki | [MÓJ WNIOSEK z definicji przestrzeni] | brak dowodu |
| f2 poza JAHS (czas treningu, energia) | [ŹRÓDŁO: HW-NAS-Bench mierzy całą skompilowaną sieć; nn-Meter: koszt nieaddytywny przez fuzję operacji, §6.2] | nieznana |

- [MÓJ WNIOSEK] Że interakcje opisane w źródłach są **zależnościami w sensie eLyMPuS** (zmienia się najlepsza wartość),
  jest bardzo prawdopodobne dla LR–WD, bo van Laarhoven wprost wyprowadza przesunięcie optimum. Dla pozostałych to
  przypuszczenie.
- [MÓJ WNIOSEK] O f1 literatura mówi głównie „te pary są zależne”, prawie nic „te pary są niezależne”. Tymczasem budżet
  oszczędza się na niezależnościach (T2). Pewna niezależność to dziś tylko f2 na JAHS.
- **Rekomendacja (delikatna):** zacząć od f2 na JAHS, bo to jedyna wiedza pewna z dowodu. Wiedzę o f1 traktować jako
  hipotezę, dopóki T4 nie pokaże, ile w ogóle można na niej zyskać.

### T2. Co eLyMPuS robi z wiedzą: weryfikować czy ufać (G1-1′; rozstrzygnięte przez K-2 i G1-5)

Jak powstaje oszczędność [KOD + MÓJ WNIOSEK]. Trafienie wymaga wpisu, którego rozwiązanie zgadza się z bieżącym na
sąsiadach g. Im mniej sąsiadów, tym łatwiej o trafienie. Zmienna bez sąsiadów trafia zawsze, gdy ma choć jeden wpis.
Wtedy jedno sprawdzenie jej wartości wystarcza na resztę runu, także dla nowych, losowych rozwiązań w kolejnych
wywołaniach FIHC. Ale trafienia są używane tylko w wywołaniach **bez weryfikacji**.

Możliwości:
- **(a) Graf zasiany, weryfikacja wg 1/x** (= G1-2). Przy b ≤ 100 wywołania 1 i 2 są zawsze weryfikowane (F-4), więc
  [MÓJ WNIOSEK] wynik ≈ pusty graf. Wartość: mierzy, ile kosztuje sprawdzanie wiedzy.
- **(b) Wiedza pewna: niezależności z grafu nie są weryfikowane** (= G1-1). Pytanie ~~otwarte~~ (rozstrzygnięte przez K-2, 2026-11-21: oba warianty): co z parami, o których
  wiedza milczy?
  - **(b1) Świat zamknięty:** pary nieopisane uznajemy za niezależne. Tak działa LyMPuS, który dostaje pełny graf
    [ŹRÓDŁO: LyMPuS §3.1, `literature` §1]. Największa oszczędność. Ryzyko: błędna niezależność daje trwale błędne
    odpowiedzi (T5).
  - **(b2) Tylko pary ze źródłem:** pary nieopisane są „nieznane”. Zmienna z choć jedną nieznaną parą jest weryfikowana
    wg 1/x. [MÓJ WNIOSEK] Przy rzadkiej wiedzy o f1 prawie każda zmienna ma parę nieznaną → oszczędność bliska zeru.
  - **(b3) Świat zamknięty per zmienna:** zmienną pomijamy w weryfikacji tylko wtedy, gdy znamy stan **wszystkich** jej
    par. Podstawa: gwarancja eLyMPuS działa per zmienna [ŹRÓDŁO: LyMPuS §3.1, `literature` §6.2]. To mój pomysł
    połączenia (b1) i (b2) [MÓJ WNIOSEK].
- Precedensy z literatury EDA:
  - twarde ograniczenie modelu do krawędzi grafu przy wiedzy kompletnej z definicji problemu [ŹRÓDŁO: Mühlenbein,
    Mahnig 2002, `literature` §7];
  - miękka kara, jawnie bez założeń o niezależności [ŹRÓDŁO: Schwarz, Očenášek 2000, §7];
  - twarde ograniczenia szkodzą przy błędnej wiedzy [ŹRÓDŁO: Hauschild i in. 2012, §6.2].

  [MÓJ WNIOSEK] Wariantu „wiedza niepełna, ale traktowana twardo” w tych pracach nie znalazłem.
- **Rekomendacja (delikatna):** (b3). Dla f2 na JAHS wszystkie pary są znane (F-6), więc (b3) daje tam dokładnie
  świat zamknięty, i to bez ryzyka, bo wiedza jest prawdziwa. Dla f1 (b3) zadziała tylko na zmiennych z pełnym opisem,
  co ogranicza ryzyko do tego, co świadomie opisaliśmy. Decyzję warto skonsultować z promotorem: czy (b) to jeszcze
  eLyMPuS, czy już LyMPuS. (Stan 2026-11-21: skonsultowane — K-2 „do both”; zgodność (b) z eLyMPuS = pytanie b) z maila
  2026-11-18, robocze stanowisko „tak”.)

### T3. Kolejność porównań przy dwóch celach („leniwa dominacja”)

- Fakt [KOD: `_fihc_elympus_gen`]: dla każdego kandydata eLyMPuS pyta najpierw o f1, potem o f2. Ruch przyjmuje tylko
  przy dominacji.
- [MÓJ WNIOSEK z F-6] Na JAHS zmiana operacji na taką z większą liczbą wag zawsze pogarsza f2, więc przy dominacji
  **nigdy** nie zostanie przyjęta. Gdyby najpierw zapytać o f2, a f2 jest trafieniem (po F-6: po pierwszym wpisie dla
  danej krawędzi zawsze), taki ruch można odrzucić bez ewaluacji f1. Nie łamie to założenia A3 (f2 nie jest darmowe),
  bo wartości f2 pochodzą z wcześniejszych prawdziwych ewaluacji.
- Wielkość zysku [NIESPRAWDZONE → G1, temat „mechanizm”]: wcześniej szacowałem 5–10 % budżetu przy b = 100 bez dowodu. Da się to policzyć
  dokładnie symulacją (T4).
- Uwaga poboczna [MÓJ WNIOSEK]: z tego samego powodu FIHC z dominacją w v005 nigdy nie zwiększa rozmiaru sieci. To
  własność obecnego projektu, niezależna od eLyMPuS. Warto o niej pamiętać przy interpretacji wyników.
- **Rekomendacja (delikatna):** włączyć do v006 jako osobny, mały element („f2 najpierw”). Jest prosty, ma uzasadnienie
  z dowodu (F-6) i można go zmierzyć osobno.

### T4. Ile można zyskać w najlepszym razie (test z idealnym grafem)

- Problem: wcześniejsze „górna granica ≈ jedno przejście FIHC na wywołanie” to [MÓJ WNIOSEK], i to częściowo błędny
  (zob. §4 Korekty).
- Propozycja [MÓJ WNIOSEK]: zanim zbudujemy graf dla f1, zmierzyć sufit zysku. Puszczamy P3-eLyMPuS z **prawdziwym**
  grafem w wariancie (b1) i porównujemy z v005.
  - Prawdziwy graf można wyliczyć dokładnie tam, gdzie da się przejrzeć całą przestrzeń. Dla f2 na JAHS już go znamy
    (F-6). Dla f1 na NB201 (tabelaryczny, 15 625 architektur): wymaga przejrzenia wszystkich par i kontekstów
    [NIESPRAWDZONE: koszt obliczeń i dostępność pełnej tabeli w naszym adapterze do sprawdzenia → G1, temat „warianty i kontrole” (oracle grafu, G1-6)].
  - Wynik mówi: jeśli nawet idealna wiedza daje mało przy b ≤ 100, to ręczny graf da mniej i trzeba zmienić kierunek.
    Jeśli daje dużo, warto inwestować w graf dla f1.
- Koszt obliczeń [NIESPRAWDZONE → G1, temat „warianty i kontrole”]: oszacuję przed uruchomieniem (zasada: czas, udział w głównym runie, czy można
  pominąć).
- **Rekomendacja (delikatna):** zrobić to jako pierwszy krok po G1. Jest tani w porównaniu z pełnym eksperymentem i
  rozstrzyga, czy cała idea ma potencjał.

### T5. Co, jeśli wiedza jest błędna (ryzyko i kontrole)

- Mechanizm [KOD + MÓJ WNIOSEK]: w wariancie (b) błędna niezależność „g nie zależy od v” sprawia, że eLyMPuS użyje
  odpowiedzi z wpisu, w którym v miało inną wartość. FIHC może wtedy odrzucić lepszy ruch albo przyjąć gorszy. Bez
  weryfikacji błąd się nie poprawi. Częściowo chronią nas F-7 (prawdziwa ocena wyniku FIHC i CheckCircuits): do frontu
  nie trafi fałszywa wartość, ale przeszukiwanie może zostać zmylone.
- Literatura:
  - surogat bez kontroli prowadzi do „false optimum” [ŹRÓDŁO: Jin 2005, `literature` §6.2];
  - metody z wiedzą użytkownika testuje się z wiedzą dobrą i złą [ŹRÓDŁO: πBO, PriorBand, §6.2];
  - jakość linkage działa progowo: do pewnego poziomu błąd nic nie zmienia, potem skuteczność spada gwałtownie
    [ŹRÓDŁO: Przewoźniczek, Frej, Komarnicki GECCO'20, §7].
- Kontrole [MÓJ WNIOSEK na podstawie tych źródeł]:
  - graf losowy o tej samej gęstości;
  - graf z X % odwróconych stwierdzeń, dla kilku wartości X.
- **Rekomendacja (delikatna):** kontrole obowiązkowo dla wiedzy o f1. Dla f2 na JAHS kontrola ma mniejszy sens, bo
  wiedza jest dowiedziona, ale jeden wariant „zły graf f2” pokaże, ile ten dowód jest wart.

### T6. Zasady pozyskiwania wiedzy (żeby wynik był uczciwy)

- [MÓJ WNIOSEK] Wiedza może pochodzić tylko z definicji przestrzeni, z naszego kodu liczącego f2 i z literatury. Nigdy
  z wyników benchmarku, na którym testujemy.
- [MÓJ WNIOSEK] Graf odkryty przez eLyMPuS na jednym zbiorze (np. CIFAR-10) można przenieść na inny tylko jawnie, z
  osobnym budżetem, i tylko w wariancie z weryfikacją.
- Precedens rozdzielania instancji do uczenia biasu i do testu [ŹRÓDŁO: Hauschild i in. 2012, walidacja krzyżowa, §6.2].
- **Rekomendacja (delikatna):** spisać to jako własność karty G2 i oznaczać źródło przy każdym wierszu grafu (G1-3 już
  to przewiduje).

### T7. Gdzie i przy jakich budżetach mierzyć

- Przestrzenie z v005: JAHS (3 zbiory), NHB, FCNet (4), NB201; NHB-II-Plus z bloku N (E.4). [KOD/POMIAR: raport G0 §3,
  plan v006]
- [MÓJ WNIOSEK] Pewna wiedza (f2) jest tylko na JAHS. Na pozostałych wiedza o f2 jest nieznana, a o f1 są hipotezy.
- Budżety: b = 50 i 100 (tu jest cel), b = 200 i 350 (czy zysk nie znika i czy nie szkodzi). [MÓJ WNIOSEK]
- **Rekomendacja (delikatna):** główny test na JAHS. Pozostałe przestrzenie tylko z wariantem (a) i kontrolą, żeby
  pokazać, co się dzieje bez pewnej wiedzy.

### T8. Metryki

| Metryka | Pochodzenie |
|---|---|
| HV frontu (f1, f2) | [nasza prerejestracja v005] |
| Budżet potrzebny do osiągnięcia zadanego HV | [MÓJ WNIOSEK: bezpośrednio mierzy cel autora] |
| Liczba trafień i błędnych odpowiedzi eLyMPuS, ewaluacje na weryfikację / RecursiveLL | [MÓJ WNIOSEK: z mechanizmu; część zdarzeń logujemy już w v005, zakres do sprawdzenia → G1, temat „miary”] |
| Zgodność grafu wiedzy z zależnościami wykrytymi przez eLyMPuS | [ŹRÓDŁO: idea miary Fill, GECCO'20 §4; adaptacja moja] |

- **Rekomendacja (delikatna):** HV i budżet do celu jako główne; reszta jako wyjaśnienie, skąd zysk lub strata.

### T9. Co świadomie odkładamy do v007

Wszystko, co zmienia P3, a nie tylko eLyMPuS [decyzja autora, `v007-ideas.md`]:
- eLyMPuS w mixing;
- silniejsza wiedza w linkage piramidy, w tym twarde ograniczenie;
- harmonogram „zaufany”;
- wiedza w inicjalizacji;
- climber z losowym w.

W v006 zostaje tylko to, co już jest w v005: kara E-4 w linkage, przez którą zasiany graf zadziała automatycznie.
- Uzasadnienie z literatury, że to i tak nie jest główna dźwignia przy małym budżecie:
  - kara za krawędzie spoza grafu dała mały efekt [ŹRÓDŁO: Schwarz, Očenášek 2000; Baluja 2002, §6–§7];
  - przy małych populacjach linkage to „unnecessary overhead” [ŹRÓDŁO: Sadowski i in. 2013, §6.2];
  - nawet idealna struktura nie zastąpi uczonego drzewa [ŹRÓDŁO: Thierens, Bosman 2012, §7].

### T10. Jak nazwać nasz graf w artykule

- Kategorie z literatury [ŹRÓDŁO: FIHCwLL §2.1, FOGA'25 §2.2]:
  - **gray-box** — graf od użytkownika, zawiera wszystkie i tylko prawdziwe zależności;
  - **dark gray-box** — graf empiryczny, tylko prawdziwe zależności, może być niepełny.
- [MÓJ WNIOSEK] Do której kategorii (lub nowej) pasuje nasz graf, wynika z decyzji T2. Dla f2 na JAHS w wariancie (b)
  to po prostu gray-box. Moje wcześniejsze sformułowanie („niepełny i możliwie z fałszywymi krawędziami”) wycofuję:
  było przedwczesne i sprzeczne z G1-4.
- **Rekomendacja (delikatna):** rozstrzygnąć na końcu G1, razem z promotorem.

---

## 4. Korekty moich wcześniejszych twierdzeń

| Twierdzenie | Gdzie | Korekta |
|---|---|---|
| „Lokalne optimum wymaga ≥ 2 przejść → ≥ 78 ewaluacji” | raport G0 §3 | Nieprawda. FIHC kończy po n zmiennych bez zmiany od ostatniej poprawy, więc bez poprawy kończy po 39 ewaluacjach. Koszt zależy od tego, kiedy była ostatnia poprawa [KOD: `fihc.py`] |
| „Górna granica zysku ≈ jedno przejście na wywołanie” | raport G0 §3, rozmowa | Zaniżone: przy pewnej wiedzy zmienna bez sąsiadów trafia też w kolejnych wywołaniach, na nowych rozwiązaniach. Prawdziwy sufit — zmierzyć (T4) |
| „Nasz graf = od użytkownika, niepełny, możliwie fałszywy” | `literature` §6.2, rozmowa | Wycofane (T10) |
| „Leniwa dominacja: 5–10 % budżetu” | raport G0, rozmowa | Szacunek bez dowodu; do policzenia (T3, T4) |
| „f2 na JAHS: addytywność do sprawdzenia” | raport G0 §4 | Sprawdzone: dokładnie addytywne (F-6) |

## 5. Proponowana kolejność dyskusji

T1 → T2 (G1-1′) → T3 → T4 → T5 → T6 → T7 → T8 → T9 → T10. Uzasadnienie [MÓJ WNIOSEK]: T1 i T2 decydują, czy i gdzie
powstaje oszczędność. T3 i T4 mówią, ile jej może być. Pozostałe tematy dotyczą tego, jak to uczciwie zmierzyć i opisać.
