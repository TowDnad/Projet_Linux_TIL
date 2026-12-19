import math

import pandas as pd


def normalize_history(history, ticker):
    """Convert historical prices into canonical market observations."""

    if "Close" not in history.columns:
        raise ValueError(f"Missing closing prices for {ticker}")

    observations = {}

    for date, row in history.iterrows():
        if pd.isna(date):
            continue

        try:
            close = float(row["Close"])
        except (TypeError, ValueError):
            continue

        if not math.isfinite(close) or close <= 0:
            continue

        date_string = date.strftime("%Y-%m-%d")

        observations[date_string] = {
            "date": date_string,
            "ticker": ticker,
            "close": close,
        }

    if not observations:
        raise ValueError(f"No valid observations for {ticker}")

    return [observations[date] for date in sorted(observations)]
