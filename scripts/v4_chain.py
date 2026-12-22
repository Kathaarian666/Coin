"""Every Uniswap V4 pool on Robinhood Chain, day by day, from the chain (PROJE.md §4.16f, general market brake).

  python scripts/v4_chain.py fetch <trades.db> <work dir> <first day> <last day>   # resumable: finished days are kept
  python scripts/v4_chain.py month <trades.db> <work dir> <YYYY-MM> <out dir>       # monthly files for the veri branch
  python scripts/v4_chain.py pools <trades.db> <work dir> <first day> <out.parquet>  # pools born from that day (exam)

fetch: the PoolManager's Initialize and ModifyLiquidity logs of each day → <work>/gun/<day>_init.parquet / _ml.parquet
(the day's blocks from the Fomo trades in <trades.db>). month: for the pools born that month
- havuz_<YYYY-MM>.parquet: one row per pool — birth (block, ts, currency0/1, fee, tick spacing, hook, start price), who
  added the first liquidity, adds / removes, liquidity added, peak liquidity, drain = the first moment the pool's
  liquidity falls to <= 10 % of its peak after the peak (NaN = not drained in the data), drain3h = the same judged only
  on the first 3 h after the first add (what was known 3 h in: a later, bigger peak does not count), last event; liquidity in V4's L
  units (not $), all events in the downloaded days count.
- fomo_ml_<YYYY-MM>_<part>.parquet: the raw ModifyLiquidity events (liquidity change != 0) of the pools whose coin is a Fomo coin
  (names table) that reached 5+ Fomo buyers, all downloaded days from that month on.
The raw logs of all pools (~35-40 GB as JSON for Sep-Dec) are not kept: they can be fetched again from the chain.
"""
import sqlite3
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import exit_truth as et  # noqa: E402
from rhscanner.hooks import TOPIC_V4_INITIALIZE  # noqa: E402
from rhscanner.live import TOPIC_MODIFY_LIQUIDITY  # noqa: E402

DRAIN = 0.10
WINDOW_BLOCKS = 3 * 3600 * 10  # 3 h at ~10 blocks/s
PART = 4_000_000  # rows per fomo_ml file (< 100 MB)


def word(data, i):
    return data[2 + 64 * i: 2 + 64 * (i + 1)]


def signed(h, bits=256):
    v = int(h, 16)
    return v - (1 << 256) if v >= 1 << 255 else v


def addr(topic_or_word):
    return "0x" + topic_or_word[-40:].lower()


def decode_init(e):
    """Initialize(id, currency0, currency1, fee, tickSpacing, hooks, sqrtPriceX96, tick)."""
    d = e["data"]
    return {"block": int(e["blockNumber"], 16), "pool": e["topics"][1].lower(), "c0": addr(e["topics"][2]),
            "c1": addr(e["topics"][3]), "fee": int(word(d, 0), 16), "spacing": signed(word(d, 1)),
            "hook": addr(word(d, 2)), "sqrt_price": float(int(word(d, 3), 16)), "tick": signed(word(d, 4))}


def decode_ml(e):
    """ModifyLiquidity(id, sender, tickLower, tickUpper, liquidityDelta, salt)."""
    d = e["data"]
    return {"block": int(e["blockNumber"], 16), "li": int(e["logIndex"], 16), "tx": e["transactionHash"].lower(),
            "pool": e["topics"][1].lower(), "sender": addr(e["topics"][2]), "tl": signed(word(d, 0)),
            "tu": signed(word(d, 1)), "dl": float(signed(word(d, 2))), "salt": "0x" + word(d, 3)}


def day_blocks(db, day):
    t0 = pd.Timestamp(day).value / 1e9
    b, t = db.execute("SELECT block, ts FROM trades WHERE ts >= ? ORDER BY ts LIMIT 1", (t0,)).fetchone()
    lo = int(b - (t - t0) * 10)  # ~10 blocks/s  # the day's first trade can come late (1 Sep: the archive starts 10:22)
    nxt = db.execute("SELECT MIN(block) FROM trades WHERE ts >= ? AND ts < ?", (t0 + 86400, t0 + 90000)).fetchone()[0]
    if nxt is None:
        nxt = db.execute("SELECT MAX(block) FROM trades WHERE ts < ?", (t0 + 86400,)).fetchone()[0] + 1
    return lo, nxt - 1


def fetch(db, work, first, last):
    out = Path(work) / "gun"
    out.mkdir(parents=True, exist_ok=True)
    prev_hi = None
    for day in pd.date_range(first, last).strftime("%Y-%m-%d"):
        lo, hi = day_blocks(db, day)
        if prev_hi is not None:
            lo = prev_hi + 1  # no gap between days
        prev_hi = hi
        if (out / f"{day}_ml.parquet").exists():
            continue
        init = pd.DataFrame([decode_init(e) for e in et.logs(lo, hi, [TOPIC_V4_INITIALIZE], et.PM)])
        ml = pd.DataFrame([decode_ml(e) for e in et.logs(lo, hi, [TOPIC_MODIFY_LIQUIDITY], et.PM)])
        init.to_parquet(out / f"{day}_init.parquet", index=False)
        ml.to_parquet(out / f"{day}_ml.parquet", index=False)  # written last: marks the day done
        print(f"{day}: blok {lo}-{hi} · {len(init)} yeni havuz · {len(ml)} likidite olayı", flush=True)


def block_clock(db):
    b = np.array(db.execute("SELECT block, ts FROM trades WHERE rowid % 997 = 0 ORDER BY block").fetchall())
    return lambda blocks: np.interp(blocks, b[:, 0], b[:, 1])


def summarize(init, ml, clock):
    """One row per pool of `init` from all its ModifyLiquidity events `ml` (see the module doc)."""
    ml = ml[ml.pool.isin(set(init.pool))].sort_values(["block", "li"])
    rows = {}
    for pool, g in ml.groupby("pool", sort=False):
        cum = g.dl.cumsum().to_numpy()
        peak_i = int(np.argmax(cum)) if len(cum) else 0
        peak = float(cum[peak_i]) if len(cum) else 0.0
        drained = np.flatnonzero(cum[peak_i:] <= DRAIN * peak) if peak > 0 else []
        adds = g[g.dl > 0]
        # the same drain judged only on the first 3 h after the first add (known by then; no later peak counts)
        d3 = np.nan
        if len(adds):
            blk = g.block.to_numpy()
            win = (blk >= adds.block.iloc[0]) & (blk <= adds.block.iloc[0] + WINDOW_BLOCKS)
            c3 = np.where(win, cum, -np.inf)
            p3 = int(np.argmax(c3))
            dr3 = np.flatnonzero(win[p3:] & (cum[p3:] <= DRAIN * cum[p3])) if cum[p3] > 0 else []
            d3 = blk[p3 + dr3[0]] if len(dr3) else np.nan
        rows[pool] = {"drain3h_block": d3,"first_add_block": adds.block.iloc[0] if len(adds) else np.nan,
                      "first_sender": adds.sender.iloc[0] if len(adds) else None,
                      "n_add": len(adds), "n_remove": int((g.dl < 0).sum()), "n_senders": g.sender.nunique(),
                      "l_added": float(adds.dl.sum()), "l_peak": peak,
                      "drain_block": g.block.iloc[peak_i + drained[0]] if len(drained) else np.nan,
                      "last_block": g.block.iloc[-1]}
    s = init.merge(pd.DataFrame.from_dict(rows, orient="index").rename_axis("pool").reset_index(), on="pool", how="left")
    for c in ("block", "first_add_block", "drain_block", "drain3h_block", "last_block"):
        s[c.replace("block", "ts") if c != "block" else "ts"] = clock(s[c].to_numpy(dtype=float))
    return s


def month(db, work, ym, outdir):
    gun = Path(work) / "gun"
    init = pd.concat([pd.read_parquet(p) for p in sorted(gun.glob(f"{ym}-*_init.parquet"))], ignore_index=True)
    later = sorted(p for p in gun.glob("*_ml.parquet") if p.name[:7] >= ym)
    ml = pd.concat([pd.read_parquet(p, columns=["block", "li", "pool", "sender", "dl"]) for p in later],
                   ignore_index=True)
    s = summarize(init, ml, block_clock(db))
    fomo = {a for (a,) in db.execute("SELECT LOWER(addr) FROM names WHERE kind = 'token'")}
    s["fomo"] = s.c0.isin(fomo) | s.c1.isin(fomo)
    act = {a for (a,) in db.execute("SELECT LOWER(n.addr) FROM trades t JOIN names n ON n.id = t.token WHERE t.side = 1 "
                                    "GROUP BY t.token HAVING COUNT(DISTINCT t.trader) >= 5")}
    s["fomo5"] = s.c0.isin(act) | s.c1.isin(act)
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    s.to_parquet(out / f"havuz_{ym}.parquet", index=False, compression="zstd")
    fp = set(s.pool[s.fomo5])
    raw = pd.concat([pd.read_parquet(p).pipe(lambda d: d[d.pool.isin(fp) & (d.dl != 0)]) for p in later],
                    ignore_index=True).drop(columns="tx")  # liquidity 0 = fee collection only (~half the events)
    # and the tx hash (60 % of the size; block + log index find it on chain) are left out
    for i in range(0, max(len(raw), 1), PART):  # GitHub refuses files over 100 MB
        raw.iloc[i:i + PART].to_parquet(out / f"fomo_ml_{ym}_{i // PART}.parquet", index=False, compression="zstd")
    print(f"{ym}: {len(s)} havuz ({int(s.fomo.sum())} Fomo coini), boşaltılan %{100 * s.drain_block.notna().mean():.0f}"
          f" · 5+ alıcılı Fomo coini {int(s.fomo5.sum())}, olay {len(raw)}")


def pools(db, work, first, out):
    """havuz_* rows for the pools born on the fetched days from `first` on (the weekly exam's new days)."""
    gun = Path(work) / "gun"
    days = sorted(p.name[:10] for p in gun.glob("*_ml.parquet") if p.name[:10] >= first)
    init = pd.concat([pd.read_parquet(gun / f"{d}_init.parquet") for d in days], ignore_index=True)
    ml = pd.concat([pd.read_parquet(gun / f"{d}_ml.parquet", columns=["block", "li", "pool", "sender", "dl"])
                    for d in days], ignore_index=True)
    summarize(init, ml, block_clock(db)).to_parquet(out, index=False)
    print(f"yeni günler {days[0]}…{days[-1]}: {len(init)} havuz")


if __name__ == "__main__":
    cmd, db = sys.argv[1], sqlite3.connect(sys.argv[2])
    {"fetch": fetch, "month": month, "pools": pools}[cmd](db, *sys.argv[3:6])
