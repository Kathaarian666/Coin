"""The bot's picks followed and valued as the Thursday karne does it (rhscanner/exam.py), for every method the karne
tracks (user 28 Dec: the bot must be ready). Nothing is bought.

A coin scored at its 5th Fomo buyer becomes a pick when it is in the top 5 % of the last two days' scores, or in the top
15 % and not a Pons coin (the candidates' share). Each pick goes through two steps, both on blocks, so a restart or a
slow minute only delays them:
- 'new' -> 'bought': the state at the exam's buy (DELAY s after the alert): the venue it trades on, the sell check, who
  controls its V4 liquidity, the chain-wide rug rate then
- 'bought' -> 'done': once the last sale is over, the $ back of both rules for each stake, normal and pessimistic case
('missing' = no chain data after GIVE_UP.) Picks a method or its brake skips are followed all the same: the market brake
opens again only through their results.

METHODS are the karne's blocks (scripts/weekly_exam.sh). Which one /canli announces is /yontem, 'ana' unless the user
changes it: the candidates have not met their criterion yet (4 forward weeks without a losing one, PROJE.md §0).
"""

import asyncio
import json
import logging
import time

from . import exam

log = logging.getLogger(__name__)

ANCHOR = 1788999454.7559  # the karne's weeks start here: the first pick of picks_top5.parquet, 10 Sep 00:17 UTC
DEPTH_GUESS = 3100.0  # $: the karne picks' median estimate, for a pick without one (scorecard's med_depth)
SMALL_STAKE = 25.0
BRAKE = (20, 0.4)
MARKET_MAX = 0.4
GIVE_UP = 24 * 3600  # s after the alert
MARGIN_BLOCKS = 100
UNSELLABLE = ("honeypot", "vergi")
TOP_MAIN, TOP_WIDE = 0.05, 0.15

# top: share of the scores; pons: None = all picks; stake: by who controls the V4 liquidity (0 = not taken)
METHODS = {
    "ana": dict(name="Ana yöntem (Pons dışı, 5x'te yarısı)", top=TOP_MAIN, pons=False, rule="yan"),
    "aday1": dict(name="Aday 1 (sadece V4, en iyi %15)", top=TOP_WIDE, pons=False, rule="yan", v4=True),
    "aday2": dict(name="Aday 2 (kontratın likiditesine $25)", top=TOP_WIDE, pons=False, rule="yan", v4=True,
                  stake={"self": SMALL_STAKE}),
    "aday2f": dict(name="Aday 2 + pazar freni", top=TOP_WIDE, pons=False, rule="yan", v4=True,
                   stake={"self": SMALL_STAKE}, brake=BRAKE),
    "aday2ff": dict(name="Aday 2 + iki fren", top=TOP_WIDE, pons=False, rule="yan", v4=True,
                    stake={"self": SMALL_STAKE}, brake=BRAKE, market=MARKET_MAX),
    "aday3": dict(name="Aday 3 (kontratın likiditesi alınmaz)", top=TOP_WIDE, pons=False, rule="yan", v4=True,
                  stake={"self": 0.0}),
    "v2siz": dict(name="Ana yöntem, V2'siz", top=TOP_MAIN, pons=False, rule="yan", no_v2=True),
    "eski": dict(name="Eski yöntem (hepsi, 5x'te hepsi)", top=TOP_MAIN, pons=None, rule="5x"),
}

COLUMNS = ("token", "ts", "score", "pct", "pons", "ab", "first_block", "curve", "launch_block", "depth_est", "state",
           "venue", "ctrl", "sell_buy", "sell5", "sell_sale", "mkt", "hit", "res", "tries", "next_try")


def is_pick(pct: float, pons: bool) -> bool:
    return pct >= 1 - (TOP_MAIN if pons else TOP_WIDE)


def stake_of(m: dict, r: dict) -> float:
    """The method's stake for a pick past its buy step; 0 = the method does not take it (its brakes apart)."""
    if r["pct"] < 1 - m["top"] or (m["pons"] is not None and bool(r["pons"]) != m["pons"]):
        return 0.0
    if r["sell_buy"] in UNSELLABLE:
        return 0.0
    if m.get("v4") and not exam.is_v4(r["venue"]):
        return 0.0
    if m.get("no_v2") and str(r["venue"]).startswith("v2:"):
        return 0.0
    return m.get("stake", {}).get(r["ctrl"], exam.STAKE)


class PickLog:
    def __init__(self, db):
        self.db = db
        db.execute("""CREATE TABLE IF NOT EXISTS exam_picks (token TEXT PRIMARY KEY, ts REAL NOT NULL, score REAL,
                      pct REAL NOT NULL, pons INTEGER NOT NULL, ab INTEGER, first_block INTEGER, curve TEXT,
                      launch_block INTEGER, depth_est REAL, state TEXT NOT NULL DEFAULT 'new', venue TEXT, ctrl TEXT,
                      sell_buy TEXT, sell5 TEXT, sell_sale TEXT, mkt REAL, hit INTEGER, res TEXT,
                      tries INTEGER NOT NULL DEFAULT 0, next_try REAL NOT NULL DEFAULT 0)""")
        db.commit()

    def add(self, **f):
        self.db.execute(f"INSERT OR IGNORE INTO exam_picks ({', '.join(f)}) VALUES ({', '.join('?' * len(f))})",
                        tuple(f.values()))
        self.db.commit()

    def mark(self, token: str, **f):
        self.db.execute(f"UPDATE exam_picks SET {', '.join(k + ' = ?' for k in f)} WHERE token = ?",
                        (*f.values(), token))
        self.db.commit()

    def rows(self, where: str = "1", args: tuple = ()) -> list[dict]:
        got = self.db.execute(f"SELECT {', '.join(COLUMNS)} FROM exam_picks WHERE {where} ORDER BY ts, token", args)
        return [dict(zip(COLUMNS, r)) for r in got.fetchall()]

    def get(self, token: str) -> dict | None:
        got = self.rows("token = ?", (token,))
        return got[0] if got else None

    def results(self, key: str, case: str = "normal") -> list[dict]:
        """A method's valued picks as exam.weeks wants them, skipped by a brake or not."""
        m, out = METHODS[key], []
        for r in self.rows("state = 'done'"):
            stake = stake_of(m, r)
            res = json.loads(r["res"])[case].get(f"{stake:g}") if stake else None
            if res:
                out.append({"token": r["token"], "ts": r["ts"], "t_in": r["ts"] + (exam.DELAY if case == "normal" else
                            exam.PESSIMISTIC[0]), "stake": stake, "res": res, "hit": bool(r["hit"]),
                            "mkt": "market" in m and r["mkt"] is not None and r["mkt"] >= m["market"]})
        return out

    def weeks(self, key: str, now: float, case: str = "normal") -> list[dict]:
        m = METHODS[key]
        return exam.weeks(self.results(key, case), ANCHOR, now, m["rule"], m.get("brake"))

    def blocked(self, key: str, r: dict) -> str | None:
        """Why the method's brakes stop a pick at its buy (None = they do not)."""
        m = METHODS[key]
        if "brake" in m:
            closed = sorted((x["res"][m["rule"]][1], (x["res"][m["rule"]][0] - x["stake"]) / x["stake"])
                            for x in self.results(key))
            if exam.braked(closed, r["ts"] + exam.DELAY, *m["brake"]):
                return "pazar freni"
        if "market" in m and r["mkt"] is not None and r["mkt"] >= m["market"]:
            return "zincir geneli fren"
        return None


def as_rows(trades) -> list[tuple]:
    """paper.Trade -> the tuples of exam.py, in time order (stable, as the exam's ORDER BY ts)."""
    return sorted(((x.ts, x.block, x.side, x.usd, x.amount, x.trader) for x in trades), key=lambda x: x[0])


async def buy_state(rpc, pm: str, r: dict, tr: list[tuple], rate) -> dict:
    """What the exam knows at the buy: {venue, ctrl, sell_buy, mkt}. A Pons pick is not checked (its template cannot
    block sells) and no method asks more of it. rate(t) = the chain-wide rug rate (chainwatch)."""
    out = {"venue": None, "ctrl": None, "sell_buy": "yok", "mkt": rate(r["ts"] + exam.DELAY)}
    if r["pons"]:
        return out
    blk = r["ab"] + int(exam.DELAY * exam.BPS)
    raw = await exam.fetch(rpc, pm, r["token"], None, None, r["first_block"], blk)
    venue = exam.depths(raw, {"buy": blk}, {"buy": exam.usd_at(tr, blk)})[0]["buy"][0]
    holders, bb, _ = exam.holders_before(tr, r["ts"] + exam.DELAY)
    out["venue"] = venue
    out["sell_buy"] = await exam.sell_check(rpc, pm, r["token"], exam.sell_target(venue, False, raw["pools"], pm),
                                            holders, bb, lambda bal: max(1, bal // 10))
    if exam.is_v4(venue):
        out["ctrl"] = await exam.lp_control(rpc, pm, r["token"], venue, raw["pools"][venue]["born"], r["ab"])
    return out


def last_block(r: dict, p: dict) -> int:
    """The chain is read up to here for a pick's result. The exam reads NEED blocks for every pick; that only matters
    for a coin that can leave its launch curve after the 5x (exam.Venue.moved)."""
    if r["pons"] and p["t5"] is not None:
        return r["ab"] + exam.NEED
    return max(exam.moments(p).values()) + MARGIN_BLOCKS


async def result(rpc, pm: str, r: dict, tr: list[tuple], p: dict) -> dict:
    """The pick's outcome (its last sale is over): {state, hit, sell5, sell_sale, res}. res: {case: {stake: {rule:
    [$ back, sale time]}}}."""
    stakes = [exam.STAKE] + ([SMALL_STAKE] if r["ctrl"] == "self" else [])
    if r["sell_buy"] in UNSELLABLE:  # never traded by any method
        return {"state": "done", "hit": int(p["t5"] is not None), "res": json.dumps({"normal": {}, "kötümser": {}})}
    raw = await exam.fetch(rpc, pm, r["token"], r["curve"], r["launch_block"], r["first_block"], last_block(r, p))
    # the curve fit of a busy coin takes seconds: not in the event loop
    row, _ = await asyncio.to_thread(exam.measure, raw, tr, p)
    ev = exam.venue_events(raw, r["first_block"], r["ab"])
    s5 = sale = "yok"
    if not r["pons"]:
        holders, _, p_in = exam.holders_before(tr, r["ts"] + exam.DELAY)
        target = exam.sell_target(r["venue"], False, raw["pools"], pm)
        ours = int(0.98 * stakes[-1] / p_in)
        at = exam.moments(p)
        if p["t5"] is not None:
            s5 = await exam.sell_check(rpc, pm, r["token"], target, holders, at["5x"], lambda bal: min(bal, ours // 2))
            sale = await exam.sell_check(rpc, pm, r["token"], target, holders, at["later"], lambda bal: min(bal, ours // 2))
        else:
            sale = await exam.sell_check(rpc, pm, r["token"], target, holders, at["exit"], lambda bal: min(bal, ours))
    late, scale = exam.PESSIMISTIC
    depth = r["depth_est"] if exam.finite(r["depth_est"]) and r["depth_est"] > 0 else DEPTH_GUESS
    res = {}
    for case, path, sc in (("normal", p, 1.0), ("kötümser", {**exam.path_of(tr, r["ts"], late), "ts": r["ts"]}, scale)):
        res[case] = {f"{st:g}": exam.value(path, row, ev, st, depth, (r["sell_buy"], s5, sale), sc) for st in stakes}
    return {"state": "done", "hit": int(p["t5"] is not None), "sell5": s5, "sell_sale": sale, "res": json.dumps(res)}


class PickTracker:
    """Moves the picks through their two steps. trades(token) = the coin's Fomo trades (None = no longer kept)."""

    def __init__(self, db, rpc, pm: str, trades, rate):
        self.log, self.rpc, self.pm, self.trades, self.rate = PickLog(db), rpc, pm, trades, rate
        self.busy: set[str] = set()

    async def buy(self, token: str, now: float) -> dict | None:
        """The buy step of a new pick; its row once it is through (None: not yet, done before, or failed)."""
        r = self.log.get(token)
        tr = self.trades(token)
        if r is None or r["state"] != "new" or token in self.busy or now < max(r["ts"] + exam.DELAY + 1, r["next_try"]):
            return None
        self.busy.add(token)
        try:
            if tr is None:
                self.log.mark(token, state="missing")
                return None
            if await self.rpc.block_number() < r["ab"] + int(exam.DELAY * exam.BPS):
                return None  # the exam's buy block is not there yet
            self.log.mark(token, state="bought", tries=0, next_try=0,
                          **await buy_state(self.rpc, self.pm, r, as_rows(tr), self.rate))
            return self.log.get(token)
        except Exception as exc:  # noqa: BLE001 (tried again; one bad coin must not stop the others)
            self._failed(r, now, exc)
            return None
        finally:
            self.busy.discard(token)

    async def settle(self, token: str, now: float) -> bool:
        r, tr = self.log.get(token), self.trades(token)
        if r is None or r["state"] != "bought" or token in self.busy or now < r["next_try"]:
            return False
        self.busy.add(token)
        try:
            if tr is None:
                self.log.mark(token, state="missing")
                return False
            rows = as_rows(tr)
            p = {**exam.path_of(rows, r["ts"]), "ts": r["ts"]}
            over = p["t5"] + exam.LATER if p["t5"] is not None else r["ts"] + exam.HOLD
            if now < over + 60 or await self.rpc.block_number() < last_block(r, p):
                return False
            self.log.mark(token, tries=0, next_try=0, **await result(self.rpc, self.pm, r, rows, p))
            return True
        except Exception as exc:  # noqa: BLE001
            self._failed(r, now, exc)
            return False
        finally:
            self.busy.discard(token)

    def _failed(self, r: dict, now: float, exc: Exception):
        gone = now - r["ts"] > GIVE_UP
        log.warning("pick %s (%s) failed%s: %s", r["token"], r["state"], ", given up" if gone else "", exc)
        self.log.mark(r["token"], tries=r["tries"] + 1, next_try=now + min(3600, 60 * 2 ** r["tries"]),
                      **({"state": "missing"} if gone else {}))

    async def step(self, now: float | None = None):
        """The minute loop: every pick whose next step is due."""
        for r in self.log.rows("state IN ('new', 'bought')"):
            t = now or time.time()
            await (self.buy(r["token"], t) if r["state"] == "new" else self.settle(r["token"], t))
