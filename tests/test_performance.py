import pytest

from src.analytics.analytics import (
    calculate_base_100,
    calculate_cumulative_performance,
    calculate_daily_returns,
    calculate_period_return,
    calculate_relative_performance,
)


@pytest.fixture
def prices():
    return [
        {"date": "2026-01-05", "ticker": "HO.PA", "close": 250.0},
        {"date": "2026-01-06", "ticker": "HO.PA", "close": 255.0},
        {"date": "2026-01-07", "ticker": "HO.PA", "close": 260.0},
    ]


def test_daily_returns(prices):
    result = calculate_daily_returns(prices)

    assert len(result) == 2
    assert result[0] == pytest.approx(2.0)


def test_period_return(prices):
    assert calculate_period_return(prices) == pytest.approx(4.0)


def test_base_100(prices):
    result = calculate_base_100(prices)

    assert result[0]["value"] == pytest.approx(100.0)
    assert result[-1]["value"] == pytest.approx(104.0)


def test_cumulative_performance(prices):
    result = calculate_cumulative_performance(prices)

    assert result[0]["value"] == pytest.approx(0.0)
    assert result[-1]["value"] == pytest.approx(4.0)


def test_relative_performance():
    assert calculate_relative_performance(4, 2) == 2


def test_insufficient_prices():
    with pytest.raises(ValueError):
        calculate_period_return([])


@pytest.mark.parametrize("invalid_price", [0.0, -10.0, float("nan")])
def test_invalid_prices(prices, invalid_price):
    prices[0]["close"] = invalid_price

    with pytest.raises(ValueError):
        calculate_period_return(prices)
