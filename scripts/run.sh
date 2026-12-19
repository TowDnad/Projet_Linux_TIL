#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")/.."

if [ "${1:-}" = "--check" ]; then
    python -c "import yfinance, dash, plotly; print('MarketPulse environment OK')"
    exit 0
fi

if [ ! -f src/app/dashboard.py ]; then
    echo "The dashboard is not implemented yet."
    exit 1
fi

python -m src.app.dashboard