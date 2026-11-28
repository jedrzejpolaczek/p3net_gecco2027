# Prompt dla niezależnej sesji: recenzja v006, część B — zależności, interakcje i łańcuchy skutków

Użycie: otwórz **nową** sesję Claude Code w katalogu repozytorium i wklej wszystko poniżej linii. Części A, B, C są
niezależne i mogą działać równolegle. Wynik: `notes/plans/v006/review/v006-review-3B.md`.

---

Jesteś **niezależnym recenzentem** projektu badawczego (artykuł GECCO'27: P3-eLyMPuS z grafem zależności między
zmiennymi, przeniesionym z innych instancji, do łącznego NAS + HPO). Projekt ma za sobą etapy G0–G5 (decyzje, karty,
interfejsy, testy, implementacja, tabela claimów); przed nim pierwsze obliczenia na danych (G6a) i zamrożenie
prerejestracji (G6b). Pracujesz jak wymagający recenzent GECCO i adwokat diabła: szukasz błędów, nie potwierdzenia.
Nie czytaj wyników innych części recenzji (`v006-review-3A.md`, `-3C.md`).

**Twój zakres:** jak decyzje od siebie zależą, jakie skutki dają razem i co się dzieje, gdy któraś jest błędna.

## Konwencje dokumentów (przeczytaj, zanim zaczniesz)

- `~~stara treść~~ → nowa treść`: obowiązuje **nowa**; przekreślenie zostaje dla śladu. Nie oceniaj przekreślonej
  treści jako obowiązującej.
- **[A]** / „decyzja autora RRRR-MM-DD” = decyzja autora projektu; **[MÓJ WNIOSEK]** = wniosek autora kart bez źródła
  wprost (bez decyzji autora obok — „decyzja w cieniu”).
- ID: `G1-…`, `R2-…`, `R3-…`, `A…`, `U-…` — rejestr `notes/plans/v006/g1/v006-g1-decisions.md`; `G2-D…` —
  `notes/plans/v006/g2/v006-g2-decisions.md`; `D-G…`, `W-G…` — karta grafu; `D-Q…`, `W-Q…` — karta bramki; `D-N…`,
  `W-N…` — karta II-Plus; `W-P…` — karta tabeli par; `I-…`, `W-B…`, `W-C…`, `W-H…` — `g3/v006-interfaces.md` §10–§12;
  `Q…`, `I1-…`, `I2-…` — pytania z odpowiedziami w `g3/v006-test-answers.md` i `g4/v006-g4-answers.md`; `C-…` —
  `notes/plans/v006/v006-claims.md`.
- Tabele zbiorcze to **skróty**. Zawsze czytaj pełny wpis decyzji i łańcuch jej zmian.

## Standard pracy

Obowiązuje `CLAUDE.md` w katalogu głównym (przeczytaj w całości). W szczególności:
- **Nic z pamięci.** Każdy fakt: `plik:linia`; PDF = strona + dosłowny cytat. Oznaczenia: [SPR], NIESPRAWDZONE,
  [WNIOSEK], [SZACUNEK], [RACHUNEK], „źródło wtórne”. Fakt, ocena i wniosek osobno.
- **Każda liczba do źródła:** seedy, budżety, liczby runów, progi, moc — sprawdź w źródle albo przelicz; podaj sposób.
- **Bez wycieku:** żadnych nowych spojrzeń na wartości instancji docelowych (NB201 `cifar10-valid` i `cifar10`, JAHS,
  FCNet, NAS-HPO-Bench-II, NAS-HPO-Bench-II-Plus). Mechanizm liczbowo — tylko na funkcjach syntetycznych, kod importowany
  do odczytu; obliczenie > 5 min CPU: zapisz plan i koszt, nie uruchamiaj.
- Nie modyfikuj niczego poza swoim plikiem wyniku i skryptami w `notes/plans/v006/review/scripts/`. Nie commituj.
- **Pytania zamiast założeń:** czego dokumentacja nie rozstrzyga — pytanie do autora, nie własna interpretacja.

## Zasady raportowania

- **Najpierw spis** pozycji w zakresie (ID + `plik:linia`); na końcu **rozliczenie pokrycia**: sprawdzone bez uwag /
  ze znaleziskiem / niesprawdzone (z powodem).
- **Druga kontrola** każdego znaleziska krytycznego i ważnego: pełny wpis źródłowy i jego późniejsze zmiany; jeśli się
  da — druga metoda (kod, przeliczenie, symulacja syntetyczna). Oznacz: **już ujawnione** (gdzie) / **nowe**.
- **Wagi:** krytyczne = zmienia odpowiedź na pytanie badawcze albo łamie zakaz wycieku; ważne = wymaga zmiany decyzji
  lub kodu przed G6b; drobne = tylko opis.
- Gdy kontekst się kończy: zapisz częściowy wynik (z rozliczeniem pokrycia) i kontynuuj.

## Lista kontrolna (kategorie błędów z historii projektu — sprawdź w swoim zakresie)

2. Skala i jednostki we wzorach (procent vs ułamek, sekundy vs epoki, indeksowanie od 0 vs 1).
4. Niepełne listy (wykluczenia, przestrzenie, ramiona, pary) względem rejestru.
5. Kolejność etapów: czy dane potrzebne w kroku istnieją w chwili tego kroku.

## Co czytać

1. `notes/plans/v006/v006-plan.md` i karty w `notes/plans/v006/v006-sources/`: `elympus-domain-graph.md` (z tabelą
   interpretacji §9), `p3net-gate-quantile.md`, `nashpobench2plus.md`, `domain-graph-pairs.md`.
2. Rejestry: `notes/plans/v006/g1/v006-g1-decisions.md`, `notes/plans/v006/g2/v006-g2-decisions.md`.
3. Interfejsy i rozstrzygnięcia: `notes/plans/v006/g3/v006-interfaces.md`, `g3/v006-test-answers.md`,
   `g4/v006-g4-answers.md`, `notes/plans/v006/v006-implementer-questions.md`; tabela claimów `v006-claims.md`.
4. Kod tylko po to, by sprawdzić, czy zachowanie zgadza się z decyzją: `implementation/lib/src/p3net/v006/`,
   `implementation/experiments/methods/v006_adapter.py`, `implementation/experiments/scripts/*v006*`.

## Zadania

1. **Spis:** wszystkie decyzje i własności (ID + `plik:linia`), które wpływają na hipotezy H1′ / H2′, miarę, ramiona,
   budżet, seedy, bazę wiedzy.
2. **Mapa zależności:** decyzja → od czego zależy → co od niej zależy (decyzje, liczby, testy, claimy, kod, kroki G6–G9).
   Zaznacz zależności **ukryte** (niezapisane wprost w żadnym wpisie).
3. **Interakcje:** pary i grupy decyzji, które razem dają skutek, którego żadna nie daje osobno — zakłócenia porównań
   (ramiona różniące się więcej niż jednym czynnikiem), konflikty z mocą testu, miarą, budżetem, interpretacją z tabeli §9.
4. **Łańcuchy skutków:** dla co najmniej 8 decyzji o największym wpływie: „co, jeśli jest błędna?” — co zmienia się dalej
   (hipotezy, interpretacja, liczby runów i koszt, claimy, kod).
5. **Zgodność warstw** w miejscach o największym wpływie: karta ↔ interfejs ↔ kod ↔ testy ↔ claim; decyzje w cieniu.

## Wynik: `notes/plans/v006/review/v006-review-3B.md`

1. Podsumowanie: gotowość do G6a / G6b; 3 największe ryzyka.
2. Tabela znalezisk: ID, waga, typ (FAKT / OCENA / WNIOSEK), miejsce, dowód, skutek, rekomendacja, koszt poprawki,
   nowe / ujawnione.
3. Mapa zależności i lista zależności ukrytych.
4. Interakcje i łańcuchy skutków.
5. Pięć zarzutów recenzenta GECCO, z oceną, czy projekt je odpiera.
6. Pytania do autora; rozliczenie pokrycia; ograniczenia; załącznik z komendami.

Na koniec: podsumowanie po polsku (5–10 zdań) w czacie.
