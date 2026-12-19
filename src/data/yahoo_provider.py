import yfinance as yf

from src.data.normalization import normalize_history

YAHOO_SYMBOLS = {
    "THALES": "HO.PA",
    "LVMH": "MC.PA",
    "CAC40": "^FCHI",
}

DEFAULT_PERIOD = "1y"
DEFAULT_INTERVAL = "1d"


def fetch_yahoo_history(
    ticker,
    period=DEFAULT_PERIOD,
    interval=DEFAULT_INTERVAL,
):
    """Retrieve historical market prices from Yahoo Finance."""

    if ticker not in YAHOO_SYMBOLS.values():
        raise ValueError(f"Unknown ticker: {ticker}")

    try:
        history = yf.Ticker(ticker).history(
            period=period,
            interval=interval,
            auto_adjust=ticker != "^FCHI",
        )
    except Exception as exc:
        raise RuntimeError(f"Yahoo Finance request failed for {ticker}") from exc

    if history.empty:
        raise ValueError(f"No market data available for {ticker}")

    if "Close" not in history.columns:
        raise ValueError(f"Missing closing prices for {ticker}")

    return history


def fetch_yahoo_prices(
    ticker,
    period=DEFAULT_PERIOD,
    interval=DEFAULT_INTERVAL,
):
    """Return normalized historical market observations."""

    history = fetch_yahoo_history(
        ticker,
        period=period,
        interval=interval,
    )

    return normalize_history(history, ticker)
