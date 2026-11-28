"""The pair table: pair list from the space definitions, control assessment, kappa, literature aggregation
(card `notes/plans/v006/v006-sources/domain-graph-pairs.md`, W-P1-W-P11; protocol `domain-graph-lit-protocol.md`
§2, §5; interfaces §6 and §10 I-P1).

The table only controls and reports the computed base (R2-P22, G1-V16): nothing here changes the base, q, the
arms or the hypotheses. `pair_rows` uses definitions only: no benchmark table, surrogate or file (W-P3).
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass
from itertools import combinations
from typing import Literal

from p3net.v006.benchmarks import nhb2plus

# -- space definitions (card §2, protocol §2) ------------------------------------------------------------

_EDGES = nhb2plus.EDGE_NAMES  # I2-04 (a): edge names (also NB201, JAHS-Bench-201)
#: Genotype coordinate names per space. Sources [SPR]: JAHS `experiments/search_spaces/nas_genotype.py:47-52`
#: (6 edges, then the 4 hyperparameters); FCNet `fcnet_genotype.py:41-51`; NAS-HPO-Bench-II
#: `nas_hpo_bench_ii_genotype.py:58`; II-Plus `nhb2plus.VARIABLES` (D-N1). The lib package does not import
#: the experiments package, so the names are restated here.
SPACE_VARIABLES: dict[str, tuple[str, ...]] = {
    "NB201": _EDGES,
    "JAHS-Bench-201": _EDGES + ("learning_rate", "weight_decay", "activation", "trivial_augment"),
    "FCNet": ("n_units_1", "n_units_2", "activation_fn_1", "activation_fn_2", "dropout_1", "dropout_2",
              "init_lr", "lr_schedule", "batch_size"),
    "NAS-HPO-Bench-II": _EDGES + ("learning_rate", "batch_size"),
    "NAS-HPO-Bench-II-Plus": nhb2plus.VARIABLES,
}
# I2-07 (a): card §2 counts rows per dataset (NB201 x1, JAHS x3, FCNet x4, NHB x1, II-Plus x1) = the target
# instances of the register (G1-T6 table; Q1-12, Q1-36 names); D, N per source go in columns.
SPACE_DATASETS: dict[str, tuple[str, ...]] = {
    "NB201": ("cifar10-valid",),
    "JAHS-Bench-201": ("cifar10", "colorectal", "fashion"),
    "FCNet": ("protein", "slice", "naval", "parkinsons"),
    "NAS-HPO-Bench-II": ("cifar10",),
    "NAS-HPO-Bench-II-Plus": ("cifar10",),
}
#: R3-N6, D-N5, W-P4: definition edges per space (names), today only II-Plus momentum-optimizer.
DEFINITION_EDGES: dict[str, frozenset[frozenset[str]]] = {
    "NAS-HPO-Bench-II-Plus": frozenset({frozenset(nhb2plus.VARIABLES[i] for i in nhb2plus.DEFINITION_PAIR)}),
}
OBJECTIVES = ("f1", "f2")
#: W-P5, Q2-16: measurement columns emptied for the target instance.
MEASUREMENT_COLUMNS = ("D", "N", "edge_in_base")

# -- states and assessments (protocol §5, G2-D8; Polish strings, Q2-17 (a)) ------------------------------
DEP_NL = "zależna (nieliniowo)"
DEP = "zależna"
INDEP = "niezależna"
NO_SOURCE = "brak źródła"
AGREE = "zgodne"
CONTRA = "sprzeczne"


def pair_rows(space_name: str) -> list[dict]:
    """W-P1-W-P4 (card §4): rows (space, dataset, pair, objective) for every dataset of the space; pairs (i, j),
    i < j in genotype coordinate order, f1 before f2, pair by pair (Q2-15 (d)); `definition_edge` (R3-N6) and
    `shared_with_nhb2` (D-N9, the 28 pairs on II-Plus). Definitions only (W-P3)."""
    if space_name not in SPACE_VARIABLES:
        raise ValueError(f"unknown space {space_name!r}; expected one of {tuple(SPACE_VARIABLES)}")
    names = SPACE_VARIABLES[space_name]
    defs = DEFINITION_EDGES.get(space_name, frozenset())
    shared = ({frozenset(p) for p in nhb2plus.NHB2_SHARED_PAIRS}
              if space_name == "NAS-HPO-Bench-II-Plus" else set())
    rows = []
    for dataset in SPACE_DATASETS[space_name]:
        for pair in combinations(names, 2):
            for obj in OBJECTIVES:
                rows.append({"space": space_name, "dataset": dataset, "pair": pair, "objective": obj,
                             "definition_edge": frozenset(pair) in defs,
                             "shared_with_nhb2": frozenset(pair) in shared})
    return rows


def mark_target_rows(rows: list[dict], target: tuple[str, str]) -> list[dict]:
    """W-P5 (card §3, G1-T6; Q2-16): a copy of the rows; for rows of the target (space, dataset) the
    measurement columns "D", "N", "edge_in_base" are None. The input is not modified."""
    out = []
    for r in rows:
        r = dict(r)
        if (r["space"], r["dataset"]) == tuple(target):
            for col in MEASUREMENT_COLUMNS:
                r[col] = None
        out.append(r)
    return out


def literature_assessment(D: float | None, N: float | None, lit_state: str) -> str:
    """W-P6 (G2-D8, card §3): "zależna*" with D > N -> "zgodne", D <= N -> "sprzeczne"; "niezależna" with
    D <= N -> "zgodne", D > N -> "sprzeczne"; no literature source, no D or no N (Q2-17 (b)) -> "brak źródła"."""
    if D is None or N is None or lit_state == NO_SOURCE:
        return NO_SOURCE
    if lit_state in (DEP, DEP_NL):
        return AGREE if D > N else CONTRA
    if lit_state == INDEP:
        return AGREE if D <= N else CONTRA
    raise ValueError(f"unknown literature state {lit_state!r}")


def cohen_kappa(codes_a: Sequence[str], codes_b: Sequence[str]) -> float:
    """W-P7 (G2-D5): Cohen's kappa of the two pre-discussion codings, (p_o - p_e) / (1 - p_e). Different
    lengths -> ValueError; p_e = 1 -> 1.0 at full agreement, otherwise ValueError (Q2-20)."""
    a, b = list(codes_a), list(codes_b)
    if len(a) != len(b):
        raise ValueError("codings of different length")
    if not a:
        raise ValueError("empty codings")
    n = len(a)
    p_o = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    p_e = sum(ca[k] * cb[k] for k in ca) / (n * n)
    if p_e == 1.0:
        if p_o == 1.0:
            return 1.0
        raise ValueError("kappa undefined: p_e = 1 without full agreement")
    return (p_o - p_e) / (1.0 - p_e)


@dataclass(frozen=True)
class Claim:
    """One claim of a paper (extraction form, protocol §5)."""

    paper: str
    pair: tuple[str, str]
    objective: Literal["f1", "f2"]
    type: Literal["measurement", "analytic_rule", "both"]
    state: Literal["dependent", "dependent_nonlinear", "independent", "unclear"]
    r6: bool = False
    llm_only: bool = False


_DEPENDENT = ("dependent", "dependent_nonlinear")
_MEASURED = ("measurement", "both")


def claim_rule_state(c: Claim) -> str | None:
    """W-P11 (G2-D8, G2-D14): measurement/both + dependent* -> "zależna (nieliniowo)" (R-1); analytic_rule +
    dependent* -> "zależna" (R-2); independent -> "niezależna" (R-3, R-3 analytic); unclear -> None."""
    if c.state in _DEPENDENT:
        return DEP_NL if c.type in _MEASURED else DEP
    if c.state == "independent":
        return INDEP
    if c.state == "unclear":
        return None
    raise ValueError(f"unknown claim state {c.state!r}")


def _paper_votes(claims: Sequence[Claim]) -> dict[str, tuple[str, bool]]:
    """W-P8, Q2-18 (b), Q2-28, Q2-30: per paper (first-appearance order), from its non-R-6 claims with a state:
    the prevailing side ("dep" / "indep"), a tie abstains; a "dep" paper is a measurement paper iff its
    measurement/both dependent claims >= its analytic dependent claims. Returns paper -> (side, measured)."""
    by_paper: dict[str, list[Claim]] = {}
    for c in claims:
        if not c.r6 and claim_rule_state(c) is not None:
            by_paper.setdefault(c.paper, []).append(c)
    votes = {}
    for paper, cs in by_paper.items():
        dep = [c for c in cs if c.state in _DEPENDENT]
        n_indep = len(cs) - len(dep)
        if len(dep) == n_indep:
            continue
        if len(dep) > n_indep:
            measured = sum(c.type in _MEASURED for c in dep)
            votes[paper] = ("dep", measured >= len(dep) - measured)
        else:
            votes[paper] = ("indep", False)
    return votes


def _state(votes: dict[str, tuple[str, bool]]) -> str:
    """W-P8, W-P9, Q2-18 (c): majority of papers; a tie (also 0 : 0) -> "brak źródła", never "niezależna";
    a dependent majority is "zależna (nieliniowo)" iff measurement papers >= analytic papers among them."""
    dep = [m for side, m in votes.values() if side == "dep"]
    n_indep = len(votes) - len(dep)
    if len(dep) == n_indep:
        return NO_SOURCE
    if len(dep) < n_indep:
        return INDEP
    measured = sum(dep)
    return DEP_NL if measured >= len(dep) - measured else DEP


def aggregate_literature(claims: Sequence[Claim]) -> dict:
    """W-P8-W-P11 (G2-D5, G2-D14; I-P1, Q2-18, Q2-25, Q2-26): the literature state of one pair and objective.

    Keys: "state"; "n_dependent", "n_independent" (voting papers); "flag" = "źródła sprzeczne (k z n)" when
    both sides have papers (n = voting papers, k = minority, k = n/2 at a tie), else None; "flag_papers" =
    minority papers (all voting papers at a tie); "papers" = voting papers; "r6_papers" (R-6 claims, not in
    the state, W-P10); "llm_papers" = papers whose claims are all LLM-only; "state_without_llm" = the state
    with those papers removed (W-P11)."""
    claims = list(claims)
    votes = _paper_votes(claims)
    dep = [p for p, (side, _) in votes.items() if side == "dep"]
    indep = [p for p, (side, _) in votes.items() if side == "indep"]
    flag, flag_papers = None, []
    if dep and indep:
        n = len(dep) + len(indep)
        flag = f"źródła sprzeczne ({min(len(dep), len(indep))} z {n})"
        if len(dep) == len(indep):
            flag_papers = list(votes)
        else:
            flag_papers = indep if len(dep) > len(indep) else dep
    papers_in_order = list(dict.fromkeys(c.paper for c in claims))
    llm_papers = [p for p in papers_in_order if all(c.llm_only for c in claims if c.paper == p)]
    without = [c for c in claims if c.paper not in set(llm_papers)]
    return {
        "state": _state(votes),
        "n_dependent": len(dep),
        "n_independent": len(indep),
        "flag": flag,
        "flag_papers": flag_papers,
        "papers": list(votes),
        "r6_papers": list(dict.fromkeys(c.paper for c in claims if c.r6)),
        "llm_papers": llm_papers,
        "state_without_llm": _state(_paper_votes(without)),
    }
