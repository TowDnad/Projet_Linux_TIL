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
