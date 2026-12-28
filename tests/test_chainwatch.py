"""rhscanner/chainwatch.py keeps the chain-wide rug rate live: the same answer as v4_chain.summarize + scorecard's
market_rug_rate computed afterwards from all the logs (a drain whose peak a later add beats counts live until then)."""
import random
import sqlite3
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import scorecard  # noqa: E402
import v4_chain  # noqa: E402

from rhscanner import chainwatch  # noqa: E402
from rhscanner.exam import MODIFY  # noqa: E402
from rhscanner.hooks import TOPIC_V4_INITIALIZE  # noqa: E402

T0, B0 = 1_800_000_000.0, 100_000_000


def _w(v):
    return f"{v % (1 << 256):064x}"


def _events(rng, n_pools, blocks):
    """Random pools: born, first add, later adds / removals, some drained; no refill above an old peak after a drain."""
    logs, li = [], 0
    for i in range(n_pools):
        pid = "0x" + f"{i:064x}"
        born = B0 + rng.randint(0, blocks)
        logs.append((born, TOPIC_V4_INITIALIZE, pid, "0x" + "0" * 64 * 5))
        net, b = 0, born
        if rng.random() < 0.9:
            net = 10**18 * rng.randint(1, 50)
            logs.append((b, MODIFY, pid, "0x" + _w(0) + _w(0) + _w(net) + _w(0)))
            for _ in range(rng.randint(0, 6)):
                b += rng.randint(1, 40_000)
                if rng.random() < 0.35 and net > 0:
                    d = -net if rng.random() < 0.7 else -(net // 2)
                else:
                    d = net // 20 if net else 0  # small refill, never above the peak after a drain
                net += d
                logs.append((b, MODIFY, pid, "0x" + _w(0) + _w(0) + _w(d) + _w(0)))
    out = []
    for b, topic, pid, data in sorted(logs, key=lambda x: (x[0], x[1] == MODIFY)):
        li += 1
        topics = [topic, pid] + (["0x" + "0" * 24 + "ab" * 20] if topic == MODIFY else ["0x" + "0" * 64] * 2)
        out.append({"blockNumber": hex(b), "logIndex": hex(li), "topics": topics, "data": data, "transactionHash": "0x1"})
    return out


@pytest.mark.parametrize("seed", [1, 2, 3])
def test_live_rate_matches_the_exam(seed):
    rng = random.Random(seed)
    span = int(40 * 3600 * chainwatch.BPS)  # 40 h of chain
    logs = _events(rng, 400, span)
    clock = lambda b: T0 + (b - B0) / chainwatch.BPS  # noqa: E731
    init = pd.DataFrame([v4_chain.decode_init(e) for e in logs if e["topics"][0] == TOPIC_V4_INITIALIZE])
    ml = pd.DataFrame([v4_chain.decode_ml(e) for e in logs if e["topics"][0] == MODIFY])
    s = v4_chain.summarize(init, ml, lambda blocks: np.array([clock(b) for b in blocks]))
    m = scorecard.market_rug(s)
    watch = chainwatch.ChainWatch(sqlite3.connect(":memory:"))
    watch.restart(B0 - 1, T0 - 1e6)
    for h in range(0, 41, 1):  # hourly polls, each rate asked right after the poll that covers it
        lo, hi = B0 + int(h * 3600 * chainwatch.BPS), B0 + int((h + 1) * 3600 * chainwatch.BPS) - 1
        watch.apply([e for e in logs if lo <= int(e["blockNumber"], 16) <= hi], clock)
        t = clock(hi)
        want = scorecard.market_rug_rate(m[m["add"] <= t], t)
        got = watch.rate(t)
        assert (got is None and np.isnan(want)) or got == pytest.approx(want), h
    assert got is not None


def test_a_hole_makes_the_rate_unknown_not_zero():
    watch = chainwatch.ChainWatch(sqlite3.connect(":memory:"))
    assert watch.rate(T0) is None
    watch.restart(B0, T0)
    assert watch.rate(T0 + 26 * 3600) is None  # covered less than 27 h

    class Rpc:
        head = B0 + int(7 * 3600 * chainwatch.BPS)

        async def block_number(self):
            return self.head

        async def get_logs(self, *a, **k):
            return []
    import asyncio
    asyncio.run(watch.step(Rpc(), "0x" + "1" * 40, now=T0 + 7 * 3600))
    assert watch.covered_since == T0 + 7 * 3600  # a 7 h hole: the coverage starts again
