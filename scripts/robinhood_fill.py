"""Fill the Fomo trades the bot missed on one UTC day (e.g. a new Fomo contract pair, 30-31 Dec) from the chain.

  python scripts/robinhood_fill.py <veri folder> <YYYY-MM-DD>

Reads the day's blocks like the live bot (rhscanner.fomo.parse_fomo_logs, FOMO_CONTRACTS) and adds the trades missing
from robinhood/<day>/trades.csv.gz (key: block, token, trader, side, amount, as the bot's fomo_log). Rows already in the
file stay as they are; running it twice changes nothing. Not a parquet in the archive's root: solana_import.py skips
every robinhood/ day up to the last block of the parquets. Commit and push the veri branch by hand.
"""

import csv
import gzip
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fomo_download import TO_EXECUTORS, TRANSFER, call  # noqa: E402
from rhscanner.config import USDG  # noqa: E402
from rhscanner.fomo import FOMO_CONTRACTS, FOMO_TRANSFER_TOPIC, parse_fomo_logs, set_sell_usd  # noqa: E402

COLS = ["block", "ts", "token", "side", "trader", "usd", "amount"]
STEP = 4000


def key(r):
    return int(r["block"]), r["token"].lower(), r["trader"].lower(), int(r["side"]), str(r["amount"])


def merge(old, chain):
    """The day's rows plus the chain's rows missing from them, in block order (stable)."""
    seen, out = {key(r) for r in old}, list(old)
    for r in chain:
        if key(r) not in seen:
            seen.add(key(r))
            out.append(r)
    return sorted(out, key=lambda r: int(r["block"]))


def block_ts(block):
    return int(call("eth_getBlockByNumber", [hex(block), False])["timestamp"], 16)


def first_block(ts, head):
    """First block with a timestamp >= ts."""
    lo, hi = 0, head
    while lo < hi:
        mid = (lo + hi) // 2
        if block_ts(mid) < ts:
            lo = mid + 1
        else:
            hi = mid
    return lo


def fetch(start, end):
    """Every Fomo trade of the blocks [start, end)."""
    rows, a, t_a = [], start, block_ts(start)
    while a < end:
        b = min(a + STEP, end)
        t_b = block_ts(b)
        span = {"fromBlock": hex(a), "toBlock": hex(b - 1)}
        logs = call("eth_getLogs", [{**span, "address": list(FOMO_CONTRACTS), "topics": [FOMO_TRANSFER_TOPIC]}])
        paid = {}
        for e in call("eth_getLogs", [{**span, "address": USDG, "topics": [TRANSFER, None, TO_EXECUTORS]}]):
            paid[e["transactionHash"]] = max(paid.get(e["transactionHash"], 0.0), int(e["data"], 16) / 1e6)
        trades = parse_fomo_logs(logs)
        set_sell_usd(trades, paid)
        for t in trades:
            ts = t_a + (t.block - a) * (t_b - t_a) / (b - a)
            rows.append({"block": t.block, "ts": round(ts, 1), "token": t.token.lower(), "side": int(t.side == "buy"),
                         "trader": t.trader.lower(), "usd": "" if t.usd is None else t.usd, "amount": str(t.amount or 0)})
        a, t_a = b, t_b
    return rows


def main():
    path = Path(sys.argv[1]) / "robinhood" / sys.argv[2] / "trades.csv.gz"
    day = datetime.strptime(sys.argv[2], "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp()
    with gzip.open(path, "rt", newline="") as f:
        old = list(csv.DictReader(f))
    head = int(call("eth_blockNumber", []), 16)
    if block_ts(head) < day + 86400:
        sys.exit("gün daha bitmedi")
    chain = fetch(first_block(day, head), first_block(day + 86400, head))
    out = merge(old, chain)
    have = {key(r) for r in chain}
    print(f"dosyada {len(old)} · zincirde {len(chain)} · dosyadakilerin zincirde bulunanı {sum(key(r) in have for r in old)}"
          f" · eklenen {len(out) - len(old)} (alım {sum(int(r['side']) for r in out) - sum(int(r['side']) for r in old)})")
    with gzip.open(path, "wt", newline="") as f:
        w = csv.DictWriter(f, COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(out)


if __name__ == "__main__":
    main()
