"""The crash-safe pipeline of `scripts/run_pipeline.py` for the v006 plan (interfaces §12.1; W-H7).

Same command line as `run_pipeline.py` (`--help` lists the same options); default plan
`configs/pipeline/v006.yaml`. `main` runs `run_pipeline.main` with, for the duration of the call and in this
process only, four substitutions in the `run_pipeline` module (no existing file changes, decision I2-14):
- its `run_experiment` reference -> a view of `scripts.run_experiment` whose `run_single`, `persist_run` and
  `build_substrate` are the v006 functions (`scripts/run_experiment_v006.py`) -- used by `Pipeline`, the
  `checks` stage (determinism) and `preflight`;
- `DEFAULT_PLAN` -> `configs/pipeline/v006.yaml`;
- `__file__` -> this script, so the worker processes it starts are v006 workers too;
- `cards_and_claims` -> `cards_and_claims_v006`: the `checks` stage (`cards: true`) checks the v006 cards in
  `notes/plans/v006/v006-sources/` (I2-19 (1), plan G7 I-3, §12.4), not the v005 archive.

    python scripts/run_pipeline_v006.py --dry-run
"""

from __future__ import annotations

import sys
import traceback
import types
from pathlib import Path

EXPERIMENTS_ROOT = Path(__file__).resolve().parent.parent
if str(EXPERIMENTS_ROOT) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS_ROOT))

from p3net.v006.stages import run_root_name  # noqa: E402

from scripts import run_experiment, run_experiment_v006, run_pipeline  # noqa: E402

DEFAULT_PLAN = EXPERIMENTS_ROOT / "configs" / "pipeline" / "v006.yaml"
REPO_ROOT = EXPERIMENTS_ROOT.parents[1]
#: I2-19 (1), §12.4: the v006 cards and claims.
V006_NOTES = REPO_ROOT / "notes" / "plans" / "v006"
# I2-20 (accepted, g4/v006-g4-answers.md): `v006-sources/` also holds working documents without a card status (`domain-graph-lit-candidates.md`,
# `domain-graph-lit-report.md`); the checked cards are the four that define the W properties
# (`v006-interfaces.md:10-11`); the claims table `v006-claims.md` (CLAUDE.md §4) does not exist yet and is
# required, as v005's (`run_pipeline.py:819-838`).
V006_CARDS: tuple[str, ...] = ("elympus-domain-graph.md", "p3net-gate-quantile.md", "nashpobench2plus.md",
                               "domain-graph-pairs.md")
V006_CLAIMS = "v006-claims.md"


def run_root_for(*, commit: str, item: str, runs_dir: Path | None = None) -> Path:
    """I-D21 (R4 S20; Q3-35; W-D18): run root of a pre-G6b item or of N-4 / N-5, `<runs_dir>/<commit>-<item>`
    (`runs_dir` defaults to `run_pipeline.RUNS_DIR`, the v005 run roots); pass it as `--run-root`."""
    return Path(run_pipeline.RUNS_DIR if runs_dir is None else runs_dir) / run_root_name(commit=commit, item=item)


def cards_and_claims_v006(notes: Path = V006_NOTES) -> dict:
    """I2-19 (1), §12.4 (v005-verification-protocol §5.5 for v006): every v006 card approved (status line with
    "ZATWIERDZONA"); every row `C-...` of `v006-claims.md` names a test and is marked as passing (the v005 rule)."""
    problems: list[str] = []
    for name in V006_CARDS:
        card = notes / "v006-sources" / name
        if not card.exists():
            problems.append(f"card missing: {name}")
            continue
        status = next((ln for ln in card.read_text(encoding="utf-8").splitlines() if ln.startswith("Status:")), "")
        if "ZATWIERDZONA" not in status:
            problems.append(f"card not approved: {name}")
    claims = notes / V006_CLAIMS
    if not claims.exists():
        problems.append(f"{V006_CLAIMS} missing")
    else:
        for ln in claims.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cells) >= 5 and cells[0].startswith("C-"):
                if not cells[3] or cells[3] in ("-", "—"):
                    problems.append(f"{cells[0]}: no test")
                if "✅" not in cells[4] and "niesprawdzalne" not in cells[4]:
                    problems.append(f"{cells[0]}: status {ascii(cells[4])}")
    return {"passed": not problems, "problems": problems}


class _RunExperimentV006(types.ModuleType):
    """`scripts.run_experiment` with the v006 run, persist and substrate functions."""

    run_single = staticmethod(run_experiment_v006.run_single_v006)
    persist_run = staticmethod(run_experiment_v006.persist_run_v006)
    build_substrate = staticmethod(run_experiment_v006.build_substrate_v006)

    def __getattr__(self, name):
        return getattr(run_experiment, name)


def main(argv: list[str] | None = None) -> int:
    """§12.1: `run_pipeline.main(argv)` with the v006 functions and the v006 default plan."""
    saved = (run_pipeline.run_experiment, run_pipeline.DEFAULT_PLAN, run_pipeline.__file__,
             run_pipeline.cards_and_claims)
    run_pipeline.run_experiment = _RunExperimentV006("run_experiment_v006_view")
    run_pipeline.DEFAULT_PLAN = DEFAULT_PLAN
    run_pipeline.__file__ = str(Path(__file__).resolve())
    run_pipeline.cards_and_claims = cards_and_claims_v006
    try:
        return run_pipeline.main(argv)
    finally:
        (run_pipeline.run_experiment, run_pipeline.DEFAULT_PLAN, run_pipeline.__file__,
         run_pipeline.cards_and_claims) = saved


if __name__ == "__main__":
    try:
        code = main()
    except KeyboardInterrupt:
        code = 2
    except Exception:  # noqa: BLE001
        traceback.print_exc()
        code = run_pipeline.EXIT_CRASH
    sys.exit(code)
