"""Paper test of the alert rule (PROJE.md §2 step 4/5): live, nothing is bought or sent unless asked.

Every new coin (never traded on Fomo before) is followed from its first Fomo trade. At its 5th distinct Fomo buyer
the research features are computed (scripts/winner_study.py, same formulas), the 2x model scores them and a coin
in the top TOP (5 %) of the last 2 days' scores is an alert. Since 28 Dec /karne values the picks as the Thursday karne
does (picks.py, exam.py). The older valuation below runs on beside it ("/karne eski"): it has no sell check, so it is
inflated. There each alert opens a virtual trade with the user's rules (scripts/trade_sim.py): bought 30 s later at the last price then, half sold when the bot's "2x" comes (two buys in
a row at >= 2x the alert price), the rest sold once two trades in a row are at <= half of the highest price held
(two buys), everything sold at -50 % before a 2x; Fomo's fee and price impact included. /karne reads the record.

The first 3 buyers' track record (`buyers_hit_rate`) is the share of their earlier coins that made a 2x within an
hour of the 5th-buyer moment; the book starts from the research data (paper_book.json) and grows live.
"""

import bisect
import hashlib
import json
import math
import statistics
import time
from dataclasses import dataclass, field
from pathlib import Path

from .config import DEFAULT_V4_POOL_MANAGER
from .fomo import FOMO_CONTRACTS

CHECKPOINT_BUYERS = 5
DELAY = 30  # s: the user's reaction time
FEE, FEE_MIN = 0.005, 0.95
CAP = 100.0  # a coin's price multiple is capped (bad prints)
DEAD = 6 * 3600  # no trade for this long: the coin is valued at half its last price
MAX_HOLD = 3 * 86400  # a paper trade still open after this is closed at the last price
FOLLOW = 26 * 3600  # a coin short of 5 buyers after this is dropped
WARMUP_BLOCKS = 6000  # coins first seen this soon after the bot started may have an older history
BLOCKS_PER_S = 9.93
TOP = 0.05  # alert share (2 % until 9 Oct; 5 %: user, PROJE.md §0 B3 — fewer coins in a smaller market)
BANKROLL = 1000.0
TP5 = 5.0  # second rule beside the main one (PROJE.md §4.4c, A10): everything sold at 5x the alert price ...
HOLD5 = 3 * 3600  # ... or at this many seconds after the alert (worth 0 if the pool's liquidity was pulled by then)
# (the 15-minute limit for a "risky" pick, user 11 Oct, was dropped on 11 Nov: the exam found it harmful and its flag
# noisy, PROJE.md §4.16d)
# side rule beside the 5x rule (PROJE.md §4.10, §0 B6; user 12 Oct): half sold at the 5x, the rest this many seconds
# later (0 if the pool's liquidity was pulled by then); without a 5x it is the 5x rule's trade
LATER10 = 10 * 60


def hold5(risky=None) -> float:
    """The 5x rule's time limit of a pick: always HOLD5 since 11 Nov (the risky flag no longer shortens it, old rows
    still carry it)."""
    return HOLD5
MODEL_PATH = Path(__file__).with_name("paper_model.json")
MODEL_H_PATH = Path(__file__).with_name("paper_model_h.json")  # + holder criteria, run beside it (PROJE.md §4.6)
BOOK_PATH = Path(__file__).with_name("paper_book.json")


@dataclass
class Trade:
    ts: float
    block: int
    side: int  # 1 buy, 0 sell
    trader: str
    usd: float  # 0 when unknown
    amount: int

    @property
    def price(self) -> float | None:
        return self.usd / self.amount if self.usd > 0 and self.amount > 0 else None


# --- features at the alert moment (scripts/winner_study.py, security_extra.depth_at) ---
def depth_at(bpx: list[float], busd: list[float], bts: list[float], t: float) -> float:
    est = []
    p_prev = None
    for p, x, ts in zip(bpx, busd, bts):
        if t - 900 <= ts <= t:
            if p_prev is not None and p_prev > 0:
                r = p / p_prev
                if 1.001 < r < 3 and x > 0:
                    est.append(x / (math.sqrt(r) - 1))
            p_prev = p
    return statistics.median(est) if len(est) >= 2 else math.nan


def alert_features(trades: list[Trade], i: int, k: int, supply_raw: float | None, launch_ts: float | None,
                   buyers_hit_rate: float) -> dict | None:
    """Features at trade i, the k-th distinct buyer's (trades oldest first); None without 2 priced buys."""
    t = trades[i].ts
    past = trades[:i + 1]
    priced = [x for x in trades if x.side == 1 and x.price and x.ts <= t]  # winner_study: buys up to now
    if len(priced) < 2:
        return None
    bpx = [x.price for x in priced]
    p_now = bpx[-1]
    held = [min(a, b) for a, b in zip(bpx, bpx[1:])]
    buys = [x for x in past if x.side == 1]
    b_usd = [x.usd for x in buys]
    sellers = {x.trader for x in past if x.side == 0}
    first_buyers = list(dict.fromkeys(x.trader for x in buys))[:k]
    total = sum(x.usd for x in past)
    last_min = [x for x in buys if x.ts > t - 60]
    blocks = [x.block for x in buys]
    return {
        "mins_to_k": (t - past[0].ts) / 60,
        "trades_to_k": len(past),
        "usd_all": sum(b_usd),
        "usd_per_trade": sum(b_usd) / len(b_usd),
        "max_buy": max(b_usd),
        "sellers": len(sellers),
        "early_sold": sum(w in sellers for w in first_buyers) / len(first_buyers),
        "sell_usd_share": sum(x.usd for x in past if x.side == 0) / max(1.0, total),
        "buyers_5m": len({x.trader for x in buys if x.ts > t - 300}),
        "usd_10m": sum(x.usd for x in buys if x.ts > t - 600),
        "runup": p_now / bpx[0],
        "off_high": p_now / max(held[:max(1, len(bpx) - 1)]) if len(bpx) > 2 else 1.0,
        "fdv": p_now * supply_raw if supply_raw else math.nan,
        "launch_age_min": (t - launch_ts) / 60 if launch_ts else math.nan,
        "depth_usd": depth_at(bpx, [x.usd for x in priced], [x.ts for x in priced], t),
        "buyers_60s": len({x.trader for x in last_min}),
        "usd_60s_share": sum(x.usd for x in last_min) / max(1.0, sum(b_usd)),
        "same_block_buys": sum(1 for b in blocks if blocks.count(b) > 1),
        "small_buy_share": sum(1 for u in b_usd if u < 20) / len(b_usd),
        "buyers_hit_rate": buyers_hit_rate,
    }


# --- holder features at the moment (scripts/transfer_features.py, same formulas; PROJE.md §4.6) ---
HOLDER_WINDOW = 3600  # s after the coin's first Fomo trade: later moments get none (as in the research data)
HOLDER_LOOKBACK_BLOCKS = 36_000  # before the first Fomo trade where the coin's Transfer logs start (or its launch)
ZERO = "0x" + "0" * 40
HOLDER_SYSTEM = {ZERO, "0x000000000000000000000000000000000000dead", DEFAULT_V4_POOL_MANAGER.lower(),
                 *FOMO_CONTRACTS}
TRANSFER_TOPIC = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"  # ERC-20 Transfer
HOLDER_FEATURES = ["holders", "holder_growth_10m", "top10_pct", "top1_pct", "dev_pct", "dev_sent_pct",
                   "sniper_pct", "transfers_10m"]


def holder_window(first_block: int, launch_block: int | None) -> int:
    """First block of the coin's Transfer logs: its launch, if at most an hour before its first Fomo trade."""
    return max(launch_block or 0, first_block - HOLDER_LOOKBACK_BLOCKS)


def parse_transfers(logs: list[dict]) -> list[tuple]:
    """eth_getLogs Transfer entries -> (block, log index, from, to, value), oldest first (ERC-721 style skipped)."""
    out = []
    for e in logs:
        if len(e.get("topics", [])) != 3:
            continue
        try:
            value = float(int(e["data"], 16))
        except (ValueError, TypeError):
            continue
        out.append((int(e["blockNumber"], 16), int(e["logIndex"], 16), "0x" + e["topics"][1][-40:].lower(),
                    "0x" + e["topics"][2][-40:].lower(), value))
    return sorted(out)


def holder_features(transfers: list[tuple], token: str, moment_block: int, moment_ts: float, first_block: int,
                    first_ts: float, launch: tuple | None, supply_raw: float | None) -> dict:
    """transfers: (block, log index, from, to, value) from holder_window() on, oldest first; launch: (block, curve,
    launcher) of a Pons coin. All NaN for a moment later than HOLDER_WINDOW after the first Fomo trade."""
    if moment_ts > first_ts + HOLDER_WINDOW:
        return dict.fromkeys(HOLDER_FEATURES, math.nan)
    lb, curve, launcher = launch if launch else (None, None, None)
    system = HOLDER_SYSTEM | {token.lower()} | ({curve.lower()} if curve else set())
    launcher = launcher.lower() if launcher else None
    full = lb is not None and lb >= first_block - HOLDER_LOOKBACK_BLOCKS
    tr = [t for t in transfers if t[0] <= moment_block]
    total = supply_raw or max(1.0, sum(t[4] for t in tr if t[2] == ZERO))
    snipers = {t[3] for t in tr if lb is not None and t[0] <= lb + 5 and t[3] not in system}
    b_10 = moment_block - 600 * BLOCKS_PER_S
    bal: dict = {}
    holders_10 = None
    sent = 0.0
    for blk, _, src, dst, val in tr:
        if holders_10 is None and blk > b_10:
            holders_10 = sum(1 for a, v in bal.items() if v > 0 and a not in system)
        bal[src] = bal.get(src, 0.0) - val
        bal[dst] = bal.get(dst, 0.0) + val
        if launcher and src == launcher and dst != ZERO:
            sent += val
    held = {a: v for a, v in bal.items() if v > 0 and a not in system}
    if holders_10 is None:
        holders_10 = len(held)
    top = sorted(held.values(), reverse=True)
    return {
        "holders": len(held),
        "holder_growth_10m": len(held) - holders_10,
        "top10_pct": 100 * sum(top[:10]) / total,
        "top1_pct": 100 * (top[0] if top else 0) / total,
        "dev_pct": 100 * held.get(launcher, 0) / total if launcher else math.nan,
        "dev_sent_pct": 100 * sent / total if launcher else math.nan,
        "sniper_pct": 100 * sum(held.get(a, 0) for a in snipers) / total if full else math.nan,
        "transfers_10m": sum(1 for t in tr if t[0] > b_10),
    }


class Model:
    """sklearn HistGradientBoostingClassifier exported to JSON (scripts/paper_export.py): sum of trees, sigmoid. Since
    28 Dec the main model is the karne's: the mean probability of the same model trained with 10 seeds ("models")."""

    def __init__(self, data: dict):
        self.features = data["features"]
        # per seed (baseline, trees); a tree: list of nodes [feature, threshold, missing_left, left, right, leaf, value]
        self.parts = [(m["baseline"], m["trees"]) for m in data.get("models") or [data]]
        self.bar = data["bar"]  # starting top-TOP bar, until the bot has its own 2 days of scores
        self.trained_until = data.get("trained_until")
        self.medians = data.get("medians", {})  # typical values, for an alert's reasons (live.reasons)
        self.top_hit_rate = data.get("top_hit_rate")  # what the top TOP did in the walk-forward test

    @classmethod
    def load(cls, path: Path = MODEL_PATH) -> "Model | None":
        return cls(json.loads(Path(path).read_text())) if Path(path).exists() else None

    def score(self, features: dict) -> float:
        x = [features.get(f, math.nan) for f in self.features]
        total = 0.0
        for raw, trees in self.parts:
            for nodes in trees:
                node = nodes[0]
                while not node[5]:
                    v = x[node[0]]
                    go_left = node[2] if v is None or (isinstance(v, float) and math.isnan(v)) else v <= node[1]
                    node = nodes[node[3] if go_left else node[4]]
                raw += node[6]
            total += 1 / (1 + math.exp(-raw))
        return total / len(self.parts)


# --- the virtual trade (scripts/trade_sim.py path_events, rule "iz") ---
def _two_in_row(values, cond) -> int | None:
    prev = False
    for j, v in enumerate(values):
        ok = cond(v)
        if ok and prev:
            return j
        prev = ok
    return None


def _entry(trades: list[Trade], t_alert: float, now: float) -> tuple | None:
    """(alert price = the last buy then, entry time, entry price = the last buy DELAY s later); None before that."""
    p_alert = next((x.price for x in reversed(trades) if x.side == 1 and x.price and x.ts <= t_alert), None)
    t_in = t_alert + DELAY
    if p_alert is None or now < t_in:
        return None
    return p_alert, t_in, next((x.price for x in reversed(trades) if x.side == 1 and x.price and x.ts <= t_in), p_alert)


def paper_trade_5x(trades: list[Trade], t_alert: float, now: float, hold: float = HOLD5) -> dict | None:
    """The second rule (PROJE.md §4.4c): everything is sold once two buys in a row reach TP5 x the alert price
    (kind '5x'); otherwise at `hold` s after the alert (hold5()) at the last Fomo price then (kind 'süre'; the bot then
    checks on-chain whether the pool's liquidity was pulled, which makes it worth 0); before that kind 'yok', open."""
    entry = _entry(trades, t_alert, now)
    if entry is None:
        return None
    p_alert, t_in, p_in = entry
    t_end = t_alert + hold
    buys = [(x.ts, min(x.price, CAP * p_alert)) for x in trades
            if t_in < x.ts <= min(now, t_end) and x.side == 1 and x.price]
    out = {"p_alert": p_alert, "t_in": t_in, "p_in": p_in, "legs": [], "open": 1.0, "kind": "yok"}
    j = _two_in_row([p for _, p in buys], lambda p: p >= TP5 * p_alert)
    if j is not None:
        out.update(legs=[(buys[j][0], 1.0, TP5 * p_alert)], open=0.0, kind="5x")
    elif now >= t_end:
        out.update(legs=[(t_end, 1.0, last_value(trades, t_end, p_alert))], open=0.0, kind="süre")
    return out


def paper_trade_10(trades: list[Trade], t_alert: float, now: float, hold: float = HOLD5) -> dict | None:
    """The side rule (PROJE.md §4.10): as paper_trade_5x, but at the 5x only half is sold (kind '5x', half open) and
    the rest LATER10 s later at the last Fomo price then (kind '5x+10'; the bot then checks on-chain whether the pool's
    liquidity was pulled, which makes that half worth 0)."""
    out = paper_trade_5x(trades, t_alert, now, hold)
    if out is None or out["kind"] != "5x":
        return out
    t5, _, p5 = out["legs"][0]
    out.update(legs=[(t5, 0.5, p5)], open=0.5)
    if now >= t5 + LATER10:
        out["legs"].append((t5 + LATER10, 0.5, last_value(trades, t5 + LATER10, out["p_alert"])))
        out.update(open=0.0, kind="5x+10")
    return out


def paper_trade(trades: list[Trade], t_alert: float, now: float) -> dict | None:
    """The user's trade on an alert at t_alert, as far as it is known at `now`: entry, closed legs
    [(time, share, price)], 'open' share and kind ('2x' / 'stop' / 'yok'). None before the entry is known."""
    entry = _entry(trades, t_alert, now)
    if entry is None:
        return None
    p_alert, t_in, p_in = entry
    after = [x for x in trades if t_in < x.ts <= now and x.price]
    px = [min(x.price, CAP * p_alert) for x in after]
    buys = [(x.ts, p) for x, p in zip(after, px) if x.side == 1]
    j = _two_in_row([p for _, p in buys], lambda p: p >= 2 * p_alert)
    t2x = buys[j][0] if j is not None else math.inf
    k = _two_in_row(px, lambda p: p <= 0.5 * p_in)
    tstop = after[k].ts if k is not None else math.inf
    out = {"p_alert": p_alert, "t_in": t_in, "p_in": p_in, "legs": [], "open": 1.0, "kind": "yok"}
    if tstop < t2x:
        out.update(legs=[(tstop, 1.0, px[k])], open=0.0, kind="stop")
        return out
    if not math.isfinite(t2x):
        return out
    out.update(legs=[(t2x, 0.5, 2 * p_alert)], open=0.5, kind="2x")
    peak, prev_buy, below = 2 * p_alert, None, 0
    for x, p in zip(after, px):
        if x.ts <= t2x:
            continue
        if x.side == 1:
            if prev_buy is not None:
                peak = max(peak, min(prev_buy, p))
            prev_buy = p
        below = below + 1 if p <= 0.5 * peak else 0
        if below == 2:
            out["legs"].append((x.ts, 0.5, p))
            out["open"] = 0.0
            break
    return out


def last_value(trades: list[Trade], now: float, p_ref: float) -> float:
    """Median of the last 5 prices (broken sell prints), half for a dead coin."""
    priced = [x for x in trades if x.price and x.ts <= now]
    if not priced:
        return p_ref
    p = statistics.median(x.price for x in priced[-5:])
    return min(p, CAP * p_ref) / (2 if now - priced[-1].ts > DEAD else 1)


def net_return(trade: dict, depth: float, stake: float, value_open: float | None = None) -> float:
    """Return on `stake` after the fee both ways and price impact; open share valued at value_open."""
    fee = max(FEE_MIN, FEE * stake)
    coins = (stake - fee) / (trade["p_in"] * (1 + stake / depth))
    total = 0.0
    legs = list(trade["legs"])
    if trade["open"] and value_open is not None:
        legs.append((None, trade["open"], value_open))
    for _, share, price in legs:
        v = coins * share * price
        v *= max(0.0, 1 - v / depth)
        total += max(0.0, v - max(FEE_MIN, FEE * v))
    return total / stake - 1


# --- following new coins ---
@dataclass
class Coin:
    first_ts: float
    eligible: bool
    trades: list[Trade] = field(default_factory=list)
    buyers: list = field(default_factory=list)
    moment: float | None = None
    keep_until: float = 0.0  # trades are kept this long (book outcome, paper trade)


class Follower:
    """New coins from their first Fomo trade; reports the 5th distinct buyer's trade index (once per coin).

    New = never traded on Fomo before (research definition). Every coin seen goes into `known`, kept across
    restarts; a coin seen for the first time is followed only once `known` has been filling for a day and the
    warm-up replay is over."""

    def __init__(self, known: set | None = None, known_since: float | None = None, on_new=None, learn: float = 86400,
                 db=None):
        """db: followed coins and their trades are kept there too (tables follow_coins, follow_trades) and come back
        after a restart (PROJE.md §0 D5)."""
        self.coins: dict[str, Coin] = {}
        self.known = known if known is not None else set()
        self.known_since = known_since
        self.on_new = on_new
        self.start_block: int | None = None
        self.learn = learn
        self.warmup_blocks = WARMUP_BLOCKS  # 0 when the bot resumes right after its last block (nothing was missed)
        self.db = db
        if db is not None:
            db.executescript("""CREATE TABLE IF NOT EXISTS follow_coins (token TEXT PRIMARY KEY, first_ts REAL,
                                    moment REAL, keep_until REAL);
                                CREATE TABLE IF NOT EXISTS follow_trades (token TEXT, ts REAL, block INTEGER, side INTEGER,
                                    trader TEXT, usd REAL, amount TEXT,
                                    PRIMARY KEY (token, block, trader, side, amount));""")
            db.commit()
            self._restore()

    def _restore(self):
        for token, first_ts, moment, keep_until in self.db.execute("SELECT * FROM follow_coins").fetchall():
            coin = Coin(first_ts, True, moment=moment, keep_until=keep_until or 0.0)
            rows = self.db.execute("SELECT ts, block, side, trader, usd, amount FROM follow_trades WHERE token = ? "
                                   "ORDER BY block, ts", (token,)).fetchall()
            coin.trades = [Trade(ts, b, sd, tr, u, int(a)) for ts, b, sd, tr, u, a in rows]
            for x in coin.trades:
                if x.side == 1 and x.trader not in coin.buyers and len(coin.buyers) < CHECKPOINT_BUYERS:
                    coin.buyers.append(x.trader)
            self.coins[token] = coin

    def _save(self, key: str, coin: Coin, trade: Trade | None = None):
        if self.db is None:
            return
        self.db.execute("INSERT OR REPLACE INTO follow_coins VALUES (?, ?, ?, ?)",
                        (key, coin.first_ts, coin.moment, coin.keep_until))
        if trade is not None:
            self.db.execute("INSERT OR IGNORE INTO follow_trades VALUES (?, ?, ?, ?, ?, ?, ?)",
                            (key, trade.ts, trade.block, trade.side, trade.trader, trade.usd, str(trade.amount)))

    def keep(self, key: str, until: float):
        """Keep a coin (and its trades) at least until `until` (an alert's virtual trade)."""
        coin = self.coins.get(key)
        if coin is not None:
            coin.keep_until = max(coin.keep_until, until)
            self._save(key, coin)

    def commit(self):
        if self.db is not None:
            self.db.commit()

    def _eligible(self, key: str, trade: Trade) -> bool:
        if self.known_since is None:
            self.known_since = trade.ts
        new = key not in self.known
        if new:
            self.known.add(key)
            if self.on_new:
                self.on_new(key, trade.ts)
        return (new and trade.block >= self.start_block + self.warmup_blocks
                and trade.ts - self.known_since >= self.learn)

    def add(self, token: str, trade: Trade) -> int | None:
        if self.start_block is None:
            self.start_block = trade.block
        key = token.lower()
        coin = self.coins.get(key)
        if coin is None:
            coin = self.coins[key] = Coin(trade.ts, self._eligible(key, trade))
        if not coin.eligible:
            return None
        coin.trades.append(trade)
        moment = None
        if trade.side == 1 and coin.moment is None and trade.trader not in coin.buyers:
            coin.buyers.append(trade.trader)
            if len(coin.buyers) == CHECKPOINT_BUYERS:
                coin.moment = trade.ts
                coin.keep_until = trade.ts + 3600 + 60  # at least until the book outcome is known
                moment = len(coin.trades) - 1
        self._save(key, coin, trade)
        return moment

    def _drop(self, key: str):
        del self.coins[key]
        if self.db is not None:
            self.db.execute("DELETE FROM follow_coins WHERE token = ?", (key,))
            self.db.execute("DELETE FROM follow_trades WHERE token = ?", (key,))

    def prune(self, now: float):
        for key, c in list(self.coins.items()):
            if not c.eligible:
                if now - c.first_ts > 7 * 86400:
                    del self.coins[key]  # forget old coins' markers after a week (they stay in `known`)
            elif c.moment is None and now - c.first_ts > FOLLOW:
                self._drop(key)
            elif c.moment is not None and now > c.keep_until:
                self._drop(key)
        self.commit()


class Book:
    """First buyers' record: wallet -> [coins, coins with a 2x within an hour of the 5th-buyer moment]."""

    def __init__(self, db, seed: Path = BOOK_PATH):
        self.db = db
        db.execute("CREATE TABLE IF NOT EXISTS paper_book (wallet TEXT PRIMARY KEY, n INTEGER, hits INTEGER)")
        db.execute("CREATE TABLE IF NOT EXISTS paper_book_seed (sha TEXT)")
        # a new seed file replaces the bot's own record: it comes from the full data, the bot's lacks what it did not see
        # (it was blind 26 Oct - 10 Nov); only the few coins between that data's end and the update are lost
        text = Path(seed).read_text() if Path(seed).exists() else None
        sha = hashlib.sha1(text.encode()).hexdigest() if text else None
        if sha and db.execute("SELECT sha FROM paper_book_seed").fetchone() != (sha,):
            rows = json.loads(text)
            db.execute("DELETE FROM paper_book")
            db.execute("DELETE FROM paper_book_seed")
            db.execute("INSERT INTO paper_book_seed VALUES (?)", (sha,))
            db.executemany("INSERT OR REPLACE INTO paper_book VALUES (?, ?, ?)",
                           [(w.lower(), n, h) for w, (n, h) in rows.items()])
        db.execute("""CREATE TABLE IF NOT EXISTS paper_pending (token TEXT PRIMARY KEY, ts REAL, p REAL,
                      wallets TEXT)""")
        db.commit()

    def rate(self, wallets: list[str]) -> float:
        n = hits = 0
        for w in wallets:
            row = self.db.execute("SELECT n, hits FROM paper_book WHERE wallet = ?", (w.lower(),)).fetchone()
            if row:
                n, hits = n + row[0], hits + row[1]
        return hits / n if n >= 3 else math.nan

    def watch(self, token: str, ts: float, price: float, wallets: list[str]):
        self.db.execute("INSERT OR IGNORE INTO paper_pending VALUES (?, ?, ?, ?)",
                        (token.lower(), ts, price, ",".join(w.lower() for w in wallets)))
        self.db.commit()

    def settle(self, follower: Follower, now: float):
        """An hour after a 5th-buyer moment: did two buys in a row reach 2x? Then the first buyers' record grows."""
        for token, ts, p, wallets in self.db.execute("SELECT token, ts, p, wallets FROM paper_pending WHERE ts <= ?",
                                                     (now - 3600,)).fetchall():
            coin = follower.coins.get(token)
            if coin is not None:
                buys = [x.price for x in coin.trades if x.side == 1 and x.price and ts < x.ts <= ts + 3600]
                hit = _two_in_row(buys, lambda v: v >= 2 * p) is not None
                for w in wallets.split(","):
                    if w:
                        self.db.execute("""INSERT INTO paper_book VALUES (?, 1, ?) ON CONFLICT(wallet)
                                           DO UPDATE SET n = n + 1, hits = hits + excluded.hits""", (w, int(hit)))
            self.db.execute("DELETE FROM paper_pending WHERE token = ?", (token,))
        self.db.commit()


class PaperLog:
    """One row per scored coin; alerts carry a virtual trade that is updated until it closes."""

    SCHEMA = """CREATE TABLE IF NOT EXISTS {t} (token TEXT PRIMARY KEY, ts REAL NOT NULL, score REAL NOT NULL,
                bar REAL, alert INTEGER NOT NULL DEFAULT 0, size REAL, features TEXT, seen REAL, depth REAL,
                p_alert REAL, p_in REAL, kind TEXT, ret REAL, closed INTEGER NOT NULL DEFAULT 0, closed_ts REAL);
                CREATE TABLE IF NOT EXISTS scan_known (token TEXT PRIMARY KEY, ts REAL NOT NULL);"""

    def __init__(self, db, table: str = "paper_log"):
        """table: paper_log for the main model, paper_log_h for the one with holder criteria."""
        self.db = db
        self.t = table
        db.executescript(self.SCHEMA.format(t=table))
        cols = {r[1] for r in db.execute(f"PRAGMA table_info({table})")}
        # the 5x rule's trade beside the main one (PROJE.md §4.4c); chain5: the pool at its time exit
        # risky: the pick's risk flag (hold5; NULL = not known)
        # the side rule (PROJE.md §4.10): ret10_pulled = its return if the rest's pool turns out pulled
        # pons: a Pons launchpad coin (1/0, NULL = not known); the main method counts only the others (§4.16d)
        for c, kind in (("kind5", "TEXT"), ("ret5", "REAL"), ("closed5", "INTEGER NOT NULL DEFAULT 0"), ("chain5", "TEXT"),
                        ("risky", "INTEGER"), ("kind10", "TEXT"), ("ret10", "REAL"), ("ret10_pulled", "REAL"),
                        ("closed10", "INTEGER NOT NULL DEFAULT 0"), ("chain10", "TEXT"), ("t10", "REAL"),
                        ("pons", "INTEGER"), ("model", "REAL")):  # model: trained_until of the model that scored it
            if c not in cols:
                db.execute(f"ALTER TABLE {table} ADD COLUMN {c} {kind}")
        db.commit()
        self._pending = 0
        self._rescored: dict[tuple, float] = {}  # (coin, model) -> score of a coin an earlier model had scored

    def known(self) -> tuple[set, float | None]:
        since = self.db.execute("SELECT MIN(ts) FROM scan_known").fetchone()[0]
        return {t for (t,) in self.db.execute("SELECT token FROM scan_known")}, since

    def remember(self, token: str, ts: float):
        self.db.execute("INSERT OR IGNORE INTO scan_known VALUES (?, ?)", (token, ts))
        self._pending += 1
        if self._pending >= 50:
            self.db.commit()
            self._pending = 0

    def reference(self, model: Model, now: float) -> list[float]:
        """The scores a new coin is ranked against, sorted: every coin scored on the last 2 UTC days before today that
        have any, as the exam (profit_study.py). Until 28 Dec: the last 48 h, and with fewer than 300 coins there (always,
        since the market shrank) the model's fixed starting bar. A coin an earlier model scored is scored again."""
        stamp, today = getattr(model, "trained_until", None), int(now // 86400)
        days: dict[int, list] = {}
        for token, ts, score, features, by in self.db.execute(
                f"SELECT token, ts, score, features, model FROM {self.t} WHERE ts >= ? AND ts < ?",
                ((today - 14) * 86400, today * 86400)):
            days.setdefault(int(ts // 86400), []).append((token, score, features, by))
        out = []
        for d in sorted(days)[-2:]:
            for token, score, features, by in days[d]:
                if by != stamp and features:
                    key = (token, stamp)
                    if key not in self._rescored:
                        self._rescored[key] = model.score(json.loads(features))
                    score = self._rescored[key]
                out.append(score)
        return sorted(out)

    def rank(self, model: Model, score: float, now: float) -> tuple[float, float]:
        """(pct, bar): the share of the reference scores below this one — a pick at pct >= 1 - TOP, as the exam — and
        the score that takes. Without a reference (a new database) the model's starting bar decides."""
        ref = self.reference(model, now)
        if not ref:
            return (1.0 if score >= model.bar else 0.0), model.bar
        return bisect.bisect_left(ref, score) / len(ref), ref[min(len(ref) - 1, int((1 - TOP) * len(ref)))]

    def add(self, token: str, ts: float, score: float, bar: float, alert: bool, size: float | None, features: dict,
            seen: float, depth: float | None, pons: bool | None = None, model: float | None = None):
        clean = {k: (None if isinstance(v, float) and math.isnan(v) else v) for k, v in features.items()}
        self.db.execute(f"""INSERT OR IGNORE INTO {self.t} (token, ts, score, bar, alert, size, features, seen, depth,
                           pons, model) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                        (token.lower(), ts, score, bar, int(alert), size, json.dumps(clean), seen, depth,
                         None if pons is None else int(pons), model))
        self.db.commit()

    def open_alerts(self) -> list[tuple]:
        return self.db.execute(f"SELECT token, ts, depth FROM {self.t} WHERE alert = 1 AND closed = 0").fetchall()

    def update(self, token: str, trade: dict | None, ret: float | None, closed: bool, now: float):
        if trade is None:
            self.db.execute(f"UPDATE {self.t} SET closed = ?, closed_ts = ? WHERE token = ?",
                            (int(closed), now if closed else None, token))
        else:
            self.db.execute(f"""UPDATE {self.t} SET p_alert = ?, p_in = ?, kind = ?, ret = ?, closed = ?, closed_ts = ?
                               WHERE token = ?""", (trade["p_alert"], trade["p_in"], trade["kind"], ret, int(closed),
                                                    now if closed else None, token))
        self.db.commit()

    def open5(self) -> list[tuple]:
        return self.db.execute(f"SELECT token, ts, depth, kind5, risky FROM {self.t} WHERE alert = 1 AND closed5 = 0"
                               ).fetchall()

    def set_risky(self, token: str, risky: bool | None):
        self.db.execute(f"UPDATE {self.t} SET risky = ? WHERE token = ?", (None if risky is None else int(risky), token))
        self.db.commit()

    def update5(self, token: str, kind: str | None, ret: float | None, closed: bool, chain: str | None = None):
        self.db.execute(f"UPDATE {self.t} SET kind5 = ?, ret5 = ?, closed5 = ?, chain5 = ? WHERE token = ?",
                        (kind, ret, int(closed), chain, token))
        self.db.commit()

    def open10(self) -> list[tuple]:
        return self.db.execute(f"""SELECT token, ts, depth, kind10, risky, kind5, ret5, closed5, chain5, t10,
                                         ret10, ret10_pulled FROM {self.t} WHERE alert = 1 AND closed10 = 0""").fetchall()

    def update10(self, token: str, kind: str | None, ret: float | None, closed: bool, chain: str | None = None,
                 ret_pulled: float | None = None, t_exit: float | None = None):
        self.db.execute(f"""UPDATE {self.t} SET kind10 = ?, ret10 = ?, closed10 = ?, chain10 = ?, ret10_pulled = ?, t10 = ?
                           WHERE token = ?""", (kind, ret, int(closed), chain, ret_pulled, t_exit, token))
        self.db.commit()

    def alerts(self, since: float) -> list[dict]:
        cur = self.db.execute(f"""SELECT token, ts, score, size, seen, kind, ret, closed, kind5, ret5, closed5, chain5,
                                        risky, kind10, ret10, closed10, chain10, pons FROM {self.t}
                                 WHERE alert = 1 AND ts >= ? ORDER BY ts""", (since,))
        cols = [c[0] for c in cur.description]
        return [dict(zip(cols, r)) for r in cur.fetchall()]

    def is_pons(self, token: str) -> bool:
        row = self.db.execute(f"SELECT pons FROM {self.t} WHERE token = ?", (token,)).fetchone()
        return bool(row and row[0])

    def fill_pons(self, launches) -> int:
        """Older picks without the Pons mark get it from the launch index (rows before 11 Nov). Returns how many."""
        rows = self.db.execute(f"SELECT token FROM {self.t} WHERE alert = 1 AND pons IS NULL").fetchall()
        for (token,) in rows:
            hit = launches.db.execute("SELECT 1 FROM pons_launches WHERE token = ?", (token,)).fetchone()
            self.db.execute(f"UPDATE {self.t} SET pons = ? WHERE token = ?", (int(hit is not None), token))
        self.db.commit()
        return len(rows)

    def scored(self, since: float) -> int:
        return self.db.execute(f"SELECT COUNT(*) FROM {self.t} WHERE ts >= ?", (since,)).fetchone()[0]


def size_for(pct: float) -> float:
    """Bankroll share by rank inside the top TOP, in thirds (PROJE.md §1: 4 / 2 / 1 %)."""
    return 0.04 if pct >= 1 - TOP / 3 else 0.02 if pct >= 1 - 2 * TOP / 3 else 0.01


def bankroll(rows: list[dict], key: str = "ret") -> float:
    """$1000 run through the alerts in time order with their sizes and net returns (closed or marked); key "ret5":
    the 5x rule."""
    bank = BANKROLL
    for r in rows:
        if r.get(key) is not None:
            bank += bank * (r["size"] or 0.01) * r[key]
    return bank


def summary(rows: list[dict], scored: int) -> dict:
    done = [r for r in rows if r["ret"] is not None]
    rets = [r["ret"] for r in done]
    lat = [r["seen"] - r["ts"] for r in rows if r["seen"]]
    return {
        "scored": scored, "alerts": len(rows), "closed": sum(1 for r in rows if r["closed"]),
        "x2": sum(1 for r in rows if r["kind"] == "2x"), "stop": sum(1 for r in rows if r["kind"] == "stop"),
        "mean": sum(rets) / len(rets) if rets else None, "median": statistics.median(rets) if rets else None,
        "win": sum(x > 0 for x in rets) / len(rets) if rets else None,
        "bank": bankroll(rows), "latency": statistics.median(lat) if lat else None,
        "x5": sum(1 for r in rows if r.get("kind5") == "5x"),
        "time5": sum(1 for r in rows if r.get("kind5") == "süre" and r.get("closed5")),
        "pulled5": sum(1 for r in rows if r.get("chain5") == "çekildi"),
        "bank5": bankroll(rows, "ret5"), "risky": sum(1 for r in rows if r.get("risky")),
        "bank10": bankroll(rows, "ret10"), "pulled10": sum(1 for r in rows if r.get("chain10") == "çekildi"),
    }


def now_ts() -> float:
    return time.time()
