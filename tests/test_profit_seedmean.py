import sys
from pathlib import Path

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import profit_study  # noqa: E402


def test_seed_mean_is_the_mean_of_the_seeds_and_repeatable():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(12000, 3))  # > 10k rows: early stopping (seeded validation share) is on
    y = (X[:, 0] + rng.normal(size=12000) > 0).astype(int)
    p = dict(max_iter=30, learning_rate=0.1, max_leaf_nodes=7, min_samples_leaf=40)
    m = profit_study.SeedMean([0, 1, 2], **p).fit(X, y)
    one = [HistGradientBoostingClassifier(**p, random_state=s).fit(X, y).predict_proba(X[:50]) for s in (0, 1, 2)]
    assert np.allclose(m.predict_proba(X[:50]), np.mean(one, axis=0))
    assert np.array_equal(m.predict_proba(X[:50]), profit_study.SeedMean([0, 1, 2], **p).fit(X, y).predict_proba(X[:50]))
    assert len(list(profit_study.SEEDS_2X)) == 10


def test_x5w_label_is_the_exams_5x():
    """profit_study.hit5x (the x5w model's label, PROJE.md §4.16l) = scorecard.path_of's 5x on the same trades."""
    import scorecard

    rng = np.random.default_rng(1)
    for _ in range(300):
        n = 40
        ts = np.sort(rng.choice(np.arange(0, 4 * 3600), n, replace=False)).astype(float)
        side = (rng.random(n) < 0.7).astype(float)
        side[0] = 1
        amount = rng.choice([0.0, 1.0], n, p=[0.05, 0.95])
        usd = np.exp(rng.normal(0, 1.2, n)) * rng.choice([0.0, 1.0], n, p=[0.05, 0.95])
        usd[0], amount[0] = 1.0, 1.0
        t0 = float(ts[rng.integers(0, 10)])
        tr = np.column_stack([ts, np.arange(n), side, usd, amount])
        want = scorecard.path_of(tr, t0, 10)["t5"] is not None
        assert profit_study.hit5x(ts, side, usd, amount, t0) == want
