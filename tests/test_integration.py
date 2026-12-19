from pathlib import Path

import pandas as pd
import pytest

from src.app import dashboard
from src.data import yahoo_provider


@pytest.fixture
def offline_provider(monkeypatch):
    """Replace Yahoo Finance history with local sample data."""

    sample_path = Path(__file__).resolve().parents[1] / "data/sample/prices.csv"

    sample = pd.read_csv(
        sample_path,
        parse_dates=["date"],
    )

    def fake_history(ticker, *args, **kwargs):
        history = sample[sample["ticker"] == ticker]

        history = history.set_index("date")

        return history.rename(columns={"close": "Close"})

    monkeypatch.setattr(
        yahoo_provider,
        "fetch_yahoo_history",
        fake_history,
    )


def test_financial_integration(offline_provider):
    snapshot = dashboard.build_market_snapshot("1y")

    assert snapshot["observations"] == 3

    assert snapshot["returns"]["HO.PA"] == pytest.approx(4.0)
    assert snapshot["returns"]["MC.PA"] == pytest.approx(2.0)
    assert snapshot["returns"]["^FCHI"] == pytest.approx(2.0)

    assert snapshot["relative"]["HO.PA"] == pytest.approx(2.0)
    assert snapshot["relative"]["MC.PA"] == pytest.approx(0.0)


def test_dashboard_offline(offline_provider):
    figure, metrics, correlations, status = dashboard.update_dashboard("1y")

    assert len(figure.data) == 3
    assert len(metrics) == 3
    assert len(correlations) == 3

    assert "3 common observations" in status

    for trace in figure.data:
        assert trace.y[0] == pytest.approx(100.0)


def test_period_recalculation():
    dates = [
        "2026-01-05",
        "2026-06-05",
        "2026-06-15",
    ]

    market_data = {
        ticker: [
            {
                "date": date,
                "ticker": ticker,
                "close": price,
            }
            for date, price in zip(
                dates,
                [100.0, 120.0, 132.0],
                strict=True,
            )
        ]
        for ticker in ["HO.PA", "MC.PA", "^FCHI"]
    }

    annual = dashboard.build_market_snapshot(
        "1y",
        market_data=market_data,
    )

    monthly = dashboard.build_market_snapshot(
        "1m",
        market_data=market_data,
    )

    assert annual["observations"] == 3
    assert monthly["observations"] == 2

    assert annual["returns"]["HO.PA"] == pytest.approx(32.0)
    assert monthly["returns"]["HO.PA"] == pytest.approx(10.0)

    assert monthly["base_100"]["HO.PA"][0]["value"] == pytest.approx(100.0)


def test_missing_date_integration(offline_provider):
    market_data = {
        ticker: yahoo_provider.fetch_yahoo_prices(ticker) for ticker in ["HO.PA", "MC.PA", "^FCHI"]
    }

    market_data["MC.PA"] = [
        market_data["MC.PA"][0],
        market_data["MC.PA"][-1],
    ]

    snapshot = dashboard.build_market_snapshot(
        "1y",
        market_data=market_data,
    )

    assert snapshot["observations"] == 2

    assert snapshot["excluded"]["HO.PA"] == 1
    assert snapshot["excluded"]["^FCHI"] == 1

    assert snapshot["returns"]["HO.PA"] == pytest.approx(4.0)


def test_provider_unavailable(monkeypatch):
    def unavailable_provider(*args, **kwargs):
        raise RuntimeError("Yahoo Finance unavailable")

    monkeypatch.setattr(
        dashboard,
        "fetch_yahoo_prices",
        unavailable_provider,
    )

    figure, metrics, correlations, status = dashboard.update_dashboard("1y")

    assert len(figure.data) == 0
    assert metrics == []
    assert correlations == []

    assert "Yahoo Finance unavailable" in status
