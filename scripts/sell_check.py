"""Could the pick be sold? The live bot's V4 sell simulation (rhscanner/live.py sell_check, contracts V4SellProbe) run
on chain state at the buy and at the exam's sale (PROJE.md §4.16f, independent check of 22 Dec).

  python scripts/sell_check.py <trades.db> <dump.parquet> <pool_depth.parquet> "<havuz_*.parquet>[,...]" <out.parquet>
      [--reuse old.parquet[,more.parquet]]

dump: scorecard --dump of the picks (coin, ts, t_in, t_out = the sale moment of the side rule). For each V4 pick:
- buy: a Fomo buyer before our buy sells a tenth of its coins into the pool at the buy block (exactly the bot's gate:
  'honeypot' / 'vergi' (tax >= 10 %) = the bot would not have announced it; 'bilinmiyor' passes, as in the bot);
- sale: a Fomo buyer sells our position's size (or its whole balance if smaller) at the sale block; for a 5x pick
  both halves: sale5 at the 5x, sale 10 min later. 'honeypot' there = the scorecard books that part as 0.
Pool keys (currency0/1, fee, tick spacing, hook) from scripts/v4_chain.py's havuz files.
Non-V4, non-Pons picks (Uniswap V2/V3 pool, unknown venue, or a V4 pool missing from the havuz files) have no bot
simulation: a transfer test instead (DENETIM.md §7, 23 Dec; it agreed with the bot's simulation on 14/14 V4 picks): the
same holder transfers the same amount to each Fomo executor and to the pool (V4: the PoolManager); a revert on the pool
or on every executor = 'honeypot'. Pons picks are not checked (their template cannot block sells; the bot passes them).
--reuse: earlier results (several files comma-separated, the first wins) are kept for the picks still in the dump.
"""
import glob
import json
import sqlite3
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from eth_abi import decode, encode
from eth_utils import function_signature_to_4byte_selector, to_checksum_address

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import exit_truth as et  # noqa: E402
from rhscanner import live  # noqa: E402

CODE = json.loads(live.PROBE_PATH.read_text())["deployedBytecode"]
SELECTOR = function_signature_to_4byte_selector(live.SELL_SIG)
PM = to_checksum_address(et.PM)
LATER = 600  # scorecard: the side rule's rest is sold 10 min after the 5x


def probe(holder, token, key, amount, block):
    """'ok' | 'honeypot' | 'vergi' | 'bilinmiyor' for `holder` selling `amount` of `token` at `block` (live.sell_check)."""
    args = encode(["address", "(address,address,uint24,int24,address)", "address", "uint256"],
                  [PM, (to_checksum_address(key[0]), to_checksum_address(key[1]), int(key[2]), int(key[3]),
                        to_checksum_address(key[4])), to_checksum_address(token), int(amount)])
    h = to_checksum_address(holder)
    try:
        raw = et.rpc("eth_call", [{"from": live.PROBE_CALLER, "to": h, "data": "0x" + (SELECTOR + args).hex()},
                                  hex(block), {h: {"code": CODE}}])
    except Exception:
        return "bilinmiyor"
    (sent, arrived, out, _), failed, _ = decode(["(uint256,uint256,uint256,uint256)", "uint8", "bytes"],
                                                bytes.fromhex(raw[2:]))
    if failed:
        return "honeypot"
    if sent and 1 - arrived / sent >= live.MAX_TAX:
        return "vergi"
    return "ok" if out else "bilinmiyor"


def balance(token, holder, block):
    try:
        return int(et.rpc("eth_call", [{"to": token, "data": "0x70a08231" + holder[2:].lower().rjust(64, "0")},
                                       hex(block)]), 16)
    except Exception:
        return 0


EXECUTORS = ("0xb92fe925dc43a0ecde6c8b1a2709c170ec4fff4f", "0x0729e2a4716d9f7dd17858d5d504426d228697f7")  # Fomo


def transfer_ok(holder, token, to, amount, block):
    """True / False = the ERC-20 transfer passes / reverts at `block`; None = no answer."""
    data = "0xa9059cbb" + to[2:].lower().rjust(64, "0") + hex(int(amount))[2:].rjust(64, "0")
    try:
        et.rpc("eth_call", [{"from": holder, "to": token, "data": data}, hex(block)])
        return True
    except Exception as exc:
        return False if "revert" in str(exc).lower() else None


def transfer_probe(holder, token, pool, amount, block):
    """'ok' | 'honeypot' | 'bilinmiyor': the holder's coins to each Fomo executor and to the pool (if known)."""
    ex = [transfer_ok(holder, token, e, amount, block) for e in EXECUTORS]
    pl = transfer_ok(holder, token, pool, amount, block) if pool else True
    if None in ex or pl is None:
        return "bilinmiyor"
    return "ok" if pl and any(ex) else "honeypot"


def check(token, key, holders, block, amount_of, pool=None):
    """First holder with coins at `block` decides (as the bot: the next holder only if this one has none). key = the
    V4 pool key (the bot's simulation); key None = the transfer test to `pool`."""
    for h in holders:
        bal = balance(token, h, block)
        if bal:
            if key is None:
                return transfer_probe(h, token, pool, amount_of(bal), block)
            return probe(h, token, key, amount_of(bal), block)
    return "bilinmiyor"


def target(venue, pons, keys):
    """(V4 pool key or None, transfer-test pool address or None, checked?) for a pick's buy venue."""
    v = venue if isinstance(venue, str) else ""
    if len(v) == 66 and v.lower() in keys:
        return keys[v.lower()], None, True
    if pons:
        return None, None, False
    if len(v) == 66:
        return None, PM, True  # V4 pool missing from the havuz files: transfer to the PoolManager
    return None, (v.split(":", 1)[1] if ":" in v else None), True


def main():
    db = sqlite3.connect(sys.argv[1], check_same_thread=False)
    dump, depth = pd.read_parquet(sys.argv[2]), pd.read_parquet(sys.argv[3])
    files = [f for g in sys.argv[4].split(",") for f in sorted(glob.glob(g))]
    keys = pd.concat([pd.read_parquet(f, columns=["pool", "c0", "c1", "fee", "spacing", "hook"]) for f in files])
    keys = {r.pool: (r.c0, r.c1, r.fee, r.spacing, r.hook) for r in keys.itertuples()}
    old = None
    if "--reuse" in sys.argv:
        olds = [pd.read_parquet(f) for f in sys.argv[sys.argv.index("--reuse") + 1].split(",") if Path(f).exists()]
        old = pd.concat(olds, ignore_index=True).drop_duplicates(["coin", "ts"]) if olds else None
    done = {(r.coin, r.ts) for r in old.itertuples()} if old is not None else set()
    d = dump.merge(depth[["coin", "ts", "venue_buy", "venue_exit", "venue_later"]], on=["coin", "ts"], how="left")
    ids = {a.lower(): i for i, a in db.execute("SELECT id, addr FROM names WHERE kind = 'token'")}
    b = np.array(db.execute("SELECT block, ts FROM trades WHERE rowid % 997 = 0 ORDER BY block").fetchall())

    db_lock = threading.Lock()

    def one(r):
        key, to, checked = target(r.venue_buy, bool(getattr(r, "pons", False)), keys)
        if not checked or r.coin not in ids:
            return {"coin": r.coin, "ts": r.ts, "buy": "yok", "sale5": "yok", "sale": "yok"}
        with db_lock:  # one connection, 4 threads: unguarded use fails at random (sqlite "API misuse")
            tr = db.execute("SELECT t.block, t.usd, t.amount, n.addr FROM trades t JOIN names n ON n.id = t.trader "
                            "WHERE t.token = ? AND t.side = 1 AND t.ts <= ? ORDER BY t.ts", (ids[r.coin], r.t_in)).fetchall()
        holders = list(dict.fromkeys(w.lower() for _, _, _, w in reversed(tr)))[:5]
        p_in = [u / a for _, u, a, _ in tr if u and a][-1]
        ours = int(0.98 * r.stake / p_in)
        bb = tr[-1][0]
        sb = int(np.interp(r.t_out, b[:, 1], b[:, 0]))
        s5 = int(np.interp(r.t_out - LATER, b[:, 1], b[:, 0])) if r.hit else None
        return {"coin": r.coin, "ts": r.ts, "buy": check(r.coin, key, holders, bb, lambda bal: max(1, bal // 10), to),
                "sale5": check(r.coin, key, holders, s5, lambda bal: min(bal, ours // 2), to) if r.hit else "yok",
                "sale": check(r.coin, key, holders, sb, lambda bal: min(bal, ours // 2 if r.hit else ours), to)}

    todo = [r for r in d.itertuples() if (r.coin, r.ts) not in done]
    print(f"satış kontrolü: {len(d)} seçim, {len(todo)} yeni", flush=True)
    with ThreadPoolExecutor(4) as pool:
        res = list(pool.map(one, todo))
    out = pd.concat([old[old.set_index(["coin", "ts"]).index.isin(d.set_index(["coin", "ts"]).index)]
                     if old is not None else None, pd.DataFrame(res)], ignore_index=True)
    out.to_parquet(sys.argv[5], index=False)
    print("alışta:", out["buy"].value_counts().to_dict(), "· 5x'te:", out["sale5"].value_counts().to_dict(),
          "· satışta:", out["sale"].value_counts().to_dict())


if __name__ == "__main__":
    main()
