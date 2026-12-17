"""The real price at the exit times of the picks, from every on-chain trade, not only Fomo's (PROJE.md §0 A10).

  python scripts/exit_truth.py <trades.db> <picks.parquet> <out.parquet> [<min pct>=0.95]

exit_study.py values a position at the last Fomo price, which goes stale once Fomo users stop trading the coin:
others may still trade it (the price moved) or its liquidity may be gone. Here, for each pick and exit time
(1 / 3 / 6 / 24 h after the alert): the coin's on-chain trades from the alert on — Pons curve CurveBuy / CurveSell
(eth / tokens) and Uniswap V4 Swap of its pools (sqrtPriceX96) — give the price on the venue; the ratio
"venue price at the exit / venue price at the last Fomo trade before it" corrects the Fomo price. A V4 pool that lost
its liquidity (net liquidity at a block's end <= PULL_SHARE of its peak, then no swap) values the coin at 0. Columns per exit h:
ratio_<h> (NaN = no venue price, e.g. the coin changed venue in between), pulled_<h> (the venue's liquidity was
removed after its last trade),
onchain_<h> (number of on-chain trades between the last Fomo trade and the exit).
"""

import json
import sqlite3
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import pandas as pd
from eth_utils import keccak

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rhscanner.config import DEFAULT_V4_POOL_MANAGER  # noqa: E402
from rhscanner.hooks import TOPIC_V4_INITIALIZE  # noqa: E402
from rhscanner.live import TOPIC_MODIFY_LIQUIDITY  # noqa: E402

URLS = ["https://rpc.mainnet.chain.robinhood.com", "https://robinhood.drpc.org"]
PM = DEFAULT_V4_POOL_MANAGER.lower()
CURVE_BUY = "0xec36bf571f136799e8dc0b0b8bea4b04d8bd3d43de838aab0d5fc21d4cbfc455"
CURVE_SELL = "0x8113d738abdcb6b38357e9d53a54a7157861a09031b453651f0fe7fe151f59df"
SWAP = "0x" + keccak(text="Swap(bytes32,address,int128,int128,uint160,uint128,int24,uint24)").hex()
# Uniswap V2 / V3 on Robinhood Chain (PROJE.md §4.16e: until 17 Dec the exam only read Pons curves and V4 pools)
V2_FACTORY = "0x8bceaa40b9acdfaedf85adf4ff01f5ad6517937f"
V3_FACTORIES = ("0x1f7d7550b1b028f7571e69a784071f0205fd2efa",)  # ~96 % of Fomo's V3 coins; the rest (two other
# factories that do not answer getPool) stay unmeasured: estimated depth
V3_FEES = (100, 500, 3000, 10000)
QUOTES = ("0x0bd7d308f8e1639fab988df18a8011f41eacad73", "0x5fc5360d0400a0fd4f2af552add042d716f1d168")  # WETH, USDG
V2_SYNC = "0x" + keccak(text="Sync(uint112,uint112)").hex()
V2_SWAP = "0x" + keccak(text="Swap(address,uint256,uint256,uint256,uint256,address)").hex()
V3_SWAP = "0x" + keccak(text="Swap(address,address,int256,int256,uint160,uint128,int24)").hex()
V3_INIT = "0x" + keccak(text="Initialize(uint160,int24)").hex()
V3_MINT = "0x" + keccak(text="Mint(address,address,int24,int24,uint128,uint256,uint256)").hex()
V3_BURN = "0x" + keccak(text="Burn(address,int24,int24,uint128,uint256,uint256)").hex()
EXITS = (1, 3, 6, 24)
BLOCKS_PER_S = 9.93
PULL_SHARE = 0.2


def rpc(method, params, attempt_urls=URLS):
    err = None
    for i in range(8):
        url = attempt_urls[i % len(attempt_urls)]
        try:
            req = urllib.request.Request(url, json.dumps({"jsonrpc": "2.0", "id": 1, "method": method,
                                                          "params": params}).encode(),
                                         {"content-type": "application/json", "user-agent": "curl/8.0"})
            res = json.load(urllib.request.urlopen(req, timeout=90))
            if "error" in res:
                raise RuntimeError(str(res["error"]))
            return res["result"]
        except Exception as exc:
            err = exc
            if any(w in str(exc) for w in ("exceed", "limit", "too many", "10000", "range", "allowed", "timed out", "revert")) and "429" not in str(exc):
                raise
            time.sleep(min(20, 2 ** i))
    raise RuntimeError(f"rpc failed: {err}")


CHUNK = 100_000  # blocks per address-filtered log query (the node refuses more for some queries; 10k logs at most)


def logs(lo, hi, topics, address):
    if hi - lo >= CHUNK:
        out = []
        for a in range(lo, hi + 1, CHUNK):
            out += logs(a, min(hi, a + CHUNK - 1), topics, address)
        return out
    try:
        # dRPC's free plan refuses ranges over 10k blocks: wider ones only on the public node
        return rpc("eth_getLogs", [{"fromBlock": hex(lo), "toBlock": hex(hi), "topics": topics, "address": address}],
                   URLS if hi - lo < 10_000 else URLS[:1])
    except RuntimeError:
        if hi - lo < 50:
            raise
        mid = (lo + hi) // 2
        return logs(lo, mid, topics, address) + logs(mid + 1, hi, topics, address)


def word(data, i):
    return int(data[2 + 64 * i: 2 + 64 * (i + 1)], 16)


def find_pools(token, first, hi):
    """{pool id: (token is currency0, creation block)}: created from <first> (the coin's first Fomo trade) to <hi>,
    or the latest ones before <first> (searched back 100k blocks at a time, up to 2M)."""
    t = "0x" + "0" * 24 + token[2:].lower()

    def scan(a, b):
        found = {}
        for topics in ([TOPIC_V4_INITIALIZE, None, t], [TOPIC_V4_INITIALIZE, None, None, t]):
            for e in logs(a, b, topics, PM):
                found[e["topics"][1]] = (e["topics"][2][-40:] == token[2:].lower(), int(e["blockNumber"], 16))
        return found

    pools = scan(first, hi)
    for a in range(first - CHUNK, max(0, first - 2_000_000) - 1, -CHUNK):
        older = scan(max(0, a), a + CHUNK - 1)
        if older:
            return {**older, **pools}
    return pools


def find_v23(token):
    """{"v2:<pair>" / "v3:<pool>": (pool address, token is token0, fee share)}: the coin's Uniswap V2 / V3 pools
    against WETH and USDG, asked from the factories (a pool made later than a moment has no events before it)."""
    pad = lambda a: "0" * 24 + a[2:].lower()  # noqa: E731
    out = {}
    for q in QUOTES:
        is0 = int(token, 16) < int(q, 16)
        asks = [("v2", V2_FACTORY, "0xe6a43905" + pad(token) + pad(q), 0.003)]
        asks += [("v3", f, "0x1698ee82" + pad(token) + pad(q) + f"{fee:064x}", fee / 1e6)
                 for f in V3_FACTORIES for fee in V3_FEES]
        for kind, factory, data, fee in asks:
            try:
                got = rpc("eth_call", [{"to": factory, "data": data}, "latest"])
            except RuntimeError as exc:
                if "revert" in str(exc):  # this factory has no such fee tier / question
                    continue
                raise
            pool = "0x" + got[-40:]
            if len(got) > 2 and int(got, 16):
                out[f"{kind}:{pool}"] = (pool, is0, fee)
    return out


def v2_events(raw, token_is_0, lo):
    """[(block, log index, price, kind)] of a V2 pair's Sync / Swap logs. sqrt(reserve0 x reserve1) only moves when
    liquidity is added or removed, never with a trade: at a block's end under PULL_SHARE of its peak = pulled."""
    rows = sorted((int(e["blockNumber"], 16), int(e["logIndex"], 16), e["topics"][0] == V2_SYNC, e["data"]) for e in raw)
    out, price, size, peak, pulled = [], 0.0, 0.0, 0.0, False
    for i, (b, li, sync, data) in enumerate(rows):
        if sync:
            r0, r1 = word(data, 0), word(data, 1)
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


def v3_events(raw, token_is_0, lo):
    """The same for a V3 pool's Swap / Initialize / Mint / Burn logs. A pull needs the pool's net liquidity since its
    birth: without the Initialize in the logs (an older pool) none is reported."""
    rows = sorted(raw, key=lambda e: (int(e["blockNumber"], 16), int(e["logIndex"], 16)))
    born = any(e["topics"][0] == V3_INIT for e in rows)
    out, net, peak, pulled = [], 0, 0, False
    for i, e in enumerate(rows):
        b, kind = int(e["blockNumber"], 16), e["topics"][0]
        if kind == V3_SWAP:
            p10 = (word(e["data"], 2) / 2**96) ** 2
            price = p10 if token_is_0 else (1 / p10 if p10 else 0)
            if price and b >= lo:
                out.append((b, int(e["logIndex"], 16), price, "trade"))
        elif kind == V3_MINT:
            net += word(e["data"], 1)
        elif kind == V3_BURN:
            net -= word(e["data"], 0)
        if born and (i + 1 == len(rows) or int(rows[i + 1]["blockNumber"], 16) != b):
            peak = max(peak, net)
            now = peak > 0 and net <= PULL_SHARE * peak
            if now and not pulled and b >= lo:
                out.append((b, 10**9, 0.0, "pull"))
            pulled = now
    return out


V23_BACK = 500_000  # blocks before the coin's first Fomo trade where its V2 / V3 pool's birth is looked for (~14 h)


def v23_logs(vid, pool, first, hi):
    topics = [[V2_SYNC, V2_SWAP]] if vid.startswith("v2:") else [[V3_SWAP, V3_INIT, V3_MINT, V3_BURN]]
    return logs(max(0, first - V23_BACK), hi, topics, pool)


def venue_prices(token, curve, first, lo, hi):
    """[(block, log index, venue, price, kind)] kind 'trade' / 'pull'; price = quote raw per token raw."""
    out = []
    if curve:
        for e in logs(lo, hi, [[CURVE_BUY, CURVE_SELL]], curve):
            d = e["data"]
            eth, tok = (word(d, 0), word(d, 1)) if e["topics"][0] == CURVE_BUY else (word(d, 1), word(d, 0))
            if tok:
                out.append((int(e["blockNumber"], 16), int(e["logIndex"], 16), "curve", eth / tok, "trade"))
    if not curve:  # a Pons coin lives on its curve, then on V4
        for vid, (pool, is0, _) in find_v23(token).items():
            read = v2_events if vid.startswith("v2:") else v3_events
            out += [(b, li, vid, price, kind) for b, li, price, kind in read(v23_logs(vid, pool, first, hi), is0, lo)]
    pools = find_pools(token, first, hi)
    for pid, (token_is_0, born) in pools.items():
        # liquidity moves between ranges all the time (launchpad hooks take it out and put it back in the same
        # transaction): a pull is the pool's NET liquidity (every add and remove since its creation), at the end of
        # a block, falling under PULL_SHARE of its peak so far
        net, peak, pulled, block = 0, 0, False, None
        for e in logs(min(lo, born), hi, [[SWAP, TOPIC_MODIFY_LIQUIDITY], pid], PM) + [None]:
            b = int(e["blockNumber"], 16) if e else None
            if block is not None and b != block:  # the previous block is complete
                peak = max(peak, net)
                now_pulled = peak > 0 and net <= PULL_SHARE * peak
                if now_pulled and not pulled and block >= lo:
                    out.append((block, 10**9, pid, 0.0, "pull"))  # after the block's trades
                pulled = now_pulled
            if e is None:
                break
            block = b
            if e["topics"][0] == SWAP:
                if b >= lo:
                    p10 = (word(e["data"], 2) / 2**96) ** 2  # currency1 per currency0 (raw)
                    price = p10 if token_is_0 else (1 / p10 if p10 else 0)
                    if price:
                        out.append((b, int(e["logIndex"], 16), pid, price, "trade"))
            else:
                net += int.from_bytes(bytes.fromhex(e["data"][2 + 128: 2 + 192]), "big", signed=True)
    return sorted(out)


def one(args):
    token, curve, alert_block, first_block, end_block = args
    try:
        ev = venue_prices(token, curve, first_block, alert_block, end_block)
    except Exception as exc:
        return token, None, str(exc)[:100]
    return token, ev, None


def main():
    db = sqlite3.connect(sys.argv[1], timeout=300)
    picks = pd.read_parquet(sys.argv[2])
    picks = picks[picks.pct >= (float(sys.argv[4]) if len(sys.argv) > 4 else 0.95)].sort_values("ts")
    names = {a.lower(): i for i, a in db.execute("SELECT id, addr FROM names WHERE kind = 'token'")}
    curves = dict(db.execute("SELECT lower(token), lower(curve) FROM launches"))
    jobs, fomo = [], {}
    for r in picks.itertuples():
        f = np.array(db.execute("SELECT ts, block FROM trades WHERE token = ? ORDER BY ts", (names[r.coin],)).fetchall())
        fomo[r.coin] = f
        alert_block = int(f[f[:, 0] <= r.ts][-1, 1])
        jobs.append((r.coin, curves.get(r.coin), alert_block, int(f[0, 1]), alert_block + int(24 * 3600 * BLOCKS_PER_S) + 600))
    t0, results, failed = time.time(), {}, 0
    cache = Path(sys.argv[3]).with_suffix(".cache.jsonl")  # finished coins survive a restart
    if cache.exists():
        for line in cache.read_text().splitlines():
            token, ev = json.loads(line)
            results[token] = [tuple(e) for e in ev]
    todo = [j for j in jobs if j[0] not in results]
    print(f"{len(jobs) - len(todo)} coin önbellekten, {len(todo)} kaldı", flush=True)
    with ThreadPoolExecutor(3) as pool, open(cache, "a") as out:
        for n, done in enumerate(as_completed([pool.submit(one, j) for j in todo])):
            token, ev, err = done.result()
            results[token] = ev
            failed += ev is None
            if ev is not None:
                out.write(json.dumps([token, ev]) + "\n")
                out.flush()
            if n % 10 == 0:
                print(f"{n}/{len(todo)} coin · {time.time() - t0:.0f} sn · hata {failed}", flush=True)
    rows = []
    for r, job in zip(picks.itertuples(), jobs):
        ev, f = results[r.coin], fomo[r.coin]
        row = {"coin": r.coin, "ts": r.ts, "pct": r.pct}
        alert_block = job[2]
        for h in EXITS:
            if ev is None:
                row.update({f"ratio_{h}": np.nan, f"pulled_{h}": np.nan, f"onchain_{h}": np.nan})
                continue
            exit_block = alert_block + int(h * 3600 * BLOCKS_PER_S)
            before = f[(f[:, 1] <= exit_block)]
            last_fomo = int(before[-1, 1])
            upto = [e for e in ev if e[0] <= exit_block]
            trades = [e for e in upto if e[4] == "trade"]
            at_fomo = [e for e in trades if e[0] <= last_fomo]
            ratio, pulled = np.nan, False
            if not trades:
                ratio = 1.0  # nothing traded on any venue: the price did not move
            elif at_fomo and at_fomo[-1][3]:
                # the venue Fomo last traded on; a pull there after its last trade empties it (a pull in some
                # other pool of the coin does not)
                venue = at_fomo[-1][2]
                last = [e for e in trades if e[2] == venue][-1]
                pulled = any(e[4] == "pull" and e[2] == venue and e[:2] > last[:2] for e in upto)
                if trades[-1][2] == venue:  # else the coin moved to another venue: unknown
                    ratio = 0.0 if pulled else last[3] / at_fomo[-1][3]
            row.update({f"ratio_{h}": ratio, f"pulled_{h}": pulled,
                        f"onchain_{h}": sum(1 for e in trades if e[0] > last_fomo)})
        rows.append(row)
    out = pd.DataFrame(rows)
    out.to_parquet(sys.argv[3], index=False)
    print(f"bitti: {len(out)} seçim, zincir verisi alınamayan {failed}")
    for h in EXITS:
        r = out[f"ratio_{h}"]
        print(f"  {h:2d} sa: gerçek/son Fomo fiyatı medyan {r.median():.2f}, çeyrekler {r.quantile(.25):.2f}–{r.quantile(.75):.2f}, "
              f"bilinmeyen %{100 * r.isna().mean():.0f}, likidite çekilmiş %{100 * out[f'pulled_{h}'].mean():.1f}, "
              f"Fomo'dan sonra zincirde işlem medyanı {out[f'onchain_{h}'].median():.0f}")


if __name__ == "__main__":
    main()
