import numpy as np
import pandas as pd


def generate(seed: int = 42, scale: float = 1.0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    n = round(1000 * scale)
    regime = (np.arange(n) // 120) % 3
    vol = np.choose(regime, [0.008, 0.016, 0.011])
    drift = np.choose(regime, [0.0009, -0.00075, 0.0])
    gap = rng.normal(0, vol * 0.28)
    intraday = rng.normal(drift, vol)
    close = 100 * np.exp(np.cumsum(gap + intraday))
    opening = close / np.exp(intraday)
    return pd.DataFrame(
        dict(
            day=np.arange(n),
            open=opening,
            close=close,
            high=np.maximum(opening, close) * np.exp(abs(rng.normal(0, vol * 0.35))),
            low=np.minimum(opening, close) * np.exp(-abs(rng.normal(0, vol * 0.35))),
            regime=np.choose(regime, ["Rising drift", "Falling drift", "Sideways drift"]),
        )
    )
