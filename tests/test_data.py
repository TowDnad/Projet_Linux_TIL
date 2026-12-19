import pandas as pd
import pytest

from src.data.normalization import normalize_history


def test_normalization():
    history = pd.DataFrame(
        {"Close": [250.0, 255.0]},
        index=pd.to_datetime(["2026-01-05", "2026-01-06"]),
    )

    result = normalize_history(history, "HO.PA")

    assert result[0] == {
        "date": "2026-01-05",
        "ticker": "HO.PA",
        "close": 250.0,
    }


def test_invalid_prices():
    history = pd.DataFrame(
        {"Close": [250.0, float("nan"), -10.0, 0.0]},
        index=pd.date_range("2026-01-05", periods=4),
    )

    result = normalize_history(history, "HO.PA")

    assert len(result) == 1


def test_chronological_order():
    history = pd.DataFrame(
        {"Close": [255.0, 250.0]},
        index=pd.to_datetime(["2026-01-06", "2026-01-05"]),
    )

    result = normalize_history(history, "HO.PA")

    assert result[0]["date"] == "2026-01-05"


def test_duplicate_dates():
    history = pd.DataFrame(
        {"Close": [250.0, 255.0]},
        index=pd.to_datetime(["2026-01-05", "2026-01-05"]),
    )

    result = normalize_history(history, "HO.PA")

    assert len(result) == 1
    assert result[0]["close"] == 255.0


def test_no_valid_observations():
    history = pd.DataFrame(
        {"Close": [float("nan")]},
        index=pd.to_datetime(["2026-01-05"]),
    )

    with pytest.raises(ValueError, match="No valid observations"):
        normalize_history(history, "HO.PA")


def test_sample_data():
    sample = pd.read_csv(
        "data/sample/prices.csv",
        parse_dates=["date"],
    )

    for ticker in ["HO.PA", "MC.PA", "^FCHI"]:
        history = sample[sample["ticker"] == ticker]
        history = history.set_index("date")
        history = history.rename(columns={"close": "Close"})

        result = normalize_history(history, ticker)

        assert len(result) == 3
        assert result[0]["ticker"] == ticker
