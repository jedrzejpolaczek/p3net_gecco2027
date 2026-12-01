# RunPod: instrukcja dla treningów G1-15 (A5, potem baza NHB)

**Zmiana 2026-12-01 (R13-K, R13-M):** A5 i treningi bazy biegną w **etapie G6.5**, po hashu G6a (nie przed). Plan A5 i liczba n powstają na laptopie; pod tylko trenuje. Lokalnie przed G6a: testy i krótki smoke
test na GPU laptopa (konfiguracje spoza list, wyniki kasowane). Czas A5 = czas zegarowy udanych treningów.

Szkic 2026-12-01 dla autora. Kod `implementation/experiments/train_nhb/` **jeszcze nie istnieje** (runda R16 w testach); komendy poniżej
odpowiadają §13.27 i zmienią się tylko w nazwach, jeśli implementacja ustali inne. Agent nie loguje się do RunPod; pody uruchamia autor.

## 0. Przed pierwszym podem (raz)

1. Konto RunPod z zasileniem: budżet 168 GPU-h (R3-V: ≈ 150 USD przy 0,89 USD/GPU-h, RTX 4090, **Secure Cloud**; cena do sprawdzenia w dniu startu).
2. **Network Volume** (np. 50 GB) w tym samym regionie co pody: trzyma CIFAR-100, kod i wyniki między podami; pody można wtedy wyłączać bez utraty plików.
3. Klucz SSH dodany w ustawieniach konta (Settings → SSH Keys). Agentowi niczego nie podajesz.

## 1. Pod

- GPU: **RTX 4090**, Secure Cloud; szablon **RunPod PyTorch** (CUDA 12.x); dysk kontenera 20 GB; volume zamontowany w `/workspace`.
- **Wszystkie treningi źródła na jednym typie GPU** (G1-15: f2 = czas treningu zależy od sprzętu). Nie mieszać 4090 z innymi kartami.
- Liczba podów: A5 = 1 pod. Baza (B1, po G6a) = kilka podów naraz skraca zegar przy tym samym koszcie GPU-h.

## 2. Środowisko (na podzie, raz na volume)

```bash
cd /workspace
git clone <adres repozytorium> p3net && cd p3net
git checkout <commit z hashem G6a>            # ~~A5 może iść z commitu R16;~~ A5 i baza tylko z commitu objętego G6a
python -m venv /workspace/venv && . /workspace/venv/bin/activate
pip install -r implementation/experiments/scripts/retrain_v005_requirements.txt
pip install --no-deps xautodl==1.0.0          # jak w v005 (retrain_v005_requirements.txt)
python -c "import torch; print(torch.__version__, torch.cuda.get_device_name(0))"
```

CIFAR-100 pobiera torchvision przy pierwszym uruchomieniu do `/workspace/data` (licencja: tylko do treningów, bez publikacji danych).
Podział 25 000 / 25 000 jest w repozytorium (`train_nhb/cifar100_split.json`), nie losowany na podzie.

## 3. A5: 8 treningów (pilotaż czasu)

```bash
cd /workspace/p3net/implementation/experiments
python -m train_nhb.a5 --data /workspace/data --out /workspace/results/a5     # 8 treningów, seed 222, konteksty seed 6064
```

- Czas: 8 × kilka minut [SZACUNEK z v005: NHB-II 12 epok, mediana 2,3 min na GPU benchmarku]; koszt ≈ 0,2–0,4 GPU-h (A5).
- Wynik: plik z `total_ms`, `mean_ms`, `failures` (i surowe logi w osobnym pliku objętym hashem). **Nie otwieraj** wyników poszczególnych treningów
  (f1 z treningów A5 nie wchodzi do niczego; wystarczy przesłać plik raportu). `failures` = konteksty nieudane po 3 próbach.
- Skopiuj na laptopa: `scp -P <port> root@<ip>:/workspace/results/a5/* implementation/experiments/results/v006/a5/`.
- Potem na laptopie (agent, na „uruchom”): `n = n_contexts_nhb(total_ms, count, budget_gpu_h=168)`; przy n < 4 stop do decyzji autora (R11-I).

## 4. Treningi bazy (po hashu G6a)

```bash
python -m train_nhb.plan --n <n_bud> --out /workspace/results/plan.json          # lista treningów (417 · n · 2 przed usunięciem powtórzeń)
python -m train_nhb.run --plan /workspace/results/plan.json --shard <i>/<k> \
       --data /workspace/data --out /workspace/results/trainings                  # pod i z k: równy podział listy
```

- Każdy trening zapisuje własny plik (atomowo); ponowne uruchomienie tej samej komendy pomija gotowe, więc przerwany pod startuje od miejsca przerwania.
- Awaria treningu: ten sam seed jeszcze dwa razy; po 3 próbach kontekst wymieniany i ujawniany (R2-D19) — robi to skrypt bazy na laptopie.
- Po zakończeniu: skopiuj katalog `trainings/` na laptop (`implementation/experiments/results/v006/nhb_trainings/`), zatrzymaj pody (Stop / Terminate) i sprawdź saldo.

## 5. Kontrola kosztu i bezpieczeństwo

- Przed startem bazy podam: liczbę treningów, GPU-h z A5, zegar przy k podach, udział budżetu 168 GPU-h.
- Ustaw w RunPod limit wydatków lub alert salda.
- Pody wyłączaj zaraz po końcu (płaci się za czas działania); volume kosztuje także, gdy pody są wyłączone.

## 6. Do potwierdzenia

- Nazwy modułów i opcji po implementacji R16; czy klonujemy repozytorium (dostęp prywatny: token tylko po Twojej stronie) czy przesyłamy archiwum `git archive`.
- Region z dostępnymi 4090 Secure i cena w dniu startu.
