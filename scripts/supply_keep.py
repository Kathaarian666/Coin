"""Keep coin supplies fixed across runs (PROJE.md §4.16h): add the DB's new coins to the veri branch's supply.parquet,
never change a value already there (a value read again later can differ, and the model's FDV with it).

  python scripts/supply_keep.py <trades.db> <veri>/supply.parquet
"""
import sqlite3
import sys
from pathlib import Path

import pandas as pd


def keep(db_rows: pd.DataFrame, path: Path) -> tuple[int, int]:
    old = pd.read_parquet(path) if path.exists() else db_rows.iloc[:0]
    new = db_rows[~db_rows.addr.isin(set(old.addr))]
    pd.concat([old, new], ignore_index=True).to_parquet(path, compression="zstd", index=False)
    return len(old), len(new)


if __name__ == "__main__":
    rows = pd.read_sql("SELECT addr, raw FROM supply", sqlite3.connect(sys.argv[1]))
    n_old, n_new = keep(rows, Path(sys.argv[2]))
    print(f"arz: {n_old} eski, {n_new} yeni coin")
