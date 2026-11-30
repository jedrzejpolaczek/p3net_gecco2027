"""D-G4c synthetic check of the c calibration (R8-B, R8-D, R5-C; spec g6a/v006-g6a-helper-jobs-spec.md §1). SYNTHETIC ONLY.

No benchmark data: the space is the NB201 layout (6 edges x 5 operations, with 'none', cell rule G0-6) built from the
operation names alone. f_true is purely additive, so the true D of every pair is 0. Replicas add iid noise per
configuration. Per replication: sigma = sigma_estimate over the configurations of the unfiltered D pass (as
measure_source), c = calibrate_from_replicas on the grid 0..8 step 0.25, D = pair_strength of replica 1 with (c, sigma).
Outcome per replication: share of the 15 pairs with D > 0, and c (None = no c in the grid, D-G4a).
Rule fixed before the run (R8-D): a noise level passes iff the upper bound of the 95 % percentile bootstrap
(B = 10 000 resamples of replications, seed [20261122, 4041, level]) of the mean share is <= 0.05; a replication
without c counts as share 1.

Seeds: w and noise default_rng([20261122, 4040, level, r]); contexts seed 4040 * 1000 + r.
Usage: dg4c_synthetic.py time --n-contexts N   (3 replications per level, prints seconds; no result file)
       dg4c_synthetic.py run  --n-contexts N   (300 replications per level, writes dg4c_result_n<N>.json)
"""
import argparse
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "implementation" / "lib" / "src"))

from p3net.problem.genotype import CategoricalDomain, SearchSpace  # noqa: E402
from p3net.v005.benchmarks import OPS  # noqa: E402
from p3net.v006.graph import all_pairs, calibrate_from_replicas, pair_strength, sigma_estimate  # noqa: E402
from p3net.v006.measure_base import context_lists  # noqa: E402

SEED, TAG, TAG_BOOT = 20261122, 4040, 4041
LEVELS = (0.1, 0.5, 1.0)                                  # R8-D: sigma_eps x sd of the additive effects
R_FULL, R_TIME = 300, 3                                   # R8-D; timing probe
GRID = tuple(i * 0.25 for i in range(33))                 # R8-B: 0, 0.25, ..., 8
ALPHA, B_BOOT = 0.05, 10_000
N_VARS, K = 6, len(OPS)
SPACE = SearchSpace(domains=tuple(CategoricalDomain(values=tuple(OPS)) for _ in range(N_VARS)))
INDEX = {v: i for i, v in enumerate(OPS)}
POW = K ** np.arange(N_VARS)


def _flat(g):
    return int(sum(INDEX[v] * p for v, p in zip(g.values, POW)))


def replication(args):
    level_i, r, n_ctx = args
    rng = np.random.default_rng([SEED, TAG, level_i, r])
    w = rng.standard_normal((N_VARS, K))
    sd = float(w.std())
    eps = rng.standard_normal((2, K ** N_VARS)) * LEVELS[level_i] * sd
    base = lambda g: float(sum(w[i, INDEX[v]] for i, v in enumerate(g.values)))  # noqa: E731
    seen = set()

    def rep(k):
        def f(g):
            j = _flat(g)
            if k == 0:
                seen.add(j)
            return base(g) + float(eps[k, j])
        return f

    f1, f2 = rep(0), rep(1)
    contexts = context_lists(SPACE, n_ctx, seed=TAG * 1000 + r)
    pairs = all_pairs(N_VARS)
    for i, j in pairs:                                     # unfiltered pass: configurations of sigma (as measure_source)
        pair_strength(f1, SPACE, i, j, contexts)
    configs = [g for g in _decode_all(seen)]
    sigma = sigma_estimate(f1, f2, configs)
    c = calibrate_from_replicas(f1, f2, SPACE, contexts, sigma=sigma, grid=GRID, alpha=ALPHA)
    if c is None:
        return dict(level=LEVELS[level_i], r=r, c=None, share=1.0, sigma=sigma)
    pos = sum(pair_strength(f1, SPACE, i, j, contexts, c=c, sigma=sigma) > 0 for i, j in pairs)
    return dict(level=LEVELS[level_i], r=r, c=c, share=pos / len(pairs), sigma=sigma)


def _decode_all(flat_ids):
    from p3net.problem.genotype import Genotype
    out = []
    for j in sorted(flat_ids):
        vals, x = [], j
        for _ in range(N_VARS):
            vals.append(OPS[x % K])
            x //= K
        out.append(Genotype(values=tuple(vals)))
    return out


def summary(rows):
    out = []
    for li, lev in enumerate(LEVELS):
        s = np.array([x["share"] for x in rows if x["level"] == lev])
        cs = [x["c"] for x in rows if x["level"] == lev and x["c"] is not None]
        g = np.random.default_rng([SEED, TAG_BOOT, li])
        boot = s[g.integers(0, len(s), size=(B_BOOT, len(s)))].mean(1)
        hi = float(np.quantile(boot, 0.975))
        q = np.quantile(s, [.25, .5, .75])
        out.append(dict(level=lev, n=len(s), n_no_c=len(s) - len(cs), mean_share=float(s.mean()),
                        median_share=float(q[1]), iqr_share=[float(q[0]), float(q[2])], boot_upper_95=hi,
                        passes=hi <= ALPHA,
                        c_median=float(np.median(cs)) if cs else None,
                        c_iqr=[float(np.quantile(cs, .25)), float(np.quantile(cs, .75))] if cs else None,
                        c_min=min(cs) if cs else None, c_max=max(cs) if cs else None))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=("time", "run"))
    ap.add_argument("--n-contexts", type=int, required=True)
    a = ap.parse_args()
    R = R_TIME if a.mode == "time" else R_FULL
    jobs = [(li, r, a.n_contexts) for li in range(len(LEVELS)) for r in range(R)]
    t0 = time.perf_counter()
    if a.mode == "time":
        rows = [replication(j) for j in jobs]
        dt = time.perf_counter() - t0
        print(json.dumps(dict(n_contexts=a.n_contexts, replications=len(rows), seconds=dt,
                              seconds_per_replication=dt / len(rows), rows=rows)))
        return
    with Pool() as p:
        rows = p.map(replication, jobs)
    res = dict(spec="g6a/v006-g6a-helper-jobs-spec.md §1", n_contexts=a.n_contexts, grid=list(GRID),
               seconds=time.perf_counter() - t0, summary=summary(rows), rows=rows)
    out = Path(__file__).with_name(f"dg4c_result_n{a.n_contexts}.json")
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res["summary"]))


if __name__ == "__main__":
    main()
