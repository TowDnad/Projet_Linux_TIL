# MarketPulse V2.0

## Project overview

MarketPulse is a Python application developed at ESILV to compare
the financial performance and risk of two stocks against a common
market benchmark.

The application retrieves historical financial data from Yahoo Finance,
calculates financial indicators and displays the results through an
interactive Dash dashboard.

## Financial instruments

| Asset | Ticker | Market | Sector | Unit |
|-------|--------|--------|--------|------|
| Thales | HO.PA | Euronext Paris | Aerospace and Defense | EUR |
| LVMH | MC.PA | Euronext Paris | Luxury Goods | EUR |
| CAC 40 | ^FCHI | Euronext Paris | Benchmark Index | Points |

### Financial question

How do Thales and LVMH, operating in two different economic
sectors, perform over one year compared with the CAC 40 index?

## Market configuration

- Data source: Yahoo Finance
- Historical period: 1 year
- Frequency: Daily
- Benchmark: CAC 40

Stock prices are adjusted for corporate actions when requested.
The CAC 40 is a price index.

This difference must be considered when interpreting
relative performance.

## Main features

- Yahoo Finance historical data acquisition.
- Financial data normalization and validation.
- Alignment of three financial series on common dates.
- Daily and period returns.
- Base 100 normalization.
- Cumulative performance calculations.
- Relative performance against the benchmark.
- Annualized volatility.
- Maximum drawdown.
- Pearson return correlation.
- Interactive Dash dashboard.
- Automated unit and integration tests.
- Continuous integration.
- Semantic versioning and automatic tagging.

## Technologies

- Python 3.12
- Git and GitHub
- Yahoo Finance
- yfinance
- pandas
- Dash
- Plotly
- pytest
- Ruff
- GitHub Actions
- Bash

## Project architecture

```text
Projet_Linux_TIL/
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── release.yml
├── data/
│   └── sample/
│       └── prices.csv
├── docs/
│   ├── PROJECT_SCOPE.md
│   ├── DECISIONS.md
│   ├── DATA_CONTRACT.md
│   └── RISK_INDICATORS.md
├── scripts/
│   ├── run.sh
│   ├── next_version.sh
│   └── test_next_version.sh
├── src/
│   ├── analytics/
│   │   └── analytics.py
│   ├── app/
│   │   ├── dashboard.py
│   │   ├── callbacks.py
│   │   └── __main__.py
│   └── data/
│       ├── yahoo_provider.py
│       └── normalization.py
├── tests/
│   ├── test_foundations.py
│   ├── test_yahoo_provider.py
│   ├── test_data.py
│   ├── test_analytics.py
│   ├── test_performance.py
│   ├── test_risk.py
│   ├── test_dashboard.py
│   └── test_integration.py
├── .gitattributes
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Installation

Python 3.12 is required.

### Clone the repository

```bash
git clone https://github.com/TowDnad/Projet_Linux_TIL.git
cd Projet_Linux_TIL
```

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Ensure that the Python interpreter is Python 3.12.

### Dependency verification

```bash
python -m pip check
```

### Environment verification on Linux or Git Bash

```bash
bash scripts/run.sh --check
```

## Application execution

From the repository root, run:

```bash
python -m src.app
```

Alternatively:

```bash
python -m src.app.dashboard
```

On Linux, the application can also be started using:

```bash
bash scripts/run.sh
```

Open the following address in a web browser:

http://127.0.0.1:8050/

An internet connection is required to retrieve historical
market data from Yahoo Finance.

No private credentials are required.

## Dashboard usage

The dashboard displays:

- Thales, LVMH and CAC 40 performance.
- Comparative base 100 curves.
- Period returns.
- Relative performance against the CAC 40.
- Annualized volatility.
- Maximum drawdown.
- Return correlations.
- Observation dates and counts.

The available observation periods are:

- 1 month
- 3 months
- 6 months
- 1 year

The dashboard recalculates financial indicators and comparison
curves when the selected period changes.

Unavailable indicators are displayed as N/A.

## Financial methodology

### Daily return

Daily return = (Current price / Previous price - 1) × 100

Measures performance between consecutive observations.

### Period return

Period return = (Final price / Initial price - 1) × 100

Measures total performance over the selected period.

### Base 100

Base 100 = Current price / Initial price × 100

Allows comparison of financial instruments with different
initial prices and units.

### Cumulative performance

Cumulative performance = Base 100 - 100

Measures performance accumulated since the initial observation.

### Relative performance

Relative performance = Instrument return - Benchmark return

Relative performance is expressed in percentage points.

### Annualized volatility

Annualized volatility = Standard deviation of daily returns × sqrt(252)

Measures the dispersion of financial returns using
252 trading sessions per year.

### Maximum drawdown

Maximum drawdown measures the largest decline between
a historical peak and a subsequent trough.

It is expressed as a positive loss percentage.

### Pearson correlation

Correlation measures the linear relationship between
aligned financial returns.

Its values range from -1 to +1.

## Data processing

Market observations are represented by dictionaries containing:

- date
- ticker
- close

The data processing pipeline:

1. Retrieves historical financial prices.
2. Normalizes dates and closing prices.
3. Removes missing and invalid observations.
4. Removes duplicate dates.
5. Sorts observations chronologically.
6. Aligns the three series on common dates.
7. Calculates financial indicators.
8. Displays the results in the dashboard.

The local sample data is fictional and used for reproducible tests.

The common financial data format is described in
[DATA_CONTRACT.md](docs/DATA_CONTRACT.md).

## Automated tests

Run the full test suite:

```bash
python -m pytest -q
```

The automated tests cover:

- Python environment and imports.
- Financial data acquisition.
- Data normalization.
- Three-series alignment.
- Financial performance calculations.
- Financial risk calculations.
- Dashboard components.
- Offline module integration.
- Missing observations.
- Unavailable external data.

Automated tests do not require access to Yahoo Finance.

## Code quality

Run lint checks:

```bash
python -m ruff check .
```

Check code formatting:

```bash
python -m ruff format --check .
```

Run semantic versioning tests on Linux or Git Bash:

```bash
bash scripts/test_next_version.sh
```

## Continuous integration

GitHub Actions automatically verifies the project
in a Linux environment using Python 3.12.

The CI workflow includes:

- Ruff lint checks.
- Ruff formatting checks.
- pytest execution.
- Semantic versioning tests.

Pull Requests must be reviewed and required checks must
pass before integration into the main branch.

## Semantic versioning

MarketPulse uses numeric version tags in the format:

```text
MAJOR.MINOR.PATCH
```

| Commit type | Version increment |
|-------------|-------------------|
| feat: | Minor |
| fix: | Patch |
| Breaking change | Major |
| docs: | No increment |
| test: | No increment |
| ci: | No increment |
| chore: | No increment |

The release workflow verifies continuous integration checks
before creating an annotated version tag.

Tags are created only from the main branch.

Documentation-only changes do not generate a new version.

## Team members and responsibilities

| Member | Main contributions |
|--------|--------------------|
| Ines | Project specifications, Python foundations, financial analytics, risk indicators, dashboard integration corrections and automated tests |
| Tom | Yahoo Finance data acquisition, data normalization and continuous integration |
| Lucille | Dash dashboard, semantic versioning and final documentation |

All team members participate in code reviews
and final application validation.

## Collaboration workflow

The project follows this development process:

1. Create a GitHub Issue.
2. Assign a developer and reviewer.
3. Create a dedicated branch from main.
4. Implement and test the functionality.
5. Commit and push changes.
6. Open a Pull Request.
7. Perform a code review.
8. Merge after approval and successful CI checks.

Conventional commit messages are used throughout
the development process.

## Documentation and project links

- [Project specifications](docs/PROJECT_SCOPE.md)
- [Project decisions](docs/DECISIONS.md)
- [Data contract](docs/DATA_CONTRACT.md)
- [Risk indicators](docs/RISK_INDICATORS.md)
- [GitHub Issues](https://github.com/TowDnad/Projet_Linux_TIL/issues)
- [Pull Requests](https://github.com/TowDnad/Projet_Linux_TIL/pulls)
- [GitHub Actions](https://github.com/TowDnad/Projet_Linux_TIL/actions)
- [Version tags](https://github.com/TowDnad/Projet_Linux_TIL/tags)

## Known limitations

- Historical performance does not predict future returns.
- Yahoo Finance data availability may vary.
- Financial series may contain missing observations.
- Adjusted stock returns and price index returns are not strictly equivalent.
- Volatility annualization assumes 252 trading sessions.
- Missing trading sessions may affect annualized estimates.
- Correlation does not imply causation.
- Short or constant return series may produce unavailable indicators.

MarketPulse is an educational financial analysis project.