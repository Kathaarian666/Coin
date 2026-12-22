"""Who controls a pick's V4 liquidity at the alert (PROJE.md §4.16f): the rug signal of Nov-Dec 2026.

  python scripts/lp_control.py <trades.db> <picks.parquet> <pool_depth.parquet> <out.parquet> [--top 0.15] [--reuse <old>]

For every pick whose buy venue is a V4 pool (pool_depth.py's venue_buy), the pool's ModifyLiquidity events from its
Initialize up to the alert block (only what is known at the alert; the bot can read the same within its 10 s delay):
the first liquidity add's sender, and for a PositionManager position its NFT owner at the alert. Classes (`ctrl`):
- self: the coin contract added its own liquidity (Sept's 5x machine, 82 % pulled in Nov-Dec)
- pm_adder: a PositionManager position whose NFT is still with the wallet that added it (can remove it any time)
- pm_other: the NFT is with another address (a locker, a launchpad); pm_burned: sent to 0x0 / 0xdead
- launchpad: any other contract added it (launchpad hooks; ~0 % pulled in both periods)
- unknown: no add found / not read
"""
import json
import sqlite3
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import exit_truth as et  # noqa: E402
from rhscanner.hooks import TOPIC_V4_INITIALIZE  # noqa: E402
from rhscanner.live import TOPIC_MODIFY_LIQUIDITY  # noqa: E402

POSITION_MANAGER = "0x58daec3116aae6d93017baaea7749052e8a04fa7"  # Uniswap V4 PositionManager on Robinhood Chain
TRANSFER = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
BURN = {"0x" + "0" * 40, "0x" + "0" * 36 + "dead"}


def arg(name, default):
    return type(default)(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def classify(coin, sender, adder, owner):
    """ctrl class from the first add's sender, the wallet that sent its transaction and the NFT owner at the alert."""
    if sender is None:
        return "unknown"
    if sender == coin.lower():
        return "self"
    if sender == POSITION_MANAGER:
        if owner is None:
            return "unknown"
        if owner in BURN:
            return "pm_burned"
        return "pm_adder" if owner == adder else "pm_other"
    return "launchpad"


def read(coin, pid, first_block, alert_block):
    """(sender, adder, NFT owner at the alert) of the pool's first liquidity add up to the alert block."""
    init = []
    for lo in range(first_block, first_block - 2_000_000, -et.CHUNK):
        init = et.logs(max(0, lo - et.CHUNK), alert_block if lo == first_block else lo, [TOPIC_V4_INITIALIZE, pid], et.PM)
        if init:
            break
    born = int(init[0]["blockNumber"], 16) if init else first_block - 200_000
    for e in et.logs(born, alert_block, [TOPIC_MODIFY_LIQUIDITY, pid], et.PM):
        delta = int.from_bytes(bytes.fromhex(e["data"][2 + 128: 2 + 192]), "big", signed=True)
        if delta <= 0:
            continue
        sender = "0x" + e["topics"][2][-40:]
        adder = et.rpc("eth_getTransactionByHash", [e["transactionHash"]])["from"].lower()
        owner = None
        if sender == POSITION_MANAGER:  # the position's NFT id is the event's salt
            salt = "0x" + e["data"][2 + 192: 2 + 256]
            moves = et.logs(int(e["blockNumber"], 16), alert_block, [TRANSFER, None, None, salt], POSITION_MANAGER)
            owner = ("0x" + moves[-1]["topics"][2][-40:]) if moves else None
        return sender, adder, owner
    return None, None, None


def main():
    flags = {"--top", "--reuse"}
    args = [a for i, a in enumerate(sys.argv[1:]) if not a.startswith("--") and sys.argv[i] not in flags]
    db = sqlite3.connect(args[0], check_same_thread=False)
    picks = pd.read_parquet(args[1])
    picks["coin"] = picks.coin.str.lower()
    picks = picks[picks.pct >= 1 - arg("--top", 0.15)]
    venues = pd.read_parquet(args[2]).drop_duplicates(["coin", "ts"])
    picks = picks.merge(venues[["coin", "ts", "venue_buy"]], on=["coin", "ts"])
    picks = picks[picks.venue_buy.astype(str).str.len() == 66]  # V4 pool ids only
    old = pd.read_parquet(sys.argv[sys.argv.index("--reuse") + 1]) if "--reuse" in sys.argv else None
    done = {} if old is None else {(c, t): r for c, t, r in zip(old.coin, old.ts, old.to_dict("records"))
                                   if r.get("ctrl") != "unknown"}
    names = {a.lower(): i for i, a in db.execute("SELECT id, addr FROM names WHERE kind='token'")}
    todo = [r for r in picks.itertuples() if (r.coin, r.ts) not in done]
    print(f"--reuse: {len(done)} seçim eski dosyadan, {len(todo)} yeni okunacak", flush=True)

    def one(r):
        try:
            tr = db.execute("SELECT block, ts FROM trades WHERE token=? ORDER BY ts", (names[r.coin],)).fetchall()
            ab = [b for b, t in tr if t <= r.ts][-1]
            sender, adder, owner = read(r.coin, r.venue_buy, tr[0][0], ab)
            return dict(coin=r.coin, ts=r.ts, sender=sender, adder=adder, owner=owner,
                        ctrl=classify(r.coin, sender, adder, owner))
        except Exception as exc:  # noqa: BLE001 (one bad coin must not stop the exam)
            return dict(coin=r.coin, ts=r.ts, sender=None, adder=None, owner=None, ctrl="unknown", err=str(exc)[:200])

    with ThreadPoolExecutor(4) as pool:
        new = list(pool.map(one, todo))
    keep = set(zip(picks.coin, picks.ts))
    out = pd.DataFrame([r for k, r in done.items() if k in keep] + new)
    out.to_parquet(args[3], index=False)
    print("likidite kimde:", json.dumps(out.ctrl.value_counts().to_dict(), ensure_ascii=False))


if __name__ == "__main__":
    main()
