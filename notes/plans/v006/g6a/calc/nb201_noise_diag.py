"""Diagnosis of the stopped calibration (n_kal = None, 2026-11-30, answers round 40). NB201 SOURCES ONLY
(cifar100, ImageNet16-120; seeds 777 / 888, 200 epochs, x-valid). Descriptive; changes no rule. Exploratory: written
after the calibration result was seen. Run only on the author's "uruchom".

Questions and reading rules, fixed before the run (thresholds = MY CHOICE, no source):
 Q1 growth: is c (smallest c with share of noise pairs with D(e) > 0 <= 0.05) the MAXIMUM over all noise cases? With 15
    pairs a share <= 0.05 allows 0 pairs (1/15 = 0.067), so c_needed = max over pairs and cases, rounded up to the grid.
    Reported: c_needed per m without a grid limit, number of cases, and the case-level quantiles (0.5, 0.9, 0.95, 0.99,
    0.999). "Structural growth" = c_needed(64) > c_needed(8) while the 0.99 case quantile changes by < 10 %.
 Q2 tails and spread: sd of e per quintile of the mean f1 and kurtosis of e / sigma. "Heteroscedastic" = max sd / min sd
    of the quintiles >= 2. Local-sigma check: the same maximum with Delta divided by the SD implied by the quintile
    variances of its 4 points; "explained by the spread" = local maximum <= 0.75 x pooled maximum at m = 64.
 Q3 sign-flip null (independent symmetric noise per configuration; 500 flips, seed below): 0.5 and 0.95 quantile of the
    maximum per m. Observed maximum above the 0.95 quantile = noise not exchangeable under sign flips (reported only).
 Q4 attainable n: edges of E(top-k, q) from n contexts vs E from ALL contexts (625 settings of the other 4 variables),
    and E_777 vs E_888 on all contexts (f1; c = None and c in {0, 4, 8} x 2 sigma). Measures: Jaccard and Kuncheva's
    index I_C = (r N - k^2) / (k (N - k)), N = 15 (2007, p. 2; equal set sizes; otherwise "unequal"). "No n can pass" =
    Jaccard(E_777, E_888) on all contexts < 0.9 for some q of the selection grid, f1 unfiltered.
 Q5 f2 (no noise): D per pair and the gap between the k-th and (k+1)-th D on all contexts, per q.

Same definitions as p3net.v006.graph (`pair_strength`, `noise_strength`, `top_k_edges`); vectorised and checked against
them on a synthetic function (`check`, no benchmark data). Costs: see the run log of the author's decision.

Usage (implementation/experiments/.venv):
  nb201_noise_diag.py check                 (synthetic function only)
  nb201_noise_diag.py table                 (reads the benchmark once -> nb201_sources_table.npz, sources only)
  nb201_noise_diag.py run                   (needs the table -> nb201_noise_diag.json; refuses to overwrite)
"""
import hashlib
import itertools
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parents[4] / "implementation" / "experiments"
sys.path.insert(0, str(EXP))
sys.path.insert(0, str(EXP.parent / "lib" / "src"))

from p3net.problem.genotype import Genotype  # noqa: E402
from p3net.v006.graph import (  # noqa: E402
    CALIBRATION_ALPHA, SELECTION_GRID, all_pairs, cell_valid, noise_strength, pair_strength, top_k_edges)
from p3net.v006.measure_base import BASE_CONTEXT_SEED, N_CONTEXT_LIST, context_lists  # noqa: E402

DATASETS = ("cifar100", "ImageNet16-120")
SEEDS = (777, 888)
MS = (2, 4, 8, 16, 32, 64)
QUANTILES = (0.5, 0.9, 0.95, 0.99, 0.999)
FLIPS, FLIP_SEED = 500, [20261130, 909]
C_DIAG = (None, 0.0, 4.0, 8.0)
TABLE = HERE / "nb201_sources_table.npz"
OUT = HERE / "nb201_noise_diag.json"
K = 5                                      # values per variable
POW = K ** np.arange(5, -1, -1)            # flat index of (i0..i5)


def get_space():
    from scripts.v006_measure_nb201_base import _space
    return _space()


def all_genotypes(space):
    doms = [d.values for d in space.domains]
    assert space.n == 6 and all(len(v) == K for v in doms)
    return [Genotype(values=tuple(v[i] for v, i in zip(doms, idx))) for idx in itertools.product(range(K), repeat=6)]


def valid_mask(space):
    return np.array([cell_valid(space, g) for g in all_genotypes(space)])


def indices_of(space, ctx):
    doms = [list(d.values) for d in space.domains]
    return np.array([[d.index(v) for d, v in zip(doms, g.values)] for g in ctx])


def cases(ctx, a, b, valid):
    """Directed pair D(a <- b): flat indices (u,bv), (w,bv), (u,bv2), (w,bv2) and the id of the value pair (u, w)."""
    U = [(u, w) for u, w in itertools.combinations(range(K), 2)]
    B = [(x, y) for x, y in itertools.combinations(range(K), 2)]
    base = ctx.copy()
    base[:, a] = 0
    base[:, b] = 0
    base = base @ POW
    cols, uid = [[], [], [], []], []
    for t, (u, w) in enumerate(U):
        for x, y in B:
            for c, (ua, vb) in enumerate(((u, x), (w, x), (u, y), (w, y))):
                cols[c].append(base + ua * POW[a] + vb * POW[b])
            uid.append(np.full(len(base), t))
    g = np.array([np.concatenate(c) for c in cols])
    uid = np.concatenate(uid)
    ok = valid[g].all(axis=0)
    return g[:, ok], uid[ok]


def deltas(f, g):
    d1, d2 = f[g[0]] - f[g[1]], f[g[2]] - f[g[3]]
    return d1 - d2, np.sign(d1) != np.sign(d2)


def directed_d(f, g, uid, c, sigma):
    """`_directed_strength` of graph.py."""
    delta, change = deltas(f, g)
    hit = change if c is None else change & (np.abs(delta) > c * 2.0 * sigma)
    n = np.bincount(uid, minlength=10)
    h = np.bincount(uid, weights=hit, minlength=10)
    keep = n > 0
    return float(np.mean(h[keep] / n[keep])) if keep.any() else 0.0


def all_cases(ctx, valid, pairs):
    return {(a, b): cases(ctx, a, b, valid) for i, j in pairs for a, b in ((i, j), (j, i))}


def strengths(f, cs, pairs, c=None, sigma=0.0):
    return {(i, j): max(directed_d(f, *cs[i, j], c, sigma), directed_d(f, *cs[j, i], c, sigma)) for i, j in pairs}


def full_contexts():
    """All settings (the pair's own coordinates are overwritten by `cases`): the 5^6 grid reduced to distinct contexts
    per pair inside `cases_full`."""
    return np.array(list(itertools.product(range(K), repeat=6)))


def cases_full(valid, pairs):
    grid = full_contexts()
    out = {}
    for i, j in pairs:
        sub = grid[(grid[:, i] == 0) & (grid[:, j] == 0)]          # 625 contexts
        out[i, j] = cases(sub, i, j, valid)
        out[j, i] = cases(sub, j, i, valid)
    return out


def pair_stat(e, cs, pairs, scale):
    """Per pair: max over cases with a change of sign of |Delta| / scale (scale scalar = 2 sigma)."""
    res, allx = {}, []
    for i, j in pairs:
        best = 0.0
        for a, b in ((i, j), (j, i)):
            delta, change = deltas(e, cs[a, b][0])
            x = np.abs(delta[change]) / scale
            if len(x):
                best = max(best, float(x.max()))
            allx.append(x)
        res[i, j] = best
    return res, np.concatenate(allx)


def grid_ceiling(x, step=0.25):
    """Smallest multiple of `step` that is >= x: c must satisfy max <= c (D(e) > 0 iff an element is > c)."""
    return math.ceil(x / step - 1e-12) * step


def kuncheva(a, b, n_pairs=15):
    if len(a) != len(b):
        return "unequal"
    k, r = len(a), len(a & b)
    if k in (0, n_pairs):
        return "undefined"
    return (r * n_pairs - k * k) / (k * (n_pairs - k))


def jaccard(a, b):
    return len(a & b) / len(a | b) if a | b else None


def compare(sa, sb):
    return {str(q): {"jaccard": jaccard(top_k_edges(sa, q), top_k_edges(sb, q)),
                     "kuncheva": kuncheva(top_k_edges(sa, q), top_k_edges(sb, q)),
                     "sizes": [len(top_k_edges(sa, q)), len(top_k_edges(sb, q))]} for q in SELECTION_GRID}


def check():
    """Vectorised code = graph.py on a synthetic function (no benchmark data)."""
    space = get_space()
    gs = all_genotypes(space)
    idx = {g: i for i, g in enumerate(gs)}
    valid = valid_mask(space)
    rng = np.random.default_rng(7)
    f1, f2 = rng.normal(size=len(gs)), rng.normal(size=len(gs))
    ctx = context_lists(space, 3, seed=BASE_CONTEXT_SEED)
    cidx = indices_of(space, ctx)
    pairs = all_pairs(space.n)
    cs = all_cases(cidx, valid, pairs)
    fa, fb = (lambda g: float(f1[idx[g]])), (lambda g: float(f2[idx[g]]))
    e = (f1 - f2) / math.sqrt(2)
    for p in pairs[:4]:
        for c, s in ((None, 0.0), (0.5, 0.4), (1.5, 0.4)):
            assert abs(strengths(f1, cs, [p], c, s)[p] - pair_strength(fa, space, *p, ctx, c=c, sigma=s)) < 1e-12
        n = noise_strength(fa, fb, space, *p, ctx, c=1.0, sigma=0.3)
        assert abs(strengths(e, cs, [p], 1.0, 0.3)[p] - n) < 1e-12
        st, _ = pair_stat(e, cs, [p], 0.6)
        big = grid_ceiling(st[p])
        assert strengths(e, cs, [p], big, 0.3)[p] == 0.0
        if st[p] > 0:
            assert strengths(e, cs, [p], st[p] * 0.999, 0.3)[p] > 0.0
    a = [frozenset({(0, 1), (2, 3)}), frozenset({(0, 1), (4, 5)})]
    assert abs(kuncheva(*a) - (1 * 15 - 4) / (2 * 13)) < 1e-12 and kuncheva(a[0], a[0]) == 1.0
    print("check OK: pair_strength, noise_strength, statistic, Kuncheva")


def table():
    if TABLE.exists():
        raise SystemExit(f"{TABLE} exists; move it away first")
    import nats_bench
    from p3net.v006.benchmarks.nb201_source import DEFAULT_DATA_DIR, NB201SourceSubstrate

    t0 = time.perf_counter()
    space = get_space()
    gs = all_genotypes(space)
    valid = valid_mask(space)
    api = nats_bench.create(str(DEFAULT_DATA_DIR), "tss", fast_mode=True, verbose=False)   # one api for all four tables
    arr = {"valid": valid}
    subs = {(d, s): NB201SourceSubstrate(d, seed=s, api=api) for d in DATASETS for s in SEEDS}
    for d in DATASETS:
        for s in SEEDS:
            arr[f"f1__{d}__{s}"] = np.full(len(gs), np.nan)
        arr[f"f2__{d}"] = np.full(len(gs), np.nan)
    for n, (g, v) in enumerate(zip(gs, valid)):
        if not v:
            continue
        for d in DATASETS:
            for s in SEEDS:
                f1, f2 = subs[d, s].query(g)
                arr[f"f1__{d}__{s}"][n] = f1
                arr[f"f2__{d}"][n] = f2
        if n % 1000 == 0:
            print(n, f"{time.perf_counter() - t0:.0f} s", flush=True)
    np.savez_compressed(TABLE, **arr)
    print(f"table {TABLE.name}: {int(valid.sum())} valid configurations, {time.perf_counter() - t0:.0f} s")


def analyse(dataset, T, space, pairs, ctx_idx):
    valid = T["valid"].astype(bool)
    fa, fb = T[f"f1__{dataset}__777"], T[f"f1__{dataset}__888"]
    f2 = T[f"f2__{dataset}"]
    e = (fa - fb) / math.sqrt(2)
    mean_f1 = (fa + fb) / 2
    out = {"growth": {}, "sign_flip": {}, "n_vs_all_f1": {}, "n_vs_all_f2": {}, "pair_strength_all": {}}
    # Q2: spread and tails over the valid configurations of the space
    v = np.flatnonzero(valid)
    edges = np.quantile(mean_f1[v], [0.2, 0.4, 0.6, 0.8])
    qbin = np.digitize(mean_f1, edges)
    sd_bin = np.array([np.sqrt(np.mean(e[v][qbin[v] == b] ** 2)) for b in range(5)])
    z = e[v] / np.sqrt(np.mean(e[v] ** 2))
    out["spread"] = {"rms_e_per_quintile_best_to_worst": sd_bin.tolist(), "ratio_max_min": float(sd_bin.max() / sd_bin.min()),
                     "excess_kurtosis_pooled": float(np.mean(z ** 4) - 3),
                     "excess_kurtosis_after_quintile_scaling": float(
                         np.mean((e[v] / sd_bin[qbin[v]]) ** 4) / np.mean((e[v] / sd_bin[qbin[v]]) ** 2) ** 2 - 3),
                     "abs_e_over_rms_quantiles": {str(q): float(np.quantile(np.abs(z), q)) for q in QUANTILES},
                     "heteroscedastic_ratio_ge_2": bool(sd_bin.max() / sd_bin.min() >= 2),
                     "share_of_top_1pct_abs_e_in_worst_quintile": float(
                         (qbin[v][np.argsort(-np.abs(e[v]))[: len(v) // 100]] == 4).mean())}
    local_sd = sd_bin[qbin]
    max_by_m = {}
    for m in MS:
        cs = all_cases(ctx_idx[:m], valid, pairs)
        used = np.unique(np.concatenate([x[0].ravel() for x in cs.values()]))
        sigma = float(np.sqrt(np.mean(e[used] ** 2)))          # sigma_estimate: sqrt(1/2 mean (f777 - f888)^2) = rms(e)
        st, allx = pair_stat(e, cs, pairs, 2 * sigma)
        mx = max(st.values())
        share_ok = sum(x > 0 for x in st.values()) / len(pairs)
        loc = 0.0
        for i, j in pairs:
            for a, b in ((i, j), (j, i)):
                g, _ = cs[a, b]
                delta, change = deltas(e, g)
                sd = np.sqrt(sum(local_sd[g[r]] ** 2 for r in range(4)))
                if change.any():
                    loc = max(loc, float((np.abs(delta) / sd)[change].max()))
        max_by_m[m] = mx
        ranked = sorted(st.values(), reverse=True)
        allowed = math.floor(CALIBRATION_ALPHA * len(pairs))   # number of pairs that may keep D(e) > 0: 0 for 15 pairs
        out["growth"][str(m)] = {
            "sigma": sigma, "n_cases_with_sign_change": int(len(allx)), "pairs_with_any_sign_change_share": share_ok,
            "max_over_pairs": mx, "allowed_pairs_alpha_005": allowed, "c_needed_grid_025": grid_ceiling(ranked[allowed]),
            "per_pair_max_sorted": ranked, "case_quantiles": {str(q): float(np.quantile(allx, q)) for q in QUANTILES},
            "local_sigma_max_in_2sigma_units": loc}            # |Delta| / SD(Delta); pooled equivalent: |Delta| / (2 sigma)
        # Q3 sign-flip null (one sign per configuration)
        rng = np.random.default_rng(FLIP_SEED + [DATASETS.index(dataset), m])
        maxima = []
        for _ in range(FLIPS):
            ef = e * rng.choice([-1.0, 1.0], size=len(e))
            maxima.append(max(pair_stat(ef, cs, pairs, 2 * sigma)[0].values()))
        out["sign_flip"][str(m)] = {"max_q50": float(np.quantile(maxima, 0.5)), "max_q95": float(np.quantile(maxima, 0.95)),
                                    "observed_max": mx, "observed_above_q95": bool(mx > np.quantile(maxima, 0.95))}
        # Q4: n contexts vs all contexts
    cf = cases_full(valid, pairs)
    sigma_all = float(np.sqrt(np.mean(e[v] ** 2)))
    exact = {}
    for c in C_DIAG:
        exact[c] = {"777": strengths(fa, cf, pairs, c, sigma_all if c is not None else 0.0),
                    "888": strengths(fb, cf, pairs, c, sigma_all if c is not None else 0.0)}
    out["replicates_all_contexts_f1"] = {str(c): compare(exact[c]["777"], exact[c]["888"]) for c in C_DIAG}
    s2 = strengths(f2, cf, pairs)
    for m in MS:
        cs = all_cases(ctx_idx[:m], valid, pairs)
        out["n_vs_all_f1"][str(m)] = {str(c): compare(strengths(fa, cs, pairs, c, sigma_all if c is not None else 0.0),
                                                      exact[c]["777"]) for c in C_DIAG}
        out["n_vs_all_f2"][str(m)] = compare(strengths(f2, cs, pairs), s2)
    out["no_n_can_pass_f1_unfiltered"] = bool(any(
        x["jaccard"] is None or x["jaccard"] < 0.9 for x in out["replicates_all_contexts_f1"]["None"].values()))
    # Q5
    ranked = sorted(s2.values(), reverse=True)
    out["f2_gaps_all_contexts"] = {"D_sorted": ranked, "gap_k_to_k_plus_1": [a - b for a, b in zip(ranked, ranked[1:])],
                                   "n_positive": sum(x > 0 for x in ranked)}
    return out


def run():
    if not TABLE.exists():
        raise SystemExit("run `table` first")
    if OUT.exists():
        raise SystemExit(f"{OUT} exists; move it away first")
    t0 = time.perf_counter()
    space = get_space()
    pairs = all_pairs(space.n)
    ctx_idx = indices_of(space, context_lists(space, N_CONTEXT_LIST, seed=BASE_CONTEXT_SEED))
    with np.load(TABLE) as z:
        T = {k: z[k] for k in z.files}
    assert np.array_equal(T["valid"].astype(bool), valid_mask(space))
    res = {"script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "context_seed": BASE_CONTEXT_SEED,
           "flips": FLIPS, "flip_seed": FLIP_SEED, "datasets": {}}
    for d in DATASETS:
        res["datasets"][d] = analyse(d, T, space, pairs, ctx_idx)
        print(d, f"{time.perf_counter() - t0:.0f} s", flush=True)
    res["seconds"] = time.perf_counter() - t0
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(OUT.name, f"{res['seconds']:.0f} s")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    {"check": check, "table": table, "run": run}[mode]()
