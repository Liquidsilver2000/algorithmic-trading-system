import numpy as np
from src.preprocessing import prepare
from src.model import analyze
from data.generate_data import generate


def test_fee_reconciliation_and_benchmark():
    d = prepare(generate())
    plan = analyze(d, "15 bps", 10)["detail"]
    value = 10000.0
    position = 0
    for r in plan.itertuples():
        if position:
            value *= 1 + r.overnight
        fee = value * abs(r.position - position) * 0.0015
        assert np.isclose(fee, r.fee_usd)
        value -= fee
        if r.position:
            value *= 1 + r.intraday
        position = r.position
    assert np.isclose(value, plan.equity.iloc[-1])
    assert np.isclose(
        10000 * 0.9985 * plan.close.iloc[-1] / plan.open.iloc[0], plan.benchmark_equity.iloc[-1]
    )
