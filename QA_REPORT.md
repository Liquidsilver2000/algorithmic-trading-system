# Algorithmic Trading System · quality review

**READY FOR OWNER REVIEW** · 2026-12-21 · Windows x64, CPython 3.11.16. Independent source copy, one freshly installed project environment and a fresh notebook kernel. No Git revision was created. Linux execution was outside the observed environment.

| Check | Expected | Observed | Status | Evidence |
|---|---|---|---|---|
| installation | Install from pinned development requirements | pip install -r requirements-dev.txt | PASS | requirements-dev.txt |
| dependencies | Compatible installation | python -m pip check | PASS | No broken requirements found |
| syntax | Compilable Python | python -m compileall -q app.py src data tests | PASS | Source tree |
| pytest | Project-specific assertions pass | 6 passed in 1.34s | PASS | tests/ |
| ruff | Clean static checks | python -m ruff check . | PASS | Source and notebook |
| notebook | Generation through guided evaluation executes | Fresh kernel executed exploratory_analysis.ipynb | PASS | notebooks/verify.py |
| results | Fixed-sample comparison | Seed 42, scale 1; current and guided settings below | PASS | src/model.py |
| launch | Local service responds | http://127.0.0.1:8517 | PASS | Streamlit health endpoint |
| desktop | 1440 × 900 workflow and modal | All stages; Escape, focus return, close control and page width | PASS | assets/screenshots/dashboard-desktop.png |
| mobile | 390 × 844 workflow and modal | All stages; Escape, focus return, close control and page width | PASS | assets/screenshots/dashboard-mobile.png |
| server_log | No uncaught application error | Inspected server output | PASS | Isolated launch |

## Numerical audit

Independent sequential accounting reconciles each fee to opening equity × absolute position change × 0.0015. The 880 evaluated sessions incur $396.08 in strategy fees. A flat path has zero gross return. Changing prices from day 600 preserves earlier positions and equity.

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

## Interaction and repository review

AppTest changes the seed, decision and detail selection, visits every stage, then verifies the restored default KPIs. Export tests compare selected keys and values after a CSV round trip and parse the JSON settings. Browser checks use reduced motion and verify page width at each stage. The source copy runs without neighboring projects, credentials or downloaded runtime data. Local documentation and screenshot links are relative.

## Findings

No blocking failure remains in the executed checks.

The earlier cross-project placeholder tests and results are superseded. Remaining modeling limits: Synthetic paths, frictionless fills at the fictional open, full reinvestment and perfect liquidity limit interpretation. All returns are hypothetical.

## Browser downloads and boundaries

Chromium changed the decision to **15 bps** and selected **Period 1**. The downloaded JSON reproduced the three displayed metrics (-31.40, -33.14, 32.00). All 100 downloaded CSV rows matched a fresh calculation, including column values, ordering and IDs. Reset restored the original three values and the All selection.

Scale 0.5 with seed 0 generated 500 records. Scale 2 with seed 99999 generated 2,000. The most stressful decision option ran at both ends of the numerical control. The output contained 380 and 1,880 detail rows respectively.

## Reproduction

Windows 11 build 26300, AMD64. Run these commands from this project’s root using its installed environment. The clean-source audit used the same interpreter against a temporary copy.

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe notebooks/verify.py
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8517
```

All relative Markdown file links and the three PNG dimensions were verified. The application disables Streamlit usage telemetry in its local config. Desktop and mobile denote Chromium viewport sizes. Native mobile devices, screen readers and Linux were outside the test matrix.
