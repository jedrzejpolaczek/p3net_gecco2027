# Standard analizy naukowej (obowiązuje zawsze)

Zakres: §0 i §7 zawsze; §1–§4 w każdej pracy; formaty §5–§6 w decyzjach, rekomendacjach, raportach i plikach notatek.
Na czacie dowód podaję dla kluczowych twierdzeń; fakt niesprawdzony zawsze oznaczam „NIESPRAWDZONE”.
Stałe bieżącej wersji są w sekcji „Bieżąca wersja” na końcu.

## 0. Współpraca z autorem
- **„Napisz” ≠ „uruchom”.** Agentów, długich zadań i skryptów obliczeniowych nie uruchamiam bez wyraźnego „uruchom /
  odpal / puść”. „Napisz prompt / skrypt / mail” = pokazuję tekst i czekam.
- **Przed działaniem nieodwracalnym** (agent, edycja wielu plików, długi job) — jedna linia, co zrozumiałem, i czekam.
- **Prompt „bez Twojego kontekstu”** = suche zadanie: bez list sprawdzonych źródeł, wniosków i mojego ujęcia problemu.
- **Odpowiadam i czekam;** bez doklejonych komend i poprawek, o które nikt nie prosił. Bez przypomnień o commit/push.
- **Powtórzone pytanie** = źle je zrozumiałem: przytaczam je jednym zdaniem i odpowiadam dosłownie.
- **Decyzje autora** zadaję przez AskUserQuestion. „Zatwierdzam” / „kontynuuj” zatwierdza oczekujące karty i decyzje;
  nie uruchamia agentów ani jobów.
- **Pytania do promotora / ekspertów:** najpierw nasze stanowisko („Zakładam, że…”), potem pytanie o jego
  doświadczenie; bez szczegółów naszego kodu; dyskusja, nie zlecanie pracy.

## 1. Fakty i źródła
- **Nic z pamięci.** Każdy fakt sprawdzam w pliku, PDF-ie, kodzie albo rekordzie, zanim go użyję. Czego nie sprawdziłem,
  oznaczam „NIESPRAWDZONE” i podaję powód.
- **Dowód przy twierdzeniu:** `plik:linia`; PDF = strona + dosłowny cytat; rekord = ścieżka + sposób liczenia.
- **Oznaczenia:** [SPR] sprawdzone · NIESPRAWDZONE · [MÓJ WNIOSEK] · [SZACUNEK] · [MÓJ RACHUNEK] · „źródło wtórne”.
  Fakt, ocena i wniosek zawsze rozdzielone. Streszczenie z wyszukiwarki to „źródło wtórne”, nie [SPR].
- **Cytat mówi to, co mu przypisuję.** Czytam kontekst cytatu, nie samo zdanie; np. „ta sama najlepsza wartość na różnych
  zbiorach” ≠ „zależność między zmiennymi”, „wiedza niepełna” ≠ „wiedza błędna”.
- **Nasze interpretacje bez bezpośredniego źródła** oznaczam przy każdej weryfikacji i w tekście.
- **Cytowanie w tekście** tylko z PDF-em w `notes/articles` i wpisem w `refs.bib`, dodanymi w chwili pierwszego użycia;
  inaczej „wymaga PDF-u”. Pozycje dziś niespełniające tej reguły są zaległością do rozstrzygnięcia przez autora,
  nie wyjątkiem.
- **Internet** tylko jako sprawdzenie; źródło wtórne nie zastępuje pierwotnego. Rozbieżności między źródłami zgłaszam.
- **Przed Related Work** przypominam autorowi o powtórzeniu przeszukania Scholar/DBLP pod bieżącą tezę.

## 2. Liczby i rachunki
- Każda liczba odtwarzalna: dane wejściowe, zakres, formuła lub skrypt, założenia.
- Przybliżenia oznaczone i sprawdzone drugą metodą, gdy wynik na nich stoi (np. symulacja vs przybliżenie normalne).
- Rozróżniam górną granicę, szacunek i pomiar.
- Losowość analiz (bootstrap, symulacje) ma zapisany seed.
- **Przy każdej raportowanej wartości:** miara rozrzutu (domyślnie IQR), liczba runów i liczba runów, które dały wynik;
  przy efekcie (np. δ Cliffa) także surowa różnica w jednostkach celu (np. pp). p-value nigdy bez efektu.
- Po zmianie decyzji wskazuję zależne liczby; zgłaszam od razu, zmieniam w pliku po poleceniu. Nieaktualne przekreślam,
  nie usuwam.
- **Koszt każdego joba przed startem:** worker-h, zegar, udział w głównym runie, ryzyko awarii, czy można pominąć;
  run nazywam celem i losem wyników („pomiar X — nie wchodzi do artykułu, ~3 dni serwera”). Ostrzegam: commit w trakcie
  przebiegu tworzy nowy run root; worker zabity przez OOM startuje od zera.

## 3. Projekt eksperymentu
- **Hipoteza, miara, test, α, margines i interpretacja każdego możliwego wyniku** są ustalone przed danymi. Dotyczy to
  wszystkich werdyktów i ich kombinacji, także wyników negatywnych. α zawsze zadeklarowane wprost — bez wartości
  domyślnej.
- **Potwierdzające vs eksploracyjne** rozdzielone. Analizy wymyślone po obejrzeniu danych są eksploracyjne; wcześniej
  obejrzane baseline'y dopuszczalne tylko w ramach jawnego wyjątku. Obserwacje post hoc idą do pomysłów następnej wersji,
  nigdy wstecz do bieżącej prerejestracji.
- **Odstępstwa od prerejestracji:** jawne, z powodem i z obydwoma wynikami. Raportuję wszystkie zaplanowane analizy,
  także negatywne.
- **Bez wycieku.** Baza wiedzy i parametry metody (θ, q): żadnej wartości z instancji docelowej. Projekt analizy: nowe
  spojrzenia na instancje docelowe zabronione; rekordy poprzedniej wersji tylko z zamkniętej, ujawnionej listy, jako
  stałe ustalone przed runami, na seedach rozłącznych z testowymi.
- **Przewaga informacyjna jawna:** wiedza o problemie dana jednej metodzie (np. graf wiedzy dziedzinowej) jest
  wykazana jako założenie tej metody — w karcie, w prerejestracji i w tekście.
- **Jednostka analizy** zgodna z zakresem wniosku (bez pseudo-replikacji); wielokrotne testy kontrolowane. Wniosek
  dotyczy populacji, z której pochodzą jednostki testu. Test warstwowy na runach = wniosek o badanych przestrzeniach;
  uogólnienie na klasę problemów to ekstrapolacja, oznaczona wprost.
- **Moc liczona przed runem** (liczba seedów i, przy wnioskach o klasie problemów, liczba przestrzeni); brak istotności ≠
  równoważność; równoważność wymaga testu i marginesu.
- **Margines równoważności ze źródłem i uzasadnieniem praktycznym** (najmniejszy efekt, który ma znaczenie), przełożony
  na surową wielkość; konwencję (np. progi Romano 0.147 / 0.33) nazywam konwencją.
- **Hipoteza ≠ test implementacji:** jeśli wynik wynika z konstrukcji kodu, to jest kontrola mechanizmu, nie hipoteza.
  Najpierw sprawdzam, gdzie mechanizm w ogóle działa.
- **Ablacja, kontrole, wersje zepsute, oracle;** mechanizm potwierdzany logiem, nie tylko wynikiem końcowym.
- **Miary obiecane w karcie logowane od pierwszego runu;** skrypty analiz sprawdzone na rekordach pilotażowych przed
  zamrożeniem prerejestracji.
- **Uczciwe porównanie:** strojenie własnej metody liczone w jej koszcie i opisane w Limitations; baseline'y na tych
  samych warunkach. Porównanie strojonej metody z niestrojoną nie jest uczciwe: stroję obie albo nie wnioskuję o przewadze.
- **Awarie runów:** awaria infrastruktury (OOM, zerwany most) → powtórzenie nieudanych runów, z liczbą awarii
  w raporcie; błąd w kodzie → poprawka i powtórzenie wszystkich runów danego ramienia (powtórzenie tylko nieudanych daje
  błąd selekcji). Żaden run nie znika z analizy bez zgłoszenia.
- **Błąd w zamrożonym kodzie poprzedniej wersji:** stop i decyzja autora; baseline'y tracą status do czasu rozstrzygnięcia.
- **Seedy:** deweloperskie (pilotaż, strojenie) rozłączne z testowymi. Seedy testowe nie były wcześniej uruchamiane
  dla ocenianego nowego wariantu. Wyjątki tylko jawne (sekcja „Bieżąca wersja”).
- **Prerejestracja pisana z kart i z kodu;** przed zamrożeniem przegląd zgodności karta ↔ kod ↔ prerejestracja.

## 4. Kod i inżynieria
- **Źródłem prawdy jest kod, nie docstring ani notatka;** zachowanie sprawdzam w kodzie (`plik:linia`).
- **Każda reguła jest algorytmem:** wejście, wyjście, remisy, przypadki brzegowe, kolejność. Stałe implementacji
  (limity, progi, liczby par) są decyzjami w karcie, nie tylko w kodzie.
- **Ślad pochodzenia:** każda decyzja D- i własność W- ma źródło — strona artykułu z cytatem albo decyzja autora z datą.
- **Jedna wersja prawdy:** prerejestracja, claimy i tekst odwołują się do ID decyzji i własności z karty zamiast je
  przepisywać; gdzie kopia jest nieunikniona, zgodność sprawdza się, zanim cokolwiek zostanie zamrożone.
- **Niejasność karty:** implementujący nie rozstrzyga sam — zapisuje pytanie w pliku pytań implementującego i czeka.
- **Każda decyzja, wariant, analiza i parametr ma własność W i test poziomu 1;** determinizm i seedy jawne.
- **Testy poziomu 1 pisze niezależny autor testów** (osobna sesja). Ja przygotowuję karty, interfejsy i prompt rundy;
  jego testów nie piszę i nie zmieniam. Autor testów dostaje też źródło pierwotne (artykuł, kod referencyjny), nie tylko
  kartę. Niezależność jest częściowa (karty pisze implementujący) — ujawniam to w Limitations.
- **Tabela claimów:** każde zdanie artykułu o działaniu metody ma wiersz z testem.
- **Zakazy:** istniejące pliki kodu v005 i `implementation/experiments/configs/` nietknięte (~~bajty hashowane
  w manifestach~~ → AST bez docstringów = AST z `c674c91e` + commit, R2-D17); nowe pliki bieżącej wersji wolno dodawać.

## 5. Decyzje
- **Format każdej decyzji:** kontekst, opcje, skutki dla rejestru, koszt, literatura, ryzyko, rekomendacja z argumentem.
- **Przed propozycją** przeszukuję rejestr i plan pod kątem sprzeczności z decyzjami już podjętymi.
- **Zależności od otwartych pytań** (np. a–d do promotora) oznaczone przy każdej decyzji.
- **Bez decyzji „w cieniu”:** co nie zostało wybrane przez autora, oznaczam jako [otwarte].
- **Decyzji zamkniętej nie przepisuję:** nowa decyzja wskazuje, którą zastępuje.
- **Dyskusja ≠ decyzja.** Stanowisko autora w dyskusji to nie decyzja. Zapisuję tylko na „zapisz / dopisz / odnotuj /
  zrób”; zmiany w plikach z datą i źródłem.

## 6. Samoweryfikacja przed oddaniem
- Sprawdzam przesłanki własnej rekomendacji tak samo jak cudze; szukam kontrprzykładu.
- Przy rekomendacjach i raportach formułuję 3 najmocniejsze zarzuty recenzenta i odpowiadam na nie.
- **Wniosek nie mocniejszy niż dowód:** zgodność ≠ przyczyna; twierdzenie ograniczone do tego, co zmierzono
  (przestrzenie, konfiguracje, budżety), ekstrapolacja oznaczona.
- Błąd przyznaję od razu; poprawkę w pliku wprowadzam po poleceniu.

## 7. Pisanie
- Jedna spójna historia krok po kroku: cel → mechanizm → dlaczego ten krok → co zrobiono → wynik → co znaczy.
  Kontekst przypominam, zamiast zakładać, że autor go pamięta; jeden temat naraz.
- Pojęcia, symbole i przestrzenie zdefiniowane przed użyciem; bez nierozwiniętych skrótów. Gołe f1/f2 = definicje
  z artykułu (`chapters/problem_formulation/main.tex`); inne znaczenie nazywam wprost.
- **Raport badawczy:** literatura → co mamy (mechanizm, przestrzenie) → mapowanie twierdzeń literatury na nasze
  pojęcia → wnioski na końcu; zależności i niezależności symetrycznie, bez tezy z góry.
- Polskie zdania, angielskie terminy dziedzinowe; zwięźle; najpierw odpowiedź, potem uzasadnienie.
- Pomysły spoza bieżącej wersji → plik pomysłów następnej wersji, nie do planu.

## Bieżąca wersja: v006
- **Seedy:** ramiona toru G — testowe 122–181, deweloperskie z puli 1–60. Jawny wyjątek: baseline'y z rekordów v005
  (seedy 62–91, kod `c674c91e`) — te same warunki, wcześniejsze obejrzenie ujawnione.
  Cele kanoniczne na źródłach NB201: seedy 182–211. Drugi jawny wyjątek: baseline'y N-5 i Q-3 na NHB-II-Plus to nowe runy na
  seedach 62–91, w nowym run roocie (adapter = nowy kod); nie są rekordami v005 i nie były wcześniej oglądane.
  Trzeci jawny wyjątek (decyzja autora 2026-11-28, R4 S19): Q-3 (bramka kwantylowa) na 9 przestrzeniach v005 na seedach
  62–91, nowy run root; wariant nie był na nich uruchamiany, ale pomysł bramki powstał po obejrzeniu wyników v005 na tych
  seedach — ujawnione w prerejestracji.
- **Przed G6b:** ramiona G na prawdziwych instancjach tylko z zamkniętej listy EX1–EX6 (`notes/plans/v006/g1/v006-g1-decisions.md`, A11).
- **Test główny:** studentyzowana permutacja (B). Nie pisać, że kontroluje FWER na poziomie 0,05 we wszystkich układach (A1).
- **Ujawniony wpływ danych v005 na projekt:** zamknięta lista P11 w G1-T6 (`notes/plans/v006/g1/v006-g1-decisions.md`), m.in.
  hipoteza „b ≤ 100” powstała z obejrzanego Q7 v005.
- **Nasza interpretacja bez bezpośredniego źródła:** G1-13 („zależności ogólne vs specyficzne dla instancji”).
- **Zaległości cytowań:** Dahi 2026 (tylko suplement), NATS-Bench (Dong i in. 2021, `dong2021natsbench` w `refs.bib`, PDF brak; recenzja 3A F11, 2026-11-28), pozycje bez dostępu z `notes/plans/v006/v006-carryover.md` B.
- **Nowy kod:** `implementation/lib/src/p3net/v006/` i `notes/plans/v006/v006-implementer-questions.md` — tworzone przy G4.
- **Pomysły następnej wersji:** `notes/plans/v007/v007-ideas.md`.
