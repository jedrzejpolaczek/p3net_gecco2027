# v007 — P3 dopasowane do eLyMPuS (pomysły; nie wdrażać w v006)

Decyzja autora 2026-11-17: poziom 2 eksploracji (`v006-g0-elympus-report.md` §5a) to osobna wersja v007, żeby v006
(wierne P3-eLyMPuS + wiedza) nie dryfowało. Tu tylko zapisujemy pomysły, z datą i źródłem.

| Data | Pomysł | Skąd |
|---|---|---|
| 2026-11-17 | eLyMPuS także w mixing P3 (sprawdzić tryby `limitedSurrogate_mixing` ≠ 0 w OLyMPuS) | raport G0 §5a |
| 2026-11-17 | Polityka weryfikacji pod mały budżet (nie per wywołanie FIHC, zaprojektowana na ~10⁷ FFE) | raport G0 §4.1, §5a |
| 2026-11-17 | Wiedza w linkage piramidy silniej niż kara +1 dla par nieznanych | raport G0 §4.4, §5a |
| 2026-11-17 | Harmonogram 1/x „zaufany” (start jakby wywołania 1–2 przeszły weryfikację) dla grafu-hipotezy | G1-2 (`v006-g1-decisions.md`) |
| 2026-11-17 | Test usuwania krawędzi (zasiana zależność jako hipoteza) | G1-4 |
| 2026-11-17 | FIHC nie do pełnego optimum z każdego nowego rozwiązania (budżet zjada jedno rozwiązanie) | raport G0 §3, §5a |
| 2026-11-18 | Wiedza w inicjalizacji: pierwsze rozwiązania / start FIHC z konfiguracji wynikających z grafu (KBOA: główny zysk z wstrzyknięcia klastrów do populacji początkowej, nie z kary w modelu) | `v006-g0-literature.md` §7 (Schwarz, Očenášek 2000) |
| 2026-11-18 | Climber w stylu MO-P3 z losowym w i eVIG dla danego w (BO-DGGA, BONM) zamiast dominancji i sumy VIG | `v006-g0-literature.md` §7 (FOGA'25) |
| 2026-11-22 | f1 na NHB jako średnia z 3 seedów (222, 555, 888) zamiast seeda 222: mniej szumu, spójność z FCNet / NB201. Zmienia instancję NHB → przeliczenie **wszystkich** ramion na NHB (nie tylko wariantów P3-eLyMPuS) i nowy front IGD+. Przed decyzją: zmierzyć różnicę frontów i rankingów seed 222 vs średnia (sekundy CPU) | G1 D7-1 opcja (b) (`v006-g1-decisions.md`) |
| 2026-11-24 | Skrót binarny w teście niemonotoniczności: sprawdzać tylko pozycje, którymi różnią się dwa osobniki, binarnie, zamiast pełnego porządku wartości (G1-V12). M. Przewoźniczek: „To nie jest idealne rozwiazanie ale to skrót” | U-3a, U-5 (3) (`v006-g1-decisions.md`), decyzja autora 2026-11-24 |

## Następny artykuł (poza tym artykułem; decyzja autora 2026-11-18)

| Data | Pomysł | Skąd |
|---|---|---|
| 2026-11-18 | HPO+NAS dla trenowania LLM-ów z P3Net-eLyMPuS i bazą wiedzy. Argument autora: wiedza o trenowaniu LLM-ów to jedna z największych baz wiedzy, więc dobry test realności podejścia w praktyce. Do sprawdzenia: przegląd literatury o zależnościach HP w LLM-ach (reguły skalowania, LR od szerokości — niesprawdzone, brak źródeł w repo); spodziewane: baza zależności realna (wiedza typu R1), baza niezależności nadal bez źródeł (R4); reguły warunkowe → wpisy z warunkami obowiązywania; brak tablic, zmienne ciągłe (dyskretyzacja pod eLyMPuS) | dyskusja nad `v006-g0-domain-knowledge.md` (A.2), 2026-11-18 |
| 2026-11-18 | LLM jako źródło bazy wiedzy (zamiast / obok człowieka): kontrola halucynacji (groźne dla wiedzy o niezależności), wycieku (LLM mógł widzieć wyniki benchmarków) i powtarzalności (model, prompt). Literatura do przeczytania: CoLLM-NAS (PDF w `notes/articles/NAS/`), KEGNAS, LEAF | jw. |
