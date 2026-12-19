import math
from statistics import correlation, stdev


def index_by_date(prices):
    """Index market observations by date."""

    return {row["date"]: row for row in prices}


def align_series(instrument_a, instrument_b, benchmark):
    """Align three financial series on common dates."""

    a_by_date = index_by_date(instrument_a)
    b_by_date = index_by_date(instrument_b)
    benchmark_by_date = index_by_date(benchmark)

    common_dates = sorted(set(a_by_date) & set(b_by_date) & set(benchmark_by_date))

    if len(common_dates) < 2:
        raise ValueError("At least two common observation dates are required")

    aligned_a = [a_by_date[date] for date in common_dates]

    aligned_b = [b_by_date[date] for date in common_dates]

    aligned_benchmark = [benchmark_by_date[date] for date in common_dates]

    return aligned_a, aligned_b, aligned_benchmark


def validate_prices(prices):
    """Validate closing prices before financial calculations."""

    if len(prices) < 2:
        raise ValueError("At least two observations are required")

    try:
        closes = [float(row["close"]) for row in prices]
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("Invalid closing price") from exc

    for close in closes:
        if not math.isfinite(close) or close <= 0:
            raise ValueError("Invalid closing price")

    return closes


def calculate_daily_returns(prices):
    """Calculate returns between consecutive observations."""

    closes = validate_prices(prices)

    return [(closes[i] / closes[i - 1] - 1) * 100 for i in range(1, len(closes))]


def calculate_period_return(prices):
    """Calculate the total return over the observation period."""

    closes = validate_prices(prices)

    return (closes[-1] / closes[0] - 1) * 100


def calculate_base_100(prices):
    """Normalize financial prices to a base 100."""

    closes = validate_prices(prices)

    first_close = closes[0]

    return [
        {
            "date": row["date"],
            "ticker": row["ticker"],
            "value": close / first_close * 100,
        }
        for row, close in zip(prices, closes, strict=True)
    ]


def calculate_cumulative_performance(prices):
    """Calculate cumulative performance in percentage."""

    base_100 = calculate_base_100(prices)

    return [
        {
            "date": row["date"],
            "ticker": row["ticker"],
            "value": row["value"] - 100,
        }
        for row in base_100
    ]


def calculate_relative_performance(
    instrument_return,
    benchmark_return,
):
    """Calculate relative performance in percentage points."""

    return instrument_return - benchmark_return


def calculate_annualized_volatility(prices):
    """Calculate annualized volatility in percentage."""

    returns = calculate_daily_returns(prices)

    if len(returns) < 2:
        raise ValueError("At least three prices are required")

    daily_volatility = stdev(returns)

    return daily_volatility * math.sqrt(252)


def calculate_max_drawdown(prices):
    """Calculate maximum drawdown as a positive percentage."""

    closes = validate_prices(prices)

    peak = closes[0]
    max_drawdown = 0.0

    for close in closes:
        peak = max(peak, close)

        drawdown = (1 - close / peak) * 100

        max_drawdown = max(max_drawdown, drawdown)

    return max_drawdown


def calculate_correlation(prices_a, prices_b):
    """Calculate Pearson correlation between aligned returns."""

    dates_a = [row["date"] for row in prices_a]
    dates_b = [row["date"] for row in prices_b]

    if dates_a != dates_b:
        raise ValueError("Financial series must be aligned")

    returns_a = calculate_daily_returns(prices_a)
    returns_b = calculate_daily_returns(prices_b)

    if len(returns_a) < 2:
        raise ValueError("At least three prices are required")

    if len(set(returns_a)) < 2 or len(set(returns_b)) < 2:
        raise ValueError("Correlation requires non-constant returns")

    return correlation(returns_a, returns_b)
