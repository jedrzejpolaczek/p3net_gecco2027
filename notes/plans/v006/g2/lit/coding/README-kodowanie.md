# Kodowanie „pomiar vs literatura” — instrukcja dla dwóch koderów (krok 5 procedury G1-6)

Koderzy: **A — autor projektu**, **B — dr M. Przewoźniczek**. Każdy koduje **całą tabelę niezależnie**, bez rozmowy
o wierszach do chwili policzenia kappa (G1-V16, R2-P13). Claude nie koduje; liczy tylko kappa i zestawia rozbieżności.
**Termin:** między G6a a G6b (R2-P22) — wtedy będą znane D i N (pomiar na źródłach). Do tego czasu ten folder jest
gotowy, ale kolumny D, N i „ocena mechaniczna” są puste.

## 1. Po co to jest (kontekst w 4 zdaniach)

Ramię KG dostaje graf zależności między zmiennymi, **policzony z pomiaru** na instancjach źródłowych (siła pary D).
Niezależnie od tego zebraliśmy literaturę: co inne prace mówią o tych samych parach (zależne / niezależne / brak
źródła). Kodowanie sprawdza, na ile nasz pomiar zgadza się z literaturą. **Wynik nie zmienia grafu, ramion ani hipotez**
(R2-P22) — idzie do artykułu jako kontrola trafności.

## 2. Co jest w wierszu

Jeden wiersz = przestrzeń × para klas zmiennych × cel (f1 jakość, f2 koszt). Klasy: LR (learning rate), BS (batch
size), WD (weight decay), MOM (momentum), OPT (optymalizator), DO (dropout), W (szerokość), AUG (augmentacja), SCHED
(harmonogram LR), ACT (aktywacja), OPS (operacje komórki).

| Kolumna | Znaczenie |
|---|---|
| stan literatury | wynik reguł G2-D8 + G2-D14 (większość prac; „zależna (nieliniowo)” = zmierzona interakcja, „zależna” = reguła analityczna) |
| prace (ID) | prace stojące za stanem; dowody (strona + dosłowny cytat): `../pairs_evidence.md`; PDF-y: `notes/articles/HPO/hyperparameter interactions/v006-fulltext/<ID> …pdf` |
| flaga | „źródła sprzeczne (k z n)” — k prac mówi przeciwnie |
| w tym tylko LLM | ile prac dotyczy tylko transformerów/LLM (nasze przestrzenie to CNN-komórki i MLP) |
| D | siła pary z pomiaru: odsetek przypadków, w których zmiana drugiej zmiennej zmienia kolejność dwóch wartości pierwszej (niemonotoniczność; filtr szumu); średnia ze źródeł |
| N | ta sama miara liczona na samym szumie (dwa seedy tej samej konfiguracji) — poziom tła |
| ocena mechaniczna | zestawienie wg G2-D8: lit. „zależna” i D > N → zgodne, D ≤ N → sprzeczne; lit. „niezależna” i D ≤ N → zgodne, D > N → sprzeczne; brak literatury → brak źródła |

## 3. Co kodujesz (kolumna KODOWANIE)

Jedna z trzech wartości: **zgodne** / **sprzeczne** / **brak źródła**. Oceniasz, czy *to, co mówi literatura, dotyczy
tej pary w tej przestrzeni* i czy *pomiar to potwierdza*. „Ocena mechaniczna” jest podpowiedzią; możesz się z nią nie
zgodzić, ale wtedy wpisz powód w kolumnie „uzasadnienie”. Typowe powody odstępstwa:

- literatura dotyczy innego zakresu wartości niż w naszej przestrzeni (np. batch 8k vs nasze 32–256);
- literatura dotyczy innego modelu (np. tylko LLM) lub innego celu;
- źródła są sprzeczne w sposób, który uniemożliwia ocenę;
- „zależna” w literaturze oznacza zależność liniową / skalowanie (np. LR ∝ batch), a nasza miara wykrywa tylko
  niemonotoniczność — taka zależność może dawać D ≈ N bez sprzeczności (G2-D8: nieliniowość ≠ niemonotoniczność).

**Zasada:** gdy nie potrafisz rozstrzygnąć → **brak źródła**, nigdy „niezależna” (G2-D5).

## 4. Po zakodowaniu

1. Każdy zapisuje swój plik (`coding_A_autor.csv` / `coding_B_przewozniczek.csv`) i przekazuje go bez konsultacji.
2. Claude liczy kappa Cohena **przed dyskusją** (z przedziałem bootstrap, seed zapisany) i listę rozbieżności.
3. Dyskusja tylko nad rozbieżnościami → kolumna „wynik po dyskusji” w tabeli par; nierozstrzygnięte = brak źródła.
   Wynik po dyskusji nie zmienia kappa (W-P7).

## 5. Zakres (decyzje autora 2026-11-26)

1. **Poziom wierszy: klasy zmiennych** (98 wierszy); wynik rozpisany mechanicznie na zmienne genotypu (np. W →
   n_units_1, n_units_2; OPS → 6 krawędzi), bo literatura nie rozróżnia warstw ani krawędzi.
2. **Cała tabela (98 wierszy)**, także 68 bez źródła w literaturze; kappa na pełnym zbiorze (zgodnie z G1-V16).
   Przy raporcie: kappa także osobno dla 30 wierszy ze stanem literatury (opis; kappa na pełnym zbiorze może być
   zawyżona przez wiersze trywialne) [MÓJ WNIOSEK].
3. **Materiały dla promotora:** ten plik, `../pairs_evidence.md`, PDF-y i plik `coding_B_przewozniczek.csv` — bez
   szczegółów naszego kodu (zasada pytań do ekspertów).
