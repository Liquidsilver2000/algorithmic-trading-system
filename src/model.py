import numpy as np
import pandas as pd
from src.evaluation import score


def ledger(sample: pd.DataFrame, position: pd.Series, bps: int) -> pd.DataFrame:
    d = sample.copy()
    d["position"] = position
    prior = position.shift().fillna(0)
    change = position - prior
    d["turnover"] = change.abs()
    d["action"] = np.select([change.gt(0), change.lt(0)], ["Buy", "Sell"], default="Hold")
    opening_factor = 1 + prior * d.overnight
    after_fee = 1 - d.turnover * bps / 10000
    d["equity"] = 10000 * (opening_factor * after_fee * (1 + d.position * d.intraday)).cumprod()
    d["fee_usd"] = d.equity.shift().fillna(10000) * opening_factor * (1 - after_fee)
    d["drawdown"] = d.equity / d.equity.cummax().clip(lower=10000) - 1
    return d


def analyze(sample: pd.DataFrame, decision: str, setting: int) -> dict:
    fee = int(decision.split()[0])
    d = sample.assign(
        fast=sample.close.rolling(setting).mean(), slow=sample.close.rolling(3 * setting).mean()
    )
    # Warmups use earlier data; each subsequent session is one walk-forward decision.
    position = (d.fast > d.slow).shift(1, fill_value=False).astype(int)
    d = d.iloc[120:].copy()
    d["block"] = ["Period " + str(1 + i // 100) for i in range(len(d))]
    plan = ledger(d, position.loc[d.index], fee)
    hold = ledger(d, pd.Series(1, index=d.index), fee)
    plan["benchmark_equity"] = hold.equity
    plan["benchmark_drawdown"] = hold.drawdown
    return dict(
        detail=plan,
        comparison=pd.DataFrame(
            [score(plan), score(hold)], index=["Lagged crossover", "Buy and hold"]
        ),
    )
