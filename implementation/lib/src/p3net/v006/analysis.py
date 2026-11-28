"""Analysis of track G (card `elympus-domain-graph.md` D-G14-D-G16, §9; interfaces §7, §10 I-S5-I-S7).

- h2_mode / h2_report (D-G14, W-G15): H2' is confirmatory only after H1' rejected in favour of KG;
  otherwise descriptive, without a p-value.
- interpretation_sentence (§9, W-G16): the sentence of the interpretation table from the H1' verdict, the
  H2' verdict and the EX4 class only.
- filter_validation (D-G15), leave_one_source_out (D-G16): descriptive, no p-value (W-G17).
- SOURCE_ONLY_GUARD (W-G17; card §14 Q1-32, Q1-38; I-S7 rounds 2-3): only source instances pass.
- CONTRAST_IDS, test_b, tost, power_class, y_pilot (I-D16, W-D15): defined in `p3net.v006.stats` (§13.5),
  re-exported here (round G4d prompt names this module); imported lazily on access (stats imports nothing
  from here, the lazy access only keeps this module's import light).
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Literal

from p3net.v006.graph import DomainGraph

# ---------------------------------------------------------------------------
# Instances (I-S7, Q1-12, Q1-34, Q1-36; registry g1 :178-186)
# ---------------------------------------------------------------------------

#: every instance name of track G, "<space>/<dataset>" (I-S7 round 3) plus the G1-15 slice
KNOWN_INSTANCES: frozenset[str] = frozenset({
    "NB201/cifar10-valid", "NB201/cifar100", "NB201/ImageNet16-120", "NB201/cifar10",
    "JAHS-Bench-201/cifar10", "JAHS-Bench-201/colorectal", "JAHS-Bench-201/fashion",
    "FCNet/protein", "FCNet/slice", "FCNet/naval", "FCNet/parkinsons",
    "NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10", "G1-15/cifar100",
})
#: registry g1 :186 "Wykluczone wszędzie" (Q1-34): never a source
EXCLUDED_EVERYWHERE: frozenset[str] = frozenset({
    "NB201/cifar10", "NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10",
})


def _source_only_guard(name: str, target: str) -> None:
    """W-G17 (G1-T6, D-G2; card §14 Q1-32, Q1-38): ValueError unless `name` is a known instance other
    than the fold target and outside "Wykluczone wszędzie"; exact names (default refusal)."""
    if target not in KNOWN_INSTANCES:
        raise ValueError(f"unknown target instance {target!r}")
    if name not in KNOWN_INSTANCES:
        raise ValueError(f"unknown instance {name!r} (default refusal, Q1-38)")
    if name == target:
        raise ValueError(f"{name!r} is the fold target (G1-T6)")
    if name in EXCLUDED_EVERYWHERE:
        raise ValueError(f"{name!r} is excluded everywhere (registry g1 :186)")


SOURCE_ONLY_GUARD = _source_only_guard

# ---------------------------------------------------------------------------
# H2' (D-G14, W-G15)
# ---------------------------------------------------------------------------

_P_VALUE_KEYS = ("p", "pval", "p_val", "pvalue", "p_value", "p_values", "pvalues")


def h2_mode(h1_rejected: bool, h1_direction_kg_better: bool) -> Literal["confirmatory", "descriptive"]:
    """W-G15 (D-G14, sequential procedure): confirmatory iff H1' rejected in favour of KG."""
    return "confirmatory" if (h1_rejected and h1_direction_kg_better) else "descriptive"


def _is_p_value_key(key: str) -> bool:
    k = str(key).lower().replace("-", "_").replace(" ", "_")
    return k in _P_VALUE_KEYS or k.startswith("p_value")


def h2_report(h1_rejected: bool, h1_direction_kg_better: bool, contrast: dict) -> dict:
    """W-G15 (I-S10, Q1-37): the KG vs KG-random contrast with "mode"; descriptive mode drops every
    p-value key, the rest (effect, raw difference, IQR, run counts) unchanged."""
    mode = h2_mode(h1_rejected, h1_direction_kg_better)
    out = {k: v for k, v in contrast.items() if mode == "confirmatory" or not _is_p_value_key(k)}
    out["mode"] = mode
    return out

# ---------------------------------------------------------------------------
# Interpretation table §9 (W-G16)
# ---------------------------------------------------------------------------

H1_VERDICTS = ("kg_better", "v0_better", "not_rejected")  # Q1-10
H2_VERDICTS = ("kg_better", "random_better", "not_rejected", None)  # Q1-10; None = not tested
EX4_CLASSES = ("power_ok", "power_low")  # Q1-10

#: card §9, Polish text verbatim; keys = rows 1-5 (Q1-10 (b))
_TABLE: dict[tuple[str, str | None], tuple[str, str]] = {
    ("kg_better", "kg_better"): (
        "row1", "Przeniesiona struktura zależności zmniejsza budżet do celu względem V0, a efekt zależy od "
        "treści grafu, nie tylko od jego gęstości."),
    ("kg_better", "not_rejected"): (
        "row2", "KG jest szybszy od V0; nie wykazano, że decyduje treść grafu — efekt może pochodzić z samej "
        "obecności krawędzi lub z wyłączenia reguły „VIG pusty”."),
    ("kg_better", "random_better"): (
        "row3", "KG jest szybszy od V0, ale graf losowy o tej samej gęstości jest szybszy od KG: korzyść nie "
        "wynika z treści przeniesionej struktury."),
    ("not_rejected", None): (
        "row4", "Nie wykazano różnicy między KG a V0 przy horyzoncie 350. Brak istotności nie oznacza "
        "równoważności; o równoważności przy horyzoncie 100 mówi osobno TOST."),
    ("v0_better", None): (
        "row5", "Przeniesiona struktura zależności spowalnia P3-eLyMPuS względem V0 na badanych "
        "przestrzeniach."),
}
#: card §9, EX4 "power < 0.8" (Q1-10 (c))
_LOW_POWER_PREFIX = "Eksploracyjnie: "
_LOW_POWER_SUFFIX = " Nie wykazano mocy 0,8."


def interpretation_sentence(h1_verdict: str, h2_verdict: str | None, ex4_class: str) -> tuple[str, str]:
    """W-G16 (card §9, I-S5): (row key, Polish sentence) from the three inputs only; inconsistent input
    (H2' verdict without H1' rejected in favour of KG, no H2' verdict after it, values outside the
    dictionary of Q1-10) -> ValueError (Q1-10 (d), Q1-31)."""
    if h1_verdict not in H1_VERDICTS:
        raise ValueError(f"h1_verdict must be one of {H1_VERDICTS}")
    if h2_verdict not in H2_VERDICTS:
        raise ValueError(f"h2_verdict must be one of {H2_VERDICTS}")
    if ex4_class not in EX4_CLASSES:
        raise ValueError(f"ex4_class must be one of {EX4_CLASSES}")
    key = (h1_verdict, h2_verdict)
    if key not in _TABLE:
        raise ValueError(f"inconsistent verdicts H1'={h1_verdict!r}, H2'={h2_verdict!r} (card §9)")
    row, text = _TABLE[key]
    if ex4_class == "power_low":
        text = _LOW_POWER_PREFIX + text + _LOW_POWER_SUFFIX
    return row, text

# ---------------------------------------------------------------------------
# Validations on sources (D-G15, D-G16, W-G17)
# ---------------------------------------------------------------------------

_OBJECTIVES = (("f1", "edges_f1"), ("f2", "edges_f2"))


def _compare_edges(edges: frozenset, reference: frozenset) -> dict:
    union = edges | reference
    # I1-08: Jaccard of two empty edge sets = 1.0 (accepted convention)
    jaccard = len(edges & reference) / len(union) if union else 1.0
    return {"jaccard": jaccard, "false": len(edges - reference), "missing": len(reference - edges)}


def filter_validation(edges_with_b: DomainGraph, edges_without_b: DomainGraph, reference: DomainGraph) -> dict:
    """D-G15 (G2-D2a after b-1; W-G17, I-S6): top-q* edges with and without filter B vs the reference from
    the mean over seeds -- Jaccard, false and missing edges, per objective; descriptive, no p-value."""
    out = {}
    for name, attr in _OBJECTIVES:
        ref = getattr(reference, attr)
        out[name] = {"with_b": _compare_edges(getattr(edges_with_b, attr), ref),
                     "without_b": _compare_edges(getattr(edges_without_b, attr), ref)}
    return out


def leave_one_source_out(edges_by_source: Mapping[str, DomainGraph], target: str) -> dict:
    """D-G16 (G2-D2b after b-1; W-G17, Q1-35): per objective and ordered pair of sources (A, B), the share
    of the top-q* edges of A that are top-q* edges of the held-out B, with |E_A|; descriptive, no p-value.
    Every key passes SOURCE_ONLY_GUARD(key, target)."""
    for name in edges_by_source:
        SOURCE_ONLY_GUARD(name, target)
    names = sorted(edges_by_source)
    out: dict = {}
    for obj, attr in _OBJECTIVES:
        out[obj] = {}
        for a in names:
            ea = getattr(edges_by_source[a], attr)
            for b in names:
                if a == b:
                    continue
                eb = getattr(edges_by_source[b], attr)
                # I1-08: share undefined for |E_A| = 0 -> None (accepted)
                frac = len(ea & eb) / len(ea) if ea else None
                out[obj][(a, b)] = {"fraction": frac, "n_edges": len(ea)}
    return out


# ---------------------------------------------------------------------------
# Analyses of round G4d (I-D16; defined in p3net.v006.stats, §13.5)
# ---------------------------------------------------------------------------

_STATS_NAMES = ("CONTRAST_IDS", "test_b", "tost", "power_class", "y_pilot")


def __getattr__(name: str):
    if name in _STATS_NAMES:
        from p3net.v006 import stats

        return getattr(stats, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
