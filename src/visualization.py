import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st


def charts(result: dict, view: pd.DataFrame, stage: str):
    price = go.Figure(
        go.Candlestick(
            x=view.day, open=view.open, high=view.high, low=view.low, close=view.close, name="OHLC"
        )
    )
    for ma in ("fast", "slow"):
        price.add_scatter(x=view.day, y=view[ma], name=ma + " average", mode="lines")
    for action, shape in [("Buy", "triangle-up"), ("Sell", "triangle-down")]:
        trades = view[view.action == action]
        price.add_scatter(
            x=trades.day,
            y=trades.open,
            name=action + " at open",
            mode="markers",
            marker=dict(size=12, symbol=shape),
        )
    st.plotly_chart(
        price.update_layout(
            title="Price and executions · fictional $",
            xaxis_rangeslider_visible=False,
        )
    )
    st.plotly_chart(
        px.line(
            view,
            x="day",
            y=["equity", "benchmark_equity"],
            title="Marked-to-close account value · $",
            line_dash="variable",
        )
    )
    if stage != "Executive overview":
        st.plotly_chart(
            px.line(
                view,
                x="day",
                y=["drawdown", "benchmark_drawdown"],
                title="Fraction below high-water mark",
                line_dash="variable",
            )
        )
    st.subheader("Execution ledger")
    trades = view[view.action != "Hold"][
        ["day", "action", "open", "turnover", "fee_usd", "equity"]
    ]
    if trades.empty:
        st.info("No executions in the selected period.")
    st.dataframe(trades, hide_index=True)
