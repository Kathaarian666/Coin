"""Chain-wide rug rate for the second brake of karne candidate 5 (PROJE.md §4.16f; scripts/v4_chain.py + scorecard.py
--market-rug): of the Uniswap V4 pools that got their first liquidity in the last 24 h (and whose first 3 h are over, or
that were drained already), the share drained within 3 h of that first add. The brake stops new buys at >= 40 %.

The bot follows every V4 pool born while it watches (the PoolManager's Initialize and ModifyLiquidity logs, one query a
minute) and keeps per pool only what the rule needs, the same quantities as v4_chain.summarize: the net liquidity, its
peak within the first WINDOW_BLOCKS after the first add (the first block of the highest value, as numpy's argmax), and
the first moment after that peak where the net liquidity is at or under DRAIN of it. A drain seen before the window
ends counts at once (that is what is known then); a later, higher peak in the window takes it back, as in the exam.

An RPC gap is never read as "no rugs": the rate is None (unknown) until the watch has covered the last 27 h without a
hole, and a gap longer than MAX_CATCHUP starts the coverage again.
"""

import logging
import time

from .exam import MODIFY
from .hooks import TOPIC_V4_INITIALIZE

log = logging.getLogger(__name__)

DRAIN = 0.10  # v4_chain.DRAIN
WINDOW_BLOCKS = 3 * 3600 * 10  # v4_chain.WINDOW_BLOCKS (~3 h at ~10 blocks/s)
RUG_S = 3 * 3600  # scorecard.market_rug: drained within 3 h of the first add
WINDOW_S = 86400
MIN_POOLS = 20
MAX_RATE = 0.4  # the karne's --market-rug-max
STEP_BLOCKS = 2000  # blocks a log query (~350 logs today, the node allows 10k)
MAX_CATCHUP = 6 * 3600  # s: a longer hole is not filled in, the coverage starts again
BPS = 9.93


def _signed(h: str) -> int:
    v = int(h, 16)
    return v - (1 << 256) if v >= 1 << 255 else v


class ChainWatch:
    """State in the bot's database: chain_pools (one row per pool born while watching) and the covered block range."""

    def __init__(self, db):
        self.db = db
        db.executescript("""CREATE TABLE IF NOT EXISTS chain_pools (pool TEXT PRIMARY KEY, born_block INTEGER,
                                born_ts REAL, first_add_block INTEGER, first_add_ts REAL, net TEXT, peak TEXT,
                                drain_block INTEGER, drain_ts REAL);
                            CREATE TABLE IF NOT EXISTS chain_watch (k TEXT PRIMARY KEY, v REAL);""")
        db.commit()

    def _get(self, k):
        row = self.db.execute("SELECT v FROM chain_watch WHERE k = ?", (k,)).fetchone()
        return row[0] if row else None

    def _set(self, k, v):
        self.db.execute("INSERT OR REPLACE INTO chain_watch VALUES (?, ?)", (k, v))

    @property
    def covered_since(self) -> float | None:
        """Time from which the watch has no hole (None: not started)."""
        return self._get("since_ts")

    def restart(self, block: int, ts: float):
        self.db.execute("DELETE FROM chain_pools")
        self._set("since_block", block)
        self._set("since_ts", ts)
        self._set("last_block", block)
        self.db.commit()

    def apply(self, logs: list[dict], clock):
        """Initialize / ModifyLiquidity logs (any order) of a block range; clock(block) -> ts."""
        rows = sorted(logs, key=lambda e: (int(e["blockNumber"], 16), int(e["logIndex"], 16)))
        cache = {}

        def pool(pid):
            if pid not in cache:
                r = self.db.execute("SELECT born_block, born_ts, first_add_block, first_add_ts, net, peak, drain_block, "
                                    "drain_ts FROM chain_pools WHERE pool = ?", (pid,)).fetchone()
                cache[pid] = None if r is None else [r[0], r[1], r[2], r[3], int(r[4]), int(r[5]), r[6], r[7]]
            return cache[pid]
        for e in rows:
            pid, blk = e["topics"][1].lower(), int(e["blockNumber"], 16)
            if e["topics"][0] == TOPIC_V4_INITIALIZE:
                if pool(pid) is None:
                    cache[pid] = [blk, clock(blk), None, None, 0, 0, None, None]
                continue
            p = pool(pid)
            if p is None:  # born before the watch: not counted (the exam's pools are those born in its data)
                continue
            delta = _signed(e["data"][2 + 128: 2 + 192])
            if p[2] is None:
                if delta <= 0:
                    continue
                p[2], p[3] = blk, clock(blk)
            p[4] += delta
            if blk > p[2] + WINDOW_BLOCKS:
                continue  # after the first 3 h: the exam's rule no longer looks
            if p[4] > p[5]:  # a new (first) highest value: a drain before it no longer counts
                p[5], p[6], p[7] = p[4], None, None
            elif p[6] is None and p[5] > 0 and p[4] <= DRAIN * p[5]:
                p[6], p[7] = blk, clock(blk)
        self.db.executemany("INSERT OR REPLACE INTO chain_pools VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                            [(pid, p[0], p[1], p[2], p[3], str(p[4]), str(p[5]), p[6], p[7])
                             for pid, p in cache.items() if p is not None])

    def prune(self, now: float):
        self.db.execute("DELETE FROM chain_pools WHERE (first_add_ts IS NOT NULL AND first_add_ts < ?) "
                        "OR (first_add_ts IS NULL AND born_ts < ?)", (now - WINDOW_S - 2 * RUG_S, now - WINDOW_S - 2 * RUG_S))

    def rate(self, t: float) -> float | None:
        """scorecard.market_rug_rate at t: None while the watch has not covered the 27 h before t or < MIN_POOLS."""
        since = self.covered_since
        if since is None or since > t - WINDOW_S - RUG_S:
            return None
        rows = self.db.execute("SELECT first_add_ts, drain_ts FROM chain_pools WHERE first_add_ts > ? AND first_add_ts <= ?",
                               (t - WINDOW_S - RUG_S, t)).fetchall()
        known = []
        for add, drain in rows:
            rug = drain is not None and drain - add <= RUG_S
            if (drain if rug else add + RUG_S) <= t:
                known.append(rug)
        return sum(known) / len(known) if len(known) >= MIN_POOLS else None

    async def step(self, rpc, pm: str, now: float | None = None):
        """One round: the logs from the last covered block to the head (a hole over MAX_CATCHUP restarts)."""
        head = await rpc.block_number()
        now = now or time.time()
        last = self._get("last_block")
        if last is None or (head - last) / BPS > MAX_CATCHUP:
            if last is not None:
                log.warning("chain watch: %.0f min hole, coverage starts again", (head - last) / BPS / 60)
            self.restart(head, now)
            return
        clock = lambda b: now - (head - b) / BPS  # noqa: E731 (block -> time, as the Fomo watcher spreads a poll)
        lo = int(last) + 1
        while lo <= head:
            hi = min(head, lo + STEP_BLOCKS - 1)
            logs = await rpc.get_logs(lo, hi, [[TOPIC_V4_INITIALIZE, MODIFY]], address=pm)
            self.apply(logs, clock)
            self._set("last_block", hi)
            self.db.commit()
            lo = hi + 1
        self.prune(now)
        self.db.commit()
