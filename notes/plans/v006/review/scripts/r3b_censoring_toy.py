"""Review 3B, finding R3B-02: censoring of the D-G12 measure (targets @100/@200/@350 = medians of the reference
arm, missing = 351) under a TOY trajectory model. SYNTHETIC ONLY -- no benchmark value is read.

Model (our assumption, not from any source): indicator I(t) = 1 - exp(-(t / tau)^0.7), t = 1..350, monotone,
deterministic per run; log tau = log(tau0) + s * (sqrt(rho) Z_seed + sqrt(1 - rho) eps). Reference arm (canonical P3
stand-in): tau0 = 100, 30 runs, targets = median of I(b) at b = 100, 200, 350. Arms V0 / KG: 60 runs per stratum,
tau0 = 100 * m (m > 1 = slower than the reference). Measure per run = mean of the three budgets to target
(first t with I(t) >= target, else 351), as p3net.v006.measures.main_measure.

Outputs: share of runs with the @350 component censored, with >= 1 component censored, with all three censored
(the share CENS = 0.108 of h1p_power.py refers to a single latent value), and the share of tied pairs within a
stratum. Seed 20261128. Runtime < 5 s.
"""
import numpy as np

SEED, HOR, MISS = 20261128, 350, 351
T = np.arange(1, HOR + 1)


def traces(tau):
    return 1 - np.exp(-(T[None, :] / tau[:, None]) ** 0.7)


def btt(tr, target):
    hit = tr >= target
    first = np.where(hit.any(1), hit.argmax(1) + 1, MISS)
    return first


def measure(tr, targets):
    comps = np.stack([btt(tr, targets[b]) for b in (100, 200, 350)], 1)
    return comps.mean(1), comps


def main():
    rng = np.random.default_rng(SEED)
    out = []
    for s in (0.3, 0.6):
        for m in (1.0, 1.2, 1.5):
            ref = traces(100 * np.exp(s * rng.standard_normal(30)))
            targets = {b: np.median(ref[:, b - 1]) for b in (100, 200, 350)}
            res = []
            for _ in range(200):  # 200 strata
                tau = 100 * m * np.exp(s * rng.standard_normal(60))
                M, comps = measure(traces(tau), targets)
                ties = (M[:, None] == M[None, :]).sum() - 60
                res.append(((comps[:, 2] == MISS).mean(), (comps == MISS).any(1).mean(),
                            (comps == MISS).all(1).mean(), ties / (60 * 59)))
            r = np.mean(res, 0)
            out.append((s, m, *r))
            print(f"s={s:.1f} m={m:.1f}: @350 censored {r[0]:.3f}; >=1 comp censored {r[1]:.3f}; "
                  f"all 3 censored {r[2]:.3f}; tied pairs {r[3]:.3f}")
    return out


if __name__ == "__main__":
    main()
