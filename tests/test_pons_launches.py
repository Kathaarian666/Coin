import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import pons_launches  # noqa: E402


def test_anchored_puts_real_block_times_in_front():
    sample = np.array([[1000.0, 5000.0], [2000.0, 5100.0]])
    calls = []

    def get(b):
        calls.append(b)
        return 4000.0 + b / 10  # a block every 0.1 s

    out = pons_launches.anchored(sample, 0, 400, get)
    assert calls == [0, 400, 800]
    assert out[:3].tolist() == [[0.0, 4000.0], [400.0, 4040.0], [800.0, 4080.0]]
    assert out[3:].tolist() == sample.tolist()
    # a launch before the first trade is interpolated between real times, the same whatever comes after the sample
    longer = np.vstack([sample, [[9000.0, 9999.0]]])
    a = np.interp(600, out[:, 0], out[:, 1])
    b = np.interp(600, *pons_launches.anchored(longer, 0, 400, get).T)
    assert a == b == 4060.0


def test_anchored_no_days_before():
    sample = np.array([[1000.0, 5000.0], [2000.0, 5100.0]])
    assert pons_launches.anchored(sample, 1500, 400, lambda b: 1 / 0) is sample
