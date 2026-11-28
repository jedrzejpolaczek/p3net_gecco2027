"""Statistical analyses of track G (interfaces §13.5 I-D16, §13.8, §13.9; registry G1 A1, TOST, T/T', M1, EX4,
R2-D10, R5-A; answers of round 12 Q1-52-Q1-55 and round 13 Q1-58).

- test_b (A1, W-D15): the studentized stratified permutation test (B), two-sided only (R2-D9); paired data
  {stratum: [(a_i, b_i), ...]}, a = first arm of the contrast (KG), integer sums of the three budgets (3m),
  smaller = better. Sensitivity analysis (A) and T' (T/T') reported beside it; they change no verdict.
- tost (TOST, M1, W-D15): KG vs V0 at h = 100, joint bootstrap (same seed indices for both arms), 90 %
  percentile CI, verdict as v005 `analysis_v005/tests.py:65-66`; label from the exact B_bar.
- power_class (EX4, R5-A): "power_ok" / "power_low" from the pilot (T_q, V, s) with an explicit n_pilot.
- y_pilot (R2-D10, author's decision 2026-11-28): Y of the two censoring models, exact fractions, no rounding.

Every random stream is explicit (`CLAUDE.md` §2): `default_rng([seed, CONTRAST_IDS[...]])`.
"""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from fractions import Fraction
from statistics import NormalDist, median

import numpy as np

from p3net.v006.measures import PREFIX_BUDGETS

#: §13.8 (Q1-52 (iii)): contrast ids of the stream `default_rng([seed, id])` [our numbering, the registry gives none]
CONTRAST_IDS: dict[str, int] = {"H1'": 1, "H2'": 2, "TOST": 3}
#: A1 step 6 / R2-D13: seed of the permutation stream; `TOST_SEED_V006` (R2-D13, `g1/v006-g1-decisions.md:571`)
PERMUTATION_SEED = 20261122
TOST_SEED_V006 = 20261122
#: A1 steps 6-7: number of arm swaps, relative tolerance of |z*| >= |z|
N_PERMUTATIONS = 1999
Z_TOLERANCE = 1e-9
#: A1 / R2-D9: minimal number of pairs per stratum (step 9: fewer -> contrast without result)
MIN_PAIRS = 2
#: A1: the paired values are sums of the three budgets to target (3m) -> raw difference in evaluations = / 3
N_TARGETS = 3
#: TOST (R2-D10, G1-V19): margin m = 0.147, 4 000 resamples, 90 % percentile CI, sensitivity T +- 1.645 SE
TOST_MARGIN = 0.147
TOST_RESAMPLES = 4000
TOST_CI = (0.05, 0.95)
TOST_SENSITIVITY_Z = 1.645
#: TOST label (exact fractions): B_bar < 0.147 mechanically equivalent; <= 0.2775 low information (synthetic,
#: no source); M1: N_B = #{k : B_k < 0.147}
LABEL_MECHANICAL = Fraction(147, 1000)
LABEL_LOW_INFORMATION = Fraction(2775, 10000)
#: TOST bootstrap chunk (memory only, does not change the stream)
_BOOT_CHUNK = 500
#: EX4 (R5-A): Moc(q) = Phi((T_q - 1.282 SE_p) / SE_d - 1.96), SE_p = sqrt(V_S1 + V_S2) / 2,
#: SE_d = sqrt(mean V * (n_pilot / 60) / 10); "power_ok" iff Moc >= 0.8 for both q
EX4_Z_BETA = 1.282
EX4_Z_ALPHA = 1.96
EX4_N_MAIN = 60
EX4_SE_DIVISOR = 10
EX4_POWER_TARGET = 0.8
EX4_POWER_OK, EX4_POWER_LOW = "power_ok", "power_low"
#: R2-D10: Y margin, grid k = 0..100 (r = k / 100), missing target at h = 100 is 101 (I-D17a)
Y_MARGIN = Fraction(147, 1000)
Y_GRID = range(0, 101)
Y_HORIZON = PREFIX_BUDGETS[-1]

_NORMAL = NormalDist()


# ---------------------------------------------------------------------------
# A1 steps 1-2 for one stratum (exact integers)
# ---------------------------------------------------------------------------

def _integral(value, stratum, index: int) -> int:
    """§13.16 (R8-A, Q1-66): an integer (`int` or a `float` with an integral value) -> int; otherwise
    ValueError with the stratum name and the pair index from 0 (input order), no truncation."""
    if isinstance(value, (bool, np.bool_)):
        raise ValueError(f"stratum {stratum!r}, pair {index}: non-integer value {value!r}")
    if isinstance(value, (int, np.integer)):
        return int(value)
    try:
        x = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"stratum {stratum!r}, pair {index}: non-integer value {value!r}") from None
    if not math.isfinite(x) or x != math.floor(x):
        raise ValueError(f"stratum {stratum!r}, pair {index}: non-integer value {value!r}")
    return int(x)


def _pairs(rows: Sequence[Sequence], stratum) -> tuple[np.ndarray, np.ndarray]:
    """§13.16 (R8-A): pairs (a_i, b_i) of integers (the sum of the three budgets to target); a non-integer
    value -> ValueError (stratum, pair index from 0), no truncation."""
    out = []
    for n, r in enumerate(rows):
        r = tuple(r)
        if len(r) != 2:
            raise ValueError(f"stratum {stratum!r}, pair {n}: expected (a, b), got {r!r}")
        out.append((_integral(r[0], stratum, n), _integral(r[1], stratum, n)))
    arr = np.asarray(out, dtype=np.int64).reshape(-1, 2)
    return arr[:, 0], arr[:, 1]


def _sign_matrix(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """A1 step 1: S[i, j] = sign(b_j - a_i), tie = 0 (works on a leading batch axis)."""
    return np.sign(b[..., None, :] - a[..., :, None])


def _stratum_terms(a: np.ndarray, b: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """A1 steps 1-2 on a batch (..., n): C (integer) and Phi_i = n (U_i + W_i) - 2C (integer)."""
    n = a.shape[-1]
    s = _sign_matrix(a, b)
    u, w = s.sum(-1), s.sum(-2)
    c = s.sum((-2, -1))
    phi = n * (u + w) - 2 * c[..., None]
    return c, phi


def _variance(phi: np.ndarray, n: int) -> np.ndarray:
    """A1 step 2: V_k = sum phi_i^2 / (n (n - 1)), phi_i = Phi_i / n^2."""
    return ((phi.astype(float) / n**2) ** 2).sum(-1) / (n * (n - 1))


def _z(t: float, se: float, t_is_zero: bool) -> float:
    """A1 step 4: z = T / SE; SE = 0 -> 0 for T = 0, sign(T) * inf otherwise."""
    if se > 0:
        return t / se
    return 0.0 if t_is_zero else math.copysign(math.inf, t)


def _at_least(stat: np.ndarray, ref: float) -> int:
    """A1 step 7: #{|x*| >= |x|} with relative tolerance 1e-9 (|x| = inf counts only infinite |x*|)."""
    ref = abs(ref)
    s = np.abs(stat)
    if math.isinf(ref):
        return int(np.isinf(s).sum())
    return int((s >= ref * (1.0 - Z_TOLERANCE)).sum())


# ---------------------------------------------------------------------------
# Test (B) (A1)
# ---------------------------------------------------------------------------

def test_b(runs_by_stratum: Mapping[str, Sequence[tuple[int, int]]], *, alpha: float, two_sided: bool = True,
           seed: int = PERMUTATION_SEED, contrast: str | None = None) -> dict:
    """W-D15 (A1 steps 1-9; R2-D9; §13.5 I-D16, §13.8 Q1-52).

    Input {stratum: [(a_i, b_i), ...]} (a = first arm of the contrast). Output: "status" ("ok" /
    "no_result"), "T", "SE", "z", "p" (p = (1 + c) / 2000 from 1 999 swaps), "reject" (p <= alpha),
    "direction" (sign of T; +1 = the first arm needs fewer evaluations), "delta_by_stratum",
    "n_by_stratum", "T_prime" (T/T', descriptive), "p_sensitivity" (analysis (A), no verdict),
    "n_permutations". Any stratum with n_k < 2 -> "no_result" with T / SE / z / p = None (A1 step 9).
    `two_sided=False` -> ValueError (R2-D9). Stream `default_rng([seed, CONTRAST_IDS[contrast]])`; `contrast=None`
    -> `default_rng([seed])` (tests only): the confirmatory analysis scripts always give `contrast` (A1 step 6;
    §13.13, I1-14 (a))."""
    if not two_sided:
        raise ValueError("test (B) is two-sided only (R2-D9)")
    if not runs_by_stratum:
        raise ValueError("test (B) needs at least one stratum")
    entropy = [seed] if contrast is None else [seed, CONTRAST_IDS[contrast]]
    names = list(runs_by_stratum)
    data = {k: _pairs(runs_by_stratum[k], k) for k in names}
    n_by = {k: int(len(data[k][0])) for k in names}
    delta_by = {k: (float(Fraction(int(_stratum_terms(*data[k])[0]), n_by[k] ** 2)) if n_by[k] else None)
                for k in names}
    out = {"status": "ok", "delta_by_stratum": delta_by, "n_by_stratum": n_by, "n_permutations": N_PERMUTATIONS}
    if any(n < MIN_PAIRS for n in n_by.values()):
        out.update(status="no_result", T=None, SE=None, z=None, p=None, reject=None, direction=None,
                   T_prime=None, p_sensitivity=None)
        return out

    K = len(names)
    lcm = math.lcm(*(n_by[k] ** 2 for k in names))
    # observed statistic
    num = 0          # K * lcm * T as an exact integer
    var_sum = 0.0
    phi_zero = True
    t_prime = []
    for k in names:
        a, b = data[k]
        n = n_by[k]
        c, phi = _stratum_terms(a, b)
        num += int(c) * (lcm // n**2)
        var_sum += float(_variance(phi, n))
        phi_zero &= not phi.any()
        d_k = Fraction(int(np.sign(b - a).sum()), n)
        t_prime.append((n * Fraction(int(c), n**2) - d_k) / (n - 1))
    t = num / (K * lcm)
    se = 0.0 if phi_zero else math.sqrt(var_sum) / K
    z = _z(t, se, num == 0)
    out.update(T=float(t), SE=float(se), z=float(z), T_prime=float(sum(t_prime) / K),
               direction=int(np.sign(num)))
    if se == 0 and num == 0:          # A1 step 5
        out.update(p=1.0, reject=bool(1.0 <= alpha), p_sensitivity=1.0)
        return out

    # A1 step 6: swaps within seeds, independent between seeds and strata
    rng = np.random.default_rng(entropy)
    num_star = np.zeros(N_PERMUTATIONS, dtype=np.int64)
    var_star = np.zeros(N_PERMUTATIONS)
    zero_star = np.ones(N_PERMUTATIONS, dtype=bool)
    for k in names:
        a, b = data[k]
        n = n_by[k]
        flip = rng.integers(0, 2, size=(N_PERMUTATIONS, n)).astype(bool)
        a_s, b_s = np.where(flip, b, a), np.where(flip, a, b)
        c_s, phi_s = _stratum_terms(a_s, b_s)
        num_star += c_s * (lcm // n**2)
        var_star += _variance(phi_s, n)
        zero_star &= ~phi_s.any(-1)
    t_star = num_star / (K * lcm)
    se_star = np.where(zero_star, 0.0, np.sqrt(var_star) / K)
    with np.errstate(divide="ignore", invalid="ignore"):
        z_star = np.where(se_star > 0, t_star / np.where(se_star > 0, se_star, 1.0),
                          np.where(num_star == 0, 0.0, np.sign(num_star) * np.inf))
    p = (1 + _at_least(z_star, z)) / (N_PERMUTATIONS + 1)
    # analysis (A): normal p; SE = 0 and T != 0 -> p from the swaps of T alone
    p_a = 2 * _NORMAL.cdf(-abs(z)) if se > 0 else (1 + _at_least(t_star, t)) / (N_PERMUTATIONS + 1)
    out.update(p=float(p), reject=bool(p <= alpha), p_sensitivity=float(p_a))
    return out


# ---------------------------------------------------------------------------
# TOST (registry TOST, M1; annex 1 report fields)
# ---------------------------------------------------------------------------

def _tost_verdict(lo: float, hi: float, m: float) -> str:
    """TOST base verdict as v005 `tests.py:65-66`: equivalent has priority."""
    return "equivalent" if -m < lo and hi < m else "different" if lo > 0 or hi < 0 else "inconclusive"


def _tost_label(b_bar: Fraction) -> str:
    if b_bar < LABEL_MECHANICAL:
        return "mechanically equivalent"
    if b_bar <= LABEL_LOW_INFORMATION:
        return "equivalent, low information"
    return "equivalent"


def tost(runs_by_stratum: Mapping[str, Sequence[tuple[int, int]]], *, margin: float = TOST_MARGIN,
         n_boot: int = TOST_RESAMPLES, seed: int = TOST_SEED_V006,
         histories_by_stratum: Mapping[str, Sequence[tuple]] | None = None) -> dict:
    """W-D15 (registry TOST, M1, T/T'; §13.8 Q1-53, §13.9 Q1-58). Input as `test_b` (a = KG, b = V0) at h = 100.

    Joint bootstrap: per stratum the same resampled seed indices for both arms, delta*_k = C*/n_k^2, T* = mean
    delta*_k; CI = 90 % percentile (np.quantile at 0.05 / 0.95); verdict as v005. Label only at "equivalent",
    from B_bar = mean B_k in exact fractions, B_k = 1 - s_k^2, s_k = c_k / n_k (c_k = pairs with identical
    measure); N_B = #{k : B_k < 0.147} (M1). h_k = share of seeds with identical KG and V0 history
    (`histories_by_stratum = {stratum: [(hist_KG, hist_V0), ...]}` in the order of the runs; None -> h_k = None).
    Sensitivity: T +- 1.645 SE (A1 SE), verdict beside it (changes no verdict). Stream
    `default_rng([seed, CONTRAST_IDS["TOST"]])`."""
    if not runs_by_stratum:
        raise ValueError("TOST needs at least one stratum")
    names = list(runs_by_stratum)
    rng = np.random.default_rng([seed, CONTRAST_IDS["TOST"]])
    per: dict = {}
    t_star = np.zeros(n_boot)
    t_exact = Fraction(0)
    t_prime = Fraction(0)
    var_sum = 0.0
    se_defined = True
    raw = []
    for k in names:
        a, b = _pairs(runs_by_stratum[k], k)
        n = len(a)
        if n == 0:
            raise ValueError(f"stratum {k!r} has no pairs")
        s = _sign_matrix(a, b)
        c_int = int(s.sum())
        delta = Fraction(c_int, n * n)
        same = int((a == b).sum())
        s_k = Fraction(same, n)
        h_k = None
        if histories_by_stratum is not None:
            hist = list(histories_by_stratum[k])
            if len(hist) != n:
                raise ValueError(f"stratum {k!r}: {len(hist)} histories for {n} pairs")
            h_k = Fraction(sum(1 for hk, hv in hist if hk == hv), n)
        per[k] = {"n_k": n, "c_k": same, "s_k": s_k, "B_k": 1 - s_k * s_k, "h_k": h_k, "delta_k": delta}
        t_exact += delta
        raw.extend(((b - a) / N_TARGETS).tolist())
        if n >= MIN_PAIRS:
            _, phi = _stratum_terms(a, b)
            var_sum += float(_variance(phi, n))
            d_k = Fraction(int(np.sign(b - a).sum()), n)
            t_prime += (n * delta - d_k) / (n - 1)
        else:
            se_defined = False
        # joint bootstrap: multiplicities w of the resampled seeds -> C* = w S w^T
        for start in range(0, n_boot, _BOOT_CHUNK):
            m = min(_BOOT_CHUNK, n_boot - start)
            idx = rng.integers(0, n, size=(m, n))
            w = np.bincount((idx + n * np.arange(m)[:, None]).ravel(), minlength=m * n).reshape(m, n)
            c_star = np.einsum("bi,ij,bj->b", w, s, w)
            t_star[start:start + m] += c_star / (n * n)
    K = len(names)
    t_star /= K
    t_exact /= K
    lo, hi = (float(x) for x in np.quantile(t_star, list(TOST_CI)))
    verdict = _tost_verdict(lo, hi, margin)
    b_bar = sum((per[k]["B_k"] for k in names), Fraction(0)) / K
    out = {
        "verdict": verdict,
        "label": _tost_label(b_bar) if verdict == "equivalent" else None,
        "T": float(t_exact), "ci": (lo, hi), "ci_excludes_zero": bool(lo > 0 or hi < 0),
        "B_bar": b_bar, "N_B": sum(1 for k in names if per[k]["B_k"] < LABEL_MECHANICAL),
        "per_stratum": per, "margin": margin, "n_boot": n_boot,
        "raw_difference_median": float(median(raw)),
        "T_prime": float(t_prime / K) if se_defined else None,
    }
    if se_defined:
        se = math.sqrt(var_sum) / K
        s_lo, s_hi = float(t_exact) - TOST_SENSITIVITY_Z * se, float(t_exact) + TOST_SENSITIVITY_Z * se
        out.update(SE=se, sensitivity_interval=(s_lo, s_hi), sensitivity_verdict=_tost_verdict(s_lo, s_hi, margin))
    else:
        out.update(SE=None, sensitivity_interval=None, sensitivity_verdict=None)
    return out


# ---------------------------------------------------------------------------
# EX4 power class (R5-A)
# ---------------------------------------------------------------------------

def power_class(by_q: Mapping[int, Mapping], *, n_pilot: int) -> str:
    """W-D15 (EX4, R5-A; §13.8 Q1-54): {q: {"T": T_q, "V": (V_S1, V_S2), "s": s | None}} -> "power_ok" iff
    Moc(q) = Phi((T_q - 1.282 SE_p) / SE_d - 1.96) >= 0.8 for every q, SE_p = sqrt(V_S1 + V_S2) / 2,
    SE_d = sqrt(mean V * (n_pilot / 60) / 10); s = None or SE_d = 0 -> "power_low"."""
    if not by_q:
        raise ValueError("power_class needs at least one q")
    for row in by_q.values():
        if row.get("s") is None:
            return EX4_POWER_LOW
        v = [float(x) for x in row["V"]]
        se_p = math.sqrt(sum(v)) / 2
        se_d = math.sqrt(sum(v) / len(v) * (n_pilot / EX4_N_MAIN) / EX4_SE_DIVISOR)
        if se_d == 0:
            return EX4_POWER_LOW
        power = _NORMAL.cdf((float(row["T"]) - EX4_Z_BETA * se_p) / se_d - EX4_Z_ALPHA)
        if power < EX4_POWER_TARGET:
            return EX4_POWER_LOW
    return EX4_POWER_OK


# ---------------------------------------------------------------------------
# Y (R2-D10)
# ---------------------------------------------------------------------------

def _sign_frac(x: Fraction) -> int:
    return (x > 0) - (x < 0)


def _delta_exact(a: Sequence[Fraction], b: Sequence[Fraction]) -> Fraction:
    """A1 steps 1-2: delta = C / n^2, S_ij = sign(b_j - a_i), exact."""
    n = len(a)
    return Fraction(sum(_sign_frac(bj - ai) for ai in a for bj in b), n * n)


def y_pilot(measures_by_stratum: Mapping[str, Sequence[Sequence[int]]], *, margin: Fraction = Y_MARGIN) -> dict:
    """W-D15 (R2-D10 with the author's rule of 2026-11-28; §13.8 Q1-55; R5-A: V0 runs of EX2). Input
    {stratum: [(m_1, m_2, m_3), ...]} (budgets to the targets @50 / @75 / @100, h = 100, 101 = missing).

    For k = 0..100, r = k / 100: model A m'_j = (100 - k)/100 * m_j for every j; model B the same only for
    m_j <= 100, m_j = 101 unchanged; exact fractions, no rounding. delta(k) = mean over strata of C / n_k^2 with
    a = transformed sum, b = original sum. Y_model = smallest k with delta >= margin (exact), none -> None.
    Deterministic (the registry seed 20261122 is recorded, no stream is used)."""
    if not measures_by_stratum:
        raise ValueError("y_pilot needs at least one stratum")
    margin = Fraction(margin)
    strata = {k: [tuple(Fraction(x) for x in run) for run in runs] for k, runs in measures_by_stratum.items()}
    for k, runs in strata.items():
        if not runs:
            raise ValueError(f"stratum {k!r} has no runs")
    out: dict = {"delta_by_r": {"A": {}, "B": {}}}
    for model in ("A", "B"):
        deltas = out["delta_by_r"][model]
        for k in Y_GRID:
            r = Fraction(100 - k, 100)
            per = []
            for runs in strata.values():
                orig = [sum(run) for run in runs]
                if model == "A":
                    new = [r * s for s in orig]
                else:
                    new = [sum(r * m if m <= Y_HORIZON else m for m in run) for run in runs]
                per.append(_delta_exact(new, orig))
            deltas[k] = sum(per, Fraction(0)) / len(per)
        out[f"Y_{model}"] = next((k for k in Y_GRID if deltas[k] >= margin), None)
    return out
