# Methodology

1,000 fictional sessions alternate among three volatility and drift regimes. Independent overnight gaps and intraday log returns generate positive OHLC prices. There are no missing prices.

Calculate close-to-open and open-to-close returns separately. Reserve the first 120 sessions as warm-up for all supported window lengths.

A walk-forward signal compares fast and three-times-longer rolling means through yesterday’s close. Rebalance at today’s open after any overnight move. Deduct a fee on traded equity, apply the intraday return, and mark both $10,000 accounts at the close. No terminal liquidation is assumed.

Net return is ending equity divided by $10,000 minus one. Drawdown uses the highest previous account value including initial capital. One-way turnover sums absolute position changes. Fees apply on entry and exit for both accounts.

Whipsaws generate repeated fees when prices oscillate around a crossover. The execution ledger identifies exactly which days incur costs.

Synthetic paths, frictionless fills at the fictional open, full reinvestment and perfect liquidity limit interpretation. All returns are hypothetical.
