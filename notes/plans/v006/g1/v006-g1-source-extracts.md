# v006 G1: wyciąg ze źródeł statystycznych i gray-box

Data: 2026-11-23. Źródła: PDF-y przeniesione z `notes/articles/todo`. Cytaty są dosłowne, a tam, gdzie OCR zniekształcił symbole, odtworzone symbole są w nawiasach kwadratowych. Oznaczenia: [SPR] · NIESPRAWDZONE · [MÓJ WNIOSEK] · [MÓJ RACHUNEK].

**Romano i in. 2006:** pełny artykuł, zob. §7.

## 1. Co wynika dla v006

1. **Test (B) ma źródło dla jednej warstwy** (Konietschke, Pauly 2012). Łączenie warstw jest naszą adaptacją.
2. **Korekta Holma dla {H2, H3} jest zgodna ze źródłem** (Holm 1979). Bramka H1 przed Holmem jest naszą konstrukcją.
3. **Obciążenie T ma źródło analityczne** (Cliff 1993, wzór 11 i zdanie pod nim). Nasze T′ to dokładnie d_b Cliffa, nieobciążony estymator δ. ~~Decyzja „werdykty na T, T′ obok” pozostaje w mocy, ale jej przesłanka się zmieniła: **[otwarte]**, zob. §6.~~ → Po próbie przejścia na T′ werdykty zostają na T, a T′ jest raportowane obok (rejestr R3-T), zob. §6.
4. **Odrzucenie testu (d) bez studentyzacji ma źródło** (Konietschke, Pauly 2012, s. 1362).

## 2. Holm 1979

*S. Holm, A Simple Sequentially Rejective Multiple Test Procedure, Scandinavian Journal of Statistics 6(2), 65–70.* `holm1979simple`. PDF: `notes/articles/methodology`.

- **Procedura [SPR, s. 67, schemat 1]:** uporządkowane poziomy R₍₁₎ ≤ … ≤ R₍ₙ₎ porównujemy kolejno z α/n, α/(n − 1), …, i zatrzymujemy się przy pierwszym braku odrzucenia. „The test is performed by starting at the top of the scheme and going down step by step until no further rejection can be done.”
- **Gwarancja [SPR, s. 67]:** „Theorem 1. The sequentially rejective Bonferroni test described by scheme I has the multiple level of significance [α] for free combinations.”
- **Mapowanie na v006 [MÓJ WNIOSEK]:** dla {H2, H3} mniejsze p ≤ 0,025, potem drugie p ≤ 0,05 (R2-D1). To dokładnie schemat 1 dla n = 2.
- **Czego źródło nie obejmuje:** bramki H1 ani wymogu znaku. Kontrola FWER całej procedury to nasz argument z testu domkniętego (`f4` R2-D1) i symulacja. Twierdzenie zakłada testy o poziomie α, a ~~(B) ma w jednym układzie rozmiar do 0,0580 (A1).~~ → (B) ma w jednym układzie FWER 0,0580 i 0,05985 w dwóch przebiegach, łącznie ≈ 0,0589 (A1).

## 3. Cliff 1993

*N. Cliff, Dominance Statistics: Ordinal Analyses to Answer Ordinal Questions, Psychological Bulletin 114(3), 494–509.* `cliff1993dominance`. PDF: `notes/articles/methodology`.

- **Remisy [SPR, s. 495]:** remisy są liczone „as neither higher nor lower but are included in the total number of comparisons, mn”. Zgodne z naszym sign(0) = 0.
- **Granica przy remisach [SPR, s. 495]:** „where there are ties, and g is the probability that an x is not tied with a y, the range for [δ] is -g to g”. To ogólna postać naszej granicy |δ̂_k| ≤ B_k = 1 − s_k². Sama postać B_k z udziału identycznych par jest naszym rachunkiem.
- **Dane sparowane [SPR, s. 501]:** d ze wszystkich n² porównań „combines information on within-pair changes with between-pair changes”.
- **Estymator bez par własnych [SPR, s. 502, wzór 11]:** d_b = Σ_{i≠j} d_ij / (n(n − 1)), „which is a U statistic with expectation [δ]”.
- **Obciążenie [SPR, s. 502]:** „A d defined to include the d_ii has expectation [δ_w + (n − 1)δ]/n”.
- **Mapowanie na v006 [MÓJ WNIOSEK]:** T w warstwie to d z porównaniami i = j, więc E[T] − δ = (δ_w − δ)/n. T′ = (nT − D)/(n − 1) to d_b. Wyjaśnia to obciążenie 0,005–0,006 przy ρ = 0,95 z porównania-3 §5.
- **Wariancja:** Cliff podaje dla d_b własny estymator (wzór 16, s. 502). Nie jest to nasze V_k i nie porównywałem ich liczbowo: NIESPRAWDZONE.

## 4. Konietschke, Pauly 2012

*F. Konietschke, M. Pauly, A studentized permutation test for the nonparametric Behrens-Fisher problem in paired data, Electronic Journal of Statistics 6, 1358–1372.* `konietschke2012studentized`. PDF: `notes/articles/methodology`. Pełny opis zgodności: wpis R3-KP w rejestrze.

- **Statystyka [SPR, s. 1361, wzory 2.2–2.3]:** Z_k = n⁻¹(R_k,2 − R⁽²⁾_k,2 − R_k,1 + R⁽¹⁾_k,1), σ̂² = empiryczna wariancja Z_k, M_n = n^{1/2}(p̂ − 1/2)/σ̂.
- **Zgodność [MÓJ RACHUNEK]:** nasze z dla jednej warstwy = M_n, największa różnica 7,5·10⁻¹⁵ na 2 000 zbiorów z remisami (seed 20261123).
- **Dlaczego studentyzacja [SPR, s. 1362]:** rozkład statystyki i jej rozkład permutacyjny bez studentyzacji „differ under heteroscedasticity, and a valid level α test can not be achieved in this setup”. To źródło dla odrzucenia (d) przy różnym rozrzucie ramion.
- **Test [SPR, s. 1362–1363]:** niezależne zamiany w obrębie pary, statystyka studentyzowana od nowa. Twierdzenia 1 i 2: test asymptotycznie dokładny przy H0: p = 1/2, przy założeniu **σ² > 0**.
- **Mała próba [SPR, s. 1360]:** test Munzela bez permutacji „tends to maintain the type-I error level quite accurately when n ≥20”. U nas n = 60 na warstwę.
- ~~**Czego źródło nie obejmuje:** K warstw, reguły SE = 0 (u nich σ² > 0 jest założeniem) ani T′.~~ → **Czego źródło nie obejmuje:** K warstw ani T′. Twierdzenia zakładają σ² > 0, a Remark 2 (PDF s. 6, nadruk 1363) zaleca zastąpić σ̂ lub σ̂τ równe 0 przez 1/n. Nasza reguła SE = 0 jest inna.

## 5. Pozostałe pozycje

- **Amro, Konietschke, Pauly, *Multiplication-Combination Tests for Incomplete Paired Data*.** Dotyczy par z brakami. Opisuje statystykę Munzela (PDF s. 5–6), ale wzór 3.2 czytany dosłownie daje wartość 2n razy większą od M_n [MÓJ RACHUNEK]. **Nie używamy jej jako źródła** i nie dodajemy do `refs.bib`.
- **Chicano, Whitley, Tinós, *Efficient Hill-Climber for Multi-Objective Pseudo-Boolean Optimization*, arXiv 1601.07596.** Def. 7 (PDF s. 5): ruch „strong improving” nie pogarsza żadnego celu i poprawia co najmniej jeden. To ta sama reguła co przyjęcie ruchu przy dominacji w naszym FIHC, u nich dla maksymalizacji. Praca nie omawia problemu „middle”, więc nie potwierdza punktu 5 maila. Na razie bez cytowania i bez wpisu w `refs.bib`.
- **Whitley, *Mk Landscapes, NK Landscapes, MAX-kSAT*, GECCO'15.** Już w `refs.bib` (`whitley2015mk`) i w `chapters/related_work/positioning.tex:16`. Nic nowego dla G1.

## 6. T czy T′: rozstrzygnięte 2026-11-23 (rejestr R3-T)

**Decyzja autora: W1, werdykty zostają na T, a T′ jest raportowane obok.** Test (B) na T′ przekroczył ustalony próg FWER (0,0631 > 0,060), przy T = 0,05985 na tych samych zbiorach (`v006-g1-validation-fixes-4-addendum-7.md`). Tekst niżej to stan sprzed próby.

**Czy werdykty liczyć na T, czy na T′ = d_b?** Obecna decyzja (T/T′, 2026-11-23): werdykty na T, bo tylko T miało sprawdzony rozmiar, moc i TOST. Cliff pokazuje, że T jest obciążone, a d_b nie.

- **Zostawić T:** 0 kosztu. Przy wysokim ρ T zawyża |δ| o ≈ 0,005 i czyni TOST bardziej zachowawczym. Tekst musi to ujawnić, a T′ jest raportowane obok.
- **Przejść na T′:** estymator zgodny ze źródłem, ale trzeba przeliczyć syntetycznie (B), bootstrap, TOST, FWER i etykiety przed zamrożeniem. Koszt: NIESPRAWDZONE, do podania przed startem.

## 7. Romano i in. 2006

*J. Romano, J. D. Kromrey, J. Coraggio, J. Skowronek, Appropriate statistics for ordinal level data: Should we really be using t-test and Cohen's d for evaluating group differences on the NSSE and other surveys?, Annual Meeting of the Florida Association of Institutional Research, 1–3 lutego 2006, Cocoa Beach.* `romano2006appropriate`. PDF: `notes/articles/methodology` (złożony ze skanów 32 stron).

- **Progi [SPR, s. 14–15]:** „with two normal distributions, a difference in means that represents a d effect size of 0.20 will have of delta value of 0.147, a d effect size of 0.50 corresponds to a delta value of 0.33, and a d effect size of 0.80 corresponds to a delta of 0.474”.
- **Skąd [SPR, s. 14]:** „Cohen (1988) presents interpretations of the effect size index d in terms of the non-overlap between two normal distributions.”
- **Użycie w pracy [SPR, s. 17, Tabela 4]:** kryterium dla δ to „Delta > .147”.
- **Etykiety [SPR, s. 19]:** „While both of these values are classified as ‘small’ they are not considered trivial”; poniżej obu progów wartości są „considered someone [sic] negligible”.
- **Zastrzeżenie [MÓJ RACHUNEK]:** przy dwóch rozkładach normalnych δ = 2Φ(d/√2) − 1, więc d = 0,2 / 0,5 / 0,8 daje δ = 0,112 / 0,276 / 0,428. Podane liczby to *non-overlap* U1. δ = 0,147 odpowiada d ≈ 0,26, a δ = 0,33 odpowiada d ≈ 0,60.
- **Kierunek δ:** wzór na s. 12 daje δ > 0, gdy grupa 1 jest wyższa, a opis na s. 14 podaje odwrotną orientację. Z tej pracy bierzemy tylko progi, a orientacja δ jest nasza.
- **Mapowanie na v006 [MÓJ WNIOSEK]:** 0,147 i 0,33 opisujemy jako konwencjonalne progi δ, związane w źródle z efektem small i medium. Nie przypisujemy im wielkości d.
