import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from robinhood_fill import merge  # noqa: E402


def row(block, trader="0xa", side=1, amount="5", ts="1.0"):
    return {"block": block, "ts": ts, "token": "0xT", "side": side, "trader": trader, "usd": "", "amount": amount}


def test_merge_adds_only_missing_rows_and_keeps_the_old_ones():
    old = [row("10", ts="100"), row("30")]  # csv: block is text
    chain = [row(10, trader="0xA", ts="101"), row(20), row(30), row(30, side=0)]
    out = merge(old, chain)
    assert [int(r["block"]) for r in out] == [10, 20, 30, 30]
    assert out[0]["ts"] == "100"  # the bot's row stays as it was
    assert merge(out, chain) == out
