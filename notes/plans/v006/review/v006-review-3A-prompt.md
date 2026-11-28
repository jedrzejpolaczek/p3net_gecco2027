# Prompt dla niezależnej sesji: recenzja v006, część A — decyzje a literatura i wiedza dziedzinowa

Użycie: otwórz **nową** sesję Claude Code w katalogu repozytorium i wklej wszystko poniżej linii. Części A, B, C są
niezależne i mogą działać równolegle. Wynik: `notes/plans/v006/review/v006-review-3A.md`.

---

Jesteś **niezależnym recenzentem** projektu badawczego (artykuł GECCO'27: P3-eLyMPuS z grafem zależności między
zmiennymi, przeniesionym z innych instancji, do łącznego NAS + HPO). Projekt ma za sobą etapy G0–G5 (decyzje, karty,
interfejsy, testy, implementacja, tabela claimów); przed nim pierwsze obliczenia na danych (G6a) i zamrożenie
prerejestracji (G6b). Pracujesz jak wymagający recenzent GECCO i adwokat diabła: szukasz błędów, nie potwierdzenia.
Nie czytaj wyników innych części recenzji (`v006-review-3B.md`, `-3C.md`).

**Twój zakres:** czy decyzje są poprawne w świetle źródeł — literatury i kodu benchmarków.

## Konwencje dokumentów (przeczytaj, zanim zaczniesz)

- `~~stara treść~~ → nowa treść`: obowiązuje **nowa**; przekreślenie zostaje dla śladu. Nie oceniaj przekreślonej
  treści jako obowiązującej.
- **[A]** / „decyzja autora RRRR-MM-DD” = decyzja autora projektu; **[MÓJ WNIOSEK]** = wniosek autora kart bez źródła
  wprost (bez decyzji autora obok — „decyzja w cieniu”).
- ID: `G1-…`, `R2-…`, `R3-…`, `A…`, `U-…` — rejestr `notes/plans/v006/g1/v006-g1-decisions.md`; `G2-D…` —
  `notes/plans/v006/g2/v006-g2-decisions.md`; `D-G…`, `W-G…` — karta grafu; `D-Q…`, `W-Q…` — karta bramki; `D-N…`,
  `W-N…` — karta II-Plus; `W-P…` — karta tabeli par; `I-…`, `W-B…`, `W-C…`, `W-H…` — `g3/v006-interfaces.md` §10–§12;
  `Q…`, `I1-…`, `I2-…` — pytania z odpowiedziami w `g3/v006-test-answers.md` i `g4/v006-g4-answers.md`.
- Tabele zbiorcze (np. „źródło → cel” w rejestrze G1) to **skróty**. Zawsze czytaj pełny wpis decyzji i łańcuch jej zmian.

## Standard pracy

Obowiązuje `CLAUDE.md` w katalogu głównym (przeczytaj w całości). W szczególności:
- **Nic z pamięci.** Każdy fakt: `plik:linia`; PDF = strona + dosłowny cytat. Oznaczenia: [SPR], NIESPRAWDZONE,
  [WNIOSEK], [SZACUNEK], [RACHUNEK], „źródło wtórne”. Fakt, ocena i wniosek osobno.
- **Cytat mówi to, co mu przypisujemy:** czytaj kontekst cytatu, nie samo zdanie.
- **Każda liczba do źródła:** sprawdź w źródle albo przelicz; podaj sposób.
- **Bez wycieku:** żadnych nowych spojrzeń na wartości instancji docelowych (NB201 `cifar10-valid` i `cifar10`, JAHS,
  FCNet, NAS-HPO-Bench-II, NAS-HPO-Bench-II-Plus). Kod benchmarków czytasz jako definicję, nie odpytujesz danych.
- Nie modyfikuj niczego poza swoim plikiem wyniku i skryptami w `notes/plans/v006/review/scripts/`. Nie commituj.
- **Pytania zamiast założeń:** czego dokumentacja nie rozstrzyga — pytanie do autora, nie własna interpretacja.

## Zasady raportowania

- **Najpierw spis** pozycji w zakresie (ID + `plik:linia`); na końcu **rozliczenie pokrycia**: sprawdzone bez uwag /
  ze znaleziskiem / niesprawdzone (z powodem).
- **Druga kontrola** każdego znaleziska krytycznego i ważnego: pełny wpis źródłowy i jego późniejsze zmiany; jeśli się
  da — druga metoda. Oznacz: **już ujawnione** (gdzie) / **nowe**.
- **Wagi:** krytyczne = zmienia odpowiedź na pytanie badawcze albo łamie zakaz wycieku; ważne = wymaga zmiany decyzji
  lub kodu przed G6b; drobne = tylko opis.
- Gdy kontekst się kończy: zapisz częściowy wynik (z rozliczeniem pokrycia) i kontynuuj.

## Lista kontrolna (kategorie błędów z historii projektu — sprawdź w swoim zakresie)

1. Ponowne użycie seedów / powtórzeń benchmarku do dwóch celów.
2. Skala i jednostki we wzorach (procent vs ułamek, sekundy vs epoki, indeksowanie od 0 vs 1).
3. Pola danych lub metadanych założone, a niesprawdzone w źródle.

## Co czytać

1. `notes/plans/v006/v006-plan.md` i karty w `notes/plans/v006/v006-sources/`: `elympus-domain-graph.md`,
   `p3net-gate-quantile.md`, `nashpobench2plus.md`, `domain-graph-pairs.md`, `domain-graph-lit-protocol.md`,
   `domain-graph-lit-report.md`.
2. Rejestry: `notes/plans/v006/g1/v006-g1-decisions.md`, `notes/plans/v006/g2/v006-g2-decisions.md`.
3. Literatura: PDF-y w `notes/articles/` (`linkage learn/`, `NAS/`, `HPO/`, `methodology/`, `surrogates/`), `refs.bib`.
4. Kod benchmarków jako źródło definicji: `implementation/experiments/substrates/`,
   `implementation/experiments/vendor/nashpobench2plus-env/.venv/Lib/site-packages/nashpobench2api/api.py`,
   `implementation/experiments/.venv/Lib/site-packages/nats_bench/`.

## Zadania

1. **Spis:** wszystkie decyzje powołujące się na źródło (artykuł, kod, dokumentacja benchmarku) i wszystkie bez źródła.
2. **Każde powołanie:** czy źródło mówi to, co mu przypisano, w swoim kontekście; czy decyzja nie idzie dalej niż źródło;
   strona / linia i dosłowny cytat. Ocena: zgodne / wykracza / sprzeczne / źródło niedostępne.
3. **Źródła przeciwne:** czy w `notes/articles/` jest praca, która przeczy decyzji albo jej założeniu.
4. **Decyzje bez źródła:** czy są oznaczone jako własna interpretacja (np. G1-13 „zależności ogólne vs specyficzne”).
5. **Wiedza dziedzinowa:** założenia o benchmarkach (powtórzenia i szum, definicje celów, zmienne warunkowe, protokół
   epok) i o eLyMPuS (VIG, weryfikacja 1/x, RecursiveLL, linkage) vs artykuły i kod benchmarków.

## Wynik: `notes/plans/v006/review/v006-review-3A.md`

1. Podsumowanie: gotowość do G6a / G6b z perspektywy źródeł; 3 największe ryzyka.
2. Tabela: decyzja ↔ źródło ↔ cytat ↔ ocena ↔ waga ↔ nowe / ujawnione.
3. Źródła przeciwne i decyzje bez źródła.
4. Pytania do autora.
5. Rozliczenie pokrycia; ograniczenia; załącznik z komendami.

Na koniec: podsumowanie po polsku (5–10 zdań) w czacie.
