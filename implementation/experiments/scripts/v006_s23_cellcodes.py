"""S23 (registry g1 R4 S23; interfaces §13.6 I-D22, §13.8 Q3-36, §13.9 Q3-38; W-D19): number of distinct cell codes
in the NAS-HPO-Bench-II-Plus training data (Zenodo 20721374, 32 parquet files; card N-1 D-N8a), to tell whether
the data cover the 4 096 codes or the 1 011 representatives.

Reads **only** the columns `cellcode_*`: first the schema alone (`pyarrow.parquet.read_schema`, the only schema API,
Q3-38), refusal of a file without `cellcode_*` columns before any data is read, then `pandas.read_parquet(path,
columns=[cellcode_*])`. Never `read_pickle`, never a full read, no objective column. Column names filtered by the
prefix (`cellcode_0..5` in `api.py:14-19`, in parquet NIESPRAWDZONE, Q3-36).

Run only on the author's "uruchom" (I-D22):

    python scripts/v006_s23_cellcodes.py <file.parquet> [...]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq

#: Q3-36: column prefix of the cell codes.
CELLCODE_PREFIX = "cellcode_"


def _column_order(name: str):
    suffix = name[len(CELLCODE_PREFIX):]
    return (0, int(suffix), "") if suffix.isdigit() else (1, 0, suffix)


def cellcode_columns(path) -> list[str]:
    """Q3-36, Q3-38: the `cellcode_*` columns of the file from its schema alone; none -> ValueError."""
    names = list(pq.read_schema(path).names)
    cols = sorted((c for c in names if str(c).startswith(CELLCODE_PREFIX)), key=_column_order)
    if not cols:
        raise ValueError(f"{path}: no {CELLCODE_PREFIX}* columns in the schema (S23, Q3-36)")
    return cols


def count_distinct_cellcodes(paths) -> int:
    """I-D22 (W-D19): number of distinct tuples (cellcode_0, ..., cellcode_k) over all files. Every schema is read
    and checked before any data; files with different `cellcode_*` columns -> ValueError."""
    paths = [Path(p) for p in paths]
    if not paths:
        raise ValueError("no files")
    columns = [cellcode_columns(p) for p in paths]
    if any(c != columns[0] for c in columns):
        raise ValueError(f"files differ in their {CELLCODE_PREFIX}* columns: {columns}")
    codes: set[tuple] = set()
    for p, cols in zip(paths, columns):
        frame = pd.read_parquet(p, columns=cols)
        codes.update(frame[cols].itertuples(index=False, name=None))
    return len(codes)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("paths", nargs="+", type=Path, help="parquet files of the II-Plus training data")
    args = parser.parse_args(argv)
    print(count_distinct_cellcodes(args.paths))
    return 0


if __name__ == "__main__":
    sys.exit(main())
