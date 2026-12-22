"""V2 / V3 pools and the main-venue rule of the standard exam (PROJE.md §4.16e)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import exit_truth as et  # noqa: E402
import pool_depth as pd_  # noqa: E402
import scorecard  # noqa: E402
from after5x import Venue, main_venue  # noqa: E402


def log(b, li, topic, *words, topics=()):
    return {"blockNumber": hex(b), "logIndex": hex(li), "topics": [topic, *topics],
            "data": "0x" + "".join(f"{w % (1 << 256):064x}" for w in words)}


def exit_case(**kw):
    return dict(dict(eb=1000, last_fomo=500, p_fomo=2.0), **kw)


def test_event_topics():
    assert et.V2_SYNC.startswith("0x1c411e9a") and et.V2_SWAP.startswith("0xd78ad95f")
    assert et.V3_SWAP.startswith("0xc42079f9") and et.V3_INIT.startswith("0x98636036")


def test_v2_pull_is_seen_and_a_dump_is_not():
    raw = [log(10, 0, et.V2_SYNC, 1000, 100), log(10, 1, et.V2_SWAP, 1, 0, 0, 1),
           log(20, 0, et.V2_SYNC, 10000, 10), log(20, 1, et.V2_SWAP, 1, 0, 0, 1)]  # price / 100, same k
    ev = et.v2_events(raw, True, 0)
    assert [x[3] for x in ev] == ["trade", "trade"] and abs(ev[0][2] / ev[1][2] - 100) < 1e-9
    ev = et.v2_events(raw + [log(30, 0, et.V2_SYNC, 10, 1)], True, 0)
    assert ev[-1] == (30, 10**9, 0.0, "pull")
    assert et.v2_events(raw[:2], False, 0)[0][2] == 10


def test_v3_pull_needs_the_pools_birth():
    pos = ("0x" + "0" * 64, "0x" + "0" * 64, "0x" + "0" * 64)
    raw = [log(5, 1, et.V3_MINT, 0, 100, 1, 1, topics=pos), log(8, 0, et.V3_SWAP, 1, 1, 2 * 2**96, 100, 0),
           log(9, 0, et.V3_BURN, 95, 1, 1, topics=pos)]
    assert [x[3] for x in et.v3_events(raw, True, 0)] == ["trade"]
    ev = et.v3_events([log(5, 0, et.V3_INIT, 2**96, 0)] + raw, True, 0)
    assert [x[3] for x in ev] == ["trade", "pull"] and ev[0][2] == 4


def test_side_pool_does_not_zero_the_position():
    main = [(b, 0, "main", 1.0 + b / 1000, "trade") for b in range(100, 900, 100)]
    for ev in (main + [(950, 0, "side", 9.0, "trade")], sorted(main + [(500, 5, "side", 9.0, "trade")])):
        assert main_venue(ev) == "main"
        assert abs(scorecard.time_exit(exit_case(), ev)[0] - 2.0 * 1.8 / 1.5) < 1e-9
        assert Venue(ev, 600).value(1000)[0] > 1
    assert scorecard.time_exit(exit_case(), main + [(960, 10**9, "main", 0.0, "pull")])[0] == 0.0
    assert scorecard.time_exit(exit_case(), main + [(960, 10**9, "side", 0.0, "pull")])[0] > 0


def test_graduation_after_the_last_fomo_trade_stays_unknown():
    ev = [(100, 0, "curve", 1.0, "trade"), (700, 0, "pool", 3.0, "trade")]
    assert scorecard.time_exit(exit_case(), ev)[0] == 0.0
    assert scorecard.time_exit(exit_case(last_fomo=800), ev)[0] == 2.0


def test_time_exit_reads_the_pool_from_the_alert():
    """A crash in the last trades: the pool's own move since the alert, not the stale Fomo median (§4.16f)."""
    ev = [(90, 0, "main", 1.0, "trade"), (400, 0, "main", 1.2, "trade"), (900, 0, "main", 0.014, "trade")]
    got = scorecard.time_exit(exit_case(ab=100, pa=1.0, last_fomo=950, p_fomo=0.9), ev)
    assert got[1] and abs(got[0] - 0.014) < 1e-12
    assert not scorecard.time_exit(exit_case(ab=50, pa=1.0), ev)[1]  # no pool trade at the alert: the old reading


def test_depth_of_a_v2_pair_and_v3_pool():
    raw = [log(10, 0, et.V2_SYNC, 1000, 100), log(10, 1, et.V2_SWAP, 1, 0, 0, 1), log(30, 0, et.V2_SYNC, 5, 1)]
    ev = {"curve": [], "pools": {"v2:a": dict(token_is_0=True, sqrt_p=0, tick=0, fee=3000,
                                              events=[pd_.v23_event(e) for e in raw])}}
    res, _ = pd_.depths(ev, {"buy": 20, "exit": 40}, {"buy": 2.0, "exit": 2.0})
    assert res["buy"] == ("v2:a", 2000.0, 0.003, 0.003) and res["exit"][1] == 10.0
    pos = ("0x" + "0" * 64, "0x" + f"{-10 % (1 << 256):064x}", "0x" + f"{10:064x}")
    raw = [log(8, 0, et.V3_SWAP, 1, 1, 2**96, 100, 0), log(9, 0, et.V3_BURN, 60, 1, 1, topics=pos)]
    ev["pools"] = {"v3:b": dict(token_is_0=True, sqrt_p=0, tick=0, fee=10000, events=[pd_.v23_event(e) for e in raw])}
    res, _ = pd_.depths(ev, {"buy": 8, "exit": 9}, {"buy": 1.0, "exit": 1.0})
    assert np.isclose(res["buy"][1], 100) and np.isclose(res["exit"][1], 40)


def test_only_v4_venue():
    """--only-v4 (PROJE.md §4.16f) keeps V4 pool ids only: not V2 / V3 / the Pons curve / an unmeasured buy."""
    assert scorecard.is_v4("0x" + "ab" * 32)
    for v in ("v2:0x" + "1" * 40, "v3:0x" + "1" * 40, "curve", None, float("nan"), "0x" + "1" * 40):
        assert not scorecard.is_v4(v)


def test_ctrl_stake_and_classes():
    """--ctrl-stake parsing and lp_control.classify (PROJE.md §4.16f)."""
    import lp_control as lc
    assert scorecard.parse_ctrl_stake("self=25, pm_adder=0") == {"self": 25.0, "pm_adder": 0.0}
    assert scorecard.parse_ctrl_stake("") == {}
    coin, w1, w2 = "0x" + "a" * 40, "0x" + "1" * 40, "0x" + "2" * 40
    assert lc.classify(coin.upper().replace("0X", "0x"), coin, w1, None) == "self"
    assert lc.classify(coin, lc.POSITION_MANAGER, w1, w1) == "pm_adder"
    assert lc.classify(coin, lc.POSITION_MANAGER, w1, w2) == "pm_other"
    assert lc.classify(coin, lc.POSITION_MANAGER, w1, "0x" + "0" * 36 + "dead") == "pm_burned"
    assert lc.classify(coin, lc.POSITION_MANAGER, w1, None) == "unknown"
    assert lc.classify(coin, w2, w1, None) == "launchpad"
    assert lc.classify(coin, None, None, None) == "unknown"


def test_market_brake():
    """--brake: no buy while >= share of the last n sold picks lost >= 80 % (PROJE.md §4.16f)."""
    closed = [(1, -1.0), (2, -0.9), (3, 0.5), (4, 2.0), (10, -1.0)]
    assert scorecard.braked(closed, 4, 4, 0.5)          # 2 of the last 4 sold lost >= 80 %
    assert not scorecard.braked(closed, 4, 4, 0.6)
    assert not scorecard.braked(closed, 2, 4, 0.5)      # fewer than 4 sold yet
    assert not scorecard.braked(closed, 9, 2, 0.5)      # the sale at t=10 is not known at t=9
    assert scorecard.braked(closed, 10, 2, 0.5)


def test_v4_chain_decode_and_summary():
    """scripts/v4_chain.py: log decoding and the per-pool drain (PROJE.md §4.16f)."""
    import pandas as pd
    import v4_chain as vc
    w = lambda v: format(v % (1 << 256), "064x")  # noqa: E731
    e = {"blockNumber": "0x10", "logIndex": "0x1", "transactionHash": "0xAB",
         "topics": ["0x0", "0x" + "11" * 32, "0x" + "0" * 24 + "22" * 20],
         "data": "0x" + w(-120) + w(120) + w(-5) + w(7)}
    m = vc.decode_ml(e)
    assert (m["block"], m["tl"], m["tu"], m["dl"], m["sender"]) == (16, -120, 120, -5.0, "0x" + "22" * 20)
    init = pd.DataFrame({"pool": ["a", "b"], "block": [1, 1]})
    ml = pd.DataFrame({"pool": ["a"] * 3 + ["b"], "block": [2, 3, 4, 2], "li": [0, 0, 0, 0],
                       "sender": ["x", "x", "y", "z"], "dl": [100.0, 50.0, -140.0, 10.0]})
    s = vc.summarize(init, ml, lambda b: b * 1.0).set_index("pool")
    assert s.loc["a", "l_peak"] == 150 and s.loc["a", "drain_block"] == 4 and s.loc["a", "n_remove"] == 1
    assert pd.isna(s.loc["b", "drain_block"])
    assert s.loc["a", "drain3h_block"] == 4
    # drained at 3, refilled bigger much later: the all-time drain moves, the 3 h one stays (no later information)
    ml2 = pd.DataFrame({"pool": ["a"] * 4, "block": [2, 3, 10**9, 10**9 + 1], "li": [0] * 4, "sender": ["x"] * 4,
                        "dl": [100.0, -95.0, 1000.0, -1000.0]})
    s2 = vc.summarize(init[init.pool == "a"], ml2, lambda b: b * 1.0).set_index("pool")
    assert s2.loc["a", "drain3h_block"] == 3 and s2.loc["a", "drain_block"] == 10**9 + 1


def test_market_rug_rate():
    """--market-rug: share of pools drained within 3 h, only outcomes known by t (PROJE.md §4.16f)."""
    import pandas as pd
    h = 3600
    pools = pd.DataFrame({"first_add_ts": [0, 0, 0, 0, None], "drain3h_ts": [h, 5 * h, None, 2 * h, None],
                          "l_peak": [1.0, 1.0, 1.0, 0.0, 1.0]})
    m = scorecard.market_rug(pools)  # no-liquidity and never-funded pools left out
    assert len(m) == 3
    assert scorecard.market_rug_rate(m, 2 * h, min_n=1) == 1.0          # only the pool drained at 1 h is known
    assert abs(scorecard.market_rug_rate(m, 3 * h, min_n=1) - 1 / 3) < 1e-9
    assert pd.isna(scorecard.market_rug_rate(m, 3 * h, min_n=20))
