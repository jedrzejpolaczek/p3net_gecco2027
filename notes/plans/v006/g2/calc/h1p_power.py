"""G2-D13: MDE and FWER of test (B) for H1' (KG vs V0) and the gated H2' (KG vs KG-random). SYNTHETIC ONLY.

Model: as r4_power.py (v006-g1-validation-fixes-4.md:1162-1258): Gaussian copula per seed (common Z, pairing rho),
discretised to 1..HOR with censoring at HOR+1 (share CENS). Changes for H1' (Plan (b-1)): K = 10 strata, horizon 350
(censoring value 351), test (B) exactly as A1 steps 1-9: studentized mean Cliff delta, 1 999 within-seed arm swaps,
p = (1 + c) / 2000, tolerance 1e-9. Exact early stop: once c >= 100 the p-value exceeds 0.05 for sure, so the remaining
swaps cannot change the decision (alpha = 0.05). Sign: positive = arm a (KG) smaller = faster.
Arms: KG has spread sg (sg = 1 or 2), V0 and KG-random sg = 1 (A1: "unequal spread between arms").
Assumption carried from A1 model: CENS = 0.108 (censoring share), not re-estimated for horizon 350.
FWER config 'h1_alt_h2_null' (delta1 = 0.3, delta2 = 0): the H1' gate uses the normal approximation (A) instead of
1 999 swaps (shortcut; at delta1 = 0.3 the gate opens practically always); H2' always uses (B).
Master seed 20261122. Usage: h1p_power.py pilot | mde | fwer | all
"""
import json
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm

SEED, K, N, HOR, CENS = 20261122, 10, 60, 350, .108
NPERM, ALPHA = 1999, .05
CMAX = int(ALPHA * (NPERM + 1)) - 1  # reject iff c <= 99
NB = HOR + 2  # bins for values 1..HOR+1
Q = norm.ppf(np.arange(1, HOR + 1) * (1 - CENS) / HOR)
RHOS = (0, .5, .7, .85, .95)
SIGMAS = (1., 2.)


def disc(L):
    return np.clip(np.ceil(norm.cdf(L) * HOR / (1 - CENS)), 1, HOR + 1).astype(np.int32)


def pop(shift, sg=1.):
    """Population Cliff delta for a ~ sg*N(0,1), b ~ N(shift,1), discretised; positive = a smaller."""
    Fa, Fb = np.r_[norm.cdf(Q / sg), 1], np.r_[norm.cdf(Q - shift), 1]
    pa = np.diff(np.r_[0, Fa])
    return float((pa * (1 - Fb)).sum() - (pa * np.r_[0, Fb[:-1]]).sum())


def shift_for(d, sg=1.):
    return brentq(lambda u: pop(u, sg) - d, -4, 4, xtol=1e-10)


def midranks(x):
    s = x.shape
    m = s[-1]
    g = np.arange(int(np.prod(s[:-1])))
    idx = np.repeat(g, m) * NB + x.ravel()
    c = np.bincount(idx, minlength=g.size * NB).reshape(g.size, NB)
    before = np.cumsum(c, 1) - c
    r = before[idx // NB, idx % NB] + (c[idx // NB, idx % NB] + 1) / 2
    return r.reshape(s)


def tstat(a, b):
    """A1 steps 1-4 on arrays (..., K, n). Returns T, SE, z."""
    n = a.shape[-1]
    r = midranks(np.concatenate([a, b], -1))
    ra, rb = r[..., :n], r[..., n:]
    A = 1 - 2 * (ra - midranks(a)) / n          # U_i / n
    B = 2 * (rb - midranks(b)) / n - 1          # W_i / n
    dk = A.mean(-1)                              # C / n^2
    phi = A + B - 2 * dk[..., None]              # Phi_i / n^2
    V = (phi ** 2).sum(-1) / (n * (n - 1))
    T = dk.mean(-1)
    SE = np.sqrt(V.sum(-1)) / a.shape[-2]
    allzero = np.all(np.abs(phi) < 1e-12, axis=(-1, -2))
    SE = np.where(allzero, 0., SE)
    with np.errstate(divide='ignore', invalid='ignore'):
        z = np.where(SE > 0, T / np.where(SE > 0, SE, 1), np.where(T == 0, 0., np.sign(T) * np.inf))
    return T, SE, z


def test_b(a, b, g, chunk=250):
    """A1 test (B) for one data set a, b of shape (K, n). Returns (reject, T)."""
    T, SE, z = tstat(a, b)
    if SE == 0 and T == 0:
        return False, float(T)
    az = abs(float(z))
    c, done = 0, 0
    while done < NPERM:
        m = min(chunk, NPERM - done)
        sw = g.random((m,) + a.shape) < .5
        pa, pb = np.where(sw, b, a), np.where(sw, a, b)
        _, _, zs = tstat(pa, pb)
        c += int((np.abs(zs) >= az * (1 - 1e-9)).sum())
        done += m
        if c > CMAX:
            return False, float(T)
    return c <= CMAX, float(T)


def arms3(g, rho, sg, s_v0, s_rand):
    Z = g.standard_normal((K, N))
    e = lambda: np.sqrt(rho) * Z + np.sqrt(1 - rho) * g.standard_normal((K, N))
    kg = disc(sg * e())
    v0 = disc(e() + s_v0)
    rnd = disc(e() + s_rand)
    return kg, v0, rnd


def power_point(x):
    i, rho, sg, d, R = x
    g = np.random.default_rng([SEED, 2013, i])
    s = shift_for(d, sg)
    rej = 0
    for _ in range(R):
        kg, v0, _ = arms3(g, rho, sg, s, 0.)
        r, T = test_b(kg, v0, g)
        rej += int(r)
    return dict(rho=rho, sigma=sg, delta=d, R=R, power=rej / R)


def fwer_point(x):
    i, rho, sg, cfg, R = x
    g = np.random.default_rng([SEED, 2014, i])
    if cfg == 'global_null':
        s_v0, s_rand = shift_for(0., sg), shift_for(0., sg)
    else:  # KG clearly faster than V0, KG-random equal to KG in delta
        s_v0, s_rand = shift_for(.3, sg), shift_for(0., sg)
    false = 0
    h1rej = 0
    for _ in range(R):
        kg, v0, rnd = arms3(g, rho, sg, s_v0, s_rand)
        if cfg == 'global_null':
            r1, t1 = test_b(kg, v0, g)
        else:  # delta1 = 0.3: gate from the normal approximation (A), documented shortcut
            t1, _, z1 = tstat(kg, v0)
            t1, r1 = float(t1), bool(abs(float(z1)) >= norm.isf(ALPHA / 2))
        gate = r1 and t1 > 0
        h1rej += int(r1)
        fr = r1 if cfg == 'global_null' else False
        if gate:
            r2, _ = test_b(kg, rnd, g)
            fr = fr or r2
        false += int(fr)
    se = np.sqrt(false / R * (1 - false / R) / R)
    return dict(rho=rho, sigma=sg, cfg=cfg, R=R, fwer=false / R, mc_se=float(se), h1_reject=h1rej / R)


def pilot():
    g = np.random.default_rng([SEED, 2012])
    out = {}
    for name, d in (('null', 0.), ('alt', .07)):
        s = shift_for(d)
        t0 = time.process_time()
        for _ in range(20):
            kg, v0, _ = arms3(g, .7, 1., s, 0.)
            test_b(kg, v0, g)
        out[name] = (time.process_time() - t0) / 20
    print(json.dumps({'cpu_s_per_test': out}))


def mde(R=1000):
    pts, i = [], 0
    for sg in SIGMAS:
        for rho in RHOS:
            for d in (.02, .03, .045, .06, .08, .10):
                pts.append((i, rho, sg, d, R)); i += 1
    with Pool() as p:
        res = p.map(power_point, pts)
    json.dump(res, open('h1p_power_grid.json', 'w'), indent=1)
    mdes = []
    for sg in SIGMAS:
        for rho in RHOS:
            rr = sorted([r for r in res if r['sigma'] == sg and r['rho'] == rho], key=lambda r: r['delta'])
            m = None
            for lo, hi in zip(rr, rr[1:]):
                if lo['power'] < .8 <= hi['power']:
                    m = lo['delta'] + (.8 - lo['power']) * (hi['delta'] - lo['delta']) / (hi['power'] - lo['power'])
                    break
            if m is None and rr[0]['power'] >= .8:
                m = f"<= {rr[0]['delta']}"
            mdes.append(dict(sigma=sg, rho=rho, mde=m))
    json.dump(mdes, open('h1p_mde.json', 'w'), indent=1)
    print(json.dumps(mdes))


def fwer(R=10000):
    pts, i = [], 0
    for cfg in ('global_null', 'h1_alt_h2_null'):
        for sg in SIGMAS:
            for rho in RHOS:
                pts.append((i, rho, sg, cfg, R)); i += 1
    with Pool() as p:
        res = p.map(fwer_point, pts)
    json.dump(res, open('h1p_fwer.json', 'w'), indent=1)
    print(json.dumps(res))


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'pilot'
    if mode == 'pilot':
        pilot()
    if mode in ('mde', 'all'):
        mde()
    if mode in ('fwer', 'all'):
        fwer()
