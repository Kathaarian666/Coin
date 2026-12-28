"""rhscanner/exam.py is a pure-Python port of the weekly exam's measure: every function must give the script's result."""
import math
import random
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import after5x  # noqa: E402
import exit_truth  # noqa: E402
import pool_depth  # noqa: E402
import scorecard  # noqa: E402

from rhscanner import exam  # noqa: E402


def _close(a, b):
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(_close(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(_close(x, y) for x, y in zip(a, b))
    if isinstance(a, (float, int, np.floating, np.integer)) and not isinstance(a, bool):
        if math.isnan(a) and math.isnan(b):
            return True
        return math.isclose(float(a), float(b), rel_tol=1e-12, abs_tol=1e-12)
    return a == b


def _trades(seed, n=400, crash=False, pump=False):
    rng = random.Random(seed)
    out, p, t, blk = [], 1e-9, 1000.0, 10_000
    for i in range(n):
        t += rng.uniform(1, 90)
        blk += int(rng.uniform(5, 900))
        p *= math.exp(rng.gauss(0.03 if pump else 0.0, 0.25))
        if crash and i > n // 2:
            p *= 0.9
        side = 1 if rng.random() < 0.7 else 0
        usd = rng.uniform(5, 200) if rng.random() > 0.03 else 0.0
        out.append((t, blk, side, usd, usd / p if usd else (int(rng.random() * 3) * 1e9)))
    return out


@pytest.mark.parametrize("seed,pump", [(1, False), (2, True), (3, True), (4, False), (5, True)])
def test_path_of_matches_scorecard(seed, pump):
    tr = _trades(seed, pump=pump)
    t_alert = tr[40][0]
    for delay in (10, 30):
        want = scorecard.path_of(np.array(tr, float), t_alert, delay)
        got = exam.path_of(tr, t_alert, delay)
        assert _close({k: (list(v) if isinstance(v, np.ndarray) else v) for k, v in want.items()}, got)


def test_net_fees_and_time_exit_match_scorecard():
    tr = _trades(7)
    t_alert = tr[30][0]
    p = scorecard.path_of(np.array(tr, float), t_alert, 10)
    q = exam.path_of(tr, t_alert, 10)
    for f in ({}, {"exit": (0.01, 0.02)}, {"exit": (np.nan, 0.02)}):
        assert _close(scorecard.fee_factors(p, f), exam.fee_factors(q, f))
    legs = [(0.5, 3e-9, 4000.0), (0.5, 1e-9, np.nan)]
    for depth_in in (None, np.nan, 2500.0):
        assert _close(scorecard.net(100.0, 3000.0, legs, 1e-9, 1.1e-9, depth_in),
                      exam.net(100.0, 3000.0, legs, 1e-9, 1.1e-9, depth_in))
    rng = random.Random(3)
    ev = []
    for i in range(300):
        b = q["ab"] - 2000 + i * 400
        ev.append((b, i, rng.choice(["0xp1", "0xp1", "v2:0xq", "curve"]), rng.uniform(1e-10, 5e-9), "trade"))
        if rng.random() < 0.02:
            ev.append((b, 10**9, "0xp1", 0.0, "pull"))
    ev.sort()
    for cut in (len(ev), 120, 40, 5):
        e = ev[:cut]
        assert _close(scorecard.time_exit(p, e), exam.time_exit(q, e))
        for hb in (e[len(e) // 2][0], e[-1][0]):
            a, b = after5x.Venue(e, hb), exam.Venue(e, hb)
            assert a.ok == b.ok
            if a.ok:
                for blk in (hb, hb + 5000, hb + 10**6):
                    assert a.value(blk) == b.value(blk)


def test_brakes_match_scorecard():
    rng = random.Random(5)
    closed = sorted((rng.uniform(0, 1000), rng.choice([-1.0, -0.9, -0.5, 0.2, 3.0])) for _ in range(200))
    for t in range(0, 1000, 37):
        assert scorecard.braked(closed, t, 20, 0.4) == exam.braked(closed, t, 20, 0.4)


def _word(v):
    return f"{v % (1 << 256):064x}"


def test_curve_fit_and_depths_match_pool_depth():
    rng = random.Random(11)
    # a constant-product curve: y0 eth, k
    y, k = 3e18, 3e18 * 1e27
    raw, blk = [], 100
    for i in range(80):
        blk += rng.randint(1, 50)
        buy = rng.random() < 0.65
        de = rng.uniform(1e15, 3e17)
        if buy:
            dt = k / y - k / (y + de)
            fee, tax = int(de * 0.01), int(de * 0.01)
            raw.append([blk, i, True, "0x" + _word(int(de) + fee + tax) + _word(int(dt)) + _word(fee) + _word(tax)])
            y += de
        else:
            de = min(de, y * 0.3)
            dt = k / (y - de) - k / y
            fee, tax = int(de * 0.01), int(de * 0.01)
            raw.append([blk, i, False, "0x" + _word(int(dt)) + _word(int(de) - fee - tax) + _word(fee) + _word(tax)])
            y -= de
    ev = {"curve": raw, "pools": {}}
    blocks = {"buy": raw[20][0], "exit": raw[70][0]}
    usd = {"buy": 1e-12, "exit": 2e-12}
    want, wfit = pool_depth.depths(ev, blocks, usd)
    got, gfit = exam.depths(ev, blocks, usd)
    assert _close(wfit, gfit) and _close(want, got)
    assert _close(pool_depth.fee_rates(raw, raw[50][0]), exam.fee_rates(raw, raw[50][0]))


def _v4_events(rng, n, start):
    evs, blk, sqrt_p = [], start, 2**96
    for i in range(n):
        blk += rng.randint(1, 30)
        if rng.random() < 0.3:
            evs.append([blk, i, "modify", "0x" + _word(-600) + _word(600) + _word(rng.choice([10**18, -(10**17), 5 * 10**17]))
                        + _word(0)])
        else:
            sqrt_p = int(sqrt_p * rng.uniform(0.9, 1.12))
            evs.append([blk, i, "swap", "0x" + _word(1) + _word(-1) + _word(sqrt_p) + _word(10**18) + _word(rng.randint(-50, 50))
                        + _word(3000)])
    return evs


def test_v4_depth_and_exit_truth_events_match():
    rng = random.Random(2)
    evs = _v4_events(rng, 200, 5000)
    pid = "0x" + "ab" * 32
    raw = {"curve": [], "pools": {pid: {"token_is_0": True, "born": 5000, "sqrt_p": 2**96, "tick": 0, "fee": 3000,
                                         "hooks": "0x" + "0" * 40, "events": evs}}}
    blocks = {"buy": evs[30][0], "5x": evs[90][0], "later": evs[120][0]}
    usd = {"buy": 1e-12, "5x": 5e-12, "later": 3e-12}
    assert _close(pool_depth.depths(raw, blocks, usd), exam.depths(raw, blocks, usd))
    # exit_truth.venue_prices's V4 part on the same logs
    lo = evs[25][0]
    logs = [{"blockNumber": hex(b), "logIndex": hex(li), "topics": [exit_truth.SWAP if k == "swap" else exit_truth.TOPIC_MODIFY_LIQUIDITY],
             "data": d} for b, li, k, d in evs]
    saved = (exit_truth.find_v23, exit_truth.find_pools, exit_truth.logs)
    try:
        exit_truth.find_v23 = lambda token: {}
        exit_truth.find_pools = lambda token, first, hi: {pid: (True, 5000)}
        exit_truth.logs = lambda a, b, topics, address: [x for x in logs if a <= int(x["blockNumber"], 16) <= b]
        want = exit_truth.venue_prices("0x" + "1" * 40, None, 5000, lo, evs[-1][0])
    finally:
        exit_truth.find_v23, exit_truth.find_pools, exit_truth.logs = saved
    assert want and _close(want, exam.venue_events(raw, 5000, lo))


def test_v2_v3_events_match_exit_truth():
    rng = random.Random(9)
    rows, raw2, r0, r1 = [], [], 10**24, 10**20
    for i in range(150):
        b = 1000 + i * 3
        if rng.random() < 0.05:
            r0, r1 = r0 // 10, r1 // 10  # liquidity out
        else:
            r0, r1 = int(r0 * rng.uniform(0.95, 1.05)), int(r1 * rng.uniform(0.95, 1.05))
        raw2.append({"blockNumber": hex(b), "logIndex": hex(1), "topics": [exit_truth.V2_SYNC], "data": "0x" + _word(r0) + _word(r1)})
        raw2.append({"blockNumber": hex(b), "logIndex": hex(2), "topics": [exit_truth.V2_SWAP], "data": "0x"})
    rows = sorted(x for x in map(exam.v23_event, raw2) if x)
    for is0 in (True, False):
        assert _close(exit_truth.v2_events(raw2, is0, 1100), exam.v2_events(rows, is0, 1100))
    raw3 = [{"blockNumber": hex(900), "logIndex": hex(0), "topics": [exit_truth.V3_INIT], "data": "0x" + _word(2**96) + _word(0)}]
    for i in range(100):
        b = 1000 + i * 5
        kind = rng.choice([exit_truth.V3_SWAP, exit_truth.V3_SWAP, exit_truth.V3_MINT, exit_truth.V3_BURN])
        t = ["0x" + "0" * 64, "0x" + _word(-600), "0x" + _word(600)]
        if kind == exit_truth.V3_SWAP:
            data = "0x" + _word(1) + _word(-1) + _word(int(2**96 * rng.uniform(0.5, 2))) + _word(10**18) + _word(3)
        elif kind == exit_truth.V3_MINT:
            data = "0x" + _word(0) + _word(10**18) + _word(1) + _word(1)
        else:
            data = "0x" + _word(4 * 10**17) + _word(1) + _word(1)
        raw3.append({"blockNumber": hex(b), "logIndex": hex(i), "topics": [kind] + t, "data": data})
    rows3 = sorted(x for x in map(exam.v23_event, raw3) if x)
    for is0 in (True, False):
        assert _close(exit_truth.v3_events(raw3, is0, 1200), exam.v3_events(rows3, is0, 1200, True))


def test_exit_truth_pool_set():
    p = lambda born: {"born": born, "events": []}  # noqa: E731
    pools = {"0x" + "1" * 64: p(5_000_000), "0x" + "2" * 64: p(4_950_000), "0x" + "3" * 64: p(4_700_000),
             "0x" + "4" * 64: p(4_940_000)}
    got = exam.exit_truth_pools(pools, 4_990_000)
    assert set(got) == {"0x" + "1" * 64, "0x" + "2" * 64, "0x" + "4" * 64}  # the newest older part only


def test_value_and_weeks_follow_the_karne():
    tr = _trades(3, pump=True)
    t_alert = tr[40][0]
    p = exam.path_of(tr, t_alert)
    p["ts"] = t_alert
    row = {"venue_buy": "0x" + "ab" * 32, "depth_buy": 4000.0, "fb_buy": 0.003, "fs_buy": 0.003}
    for m in ("5x", "later", "exit"):
        row.update({f"venue_{m}": "0x" + "ab" * 32, f"depth_{m}": 6000.0, f"fb_{m}": np.nan, f"fs_{m}": 0.003})
    ev = [(p["ab"] + 10, 1, "0x" + "ab" * 32, 1e-9, "trade"), (p["ab"] + 10**6, 1, "0x" + "ab" * 32, 2e-9, "trade")]
    res = exam.value(p, row, ev, 100.0, 3000.0)
    assert res != "missing" and res["5x"][0] > 0
    assert exam.value(p, row, ev, 100.0, 3000.0, ("honeypot", "yok", "yok")) is None
    zero = exam.value(p, row, ev, 100.0, 3000.0, ("ok", "honeypot", "honeypot"))
    assert zero["yan"][0] == 0.0
    rows = [{"ts": 100.0 + 3600 * i, "t_in": 110.0 + 3600 * i, "stake": 100.0,
             "res": {"yan": (50.0 if i % 2 else 300.0, 110.0 + 3600 * i + 1800)}} for i in range(30)]
    wk = exam.weeks(rows, 0.0, 10 * 86400)
    assert len(wk) == 1 and wk[0]["trades"] == 30 and wk[0]["profit"] == 15 * 200 - 15 * 50
