import pandas as pd


def prepare(raw: pd.DataFrame) -> pd.DataFrame:
    if (
        not raw.day.is_monotonic_increasing
        or not raw.day.is_unique
        or (raw[["open", "high", "low", "close"]] <= 0).any().any()
    ):
        raise ValueError("Prices must be positive and days unique and chronological.")
    return raw.assign(
        overnight=raw.open / raw.close.shift().fillna(raw.open.iloc[0]) - 1,
        intraday=raw.close / raw.open - 1,
    )
