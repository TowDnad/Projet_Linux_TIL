# Projet\_Linux\_TIL



\# MarketPulse V2.0



\## Project overview



MarketPulse is a Python application designed to compare

the financial performance of two stocks against a common benchmark.



\## Financial instruments



\- Thales (HO.PA)

\- LVMH (MC.PA)

\- CAC 40 (^FCHI)



\## Market configuration



\- Data source: Yahoo Finance

\- Historical period: 1 year

\- Frequency: Daily



\## Team members



\- Ines

\- Tom

\- Lucille



\## Technologies



\- Python 3.12

\- Git and GitHub

\- Yahoo Finance

\- Dash and Plotly

\- pytest

\- Ruff

\- GitHub Actions



\## Documentation



\- \[Project specifications](docs/PROJECT\_SCOPE.md)

\- \[Project decisions](docs/DECISIONS.md)

\- \[Project backlog](https://github.com/TowDnad/Projet\_Linux\_TIL/issues)



\## Project status



The project is currently in the specification phase.



\## Installation



Python 3.12 is required.



\### Windows PowerShell



```powershell

python -m venv .venv

.\\.venv\\Scripts\\Activate.ps1

python -m pip install -r requirements.txt

```



\### Linux



```bash

python3 -m venv .venv

source .venv/bin/activate

python -m pip install -r requirements.txt

```



\## Environment verification



```bash

bash scripts/run.sh --check

```



\## Quality checks



```bash

python -m pytest -q

python -m ruff check .

python -m ruff format --check .

```



\## Application execution



Once the dashboard is implemented:



```bash

python -m src.app.dashboard

```



On Linux, the application can also be started using:



```bash

bash scripts/run.sh

```



\## Data contract



The common financial data format is described in

\[DATA\_CONTRACT.md](docs/DATA\_CONTRACT.md).

