"""The bot's picks as the karne's methods see them (rhscanner/picks.py), the model file from the exam and the live gate."""
import asyncio
import json
import sqlite3
import time

import pytest

from rhscanner import exam, live, model_update, paper, picks
from rhscanner.bot import ScannerApp
from rhscanner.config import Settings

V4 = "0x" + "ab" * 32


def _row(log, i, ts, back, stake25=None, pct=0.9, pons=0, venue=V4, ctrl="launchpad", sell="ok", mkt=None):
    res = {f"{exam.STAKE:g}": {"5x": [back, ts + 3600], "yan": [back, ts + 3600]}}
    if stake25 is not None:
        res["25"] = {"5x": [stake25, ts + 3600], "yan": [stake25, ts + 3600]}
    log.add(token=f"0x{i:040x}", ts=ts, score=0.5, pct=pct, pons=pons, ab=1, first_block=1, state="done", venue=venue,
            ctrl=ctrl, sell_buy=sell, sell5="yok", sell_sale="ok", mkt=mkt, hit=0, res=json.dumps({"normal": res, "kötümser": res}))


def test_each_method_takes_its_own_picks_and_stakes():
    log = picks.PickLog(sqlite3.connect(":memory:"))
    t = picks.ANCHOR + 3600
    _row(log, 1, t, 150.0, pct=0.97)                                    # V4, top 5 %
    _row(log, 2, t + 1, 150.0, pct=0.90)                                # V4, only top 15 %
    _row(log, 3, t + 2, 150.0, pct=0.97, venue="v2:0x1", ctrl=None)     # V2, top 5 %
    _row(log, 4, t + 3, 0.0, stake25=0.0, pct=0.97, ctrl="self")        # the contract's own liquidity
    _row(log, 5, t + 4, 150.0, pct=0.97, sell="honeypot")               # unsellable: nobody
    _row(log, 6, t + 5, 150.0, pct=0.97, pons=1, venue=None, ctrl=None, sell="yok")
    got = {k: [(int(x["token"], 16), x["stake"]) for x in log.results(k)] for k in picks.METHODS}
    assert got["ana"] == [(1, 100.0), (3, 100.0), (4, 100.0)]
    assert got["v2siz"] == [(1, 100.0), (4, 100.0)]
    assert got["aday1"] == [(1, 100.0), (2, 100.0), (4, 100.0)]
    assert got["aday2"] == got["aday2f"] == got["aday2ff"] == [(1, 100.0), (2, 100.0), (4, 25.0)]
    assert got["aday3"] == [(1, 100.0), (2, 100.0)]
    assert got["eski"] == [(1, 100.0), (3, 100.0), (4, 100.0), (6, 100.0)]
    assert log.weeks("aday2", t + 9 * 86400)[0]["profit"] == 50 + 50 - 25


def test_the_market_brake_reopens_through_skipped_picks_and_the_chain_brake_needs_a_known_rate():
    log = picks.PickLog(sqlite3.connect(":memory:"))
    t = picks.ANCHOR
    for i in range(20):  # 20 total losses in a row close the brake
        _row(log, i, t + i * 7200, 0.0)
    new = {"ts": t + 21 * 7200, "mkt": None, "pct": 0.9, "pons": 0, "sell_buy": "ok", "venue": V4, "ctrl": "launchpad"}
    assert log.blocked("aday2f", new) == "pazar freni" and log.blocked("aday2", new) is None
    for i in range(20, 33):  # skipped, but followed: 13 good results of the last 20 open it again
        _row(log, i, t + (i + 1) * 7200, 130.0)
    week = log.weeks("aday2f", t + 8 * 86400)[0]
    assert week["braked"] > 0 and week["picks"] == 33
    new["ts"] = t + 40 * 7200
    assert log.blocked("aday2f", new) is None
    assert log.blocked("aday2ff", {**new, "mkt": 0.41}) == "zincir geneli fren"
    assert log.blocked("aday2ff", {**new, "mkt": None}) is None  # unknown is not a brake (the alert says so)


def _tracker(monkeypatch, trades, state):
    async def buy_state(*a):
        if isinstance(state, Exception):
            raise state
        return state

    class Rpc:
        async def block_number(self):
            return 10**9
    monkeypatch.setattr(picks, "buy_state", buy_state)
    return picks.PickTracker(sqlite3.connect(":memory:"), Rpc(), "0x1", lambda token: trades, lambda t: None)


def test_a_pick_waits_for_its_last_sale_and_is_valued_once(monkeypatch):
    t0 = 1_790_000_000.0
    trades = [paper.Trade(t0 + 60 * i, 1000 + 600 * i, 1, f"w{i}", 20.0, 10**9) for i in range(200)]
    tr = _tracker(monkeypatch, trades, {"venue": V4, "ctrl": "launchpad", "sell_buy": "ok", "mkt": None})
    tr.log.add(token="0xa", ts=t0 + 240, pct=0.96, pons=0, ab=3400, first_block=1000, depth_est=None)
    seen = []

    async def result(rpc, pm, r, rows, p):
        seen.append(p["t5"])
        return {"state": "done", "hit": 0, "res": "{}"}
    monkeypatch.setattr(picks, "result", result)
    asyncio.run(tr.step(t0 + 245))
    assert tr.log.get("0xa")["state"] == "new"  # the exam buys 10 s after the alert
    asyncio.run(tr.step(t0 + 260))
    assert tr.log.get("0xa")["state"] == "bought"
    asyncio.run(tr.step(t0 + 240 + exam.HOLD))
    assert not seen
    asyncio.run(tr.step(t0 + 240 + exam.HOLD + 61))
    assert seen == [None] and tr.log.get("0xa")["state"] == "done"


def test_a_failed_pick_is_tried_again_and_given_up_after_a_day(monkeypatch):
    trades = [paper.Trade(100.0, 10, 1, "w", 20.0, 10**9)]
    tr = _tracker(monkeypatch, trades, RuntimeError("rpc"))
    tr.log.add(token="0xa", ts=100.0, pct=0.96, pons=0, ab=10, first_block=10)
    asyncio.run(tr.step(120.0))
    r = tr.log.get("0xa")
    assert r["state"] == "new" and r["tries"] == 1 and r["next_try"] == 180.0
    asyncio.run(tr.step(100.0 + picks.GIVE_UP + 60))
    assert tr.log.get("0xa")["state"] == "missing"


def test_picks_are_ranked_against_the_last_two_days_that_have_scores(tmp_path):
    app = ScannerApp(Settings(db_path=str(tmp_path / "r.db")))

    class M:
        bar, trained_until = 0.9, 5.0

        def score(self, f):
            return f["x"] / 100
    now = 20_000 * 86400 + 3600.0
    assert app.paper_log.rank(M(), 0.95, now) == (1.0, 0.9)  # nothing to rank against: the starting bar
    for i in range(100):  # three days ago and yesterday count; today and older days do not
        day = 19_997 if i < 50 else 19_999
        app.paper_log.add(f"0x{i}", day * 86400 + i, 0.0 if i < 50 else i / 100, None, False, None, {"x": i}, 0, None,
                          model=None if i < 50 else 5.0)  # the first half was scored by an older model
    app.paper_log.add("0xold", 19_990 * 86400, 0.99, None, False, None, {"x": 99}, 0, None, model=5.0)
    app.paper_log.add("0xnow", 20_000 * 86400 + 5, 0.99, None, False, None, {"x": 99}, 0, None, model=5.0)
    assert app.paper_log.rank(M(), 0.955, now)[0] == pytest.approx(0.96)
    assert app.paper_log.rank(M(), 0.94, now)[0] == pytest.approx(0.94)
    asyncio.run(app.rpc.close())


def _file(until, shift=0.0):
    data = json.loads(paper.MODEL_PATH.read_text())
    data["trained_until"] = until
    data["check"] = [[x, p + shift] for x, p in data["check"]]
    return data


class Http:
    def __init__(self, data, status=200):
        self.data, self.status = data, status

    async def get(self, url, timeout=None):
        http = self

        class R:
            status_code = http.status

            def raise_for_status(self):
                assert http.status == 200

            def json(self):
                if isinstance(http.data, Exception):
                    raise http.data
                return http.data
        return R()


def test_a_new_model_is_loaded_only_if_it_checks_out(tmp_path):
    app = ScannerApp(Settings(db_path=str(tmp_path / "m.db")))
    until = app.paper_model.trained_until
    assert len(app.paper_model.parts) == 10  # the karne's model: 10 seeds
    up, now = app.model_update, until + 86400

    def step(data, live_on=False, status=200, at=now):
        up.http = Http(data, status)
        return asyncio.run(up.step(app.paper_model, live_on, at))
    assert step(None, status=404) == (None, None)  # nothing published yet
    assert step(_file(until)) == (None, None)  # the same model
    model, text = step(_file(until + 7 * 86400, shift=1e-3))
    assert model is None and "kontrolden geçmedi" in text
    assert step(ValueError("not json"))[1] is None  # one alarm a day
    model, text = step(_file(until + 7 * 86400), live_on=True)
    assert model is None and "/model yukle" in text and up.waiting
    assert step(_file(until + 7 * 86400), live_on=True) == (None, None)  # said once
    model, text = step(_file(until + 7 * 86400))
    assert model.trained_until == until + 7 * 86400 and text is None and up.waiting is None
    assert model_update.load_newest(app.settings.db_path).trained_until == model.trained_until  # kept across restarts
    assert "günlük" in step(None, status=404, at=until + 12 * 86400)[1]  # no new model for too long
    up.url = ""  # renewal switched off: silent
    assert step(None, status=500, at=until + 20 * 86400) == (None, None)
    asyncio.run(app.rpc.close())


def test_a_broken_model_file_is_refused():
    for bad in ({}, [], {"features": ["x"]}, {**_file(1.0), "features": ["bilinmeyen"] * 20}, {**_file(1.0), "check": []}):
        with pytest.raises(ValueError):
            model_update.verified(bad)
    loop = _file(1.0)
    loop["models"][0]["trees"][0][0][3] = 0  # a node that points to itself
    with pytest.raises(ValueError):
        model_update.verified(loop)


def test_a_v2_coin_gets_the_transfer_test_before_a_real_alert(monkeypatch):
    refuse = set()

    async def find_pool(*a):
        return None

    async def find_v23(rpc, token):
        return {"v2:0x" + "2" * 40: ("0x" + "2" * 40, True, 0.003)}

    class Rpc:
        async def block_number(self):
            return 100

        async def eth_call(self, to, data, overrides=None, sender=None, block=None):
            if data.startswith("0x70a08231"):
                return hex(1000)
            if "0x" + data[34:74] in refuse:
                raise exam.RpcError("eth_call: execution reverted")
            return "0x"
    monkeypatch.setattr(live, "find_pool", find_pool)
    monkeypatch.setattr(exam, "find_v23", find_v23)
    gate = lambda: asyncio.run(live.sell_gate(Rpc(), "0x1", "0x" + "9" * 40, False, ["0x" + "7" * 40]))  # noqa: E731
    assert gate()[0] == "ok"
    refuse.add("0x" + "2" * 40)
    assert gate()[0] == "honeypot"


def test_a_candidate_method_announces_after_its_checks(tmp_path, monkeypatch):
    app = ScannerApp(Settings(db_path=str(tmp_path / "c.db")))
    sent = []

    async def send_live(token, *a, **k):
        sent.append((token, a[-2], a[-1]))
    app.send_live = send_live
    state = {"venue": V4, "ctrl": "self", "sell_buy": "ok", "mkt": None}

    async def buy_state(*a):
        return state

    async def head():
        return 10**9
    monkeypatch.setattr(picks, "buy_state", buy_state)
    app.rpc.block_number = head
    t = time.time() - 60

    def go(token):
        app.follower.coins[token] = paper.Coin(t, True, trades=[paper.Trade(t, 5, 1, "w", 20.0, 10**9)])
        app.picks.log.add(token=token, ts=t, pct=0.9, pons=0, ab=5, first_block=5)
        asyncio.run(app.pick_buy(token, t, 5, 1.0, {}, ["w"]))
    app.storage.set_state("live_method", "aday2ff")
    go("0xa")
    assert sent == []  # /canli is off
    app.storage.set_state("live_alerts", "1")
    go("0xb")
    assert sent[0][0] == "0xb" and sent[0][1][2] == V4 and "$25" in sent[0][2] and "bilinmiyor" in sent[0][2]
    app.storage.set_state("live_method", "aday3")
    go("0xc")  # the contract's own liquidity: candidate 3 does not take it
    app.storage.set_state("live_method", "ana")
    go("0xd")  # the main method is announced at once by score_moment, not here
    assert len(sent) == 1
    asyncio.run(app.rpc.close())
