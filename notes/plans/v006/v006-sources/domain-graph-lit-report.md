# Raport przeglądu literatury do tabeli par (protokół `domain-graph-lit-protocol.md` §6)

Stan: 2026-11-26. Autor projektu + Claude. Szczegóły i ślad decyzji: `../g2/lit/screening_abstracts.md` (sekcje
przesiewu, kontroli, pełnych tekstów, snowballingu, mapowania); decyzje G2-D6 (zmiana 2026-11-25), G2-D7, G2-D8,
G2-D14 w `../g2/v006-g2-decisions.md`. Wynik służy **wyłącznie kontroli** bazy liczonej (G1-9, R2-P22).

## 1. Pytanie i kryteria

Dla każdej przestrzeni, pary zmiennych i celu (f1, f2): czy literatura uznaje parę za zależną, niezależną, czy nie ma
źródła (protokół §1). Kryteria włączenia (G2-D7): pomiar interakcji pary albo reguła analityczna łącząca dwa nasze HP;
wykluczenie: szara literatura, pomiary na instancjach docelowych (E2: NB201 cifar10-valid, JAHS, FCNet, NHB-II, II-Plus),
brak pełnego tekstu.

## 2. Przepływ (w duchu diagramu Kitchenham)

```
Google Scholar Q1–Q12 (top ≤100/zapytanie, 106 stron ≈ 1058 wyników przejrzanych po tytule i fragmencie)
DBLP Q1–Q12 (tytuły, wszystkie wyniki: 187)
        │  przesiew po tytule/fragmencie + deduplikacja
        ▼
Kandydaci: 266 (84 „mocnych” M + 182 „słabych” S)
        │  przesiew po streszczeniu (OpenAlex/arXiv/autor; 4 rundy)  ── wykluczone 141
        │                                                               (w tym 19 niezidentyfikowanych)
        ▼
Do pełnego tekstu: 125                     kontrola 20 % (n = 53): kappa 0,70 [0,50; 0,88]
        │  brak dostępu do pełnego tekstu ── 14 (10 bez PDF + 4 podmienione pliki)
        ▼
Przesiane w pełnym tekście: 111             kontrola 20 % (n = 22): decyzje 22/22, stan 39/43
        │  wykluczone ── 15
        ▼
Włączone: 96   ◄── snowballing (6317 pozycji → filtr luk 14 → pełny tekst 5 → włączone 0)
        │  mapowanie (G2-D8, G2-D14)
        ▼
252 twierdzenia poza E2 → kolumna literatury: 98 wierszy (przestrzeń × para klas × cel)
```

## 3. Wyszukiwanie

| Q | Scholar: wyniki (ok.) | Scholar: przejrzane strony | DBLP: wyniki |
|---|---|---|---|
| Q1 | 88 | 8 | 10 |
| Q2 | 88–97 | 8 | 0 |
| Q3 | 86 900 | 9 | 25 |
| Q4 | 69 100 | 9 | 9 |
| Q5 | 61 500 | 9 | 0 |
| Q6 | 40 500 | 9 | 0 |
| Q7 | 86 700 | 9 | 18 |
| Q8 | 13 500 | 9 | 0 |
| Q9 | 65 400 | 10 | 5 |
| Q10 | 17 300 | 10 | 105 |
| Q11 | 206 000 | 8 | 0 |
| Q12 | 1 580 | 8 | 15 |
| **Razem** | | **106 (≈ 1058 wyników)** [MÓJ RACHUNEK: strony × 10] | **187** |

Zapytania: protokół §3. Daty: Scholar i DBLP 2026-11-25 (autor, przeglądarka, zrzuty ekranu).

## 4. Przesiew po streszczeniu (266)

- Źródło streszczeń: OpenAlex (top-3 trafienia), arXiv, wyszukiwanie autora (4 rundy: tytuł/słowa kluczowe, ID arXiv,
  nazwisko + rok, strony wydawców).
- Wynik: **PT 125, W 141.** Powody W: przeglądy, metody bez pomiaru pary, para spoza naszych zmiennych, inna dziedzina,
  duplikaty; 19 prac niezidentyfikowanych (znany tylko autor i rok; decyzja autora 2026-11-25).
- Kontrola: próbka 53 (seed 20261125), autor niezależnie; zgodność 45/53, **kappa Cohena 0,70** (95 % CI 0,50–0,88,
  bootstrap 10 000, seed 20261125); 8 rozbieżności rozstrzygniętych przez autora (wszystkie → PT).

## 5. Pełne teksty (125)

- PDF-y: 105 z otwartego dostępu (100 arXiv), 10 od autora; **14 bez dostępu** (10 niedostępnych; M55, M78, M81, S018 —
  dostarczone pliki zawierały inne prace) → wykluczone z adnotacją „wymaga PDF-u”.
- Przesiew 111 prac: 10 agentów (instrukcja `../g2/lit/fulltext/agent_prompt.md`); każdy cytat sprawdzony
  automatycznie (267/276 dosłownie, 9 różnic wyłącznie typograficznych, 1 parafraza poprawiona).
- **Włączone 96, wykluczone 15:** brak twierdzenia z dowodem (6: M74, S056, M64, M79, S152, S043), brak pary naszych
  zmiennych (4: M70, M73, M63, M80), inne (3: S130, M68, S045), tylko metoda (2: M29, M76).
- Kontrola Claude'a: 22/111 (seed 20261126): decyzje 22/22; interpretacja stanu 39/43 (problemy: harmonogram batch size
  zamiast stałego batch; szum wejścia jako augmentacja) → reguła R-6 (G2-D14).

## 6. Snowballing

Jeden poziom (wstecz: całe bibliografie, 3491 pozycji; w przód: ≤ 50 cytujących na pracę, 2826) dla 85 z 96 prac
(11 bez dopasowania w OpenAlex). Filtr słów kluczowych pod luki P1 / aktywacja / f2 → 14 tytułów → 5 do pełnego
tekstu → **0 włączonych**.

## 7. Wyniki — kolumna literatury

`../g2/lit/pairs_literature.csv` (98 wierszy), dowody per para: `../g2/lit/pairs_evidence.md`.

| Stan | Wierszy |
|---|---|
| zależna (nieliniowo) | 28 |
| zależna | 1 |
| niezależna | 1 (II-Plus BS × WD, f2; jedno źródło, tylko LLM) |
| brak źródła | 68 |

Najlepiej udokumentowane pary: LR × BS (~~38~~ 37 prac), LR × WD (18), OPT × WD (8), BS × WD (8), LR × W (8), LR × MOM (7),
LR × SCHED (7). Flagi sprzeczności: LR × BS ~~1 z 39~~ 1 z 38 (zmiana 2026-11-26: remis w obrębie pracy → praca się wstrzymuje, Q2-18 (b)), LR × W 2 z 10, LR × SCHED 1 z 8, BS × WD 1 z 9, BS × MOM 1 z 6,
AUG × WD 1 z 3. **Luki:** operacje komórki (cały NB201 i komponent architektury pozostałych przestrzeni), funkcja
aktywacji, dropout; f2 słabo (11 twierdzeń).

## 8. Odstępstwa od protokołu (do raportu w artykule)

1. Kolumna DBLP przeszukana ręcznie przez autora w przeglądarce (API za ochroną anty-botową); G2-D6, zmiana 2026-11-25.
2. Streszczenia pobierane skryptem (OpenAlex, arXiv) zamiast ręcznie; przesiew po streszczeniu robił Claude, autor
   kontrolował próbkę 20 % (zamiast pełnego podwójnego przesiewu, Kitchenham §6.2.3).
3. Próbkę kontrolną streszczeń przetłumaczył na polski Claude (częściowa niezależność kontroli).
4. Przesiew i ekstrakcja z pełnego tekstu przez agentów (Claude); kontrola próbki 20 % przez Claude'a (nie przez
   drugą osobę); kodowanie autorów — krok 5.
5. Lektura w całości ok. 30 % prac; w pozostałych tekst główny w całości, dodatki przeszukane słowami kluczowymi.
6. Snowballing z filtrem słów kluczowych pod luki zamiast przesiewu wszystkich pozycji; 11 prac bez danych w OpenAlex.

## 9. Ograniczenia

- Literatura bada głównie pary, które się sprzęgają; stan „niezależna” prawie nie występuje → zgodność dla par
  niezależnych w naszym pomiarze słabo weryfikowalna (ograniczenie literatury).
- 70/252 twierdzeń dotyczy tylko transformerów/LLM (wchodzą z flagą; stan bez nich obok, G2-D14).
- Reguły przełożenia G2-D8/G2-D14 są projektem Claude'a przyjętym przez autora i promotora (G2-D8) / autora (G2-D14);
  „zależna” z literatury ≠ niemonotoniczność w naszym sensie (G2-D8, G1-13 — nasza interpretacja bez źródła).
- Włączone prace: wpisy w `refs.bib` (93 nowe, 3 istniejące; pole `note = {v006 lit review <ID>}`); mapa ID → klucz:
  `../g2/lit/bib_keys.json`.
