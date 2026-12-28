"""The Thursday exam's measure inside the bot (user 28 Dec: "her şeyi düzeltelim, hazır olsun").

Until 28 Dec the paper test valued its picks its own way (30 s delay, $20 stake, the last Fomo prices, no sell check),
so its /karne was inflated (PROJE.md §4.16f, DENETIM.md). Now every pick is valued exactly as scripts/scorecard.py
values it in the weekly karne: bought DELAY s after the alert, STAKE $ a trade, a weekly bankroll of BANK $; the sell
simulation at the buy (unsellable = not traded) and at each sale (unsellable then = that part is 0); the 3 h exit and
the side rule's rest valued from the venue's own price (0 once its liquidity was pulled); the venue's fee (a V4 pool at
least V4_FEE_FLOOR a side) and its depth read on chain.

The server has no numpy, so these are pure-Python ports of the exam's own functions:
- scorecard.path_of / net / fee_factors / time_exit / braked / market_rug_rate and the weekly bankroll loop
- after5x.main_venue / Venue
- pool_depth.fetch / depths (venue at a block, depth, venue fee) and exit_truth.venue_prices (trade / pull events)
- sell_check.check (the bot's V4 sell simulation; the transfer test for V2 / V3 / unknown venues)
- lp_control.read / classify (who controls the pick's V4 liquidity at the alert)
tests/test_exam.py checks every port against the script on the same data.
"""

import json
import logging
import math
import statistics

from eth_abi import decode, encode
from eth_utils import function_signature_to_4byte_selector, keccak, to_checksum_address

from .hooks import TOPIC_V4_INITIALIZE
from .rpc import RpcError

log = logging.getLogger(__name__)

HOLD = 3 * 3600  # s: without a 5x everything is sold this long after the alert
LATER = 10 * 60  # s: the side rule's rest is sold this long after the 5x
DELAY = 10  # s: the exam's buy delay (PROJE.md "Test ölçütü"; automatic buying is assumed)
STAKE = 100.0  # $ a trade
BANK = 1000.0  # $ a week
TARGET = 500.0  # $ net a week to pass
BPS = 9.93  # blocks a second (Robinhood Chain)
FEE, FEE_MIN = 0.005, 0.95  # Fomo's fee each way
FEE_GUESS = 0.02  # venue fee + tax a side when unmeasured
V4_FEE_FLOOR = 0.0148  # a non-curve venue's fee a side is at least this (hooks take it, PROJE.md §4.16b)
PULL_SHARE = 0.2
DYNAMIC_FEE = 0x800000
BAD_FIT = 0.005
FEE_N = 20
Q96 = 2 ** 96
CHUNK = 100_000  # blocks a log query (exit_truth.CHUNK)
POOL_BACK = 2_000_000  # blocks before the first Fomo trade where the coin's V4 pools are looked for
V23_BACK = 500_000
NEED = int((HOLD + LATER + 300) * BPS)  # blocks after the alert the exam downloads (scorecard --fetch)
PESSIMISTIC = (30, 0.5)  # the karne's pessimistic case: bought 30 s late, depth x 0.5

CURVE_BUY = "0xec36bf571f136799e8dc0b0b8bea4b04d8bd3d43de838aab0d5fc21d4cbfc455"
CURVE_SELL = "0x8113d738abdcb6b38357e9d53a54a7157861a09031b453651f0fe7fe151f59df"
SWAP = "0x" + keccak(text="Swap(bytes32,address,int128,int128,uint160,uint128,int24,uint24)").hex()
MODIFY = "0x" + keccak(text="ModifyLiquidity(bytes32,address,int24,int24,int256,bytes32)").hex()
V2_FACTORY = "0x8bceaa40b9acdfaedf85adf4ff01f5ad6517937f"
V3_FACTORIES = ("0x1f7d7550b1b028f7571e69a784071f0205fd2efa",)
V3_FEES = (100, 500, 3000, 10000)
QUOTES = ("0x0bd7d308f8e1639fab988df18a8011f41eacad73", "0x5fc5360d0400a0fd4f2af552add042d716f1d168")  # WETH, USDG
V2_SYNC = "0x" + keccak(text="Sync(uint112,uint112)").hex()
V2_SWAP = "0x" + keccak(text="Swap(address,uint256,uint256,uint256,uint256,address)").hex()
V3_SWAP = "0x" + keccak(text="Swap(address,address,int256,int256,uint160,uint128,int24)").hex()
V3_INIT = "0x" + keccak(text="Initialize(uint160,int24)").hex()
V3_MINT = "0x" + keccak(text="Mint(address,address,int24,int24,uint128,uint256,uint256)").hex()
V3_BURN = "0x" + keccak(text="Burn(address,int24,int24,uint128,uint256,uint256)").hex()
POSITION_MANAGER = "0x58daec3116aae6d93017baaea7749052e8a04fa7"  # Uniswap V4 PositionManager
TRANSFER = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
BURN_ADDRS = {"0x" + "0" * 40, "0x" + "0" * 36 + "dead"}
EXECUTORS = ("0xb92fe925dc43a0ecde6c8b1a2709c170ec4fff4f", "0x0729e2a4716d9f7dd17858d5d504426d228697f7")  # Fomo
NAN = float("nan")


def finite(x) -> bool:
    return x is not None and isinstance(x, (int, float)) and math.isfinite(x)


def median(xs):
    return statistics.median(xs)


# --- scorecard.py ---

def path_of(tr, t_alert, delay=DELAY, hold=HOLD, bps=BPS):
    """tr: [(ts, block, side, usd, amount, ...)] oldest first (the coin's Fomo trades). scorecard.path_of."""
    px = [u / a if a > 0 else NAN for _, _, _, u, a, *_ in tr]
    ok = [finite(p) and p > 0 for p in px]
    buy = [s == 1 and o for (_, _, s, *_), o in zip(tr, ok)]
    pa = [p for (t, *_), p, b in zip(tr, px, buy) if b and t <= t_alert][-1]
    p_in = [p for (t, *_), p, b in zip(tr, px, buy) if b and t <= t_alert + delay][-1]
    win = [(t, blk, p) for (t, blk, *_), p, b in zip(tr, px, buy) if b and t_alert + delay < t <= t_alert + hold]
    ab = int([blk for t, blk, *_ in tr if t <= t_alert][-1])
    for j in range(1, len(win)):
        if win[j][2] >= 5 * pa and win[j - 1][2] >= 5 * pa:
            return dict(pa=pa, p_in=p_in, ab=ab, t5=float(win[j][0]), hb=int(win[j][1]))
    eb = ab + int(hold * bps)
    before = [(blk, p, s) for (_, blk, s, *_), p, o in zip(tr, px, ok) if o and blk <= eb]
    last = before[-5:]
    return dict(pa=pa, p_in=p_in, ab=ab, t5=None, last_fomo=int(before[-1][0]),
                p_fomo=float(median([p for _, p, _ in last])), eb=eb,
                last_px=[p for _, p, _ in last], last_buy=[s == 1 for _, _, s in last])


def net(stake, depth, legs, p_in, p_ref, depth_in=None):
    """scorecard.net: $ back from `stake` (Fomo's fee both ways, constant-product price impact)."""
    def at(d, price):
        return d if d is not None and finite(d) and d > 0 else depth * (price / p_ref) ** 0.5
    coins = (stake - max(FEE_MIN, FEE * stake)) / (p_in * (1 + stake / at(depth_in, p_in)))
    total = 0.0
    for leg in legs:
        share, price = leg[0], leg[1]
        if price <= 0:
            continue
        v = coins * share * price
        v /= 1 + v / at(leg[2] if len(leg) > 2 else None, price)
        total += max(0.0, v - max(FEE_MIN, FEE * v))
    return total


def fee_factors(p, f):
    """scorecard.fee_factors: exit price multipliers for the venue's own fee + tax. f {moment: (b, s)}."""
    guessed = False

    def bs(m):
        nonlocal guessed
        b, s = f.get(m, (NAN, NAN))
        if not (finite(b) and finite(s)):
            guessed = True
            return FEE_GUESS, FEE_GUESS
        return b, s
    if p["t5"] is not None:
        b5, s5 = bs("5x")
        _, sl = bs("later")
        return {"5x": (1 - s5) / (1 + b5), "later": (1 - sl) / (1 + b5)}, guessed
    b, s = bs("exit")
    mid = median([x / (1 + b) if buy else x / (1 - s) for x, buy in zip(p["last_px"], p["last_buy"])])
    return {"exit": mid / p["p_fomo"] * (1 - s), "exit_pool": (1 - s) / (1 + b)}, guessed


def main_venue(trades):
    """after5x.main_venue."""
    if trades[-1][2] == "curve":
        return "curve"
    count = {}
    for x in trades:
        if x[2] != "curve":
            count[x[2]] = count.get(x[2], 0) + 1
    last = {x[2]: i for i, x in enumerate(trades)}
    return max(count, key=lambda v: (count[v], last[v]))


class Venue:
    """after5x.Venue: the on-chain price after the 5x, relative to the price at the 5x block."""

    def __init__(self, ev, hb):
        trades = [x for x in ev if x[4] == "trade"]
        at = [x for x in trades if x[0] <= hb]
        self.ok = bool(at) and at[-1][3] > 0
        if not self.ok:
            return
        self.v, self.hb = main_venue(at), hb
        self.p0 = [x for x in at if x[2] == self.v][-1][3]
        later = [x for x in ev if x[0] > hb or (x[0] == hb and x[4] == "pull")]
        self.path = [(x[0], x[3] / self.p0) for x in later if x[4] == "trade" and x[2] == self.v]
        pulls = [x[0] for x in later if x[4] == "pull" and x[2] == self.v]
        self.pull = pulls[0] if pulls else math.inf
        last_v = self.path[-1][0] if self.path else hb
        moved = [x[0] for x in later if x[4] == "trade" and x[2] != self.v and x[0] > last_v]
        self.moved = moved[0] if moved and self.v == "curve" else math.inf

    def value(self, b):
        if b >= self.pull:
            return 0.0, 0.0
        last = 1.0
        for blk, r in self.path:
            if blk > b:
                break
            last = r
        return (0.0, last) if b >= self.moved else (last, last)


def time_exit(p, ev):
    """scorecard.time_exit: (price at the 3 h exit, read from the pool?), None = no on-chain data."""
    if ev is None:
        return None
    upto = [x for x in ev if x[0] <= p["eb"]]
    trades = [x for x in upto if x[4] == "trade"]
    if not trades:
        return p["p_fomo"], False
    at = [x for x in trades if x[0] <= p["last_fomo"]]
    venue = main_venue(trades)
    if (not at or at[-1][2] == "curve") and venue != "curve" and any(x[2] == "curve" for x in trades):
        return 0.0, False
    mine = [x for x in trades if x[2] == venue]
    last, ref = mine[-1], ([x for x in mine if x[0] <= p["last_fomo"]] or mine[:1])[-1]
    pulled = any(x[4] == "pull" and x[2] == venue and x[:2] > last[:2] for x in upto)
    if pulled:
        return 0.0, False
    ra = [x for x in mine if x[0] <= p.get("ab", -1) and x[3] > 0]
    if ra:
        return p["pa"] * last[3] / ra[-1][3], True
    return p["p_fomo"] * last[3] / ref[3], False


def braked(closed, t, n=20, share=0.4):
    """scorecard.braked: True if at least `share` of the last `n` sold before t lost >= 80 %."""
    last = [r for when, r in closed if when <= t][-n:]
    return len(last) == n and sum(r <= -0.8 for r in last) / n >= share


# --- pool_depth.py ---

def words(data):
    return [data[2 + 64 * i: 2 + 64 * (i + 1)] for i in range((len(data) - 2) // 64)]


def signed(word_hex, bits=256):
    v = int(word_hex, 16)
    return v - (1 << bits) if v >= 1 << (bits - 1) else v


def v4_token_reserve(liquidity, sqrt_p, token_is_0):
    if not sqrt_p or not liquidity:
        return 0.0
    return liquidity * Q96 / sqrt_p if token_is_0 else liquidity * sqrt_p / Q96


def curve_ks(trades, y0):
    y, ks = float(y0), []
    for buy, de, dt in trades:
        if de <= 0 or dt <= 0 or y <= 0:
            ks.append(NAN)
        elif buy:
            ks.append(dt * y * (y + de) / de)
        else:
            ks.append(dt * y * y / de - dt * y)
        y += de if buy else -de
    return ks


def geomspace(start, stop, num):
    """numpy.geomspace for positive start < stop (same float steps: 10 ** linspace of the logs, exact ends)."""
    a, b = math.log10(start), math.log10(stop)
    step = (b - a) / (num - 1)
    out = [10 ** (i * step + a) for i in range(num)]
    out[0], out[-1] = start, stop
    return out


def _log(k):
    return math.log(k) if finite(k) and k > 0 else NAN


def fit_curve(trades):
    """pool_depth.fit_curve: (y0, k, spread) of the constant-product curve that fits the trades best."""
    if len(trades) < 3:
        return None

    def spread(y0):
        lk = [x for x in map(_log, curve_ks(trades, y0)) if finite(x)]
        if len(lk) < 3:
            return math.inf
        m = median(lk)
        return median([abs(x - m) for x in lk])
    out_max, run = 1.0, 0.0
    for b, de, _ in trades:
        run += de if b else -de
        out_max = max(out_max, -run)
    grid = geomspace(out_max * 1.01, out_max * 1e9 + 1e24, 400)
    best = min(grid, key=spread)
    best = min(geomspace(best / 1.05, best * 1.05, 200), key=spread)
    ks = [k for k in curve_ks(trades, best) if finite(k)]
    return float(best), float(median(ks)) if ks else NAN, float(spread(best))


def curve_token_reserve(trades, y0, k, upto):
    y = y0 + sum(de if b else -de for b, de, _ in trades[:upto])
    return k / y if y > 0 else 0.0


class Pool:
    """pool_depth.Pool: a V4 / V3 pool's state (or a V2 pair's reserve) through its events."""

    def __init__(self, token_is_0, sqrt_p, tick):
        self.token_is_0, self.sqrt_p, self.tick, self.liq = token_is_0, sqrt_p, tick, 0
        self.reserve = None

    def apply(self, kind, w):
        if kind == "swap":
            self.sqrt_p, self.liq, self.tick = int(w[2], 16), int(w[3], 16), signed(w[4])
        elif kind == "sync":
            self.reserve = float(int(w[0 if self.token_is_0 else 1], 16))
        elif kind == "modify":
            lo, hi, delta = signed(w[0]), signed(w[1]), signed(w[2])
            if lo <= self.tick < hi:
                self.liq = max(0, self.liq + delta)

    def token_reserve(self):
        if self.reserve is not None:
            return self.reserve
        return v4_token_reserve(self.liq, self.sqrt_p, self.token_is_0)


def v23_event(e):
    """pool_depth.v23_event: a V2 / V3 log as [block, log, kind, data]."""
    kind, data = e["topics"][0], e["data"]
    at = [int(e["blockNumber"], 16), int(e["logIndex"], 16)]
    if kind in (V2_SWAP, V2_SYNC):
        return at + (["swap2", "0x"] if kind == V2_SWAP else ["sync", data])
    if kind == V3_SWAP:
        return at + ["swap", data]
    if kind in (V3_MINT, V3_BURN):
        delta = int(words(data)[1], 16) if kind == V3_MINT else -int(words(data)[0], 16)
        lo, hi = (e["topics"][2], e["topics"][3])
        return at + ["modify", "0x" + lo[2:] + hi[2:] + f"{delta % (1 << 256):064x}"]
    return None


def fee_rates(raw, blk, n=FEE_N):
    """pool_depth.fee_rates: the curve's fee + tax a side from its last n buys / sells at or before blk."""
    got = {True: [], False: []}
    for b, li, buy, data in sorted(raw, reverse=True):
        if b > blk:
            continue
        if len(got[buy]) < n:
            w = [int(x, 16) for x in words(data)]
            eth = w[0] if buy else w[1]
            if eth > 0:
                got[buy].append(sum(w[2:4]) / eth)
        if len(got[True]) >= n and len(got[False]) >= n:
            break
    b = float(median(got[True])) if got[True] else NAN
    s = float(median(got[False])) if got[False] else NAN
    return (b if b == b else s), (s if s == s else b)


def curve_trades(raw):
    rows = []
    for b, li, buy, data in raw:
        w = [int(x, 16) for x in words(data)]
        cut = sum(w[2:4])
        eth, tok = (w[0] - cut, w[1]) if buy else (w[1] + cut, w[0])
        rows.append((b, li, buy, float(eth), float(tok)))
    return sorted(rows)


def depths(ev, blocks, usd_per_raw, fit=None):
    """pool_depth.depths: {moment: (venue, depth $, fee buy, fee sell)} at each block of `blocks`. fit: the curve fit
    (fit_curve) when already known."""
    ct = curve_trades(ev["curve"])
    if fit is None and ct:
        fit = fit_curve([r[2:] for r in ct])
    last_trade = [(r[0], r[1], "curve") for r in ct]
    pools = ev["pools"]
    for pid, p in pools.items():
        last_trade += [(b, li, pid) for b, li, kind, _ in p["events"] if kind in ("swap", "swap2")]
    last_trade.sort()
    res = {}
    for m, blk in blocks.items():
        if blk is None:
            continue
        upto = [x for x in last_trade if x[0] <= blk]
        venue = main_venue(upto) if upto else None
        x = None
        if venue == "curve" and fit:
            y0, k, _ = fit
            x = curve_token_reserve([r[2:] for r in ct], y0, k, sum(1 for r in ct if r[0] <= blk))
        elif venue in pools:
            p = pools[venue]
            st = Pool(p["token_is_0"], p["sqrt_p"], p["tick"])
            for b, li, kind, data in p["events"]:
                if b > blk:
                    break
                st.apply(kind, words(data))
            x = st.token_reserve()
        d = x * usd_per_raw[m] if x is not None and usd_per_raw.get(m) else NAN
        if venue == "curve" and fit and fit[2] > BAD_FIT:
            d = NAN
        if venue == "curve":
            rates = fee_rates(ev["curve"], blk)
        elif venue in pools and pools[venue].get("fee") is not None and not pools[venue]["fee"] & DYNAMIC_FEE:
            rates = (pools[venue]["fee"] / 1e6,) * 2
        else:
            rates = (NAN, NAN)
        res[m] = (venue, d) + rates
    return res, fit


def is_v4(venue):
    return isinstance(venue, str) and venue.startswith("0x") and len(venue) == 66


# --- exit_truth.py: the venues' trade / pull events from the same download ---

def v2_events(rows, token_is_0, lo):
    """exit_truth.v2_events on [block, log, kind, data] rows ('sync' / 'swap2')."""
    rows = sorted((b, li, kind == "sync", data) for b, li, kind, data in rows)
    out, price, size, peak, pulled = [], 0.0, 0.0, 0.0, False
    for i, (b, li, sync, data) in enumerate(rows):
        if sync:
            w = words(data)
            r0, r1 = int(w[0], 16), int(w[1], 16)
            t, q = (r0, r1) if token_is_0 else (r1, r0)
            price, size = (q / t if t else 0.0), (r0 * r1) ** 0.5
        elif price and b >= lo:
            out.append((b, li, price, "trade"))
        if i + 1 == len(rows) or rows[i + 1][0] != b:
            peak = max(peak, size)
            now = peak > 0 and size <= PULL_SHARE * peak
            if now and not pulled and b >= lo:
                out.append((b, 10**9, 0.0, "pull"))
            pulled = now
    return out


def v3_events(rows, token_is_0, lo, born):
    """exit_truth.v3_events on [block, log, kind, data] rows ('swap' / 'modify'); born = its Initialize was among the
    logs."""
    out, net_l, peak, pulled = [], 0, 0, False
    rows = sorted(rows, key=lambda r: (r[0], r[1]))
    for i, (b, li, kind, data) in enumerate(rows):
        if kind == "swap":
            p10 = (int(words(data)[2], 16) / 2**96) ** 2
            price = p10 if token_is_0 else (1 / p10 if p10 else 0)
            if price and b >= lo:
                out.append((b, li, price, "trade"))
        elif kind == "modify":
            net_l += signed(words(data)[2])
        if born and (i + 1 == len(rows) or rows[i + 1][0] != b):
            peak = max(peak, net_l)
            now = peak > 0 and net_l <= PULL_SHARE * peak
            if now and not pulled and b >= lo:
                out.append((b, 10**9, 0.0, "pull"))
            pulled = now
    return out


def exit_truth_pools(pools, first):
    """The V4 pools exit_truth.find_pools sees: those born from the coin's first Fomo trade on, plus the ones of the
    newest 100k-block part before it that has any (back to POOL_BACK)."""
    v4 = {pid: p for pid, p in pools.items() if is_v4(pid)}
    out = {pid: p for pid, p in v4.items() if p["born"] >= first}
    for a in range(first - CHUNK, max(0, first - POOL_BACK) - 1, -CHUNK):
        older = {pid: p for pid, p in v4.items() if max(0, a) <= p["born"] <= a + CHUNK - 1}
        if older:
            return {**older, **out}
    return out


def venue_events(raw, first, lo):
    """exit_truth.venue_prices from the download: [(block, log, venue, price, kind)], kind 'trade' / 'pull'."""
    out = []
    for b, li, buy, data in raw["curve"]:
        if b < lo:
            continue
        w = words(data)
        eth, tok = (int(w[0], 16), int(w[1], 16)) if buy else (int(w[1], 16), int(w[0], 16))
        if tok:
            out.append((b, li, "curve", eth / tok, "trade"))
    for vid, p in raw["pools"].items():
        if vid.startswith("v2:"):
            out += [(b, li, vid, price, kind) for b, li, price, kind in v2_events(p["events"], p["token_is_0"], lo)]
        elif vid.startswith("v3:"):
            out += [(b, li, vid, price, kind)
                    for b, li, price, kind in v3_events(p["events"], p["token_is_0"], lo, p.get("v3_born", False))]
    for pid, p in exit_truth_pools(raw["pools"], first).items():
        net_l, peak, pulled, block = 0, 0, False, None
        for e in [*p["events"], None]:
            b = e[0] if e else None
            if block is not None and b != block:
                peak = max(peak, net_l)
                now_pulled = peak > 0 and net_l <= PULL_SHARE * peak
                if now_pulled and not pulled and block >= lo:
                    out.append((block, 10**9, pid, 0.0, "pull"))
                pulled = now_pulled
            if e is None:
                break
            block = b
            if e[2] == "swap":
                if b >= lo:
                    p10 = (int(words(e[3])[2], 16) / 2**96) ** 2
                    price = p10 if p["token_is_0"] else (1 / p10 if p10 else 0)
                    if price:
                        out.append((b, e[1], pid, price, "trade"))
            else:
                net_l += signed(words(e[3])[2])
    return sorted(out)


# --- chain download (the bot's RPC client) ---

async def logs(rpc, lo, hi, topics, address):
    """exit_truth.logs: parts of CHUNK blocks, a refused part split in two."""
    if hi < lo:
        return []
    if hi - lo >= CHUNK:
        out = []
        for a in range(lo, hi + 1, CHUNK):
            out += await logs(rpc, a, min(hi, a + CHUNK - 1), topics, address)
        return out
    try:
        return await rpc.get_logs(lo, hi, topics, address=address)
    except RpcError:
        if hi - lo < 50:
            raise
        mid = (lo + hi) // 2
        return await logs(rpc, lo, mid, topics, address) + await logs(rpc, mid + 1, hi, topics, address)


async def wide_logs(rpc, lo, hi, topics, address):
    """A query that matches few logs (a coin's pool births): one call over the whole range, parts only if refused."""
    try:
        return await rpc.get_logs(lo, hi, topics, address=address)
    except RpcError:
        return await logs(rpc, lo, hi, topics, address)


def _pad(a):
    return "0" * 24 + a[2:].lower()


async def find_v23(rpc, token):
    """exit_truth.find_v23: the coin's Uniswap V2 / V3 pools against WETH and USDG, asked from the factories."""
    out = {}
    for q in QUOTES:
        is0 = int(token, 16) < int(q, 16)
        asks = [("v2", V2_FACTORY, "0xe6a43905" + _pad(token) + _pad(q), 0.003)]
        asks += [("v3", f, "0x1698ee82" + _pad(token) + _pad(q) + f"{fee:064x}", fee / 1e6)
                 for f in V3_FACTORIES for fee in V3_FEES]
        for kind, factory, data, fee in asks:
            try:
                got = await rpc.eth_call(factory, data)
            except RpcError as exc:
                if "revert" in str(exc).lower():
                    continue
                raise
            pool = "0x" + got[-40:]
            if len(got) > 2 and int(got, 16):
                out[f"{kind}:{pool}"] = (pool, is0, fee)
    return out


async def fetch(rpc, pm, token, curve, launch_block, first_block, hi):
    """pool_depth.fetch: the coin's curve trades since its launch, its V2 / V3 pools' logs and its V4 pools'
    Initialize / Swap / ModifyLiquidity, up to block hi. V2 / V3 pools also keep what exit_truth needs."""
    token, pm = token.lower(), pm.lower()
    out = {"curve": [], "pools": {}}
    if curve:
        lo = launch_block or first_block - POOL_BACK
        for e in await logs(rpc, lo, hi, [[CURVE_BUY, CURVE_SELL]], curve):
            out["curve"].append([int(e["blockNumber"], 16), int(e["logIndex"], 16), e["topics"][0] == CURVE_BUY,
                                 e["data"]])
    for vid, (pool, is0, fee) in ({} if curve else await find_v23(rpc, token)).items():
        topics = [[V2_SYNC, V2_SWAP]] if vid.startswith("v2:") else [[V3_SWAP, V3_INIT, V3_MINT, V3_BURN]]
        raw = await logs(rpc, max(0, first_block - V23_BACK), hi, topics, pool)
        evs = sorted(x for x in map(v23_event, raw) if x)
        if evs:
            out["pools"][vid] = {"token_is_0": is0, "born": evs[0][0], "sqrt_p": 0, "tick": 0, "fee": int(fee * 1e6),
                                 "hooks": None, "events": evs, "addr": pool,
                                 "v3_born": any(e["topics"][0] == V3_INIT for e in raw)}
    t = "0x" + "0" * 24 + token[2:]
    inits = {}
    for topics in ([TOPIC_V4_INITIALIZE, None, t], [TOPIC_V4_INITIALIZE, None, None, t]):
        for e in await wide_logs(rpc, max(0, first_block - POOL_BACK), hi, topics, pm):
            inits[e["topics"][1]] = e
    for pid, e in inits.items():
        w = words(e["data"])
        born = int(e["blockNumber"], 16)
        evs = [[int(x["blockNumber"], 16), int(x["logIndex"], 16), "swap" if x["topics"][0] == SWAP else "modify",
                x["data"]] for x in await logs(rpc, born, hi, [[SWAP, MODIFY], pid], pm)]
        out["pools"][pid] = {"token_is_0": e["topics"][2][-40:] == token[2:], "born": born,
                             "sqrt_p": int(w[3], 16), "tick": signed(w[4]), "fee": int(w[0], 16),
                             "hooks": "0x" + w[2][-40:], "events": sorted(evs),
                             "key": ("0x" + e["topics"][2][-40:], "0x" + e["topics"][3][-40:], int(w[0], 16),
                                     signed(w[1]), "0x" + w[2][-40:])}
    return out


# --- sell_check.py: could the pick be sold? ---

def _probe_code():
    from .live import PROBE_PATH
    return json.loads(PROBE_PATH.read_text())["deployedBytecode"]


async def balance(rpc, token, holder, block):
    try:
        raw = await rpc.eth_call(token, "0x70a08231" + _pad(holder), block=block)
        return int(raw, 16) if raw and raw != "0x" else 0
    except Exception:  # noqa: BLE001 (as sell_check.balance: no answer = no coins)
        return 0


async def probe(rpc, pm, holder, token, key, amount, block):
    """sell_check.probe: 'ok' | 'honeypot' | 'vergi' | 'bilinmiyor' (the bot's V4 sell simulation at `block`)."""
    from .live import MAX_TAX, PROBE_CALLER, SELL_SIG
    args = encode(["address", "(address,address,uint24,int24,address)", "address", "uint256"],
                  [to_checksum_address(pm), (to_checksum_address(key[0]), to_checksum_address(key[1]), int(key[2]),
                                             int(key[3]), to_checksum_address(key[4])),
                   to_checksum_address(token), int(amount)])
    h = to_checksum_address(holder)
    try:
        raw = await rpc.eth_call(h, "0x" + (function_signature_to_4byte_selector(SELL_SIG) + args).hex(),
                                 overrides={h: {"code": _probe_code()}}, sender=PROBE_CALLER, block=block)
        (sent, arrived, out, _), failed, _ = decode(["(uint256,uint256,uint256,uint256)", "uint8", "bytes"],
                                                    bytes.fromhex(raw[2:]))
    except Exception:  # noqa: BLE001
        return "bilinmiyor"
    if failed:
        return "honeypot"
    if sent and 1 - arrived / sent >= MAX_TAX:
        return "vergi"
    return "ok" if out else "bilinmiyor"


async def transfer_ok(rpc, holder, token, to, amount, block):
    data = "0xa9059cbb" + _pad(to) + hex(int(amount))[2:].rjust(64, "0")
    try:
        await rpc.eth_call(token, data, sender=holder, block=block)
        return True
    except Exception as exc:  # noqa: BLE001
        return False if "revert" in str(exc).lower() else None


async def transfer_probe(rpc, holder, token, pool, amount, block):
    """sell_check.transfer_probe: the holder's coins to each Fomo executor and to the pool (if known)."""
    ex = [await transfer_ok(rpc, holder, token, e, amount, block) for e in EXECUTORS]
    pl = await transfer_ok(rpc, holder, token, pool, amount, block) if pool else True
    if None in ex or pl is None:
        return "bilinmiyor"
    return "ok" if pl and any(ex) else "honeypot"


def sell_target(venue, pons, pools, pm):
    """sell_check.target: (V4 pool key or None, transfer-test address or None, checked?) of the buy venue."""
    v = venue if isinstance(venue, str) else ""
    if is_v4(v) and v in pools and pools[v].get("key"):
        return pools[v]["key"], None, True
    if pons:
        return None, None, False
    if is_v4(v):
        return None, pm.lower(), True
    return None, (v.split(":", 1)[1] if ":" in v else None), True


async def sell_check(rpc, pm, token, target, holders, block, amount_of):
    """sell_check.check: the first holder with coins at `block` decides."""
    key, to, checked = target
    if not checked:
        return "yok"
    for h in holders:
        bal = await balance(rpc, token, h, block)
        if bal:
            if key is None:
                return await transfer_probe(rpc, h, token, to, amount_of(bal), block)
            return await probe(rpc, pm, h, token, key, amount_of(bal), block)
    return "bilinmiyor"


def holders_before(tr, t_in):
    """The last 5 distinct Fomo buyers up to the buy, newest first (sell_check.py), and the last buy's block / price."""
    buys = [x for x in tr if x[2] == 1 and x[0] <= t_in]
    holders = list(dict.fromkeys(x[5].lower() for x in reversed(buys)))[:5]
    priced = [x[3] / x[4] for x in buys if x[3] and x[4]]
    return holders, (buys[-1][1] if buys else None), (priced[-1] if priced else None)


# --- lp_control.py: who controls the V4 liquidity at the alert ---

def classify(coin, sender, adder, owner):
    if sender is None:
        return "unknown"
    if sender == coin.lower():
        return "self"
    if sender == POSITION_MANAGER:
        if owner is None:
            return "unknown"
        if owner in BURN_ADDRS:
            return "pm_burned"
        return "pm_adder" if owner == adder else "pm_other"
    return "launchpad"


async def lp_control(rpc, pm, coin, pid, born, alert_block):
    """lp_control.read + classify: the first liquidity add of the pool up to the alert block."""
    try:
        for e in await logs(rpc, born, alert_block, [MODIFY, pid], pm):
            if signed(words(e["data"])[2]) <= 0:
                continue
            sender = "0x" + e["topics"][2][-40:].lower()
            tx = await rpc.request("eth_getTransactionByHash", [e["transactionHash"]])
            adder = tx["from"].lower()
            owner = None
            if sender == POSITION_MANAGER:
                salt = "0x" + e["data"][2 + 192: 2 + 256]
                moves = await logs(rpc, int(e["blockNumber"], 16), alert_block, [TRANSFER, None, None, salt],
                                   POSITION_MANAGER)
                owner = ("0x" + moves[-1]["topics"][2][-40:]).lower() if moves else None
            return classify(coin, sender, adder, owner)
        return "unknown"
    except Exception as exc:  # noqa: BLE001 (as lp_control.py: one bad coin is 'unknown')
        log.warning("lp control of %s failed: %s", coin, exc)
        return "unknown"


# --- one pick, valued as the karne values it ---

def moments(p, delay=DELAY, bps=BPS):
    """pool_depth.py's blocks: {moment: block} of the buy (alert block + delay), the 5x and 10 min later, or the exit."""
    blocks = {"buy": p["ab"] + int(delay * bps)}
    if p["t5"] is not None:
        blocks.update({"5x": p["hb"], "later": p["hb"] + int(LATER * bps)})
    else:
        blocks["exit"] = p["eb"]
    return blocks


def usd_at(tr, b):
    """$ per raw token of the last priced Fomo trade at or before block b."""
    got = [u / a for _, blk, _, u, a, *_ in tr if blk <= b and u > 0 and a > 0]
    return got[-1] if got else NAN


def measure(raw, tr, p, fit=None):
    """pool_depth.py's row for the pick: {f"venue_{m}", f"depth_{m}", f"fb_{m}", f"fs_{m}"}, and the curve fit."""
    blocks = moments(p)
    if p["t5"] is not None:
        usd = {"buy": usd_at(tr, blocks["buy"]), "5x": 5 * usd_at(tr, p["ab"]), "later": usd_at(tr, blocks["later"])}
    else:
        usd = {"buy": usd_at(tr, blocks["buy"]), "exit": usd_at(tr, p["eb"])}
    res, fit = depths(raw, blocks, usd, fit)
    row = {}
    for m, (venue, d, b, s) in res.items():
        row[f"venue_{m}"], row[f"depth_{m}"], row[f"fb_{m}"], row[f"fs_{m}"] = venue, d, b, s
    return row, fit


def fee_table(row, floor=V4_FEE_FLOOR):
    """scorecard --fees with --v4-fee-floor: {moment: (b, s)}, a non-curve venue's side at least `floor`."""
    out = {}
    for m in ("buy", "5x", "later", "exit"):
        b, s = row.get(f"fb_{m}", NAN), row.get(f"fs_{m}", NAN)
        v = row.get(f"venue_{m}")
        if v is not None and v != "curve":
            b = max(b if finite(b) else 0.0, floor)
            s = max(s if finite(s) else 0.0, floor)
        out[m] = (b if b is not None else NAN, s if s is not None else NAN)
    return out


def value(p, row, ev, stake, depth_est, sell=("yok", "yok", "yok"), scale=1.0):
    """scorecard.py's result of one pick: {"5x": ($ back, sale time), "yan": (...)} for a pick bought at the alert
    p["ts"]; None = not traded (unsellable at the buy) or no on-chain data ('missing')."""
    buy_ok, s5_ok, sale_ok = sell
    if buy_ok in ("honeypot", "vergi"):
        return None
    z5, zs = float(s5_ok != "honeypot"), float(sale_ok != "honeypot")
    depth = depth_est * scale
    rd = {k: row.get(f"depth_{k}", NAN) * scale if finite(row.get(f"depth_{k}")) else NAN
          for k in ("buy", "5x", "later", "exit")}
    ff = {"5x": 1.0, "later": 1.0, "exit": 1.0}
    got, _ = fee_factors(p, fee_table(row))
    ff.update(got)
    if p["t5"] is None:
        got = time_exit(p, ev)
        if got is None:
            return "missing"
        px, from_pool = got
        px *= ff["exit_pool" if from_pool and "exit_pool" in ff else "exit"]
        back = net(stake, depth, [(1.0, px * zs, rd["exit"])], p["p_in"], p["pa"], rd["buy"])
        t_exit = p["ts"] + HOLD
        return {"5x": (back, t_exit), "yan": (back, t_exit)}
    p5 = 5 * p["pa"]
    ven = Venue(ev, p["hb"]) if ev else None
    later = ven.value(p["hb"] + int(LATER * BPS))[0] if ven is not None and ven.ok else 1.0
    return {"5x": (net(stake, depth, [(1.0, p5 * ff["5x"] * z5, rd["5x"])], p["p_in"], p["pa"], rd["buy"]), p["t5"]),
            "yan": (net(stake, depth, [(0.5, p5 * ff["5x"] * z5, rd["5x"]),
                                       (0.5, p5 * later * ff["later"] * zs, rd["later"])],
                        p["p_in"], p["pa"], rd["buy"]), p["t5"] + LATER)}


# --- the weekly bankroll (scorecard.py) ---

def weeks(rows, anchor, now, rule="yan", brake=None, bank0=BANK, target=TARGET):
    """rows: [{"ts", "t_in", "stake", "res": {rule: (back, t_out)}, "mkt": bool (chain-wide brake on at t_in)}] in
    time order. brake (n, share): the market brake over these rows. Per week from `anchor`: dict with the start, full?,
    picks, trades, skipped (cash), braked, profit, profit without the best trade, unlimited-bank profit, passed?"""
    rows = sorted(rows, key=lambda x: x["ts"])
    if not rows:
        return []
    closed = sorted((x["res"][rule][1], (x["res"][rule][0] - x["stake"]) / x["stake"]) for x in rows)
    out = []
    for wk in range(int((max(x["ts"] for x in rows) - anchor) // (7 * 86400)) + 1):
        start, end = anchor + wk * 7 * 86400, anchor + (wk + 1) * 7 * 86400
        al = [x for x in rows if start <= x["ts"] < end]
        if not al:
            continue
        days = (min(now - HOLD - LATER, end) - start) / 86400
        cash, open_, done, skipped, braked_n = bank0, [], [], 0, 0
        for x in al:
            for o in [o for o in open_ if o[0] <= x["t_in"]]:
                cash += o[1]
                open_.remove(o)
            if (brake and braked(closed, x["t_in"], int(brake[0]), brake[1])) or x.get("mkt"):
                braked_n += 1
                continue
            if cash < x["stake"]:
                skipped += 1
                continue
            cash -= x["stake"]
            back, t_out = x["res"][rule]
            open_.append((t_out, back))
            done.append(back - x["stake"])
        cash += sum(o[1] for o in open_)
        profit = cash - bank0
        out.append({"start": start, "days": days, "full": days >= 6, "picks": len(al), "trades": len(done),
                    "skipped": skipped, "braked": braked_n, "profit": profit,
                    "best_out": profit - max(done) if done else 0.0,
                    "win": sum(d > 0 for d in done) / len(done) if done else 0.0,
                    "unlimited": sum(x["res"][rule][0] - x["stake"] for x in al), "passed": profit >= target})
    return out
