"""Real alerts (rhscanner/live.py): trust score, reasons, follow-ups."""

import asyncio
import json
import time

from rhscanner import live, paper
from rhscanner.bot import ScannerApp
from rhscanner.config import Settings


def report(codes=(), hooks=None, dev=0.0, proxy=None):
    return {"findings": [{"code": c} for c in codes], "liquidity": {"hooks": hooks} if hooks else {},
            "launch": {"dev_pct": dev}, "contract": {"proxy_implementation": proxy}}


def test_trust_score_falls_with_the_measured_risks():
    clean = live.trust_score(live.trust_flags(report(), 3, True, 5000.0))
    risky = live.trust_score(live.trust_flags(report(("owned", "fn_trading"), live.ZERO, 12.0, "0xabc"), 0, False, 300.0))
    assert 0 <= risky < clean <= 100
    assert live.trust_flags(report(hooks=live.ZERO), 0, False, None)["hook_yok"] == 1


def test_reasons_name_the_criteria_that_lift_the_score():
    class M:
        features = ["a", "b"]
        medians = {"a": 0.0, "b": 0.0}

        def score(self, f):
            return 0.1 + 0.5 * f["a"] + 0.01 * f["b"]
    got = live.reasons(M(), {"a": 1.0, "b": 1.0}, n=1)
    assert got == [("a", "1")]


def test_5x_is_sent_once_on_two_buys_in_a_row_and_survives_a_restart(tmp_path):
    def make():
        app = ScannerApp(Settings(db_path=str(tmp_path / "l.db")))
        sent = []

        async def fake_send(text, reply_to=None):
            sent.append(text)
            return {}
        app.send = fake_send

        async def sym(token):
            return "TST"
        app.symbol = sym
        return app, sent

    app, sent = make()
    token = "0x" + "4" * 40
    t0 = time.time() - 600
    app.live_log.add(token, t0, 1e-6, 1, None, {}, "ok")
    app.live_watch[token] = [1e-6, False]

    async def feed(a, trades):
        for x in trades:
            a.watch_target(token, x)
        await asyncio.gather(*list(a.tasks))
    asyncio.run(feed(app, [paper.Trade(t0 + 60, 2, 1, "b", 20.0, 10 ** 7),  # 2x: no longer a message
                           paper.Trade(t0 + 61, 3, 1, "b", 50.0, 10 ** 7)]))  # one buy at 5x: not yet
    assert sent == []
    asyncio.run(app.rpc.close())
    app, sent = make()  # restarted: the watch comes back from live_log
    assert token in app.live_watch
    asyncio.run(feed(app, [paper.Trade(t0 + 62, 4, 1, "c", 51.0, 10 ** 7), paper.Trade(t0 + 63, 5, 1, "d", 52.0, 10 ** 7),
                           paper.Trade(t0 + 64, 6, 1, "e", 53.0, 10 ** 7)]))
    assert len(sent) == 1 and "5 katına" in sent[0] and "yarısını sat" in sent[0] and token not in app.live_watch
    assert app.live_log.get(token)["sent_2x"] == 1 and app.live_log.get(token)["t5"] == t0 + 63
    asyncio.run(app.live_step(t0 + 63 + paper.LATER10 - 5))  # side rule: the rest not yet
    assert len(sent) == 1
    asyncio.run(app.rpc.close())
    app, sent = make()  # restarted: the rest's message still comes
    asyncio.run(app.live_step(t0 + 63 + paper.LATER10 + 1))
    assert len(sent) == 1 and "kalanını şimdi sat" in sent[0]
    asyncio.run(app.live_step(time.time() + paper.HOLD5))  # the target came: no time-limit message later, rest once
    assert len(sent) == 1
    asyncio.run(app.rpc.close())


def test_time_limit_message_when_5x_does_not_come(tmp_path):
    app = ScannerApp(Settings(db_path=str(tmp_path / "t.db")))
    sent = []

    async def fake_send(text, reply_to=None):
        sent.append(text)
        return {}
    app.send = fake_send

    async def sym(token):
        return "TST"
    app.symbol = sym
    token = "0x" + "5" * 40
    now = time.time()
    app.live_log.add(token, now - 600, 1e-6, 1, None, {}, "ok")
    app.live_watch[token] = [1e-6, False]
    asyncio.run(app.live_step(now))
    assert sent == []  # still inside its 3 hours
    asyncio.run(app.live_step(now - 600 + paper.HOLD5 + 1))
    assert len(sent) == 1 and "3 saat doldu" in sent[0] and token not in app.live_watch
    asyncio.run(app.live_step(now - 600 + paper.HOLD5 + 120))
    assert len(sent) == 1  # once
    asyncio.run(app.rpc.close())


def _liq(block, delta):
    return {"blockNumber": hex(block), "data": "0x" + "00" * 64 + delta.to_bytes(32, "big", signed=True).hex() + "00" * 32}


def test_pull_step_net_liquidity():
    # a hook takes all liquidity out and puts it back in the same block: no pull
    logs = [_liq(10, 1000), _liq(11, -1000), _liq(11, 1000), _liq(12, -300)]
    net, peak, at = live.pull_step(logs, 0, 0, since=0)
    assert (net, peak, at) == (700, 1000, None)
    # later most of it leaves for good: pulled at that block, only once
    net, peak, at = live.pull_step([_liq(20, -600), _liq(21, -50)], net, peak, since=0)
    assert (net, peak, at) == (50, 1000, 20)
    # a pull before the alert block is not reported
    assert live.pull_step([_liq(5, 100), _liq(6, -90)], 0, 0, since=7)[2] is None


class _RiskRpc:
    """A V4 pool with the given hook (None: no pool) and the given owner() (None: no such function)."""

    def __init__(self, hook, owner):
        self.hook, self.owner = hook, owner

    async def block_number(self):
        return 10_000_000

    async def get_logs(self, lo, hi, topics, address=None, **k):
        if self.hook is None or topics[2] is None:  # the coin is currency0 in this pool
            return []
        data = "0x" + "00" * 64 + "00" * 12 + self.hook[2:]
        return [{"blockNumber": hex(9_000_000), "topics": [topics[0], "0x" + "ab" * 32, topics[2], "0x" + "00" * 32],
                 "data": data}]

    async def try_call_fn(self, to, sig, out, *a, **k):
        return None if self.owner is None else [self.owner]


def test_risk_check_no_hook_or_a_foreign_owner():
    named = next(iter(live.NAMED_HOOKS))
    launchpad = next(iter(live.LAUNCHPAD_OWNERS))
    token, pm = "0x" + "6" * 40, "0x" + "7" * 40
    check = lambda hook, owner: asyncio.run(live.risk_check(_RiskRpc(hook, owner), pm, token))
    assert check(live.ZERO, launchpad) is True  # a pool without a hook
    assert check(named, "0x" + "9" * 40) is True  # a developer owns the coin
    assert check(named, launchpad) is False  # the launchpad's hook and owner: a Pons coin after graduation
    assert check(None, launchpad) is False  # still on its launch curve
    assert check(named, live.ZERO) is False and check(named, None) is False  # renounced / no owner()


def test_old_risky_rows_keep_the_normal_time_limit(tmp_path):
    """The 15-minute limit for a risky pick was dropped (11 Nov, PROJE.md §4.16d), also for rows written before."""
    app = ScannerApp(Settings(db_path=str(tmp_path / "r.db")))
    sent = []

    async def fake_send(text, reply_to=None):
        sent.append(text)
        return {}
    app.send = fake_send

    async def sym(token):
        return "TST"
    app.symbol = sym
    token = "0x" + "8" * 40
    now = time.time()
    app.live_log.add(token, now - 60, 1e-6, 1, None, {}, "ok", 900)
    asyncio.run(app.live_step(now - 60 + 901))
    assert sent == []
    asyncio.run(app.live_step(now - 60 + paper.HOLD5 + 1))
    assert len(sent) == 1 and "3 saat doldu" in sent[0] and "hepsini sat" in sent[0]
    asyncio.run(app.rpc.close())


def test_only_non_pons_picks_are_announced(tmp_path, monkeypatch):
    """The main method (user 11 Nov, PROJE.md §4.16d): a Pons pick stays in the paper test but is not sent."""
    app = ScannerApp(Settings(db_path=str(tmp_path / "p.db")))
    app.storage.set_state("live_alerts", "1")
    sent_live = []

    async def fake_live(token, *a, **k):
        sent_live.append(token)
    app.send_live = fake_live

    class M:
        bar, features, medians, top_hit_rate = 0.0, [], {}, 0.5

        def score(self, f):
            return 1.0
    app.paper_model, app.paper_model_h = M(), None

    async def supply(*a, **k):
        return [10 ** 27]
    app.rpc.try_call_fn = supply

    async def block_timestamp(block):  # the Pons launch's real time
        return 1_000
    app.rpc.block_timestamp = block_timestamp
    monkeypatch.setattr(paper, "alert_features", lambda *a, **k: {"depth_usd": 5000.0, "fdv": 1.0})
    pons, other = "0x" + "a" * 40, "0x" + "b" * 40
    app.analyzer.launches.db.execute("INSERT INTO pons_launches (token, block, curve, launcher) VALUES (?, 1, 'c', 'l')",
                                     (pons,))
    for token in (pons, other):
        app.follower.coins[token] = paper.Coin(first_ts=0.0, eligible=True,
                                               trades=[paper.Trade(time.time(), 2, 1, "b", 20.0, 10 ** 7)],
                                               buyers=["b"])
        asyncio.run(app.score_moment(token, 0))
    assert sent_live == [other]
    assert app.paper_log.is_pons(pons) and not app.paper_log.is_pons(other)
    assert [r["pons"] for r in app.paper_log.alerts(0)] == [1, 0]
    asyncio.run(app.rpc.close())
