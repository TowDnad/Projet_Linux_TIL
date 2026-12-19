\# MarketPulse V2.0 - Project Scope



\## 1. Project information



\- Project: MarketPulse V2.0

\- Institution: ESILV

\- Repository: Projet\_Linux\_TIL

\- Team members: Ines, Tom and Lucille

\- Project reference person: To be confirmed

\- Date: 2026-12-19

\- Validation status: Pending instructor approval



\## 2. Project objective



The objective is to develop a Python application that compares

the financial performance of two stocks against a common benchmark.



The results will be displayed through an interactive Dash dashboard.



The application is intended for students and users interested

in comparative financial market analysis.



\## 3. Financial question



How do Thales and LVMH, operating in two different economic

sectors, perform over one year compared with the CAC 40 index?



\## 4. Financial instruments



| Asset | Ticker | Market | Sector | Unit |

|-------|--------|--------|--------|------|

| Thales | HO.PA | Euronext Paris | Aerospace and Defense | EUR |

| LVMH | MC.PA | Euronext Paris | Luxury Goods | EUR |

| CAC 40 | ^FCHI | Euronext Paris | Benchmark Index | Points |



Thales and LVMH are selected because they represent different

economic sectors within the French equity market.



The CAC 40 is selected as their common reference index.



\## 5. Data configuration



\- Data provider: Yahoo Finance

\- Python library: yfinance

\- Historical period: 1 year

\- Frequency: Daily

\- Period parameter: 1y

\- Interval parameter: 1d



The application will use comparable closing prices.



Historical stock prices will be adjusted when available to

account for corporate actions.



The CAC 40 benchmark is a price index. Differences between

adjusted stock returns and index returns will be documented.



All three financial series will be aligned on common

trading dates.



Missing or invalid observations will be excluded from

the comparison.



Data will be sorted chronologically before calculations.



Local sample data will be used for deterministic tests.



\## 6. Financial indicators



\### Mandatory indicators



\- First and last closing prices

\- Number of observations

\- Period returns

\- Cumulative performance

\- Base 100 normalization

\- Thales relative performance against the CAC 40

\- LVMH relative performance against the CAC 40



\### Optional indicators



\- Annualized volatility

\- Maximum drawdown

\- Correlation



Optional indicators will be implemented only after

the main application is operational.



\## 7. Dashboard



The application will use Dash and Plotly.



The dashboard will display:



\- Identification of the three financial series

\- Data source and observation period

\- Comparative base 100 chart

\- Performance indicators for each asset

\- Relative performance against the benchmark

\- Interactive period selection

\- Explicit messages when data is unavailable



\## 8. Technical architecture



The project will use the following technologies:



\- Python 3.12

\- Yahoo Finance and yfinance

\- Dash

\- Plotly

\- Git and GitHub

\- pytest

\- Ruff

\- GitHub Actions



The source code will be organized into three main modules:



\- src/data: data acquisition and normalization

\- src/analytics: financial calculations

\- src/app: application and dashboard



Automated tests will be stored in tests/.



GitHub Actions workflows will be stored in .github/workflows/.



\## 9. Team organization



| Task | Developer | Reviewer |

|------|-----------|----------|

| Project scope and specifications | Ines | Tom |

| Project foundations | Ines | Tom |

| Yahoo Finance data acquisition and normalization | Tom | Lucille |

| Financial analytics | Ines | Lucille |

| Financial risk indicators | Ines | Lucille |

| Dash dashboard | Lucille | Ines |

| Automated unit tests | Ines | Tom |

| Continuous integration | Tom | Ines |

| Semantic versioning | Lucille | Ines |

| Final documentation | Lucille | Tom |

| Final validation | All members | Cross-review |



The final documentation task consists of reviewing and completing the existing README.



\## 10. Git collaboration



Each functionality will follow this workflow:



1\. Create a GitHub Issue.

2\. Assign a developer and a reviewer.

3\. Create a dedicated branch from main.

4\. Implement and test the functionality.

5\. Commit and push the changes.

6\. Open a Pull Request linked to the Issue.

7\. Perform a code review.

8\. Merge after approval and successful checks.



Conventional commit messages will be used:



\- feat: new functionality

\- fix: bug correction

\- docs: documentation

\- test: automated tests

\- ci: continuous integration

\- chore: project configuration

\- refactor: code restructuring



\## 11. Testing and continuous integration



The project will include automated tests covering:



\- Data normalization

\- Alignment of three financial series

\- Missing observations

\- Period returns

\- Cumulative performance

\- Base 100 calculations

\- Relative performance



The following commands will be used:



&#x20;   python -m pytest -q

&#x20;   python -m ruff check .

&#x20;   python -m ruff format --check .



GitHub Actions will automate quality checks and tests.



Automated tests will use local data and will not require

an external financial data provider.



Semantic versioning will identify project releases.



Automatic tagging will be implemented if approved by

the team and instructor.



\## 12. Installation and execution



Planned installation command:



&#x20;   python -m pip install -r requirements.txt



Planned execution command from the repository root:



&#x20;   python -m src.app.dashboard



The final README will document the installation and

execution procedures for Windows and Linux.



\## 13. Risks and limitations



\- Yahoo Finance data availability.

\- Missing or invalid financial observations.

\- Differences between adjusted stock prices and index levels.

\- Historical performance does not predict future performance.

\- Bloomberg integration is outside the initial project scope.

\- External deployment and containerization are not required.



\## 14. Project milestones



\- M0: Project specifications

\- M1: Project foundations

\- M2: Data and financial analytics

\- M3: Interactive dashboard

\- M4: Testing and continuous integration

\- M5: Final delivery and defense



\## 15. Project backlog



| Issue | Task | Developer | Reviewer |

|-------|------|-----------|----------|

| #1 | Define MarketPulse project scope | Ines | Tom |

| #3 | Configure project foundations | Ines | Tom |

| #4 | Implement Yahoo Finance data acquisition | Tom | Lucille |

| #5 | Normalize and validate market data | Tom | Lucille |

| #6 | Align three financial series | Ines | Lucille |

| #7 | Implement financial performance indicators | Ines | Lucille |

| #8 | Implement additional risk indicators | Ines | Lucille |

| #9 | Build interactive Dash dashboard | Lucille | Ines |

| #10 | Implement automated unit tests | Ines | Tom |

| #11 | Configure Ruff and GitHub Actions | Tom | Ines |

| #12 | Implement semantic versioning | Lucille | Ines |

| #13 | Complete project documentation | Lucille | Tom |

| #14 | Validate project from a clean clone | Ines and team | Tom |



Issue #8 contains optional financial indicators.



GitHub backlog:

https://github.com/TowDnad/Projet\_Linux\_TIL/issues



Each issue defines an objective, acceptance criteria,

dependencies, a developer and a reviewer.



\## 16. Expected deliverables



\- Functional MarketPulse application

\- Interactive Dash dashboard

\- GitHub repository

\- Automated unit tests

\- GitHub Actions workflows

\- README documentation

\- Initial project specifications

\- Traceable individual contributions

\- Identifiable final release

