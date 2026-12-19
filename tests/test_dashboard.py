import pytest

from src.app.dashboard import (
    build_market_snapshot,
    create_figure,
    filter_period,
)


@pytest.fixture
def market_data():
    dates = [
        "2026-01-05",
        "2026-01-06",
        "2026-01-07",
    ]

    return {
        "HO.PA": [
            {"date": date, "ticker": "HO.PA", "close": price}
            for date, price in zip(
                dates,
                [250.0, 255.0, 260.0],
                strict=True,
            )
        ],
        "MC.PA": [
            {"date": date, "ticker": "MC.PA", "close": price}
            for date, price in zip(
                dates,
                [600.0, 606.0, 612.0],
                strict=True,
            )
        ],
        "^FCHI": [
            {"date": date, "ticker": "^FCHI", "close": price}
            for date, price in zip(
                dates,
                [8000.0, 8080.0, 8160.0],
                strict=True,
            )
        ],
    }


def test_market_snapshot(market_data):
    snapshot = build_market_snapshot(
        "1y",
        market_data=market_data,
    )

    assert snapshot["observations"] == 3

    assert snapshot["returns"]["HO.PA"] == pytest.approx(4.0)
    assert snapshot["returns"]["MC.PA"] == pytest.approx(2.0)
    assert snapshot["returns"]["^FCHI"] == pytest.approx(2.0)


def test_comparison_chart(market_data):
    snapshot = build_market_snapshot(
        "1y",
        market_data=market_data,
    )

    figure = create_figure(snapshot)

    assert len(figure.data) == 3

    for trace in figure.data:
        assert trace.y[0] == pytest.approx(100.0)


def test_period_filter():
    series = [
        {"date": "2026-01-05", "close": 100.0},
        {"date": "2026-03-05", "close": 105.0},
        {"date": "2026-03-20", "close": 110.0},
    ]

    result = filter_period(series, "1m")

    assert len(result) == 2

    assert result[0]["date"] == "2026-03-05"


def test_invalid_period():
    with pytest.raises(ValueError, match="Invalid period"):
        filter_period([], "invalid")


def test_insufficient_data(market_data):
    market_data["HO.PA"] = market_data["HO.PA"][:1]

    with pytest.raises(ValueError):
        build_market_snapshot(
            "1y",
            market_data=market_data,
        )


def test_risk_indicators(market_data):
    snapshot = build_market_snapshot(
        "1y",
        market_data=market_data,
    )

    assert snapshot["volatility"]["HO.PA"] is not None

    assert snapshot["drawdown"]["HO.PA"] == pytest.approx(0.0)


def test_correlations(market_data):
    snapshot = build_market_snapshot(
        "1y",
        market_data=market_data,
    )

    assert len(snapshot["correlations"]) == 3

    for value in snapshot["correlations"].values():
        assert value is not None
        assert abs(value) <= 1 + 1e-12


def test_unavailable_risk_indicators(market_data):
    short_data = {ticker: prices[:2] for ticker, prices in market_data.items()}

    snapshot = build_market_snapshot(
        "1y",
        market_data=short_data,
    )

    assert snapshot["volatility"]["HO.PA"] is None
    assert snapshot["correlations"]["Thales / LVMH"] is None
