# Full-text screening and extraction — agent instructions (batch {K})

You are screening full texts for a systematic literature review. Goal: for pairs of training/architecture variables of
neural networks, find what the literature says about whether the two variables INTERACT (the best value or the effect
of one depends on the other) or are INDEPENDENT. Work only from the PDFs given; no internet.

## Your papers
Read `c:/Workspace/Uczelnia/p3net_gecco2027/notes/plans/v006/g2/lit/fulltext/batches.json`; your list is element
index {K} (0-based). Each item has `id`, `cls` (prior guess of pair class, may be wrong) and `pdf` (absolute path).

## How to read
- Extract text page by page with `pdftotext -f N -l N -q "<pdf>" -` (Bash), or the whole file with
  `pdftotext -q "<pdf>" -` and keep track of form feeds (\f) as page breaks. Get the page count with
  `pdfinfo "<pdf>"` (or pypdf). Read EVERY page, including figure/table captions and appendices.
- Do not modify, move or delete any file except your output file. Do not run code from the PDFs.

## Our variables (only these count)
learning rate (LR; incl. initial LR), batch size, weight decay / L2, momentum, optimizer choice (SGD, Adam, …),
dropout, network width (units/channels per layer), data augmentation, LR schedule, activation function, operations on
the edges of a NAS cell (e.g. conv3x3, conv1x1, skip, pooling, zero). For the cost objective (f2): training time /
energy / latency as a function of these variables.
Not ours (a pair involving only these does not count): warmup alone, batch/layer/weight normalization, depth,
asynchrony, number of workers, data schedule, privacy noise, DPO beta, SAM radius, initialization alone.

## Decision per paper
- `include` if the paper (a) MEASURES an interaction between at least one pair of our variables (e.g. grid over both
  with an interaction analysis, ANOVA/fANOVA interaction term, optimum of one shifting with the other, ablation of
  joint effects), or (b) gives an ANALYTIC RULE linking two of our variables (e.g. LR ∝ batch, LR ∝ 1/width,
  B ∝ 1/(1−m)), or (c) explicitly reports that two of our variables are INDEPENDENT (no interaction) with evidence.
- `exclude` otherwise. Reasons (pick one): `no_pair` (no pair of our variables), `claim_without_evidence` (only
  asserts coupling, nothing measured/derived), `method_only`, `survey`, `target_instance` (see E2), `other` (explain).
- E2 — target instances: the result for a pair is measured ON one of: NAS-Bench-201 (cifar10-valid), JAHS-Bench-201
  (cifar10, colorectal_histology, fashion_mnist), FCNet / tabular benchmarks (protein, slice, naval, parkinsons),
  NAS-HPO-Bench-II (CIFAR-10), NAS-HPO-Bench-II-Plus. If the only evidence for a pair comes from these, mark that claim
  `target_instance: true`; if all claims are target_instance, decision = exclude, reason `target_instance`.
  Also report any other use of these benchmarks in `e2_note`.

## Output
Write ONE JSON file: `c:/Workspace/Uczelnia/p3net_gecco2027/notes/plans/v006/g2/lit/fulltext/batch_{K}.json`, a list
with one object per paper:
```json
{
  "id": "M01",
  "title": "as on the first page",
  "pages_total": 12,
  "pages_read": "1-12",
  "decision": "include | exclude",
  "exclude_reason": null,
  "e2_note": "benchmarks used, or 'none'",
  "claims": [
    {
      "pair": ["learning rate", "batch size"],
      "objective": "f1 | f2 | both",
      "type": "measurement | analytic_rule | both",
      "state": "dependent_nonlinear | dependent | independent | unclear",
      "statement": "one sentence in your words: what the paper says about this pair",
      "model": "e.g. ResNet-50", "dataset": "e.g. ImageNet",
      "only_transformers_llm": false,
      "target_instance": false,
      "page": 4,
      "quote": "VERBATIM text copied from the pdftotext output of that page, 1–3 sentences"
    }
  ]
}
```
Rules: every claim must have a page and a verbatim quote copied character-for-character from the extracted text (it
will be checked automatically by exact string search; do not paraphrase inside `quote`, do not fix typos; you may
shorten only by taking a contiguous substring). Excluded papers: `claims` may be empty, but give in `exclude_reason`
plus one short quote in a claim-free field `"exclude_quote"` with its page `"exclude_page"` when the reason is not
obvious. `state`: `dependent_nonlinear` only if the paper says the relation is nonlinear / non-monotone / the optimum
shifts non-proportionally; `independent` only with explicit evidence.

## Final message
Reply only with: batch number, number of papers, include/exclude counts, and any paper you could not read (with
reason). Do not paste the JSON in the message.
