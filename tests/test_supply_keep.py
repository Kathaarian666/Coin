import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import supply_keep  # noqa: E402


def test_keep_adds_new_never_changes_old(tmp_path):
    path = tmp_path / "supply.parquet"
    pd.DataFrame({"addr": ["0xa", "0xb"], "raw": [1.0, None]}).to_parquet(path)
    db = pd.DataFrame({"addr": ["0xa", "0xc"], "raw": [999.0, 3.0]})  # 0xa read again later with another value
    assert supply_keep.keep(db, path) == (2, 1)
    out = pd.read_parquet(path).set_index("addr").raw
    assert out["0xa"] == 1.0 and pd.isna(out["0xb"]) and out["0xc"] == 3.0
