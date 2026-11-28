# Dowody z literatury per para klas zmiennych (2026-11-26)

Z `fulltext/batch_*.json` po kontroli; reguła wg G2-D8/G2-D14. Klucze = `refs.bib`. Cytaty dosłowne (zweryfikowane
skryptem `fulltext/verify_quotes.py`). Klasy: LR, BS (batch size), WD, MOM, OPT, DO (dropout), W (szerokość), AUG,
SCHED (harmonogram LR), ACT, OPS (operacje komórki).

## BS×LR (60 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `ajroldi2026deriving` (S003) | 7 | Moreover, increasing the batch size shifts the optimal learning rate upward, consistent with the intuition that larger batch sizes permit larger learning rates. | tak | dense decoder-only transformers 47M-1.7B / Nemotron-CC |
| f1 | R-1 | `alrashed2024smoltulu` (S025) | 4 | The patterns reveal task-dependent optimal ratios between learning rate and batch size. | tak | SmolLM2-135M / 1.7B (SFT, DPO) / Tulu 3 SFT mixture; ARC, GSM8K, HellaSwa |
| f1 | R-1 | `balles2016coupling` (M19) | 9 | CABS significantly reduces the dependency of the performance on the learning rate compared to both the constant batch size and the competing adaptive method. |  | small CNNs / MNIST, SVHN, CIFAR-10, CIFAR-100 |
| f1 | R-1 | `bell2022modeling` (M47) | 7 | This implies that batch size alone does not explain generalization, but batch size and learning rate together. |  | AlexNet, VGG-16, ResNet-18 / CIFAR-10, CIFAR-100 (Tiny ImageNet runs  |
| f1 | R-1 | `bergsma2025straight` (M34) | 8 | As B decreases, the optimal LR (η˜) drifts significantly lower for 10× decay, less so for D2Z. | tak | GPT-like LLM 610M / SlimPajama |
| f1 | R-1 | `bergsma2025straight` (M34) | 21 | Finding 11: Optimal LR increases with batch size when training over the same number of batches/steps. | tak | GPT-like LLM 610M / SlimPajama |
| f1 | R-1 | `dang2026best` (M16) | 7 | Specifically, increasing the curvature-to-noise ratio (CNR), defined below, shifts the best scaling rule for SignSGD with momentum from approximately square-root toward linear. |  | SignSGD-M on noisy quadratic model; Muon / synthetic NQM; FineWeb |
| f1 | R-1 | `dang2026best` (M16) | 6 | The selected CIFAR-5M rule instead scales both learning rates with the square root of batch size and keeps both weight decays fixed. |  | ResNet with GroupNorm; MuonW LM / CIFAR-5M; FineWeb |
| f1 | R-1 | `devarakonda2017adabatch` (S011) | 6 | In particular, we have experimentally shown that doubling the batch size behaves similarly to halving the learning rate. |  | VGG19-BN, ResNet-20, AlexNet, ResNet-50 / CIFAR-100, ImageNet |
| f1 | R-1 | `dremov2025training` (S055) | 9 | the scaling roughly follows a square root scaling factor (Malladi et al., 2024). | tak | 210M Llama-style transformer / LM pretraining data |
| f1 | R-1 | `filatov2024time` (S002) | 5 | where the optimal learning rate for a fixed token budget scales inversely proportionally to the batch size scaling via the | tak | MPT transformer, Decoupled AdamW / C4 |
| f2 | R-1 | `golmant2018computational` (M06) | 7 | Note that LSR and SRSR outperform BLR from batch size 256 to 2048 |  | ResNet34 / CIFAR-10 |
| f1 | R-1 | `golmant2018computational` (M06) | 8 | This means that for certain problems, scaling up the learning rate to compensate for an increased batch size hurts performance. |  | ResNet34 / CIFAR-10 |
| f1 | R-1 | `goyal2017largeminibatch` (M01) | 2 | Linear Scaling Rule: When the minibatch size is multiplied by k, multiply the learning rate by k. |  | ResNet-50 / ImageNet |
| f1 | R-1 | `goyal2017largeminibatch` (M01) | 9 | When applying the linear scaling rule with a minibatch of 8k images, the optimum error is also achieved with η = 0.1 · 32, showing the successful application of the linear scaling rule. |  | ResNet-50 / ImageNet |
| f1 | R-1 | `goyal2017largeminibatch` (M01) | 3 | Interestingly, this point is as large as ∼8k in ImageNet experiments. |  | ResNet-50 / ImageNet |
| f1 | R-1 | `granziol2020learning` (M04) | 2 | Our rigorous theoretical results predicts initial perfect scaling, diminishing returns and stagnation when increasing the batch size of stochastic gradient descent training |  | VGG-16, WideResNet-28x10 / CIFAR-100, ImageNet-32 |
| f1 | R-1 | `granziol2020learning` (M04) | 31 | We plot results from attempting to use the linear scaling rule for Adam in Figure 22. Note that there is rapid divergence upon using a doubled batch size. |  | VGG-16 / CIFAR-100 |
| f1 | R-1 | `he2019control` (M17) | 1 | we should control the ratio of batch size to learning rate not too large to achieve a good generalization ability |  | ResNet-110, VGG-19 / CIFAR-10, CIFAR-100 |
| f1 | R-1 | `hilton2022batch` (S013) | 16 | When compared with Figure 2, this clearly shows that the square root rule is superior in our setting. |  | PPG-EWMA (IMPALA-CNN policy) / Procgen (16 envs) |
| f1 | R-1 | `hoffer2017train` (M09) | 8 | However, modifying the learning-rate used for large-batch (+LR) causes much of this gap to diminish, following with an additional improvement by using the Ghost-BN method (+GBN). |  | F1, C1, C3, VGG, ResNet44, WRN16-4, Alex / MNIST, CIFAR-10, CIFAR-100, ImageNet |
| f1 | R-1 | `hoffer2017train` (M09) | 9 | However, we found that linear scaling works less well on CIFAR10, and later work found that linear scaling rules work less well for other architectures on ImageNet (You et al., 2017). |  | ResNet44 / VGG / CIFAR-10 |
| f1 | R-1 | `jastrzebski2017three` (M10) | 6 | In both experiments rescaling learning rate by same amount as batch size gives a closer match than rescaling by the square root of batch size. |  | ResNet56, VGG11 / CIFAR-10 |
| f1 | R-1 | `johnson2020adascale` (S005) | 4 | Thus, unlike in Theorem 2, the bound converges to a value that increases with S. |  | ResNet-18, ResNet-50, DeepSpeech2, Trans / CIFAR-10, ImageNet, LibriSpeech, WMT14,  |
| f1 | R-1 | `kim2021automated` (S014) | 6 | Also, interestingly, the starting LR of the decay phase by AutoWU grows as the batch size increases, and the rate is similar to the baseline scaling of the peak LR even though the warmup epochs are quite diﬀerent. |  | ResNet-50, EfficientNet-B0, ViT-S/16 (Ad / CIFAR-10, CIFAR-100, ImageNet |
| f1 | R-1 | `kim2021automated` (S014) | 14 | Larger batch size or faster growth implies the bigger starting LR in the decay phase in general, but this breaks down when the batch size becomes very large. |  | ResNet-50 (AdamP) / ImageNet |
| f1 | R-1 | `li2024surge` (M12) | 1 | we prove that the optimal learning rate first rises and then falls as the batch size increases. |  | 5-layer CNN; ResNet-18; DistilGPT2; MoE / Fashion-MNIST; Tiny-ImageNet; ELI5-Categ |
| f1 | R-1 | `masters2018revisiting` (M03) | 14 | The results show that increasing the batch size progressively reduces the range of learning rates that provide stable convergence. |  | AlexNet, ResNet-8/20/32/50 / CIFAR-10, CIFAR-100, ImageNet |
| f1 | R-1 | `mccandlish2018empirical` (M07) | 10 | The optimal learning rate initially scales linearly as we increase the batch size, leveling off in the way predicted by Equation 2.7. |  | simple CNN (SGD) / SVHN |
| f1 | R-1 | `meterez2025seesaw` (M20) | 1 | Seesaw instead multiplies it by 1/ 2 and doubles the batch size, preserving loss dynamics while reducing serial steps. |  | OLMo-style LLM 150M/300M/600M, AdamW / C4 |
| f1 | R-1 | `min2026scaling` (M36) | 24 | 16 5×10−4 32 5×10−4 64 10−3 128 10−3 256 2×10−3 512 2×10−3 | tak | decoder-only LM 1.5B (AdamW) / 1B-token pool |
| f1 | R-1 | `mlodozeniec2025completed` (M53) | 6 | Left: Learning rates transfer when using the square-root rule in Equation (2) Right: Learning rates fail to transfer without adjustment. | tak | Transformer LM / LM pre-training |
| f1 | R-1 | `shen2024power` (S094) | 5 | Figure 3: Batch Size v.s. Learning Rate for different numbers of training tokens. The optimal learning rate increases with respect to the batch size. | tak | Transformer LM (12M-121M proxies) / LM pre-training |
| f1 | R-1 | `shuai2024scaling` (S001) | 6 | 1) The optimal learning rate initially increases with batch size, but this growth gradually slows and eventually plateaus as batch size continues to increase. | tak | GPT-style LM (125M-2.6B) / curated 300B-token corpus |
| f1 | R-1 | `smith2017don` (M02) | 1 | We can further reduce the number of parameter updates by increasing the learning rate and scaling the batch size B ∝ . |  | Wide ResNet 16-4; Inception-ResNet-V2; R / CIFAR-10; ImageNet |
| f1 | R-1 | `smith2018disciplined` (M48) | 8 | The legend does show the learning rate range for each TBS and that larger learning rates are used with the larger batch sizes. |  | 3-layer CNN / CIFAR-10 |
| both | R-1 | `umeda2025optimal` (S023) | 6 | exponential schedules achieve even faster convergence when the learning rate and batch size are coupled in accordance with the theoretical relation. |  | ResNet-18 / CIFAR-100 |
| f1 | R-1 | `usmani2023interactive` (S020) | 18 | The statistical analysis has validated our experimental findings: (1) LR showed a significant impact on the model performance, (2) BS showed a significant impact on the model performance, and (3) there was an interaction effect of LR and BS on the model performance. |  | ResNet18, ResNet50, ResNet101 (transfer  / brain tumor MRI |
| f1 | R-1 | `you2017large` (M05) | 3 | The best accuracy for B=4K is 53.1%, achieved for LR=0.05. For B=8K we couldn't scale-up LR either, and the best accuracy is 44.8% , achieved for LR=0.03 (see Table 1(a) ). |  | AlexNet (LRN) and AlexNet-BN / ImageNet |
| f2 | R-1 | `zhang2019which` (M08) | 9 | The NQM predicts that the optimal constant learning rate for plain SGD (or effective learning rate for momentum SGD) scales linearly with batch size initially, and then levels off after a certain batch size. |  | Simple CNN, ResNet8 / MNIST, CIFAR-10 |
| f1 | R-2 | `balles2016coupling` (M19) | 3 | which exhibits a clear relationship between learning rate and batch size. Small batch sizes require a small learning rate, while larger batch sizes enable larger steps. |  | SGD (theory) / none |
| f1 | R-2 | `bergsma2025power` (M22) | 5 | E.g., for a fixed N , Eqs. (2) and (3) together imply: ηopt = B · cηD · DmηD , where cηD and mηD are parameters. | tak | GPT2-like LLM (AdamW) / SlimPajama |
| f1 | R-2 | `bordelon2025deep` (S093) | 26 | for sufficiently large learning rates and sufficiently small width and batch size, the test loss can initially increase with iterations t before subsequently recovering and converging at later time |  | deep linear networks / synthetic |
| f1 | R-2 | `he2019control` (M17) | 5 | Corollary 1. When all conditions of Theorem 2 and Assumption 2 hold, the generalization bound of the network has a positive correlation with the ratio of batch size to learning rate. |  | deep networks trained by SGD (theory) / - |
| f1 | R-2 | `hilton2022batch` (S013) | 3 | At smaller batch sizes than this, changes to the batch size can be compensated for by a directly proportional adjustment to the learning rate. |  | SGD theory / theory |
| f1 | R-2 | `hoffer2017train` (M09) | 5 | i.e., we should increase the learning rate by the square root of the mini-batch size. |  | ResNet44 (derivation general for SGD) / CIFAR-10 |
| f1 | R-2 | `hoffer2019augment` (S070) | 4 | This issue can be partially mitigated by increasing the learning rate (Hoffer et al., 2017; Goyal et al., 2017), in a way which will make these new minima inaccessible again, while keeping the original minima accessible. |  | linearized SGD near a global minimum (th / n/a |
| f1 | R-2 | `jastrzebski2017three` (M10) | 3 | This implies that these are not independent variables in SGD. |  | SGD theory (SDE) / theory |
| f1 | R-2 | `masters2018revisiting` (M03) | 3 | This implies that, when increasing the batch size, a linear increase of the learning rate |  | SGD (generic) / n/a |
| f1 | R-2 | `umeda2024increasing` (M83) | 3 | increasing both batch size and learning rate accelerates mini-batch SGD. |  | mini-batch SGD (smooth nonconvex) / n/a |
| f1 | R-2 | `wang2026momentum` (M49) | 9 | giving the familiar linear scaling rule |  | power-law kernel regression / synthetic PLK |
| f1 | R-2 | `wightman2021resnet` (S069) | 21 | Note that unlike RMSProp or SGD (but similar to Adam and LAMB), it is recommended to use square root scaling when adjusting the learning rate for this recipe across different batch sizes. |  | ResNet-50 / ImageNet-1k |
| f1 | R-2 | `you2017large` (M05) | 2 | Krizhevsky (2014) suggested the following rules for training with large batches: when you increase the batch B by k, you should also increase LR by k while keeping other hyper-parameters (momentum, weight decay, etc) unchanged. |  | AlexNet, ResNet-50 / ImageNet |
| f1 | R-2 | `zhang2024how` (M56) | 10 | Theorem 3 suggests that for a fixed data size D, the excess risk depends on the batch size B and the learning rate |  | linear regression (theory) / none |
| f1 | R-3 | `wortsman2023small` (M32) | 22 | Figure E.9: Increasing the batch size from 256 to 512 or 1024 does not have a large effect on the shape of the learning rate vs. loss curves at the scales we test. | tak | decoder-only Transformers / C4 |
| f1 | R-3 | `zhang2024how` (M56) | 20 | a learning rate of 0.00316 we use throughout the paper is consistently the best | tak | 151M transformer LM / C4 |
| f1 | R-6 kontekst | `li2026towards` (M15) | 2 | Notably, the optimal batch size schedule is independent of the peak learning rate, thus decoupled from the learning rate tuning. | tak | Llama3, Qwen3 (MoE) / Fineweb-edu |
| f1 | R-6 kontekst | `yang2022tensor` (M50) | 39 | Despite some shift, the optimal HPs are roughly stable when transferring from batch size 32, sequence length 128, and 5000 training steps. | tak | pre-LN Transformer / Wikitext-2 |
| f1 | niejasne | `bergsma2025power` (M22) | 4 | If η is tuned instead, ηopt fails to scale with B up to Bcrit (Fig. 2, middle); we observe instead a certain maximum η, above which training becomes unstable; above this, loss spikes occur from which training does not recover. | tak | GPT2-like LLM 610M (µP, AdamW) / SlimPajama |
| f2 | niejasne | `tsukada2023relationship` (S022) | 9 | Theorem 3.3(ii) indicates that the critical batch size can be obtained from the hyperparameters. |  | SGD with Armijo line search (theory) / - |

## LR×W (27 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `bordelon2023depthwise` (M51) | 16 | Learning rates transfer across both depth and width in our proposed parameterization but not in standard parameterization (SP) or µP. |  | convolutional residual nets; ViT / CIFAR-10; Tiny ImageNet; ImageNet |
| f1 | R-1 | `chrabaszcz2017downsampled` (M60) | 3 | including the interaction effect that larger values of k favor somewhat larger learning rates than smaller |  | WRN-N-k / ImageNet32x32, ImageNet16x16 |
| f1 | R-1 | `dey2024sparse` (S088) | 8 | Our results generalize the Yang et al. finding that optimal LR decreases as width increases [64, Figure 1]. | tak | GPT-like transformer LM / SlimPajama |
| f1 | R-1 | `haas2025surprising` (M61) | 6 | All other trainable weights in typical CNNs and Transformers behave hidden-like and remain stable iff ηn = O(n−1/2). |  | MLPs, Pythia-GPT / CIFAR-10, MNIST, DCLM-Baseline |
| f1 | R-1 | `haas2025surprising` (M61) | 2 | optimal learning rates in SP decay slower than the theoretically predicted maximal stable ηn = O(n−1) in gray. |  | MLPs, GPT / MNIST, language data |
| f1 | R-1 | `ishikawa2023parameterization` (S086) | 8 | In the SP for SGD, the optimal learning rate decreases as the width increases. |  | MLP, CNN, ResNet / FashionMNIST, CIFAR-10 |
| f1 | R-1 | `kosson2025weight` (M27) | 22 | Independent weight decay gives better transfer but there is a shift in the optimal learning rates for both scaling approaches. |  | ResNet (Appendix E), LLaMA / ImageNet, LLM pre-training data |
| f1 | R-1 | `wortsman2023small` (M32) | 7 | In our setting µParam succeeds in stabilizing the optimal LR, though it does not improve loss or reduce LR sensitivity. | tak | decoder-only Transformers 2.4M-1.2B / C4 |
| f1 | R-1 | `yang2022tensor` (M50) | 5 | In contrast to SP, the optimal learning rate under µP is stable. |  | MLP (SGD); Transformer / CIFAR-10; Wikitext-2 |
| f1 | R-3 | `greff2017lstm` (M66) | 8 | In any case, it is clear from the plot on the left that varying the hidden size does not change the region of optimal learning rate. |  | LSTM (vanilla + 8 variants), SGD with Ne / TIMIT, IAM Online, JSB Chorales |
| f1 | R-3 | `greff2017lstm` (M66) | 10 | Furthermore, even the highest measured interaction (between learning rate and network size) is quite small. This implies that for practical purposes the hyperparameters can be treated as approximately independent. |  | LSTM / TIMIT, IAM Online, JSB Chorales |
| f1 | R-3 | `mccandlish2018empirical` (M07) | 19 | The learning rates were chosen from a grid search, which showed that the optimal learning rate did not have a significant dependence on model size. |  | LSTM (512/1024/2048 units) / Billion Word |
| f1 | R-6 kontekst | `bergsma2025power` (M22) | 25 | That is, ηopt = P η˜opt/W . | tak | GPT2-like LLM (µP) / SlimPajama |
| f1 | R-6 kontekst | `bergsma2025scaling` (M59) | 19 | Calculation of τ (Sec. 2) requires the adjusted LR (i.e., multiplying by dproxy/dmodel). | tak | GPT2-like LLM (muP) / SlimPajama |
| f1 | R-6 kontekst | `bordelon2025deep` (S093) | 5 | The optimal learning rate increases with model width |  | deep linear networks / synthetic (random / power-law features) |
| f1 | R-6 kontekst | `everett2024scaling` (M43) | 12 | We find exponents for standard, NTK, and muP of -0.05, -0.02, and -0.06, respectively, where these exponents close to zero indicate that the base learning rate is almost perfectly scale-invariant. | tak | Transformer LM / LM pre-training |
| f1 | R-6 kontekst | `fan2025robust` (M52) | 1 | while matrix parameters in attention and feed-forward layers should have learning rates that scale inversely with width | tak | Transformer (muP) / n/a |
| f1 | R-6 kontekst | `filatov2024time` (S002) | 5 | we observe no significant change of the curves' shapes and peak positions across dmodel values within the same | tak | MPT transformer (muP) / C4 |
| f1 | R-6 kontekst | `ghosh2025understanding` (M54) | 1 | we should explicitly conceptualize the learning rate as the product of a scale-independent HP |  | general (abcd-parameterizations) / n/a |
| f1 | R-6 kontekst | `ghosh2025understanding` (M54) | 4 | The optimal HP exhibits an abrupt shift at n = 8192. |  | two-layer ReLU network (muP, Adam) / synthetic Gaussian k-index model |
| f1 | R-6 kontekst | `ghosh2025understanding` (M54) | 13 | In Figure 13 we can see that our linearization described in Section 4.1 is accurate and the optimal HP is stable across width |  | two-layer MLP (muP, SGD with momentum) / CIFAR-10 |
| f1 | R-6 kontekst | `ishikawa2023parameterization` (S086) | 2 | K-FAC works for constant learning rates whereas Shampoo requires scaling depending on the width. |  | MLP/CNN theory (one-step update) / theory |
| f1 | R-6 kontekst | `mlodozeniec2025completed` (M53) | 2 | the learning rates for the embedding layers have to be scaled differently from those for the hidden weights | tak | Transformer LM / LM pre-training |
| f1 | R-6 kontekst | `wang2024how` (M35) | 2 | • When using AdamW with fixed weight decay, µP learning rate scaling breaks down, but proper weight decay scaling restores its effectiveness |  | ResNet-18, ViT, NanoGPT / downsampled ImageNet, OpenWebText |
| f1 | R-6 kontekst | `xu2026width` (S092) | 3 | geometry induces a principled width-aware rescaling of the learning rate. |  | theory (deep nets, AdamW/Muon/row-col no / n/a |
| f1 | R-6 kontekst | `yang2022tensor` (M50) | 2 | For example, as shown in Fig. 1, in a Transformer, the optimal learning rate is stable with width in µP (right) but far from so in standard parametrization (left). |  | general networks (SGD, Adam); Transforme / - |
| f1 | niejasne | `chrabaszcz2017downsampled` (M60) | 2 | We show that the range of optimal learning rates does not change much across ImageNet16x16, ImageNet32x32, and ImageNet64x64, as well as across different network widths. |  | WRN-N-k / ImageNet16x16/32x32/64x64 |

## LR×WD (26 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `bergsma2025scaling` (M59) | 4 | Across hyperparameters, TLCs with matching τ exhibit very similar shapes, reflecting consistent timescale control. | tak | GPT2-like LLM 610M (AdamW, muP) / SlimPajama |
| f1 | R-1 | `bergsma2025straight` (M34) | 22 | that is, the same EMA timescale, 1/ηλ, is optimal across different LRs. | tak | GPT-like LLM 610M/111M / SlimPajama |
| f1 | R-1 | `dangelo2024why` (M26) | 6 | This observation suggests an optimal trade-off between the |  | ResNet-18 / CIFAR-10, Tiny-ImageNet |
| f1 | R-1 | `fan2025robust` (M52) | 9 | This ridge indicates that the learning rate and weight decay are not independent hyperparameters but are closely correlated. | tak | LLaMA-style Transformer / FineWeb |
| f1 | R-1 | `kosson2023rotational` (M24) | 7 | Although we don’t show it here, the ηr value also matters significantly so η and λ jointly determine two distinct effective step sizes, ηr and ηg, both of which affect performance. |  | ResNet-20 / CIFAR-10 |
| f1 | R-1 | `kosson2025weight` (M27) | 9 | The use of weight decay allows specifying the size of relative updates twice, once at the start of training through the learning rate and again in equilibrium through the product of the learning rate and weight decay. |  | LLaMA, ResNet / LLM pre-training data, ImageNet |
| f1 | R-1 | `lewkowycz2021how` (S095) | 6 | In our experience, the only necessary condition for a model to have a bouncing weight norm is that is has L2 regularization (or weight decay) and the learning rate is large enough. |  | WRN, VGG-16, ResNet-50 / CIFAR-10/100, ImageNet |
| f1 | R-1 | `li2020reconciling` (M25) | 9 | In this subsection we aim to show that the equilibrium only depends on the intrinsic LR, λe = ηλ, and is independent of the initial distribution of the weights and individual values of η and λ. |  | 4-layer CNN; PreResNet32; VGG16 (with BN / MNIST; CIFAR-10; CIFAR-100 |
| f1 | R-1 | `li2020reconciling` (M25) | 11 | Then LR and WD were changed while maintaining their product (i.e., intrinsic LR). Number of steps to reach equilibrium again was measured. It scales inversely with intrinsic LR, supporting Fast Equilibrium Conjecture. |  | VGG16 with BN / CIFAR-10 |
| f1 | R-1 | `lobacheva2021periodic` (M33) | 7 | We investigate the inﬂuence of two key training hyperparameters: learning rate and weight decay, but since the training dynamics mainly depend on their product (see discussion in Section 3 and Appendix F.1), we only vary the learning rate. |  | ConvNet, ResNet-18 (scale-invariant, BN) / CIFAR-10, CIFAR-100 |
| f1 | R-1 | `lobacheva2021periodic` (M33) | 22 | We observe that training converges to similar consistent behavior with the ﬁxed learning rate – weight decay product. |  | scale-invariant ConvNet / CIFAR-10 |
| f1 | R-1 | `loshchilov2017decoupled` (M23) | 7 | Similarly to the original SGD, the shape of the hyperparameter landscape suggests that the two hyperparameters are coupled. |  | 26 2x64d ResNet (Shake-Shake) / CIFAR-10 |
| f1 | R-1 | `smith2018disciplined` (M48) | 12 | The optimal weight decay is different if you search with a constant learning rate versus using a learning rate range. |  | ResNet-56 / CIFAR-10 |
| f1 | R-1 | `smith2018disciplined` (M48) | 18 | In order to use such large learning rates, it was necessary to reduce the value for weight decay. |  | ResNet-50, Inception-ResNet-v2 / ImageNet |
| f1 | R-1 | `vanlaarhoven2017l2` (M30) | 7 | The results closely match the theory: for SGD and Nesterov momentum updates we see an inverse linear relationship |  | 4-layer CNN with BatchNorm / CIFAR-10 |
| f1 | R-1 | `vanlaarhoven2017l2` (M30) | 7 | Along the diagonals where the effective learning rate is constant, the test error is also roughly constant. |  | 4-layer CNN with BatchNorm / CIFAR-10 |
| f1 | R-1 | `wang2024how` (M35) | 1 | In fact, we prove and empirically verify that under a η-dependent initialization and a fully-scale invariant network, AdamW’s optimization trajectory is controlled solely by the timescale τiter for all combinations of learning rate η and weight decay coefficient λ (Sec. 3.2). |  | ResNet-18, ViT / CIFAR-10 |
| f1 | R-1 | `wortsman2023small` (M32) | 8 | appears to slightly shift the optimal LR right. | tak | decoder-only Transformers / C4 |
| f1 | R-1 | `xin2026tune` (S044) | 1 | LR and WD are swept jointly on a grid in (LR, LR·WD), because good settings lie on a narrow diagonal of the (LR, WD) plane and a 2D quadratic fit gives the optimum. | tak | MoE LMs 1.9M-15M active params (Muon + A / FineWeb-Edu + CodeParrot + OpenWebMath |
| f1 | R-1 | `zhang2018three` (M28) | 6 | Hence, we conclude that for BN networks trained with SGD or Adam, weight decay achieves its regularization effect primarily through the effective learning rate. |  | ResNet32 (BN) / CIFAR-100 |
| f1 | R-2 | `bergsma2025power` (M22) | 2 | To capture λ’s interaction with other scaling HPs (η, B), we model scaling of the AdamW timescale, τ = B/(ηλD). | tak | GPT2-like LLM (AdamW) / SlimPajama |
| f1 | R-2 | `defazio2025why` (M31) | 1 | We utilize an existing theoretical framework by Van Laarhoven (2017) to show that weight decay controls the ratio of the gradient norm to the weight norm during training. |  | normalized layers (theory), ResNet-50 / ImageNet |
| f1 | R-2 | `kosson2023rotational` (M24) | 6 | The steady state value of ηr depends on both the learning rate η and weight decay λ hyperparameters, while ηg is not directly affected by weight decay (which is not applied to biases etc). |  | analysis (random walk); ResNet, GPT2 / CIFAR-10, ImageNet, Wikitext |
| f1 | R-2 | `loshchilov2017decoupled` (M23) | 1 | L2 regularization and weight decay regularization are equivalent for standard stochastic gradient descent (when rescaled by the learning rate) |  | SGD theory / theory |
| f1 | R-3 | `loshchilov2017decoupled` (M23) | 7 | show that AdamW largely decouples weight decay and learning rate |  | 26 2x64d ResNet (Shake-Shake) / CIFAR-10 |
| f1 | niejasne | `wightman2021resnet` (S069) | 12 | vary the learning rate LR and weight decay WD in ranges that our exploration phase has identified as being the most adapted |  | ResNet-50 (A2 procedure, LAMB) / ImageNet-1k |

## BS×SCHED (18 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `johnson2020adascale` (S005) | 8 | With LSW, no schedule achieves 94% accuracy. |  | ResNet-18 / CIFAR-10 |
| f1 | R-1 | `li2026towards` (M15) | 23 | The LR-schedule run consistently achieves lower loss despite identical /B at every step. | tak | Qwen3-0.6B / FineWeb-EDU |
| both | R-1 | `mccandlish2018empirical` (M07) | 25 | In particular, when we decay the learning rate by a constant factor, we often find that the noise scale grows by roughly the same factor. |  | ResNet-50; SGD CNN; LSTM / ImageNet, SVHN, Billion Word |
| f1 | R-1 | `meterez2025seesaw` (M20) | 7 | In Figure 3, we can see that at sufficiently large batch sizes, indeed Seesaw starts to perform worse as compared to the underlying cosine schedule. | tak | OLMo-style LLM 150M, AdamW / C4 |
| f1 | R-1 | `umeda2025adaptive` (S015) | 6 | The adaptive joint scheduler with exponentially increasing BS and LR achieved faster reduction in the full gradient norm across all stages. |  | ResNet-18; DenseNet / CIFAR-10; CIFAR-100 |
| f2 | R-1 | `zhang2019which` (M08) | 7 | However, learning rate schedules do not improve at all over ﬁxed learning rates in the large batch regime. |  | noisy quadratic model (simulation) / NQM |
| both | R-1 | `zhang2024how` (M56) | 19 | Overall, our Constant+EWA performs competitively with cosine scheduling and outperforms WSD scheduling, especially for large batch size regimes. | tak | 151M transformer LM / C4 |
| f1 | R-6 kontekst | `devarakonda2017adabatch` (S011) | 3 | Notice that the factor 1/β can be interpreted as a learning rate decay, when comparing Equation (3) and (5). |  | SGD (general) / general |
| f1 | R-6 kontekst | `jastrzebski2017three` (M10) | 8 | We have demonstrated that one can exchange a cyclic learning rate schedule (CLR) with a cyclic batch size (CBS) |  | VGG-11 / CIFAR-10 |
| both | R-6 kontekst | `kamo2025increasing` (S009) | 13 | We showed that, unlike prior studies that assume a decaying learning rate to ensure convergence, increasing the batch size under a constant learning rate and momentum not only guarantees convergence but also achieves faster convergence. |  | ResNet-18 (SGDM, NSHB, SHB) / CIFAR-100, Tiny-ImageNet |
| f1 | R-6 kontekst | `kondo2025accelerating` (S021) | 13 | Theoretically, we showed that an increasing batch-size schedule ensures convergence of SGDM. and that simultaneously increasing both the batch size and the learning rate can accelerate convergence. |  | SHB/NSHB (theory), ResNet-18 experiments / CIFAR-100 |
| f1 | R-6 kontekst | `li2026towards` (M15) | 2 | In summary, our answer is that the optimal batch size schedule is a function of total computational budget and learning rate schedule shape (cosine, linear, WSD), but independent of peak learning rate, weight decay, model size, model architecture, or optimizer. | tak | Llama3, Qwen3 (MoE) / Fineweb-edu |
| f1 | R-6 kontekst | `meterez2025seesaw` (M20) | 2 | We theoretically prove, to the best our knowledge, the first non-asymptotic equivalence result between learning rate decay and batch size ramp up in SGD in linear regression with additive noise. |  | SGD on linear regression (theory) / noisy linear regression |
| f2 | R-6 kontekst | `meterez2025seesaw` (M20) | 1 | Seesaw matches cosine decay at equal FLOPs while reducing wall-clock time by ≈ 36%, approaching the theoretical limit implied by our analysis. | tak | OLMo-style LLM 150M/300M/600M, AdamW / C4 |
| f1 | R-6 kontekst | `smith2017don` (M02) | 5 | We conclude that we can achieve all of the beneﬁts of decaying the learning rate in these experiments by instead increasing the batch size. |  | Wide ResNet 16-4 / CIFAR-10 |
| f1 | R-6 kontekst | `umeda2024increasing` (M83) | 3 | Meanwhile, the cosine-annealing and constant |  | ResNet-18 (also WRN-28-10) / CIFAR-100 (also Tiny ImageNet, ImageNet) |
| both | R-6 kontekst | `umeda2025optimal` (S023) | 2 | indicating that the batch size must scale with the square of the learning rate in order to achieve optimal efficiency. |  | ResNet-18 / CIFAR-100 |
| f1 | niejasne | `lee2020applying` (S042) | 5 | we see that the trend of CLR with a larger batch size for NMT training does indeed lead to better performance. | tak | Transformer (fairseq) / IWSLT2014 de-en |

## SCHED×WD (14 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `amin2026when` (S028) | 9 | Performance is maximized at B = 1, and degrades rapidly under small perturbations. |  | CNN / CIFAR-10 |
| f1 | R-1 | `bergsma2025straight` (M34) | 22 | Finding 12: Benefits of weight decay are observed primarily when using LR D2Z. | tak | GPT-like LLM 610M / SlimPajama |
| f1 | R-1 | `dangelo2024why` (M26) | 9 | Thus, controlling parameter norms with WD allows implicit changes to the LR schedule | tak | GPT-2-small / OpenWebText |
| f1 | R-1 | `defazio2025why` (M31) | 1 | we show that this increase is due to an unintended interaction between weight decay, normalization layers, and the learning rate schedule. |  | ResNet-50; 120M Llama-style LLM / ImageNet; FineWeb-Edu |
| f1 | R-1 | `dremov2025training` (S055) | 25 | Interestingly, switching off weight decay improves performance for high-variance shapes such as square or mirror cosine. | tak | 210M Llama-style transformer / LM pretraining data |
| f1 | R-1 | `lewkowycz2021how` (S095) | 7 | In vision tasks with L2 regularization, learning rate schedules have a substantial impact on performance and tuning schedules or using ABEL should |  | ResNet-50, WRN-28-10, VGG, Transformer,  / ImageNet, CIFAR-10/100, WMT, GLUE, Atari |
| f1 | R-1 | `li2019exponential` (M37) | 1 | This rigorous analysis yields the surprising conclusion that the original learning rate (LR) schedule and weight decay(WD) can be folded into a new exponential schedule for learning rate |  | PreResNet32 / CIFAR-10 |
| f1 | R-1 | `loshchilov2017decoupled` (M23) | 6 | Figure 1 shows that decoupled weight decay outperforms L2 regularization for all learning rate schedules, with larger differences for better learning rate schedules. |  | 26 2x64d ResNet / CIFAR-10 |
| f1 | R-1 | `smith2018disciplined` (M48) | 12 | The best value of weight decay is smaller when using CLR because the larger learning rates help with regularization. |  | 3-layer CNN / CIFAR-10 |
| f1 | R-2 | `amin2026when` (S028) | 4 | The factorization Bt = (ηt+1/ηt)/(atat+1) provides a unified view of standard schedules. |  | scale-invariant blocks, SGD/SGDM / general |
| f1 | R-2 | `richemond2019combining` (S049) | 6 | suggests to match the regularization parameter schedule during the training of neural networks to the learning rate decay schedule |  | none (theory) / none |
| f1 | R-2 | `roburin2022spherical` (S054) | 23 | L2 regularization is equivalent to an exponential scheduling of the learning rate, as found in [32]. |  | networks with normalization layers, SGD  / - |
| f1 | R-3 | `golatkar2019time` (M38) | 5 | Networks trained with piecewise constant learning rate exhibit behavior that is qualitatively similar to the exponentially decaying learning rate. |  | ResNet-18, All-CNN / CIFAR-10 |
| f1 | niejasne | `xin2026tune` (S044) | 6 | Under WSD the ratio is 0.29 ([0.19, 0.43]), below every prediction. | tak | MoE LM L3 rung / same mixture |

## OPT×SCHED (13 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `agarwal2020disentangling` (M45) | 2 | we find that the foremost determining factor of an optimizer's training curve is its implicit step size schedule |  | ResNet-50 / ImageNet |
| f1 | R-1 | `agarwal2020disentangling` (M45) | 13 | we apply a linear learning rate correction (as in Section 3.4) to AdaGrad in their setup, resulting in convergence that competes with Adam and RMSprop. |  | VGG / CIFAR-10 |
| f1 | R-1 | `agarwal2020disentangling` (M45) | 8 | we could not get corrected SGD to perform as well as AdaGrad | tak | Transformer (6-layer) / WMT14 en-fr |
| f1 | R-1 | `eldem2026hafif` (M72) | 7 | Klasik η² değerlerine göre, toplam varyansın en büyük kısmını Optimizer x Scheduler etkileşimi (%48,95) ve Optimizer ana etkisi (%32,62) açıklamaktadır; buna karşın Scheduler ana etkisinin payı ihmal edilebilir düzeydedir (%0,02). |  | shallow 2-conv CNN without BN/dropout / CIFAR-10 |
| f1 | R-1 | `lee2020applying` (S042) | 4 | It is noted that applying CLR to Adam produces consistent improvements regardless of shrink options (Figure 3). | tak | Transformer (fairseq) / IWSLT2014 de-en, IWSLT2017 de-en, IWSLT2 |
| f1 | R-1 | `nado2021large` (M11) | 3 | In particular, we show that the optimal shape of the learning rate schedule is optimizer-dependent (in addition to the scale), and that differences in the schedule can dominate optimizer comparisons at smaller step budgets and become less important at larger step budgets. |  | ResNet-50 v1.5 (batch 32k); BERT for Ada / ImageNet; BERT pretraining |
| f1 | R-1 | `nado2021large` (M11) | 6 | Both LARS and Nesterov momentum are sensitive to small deviations from the optimized learning rate schedules in Figure 1, and neither schedule works as well for the other optimizer. |  | ResNet-50 / ImageNet |
| f1 | R-1 | `schmidt2020descending` (M44) | 2 | (2) Using an additional untuned learning rate schedule helps on average, but its effect varies greatly depending on the optimizer and the problem. |  | 15 optimizers on 8 DeepOBS problems (CNN / DeepOBS (MNIST, Fashion-MNIST, CIFAR-10/ |
| f1 | R-1 | `schmidt2020descending` (M44) | 6 | We note in passing that the individual optimizer rankings changes when considering e.g. a smaller budget or an additional learning rate schedule (see Figures 14 to 16 in the appendix). |  | 15 optimizers on 8 DeepOBS problems / DeepOBS |
| f1 | R-1 | `singh2026same` (S108) | 6 | Cooldown hurts SGD and Adam here and helps only signSGD. |  | two-layer ReLU MLP 64-128-10 / scikit-learn digits |
| f1 | R-2 | `singh2026same` (S108) | 7 | Whether learning-rate cooldown helps is a joint property of the gradient noise and the optimizer. |  | strongly convex quadratic, deep linear n / synthetic |
| both | niejasne | `wu2023selecting` (S101) | 21 | we perform a set of experiments to study how different optimizers will impact on the choice of LR policies and the overall training performance on accuracy and training time. |  | LeNet, CNN3 / MNIST, CIFAR-10 |
| f1 | niejasne | `wu2023selecting` (S101) | 22 | Adam optimizer has relatively lower performance no matter which LR schedule is used. |  | CNN3 / CIFAR-10 |

## BS×WD (10 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `bergsma2025power` (M22) | 4 | Finding 1: The optimal τ remains stable as B scales; λopt scales linearly with B (Fig. 2). | tak | GPT2-like LLM 610M (µP, AdamW) / SlimPajama |
| f1 | R-1 | `bergsma2025scaling` (M59) | 7 | These studies typically fix weight decay λ, which unintentionally varies τ —and hence TLC shape. | tak | GPT2-like LLM (AdamW, muP) / SlimPajama |
| f1 | R-1 | `dang2026best` (M16) | 6 | The selected language-model rule keeps both learning rates fixed and scales matrix weight decay linearly with batch size. |  | MuonW-AdamW LM; ResNet with GroupNorm / FineWeb; CIFAR-5M |
| f1 | R-1 | `min2026scaling` (M36) | 5 | The importance of weight-decay tuning depends on batch size. | tak | decoder-only LMs 153M-1.5B (AdamW) / 1B-token unique-data pool, repeated |
| f1 | R-1 | `mlodozeniec2025completed` (M53) | 6 | Left: Weight decay fails to transfer with batch-size without any adjustments. | tak | Transformer LM / LM pre-training |
| f1 | R-1 | `zhang2018three` (M28) | 14 | Surprisingly, the generalization gap of SGD also disappears with well-tuned weight decay regularization. |  | VGG16, ResNet32 / CIFAR-10, CIFAR-100 |
| f1 | R-2 | `loshchilov2017decoupled` (M23) | 12 | where b is the batch size, B is the total number of training points and T is the total number of |  | ResNet (SGDW/AdamW) / CIFAR-10, ImageNet32x32 |
| f1 | R-2 | `wang2024how` (M35) | 4 | where N is the number of training samples, B is the batch size, and M = N/B denotes the number of iterations in an epoch. |  | analysis / - |
| both | R-3 | `zhang2024how` (M56) | 21 | while weight decay offers a slight performance improvement, it has little effect on the critical batch size | tak | 151M transformer LM / C4 |
| f1 | R-6 kontekst | `li2026towards` (M15) | 18 | Notice that weight decay does not impact the last term X/Bt, rendering the same minimization problem as (3.3) and hence the same solution Btoptim, i.e. our optimal batch size schedule. | tak | theory (convex SGD model) / none |

## BS×OPT (9 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `dang2026best` (M16) | 2 | We observe the optimizer crossover phenomenon: optimizer rankings reverse across batch sizes: SOAP performs best at smaller batches, whereas Shampoo performs best at the largest batch size tested. | tak | GPT-style LM (Modded-NanoGPT) / FineWeb |
| f1 | R-1 | `sreckovic2025is` (M14) | 6 | The gap between Adam and SGD grows with batch size, but SGD improves significantly with more steps and can eventually match or even outperform Adam with long enough training. | tak | GPT-2-style Transformer LM / language modeling corpora (e.g. SlimPaja |
| f2 | R-1 | `tsukada2023relationship` (S022) | 9 | The figures indicate that, when the batch sizes are from 25 to 29, SGD+Armijo (Algorithm 1) performs better than the other optimizers. |  | ResNet-34 / CIFAR-10 |
| f1 | R-1 | `wightman2021resnet` (S069) | 5 | This concurs with our observations for intermediate batch sizes (e.g., 512). We use larger batches, e.g., 2048. |  | ResNet-50 / ImageNet-1k |
| f2 | R-1 | `zhang2019which` (M08) | 8 | K-FAC has the largest critical batch size in all cases, highlighting the usefulness of preconditioning. |  | Simple CNN, ResNet8, ResNet32, VGG11, 2- / MNIST, Fashion MNIST, CIFAR-10, LM1B |
| f1 | R-2 | `dang2026best` (M16) | 9 | This holds both without momentum and with optimally tuned momentum. |  | SGD vs Newton on noisy quadratic model / synthetic |
| f1 | R-2 | `li2024surge` (M12) | 2 | The relationship between the optimal learning rate and the batch size is different between Adam and SGD. |  | SGD vs Adam (theory) / n/a |
| f1 | R-6 kontekst | `kamo2025increasing` (S009) | 11 | A particularly interesting result in Figures 2–3 is that an increasing batch size is applicable for Adam in the sense of it helping to minimize the full gradient norm of f fastest. |  | ResNet-18 / CIFAR-100 |
| f1 | R-6 kontekst | `li2026towards` (M15) | 11 | Throughout the paper, we ablate the most representative configurations to test the optimal batch size schedule: optimizers (Muon-NSGD and AdamW), model families (Llama3 and Qwen3 MoE), model sizes and training horizons in Figure 5, and learning rate schedules in Figure 2 and Figure 4. | tak | Llama3, Qwen3 (MoE) / Fineweb-edu |

## LR×MOM (9 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `smith2018disciplined` (M48) | 8 | The optimal learning rate is dependent on the momentum and momentum is dependent on the learning rate. |  | 3-layer CNN / CIFAR-10 |
| f1 | R-1 | `wang2026momentum` (M49) | 7 | Increasing β toward one reduces the critical learning rate, whereas increasing the batch size enlarges it. |  | power-law kernel regression (+ ResNet-18 / synthetic PLK; CIFAR-10 |
| f1 | R-1 | `wever2026hypershap` (M65) | 5 | However, using HYPERSHAP to create Tunability explanations reveals that both hyperparameters, L-I and optimizer momentum (O-M), are of equal importance with a negative interaction. | tak | Transformer (PD1 lm1b scenario, surrogat / lm1b |
| f1 | R-1 | `xu2022empirical` (S050) | 10 | when a lot of momentum combines with large learning rates. |  | deep feedforward NN / EHR breast cancer metastasis |
| f2 | R-1 | `zhang2019which` (M08) | 7 | In the small batch regime, the optimal effective learning rate for momentum SGD matches the optimal plain SGD learning rate, suggesting that the momentum and learning rate are interchangeable in the small batch regime. |  | NQM; Simple CNN, ResNet8 / MNIST, CIFAR-10 |
| f1 | R-2 | `defazio2025why` (M31) | 4 | When using SGD with momentum, the steady-state prediction must be modified to account for the fact that the effective learning rate is modified when momentum is used. |  | SGD with momentum (theory), ResNet-50 / ImageNet |
| f1 | R-2 | `mccandlish2018empirical` (M07) | 26 | With momentum, the same statements hold with replaced by / (1 - m). |  | toy quadratic model / none |
| f1 | R-2 | `smith2017don` (M02) | 3 | is the effective learning rate. |  | SGD with momentum (analysis) / n/a |
| f1 | niejasne | `greff2017lstm` (M66) | 7 | It should be noted that for TIMIT the interaction between learning rate and momentum accounts for 2.5% of the total variance |  | LSTM / TIMIT, IAM Online, JSB Chorales |

## OPT×WD (8 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `eshima2026effects` (S178) | 1 | Interestingly, our experiments reveal that using AdamW as an optimizer prevents the collapse of the learned parameters, whereas using SGD does not |  | two-layer ReLU network / Yacht Hydrodynamics, MNIST |
| f1 | R-1 | `kosson2023rotational` (M24) | 21 | Also note the different dependency on η and λ, here the angular update depends on the product η2λ, not ηλ like for other optimizers. |  | ResNet-18 / CIFAR-10 |
| f1 | R-1 | `lewkowycz2021how` (S095) | 5 | These experiments also show that the well known advantage of momentum versus Adam for vision tasks is only significant in the presence of L2. |  | ResNet-50, WRN-28-10 / ImageNet, CIFAR |
| f1 | R-1 | `loshchilov2017decoupled` (M23) | 1 | L2 regularization is not effective in Adam. |  | 26 2x64d / 2x96d ResNet / CIFAR-10, ImageNet32x32 |
| f1 | R-1 | `vanlaarhoven2017l2` (M30) | 1 | We show that popular optimization methods such as ADAM only partially eliminate the influence of normalization on the learning rate. |  | 4-layer CNN with BatchNorm / CIFAR-10 |
| f1 | R-1 | `zhang2018three` (M28) | 2 | Hence, we have identified three distinct mechanisms by which weight decay improves generalization, depending on the optimization algorithm and network architecture. |  | VGG16, ResNet32 / CIFAR-10, CIFAR-100 |
| f1 | R-1 | `zhao2024deconstructing` (M46) | 5 | We observe that SGD is less stable with respect to weight decay and | tak | decoder-only transformer 150M / C4 |
| f1 | R-2 | `roburin2022spherical` (S054) | 8 | controls the memory of the past gradients' norm. |  | ResNet20 with BN / WN / CIFAR-10 |

## LR×SCHED (8 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `ajroldi2026deriving` (S003) | 10 | As the loss improvement from annealing depends strongly on the chosen hyperparameters, unsurprisingly, the optimal hyperparameters also shift between the two training phases (Figure 9). | tak | dense decoder-only transformers (AdamW,  / Nemotron-CC |
| f1 | R-1 | `bergsma2025straight` (M34) | 8 | optimal LR shifts substantially lower for Constant, somewhat lower for 10×, and hardly at all for D2Z. | tak | GPT-like LLM (111M-1.7B, muP) / SlimPajama |
| f1 | R-1 | `lee2020applying` (S042) | 4 | When applied to SGD, CLR exempts the needs for a big initial learning rate as it enables the optimizer to explore the local minima better. | tak | Transformer (fairseq) / IWSLT2014 de-en |
| f1 | R-1 | `lewkowycz2021how` (S095) | 15 | Cosine decay is only superior at large learning rates when there is a bouncing weight norm. |  | VGG-16 / CIFAR-10 |
| f1 | R-1 | `wu2019demystifying` (M62) | 6 | For CNN3 on CIFAR-10, we achieve higher accuracy with k0 ∈ (0.00001, 0.0001) and k1 ≈ 0.006 compared to the default of Caffe (k0 = 0.001). |  | CNN3 / CIFAR-10 |
| f1 | R-1 | `xu2022empirical` (S050) | 10 | Fig. 8c) and d) show that a combination of large learning rates and large values of decay may help improve results, while a large learning learn can result in poor prediction performance when decay is low. |  | deep feedforward NN (SGD) / EHR breast cancer metastasis |
| f1 | R-1 | `yu2026your` (S107) | 7 | AIR has the lowest LR sensitivity over the widest range of peak LR. | tak | MoE transformer (110M activated / 4.7B t / LM pretraining, 128B tokens |
| f1 | R-3 | `filatov2024time` (S002) | 18 | We run additional ablations in our setup and also arrive at the same conclusions: the structure of the learning rate optimum is marginally affected by the decay phase of the schedule and its type. | tak | MPT transformer / C4 |

## BS×MOM (7 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `smith2017don` (M02) | 1 | Finally, one can increase the momentum coefﬁcient m and scale B ∝ 1/(1 − m), although this tends to slightly reduce the test accuracy. |  | Wide ResNet 16-4; Inception-ResNet-V2 / CIFAR-10; ImageNet |
| f1 | R-1 | `sreckovic2025is` (M14) | 4 | momentum becomes crucial once the batch size is increased | tak | GPT-2-style Transformer LM / language modeling corpora |
| f1 | R-1 | `wang2026momentum` (M49) | 1 | Batch-size dependence of momentum benefits: Polyak enlarges the critical batch size, while Nesterov improves data efficiency. |  | power-law kernel regression; ResNet-18 / synthetic PLK; ImageNet-1K |
| f2 | R-1 | `zhang2019which` (M08) | 8 | Momentum SGD extends perfect scaling to larger batch sizes than plain SGD, but for batch sizes smaller than the plain SGD critical batch size, momentum SGD requires as many steps as plain SGD to reach the target. |  | Simple CNN, ResNet8, ResNet32, VGG11, 2- / MNIST, Fashion MNIST, CIFAR-10, LM1B |
| both | R-1 | `zhang2024how` (M56) | 21 | the performance gap between optimizing with and without momentum | tak | 151M transformer LM / C4 |
| f1 | R-2 | `hilton2022batch` (S013) | 18 | To compensate for the batch size being divided by some constant c, one should also raise the exponential decay rates β1 and β2 to the power of 1/c [Hardin, 2017]. |  | Adam / PPG-EWMA / Procgen (Heist) |
| f1 | R-3 | `dang2026best` (M16) | 6 | Keeping momentum coefficients fixed is generally preferable in our sweeps. |  | MuonW-AdamW LM; ResNet with GroupNorm / FineWeb; CIFAR-5M |

## W×WD (6 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-2 | `eshima2026effects` (S178) | 1 | We show that, when the ℓ2-regularization coefficient scales faster than the scaling of the network, zero is the unique global minimum for a sufficiently overparametrized model |  | two-layer ReLU network / theory (Yacht Hydrodynamics, MNIST exper |
| f1 | R-2 | `eshima2026effects` (S178) | 1 | ℓ2-regularization has a width-invariant effect on connectivity, but its dimensionality-reducing effect becomes stronger as the network width increases |  | two-layer ReLU network / theory (1-D input) |
| f1 | R-6 kontekst | `fan2025robust` (M52) | 1 | implies an empirical weight-decay scaling rule | tak | LLaMA-style Transformer / FineWeb |
| f1 | R-6 kontekst | `haas2025surprising` (M61) | 20 | For recovering width-independent weight decay, weight decay requires the inverse scaling wd · fan_in(W ). |  | MLP/Transformer (TP scaling) / theory |
| f1 | R-6 kontekst | `wang2024how` (M35) | 2 | • The optimal weight decay increases with model width under µP scaling of learning rate. |  | ResNet-18, ViT, NanoGPT / downsampled ImageNet, CIFAR-10, OpenWebT |
| f1 | R-6 kontekst | `yang2022tensor` (M50) | 26 | Weight Decay Weight decay should be scaled independently of width in SGD and AdamW, for all of our tables. |  | general networks / - |

## LR×OPT (5 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `bell2022modeling` (M47) | 5 | instead ﬁnding that learning rate determines which optimizer performs best. |  | VGG-16 with BN and dropout / CIFAR-10 |
| f1 | R-1 | `granziol2020learning` (M04) | 5 | whilst for SGD we expect a linear learning rate scaling to hold as we increase/decrease the batch size up to a threshold, for Adam with small numerical stability constant (as is typical in practice) we expect a square root scaling rule |  | VGG-16 / CIFAR-100 |
| f1 | R-1 | `mccandlish2018empirical` (M07) | 10 | For Adam and RMSProp the optimal learning rate initially obeys a power law |  | various (CNN, LSTM, A2C) / SVHN, Billion Word, Atari |
| f1 | R-1 | `zhao2024deconstructing` (M46) | 16 | In general, we find that the optimal learning rate for Adam and Adafactor are similar, with the optimal learning rate of Lion and Signum an order of magnitude smaller. | tak | decoder-only transformers 150M-1.2B / C4 |
| f1 | R-2 | `everett2024scaling` (M43) | 3 | We select optimizers that represent three distinct widthscaling regimes: Stochastic Gradient Descent (SGD), Adam (Kingma & Ba, 2014), and Adafactor (Shazeer & Stern, 2018) due to their varying relationships between the parameter, gradient, and update scales. | tak | Transformer LM / LM pre-training |

## BS×W (4 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f2 | R-1 | `anon2026measuring` (M82) | 18 | If the inter-layer activations or activation gradients do not fit into cache, energy consumption increases linearly with layer width. |  | MLPs (BUTTER-E) / 13 PMLB datasets, CPU and V100 GPU |
| f2 | R-2 | `anon2026measuring` (M82) | 13 | plus the number of units in the previous layer multiplied by the batch size. |  | MLPs (BUTTER-E, 8 shapes, 2-20 layers) / 13 PMLB datasets, CPU and V100 GPU |
| f1 | R-2 | `kosson2025weight` (M27) | 6 | In Appendix C we show how the update alignment can become width-dependent when the batch size B is large compared to the input dimension C |  | single-neuron model; LLaMA / none / LLM data |
| both | R-6 kontekst | `zhang2024how` (M56) | 10 | suggests that critical batch size does not scale with model width beyond a point. | tak | transformer LMs 85M-1.2B / C4 |

## MOM×SCHED (4 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `smith2018disciplined` (M48) | 11 | decreasing the momentum while increasing the learning rate produces a better performance than a constant momentum |  | ResNet-56 / CIFAR-10 |
| f1 | R-2 | `kondo2025accelerating` (S021) | 5 | This presents a structural trade-off between momentum stability and aggressive |  | NSHB (theory) / n/a |
| f1 | R-2 | `li2019exponential` (M37) | 3 | In Section 2.2 we give a more general analysis on the equivalence between Fixed LR + Fixed WD + Fixed Momentum Factor and Exponential LR + Fixed Momentum Factor. |  | scale-invariant networks / n/a |
| f1 | R-3 | `dremov2025training` (S055) | 10 | the optimal cooldown shape, from a bias-variance perspective, remains unchanged with the choice of | tak | 210M Llama-style transformer / LM pretraining data (also FineWeb-Edu re |

## AUG×WD (4 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `hernandezgarcia2018augmentation` (M39) | 8 | training with data augmentation alone (blue dots on the top, blue-shaded areas) achieves better accuracy than training with both augmentation and explicit regularization (in orange) |  | All-CNN, WRN-28-10, DenseNet-BC / CIFAR-10, CIFAR-100, ImageNet |
| f1 | R-1 | `hernandezgarcia2020data` (M40) | 53 | The first conclusion from Figures 4.3 and 4.4 as well as Table 4.5 is that training with data augmentation alone (blue dots on the top, blue-shaded areas) is better than training with both augmentation and explicit regularisation (in orange). |  | All-CNN, WRN-28-10, DenseNet-BC / CIFAR-10, CIFAR-100, ImageNet |
| f1 | R-3 | `bello2021revisiting` (S083) | 5 | When applying RandAugment and label smoothing, there is no need to change the default weight decay of 1e-4. |  | ResNet-50, ResNet-200 / ImageNet |
| f1 | niejasne | `lobacheva2021periodic` (M33) | 10 | As a result, train loss gradients outweigh WD more easily. |  | ConvNet / ResNet with BN / CIFAR-10 |

## OPT×W (3 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `dogo2022relative` (M67) | 12 | ADAM exhibited superior performance with the wider CNN models in terms of validation accuracy at 98.1%, closely followed by NADAM at 97.6%, but at the expense of higher convergence time. |  | simple CNN, deeper/wider variants / Natural Images (also Cats and Dogs, Fash |
| f1 | R-1 | `xu2026width` (S092) | 20 | This indicates that the optimal learning rate is effectively invariant to model width under the proposed optimizer. | tak | GPT-2 Small-XL / OpenWebText |
| f1 | R-6 kontekst | `ghosh2025understanding` (M54) | 12 | Figure 11a shows that the optimal learning rate shift is more pronounced with Muon than with Adam (see Figure 6a). | tak | 4-layer Llama-style transformer / WikiText-103 |

## AUG×DO (3 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `cai2019efficient` (S067) | 9 | These results show that the regularization effect of drop-neuron overlaps with data augmentation to some extent. |  | VGG-11 (also WRN-16-8) / CIFAR-10 (also SVHN) |
| f1 | R-1 | `hernandezgarcia2018augmentation` (M39) | 9 | the regularization effect of weight decay and dropout, an average improvement of 3.02 % with respect to the baseline, is much smaller than that of data augmentation |  | All-CNN, WRN-28-10, DenseNet-BC / CIFAR-10, CIFAR-100, ImageNet |
| f1 | R-1 | `hernandezgarcia2020data` (M40) | 56 | Second, since explicit regularisation reduces the representational capacity, this might prevent the models from taking advantage of the augmented data. |  | All-CNN, WRN-28-10, DenseNet-BC / CIFAR-10, CIFAR-100 (50% and 10% subsets |

## AUG×SCHED (2 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `hanin2020how` (S073) | 2 | In each case, we find that jointly scheduling learning rate and augmentation strength is critical for allowing convergence with rates to the minimum norm optimizer. |  | linear regression (MSE), GD/SGD / synthetic Gaussian data |
| f1 | R-1 | `lewkowycz2021how` (S095) | 14 | We see that in this case, simple decay reaches training error 0 at the end of training and there is no advantage of cosine decay. |  | WRN-28-10 / CIFAR-10/100 |

## DO×WD (2 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `bello2021revisiting` (S083) | 5 | But when we further add dropout and/or stochastic depth, the performance can decrease unless we further decrease the weight decay. |  | ResNet-50, ResNet-200 / ImageNet |
| f1 | niejasne | `hernandezgarcia2018augmentation` (M39) | 22 | the interaction of weight decay and dropout is not always consistent, since in some cases better results can be obtained with both explicit regularizers active and in other cases, only dropout achieves better generalization |  | All-CNN, WRN-28-10, DenseNet-BC / CIFAR-10, CIFAR-100, ImageNet |

## AUG×LR (2 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `hanin2020how` (S073) | 8 | For both GD and SGD, Figure 4.1 shows that the optimization trajectory reaches Wmin only when both learning rate and noise variance decay polynomially to zero. |  | linear regression (MSE), GD/SGD / synthetic (N=100, n=400) |
| f1 | R-6 kontekst | `greff2017lstm` (M66) | 8 | One clear interaction pattern can be observed in the IAM Online and JSB datasets between learning rate and input noise. |  | LSTM / IAM Online, JSB Chorales |

## MOM×W (2 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-3 | `greff2017lstm` (M66) | 8 | So for practical purposes hyperparameters can be treated as approximately independent and thus optimized separately. |  | LSTM / TIMIT, IAM Online, JSB Chorales |
| f1 | R-6 kontekst | `yang2022tensor` (M50) | 26 | Momentum Momentum should be scaled independently of width for all of our tables. |  | general networks / - |

## AUG×BS (1 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `hoffer2019augment` (S070) | 6 | We therefore speculated that using a more aggressive augmentation technique, with larger option space, will yield more noticeable difference when batch augmentation is used. |  | ResNet44, VGG, WRN-28-10, DARTS / CIFAR-10, CIFAR-100 |

## AUG×W (1 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-3 | `huang2026less` (S076) | 8 | The curves are nearly parallel, showing that model capacity affects absolute performance but not augmentation scaling behavior. |  | SmallCNN vs TinyCNN / CIFAR-10 (n=1000 subset) |

## MOM×OPT (1 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-1 | `zhao2024deconstructing` (M46) | 5 | SGD is more sensitive to the momentum hyperparameters and requires more momentum to be competitive with the other optimizers. | tak | decoder-only transformers 150M/300M / C4 |

## BS×DO (1 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | niejasne | `hoffer2017train` (M09) | 5 | Accordingly, we did not ﬁnd that these types of noise helped to reduce the generalization gap for large batch sizes. |  | not specified / not specified |

## LR×OPS (1 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | E2 (odrzucone) | `wever2026hypershap` (M65) | 20 | Surprisingly, there can be comparably low interaction between hyperparameters steering the learning behavior and hyperparameters controlling the neural architecture, as seen for CIFAR10. |  | JAHS-Bench-201 surrogate / cifar10, colorectal_histology, fashion_m |

## DO×W (1 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | niejasne | `yang2022tensor` (M50) | 29 | Our empirical exploration tells us that the former do not transfer well, while the latter do. | tak | Transformers / - |

## SCHED×W (1 twierdzeń)

| cel | reguła | praca | s. | cytat | LLM | model / zbiór |
|---|---|---|---|---|---|---|
| f1 | R-6 kontekst | `yang2022tensor` (M50) | 6 | Empirical validation of the stability of four representative hyperparameters on preLN Transformers in µP: learning rate, last layer weight multiplier αoutput, weight initialization standard deviation, and learning rate schedule. | tak | pre-LN Transformer / Wikitext-2 |

