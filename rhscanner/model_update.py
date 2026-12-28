"""The bot's model follows the karne's (user 28 Dec): every Thursday the weekly exam trains it on all data so far
(scripts/paper_export.py --out) and publishes it on the public `veri` branch; the bot looks there every CHECK_S.

The file is plain JSON (numbers only, nothing in it can run). It is loaded only if it is newer, asks for no criterion the
bot does not compute, and gives scikit-learn's probabilities on the coins it carries ("check"); otherwise the model in use
stays. While /canli is on a new model waits for `/model yukle`: the picks of real alerts must not change silently.
No token is needed as long as the repository is public.
"""

import json
import logging
import math
from pathlib import Path

from . import paper

log = logging.getLogger(__name__)

CHECK_S = 6 * 3600
OLD_S = 10 * 86400  # a weekly model is at most ~8.5 days old; older = the exam or the download does not work
FAIL_S = 2 * 86400  # s without an answer from the address before the alarm
TOLERANCE = 1e-6


def verified(data: dict) -> paper.Model:
    """The model of a published file; ValueError when it must not be used."""
    try:
        model = paper.Model(data)
        rows = data["check"]
        live = set(paper.alert_features([paper.Trade(0, 0, 1, "a", 1, 1), paper.Trade(1, 1, 1, "b", 1, 1)], 1,
                                        paper.CHECKPOINT_BUYERS, None, None, math.nan))
        unknown = [f for f in model.features if f not in live]
        if unknown:
            raise ValueError(f"botun hesaplamadığı kriter: {unknown}")
        if not rows or not model.trained_until:
            raise ValueError("kontrol satırı ya da tarih yok")
        for _, trees in model.parts:  # a node only points forward, so a damaged tree cannot loop
            if any(not n[5] and min(n[3], n[4]) <= i for nodes in trees for i, n in enumerate(nodes)):
                raise ValueError("ağaç yapısı bozuk")
        worst = max(abs(model.score(x) - p) for x, p in rows)
    except (KeyError, TypeError, IndexError, AttributeError, OverflowError) as exc:
        raise ValueError(f"dosya biçimi bozuk ({type(exc).__name__})") from exc
    if not worst <= TOLERANCE:  # also NaN
        raise ValueError(f"kontrol satırlarında fark {worst:.1e}")
    return model


def saved_path(db_path: str) -> Path:
    return Path(db_path).with_name("paper_model_auto.json")


def load_newest(db_path: str) -> "paper.Model | None":
    """At start: the installed model, or the one loaded from the veri branch if that is newer."""
    best = paper.Model.load()
    path = saved_path(db_path)
    if path.exists():
        try:
            saved = verified(json.loads(path.read_text()))
            if best is None or saved.trained_until > (best.trained_until or 0):
                best = saved
        except (ValueError, OSError) as exc:
            log.warning("saved model not used: %s", exc)
    return best


class ModelUpdate:
    def __init__(self, http, url: str, storage, db_path: str):
        self.http, self.url, self.storage, self.db_path = http, url, storage, db_path
        self.waiting: dict | None = None  # a newer file held back while /canli is on

    def use(self, data: dict) -> "paper.Model":
        model = verified(data)
        path = saved_path(self.db_path)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, separators=(",", ":")))
        tmp.replace(path)
        self.waiting = None
        return model

    async def step(self, current, live_on: bool, now: float) -> "tuple[paper.Model | None, str | None]":
        """(the model to switch to, a message for the user), either None. MODEL_URL empty = renewal off."""
        if not self.url:
            return None, None
        problem = None
        try:
            resp = await self.http.get(self.url, timeout=60)
            if resp.status_code != 404:  # 404: nothing published yet (the age check below still speaks up)
                resp.raise_for_status()
                data = resp.json()
                new = verified(data)
                self.storage.set_state("model_ok_ts", str(now))
                if new.trained_until > (getattr(current, "trained_until", None) or 0):
                    if not live_on:
                        return self.use(data), None
                    first = self.waiting is None or self.waiting["trained_until"] != data["trained_until"]
                    self.waiting = data
                    if first:
                        return None, ("🧠 Yeni model hazır. Gerçek bildirimler açık olduğu için kendiliğinden geçmedim: "
                                      "geçmek için /model yukle")
        except ValueError as exc:  # also a file that is not JSON
            problem = f"yeni model dosyası kontrolden geçmedi ({str(exc)[:150]})"
        except Exception as exc:  # noqa: BLE001 (network)
            ok = float(self.storage.get_state("model_ok_ts", "0") or 0)
            if not ok:
                self.storage.set_state("model_ok_ts", str(now))
            elif now - ok > FAIL_S:
                problem = f"yeni model 2 gündür indirilemiyor ({type(exc).__name__})"
        until = getattr(current, "trained_until", None) or 0
        if problem is None and self.waiting is None and now - until > OLD_S:
            problem = f"model {(now - until) / 86400:.0f} günlük; Perşembe sınavı yeni model yayınlamamış olabilir"
        day = str(int(now // 86400))
        if problem and self.storage.get_state("model_alarm_day") != day:
            self.storage.set_state("model_alarm_day", day)
            return None, f"⚠️ Model yenilenmedi: {problem}. Bot eldeki modelle devam ediyor."
        return None, None
