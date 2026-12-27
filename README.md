# Algorithmic Trading System

How much of a crossover strategy’s hypothetical return survives trading fees? Compare zero and 15 basis points per unit of turnover on the same price path.

**Author** Sital Nayee · Constellations of Intelligence · Synthetic demonstration

## Executive summary

Audit a long-or-cash strategy alongside a buy-and-hold account through synthetic market regimes. Whipsaws generate repeated fees when prices oscillate around a crossover. The execution ledger identifies exactly which days incur costs.

## Data and analytical workflow

1,000 fictional sessions alternate among three volatility and drift regimes. Independent overnight gaps and intraday log returns generate positive OHLC prices. There are no missing prices.

Calculate close-to-open and open-to-close returns separately. Reserve the first 120 sessions as warm-up for all supported window lengths. A walk-forward signal compares fast and three-times-longer rolling means through yesterday’s close. Rebalance at today’s open after any overnight move. Deduct a fee on traded equity, apply the intraday return, and mark both $10,000 accounts at the close. No terminal liquidation is assumed.

```mermaid
flowchart LR
  A[Synthetic inputs] --> B[Preparation] --> C[Model and baseline] --> D[Evaluation] --> E[Scenario comparison]
```

Use Scenario controls to set the seed, scale and decision. Workflow opens nine analysis stages. The detail selector filters the plots and exported CSV. JSON records the run settings. View Case Study explains the current result.

## Installation and launch

Use Python 3.11 from the repository root. Dependencies are pinned in the requirements files.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python -m streamlit run app.py --server.port 8517
```

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m streamlit run app.py --server.port 8517
```

## Testing

Activate the environment (PowerShell: `.\.venv\Scripts\Activate.ps1`) and run from this directory. The notebook also supports a kernel started in `notebooks/`.

```sh
python -m pip check
python -m pytest -q
python -m ruff check .
python notebooks/verify.py
```

## Architecture

Streamlit serves the dashboard from `app.py` using the local `.streamlit/` theme. NumPy and pandas power `data/` and `src/`. Plotly draws interactive views. The backtest uses NumPy and pandas for session-by-session accounting. `tests/` exercises algorithms and UI behavior. `notebooks/` reproduces the analysis. `assets/screenshots/` contains browser evidence when captured.

## Limitations and future work

Synthetic paths, frictionless fills at the fictional open, full reinvestment and perfect liquidity limit interpretation. All returns are hypothetical. Model a bid–ask spread and bootstrap paths across additional seeds.

[Methodology](docs/methodology.md) · [Field dictionary](docs/data_dictionary.md) · [Validation report](QA_REPORT.md)

## Reproduced findings

Python 3.11, seed 42, scale 1, default fast moving-average window (sessions).

```text
1000 generated rows
0 bps
The crossover returned -28.03% against -77.90% for buy and hold. The strategy incurred $0.00 in execution fees.
                  Net return (%)  Worst drawdown (%)  One-way turnover (×)
Lagged crossover        -28.0290            -29.9518                  32.0
Buy and hold            -77.9042            -80.0050                   1.0
15 bps
The crossover returned -31.40% against -77.94% for buy and hold. The strategy incurred $396.08 in execution fees.
                  Net return (%)  Worst drawdown (%)  One-way turnover (×)
Lagged crossover        -31.4045            -33.1368                  32.0
Buy and hold            -77.9373            -80.0050                   1.0
```

![Dashboard at desktop width](assets/screenshots/dashboard-desktop.png)


![Analytical workflow](assets/screenshots/02_analytical_workflow.png)

*Analytical workflow: representative analytical results from the application.*
[Mobile dashboard](assets/screenshots/dashboard-mobile.png) · [Guided comparison](assets/screenshots/guided-comparison.png)
