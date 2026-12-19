import pytest

from src.analytics.analytics import align_series


def make_series(dates):
    return [{"date": date, "close": 100.0} for date in dates]


def test_identical_dates():
    prices = make_series(
        [
            "2026-01-05",
            "2026-01-06",
        ]
    )

    a, b, benchmark = align_series(prices, prices, prices)

    assert len(a) == len(b) == len(benchmark) == 2


def test_missing_dates():
    thales = make_series(
        [
            "2026-01-05",
            "2026-01-06",
            "2026-01-07",
        ]
    )

    lvmh = make_series(
        [
            "2026-01-05",
            "2026-01-07",
        ]
    )

    benchmark = make_series(
        [
            "2026-01-05",
            "2026-01-06",
            "2026-01-07",
        ]
    )

    a, b, index = align_series(thales, lvmh, benchmark)

    expected = ["2026-01-05", "2026-01-07"]

    assert [row["date"] for row in a] == expected
    assert [row["date"] for row in b] == expected
    assert [row["date"] for row in index] == expected


def test_chronological_order():
    prices = make_series(
        [
            "2026-01-07",
            "2026-01-05",
            "2026-01-06",
        ]
    )

    a, _, _ = align_series(prices, prices, prices)

    assert a[0]["date"] == "2026-01-05"
    assert a[-1]["date"] == "2026-01-07"


def test_no_common_dates():
    thales = make_series(["2026-01-05"])
    lvmh = make_series(["2026-01-06"])
    benchmark = make_series(["2026-01-07"])

    with pytest.raises(ValueError):
        align_series(thales, lvmh, benchmark)


def test_insufficient_observations():
    prices = make_series(["2026-01-05"])

    with pytest.raises(ValueError):
        align_series(prices, prices, prices)
