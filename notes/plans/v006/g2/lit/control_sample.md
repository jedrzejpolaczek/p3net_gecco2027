# Kontrola przesiewu — próbka do niezależnej oceny autora

Seed 20261125; 53 pozycji (PT 27, W 26; pula z zapisanym streszczeniem: PT 114, W 107). **Nie otwieraj `control_key.csv` przed oceną.**

**Co wpisać:** w nawias [ ] przy każdej pozycji wpisz **PT** albo **W**.
- **PT („do pełnego tekstu”)** — streszczenie sugeruje, że praca mierzy, jak dwie nasze zmienne działają razem
  (interakcja), albo podaje regułę łączącą dwie nasze zmienne, i nie jest to pewny pomiar na naszej instancji
  docelowej. Nasze zmienne: learning rate (LR), batch size, weight decay (WD), momentum, optymalizator, dropout,
  szerokość sieci, augmentacja danych, harmonogram LR, operacje w komórce, funkcja aktywacji; dla f2: czas / energia.
  Prace tylko o transformerach/LLM są dopuszczalne.
- **W („wykluczona”)** — nic dla żadnej pary naszych zmiennych: przegląd, nowa metoda bez pomiaru pary, zastosowanie,
  para zmiennych, których nie mamy (np. warmup, BN, głębokość), albo pomiar na naszych instancjach docelowych.
- W razie wątpliwości — PT.

Streszczenia przetłumaczone na polski przez Claude'a (2026-11-25, na prośbę autora); tytuły w oryginale. Tłumaczenie
robi osoba, która wcześniej przesiewała — do odnotowania w Limitations (częściowa niezależność kontroli).

## 1. [ ] Learning Rates as a Function of Batch Size: A Random Matrix Theory Approach to Neural Network Training

Badamy wpływ mini-batchy na krajobraz funkcji straty głębokich sieci przy użyciu teorii macierzy losowych. Pokazujemy, że skrajne wartości własne Hesjanu liczonego na batchu są większe niż Hesjanu empirycznego; podobne wyniki wyprowadzamy dla przybliżenia Gaussa-Newtona. Z twierdzeń wyprowadzamy analityczne wyrażenia na maksymalny learning rate jako funkcję batch size, co daje praktyczne reguły dla SGD (skalowanie liniowe) i metod adaptacyjnych, np. Adama (skalowanie pierwiastkowe), dla gładkich, niewypukłych sieci. Skalowanie liniowe dla SGD wyprowadzano wcześniej przy mocniejszych założeniach, które uogólniamy; reguła pierwiastkowa dla optymalizatorów adaptacyjnych jest według naszej wiedzy nowa. Weryfikujemy to na architekturach VGG/WideResNet na CIFAR-100 i ImageNet. Na podstawie analizy podpróbkowanego Hesjanu budujemy metodę doboru learning rate i momentum w trakcie treningu, która daje dobre wstępne wyniki na CIFAR-100.

## 2. [ ] Optimization for deep learning: theory and algorithms

Kiedy i dlaczego sieć neuronową da się skutecznie wytrenować? Artykuł przeglądowy o algorytmach i teorii optymalizacji sieci. Najpierw omawiamy eksplodujące/zanikające gradienty i szerzej niekorzystne widmo, oraz rozwiązania praktyczne: staranną inicjalizację i normalizację. Następnie przeglądamy ogólne metody optymalizacji (SGD, metody adaptacyjne, metody rozproszone) i wyniki teoretyczne dla nich. Na koniec przeglądamy badania nad globalnymi aspektami treningu: złe minima lokalne, łączność modów, hipoteza loterii, analiza nieskończonej szerokości.

## 3. [ ] Enhanced Fine-Tuning Optimization for Real-Time Fire and Smoke Detection Using a YOLOv9 Architecture with a Comprehensive Ablation Analysis

Ogień i dym to poważne zagrożenia w środowisku przemysłowym i miejskim, wymagające wczesnej detekcji w czasie rzeczywistym. Dotychczasowe prace stosują domyślne konfiguracje treningu albo zmieniają architekturę, a systematyczne badanie dostrajania — w szczególności efektów interakcji między wyborem optymalizatora, głębokością zamrażania warstw, polityką learning rate i augmentacją ukierunkowaną na domenę — jest niedostatecznie zbadane. Proponujemy czteroskładnikowy schemat dostrajania YOLOv9c: SGD z momentum, zamrożenie pierwszych 10 warstw, cosine annealing z liniowym warmupem oraz augmentację dopasowaną do ognia i dymu. Wkładem nie są same techniki, lecz ablacyjna kwantyfikacja ich wkładów indywidualnych i interakcyjnych. Eksperymenty na 35 000 obrazów. Model osiąga 78,0% precyzji, 76,0% czułości i F1 77,0% przy 30,2 FPS, lepiej niż Faster R-CNN, ResNet, YOLOv8m i YOLOv10m. Ablacja pokazuje, że SGD z momentum daje największą poprawę indywidualną (+4,2% F1), a poprawa łączna (+6,3%) przekracza sumę wkładów indywidualnych, co wskazuje na dodatnie efekty interakcji.

## 4. [ ] Disentangling Adaptive Gradient Methods from Learning Rates

Badamy czynniki zakłócające ocenę algorytmów optymalizacji w deep learningu. Przede wszystkim przyglądamy się, jak metody adaptacyjne oddziałują z harmonogramem learning rate — hiperparametrem trudnym do strojenia, o dużym wpływie na zbieżność i uogólnianie. Wprowadzamy eksperyment „grafting”, który rozdziela wielkość aktualizacji od jej kierunku, i stwierdzamy, że wiele przekonań w literaturze mogło wynikać z niedostatecznego wyizolowania ukrytego harmonogramu długości kroku. Przedstawiamy też empiryczne i teoretyczne podsumowanie uogólniania metod adaptacyjnych.

## 5. [ ] Adaptive Batch Size Schedules for Distributed Training of Language Models with Data and Model Parallelism

Wybór batch size w treningu dużych modeli wiąże się z dylematem: duży batch poprawia efektywność pamięciową, ale uogólnianie często się pogarsza przez mały szum gradientu. W praktyce trening modeli językowych priorytetyzuje efektywność — stały duży batch albo heurystyczny warmup batch size — co nie adaptuje się do dynamiki treningu. Proponujemy ogólne, uzasadnione teoretycznie adaptacyjne harmonogramy batch size zgodne z równoległością danych i modelu, z implementacją w PyTorch FSDP. Empirycznie przewyższają stały batch i heurystyczny warmup batch size przy pretreningu modeli z rodziny Llama 2 (do 3 mld parametrów). Podajemy też gwarancje zbieżności dla Adama.

## 6. [ ] Interactive Effect of Learning Rate and Batch Size to Implement Transfer Learning for Brain Tumor Classification

Przy klasyfikacji guzów mózgu na małych zbiorach transfer learning daje dobre wyniki, ale zależy od hiperparametrów, w szczególności learning rate (LR), batch size (BS) i ich łącznego wpływu. Większość prac stroi tylko jeden hiperparametr. W pracy użyto macierzy iloczynu kartezjańskiego, by zbadać wpływ obu hiperparametrów i ich interakcji: 56 par (LR, BS), 504 symulacje dla ResNet18, ResNet50 i ResNet101, z optymalizatorami SGDM, Adam i RMSProp. Uzyskano model o dokładności 99,56%. Oba hiperparametry mają istotny wpływ indywidualnie i interakcyjnie, z kompromisem między nimi. ANOVA (test F, p < 0,05) potwierdza istotne efekty główne i istnienie interakcji między hiperparametrami dla kombinacji ich poziomów.

## 7. [ ] Efficient and Joint Hyperparameter and Architecture Search for Collaborative Filtering

Techniki AutoML wprowadzono do projektowania modeli collaborative filtering (CF). Istniejące prace przeszukują albo architektury, albo hiperparametry, ignorując, że są one ze sobą powiązane i powinny być rozważane razem. Proponujemy wspólne przeszukiwanie hiperparametrów i architektury: zawężamy przestrzeń, odrzucając nieprzydatne wartości hiperparametrów na podstawie zrozumienia pojedynczych hiperparametrów, a następnie stosujemy dwuetapowy algorytm (najpierw na podpróbkach danych, potem dostrajanie najlepszych kandydatów na pełnym zbiorze). Eksperymenty pokazują lepsze wyniki niż modele projektowane ręcznie i wcześniejsze modele przeszukiwane.

## 8. [ ] A Bayesian-optimized design for an interpretable convolutional neural network to decode and analyze the P300 response in autism

Odpowiedź P300 w autyzmie (ASD) może służyć jako biomarker i być dekodowana w interfejsach mózg-komputer. Proponujemy interpretowalną CNN (ICNN), której projekt optymalizujemy bayesowsko osobno dla różnych strategii treningu (w obrębie osoby, sesji, między osobami); badamy też transfer learning i łączymy model z techniką wyjaśniania. ICNN jest porównywalna lub lepsza od istniejących CNN, a jednocześnie lżejsza; optymalny projekt zależy od strategii treningu (więcej pojemności przy większej zmienności zbioru). Transfer learning daje lepsze wyniki niż trening od zera. Analiza wskazuje pasmo 2–5,8 Hz i prawostronną asymetrię ciemieniową; cechy z ICNN korelują ze skalą kliniczną ADOS.

## 9. [ ] On the Computational Inefficiency of Large Batch Sizes for Stochastic Gradient Descent

Zwiększanie mini-batcha w SGD może skrócić czas treningu, ale napotyka wyzwania teoretyczne i systemowe. Badamy je, z naciskiem na czas do zbieżności i całkowity koszt obliczeń, w obszernej analizie empirycznej dla wielu architektur i dziedzin (klasyfikacja obrazów, segmentacja, modelowanie języka). Główny wynik: powyżej pewnego batch size czas zegarowy do zbieżności przestaje maleć, zarówno dla straty treningowej, jak i testowej; ta wartość jest zwykle znacznie poniżej możliwości sprzętu. Popularne strategie treningu z dużym batchem przestają działać wcześniej, a punkt załamania zależy bardziej od architektury i złożoności danych niż od rozmiaru zbioru.

## 10. [ ] How Data Augmentation affects Optimization for Linear Regression

Augmentacja danych stała się kluczowym narzędziem, ale obraz tego, jak harmonogramy augmentacji wpływają na optymalizację i oddziałują z hiperparametrami optymalizacji, takimi jak learning rate, jest dopiero w budowie. Analizujemy wpływ augmentacji na optymalizację w wypukłym przypadku regresji liniowej z MSE. Wyznaczamy wspólne harmonogramy learning rate i augmentacji, przy których augmentowany spadek gradientu jest zbieżny, i charakteryzujemy osiągane minimum. Wyniki obejmują dowolne schematy augmentacji i ujawniają złożone interakcje między learning rate a augmentacją nawet w przypadku wypukłym. Podejście ujmuje jednolicie learning rate, batch size i augmentacje (od szumu addytywnego po losowe rzuty).

## 11. [ ] Don't Decay the Learning Rate, Increase the Batch Size

Powszechnie zmniejsza się learning rate w trakcie treningu. Pokazujemy, że zwykle tę samą krzywą uczenia (na zbiorze treningowym i testowym) można uzyskać, zwiększając zamiast tego batch size. Działa to dla SGD, SGD z momentum, Nesterova i Adama; daje tę samą dokładność po tej samej liczbie epok przy mniejszej liczbie aktualizacji. Liczbę aktualizacji można dalej zmniejszyć, zwiększając learning rate ε i skalując batch B ∝ ε. Można też zwiększyć współczynnik momentum m i skalować B ∝ 1/(1−m), choć nieco obniża to dokładność. ResNet-50 na ImageNet: 76,1% w mniej niż 30 minut.

## 12. [ ] Control Batch Size and Learning Rate to Generalize Well: Theoretical and Empirical Evidence

Nie jest jasne, jak stroić hiperparametry, zwłaszcza batch size i learning rate, by zapewnić dobre uogólnianie. Przedstawiamy teoretyczne i empiryczne dowody, że stosunek batch size do learning rate nie powinien być zbyt duży. Dowodzimy ograniczenia PAC-Bayes dla sieci trenowanych SGD, dodatnio skorelowanego z tym stosunkiem. W dużym eksperymencie trenujemy 1600 modeli (ResNet-110, VGG-19; CIFAR-10, CIFAR-100) przy ścisłej kontroli pozostałych zmiennych; korelacje Spearmana na 164 grupach są istotne statystycznie.

## 13. [ ] Building Optimal Neural Architectures Using Interpretable Knowledge

NAS jest kosztowny: przestrzeń przeszukiwania obejmuje ogromną liczbę wyborów, a ocena każdej architektury jest droga. Proponujemy AutoBuild, który uczy się dopasowywać ukryte reprezentacje operacji i modułów architektury do rzeczywistej wydajności architektur, w których występują. Dzięki temu przypisuje interpretowalne oceny ważności modułom — pojedynczym cechom operacji i dłuższym sekwencjom makro-operacji — tak że dobre sieci można budować bez przeszukiwania. Eksperymenty na klasyfikacji, segmentacji i modelach Stable Diffusion pokazują, że z niewielkiego zbioru ocenionych architektur AutoBuild buduje dobre architektury albo zawęża przestrzeń przeszukiwania.

## 14. [ ] When Data Quality Issues Collide: A Large-Scale Empirical Study of Co-Occurring Data Quality Issues in Software Defect Prediction

Modele przewidywania defektów oprogramowania (SDP) zależą od jakości danych. Wcześniejsze prace badały pojedyncze problemy (niezbalansowanie klas, nieistotne cechy) w izolacji. Pierwsza duża analiza w SDP, która bada jednocześnie pięć współwystępujących problemów jakości danych (niezbalansowanie, nakładanie klas, nieistotne cechy, szum atrybutów, obserwacje odstające) na 374 zbiorach i pięciu klasyfikatorach, z analizą interakcji. Współwystępowanie jest prawie powszechne; nakładanie klas jest najbardziej szkodliwe; wyznaczono progi pogorszenia. Żaden klasyfikator nie dominuje we wszystkich warunkach.

## 15. [ ] Data Augmentation in Training CNNs: Injecting Noise to Images

Dodawanie szumu to podstawowe narzędzie augmentacji, ale brak powszechnie przyjętej procedury jego stosowania. Analizujemy wpływ różnych modeli szumu o różnej sile na architektury CNN; siły szumów o różnych rozkładach ujednolicamy miarą SSIM, by umożliwić porównanie. Wyniki są w większości zgodne z powszechnymi przekonaniami, a także dają nowe heurystyki i zalecenia dotyczące dodawania szumu.

## 16. [ ] Convergence of Sharpness-Aware Minimization Algorithms using Increasing Batch Size and Decaying Learning Rate

Algorytm SAM i jego warianty (np. GSAM) poprawiają uogólnianie, znajdując płaskie minima. Wiadomo też, że zwiększanie batch size lub zmniejszanie learning rate pozwala unikać ostrych minimów. Rozważamy GSAM z rosnącym batch size albo malejącym learning rate (np. cosine annealing, liniowy) i dowodzimy jego zbieżności. Numerycznie porównujemy SAM/GSAM z rosnącym i stałym batchem: rosnący batch daje mniejszą ostrość niż stały batch i stały learning rate.

## 17. [ ] A Downsampled Variant of ImageNet as an Alternative to the CIFAR datasets

Pełny ImageNet jest kosztowny dla eksperymentów (projektowanie algorytmów, przeszukiwanie architektur, strojenie hiperparametrów), więc proponujemy jego zmniejszoną wersję: ImageNet32×32 (oraz 64×64 i 16×16) — te same klasy i obrazy, tylko w niższej rozdzielczości. Eksperymenty są znacznie szybsze, a własności zbiorów w odniesieniu do optymalnych hiperparametrów wydają się podobne.

## 18. [ ] AgEBO-tabular: joint neural architecture and hyperparameter search with autotuned data-parallel training for tabular data

Budowa dobrych modeli dla dużych danych tabelarycznych jest trudna. NAS wymaga długiego czasu oceny każdej architektury; trening równoległy po danych może pomóc, ale w prostej wersji obniża dokładność. Proponujemy AgEBO-Tabular, łączący Aging Evolution (przeszukiwanie architektur) z asynchroniczną optymalizacją bayesowską (przeszukiwanie hiperparametrów treningu równoległego). Ocena na dwóch dużych zbiorach tabelarycznych z projektu ECP-CANDLE.

## 19. [ ] An empirical study of cyclical learning rate on neural machine translation

Optymalizator i learning rate są często wybierane bez namysłu, choć są kluczowe dla szybkiej zbieżności do dobrego minimum. Inspirując się sukcesem cyklicznego learning rate w wizji komputerowej, badamy jego zastosowanie do treningu transformerów w tłumaczeniu maszynowym. Eksperymenty pokazują, że wybór optymalizatora i związanej z nim cyklicznej polityki learning rate ma istotny wpływ na wyniki; podajemy wytyczne stosowania cyklicznego learning rate w tłumaczeniu maszynowym.

## 20. [ ] Deconstructing What Makes a Good Optimizer for Language Models

Porównujemy SGD, Adafactor, Adam, Lion i Sophia w autoregresyjnym modelowaniu języka dla różnych rozmiarów modeli, hiperparametrów i wariantów architektury. Poza SGD wszystkie działają porównywalnie, zarówno w optimum, jak i w szerokim zakresie hiperparametrów; wybór optymalizatora może więc kierować się pamięcią i prostotą implementacji. Badamy dwa uproszczenia Adama: Signum (odzyskuje wydajność i stabilność Adama względem hiperparametrów) oraz Adalayer (warstwowy wariant) — adaptacyjność ostatniej warstwy i parametrów LayerNorm jest konieczna dla zachowania wydajności i stabilności względem learning rate.

## 21. [ ] How to set AdamW's weight decay as you scale model and dataset size

Skalowanie optymalnego weight decay w AdamW wraz z rozmiarem modelu i danych jest słabo poznane. Pokazujemy, że wagi uczone przez AdamW to średnia wykładnicza (EMA) ostatnich aktualizacji; kluczowy jest czas uśredniania EMA. Optymalny czas uśredniania (w epokach) jest w przybliżeniu stały przy zmianie rozmiaru modelu i danych. Przy danym learning rate czas uśredniania jednoznacznie wyznacza weight decay; zatem przy większym zbiorze optymalny weight decay powinien maleć, a przy większym modelu rosnąć (jeśli learning rate skaluje się wg μP). Weryfikacja na ResNet-18 i ViT (CIFAR-10, ImageNet) oraz NanoGPT. W trakcie treningu skalowanie learning rate wg μP dla AdamW przestaje działać, jeśli weight decay nie jest odpowiednio skalowany.

## 22. [ ] A Comprehensive Survey on Hardware-Aware Neural Architecture Search

Przegląd metod NAS uwzględniających sprzęt (HW-NAS), które w optymalizacji wielokryterialnej biorą pod uwagę opóźnienie, zużycie energii, pamięć itp. Kategoryzujemy prace według przestrzeni przeszukiwania, strategii przeszukiwania, technik przyspieszania i sposobów szacowania kosztu sprzętowego; omawiamy wyzwania i kierunki badań.

## 23. [ ] Your LR Schedule May Not Be Principled: Effective Learning Rate Scheduling in Weight-Normalized Training

Trening z normalizacją wag (WN) staje się alternatywą dla klasycznego weight decay (WD). Stwierdzamy, że trajektoria efektywnego learning rate (ELR) wyjaśnia większość różnic w dynamice straty między WN a WD; dopasowanie trajektorii ELR krok po kroku zrównuje krzywe straty. Harmonogram powinien więc celować w ELR, a nie w nominalny learning rate. Wyprowadzamy optymalny zanik 1/√t i proponujemy harmonogram AIR. Eksperymenty na pretreningu MoE (128 i 500 mld tokenów) pokazują przewagę AIR nad cosine; przeniesienie trajektorii ELR do WD odtwarza tę samą poprawę.

## 24. [ ] Optimal Linear Decay Learning Rate Schedules and Further Refinements

Harmonogramy learning rate stosowane w praktyce słabo przypominają te zalecane przez teorię. Dajemy dokładniejszą analizę harmonogramów dla szerokiej klasy algorytmów (w tym SGD): w analizie najgorszego przypadku optymalny jest zanik liniowy (krok ∝ 1 − t/T). Na podstawie obserwowanych norm gradientu wyprowadzamy harmonogramy dopasowane do zadania, które same wykazują warmup i szybkie wygaszanie pod koniec. Ocena na 10 problemach, serii LLM i regresji logistycznej: zanik liniowy jest lepszy od powszechnych domyślnych harmonogramów, w tym cosine.

## 25. [ ] Omnigrok: Grokking Beyond Algorithmic Data

Grokking — uogólnianie pojawiające się długo po przeuczeniu — analizujemy przez krajobraz straty: przyczyną jest niedopasowanie straty treningowej i testowej w funkcji normy wag („mechanizm LU”). Wyjaśnia to wiele aspektów grokkingu: zależność od rozmiaru danych, od weight decay, pojawianie się reprezentacji. Indukujemy grokking na obrazach, języku i cząsteczkach oraz eliminujemy go dla danych algorytmicznych.

## 26. [ ] ARLBench: Flexible and Efficient Benchmarking for Hyperparameter Optimization in Reinforcement Learning

Hiperparametry są kluczowe w uczeniu ze wzmocnieniem (RL), a ocena metod automatycznego strojenia jest kosztowna. Proponujemy ARLBench — benchmark HPO dla RL z reprezentatywnym podzbiorem zadań, pozwalający porównywać metody przy ułamku dotychczasowego kosztu obliczeń; udostępniamy też duży zbiór danych o krajobrazach hiperparametrów.

## 27. [ ] Large Batch Training of Convolutional Networks

Przy treningu z równoległością po danych batch size rośnie wraz z liczbą węzłów, a duży batch często obniża dokładność. Twierdzimy, że obecna recepta (liniowe skalowanie learning rate z warmupem) nie jest dość ogólna i trening może się rozbiegać. Proponujemy LARS (warstwowo adaptacyjne skalowanie learning rate). Z LARS skalujemy AlexNet do batcha 8K, a ResNet-50 do 32K bez utraty dokładności.

## 28. [ ] Training trajectories, mini-batch losses and the curious role of the learning rate

Badamy zachowanie funkcji straty na ustalonych mini-batchach wzdłuż trajektorii SGD: jest zaskakująco wypukła — dla ResNet daje się modelować funkcją kwadratową, a bardzo niską stratę można osiągnąć jednym krokiem przy dostatecznie dużym learning rate. Prosty model relacji gradientów mini-batchy i pełnego batcha pozwala odkryć równoważność między uśrednianiem iteratów a konkretnymi harmonogramami learning rate (EMA, SWA). Model przewiduje, że uśrednienie dwóch odległych punktów znacząco poprawia dokładność; weryfikacja na ImageNet.

## 29. [ ] Amos: An Adam-style Optimizer with Adaptive Weight Decay towards Model-Oriented Scale

Przedstawiamy Amos — optymalizator w stylu Adama z teoretycznie uzasadnionym adaptacyjnym zanikiem learning rate i weight decay; wykorzystuje informację o modelu do wyznaczenia początkowego learning rate i harmonogramów zaniku. Przy pretreningu BERT i T5 zbiega szybciej niż AdamW (lepsza strata w ≤70% kroków i czasu) przy ≤51% pamięci na stan optymalizatora.

## 30. [ ] Effective and Efficient Dropout for Deep Convolutional Neural Networks

Wiele prac pokazuje, że standardowy dropout jest nieskuteczny lub szkodliwy w CNN. Przypisujemy to konfliktowi między losowością dropoutu a następującą po nim Batch Normalization; proponujemy umieszczanie dropoutu przed konwolucją zamiast przed BN albo zastąpienie BN przez Group Normalization, oraz wariant Drop-Conv2d. Eksperymenty na CIFAR, SVHN i ImageNet pokazują znaczną poprawę względem obecnych CNN, głównie dzięki lepszej regularyzacji.

## 31. [ ] An Empirical Model of Large-Batch Training

Granice treningu z dużym batchem różnią się między dziedzinami (od dziesiątek tysięcy na ImageNet po miliony w RL), a brak zrozumienia, dlaczego, i jak dobrać batch size w nowej dziedzinie. Pokazujemy, że prosta statystyka — skala szumu gradientu — przewiduje największy użyteczny batch size w wielu dziedzinach (MNIST, SVHN, CIFAR-10, ImageNet, Billion Word, Atari, Dota, autoenkodery). Skala szumu rośnie w trakcie treningu i zależy od rozmiaru modelu głównie przez jego lepszą wydajność. Teoria opisuje też kompromis między efektywnością obliczeń a czasem.

## 32. [ ] Relationship between Batch Size and Number of Steps Needed for Nonconvex Optimization of Stochastic Gradient Descent using Armijo Line Search

Analiza zbieżności SGD z learning rate wyznaczanym wyszukiwaniem liniowym Armijo dla problemów niewypukłych: liczba kroków potrzebnych do optymalizacji jest malejącą wypukłą funkcją batch size, a koszt obliczeń gradientów (SFO) jest wypukłą funkcją batch size — istnieje krytyczny batch size minimalizujący ten koszt. Wyniki numeryczne dla sieci głębokich potwierdzają teorię.

## 33. [ ] A surrogate-assisted highly cooperative coevolutionary algorithm for hyperparameter optimization in deep convolutional neural networks

Wydajność CNN silnie zależy od hiperparametrów architektury, a ich optymalizacja jest wielowymiarowa i kosztowna. Proponujemy SHCHO dla CNN o strukturze łańcuchowej: dekompozycja sieci na nakładające się pod-sieci zgodnie z nakładającą się strukturą interakcji hiperparametrów, a następnie kooperacyjna optymalizacja tych podzbiorów (koordynacja makro i mikro na częściach wspólnych), wspomagana modelem zastępczym. Eksperymenty na dwóch zbiorach klasyfikacji obrazów pokazują znaczną poprawę CNN.

## 34. [ ] How Width Scaling Affects Neural Networks: Generalization, Optimal Hyperparameters, Feature Learning and Beyond

Rozprawa o własnościach sieci przy skalowaniu szerokości (teoria nieskończonej szerokości i weryfikacja empiryczna). (1) Kiedy przeuczenie szerokich sieci w parametryzacji NTP może dobrze uogólniać. (2) Parametryzacje zależne od szerokości dla SAM: proponowana μP² przenosi jednocześnie optymalny learning rate i promień perturbacji z małej na dużą szerokość (MLP i ResNet na CIFAR-10, ViT na ImageNet). (3) Standardowa parametryzacja (SP) z jednym learning rate strojonym na każdej skali: empirycznie optymalny learning rate maleje ze szerokością znacznie wolniej, niż przewiduje teoria; kluczowa jest funkcja straty cross-entropy. Wniosek: zależność od szerokości jest przewidywalna, a poprawne skalowanie ma duży wpływ na transfer hiperparametrów.

## 35. [ ] Regularization and Optimization strategies in Deep Convolutional Neural Network

Artykuł o teoretycznych podstawach i formułach matematycznych najczęściej stosowanych strategii regularyzacji i optymalizacji w CNN, które pomagają w problemach wolnej zbieżności, minimów lokalnych i przeuczenia.

## 36. [ ] Multi-Objective Hyperparameter Optimization in Machine Learning—An Overview

Wprowadzenie do wielokryterialnej optymalizacji hiperparametrów (np. dokładność plus czas predykcji, rzadkość, sprawiedliwość, interpretowalność, odporność) i przegląd strategii z algorytmów ewolucyjnych i optymalizacji bayesowskiej, z przykładami zastosowań.

## 37. [ ] Can Adjusting Hyperparameters Lead to Green Deep Learning: An Empirical Study on Correlations between Hyperparameters and Energy Consumption of Deep Learning Models

Badamy wpływ hiperparametrów na zużycie energii przez modele DL. Operatorami mutacji symulujemy zmiany hiperparametrów (np. liczby epok, learning rate), trenujemy modele oryginalne i zmutowane i mierzymy energię oraz wydajność, także przy treningu wielu modeli równolegle. Na pięciu modelach: wiele hiperparametrów jest (dodatnio lub ujemnie) skorelowanych ze zużyciem energii; ich dostosowanie może zmniejszyć zużycie energii bez utraty wydajności; w środowisku równoległym zużycie energii jest bardziej wrażliwe na zmiany.

## 38. [ ] Time Transfer: On Optimal Learning Rate and Batch Size In The Infinite Data Limit

Strojenie hiperparametrów LLM, zwłaszcza learning rate η i batch size B, jest bardzo kosztowne. μP daje reguły transferu η przy rosnącym rozmiarze modelu, ale nie przy rosnącej liczbie danych. Obserwujemy złożoną zależność optymalnego η od budżetu tokenów T, od B i od krytycznego batch size B_crit (który rośnie ∝ T). Optymalny batch size jest dodatnio skorelowany z B_crit: stały batch staje się z czasem nieoptymalny, nawet przy optymalnie skalowanym learning rate. Dynamika optymalnych η i B zachowuje się przy skalowaniu modelu w μP. Wrażliwość straty na learning rate maleje ze wzrostem T.

## 39. [ ] GQNAS: Graph Q Network for Neural Architecture Search

Większość metod NAS zakłada stałą liczbę wejść dla każdej warstwy. Dopuszczamy dowolną liczbę wejść z poprzednich warstw i uchwytujemy korelacje strukturalne między warstwami: architekturę traktujemy jako graf skierowany, a sieć grafową używamy jako funkcję Q w deep Q-network. GQNAS osiąga lepsze wyniki niż kilka nowoczesnych metod.

## 40. [ ] Automatic setting of learning rate and mini-batch size in momentum and AdaM stochastic gradient methods

Skuteczność metod stochastycznego gradientu zależy od doboru hiperparametrów, zwłaszcza learning rate i rozmiaru mini-batcha. Adaptujemy wcześniejszą technikę (adaptacyjne podpróbkowanie + wyszukiwanie liniowe) do SGD z momentum i do Adama, by automatycznie dobierać learning rate i mini-batch. Eksperymenty na funkcjach wypukłych: strojenie jest tańsze niż dobór stałego learning rate i mini-batcha, a zbieżność obiecująca.

## 41. [ ] Exploring the Hyperparameter Landscape of Adversarial Robustness

Analiza wrażliwości treningu adwersarialnego: jego skuteczność zależy od kilku kluczowych hiperparametrów, a powierzchnia odporności względem nich bywa złożona, więc nie ma uniwersalnych ustawień. Te hiperparametry służą do regulowania kompromisu między odpornością a dokładnością; proponujemy podejście HPO maksymalizujące odporność przy ograniczonej utracie dokładności.

## 42. [ ] Hyperparameter Search for Machine Learning Algorithms for Optimizing the Computational Complexity

Strojenie hiperparametrów SVM czterema algorytmami (kolonia pszczół, algorytm genetyczny, Whale Optimization, PSO) i porównanie złożoności obliczeniowej; algorytm genetyczny miał najmniejszą złożoność czasową.

## 43. [ ] Variational Dropout Sparsifies Deep Neural Networks

Rozszerzamy Variational Dropout na nieograniczone współczynniki dropoutu, proponujemy redukcję wariancji estymatora gradientu i raportujemy wyniki z indywidualnym dropoutem dla każdej wagi. Prowadzi to do bardzo rzadkich rozwiązań w warstwach w pełni połączonych i konwolucyjnych: redukcja parametrów do 280 razy (LeNet) i 68 razy (VGG) przy pomijalnym spadku dokładności.

## 44. [ ] On the Relative Impact of Optimizers on Convolutional Neural Networks with Varying Depth and Width for Image Classification

Badamy, jak różne algorytmy optymalizacji wpływają na CNN o różnej szerokości, głębokości i obu naraz: trzy układy architektury w połączeniu z dziewięcioma optymalizatorami (SGD, z momentum, Nesterov, RMSProp, Adam, AdaGrad, AdaDelta, AdaMax, NAdam) na trzech zbiorach. Adam i NAdam najlepiej działały odpowiednio z szerszymi i głębszymi/szerszymi układami, AdaDelta najgorzej, zwłaszcza przy głębszej architekturze.

## 45. [ ] XNAS: Neural Architecture Search with Expert Advice

Nowa metoda optymalizacji dla różniczkowalnego NAS oparta na teorii predykcji z poradami ekspertów: minimalizuje żal z nieoptymalnego wyboru operacji, dynamicznie eliminuje słabe architektury i wzmacnia dobre, sugeruje wiele learning rate zależnie od informacji w gradientach. Błąd 1,6% na CIFAR-10 i 24% na ImageNet (ustawienie mobilne).

## 46. [ ] Fitness Landscape Analysis Metrics based on Sobol Indices and Fitness- and State-Distributions

Nowe metryki analizy krajobrazu przystosowania: wrażliwość i interakcja zmiennych (na indeksach Sobola) oraz wariancja i skośność (przystosowania i stanu). Obliczone dla ok. 550 ciągłych funkcji testowych w 2, 5 i 10 wymiarach; testy statystyczne pokazują, że ujawniają cechy krajobrazu niewychwytywane przez istniejące metryki.

## 47. [ ] Less Is More: When Data Augmentation Hurts Small CNN Generalization

Systematyczne badanie kumulatywnej hierarchii augmentacji dla małych CNN trenowanych na ograniczonych podzbiorach CIFAR-10 i FashionMNIST: 35 warunków × 10 seedów (350 treningów), siedem poziomów augmentacji, różne rozmiary zbioru treningowego i dwie wielkości sieci (SmallCNN, TinyCNN). Augmentacja ponad pojedyncze odbicie poziome konsekwentnie i znacząco pogarsza dokładność (do −10,9 pp przy 500 próbkach i −16,6 pp przy 5000); istotne po korekcie Bonferroniego, na różnych architekturach i zbiorach. Agresywna augmentacja powoduje przejście od przeuczenia do niedouczenia.

## 48. [ ] Neural Optimizer Equation, Decay Function, and Learning Rate Schedule Joint Evolution

Nowa przestrzeń przeszukiwania optymalizatorów (neural optimizer search), pozwalająca jednocześnie optymalizować równanie aktualizacji, wewnętrzne funkcje zaniku i harmonogramy learning rate, przeszukiwana algorytmem genetycznym. Ocena na CIFAR-10 z małą siecią konwolucyjną, transfer na CIFAR-100, TinyImageNet i dostrajanie EfficientNetV2. Znaleziono optymalizatory, harmonogramy learning rate i warianty Adama lepsze od Adama.

## 49. [ ] Data augmentation and image understanding

Rozprawa o synergii uczenia maszynowego, kognitywistyki i neuronauki w odniesieniu do widzenia. Centralnym tematem jest augmentacja danych, analizowana jako użyteczny bias indukcyjny, skuteczniejsza metoda regularyzacji sieci neuronowych oraz ramy do analizy i poprawy niezmienniczości modeli wizyjnych względem percepcyjnie wiarygodnych przekształceń.

## 50. [ ] Descending through a Crowded Valley - Benchmarking Deep Learning Optimizers

Standaryzowany benchmark 15 popularnych optymalizatorów (ponad 50 000 runów). (i) Wydajność optymalizatorów bardzo różni się między zadaniami. (ii) Ocena kilku optymalizatorów z domyślnymi parametrami działa mniej więcej tak samo dobrze, jak strojenie hiperparametrów jednego optymalizatora. (iii) Żaden optymalizator nie dominuje; wskazujemy zredukowany podzbiór optymalizatorów i ustawień parametrów, które zwykle dają konkurencyjne wyniki; Adam pozostaje mocnym kandydatem.

## 51. [ ] Weight Decay may matter more than muP for Learning Rate Transfer in Practice

μP proponuje skalowanie learning rate tak, by dynamika aktualizacji była stabilna przy różnych szerokościach, co umożliwia transfer optymalnego learning rate z małych na duże sieci. Pokazujemy, że założenia μP obowiązują tylko krótko na początku treningu w praktycznych ustawieniach (np. trening LLM); przez resztę treningu to weight decay, a nie μP, stabilizuje dynamikę aktualizacji między szerokościami i umożliwia transfer learning rate. μP działa głównie jako ukryty warmup learning rate i można go w dużej mierze zastąpić zmodyfikowanym warmupem.

## 52. [ ] AutoHAS: Efficient Hyperparameter and Architecture Search

Metody efektywnego przeszukiwania dotyczą albo hiperparametrów, albo architektur. Proponujemy AutoHAS — jednolity schemat przeszukiwania obu, naprzemiennie aktualizujący współdzielone wagi i kontroler RL wybierający architekturę i hiperparametry. Poprawia dokładność popularnych architektur (ResNet, EfficientNet) na CIFAR-10/100, ImageNet i czterech innych zbiorach.

## 53. [ ] Omnivore: An Optimizer for Multi-device Deep Learning on CPUs and GPUs

Badamy czynniki wpływające na czas treningu w systemach wielourządzeniowych (CPU i GPU). Standardowe batchowanie i równoległość po danych zwiększają przepustowość na CPU co najmniej 5,5 razy. Stopień asynchroniczności jest kluczowym czynnikiem efektywności sprzętowej i statystycznej; asynchroniczność działa jak dodatkowy człon momentum, więc strojenie momentum jest kluczowe w konfiguracjach asynchronicznych. Proponujemy optymalizator hiperparametrów, który przewiduje czas do zbieżności i dobiera przydział zasobów; prototyp jest 1,9–12 razy szybszy od najszybszych systemów.
