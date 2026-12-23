from data.generate_data import generate
from src.preprocessing import prepare
from src.model import analyze


def test_future_prices_do_not_change_history():
    d = generate()
    a = analyze(prepare(d), "15 bps", 10)["detail"]
    d.loc[d.day >= 600, ["open", "close", "high", "low"]] *= 1.6
    b = analyze(prepare(d), "15 bps", 10)["detail"]
    assert a.loc[a.day < 600].equals(b.loc[b.day < 600])
    assert a.loc[600, "position"] == b.loc[600, "position"]
    expected = (
        (d.close.rolling(10).mean() > d.close.rolling(30).mean())
        .shift(1)
        .iloc[120:600]
        .astype(int)
    )
    assert a.loc[120:599, "position"].equals(expected)


def test_constant_prices():
    d = generate()
    d[["open", "close", "high", "low"]] = 100.0
    result = analyze(prepare(d), "0 bps", 10)
    assert (result["comparison"].iloc[:, :2] == 0).all().all()
