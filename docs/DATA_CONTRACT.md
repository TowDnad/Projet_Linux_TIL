\# MarketPulse - Data Contract



\## 1. Objective



Define a common data format between the data provider,

financial analytics and dashboard modules.



\## 2. Financial instruments



| Asset | Ticker | Unit |

|-------|--------|------|

| Thales | HO.PA | EUR |

| LVMH | MC.PA | EUR |

| CAC 40 | ^FCHI | Points |



\## 3. Canonical data format



Each market observation is represented by a dictionary.



| Field | Python type | Description |

|-------|-------------|-------------|

| date | str | Observation date, YYYY-MM-DD |

| ticker | str | Financial instrument symbol |

| close | float | Selected closing price |



Each financial series is represented by a list of dictionaries.



\## 4. Example



```python

\[

&#x20;   {"date": "2026-01-05", "ticker": "HO.PA", "close": 250.0},

&#x20;   {"date": "2026-01-06", "ticker": "HO.PA", "close": 255.0},

]

```



These values are fictional and are provided only

to illustrate the expected data format.



\## 5. Data validation rules



\- Dates must use the YYYY-MM-DD format.

\- Closing prices must be numeric, finite and strictly positive.

\- Duplicate dates must be removed within each financial series.

\- Missing or invalid observations must be excluded.

\- Observations must be sorted chronologically.

\- Price adjustment assumptions must be documented.

\- All three financial series must be aligned on common dates

&#x20; before comparative analytics.



\## 6. Module responsibilities



\### Data provider - Tom

The expected result for each observation is a dictionary

```python
{
    "date": "2026-01-05",
    "ticker": "HO.PA",
    "close": 250.0,
}
```

And each asset must be represented by a list of dictionaries

```python
[
    {"date": "2026-01-05", "ticker": "HO.PA", "close": 250.0},
    {"date": "2026-01-06", "ticker": "HO.PA", "close": 255.0},
]
```

\### Financial analytics - Ines



Align financial series and calculate financial indicators.



\### Dashboard - Lucille



Display financial indicators and interactive charts.



\## 7. Offline testing



Automated tests must use local or fictional financial data.



No external Yahoo Finance connection is required

during automated testing.

\## 8. Yahoo Finance implementation

- Historical period: 1 year.
- Observation frequency: daily.
- Stock closing prices: adjusted when requested.
- CAC 40: closing index level.
- Dates: exchange-local observation dates.

Missing, non-finite and non-positive prices are excluded.

For duplicate dates, the last valid observation encountered
is retained.

The sample prices in data/sample/prices.csv are fictional
and must not be presented as live market data.

The difference between adjusted stock returns and price
index returns must be considered when interpreting
relative performance.