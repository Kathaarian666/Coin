"""Telegram bot: pushes a safety report for tokens rising on Fomo and answers /check requests."""

import asyncio
import json
import logging
import math
import time
from dataclasses import dataclass
from html import escape

import httpx
from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import Application, CommandHandler, ContextTypes

from .analyzer import Analyzer
from .checks.wash import fomo_churn
from .config import Settings
from .fomo import FomoTrade, FomoTracker, FomoWatcher
from .hooks import REGISTRY
from . import live
from .live import LiveLog
from .report import (format_5x, format_karne, format_liquidity_warning, format_live_alert, format_paper, format_paper_5x,
                     format_paper_alert, format_report, format_rest, format_safety, format_time_up)
from . import safety
from .rpc import RpcClient
from . import exam, model_update, paper, picks
from .chainwatch import ChainWatch
from . import watchdog
from .paper import Book, Follower, Model, PaperLog, Trade
from .sources import Blockscout, DexScreener
from .storage import Storage

log = logging.getLogger(__name__)

HELP = (
    "🤖 <b>Robinhood Chain · Fomo Token Tarayıcı</b>\n\n"
    "Fomo kullanıcılarının Robinhood Chain'de aldığı coinleri canlı izler. Bir coini kısa sürede "
    "yeterince farklı kişi alınca güvenlik taraması yapıp sonucu gönderir.\n\n"
    "/trend — şu an Fomo'da en çok alınan coinler\n"
    "/check &lt;adres&gt; — bir token'ı hemen analiz et\n"
    "/minskor &lt;0-100&gt; — bu güven skorunun altındakiler için bildirim gönderme\n"
    "/minalici &lt;sayı&gt; — bildirim için gereken farklı Fomo alıcısı sayısı\n"
    "/minhacim &lt;$&gt; — bildirim için gereken en az Fomo alım hacmi\n"
    "/durdur — otomatik bildirimleri durdur\n"
    "/devam — otomatik bildirimleri aç\n"
    "/durum — tarayıcı durumu\n"
    "/karne [yöntem] — kâğıt test: modelin seçtiği coinler, Perşembe karnesinin ölçüsüyle (para harcanmaz)\n"
    "/yontem [ad] — gerçek bildirimlerin yöntemi (varsayılan ana yöntem; adaylar kapalı)\n"
    "/model [yukle] — kullanılan model ve bekleyen yenisi\n"
    "/kagitbildirim ac|kapat — kâğıt testin seçtiği her coin için mesaj (varsayılan kapalı)\n"
    "/canli ac|kapat — gerçek bildirim: seçilen coin (satılamayanlar elenir) + güven raporu + 2x / likidite "
    "haberleri (varsayılan kapalı)\n"
)


@dataclass
class Job:
    token: str
    from_fomo: bool = False


class ScannerApp:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.storage = Storage(settings.db_path)
        self.http = httpx.AsyncClient(timeout=20)
        self.rpc = RpcClient(settings.rpc_url, settings.rpc_max_rps, fallback_urls=settings.rpc_fallback_urls)
        self.analyzer = Analyzer(
            self.rpc,
            settings,
            Blockscout(settings.blockscout_url, self.http),
            DexScreener(self.http) if settings.use_dexscreener else None,
            self.storage,
        )
        self.tracker = FomoTracker()
        # paper test (PROJE.md §2 step 4/5): new coins scored at the 5th Fomo buyer, top paper.TOP get a virtual trade
        # the karne's model: the installed one, or the weekly exam's newer one (model_update.py)
        self.paper_model = model_update.load_newest(settings.db_path)
        self.model_update = model_update.ModelUpdate(self.http, settings.model_url, self.storage, settings.db_path)
        self.paper_log = PaperLog(self.storage.db)
        # the same with the holder criteria (PROJE.md §4.6), side by side: own scores, bar and virtual trades
        self.paper_model_h = Model.load(paper.MODEL_H_PATH)
        self.paper_log_h = PaperLog(self.storage.db, "paper_log_h")
        launches = self.analyzer.launches
        if launches is not None and launches.count():  # picks from before 11 Nov get their Pons mark
            for plog in (self.paper_log, self.paper_log_h):
                plog.fill_pons(launches)
        self.paper5_hits: list[tuple[str, float]] = []  # (token, seconds after the alert) to announce
        self.book = Book(self.storage.db)
        self.live_log = LiveLog(self.storage.db)
        known, since = self.paper_log.known()
        self.follower = Follower(known, since, on_new=self.paper_log.remember, db=self.storage.db)
        # the picks valued as the Thursday karne does, for the main method and its candidates (PROJE.md §4.16i)
        self.chain_watch = ChainWatch(self.storage.db)
        self.picks = picks.PickTracker(self.storage.db, self.rpc, settings.v4_pool_manager, self.pick_trades,
                                       self.chain_watch.rate)
        # the 5x rule for sent alerts: token -> [alert price, last buy was at the target] (PROJE.md §0 B1)
        self.live_watch = {r["token"]: [r["p_alert"], False] for r in self.live_log.open(time.time())
                           if not r["sent_2x"] and not r["sent_end"]}
        # every Fomo trade the bot sees, for the research archive (nightly export, PROJE.md §0 D8)
        self.storage.db.executescript("""CREATE TABLE IF NOT EXISTS fomo_log (block INTEGER, ts REAL, token TEXT,
                                         side INTEGER, trader TEXT, usd REAL, amount TEXT);
                                         CREATE UNIQUE INDEX IF NOT EXISTS fomo_log_key
                                         ON fomo_log (block, token, trader, side, amount);""")
        self.symbols: dict[str, str] = {}
        self.watchdog = watchdog.Watchdog(time.time())  # alarm when no Fomo trade comes (the bot went blind)
        self.queue: asyncio.Queue[Job] = asyncio.Queue()
        self.tasks: list[asyncio.Task] = []
        self.app: Application | None = None

    # --- settings kept in the database so they survive restarts ---
    @property
    def min_score(self) -> int:
        return int(self.storage.get_state("min_score", str(self.settings.min_score_alert)))

    @property
    def min_buyers(self) -> int:
        return int(self.storage.get_state("min_buyers", str(self.settings.fomo_min_buyers)))

    @property
    def min_buy_usd(self) -> float:
        return float(self.storage.get_state("min_buy_usd", str(self.settings.fomo_min_buy_usd)))

    @property
    def alerts_on(self) -> bool:
        return self.storage.get_state("alerts_on", "1") == "1"

    @property
    def fomo_window(self) -> float:
        return self.settings.fomo_window_min * 60

    def _authorized(self, update: Update) -> bool:
        chat = update.effective_chat
        return bool(chat) and chat.id in self.settings.telegram_chat_ids

    # --- sources ---
    async def on_fomo_trades(self, trades: list[FomoTrade], warmup: bool = False):
        self.watchdog.seen(time.time())
        top_block = max(t.block for t in trades)
        self.storage.db.executemany(
            "INSERT OR IGNORE INTO fomo_log VALUES (?, ?, ?, ?, ?, ?, ?)",
            [(t.block, t.timestamp - (top_block - t.block) / paper.BLOCKS_PER_S, t.token.lower(), int(t.side == "buy"),
              t.trader.lower(), t.usd, str(t.amount or 0)) for t in trades])
        self.storage.db.commit()
        if self.paper_model:
            # one block timestamp per poll: spread the batch back over its blocks (~10 a second)
            top = max(t.block for t in trades)
            moments = []
            for t in sorted(trades, key=lambda x: x.block):
                ts = t.timestamp - (top - t.block) / paper.BLOCKS_PER_S
                trade = Trade(ts, t.block, int(t.side == "buy"), t.trader.lower(), t.usd or 0.0, t.amount or 0)
                self.watch_target(t.token.lower(), trade)
                idx = self.follower.add(t.token, trade)
                if idx is not None:
                    moments.append((t.token, idx))
            for token, idx in moments:  # after the whole batch: same-block buys count, as in the research
                task = asyncio.create_task(self.score_moment(token, idx))
                self.tasks.append(task)
                task.add_done_callback(lambda done: self.tasks.remove(done) if done in self.tasks else None)
        for token in {t.token for t in trades if t.side == "buy"}:
            stats = self.tracker.stats(token, self.fomo_window)
            rising = stats["buyers"] >= self.min_buyers and stats["buy_usd"] >= self.min_buy_usd
            # the old trending alert (PROJE.md §0 D6): no analysis while its alerts are off (/durdur), it would only
            # compete with the paper test for the RPC
            if rising and self.alerts_on and self.storage.mark_alerted(token):
                if warmup:
                    # Already trending when the bot started: visible in /trend, no alert flood.
                    log.info("%s was already trending at startup; not alerting", token)
                    continue
                log.info("%s is rising on Fomo: %s", token, stats)
                await self.queue.put(Job(token, from_fomo=True))

    # --- paper test ---
    @property
    def live_on(self) -> bool:
        return self.storage.get_state("live_alerts", "0") == "1"

    @property
    def paper_notify(self) -> bool:
        return self.storage.get_state("paper_notify", "0") == "1"

    @property
    def method(self) -> str:
        """The method real alerts follow (/yontem)."""
        key = self.storage.get_state("live_method", "ana")
        return key if key in picks.METHODS else "ana"

    def pick_trades(self, token: str) -> list[Trade] | None:
        coin = self.follower.coins.get(token)
        return coin.trades if coin is not None else None

    async def first_supply(self, token: str, trades: list[Trade]) -> float | None:
        """totalSupply at the coin's first Fomo buy, as in the research data (scripts/fomo_supply.py); now if that old
        state cannot be read."""
        block = next((x.block for x in trades if x.side == 1), None)
        try:
            supply = await self.rpc.try_call_fn(token, "totalSupply()", ["uint256"], block=block)
        except Exception as exc:
            log.warning("supply of %s at block %s unavailable (%s); using the latest", token, block, exc)
            supply = None
        if not supply:
            supply = await self.rpc.try_call_fn(token, "totalSupply()", ["uint256"])
        return float(supply[0]) if supply else None

    async def launch_time(self, block: int, t: float, now_block: int) -> float:
        """The launch block's own time (as scripts/pons_launches.py since 25 Dec); by the block rate if unreadable."""
        try:
            return float(await self.rpc.block_timestamp(block))
        except Exception as exc:
            log.warning("time of launch block %s unavailable: %s", block, exc)
            return t - (now_block - block) / paper.BLOCKS_PER_S

    async def score_moment(self, token: str, idx: int):
        """A new coin's 5th distinct Fomo buyer: research features, model score, maybe a virtual trade."""
        try:
            key = token.lower()
            coin = self.follower.coins[key]
            trades = coin.trades
            t = trades[idx].ts
            supply = await self.first_supply(token, trades)
            index = self.analyzer.launches
            row = index.db.execute("SELECT block, curve, launcher FROM pons_launches WHERE token = ?",
                                   (key,)).fetchone() if index else None
            launch_ts = await self.launch_time(row[0], t, trades[idx].block) if row else None
            first3 = coin.buyers[:3]
            features = paper.alert_features(trades, idx, paper.CHECKPOINT_BUYERS,
                                            supply, launch_ts, self.book.rate(first3))
            if features is None:
                return
            p_now = next(x.price for x in reversed(trades) if x.side == 1 and x.price and x.ts <= t)
            self.book.watch(key, t, p_now, first3)
            now = time.time()
            model = self.paper_model
            score = model.score(features)
            pct, bar = self.paper_log.rank(model, score, now)
            alert = pct >= 1 - paper.TOP
            size = paper.size_for(pct) if alert else None
            pons = row is not None if index else None
            self.paper_log.add(key, t, score, bar, alert, size, features, now, features.get("depth_usd"), pons,
                               getattr(model, "trained_until", None))
            if picks.is_pick(pct, bool(pons)):
                self.picks.log.add(token=key, ts=t, score=score, pct=pct, pons=int(bool(pons)), ab=trades[idx].block,
                                   first_block=trades[0].block, curve=row[1] if row else None,
                                   launch_block=row[0] if row else None, depth_est=features.get("depth_usd"))
                self.follower.keep(key, t + picks.GIVE_UP + 3600)
                task = asyncio.create_task(self.pick_buy(token, t, trades[idx].block, p_now, features, coin.buyers))
                self.tasks.append(task)
                task.add_done_callback(lambda done: self.tasks.remove(done) if done in self.tasks else None)
            if alert:
                self.follower.keep(key, t + paper.MAX_HOLD + 3600)
                log.info("paper alert %s (score %.3f, bar %.3f, %.0f s after the 5th buyer, pons %s)", token, score, bar,
                         now - t, pons)
                # the main method (user 11 Nov, PROJE.md §4.16d): Pons coins are kept in the paper test for
                # comparison but never announced
                if pons:
                    pass
                elif self.live_on and self.method == "ana":  # the others are decided at the buy step (pick_buy)
                    await self.send_live(token, t, trades[idx].block, p_now, features, False, coin.buyers)
                elif self.paper_notify and not self.live_on:
                    await self.broadcast(format_paper_alert(await self.symbol(token), token, features.get("fdv"), score,
                                                            size, now - t))
            if self.paper_model_h:
                await self.score_holder(key, coin, idx, supply, row, features)
        except Exception:
            log.exception("paper scoring failed for %s", token)

    async def pick_buy(self, token: str, t: float, block: int, price: float, features: dict, buyers: list[str]):
        """A new pick's buy step as soon as the exam's buy moment is past (picks.py; the minute loop repeats a failed one),
        and the real alert when a candidate method is chosen for /canli."""
        key = token.lower()
        await asyncio.sleep(max(0.0, t + exam.DELAY + 2 - time.time()))
        for _ in range(12):
            await self.picks.buy(key, time.time())
            r = self.picks.log.get(key)
            if r["state"] != "new":
                break
            await asyncio.sleep(5)
        method = self.method
        if r["state"] != "bought" or method == "ana" or not self.live_on:
            return
        m, stake = picks.METHODS[method], picks.stake_of(picks.METHODS[method], r)
        why = self.picks.log.blocked(method, r) if stake else None
        if not stake or why:
            log.info("live (%s): %s not sent (%s)", method, token, why or "not this method's pick")
            return
        note = f"Yöntem: {m['name']} · tutar ${stake:g}"
        if "market" in m and r["mkt"] is None:
            note += " · ⚠️ zincir geneli rug oranı henüz bilinmiyor"
        gate = (r["sell_buy"], "satış kontrolü geçti" if r["sell_buy"] == "ok" else "kontrol sonuç vermedi",
                r["venue"] if exam.is_v4(r["venue"]) else None)
        await self.send_live(token, t, block, price, features, False, buyers, gate, note)

    async def score_holder(self, key: str, coin, idx: int, supply_raw: float | None, launch: tuple | None,
                           features: dict):
        """The second paper model: the main criteria plus the holder ones from the coin's Transfer logs."""
        trades = coin.trades
        t, block, first = trades[idx].ts, trades[idx].block, trades[0]
        holder = dict.fromkeys(paper.HOLDER_FEATURES, math.nan)
        if t <= first.ts + paper.HOLDER_WINDOW:
            try:
                logs = await self.rpc.get_logs(paper.holder_window(first.block, launch[0] if launch else None), block,
                                               [paper.TRANSFER_TOPIC], address=key)
            except Exception as exc:  # not scored rather than scored without its holders
                log.warning("holder logs unavailable for %s: %s", key, exc)
                return
            holder = paper.holder_features(paper.parse_transfers(logs), key, block, t, first.block, first.ts, launch,
                                           supply_raw)
        both = {**features, **holder}
        now = time.time()
        score = self.paper_model_h.score(both)
        pct, bar = self.paper_log_h.rank(self.paper_model_h, score, now)
        alert = pct >= 1 - paper.TOP
        size = paper.size_for(pct) if alert else None
        self.paper_log_h.add(key, t, score, bar, alert, size, both, now, features.get("depth_usd"),
                             launch is not None if self.analyzer.launches else None,
                             getattr(self.paper_model_h, "trained_until", None))
        if alert:
            self.follower.keep(key, t + paper.MAX_HOLD + 3600)
            log.info("paper (holder) alert %s (score %.3f, bar %.3f)", key, score, bar)

    async def send(self, text: str, reply_to: dict | None = None) -> dict:
        """Sends to every chat; returns chat id -> message id (for replies)."""
        sent = {}
        for chat_id in self.settings.telegram_chat_ids:
            try:
                msg = await self.app.bot.send_message(chat_id, text, parse_mode=ParseMode.HTML,
                                                      disable_web_page_preview=True,
                                                      reply_to_message_id=(reply_to or {}).get(str(chat_id)))
                sent[str(chat_id)] = msg.message_id
            except Exception:
                log.exception("could not send to %s", chat_id)
        return sent

    async def send_live(self, token: str, t: float, block: int, price: float, features: dict, pons: bool,
                        buyers: list[str], gate: tuple | None = None, note: str | None = None):
        """A real alert: elimination (unsellable), the fast message, then the safety report as a reply. gate: (status,
        detail, V4 pool id) when already checked; note: the candidate method's line."""
        pm = self.settings.v4_pool_manager
        try:
            status, detail, pool = gate or await asyncio.wait_for(live.sell_gate(self.rpc, pm, token, pons, buyers), 20)
        except Exception as exc:
            status, detail, pool = "bilinmiyor", f"kontrol tamamlanamadı ({type(exc).__name__})", None
        if status in ("honeypot", "vergi"):
            log.info("live: %s dropped (%s)", token, detail)
            return
        symbol = await self.symbol(token)
        msgs = await self.send(format_live_alert(symbol, token, features.get("fdv"), self.paper_model.top_hit_rate,
                                                 live.reasons(self.paper_model, features), (status, detail),
                                                 time.time() - t, note))
        self.live_log.add(token.lower(), t, price, block, pool, msgs, status, paper.HOLD5)
        self.live_watch[token.lower()] = [price, False]
        try:
            await self.send(await self.safety_text(token, pons, features.get("depth_usd")), msgs)
        except Exception:
            log.exception("live safety report failed for %s", token)

    async def safety_text(self, token: str, pons: bool | None = None, depth: float | None = None) -> str:
        """The safety report (PROJE.md §1, §0 D1/D2): the trust model's score and the 14 checks, our chain checks
        with GoPlus / GeckoTerminal / DexScreener as a second opinion."""
        (report, (gp, gt)) = await asyncio.gather(self.analyzer.analyze(token, None, self.fomo_stats(token)),
                                                  safety.second_opinions(self.http, token))
        if pons is None:
            index = self.analyzer.launches
            pons = bool(index and index.db.execute("SELECT 1 FROM pons_launches WHERE token = ?",
                                                   (token.lower(),)).fetchone())
        sellers = self.tracker.stats(token, 3600)["sellers"]
        trust = live.trust_score(live.trust_flags(report, sellers, pons, depth))
        items = safety.checklist(report, sellers, pons, depth, gp, gt)
        return format_safety(str(report.get("symbol") or "?"), report["token"], trust, items,
                             safety.sources(report, gp, gt))

    def watch_target(self, token: str, trade: Trade):
        """Two buys in a row at >= 5x a sent alert's price within its time limit: "5x oldu, yarısını sat" (no trade
        history needed, survives restarts); the rest's message follows paper.LATER10 s later (live_step)."""
        w = self.live_watch.get(token)
        if w is None or trade.side != 1 or not trade.price:
            return
        hit = trade.price >= paper.TP5 * w[0]
        if hit and w[1]:
            del self.live_watch[token]
            self.live_log.mark(token, sent_2x=1, t5=trade.ts)
            task = asyncio.create_task(self.send_target(token, trade.ts))
            self.tasks.append(task)
            task.add_done_callback(lambda done: self.tasks.remove(done) if done in self.tasks else None)
        else:
            w[1] = hit

    async def send_target(self, token: str, ts: float):
        row = self.live_log.get(token)
        if row:
            await self.send(format_5x(await self.symbol(token), token, (ts - row["ts"]) / 60), json.loads(row["msg"] or "{}"))

    async def live_step(self, now: float):
        """Follow-ups of sent alerts: the 5x rule's time-limit message, and a warning when liquidity leaves the coin's
        V4 pool (the 5x target itself is seen in watch_target)."""
        rows = self.live_log.open(now)
        head = await self.rpc.block_number() if any(r["pool"] and not r["warned"] for r in rows) else None
        pm = self.settings.v4_pool_manager
        for r in rows:
            token, reply = r["token"], json.loads(r["msg"] or "{}")
            hold = paper.HOLD5  # also for older rows that kept the 15-minute limit
            if r["sent_2x"] and r.get("t5") and not r.get("sent_rest") and now - r["t5"] >= paper.LATER10:
                self.live_log.mark(token, sent_rest=1)  # side rule: the other half
                await self.send(format_rest(await self.symbol(token), token, paper.LATER10), reply)
            if not r["sent_2x"] and not r["sent_end"] and now - r["ts"] >= hold:  # no 5x in time: sell the rest
                self.live_watch.pop(token, None)
                self.live_log.mark(token, sent_end=1)
                await self.send(format_time_up(await self.symbol(token), token, hold), reply)
            if r["pool"] and not r["warned"] and head:
                if now - r["ts"] > live.LIQ_WATCH:
                    self.live_log.mark(token, warned=1)  # watched long enough
                    continue
                if r["liq_net"] is None:  # first look: the pool's whole history, for its peak
                    born = await live.pool_birth(self.rpc, pm, r["pool"], r["block"])
                    start, net, peak = born if born is not None else max(0, r["block"] - live.POOL_LOOKBACK), 0, 0
                else:
                    start, net, peak = r["checked_block"] + 1, int(r["liq_net"]), int(r["liq_peak"])
                logs = await live.pool_liquidity_logs(self.rpc, pm, r["pool"], start, head)
                net, peak, pulled_at = live.pull_step(logs, net, peak, r["block"])
                self.live_log.mark(token, checked_block=head, liq_net=str(net), liq_peak=str(peak))
                if pulled_at is not None:
                    share = 100 * (1 - max(0, net) / peak) if peak else 100.0
                    await self.send(format_liquidity_warning(await self.symbol(token), token, share), reply)
                    self.live_log.mark(token, warned=1)

    async def live_loop(self):
        while True:
            try:
                await self.live_step(time.time())
            except asyncio.CancelledError:
                raise
            except Exception:
                log.exception("live step failed")
            await asyncio.sleep(60)

    def paper_step(self, now: float):
        """Settles the first buyers' book, moves the open virtual trades on, forgets coins no longer needed."""
        self.book.settle(self.follower, now)
        for plog in (self.paper_log, self.paper_log_h):
            for token, ts, depth in plog.open_alerts():
                coin = self.follower.coins.get(token)
                if coin is None:  # restarted meanwhile: its trades are gone
                    plog.update(token, None, None, True, now)
                    continue
                trade = paper.paper_trade(coin.trades, ts, now)
                if trade is None:
                    continue
                depth = depth if depth and depth == depth else 3000.0  # unknown depth: a cautious pool
                expired = now - ts > paper.MAX_HOLD
                if trade["open"] == 0 or expired:
                    value = paper.last_value(coin.trades, now, trade["p_alert"]) if trade["open"] else None
                    ret = paper.net_return(trade, depth, 20.0, value)
                    plog.update(token, trade, ret, True, now)
                else:
                    value = paper.last_value(coin.trades, now, trade["p_alert"])
                    plog.update(token, trade, paper.net_return(trade, depth, 20.0, value), False, now)
            for token, ts, depth, kind5, risky in plog.open5():  # the 5x rule beside it (PROJE.md §4.4c)
                if kind5 == "süre":
                    continue  # its time exit waits for the on-chain check (paper5_step)
                coin = self.follower.coins.get(token)
                if coin is None:
                    plog.update5(token, None, None, True)
                    continue
                trade = paper.paper_trade_5x(coin.trades, ts, now, paper.hold5(risky))
                if trade is None:
                    continue
                depth = depth if depth and depth == depth else 3000.0
                value = paper.last_value(coin.trades, now, trade["p_alert"]) if trade["open"] else None
                ret = paper.net_return(trade, depth, 20.0, value)
                plog.update5(token, trade["kind"], ret, trade["kind"] == "5x")
                if (trade["kind"] == "5x" and plog is self.paper_log and now - trade["legs"][0][0] < 600
                        and not plog.is_pons(token)):
                    # announced only when fresh: after an update the last days' picks are worked out afresh
                    self.paper5_hits.append((token, trade["legs"][0][0] - ts))
            for token, ts, depth, kind10, risky, _, ret5, closed5, chain5, *_ in plog.open10():  # side rule, §4.10
                if kind10 == "5x+10":
                    continue  # the rest's on-chain check (paper5_step)
                coin = self.follower.coins.get(token)
                if coin is None:
                    plog.update10(token, None, None, True)
                    continue
                trade = paper.paper_trade_10(coin.trades, ts, now, paper.hold5(risky))
                if trade is None:
                    continue
                if trade["kind"] == "süre":  # no 5x: the 5x rule's trade, once its on-chain check is done
                    if closed5:
                        plog.update10(token, "süre", ret5, True, chain5)
                    continue
                depth = depth if depth and depth == depth else 3000.0
                value = paper.last_value(coin.trades, now, trade["p_alert"]) if trade["open"] else None
                ret = paper.net_return(trade, depth, 20.0, value)
                if trade["kind"] == "5x+10":
                    t_exit = trade["legs"][1][0]
                    pulled = paper.net_return({**trade, "legs": [trade["legs"][0], (t_exit, 0.5, 0.0)]}, depth, 20.0)
                    plog.update10(token, "5x+10", ret, False, None, pulled, t_exit)
                else:
                    plog.update10(token, trade["kind"], ret, False)
        self.follower.prune(now)

    async def pool_pulled(self, token: str, t_exit: float, now: float) -> str:
        """'çekildi' / 'var' / 'havuz yok': was the coin's latest V4 pool's liquidity pulled by t_exit (its net
        liquidity at most live.PULL_SHARE of its peak, the rule of scripts/exit_truth.py)?"""
        pm = self.settings.v4_pool_manager
        head = await self.rpc.block_number()
        exit_block = head - max(0, int((now - t_exit) * paper.BLOCKS_PER_S))
        pool = await live.find_pool(self.rpc, pm, token, exit_block)
        if pool is None:
            return "havuz yok"  # still on its launch curve (cannot be pulled) or no V4 pool
        born = await live.pool_birth(self.rpc, pm, pool[0], exit_block)
        start = born if born is not None else max(0, exit_block - live.POOL_LOOKBACK)
        logs = await live.pool_liquidity_logs(self.rpc, pm, pool[0], start, exit_block)
        net, peak, _ = live.pull_step(logs, 0, 0, 0)
        return "çekildi" if peak > 0 and net <= live.PULL_SHARE * peak else "var"

    async def paper5_step(self, now: float):
        """The 5x rule's time exits get their on-chain check; its 5x hits are announced (/kagitbildirim)."""
        hits, self.paper5_hits = self.paper5_hits, []
        if self.paper_notify and not self.live_on:
            for token, secs in hits:
                await self.broadcast(format_paper_5x(await self.symbol(token), token, secs / 60))
        checked = {}
        for plog in (self.paper_log, self.paper_log_h):
            for token, ts, depth, kind5, risky in plog.open5():
                if kind5 != "süre":
                    continue
                t_exit = ts + paper.hold5(risky)
                if token not in checked:
                    try:
                        checked[token] = await self.pool_pulled(token, t_exit, now)
                    except Exception as exc:
                        log.warning("pool check failed for %s: %s", token, exc)
                        checked[token] = None
                status = checked[token]
                if status is None and now - t_exit < 6 * 3600:
                    continue  # try again next minute
                ret = plog.db.execute(f"SELECT ret5 FROM {plog.t} WHERE token = ?", (token,)).fetchone()[0]
                plog.update5(token, "süre", -1.0 if status == "çekildi" else ret, True, status or "bakılamadı")
            for token, ts, depth, kind10, *_, t10, ret10, ret10_pulled in plog.open10():  # side rule's rest, §4.10
                if kind10 != "5x+10":
                    continue
                if (token, t10) not in checked:
                    try:
                        checked[(token, t10)] = await self.pool_pulled(token, t10, now)
                    except Exception as exc:
                        log.warning("pool check failed for %s: %s", token, exc)
                        checked[(token, t10)] = None
                status = checked[(token, t10)]
                if status is None and now - t10 < 6 * 3600:
                    continue
                plog.update10(token, "5x+10", ret10_pulled if status == "çekildi" else ret10, True, status or "bakılamadı",
                              ret10_pulled, t10)

    async def watchdog_loop(self):
        while True:
            try:
                for text in self.watchdog.step(time.time(), self.storage.db,
                                               self.storage.get_state("fomo_last_block", "-")):
                    log.warning("watchdog: %s", text)
                    await self.broadcast(text)
            except asyncio.CancelledError:
                raise
            except Exception:
                log.exception("watchdog step failed")
            await asyncio.sleep(watchdog.CHECK_S)

    async def paper_loop(self):
        while True:
            try:
                self.paper_step(time.time())
                await self.paper5_step(time.time())
            except asyncio.CancelledError:
                raise
            except Exception:
                log.exception("paper step failed")
            await asyncio.sleep(60)

    async def every(self, seconds: float, name: str, step):
        """A side job in its own loop: it can fail without stopping the scanner or the other jobs."""
        while True:
            try:
                await step()
            except asyncio.CancelledError:
                raise
            except Exception:
                log.exception("%s step failed", name)
            await asyncio.sleep(seconds)

    async def watch_chain(self):
        await self.chain_watch.step(self.rpc, self.settings.v4_pool_manager)

    async def update_model(self):
        model, message = await self.model_update.step(self.paper_model, self.live_on, time.time())
        if model is not None:
            self.paper_model = model
            message = f"🧠 Yeni model yüklendi: {self.model_text()}. Bundan sonraki seçimler bununla yapılır."
            log.info("model switched: %s", self.model_text())
        if message:
            await self.broadcast(message)

    def model_text(self) -> str:
        m = self.paper_model
        until = getattr(m, "trained_until", None)
        return (f"{time.strftime('%d.%m.%Y', time.gmtime(until)) if until else '?'} tarihine kadarki veri, "
                f"{len(getattr(m, 'parts', [0]))} tohumun ortalaması")

    # --- analysis ---
    def fomo_stats(self, token: str) -> dict | None:
        stats = self.tracker.stats(token, self.fomo_window)
        if not (stats["buys"] or stats["sells"]):
            return None
        return {**stats, "churn_share_30m": fomo_churn(self.tracker, token)}

    async def worker(self):
        while True:
            job = await self.queue.get()
            try:
                report = await self.analyzer.analyze(job.token, None, self.fomo_stats(job.token))
                self.storage.save_report(job.token, report["score"], report)
                if self.alerts_on and report["score"] >= self.min_score:
                    await self.broadcast(format_report(report, self.settings.blockscout_url,
                                                       "🔥 Fomo'da yükselen token"))
            except Exception:
                log.exception("analysis failed for %s", job.token)
            finally:
                self.queue.task_done()

    async def launch_loop(self):
        """Keeps the local Pons launch index (deployer history) current; backfills a little each round."""
        index = self.analyzer.launches
        while True:
            try:
                if await index.sync(self.rpc) > 1:
                    log.info("Pons launch index: %d launches", index.count())
            except asyncio.CancelledError:
                raise
            except Exception as exc:
                log.warning("Pons launch index sync failed: %s", exc)
            await asyncio.sleep(30)

    async def broadcast(self, text: str):
        for chat_id in self.settings.telegram_chat_ids:
            try:
                await self.app.bot.send_message(
                    chat_id, text, parse_mode=ParseMode.HTML, disable_web_page_preview=True
                )
            except Exception:
                log.exception("could not send alert to %s", chat_id)

    async def symbol(self, token: str) -> str:
        if token not in self.symbols:
            result = await self.rpc.try_call_fn(token, "symbol()", ["string"])
            self.symbols[token] = result[0] if result else token[:8]
        return self.symbols[token]

    # --- commands ---
    async def cmd_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        chat_id = update.effective_chat.id
        if not self._authorized(update):
            await update.message.reply_text(
                f"Bu bot özeldir. Sohbet ID'niz: {chat_id}\n"
                "Botu kullanmak için bu ID'yi .env dosyasındaki TELEGRAM_CHAT_IDS alanına ekleyin."
            )
            return
        await update.message.reply_html(HELP + f"\nSohbet ID: <code>{chat_id}</code>")

    async def cmd_check(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self._authorized(update):
            return
        if not context.args:
            await update.message.reply_text("Kullanım: /check 0x...")
            return
        msg = await update.message.reply_text("🔍 Analiz ediliyor...")
        try:
            text = await self.safety_text(context.args[0])
        except ValueError as exc:
            text = f"❌ {exc}"
        except Exception:
            log.exception("check failed")
            text = "❌ Analiz sırasında hata oluştu, biraz sonra tekrar deneyin."
        await msg.edit_text(text, parse_mode=ParseMode.HTML, disable_web_page_preview=True)

    async def cmd_trend(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self._authorized(update):
            return
        window = 15 * 60
        rows = self.tracker.top(window, limit=10)
        if not rows:
            await update.message.reply_text("Henüz Fomo işlemi görülmedi, biraz bekleyin.")
            return
        lines = ["📱 <b>Fomo'da son 15 dk en çok alınanlar</b> (Robinhood Chain)", ""]
        for i, (token, s) in enumerate(rows, 1):
            lines.append(
                f"{i}. <b>{escape(await self.symbol(token))}</b> — {s['buyers']} alıcı / {s['sellers']} satıcı · "
                f"${s['buy_usd']:,.0f}\n    <code>{token}</code>"
            )
        lines.append("\nDetay için: /check &lt;adres&gt;")
        await update.message.reply_html("\n".join(lines))

    async def cmd_min_score(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self._authorized(update):
            return
        if not context.args or not context.args[0].isdigit() or not 0 <= int(context.args[0]) <= 100:
            await update.message.reply_text(f"Kullanım: /minskor 0-100 (şu an: {self.min_score})")
            return
        self.storage.set_state("min_score", context.args[0])
        await update.message.reply_text(f"✅ Artık sadece skoru {context.args[0]} ve üstü olanlar bildirilecek.")

    async def cmd_min_buyers(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self._authorized(update):
            return
        if not context.args or not context.args[0].isdigit() or int(context.args[0]) < 1:
            await update.message.reply_text(f"Kullanım: /minalici 1+ (şu an: {self.min_buyers})")
            return
        self.storage.set_state("min_buyers", context.args[0])
        await update.message.reply_text(
            f"✅ Bir coin {self.settings.fomo_window_min:g} dakikada en az {context.args[0]} farklı "
            "Fomo kullanıcısı tarafından alınınca analiz edilecek."
        )

    async def cmd_min_usd(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self._authorized(update):
            return
        if not context.args or not context.args[0].isdigit():
            await update.message.reply_text(f"Kullanım: /minhacim 500 (şu an: ${self.min_buy_usd:,.0f})")
            return
        self.storage.set_state("min_buy_usd", context.args[0])
        await update.message.reply_text(
            f"✅ Bir coin {self.settings.fomo_window_min:g} dakikada Fomo'dan en az ${int(context.args[0]):,} "
            "alım görünce analiz edilecek."
        )

    async def cmd_pause(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if self._authorized(update):
            self.storage.set_state("alerts_on", "0")
            await update.message.reply_text("⏸ Otomatik bildirimler durduruldu. /check ve /trend çalışmaya devam eder.")

    async def cmd_resume(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if self._authorized(update):
            self.storage.set_state("alerts_on", "1")
            await update.message.reply_text("▶️ Otomatik bildirimler açıldı.")

    async def cmd_karne(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self._authorized(update):
            return
        if not self.paper_model:
            await update.message.reply_text("Kâğıt test kapalı: model dosyası (rhscanner/paper_model.json) yok.")
            return
        args = [a.lower() for a in context.args or []]
        if not args or args[0] in picks.METHODS:
            await update.message.reply_html(await self.karne_text(args[0] if args else None))
            return
        if args[0] == "eskiolcu":  # the valuation before 28 Dec, inflated: kept for comparison
            args = args[1:]
        elif not args[0].replace(".", "", 1).isdigit():
            await update.message.reply_text("Böyle bir yöntem yok. Yöntemler: " + ", ".join(picks.METHODS))
            return
        arg = args[0] if args else ""
        hours = float(arg) if arg.replace(".", "", 1).isdigit() else None
        since = time.time() - hours * 3600 if hours else 0.0
        rows = self.paper_log.alerts(since)
        recent = [(await self.symbol(r["token"]), r) for r in rows[-8:]]
        other = None
        if self.paper_model_h:
            other = paper.summary(self.paper_log_h.alerts(since), self.paper_log_h.scored(since))
        scored = self.paper_log.scored(since)
        main = paper.summary([r for r in rows if not r.get("pons")], scored)  # main method: non-Pons (§4.16d)
        await update.message.reply_html(format_paper(hours, paper.summary(rows, scored), recent,
                                                     self.paper_model.trained_until, other, main))

    async def karne_text(self, only: str | None = None) -> str:
        """/karne: the picks as the Thursday karne values them; `only`: one method, all its weeks."""
        now, plog = time.time(), self.picks.log
        keys = [only] if only else list(picks.METHODS)
        methods = [{"key": k, "name": picks.METHODS[k]["name"], "weeks": plog.weeks(k, now),
                    "bad": plog.weeks(k, now, "kötümser") if k == keys[0] else []} for k in keys]
        rows = plog.rows()
        m = picks.METHODS[keys[0]]
        mine = [r for r in rows if r["pct"] >= 1 - m["top"] and (m["pons"] is None or bool(r["pons"]) == m["pons"])]
        net = {x["token"]: x["res"][m["rule"]][0] - x["stake"] for x in plog.results(keys[0])}
        recent = [{"symbol": await self.symbol(r["token"]), "ts": r["ts"], "state": r["state"], "hit": r["hit"],
                   "unsellable": r["sell_buy"] in picks.UNSELLABLE, "pons": r["pons"], "net": net.get(r["token"]),
                   "left_out": r["state"] != "new" and not picks.stake_of(m, r)} for r in mine[-8:]]
        return format_karne(methods, picks.METHODS[self.method]["name"], self.live_on, rows[0]["ts"] if rows else None,
                            recent, sum(r["state"] in ("new", "bought") for r in rows),
                            sum(r["state"] == "missing" for r in rows), self.chain_watch.rate(now),
                            f"Model: {self.model_text()}", 30 if only else 6)

    async def cmd_method(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self._authorized(update):
            return
        arg = (context.args[0] if context.args else "").lower()
        if arg not in picks.METHODS:
            lines = [f"{'▶️' if k == self.method else '•'} {k}: {m['name']}" for k, m in picks.METHODS.items()]
            await update.message.reply_text("Gerçek bildirimlerin yöntemi (▶️ seçili). Değiştirmek için: /yontem aday1\n"
                                            "Adaylar henüz ölçütü geçmedi; /karne hepsini ayrı ayrı izler.\n\n"
                                            + "\n".join(lines))
            return
        self.storage.set_state("live_method", arg)
        await update.message.reply_text(f"✅ Yöntem: {picks.METHODS[arg]['name']}. Gerçek bildirimler "
                                        f"{'açık, bundan sonrakiler buna göre gelir.' if self.live_on else 'kapalı (/canli).'}")

    async def cmd_model(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self._authorized(update):
            return
        waiting = self.model_update.waiting
        if context.args and context.args[0].lower() in ("yukle", "yükle") and waiting:
            self.paper_model = self.model_update.use(waiting)
            await update.message.reply_text(f"✅ Yeni model yüklendi: {self.model_text()}")
            return
        await update.message.reply_text(f"🧠 Model: {self.model_text() if self.paper_model else 'yok'}\n"
                                        + ("Yeni bir model bekliyor. Geçmek için: /model yukle" if waiting else
                                           "Bekleyen yeni model yok. Her Perşembe sınavından sonra kendiliğinden yenilenir "
                                           "(/canli açıkken önce sorar)."))

    async def cmd_live(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self._authorized(update):
            return
        arg = (context.args[0] if context.args else "").lower()
        if arg not in ("ac", "aç", "kapat"):
            await update.message.reply_text(f"Kullanım: /canli ac|kapat (şu an: {'açık' if self.live_on else 'kapalı'})")
            return
        self.storage.set_state("live_alerts", "0" if arg == "kapat" else "1")
        await update.message.reply_text("✅ Gerçek bildirimler " + ("kapandı." if arg == "kapat" else
                                        "açıldı: kâğıt testin seçtiği coinler satılabilirlik kontrolünden sonra gelecek."))

    async def cmd_paper_notify(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self._authorized(update):
            return
        arg = (context.args[0] if context.args else "").lower()
        if arg not in ("ac", "aç", "kapat"):
            await update.message.reply_text(f"Kullanım: /kagitbildirim ac|kapat (şu an: {'açık' if self.paper_notify else 'kapalı'})")
            return
        self.storage.set_state("paper_notify", "0" if arg == "kapat" else "1")
        await update.message.reply_text("✅ Kâğıt test mesajları " + ("kapandı." if arg == "kapat" else "açıldı."))

    async def cmd_status(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        if not self._authorized(update):
            return
        await update.message.reply_text(
            f"Fomo son blok: {self.storage.get_state('fomo_last_block', '-')}\n"
            f"RPC: {self.rpc.url.split('//')[-1]}\n"
            f"Fomo'da izlenen coin (son 1 saat): {len(self.tracker.trades)}\n"
            f"Analiz kuyruğu: {self.queue.qsize()}\n"
            f"Pons lansman indeksi: {self.analyzer.launches.count():,} coin\n"
            f"Bildirimler: {'açık' if self.alerts_on else 'kapalı'} · Min. skor: {self.min_score} · "
            f"Min. alıcı: {self.min_buyers} · Min. hacim: ${self.min_buy_usd:,.0f} / {self.settings.fomo_window_min:g} dk\n"
            f"Kâğıt test: {'açık' if self.paper_model else 'kapalı (model yok)'}"
            f"{' (ilk 24 saat: eski coinleri öğreniyor)' if self.follower.known_since and time.time() - self.follower.known_since < 86400 else ''}"
            f" · izlenen yeni coin {sum(c.eligible for c in self.follower.coins.values())} · son 24 saatte puanlanan "
            f"{self.paper_log.scored(time.time() - 86400)} · seçilen {len(self.paper_log.alerts(time.time() - 86400))}"
            f"{' · holderlı model seçti ' + str(len(self.paper_log_h.alerts(time.time() - 86400))) if self.paper_model_h else ''}\n"
            f"Gerçek bildirim: {'açık' if self.live_on else 'kapalı'} · yöntem: {picks.METHODS[self.method]['name']}"
        )

    # --- lifecycle ---
    async def _post_init(self, app: Application):
        saved = self.storage.get_state("fomo_last_block")
        if saved is not None:
            try:
                if await self.rpc.block_number() - int(saved) <= self.settings.fomo_lookback_blocks:
                    self.follower.warmup_blocks = 0  # resumes right after its last block: no new coin was missed
            except Exception as exc:
                log.warning("head unknown at start (%s); new coins of the first minutes are skipped", exc)
        if self.settings.enable_fomo_watcher:
            watcher = FomoWatcher(self.rpc, self.settings, self.storage, self.tracker)
            self.tasks.append(asyncio.create_task(watcher.run(self.on_fomo_trades)))
            self.tasks.append(asyncio.create_task(REGISTRY.run(self.rpc, self.settings.v4_pool_manager)))
            self.tasks.append(asyncio.create_task(self.watchdog_loop()))
        self.tasks.append(asyncio.create_task(self.launch_loop()))
        if self.paper_model:
            self.tasks.append(asyncio.create_task(self.paper_loop()))
            self.tasks.append(asyncio.create_task(self.live_loop()))
            self.tasks.append(asyncio.create_task(self.every(60, "pick", self.picks.step)))
            self.tasks.append(asyncio.create_task(self.every(60, "chain watch", self.watch_chain)))
            self.tasks.append(asyncio.create_task(self.every(model_update.CHECK_S, "model update", self.update_model)))
        for _ in range(self.settings.analysis_workers):
            self.tasks.append(asyncio.create_task(self.worker()))

    async def _post_shutdown(self, app: Application):
        for task in self.tasks:
            task.cancel()
        await asyncio.gather(*self.tasks, return_exceptions=True)
        await self.rpc.close()
        await self.http.aclose()
        self.storage.close()

    def run(self):
        if not self.settings.telegram_token:
            raise SystemExit("TELEGRAM_BOT_TOKEN tanımlı değil (.env dosyasını kontrol edin)")
        self.app = (
            Application.builder()
            .token(self.settings.telegram_token)
            .post_init(self._post_init)
            .post_shutdown(self._post_shutdown)
            .build()
        )
        self.app.add_handler(CommandHandler(["start", "help", "yardim"], self.cmd_start))
        self.app.add_handler(CommandHandler("check", self.cmd_check))
        self.app.add_handler(CommandHandler("trend", self.cmd_trend))
        self.app.add_handler(CommandHandler("minskor", self.cmd_min_score))
        self.app.add_handler(CommandHandler("minalici", self.cmd_min_buyers))
        self.app.add_handler(CommandHandler("minhacim", self.cmd_min_usd))
        self.app.add_handler(CommandHandler("durdur", self.cmd_pause))
        self.app.add_handler(CommandHandler("devam", self.cmd_resume))
        self.app.add_handler(CommandHandler("durum", self.cmd_status))
        self.app.add_handler(CommandHandler("karne", self.cmd_karne))
        self.app.add_handler(CommandHandler("yontem", self.cmd_method))
        self.app.add_handler(CommandHandler("model", self.cmd_model))
        self.app.add_handler(CommandHandler("kagitbildirim", self.cmd_paper_notify))
        self.app.add_handler(CommandHandler("canli", self.cmd_live))
        self.app.run_polling()
