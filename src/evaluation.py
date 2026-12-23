import pandas as pd


def score(path: pd.DataFrame) -> dict:
    return {
        "Net return (%)": 100 * (path.equity.iloc[-1] / 10000 - 1),
        "Worst drawdown (%)": 100 * path.drawdown.min(),
        "One-way turnover (×)": path.turnover.sum(),
    }
