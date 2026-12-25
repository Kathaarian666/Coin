import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import rise_study  # noqa: E402


def test_ordered_ignores_input_order():
    df = pd.DataFrame({"coin": ["0xc", "0xa", "0xb", "0xd"], "ts": [5.0, 5.0, 1.0, 5.0], "x": [1, 2, 3, 4]})
    a = rise_study.ordered(df)
    b = rise_study.ordered(df.iloc[[3, 1, 0, 2]])
    assert a.equals(b)
    assert a.coin.tolist() == ["0xb", "0xa", "0xc", "0xd"]
