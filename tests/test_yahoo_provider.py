import pandas as pd
import pytest

from src.data import yahoo_provider


@pytest.mark.parametrize(
    "ticker",
    ["HO.PA", "MC.PA", "^FCHI"],
)
def test_fetch_yahoo_history(monkeypatch, ticker):
    expected = pd.DataFrame(
        {"Close": [100.0, 105.0]},
        index=pd.to_datetime(["2026-01-05", "2026-01-06"]),
    )

    class FakeTicker:
        def history(self, **kwargs):
            assert kwargs["period"] == "1y"
            assert kwargs["interval"] == "1d"
            assert kwargs["auto_adjust"] == (ticker != "^FCHI")
            return expected

    monkeypatch.setattr(
        yahoo_provider.yf,
        "Ticker",
        lambda symbol: FakeTicker(),
    )

    result = yahoo_provider.fetch_yahoo_history(ticker)

    assert len(result) == 2
    assert result["Close"].iloc[0] == 100.0


def test_unknown_ticker():
    with pytest.raises(ValueError, match="Unknown ticker"):
        yahoo_provider.fetch_yahoo_history("INVALID")


def test_empty_history(monkeypatch):
    class FakeTicker:
        def history(self, **kwargs):
            return pd.DataFrame()

    monkeypatch.setattr(
        yahoo_provider.yf,
        "Ticker",
        lambda symbol: FakeTicker(),
    )

    with pytest.raises(ValueError, match="No market data"):
        yahoo_provider.fetch_yahoo_history("HO.PA")
