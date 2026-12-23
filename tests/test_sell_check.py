"""Sell check of the standard exam (scripts/sell_check.py, PROJE.md §6 rule 11): the V2/V3 transfer test and the venue rule."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import sell_check as sc  # noqa: E402

V4 = "0x" + "ab" * 32
POOL = "0x" + "11" * 20


def fake_rpc(reverts_to=(), silent_to=()):
    def rpc(method, params, *a, **k):
        to = "0x" + params[0]["data"][34:74]
        if to in silent_to:
            raise RuntimeError("rpc failed: timed out")
        if to in reverts_to:
            raise RuntimeError("{'code': 3, 'message': 'execution reverted: Exceeds max tx'}")
        return "0x" + "00" * 31 + "01"
    return rpc


def test_transfer_probe(monkeypatch):
    h, t = "0x" + "22" * 20, "0x" + "33" * 20
    monkeypatch.setattr(sc.et, "rpc", fake_rpc())
    assert sc.transfer_probe(h, t, POOL, 10, 100) == "ok"
    monkeypatch.setattr(sc.et, "rpc", fake_rpc(reverts_to={POOL}))
    assert sc.transfer_probe(h, t, POOL, 10, 100) == "honeypot"  # cannot reach the pool
    monkeypatch.setattr(sc.et, "rpc", fake_rpc(reverts_to=set(sc.EXECUTORS)))
    assert sc.transfer_probe(h, t, POOL, 10, 100) == "honeypot"  # cannot reach any Fomo executor
    monkeypatch.setattr(sc.et, "rpc", fake_rpc(reverts_to={sc.EXECUTORS[0]}))
    assert sc.transfer_probe(h, t, None, 10, 100) == "ok"  # one executor is enough; unknown pool: executors only
    monkeypatch.setattr(sc.et, "rpc", fake_rpc(silent_to={POOL}))
    assert sc.transfer_probe(h, t, POOL, 10, 100) == "bilinmiyor"  # no answer is not a revert


def test_target_by_venue():
    keys = {V4: ("c0", "c1", 0, 60, "hook")}
    assert sc.target(V4, False, keys) == (keys[V4], None, True)  # the bot's simulation
    assert sc.target(V4, True, keys) == (keys[V4], None, True)
    assert sc.target("curve", True, keys) == (None, None, False)  # Pons: not checked, as the bot
    assert sc.target("v3:" + POOL, False, keys) == (None, POOL, True)
    assert sc.target("0x" + "cd" * 32, False, keys) == (None, sc.PM, True)  # V4 pool missing from the havuz files
    assert sc.target(None, False, keys) == (None, None, True)  # unknown venue: executors only
