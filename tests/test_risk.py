import pytest

from src.analytics.analytics import (
    calculate_annualized_volatility,
    calculate_correlation,
    calculate_max_drawdown,
)


def make_prices(values):
    return [
        {
            "date": f"2026-01-{i + 5:02d}",
            "ticker": "HO.PA",
            "close": value,
        }
        for i, value in enumerate(values)
    ]


def test_annualized_volatility():
    prices = make_prices([100.0, 110.0, 110.0])

    result = calculate_annualized_volatility(prices)

    assert result == pytest.approx(112.25, abs=0.01)


def test_insufficient_volatility_data():
    prices = make_prices([100.0, 110.0])

    with pytest.raises(ValueError):
        calculate_annualized_volatility(prices)


def test_max_drawdown():
    prices = make_prices([100.0, 120.0, 90.0, 110.0])

    assert calculate_max_drawdown(prices) == pytest.approx(25.0)


def test_no_drawdown():
    prices = make_prices([100.0, 110.0, 120.0])

    assert calculate_max_drawdown(prices) == pytest.approx(0.0)


def test_positive_correlation():
    prices_a = make_prices([100.0, 110.0, 110.0])
    prices_b = make_prices([200.0, 220.0, 220.0])

    result = calculate_correlation(prices_a, prices_b)

    assert result == pytest.approx(1.0)


def test_negative_correlation():
    prices_a = make_prices([100.0, 110.0, 110.0])
    prices_b = make_prices([100.0, 100.0, 110.0])

    result = calculate_correlation(prices_a, prices_b)

    assert result == pytest.approx(-1.0)


def test_unaligned_correlation():
    prices_a = make_prices([100.0, 110.0, 120.0])
    prices_b = make_prices([200.0, 220.0, 240.0])

    prices_b[0]["date"] = "2026-01-01"

    with pytest.raises(ValueError):
        calculate_correlation(prices_a, prices_b)


def test_constant_returns():
    prices_a = make_prices([100.0, 100.0, 100.0])
    prices_b = make_prices([100.0, 110.0, 120.0])

    with pytest.raises(ValueError):
        calculate_correlation(prices_a, prices_b)
