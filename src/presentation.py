import pandas as pd
import plotly.express as px
import streamlit as st

TITLE = "Algorithmic Trading System"
SERIES = "Fictional markets"
QUESTION = "How much of a crossover strategy’s hypothetical return survives trading fees?"
ACTION = "Compare zero and 15 basis points per unit of turnover on the same price path."
SUMMARY = "Audit a long-or-cash strategy alongside a buy-and-hold account through synthetic market regimes."
DATA = "1,000 fictional sessions alternate among three volatility and drift regimes. Independent overnight gaps and intraday log returns generate positive OHLC prices. There are no missing prices."
PREP = "Calculate close-to-open and open-to-close returns separately. Reserve the first 120 sessions as warm-up for all supported window lengths."
METHOD = "A walk-forward signal compares fast and three-times-longer rolling means through yesterday’s close. Rebalance at today’s open after any overnight move. Deduct a fee on traded equity, apply the intraday return, and mark both $10,000 accounts at the close. No terminal liquidation is assumed."
INSIGHT = "Whipsaws generate repeated fees when prices oscillate around a crossover. The execution ledger identifies exactly which days incur costs."
LIMIT = "Synthetic paths, frictionless fills at the fictional open, full reinvestment and perfect liquidity limit interpretation. All returns are hypothetical."
FUTURE = "Model a bid–ask spread and bootstrap paths across additional seeds."
DECISION = "Fee per unit of turnover"
OPTIONS = ["0 bps", "15 bps", "50 bps"]
SETTING = "Fast moving-average window (sessions)"
RANGE = [3, 40, 10, 1]
SELECT = "block"
FILTER = "Walk-forward reporting period"
DIGITS = 2


def preview(prepared):
    return prepared


def explore(raw: pd.DataFrame):
    st.plotly_chart(px.box(raw, x="regime", y="close", title="Closing prices by simulated regime"))


def interpret(result: dict) -> str:
    scores = result["comparison"]
    return f"The crossover returned {scores.iloc[0, 0]:.2f}% against {scores.iloc[1, 0]:.2f}% for buy and hold. The strategy incurred ${result['detail'].fee_usd.sum():,.2f} in execution fees."
