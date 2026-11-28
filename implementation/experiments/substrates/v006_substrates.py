"""`Substrate` wrappers around the v006 benchmark adapters (interfaces §12.1, §12.3 I-H1; W-H5).

- `NB201SourceHarnessSubstrate(adapter)`: around `p3net.v006.benchmarks.nb201_source.NB201SourceSubstrate`
  (source instances cifar100 / ImageNet16-120; single fidelity, 200 epochs, W-B2).
- `NHB2PlusHarnessSubstrate(adapter)`: around `p3net.v006.benchmarks.nhb2plus.NHB2PlusSubstrate` (single
  fidelity, 12 epochs, D-N2, D-N3); `close()` stops the bridge (W-N9) -- `run_pipeline._close` calls it.

One adapter query answers both objectives, so `objectives` queries once; `query_f1` / `analytic_f2` are its
components (as the v005 benchmarks whose f2 is not independent of f1, `substrates/nas_bench_201.py`).
The harness holds domain values; the II-Plus adapter takes value indices (Q2-06), so the wrapper translates.
"""

from __future__ import annotations

from typing import Any

from p3net.problem.genotype import Genotype
from p3net.problem.objectives import Objectives

from substrates.base import FidelityLevel, Substrate

#: W-B2, G1-O6: 200-epoch results.
NB201_EPOCHS = 200
#: D-N2, D-N3: epoch 12.
IIPLUS_EPOCHS = 12


class NB201SourceHarnessSubstrate(Substrate):
    """W-H5 (W-B2): one fidelity level (200 epochs); `objectives(g)` = `adapter.query(g)`."""

    def __init__(self, adapter: Any):
        self.adapter = adapter

    def fidelity_ladder(self) -> tuple[FidelityLevel, ...]:
        return (FidelityLevel(rank=0, config={"epochs": NB201_EPOCHS}),)

    def objectives(self, genotype: Genotype) -> Objectives:
        f1, f2 = self.adapter.query(genotype)
        return (float(f1), float(f2))

    def query_f1(self, genotype: Genotype, fidelity: FidelityLevel) -> float:
        return self.objectives(genotype)[0]

    def analytic_f2(self, genotype: Genotype) -> float:
        return self.objectives(genotype)[1]

    def instance_name(self) -> str:
        return self.adapter.instance_name()

    def f1_split(self) -> str:
        return "valid"


class NHB2PlusHarnessSubstrate(Substrate):
    """W-H5 (W-N9, D-N2, D-N3): one fidelity level (12 epochs); `objectives(g)` = `adapter.objectives` on the
    value indices of `g`; `close()` and `bridge_pid()` delegate to the adapter."""

    def __init__(self, adapter: Any):
        self.adapter = adapter
        from p3net.v006.benchmarks.nhb2plus import DOMAINS, VARIABLES

        self._index = [{v: i for i, v in enumerate(DOMAINS[name])} for name in VARIABLES]

    def to_indices(self, genotype: Genotype) -> Genotype:
        """Harness domain values -> adapter indices (Q2-06); a value outside the D-N1 grid -> ValueError."""
        # I2-15, §12.4 I-H5: the harness holds domain values (as v005); the adapter takes indices (Q2-06).
        if len(genotype.values) != len(self._index):
            raise ValueError(f"II-Plus genotype needs {len(self._index)} coordinates, got {len(genotype.values)}")
        try:
            return Genotype(values=tuple(m[v] for m, v in zip(self._index, genotype.values)))
        except KeyError:
            raise ValueError("II-Plus genotype value outside the D-N1 grid (W-N1)") from None

    def fidelity_ladder(self) -> tuple[FidelityLevel, ...]:
        return (FidelityLevel(rank=0, config={"epochs": IIPLUS_EPOCHS}),)

    def objectives(self, genotype: Genotype) -> Objectives:
        f1, f2 = self.adapter.objectives(self.to_indices(genotype))
        return (float(f1), float(f2))

    def query_f1(self, genotype: Genotype, fidelity: FidelityLevel) -> float:
        return self.objectives(genotype)[0]

    def analytic_f2(self, genotype: Genotype) -> float:
        return self.objectives(genotype)[1]

    def f1_split(self) -> str:
        return "valid"

    def bridge_pid(self) -> int | None:
        return self.adapter.bridge_pid()

    def close(self) -> None:
        self.adapter.close()
