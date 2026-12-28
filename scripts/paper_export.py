"""Train the paper-test model and export it, with the first buyers' record, for the bot (rhscanner/paper.py).

  python scripts/paper_export.py <trades.db> <winners.parquet> [--out <model.json>]
  python scripts/paper_export.py <trades.db> <winners_h5.parquet> --holder

--out: only the model, to this file (the weekly exam publishes it on the veri branch and the bot loads it from there,
rhscanner/model_update.py); without it rhscanner/paper_model.json and paper_book.json are written.

--holder (PROJE.md §4.6): the same model with the 8 holder criteria added (winners_h5 = transfer_features.py at
the 5th buyer), written to rhscanner/paper_model_h.json; the bot runs it beside the main one. Its live holder code
(paper.holder_features) is checked against the research table too; the first buyers' book is not rewritten.

Model: the 2x classifier at the 5th distinct Fomo buyer with the 20 chosen criteria (PROJE.md §4.4: C + D). The main one
is the karne's since 28 Dec: profit_study.py's model (mean of 10 seeds, §4.16h) for the day after the data ends, with the
same rows, order and labels (moments up to 6 h before that day and at least 24 h observed; a 2x counts if it came before
the day). The holder model keeps its single seed and every 24 h-old moment. Starting bar = the top paper.TOP of its scores
over the last 2 days of the data (the bot ranks against its own scored coins once it has some). The JSON model is
checked against scikit-learn ("check": a few coins with their probability, tried again by the bot before it loads the
file), and the bot's live feature code (paper.alert_features) against the research table on real coins.
Writes rhscanner/paper_model.json and rhscanner/paper_book.json (wallet -> [coins, 2x within 1 h]).
"""

import json
import math
import sqlite3
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT))
import profit_study  # noqa: E402
import rise_study  # noqa: E402
from rhscanner import paper  # noqa: E402

K = paper.CHECKPOINT_BUYERS


def export_mean(models, features) -> dict:
    """The mean of several seeds (profit_study.SeedMean): one {baseline, trees} per seed."""
    parts = [export(m, features) for m in models]
    return {"features": features, "models": [{"baseline": p["baseline"], "trees": p["trees"]} for p in parts]}


def export(gbm, features) -> dict:
    trees = []
    for predictor in gbm._predictors:
        nodes = predictor[0].nodes
        trees.append([[int(n["feature_idx"]), float(n["num_threshold"]), bool(n["missing_go_to_left"]),
                       int(n["left"]), int(n["right"]), bool(n["is_leaf"]), float(n["value"])] for n in nodes])
    return {"features": features, "baseline": float(np.ravel(gbm._baseline_prediction)[0]), "trees": trees}


def parity(db, df, launches, supply, n=300):
    """paper.alert_features on the raw trades must give the research table's values."""
    names = {a.lower(): i for i, a in db.execute("SELECT id, addr FROM names WHERE kind = 'token'")}
    traders = dict(db.execute("SELECT id, addr FROM names WHERE kind = 'trader'"))
    worst = {}
    for r in df.sample(min(n, len(df)), random_state=1).itertuples():
        rows = db.execute("SELECT ts, block, side, trader, usd, amount FROM trades WHERE token = ? ORDER BY ts",
                          (names[r.coin],)).fetchall()
        trades = [paper.Trade(ts, b, s, traders[tr], u or 0.0, a) for ts, b, s, tr, u, a in rows]
        buyers, i = [], None
        for j, x in enumerate(trades):
            if x.side == 1 and x.trader not in buyers:
                buyers.append(x.trader)
                if len(buyers) == K:
                    i = j
                    break
        f = paper.alert_features(trades, i, K, supply.get(r.coin), launches.get(r.coin), r.buyers_hit_rate)
        for c, v in f.items():
            want = getattr(r, c)
            if (v is None or (isinstance(v, float) and math.isnan(v))) and pd.isna(want):
                continue
            rel = abs(v - want) / max(1e-9, abs(want))
            worst[c] = max(worst.get(c, 0.0), rel)
    return worst


def holder_parity(db, df, n=300):
    """paper.holder_features on the downloaded Transfer logs must give the research table's holder values."""
    token_id = {a.lower(): i for i, a in db.execute("SELECT id, addr FROM names WHERE kind = 'token'")}
    launch = {t: (b, c, l) for t, b, c, l in db.execute("SELECT lower(token), block, curve, launcher FROM launches")}
    supply = {a.lower(): r for a, r in db.execute("SELECT addr, raw FROM supply") if r}
    worst = {}
    rows = df[df.holders.notna()]
    for r in rows.sample(min(n, len(rows)), random_state=2).itertuples():
        own = db.execute("SELECT ts, block FROM trades WHERE token = ? ORDER BY ts", (token_id[r.coin],)).fetchall()
        first_ts, first_block = own[0]
        moment_block = [b for t, b in own if t <= r.ts][-1]
        tr = db.execute("SELECT block, li, src, dst, value FROM transfers WHERE token = ? AND block >= ? ORDER BY block, li",
                        (r.coin, paper.holder_window(first_block, (launch.get(r.coin) or (None,))[0]))).fetchall()
        f = paper.holder_features(tr, r.coin, moment_block, r.ts, first_block, first_ts, launch.get(r.coin),
                                  supply.get(r.coin))
        for c, v in f.items():
            want = getattr(r, c)
            if (v is None or (isinstance(v, float) and math.isnan(v))) and pd.isna(want):
                continue
            worst[c] = max(worst.get(c, 0.0), abs(v - want) / max(1e-9, abs(want)))
    return worst


def main():
    db = sqlite3.connect(sys.argv[1], timeout=300)
    holder = "--holder" in sys.argv
    w = pd.read_parquet(sys.argv[2])
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else None
    df = rise_study.ordered(rise_study.load(sys.argv[2], None, K))  # stable: same rows, same order (§4.16h)
    cols = [c for c in rise_study.CHOSEN if c in df and c not in paper.HOLDER_FEATURES]
    if holder:
        cols = cols + paper.HOLDER_FEATURES
        # a coin whose Transfer logs were never downloaded has blank holder criteria for a reason that is not the
        # rule-10 "moment later than the window" (e.g. the download stopped on a full disk): left out of training
        done = {t for (t,) in db.execute("SELECT token FROM transfers_done")}
        missing = ~df.coin.str.lower().isin(done)
        if missing.any():
            days = pd.to_datetime(df.ts[missing], unit="s").dt.strftime("%d %b")
            print(f"transfer logu indirilmemiş {int(missing.sum())} an eğitimde yok ({days.min()} – {days.max()})")
            df = df[~missing].reset_index(drop=True)
    live = set(paper.alert_features([paper.Trade(0, 0, 1, "a", 1, 1), paper.Trade(1, 1, 1, "b", 1, 1)], 1, K,
                                    None, None, math.nan)) | set(paper.HOLDER_FEATURES)
    missing = [c for c in cols if c not in live]
    if missing:
        raise SystemExit(f"bot bu kriterleri hesaplamıyor: {missing}")
    data_end = db.execute("SELECT MAX(ts) FROM trades").fetchone()[0]
    params = dict(max_iter=200, learning_rate=0.05, max_leaf_nodes=15, min_samples_leaf=40, random_state=0)
    if holder:
        y = df.t2x_h.notna()
        gbm = HistGradientBoostingClassifier(**params).fit(df[cols], y)
        data = export(gbm, cols)
    else:
        start = (data_end // rise_study.DAY + 1) * rise_study.DAY  # the day after the data: profit_study's model for it
        df = df[df.ts < start - 6 * 3600].reset_index(drop=True)
        y = df.t2x_h.notna() & (df.ts + 3600 * df.t2x_h.fillna(0) < start)
        gbm = profit_study.SeedMean(profit_study.SEEDS_2X, **params).fit(df[cols], y)
        data = export_mean(gbm.models, cols)
    recent = df[df.ts >= df.ts.max() - 2 * 86400]
    s_recent = gbm.predict_proba(recent[cols])[:, 1]
    data.update({"bar": float(np.percentile(s_recent, 100 * (1 - paper.TOP))), "trained_until": float(df.ts.max()),
                 "rows": int(len(df)), "positives": int(y.sum()), "k": K,
                 # typical values: an alert's reasons = the criteria whose typical value would lower its score most
                 "medians": {c: float(df[c].median()) for c in cols},
                 # what the top paper.TOP did in the walk-forward test, shown as the 2x chance: top 2 % 0.61 / holder
                 # 0.745 (PROJE.md §4.4 C, §4.6); top 5 % 0.51 (profit_study k=5) / holder 0.628 (§4.6)
                 "top_hit_rate": {0.02: (0.61, 0.745), 0.05: (0.51, 0.628)}[paper.TOP][int(holder)]})
    model = paper.Model(data)
    sample = df.sample(min(2000, len(df)), random_state=0)
    ours = np.array([model.score({c: row[c] for c in cols}) for _, row in sample.iterrows()])
    diff = float(np.abs(ours - gbm.predict_proba(sample[cols])[:, 1]).max())
    few = sample.iloc[:20]
    data["check"] = [[{c: None if pd.isna(row[c]) else float(row[c]) for c in cols}, float(p)]
                     for (_, row), p in zip(few.iterrows(), gbm.predict_proba(few[cols])[:, 1])]
    n_trees = sum(len(t) for _, t in model.parts)
    print(f"{len(df)} an (2x: {data['positives']}), {len(cols)} kriter, {n_trees} ağaç ({len(model.parts)} tohum) · başlangıç eşiği "
          f"(en iyi %{100 * paper.TOP:g}) {data['bar']:.4f} · sklearn ile en büyük fark {diff:.2e}")
    if diff > 1e-6:
        raise SystemExit("JSON model sklearn ile aynı sonucu vermiyor")

    # the bot's own feature code against the research table
    launch_ts = dict(db.execute("SELECT lower(token), ts FROM launches"))
    supply = {a.lower(): r for a, r in db.execute("SELECT addr, raw FROM supply") if r}
    worst = parity(db, df, launch_ts, supply)
    bad = {c: v for c, v in worst.items() if v > 1e-6}
    print("canlı kriter hesabı ↔ araştırma (en büyük göreli fark):",
          ", ".join(f"{c} {v:.1e}" for c, v in sorted(worst.items(), key=lambda x: -x[1])[:6]))
    if bad:
        raise SystemExit(f"canlı kriter hesabı araştırmadan farklı: {bad}")
    if holder:
        hw = holder_parity(db, df)
        print("canlı holder hesabı ↔ araştırma (en büyük göreli fark):",
              ", ".join(f"{c} {v:.1e}" for c, v in sorted(hw.items(), key=lambda x: -x[1])))
        bad = {c: v for c, v in hw.items() if v > 1e-6}
        if bad:
            raise SystemExit(f"canlı holder hesabı araştırmadan farklı: {bad}")
        (ROOT / "rhscanner" / "paper_model_h.json").write_text(json.dumps(data, separators=(",", ":")))
        print("yazıldı: paper_model_h.json")
        return

    if out:
        out.write_text(json.dumps(data, separators=(",", ":")))
        print(f"yazıldı: {out}")
        return

    # the first buyers' record as of the data's end (outcome: 2x within 1 h of the 5th-buyer moment)
    traders = dict(db.execute("SELECT id, addr FROM names WHERE kind = 'trader'"))
    k5 = w[(w.k == K) & (w.ts <= data_end - 3600)]
    book: dict[str, list[int]] = {}
    for f, h in zip(k5.first3.fillna(""), (k5.t2x_h.fillna(99) <= 1)):
        for x in f.split(","):
            if x:
                a = traders[int(x)].lower()
                n, k = book.get(a, [0, 0])
                book[a] = [n + 1, k + int(h)]
    (ROOT / "rhscanner" / "paper_model.json").write_text(json.dumps(data, separators=(",", ":")))
    (ROOT / "rhscanner" / "paper_book.json").write_text(json.dumps(book, separators=(",", ":")))
    print(f"yazıldı: paper_model.json, paper_book.json ({len(book)} cüzdan)")


if __name__ == "__main__":
    main()
