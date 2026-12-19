import pandas as pd
import plotly.graph_objects as go
from dash import Dash, dcc, html

from src.analytics.analytics import (
    align_series,
    calculate_annualized_volatility,
    calculate_base_100,
    calculate_correlation,
    calculate_max_drawdown,
    calculate_period_return,
    calculate_relative_performance,
)
from src.app.callbacks import register_callbacks
from src.data.yahoo_provider import fetch_yahoo_prices

ASSETS = {
    "HO.PA": "Thales",
    "MC.PA": "LVMH",
    "^FCHI": "CAC 40",
}

COLORS = {
    "HO.PA": "#2563eb",
    "MC.PA": "#9333ea",
    "^FCHI": "#64748b",
}

PERIODS = {
    "1m": 1,
    "3m": 3,
    "6m": 6,
    "1y": 12,
}


def filter_period(series, period):
    """Select observations within the requested period."""

    if period not in PERIODS:
        raise ValueError("Invalid period")

    if not series:
        raise ValueError("No observations available")

    last_date = pd.Timestamp(series[-1]["date"])

    start_date = last_date - pd.DateOffset(months=PERIODS[period])

    return [row for row in series if pd.Timestamp(row["date"]) >= start_date]


def safe_indicator(function, *args):
    """Return None when an indicator cannot be calculated."""

    try:
        return function(*args)
    except ValueError:
        return None


def build_market_snapshot(period="1y", market_data=None):
    """Calculate financial performance and risk indicators."""

    if market_data is None:
        market_data = {ticker: fetch_yahoo_prices(ticker) for ticker in ASSETS}

    thales, lvmh, benchmark = align_series(
        market_data["HO.PA"],
        market_data["MC.PA"],
        market_data["^FCHI"],
    )

    aligned = {
        "HO.PA": thales,
        "MC.PA": lvmh,
        "^FCHI": benchmark,
    }

    excluded = {
        ticker: len(market_data[ticker]) - len(prices) for ticker, prices in aligned.items()
    }

    series = {ticker: filter_period(prices, period) for ticker, prices in aligned.items()}

    if min(len(prices) for prices in series.values()) < 2:
        raise ValueError("Insufficient common observations")

    returns = {ticker: calculate_period_return(prices) for ticker, prices in series.items()}

    base_100 = {ticker: calculate_base_100(prices) for ticker, prices in series.items()}

    relative = {
        "HO.PA": calculate_relative_performance(returns["HO.PA"], returns["^FCHI"]),
        "MC.PA": calculate_relative_performance(returns["MC.PA"], returns["^FCHI"]),
    }

    volatility = {
        ticker: safe_indicator(calculate_annualized_volatility, prices)
        for ticker, prices in series.items()
    }

    drawdown = {ticker: calculate_max_drawdown(prices) for ticker, prices in series.items()}

    correlations = {
        "Thales / LVMH": safe_indicator(
            calculate_correlation,
            series["HO.PA"],
            series["MC.PA"],
        ),
        "Thales / CAC 40": safe_indicator(
            calculate_correlation,
            series["HO.PA"],
            series["^FCHI"],
        ),
        "LVMH / CAC 40": safe_indicator(
            calculate_correlation,
            series["MC.PA"],
            series["^FCHI"],
        ),
    }

    return {
        "returns": returns,
        "base_100": base_100,
        "relative": relative,
        "volatility": volatility,
        "drawdown": drawdown,
        "correlations": correlations,
        "start_date": series["HO.PA"][0]["date"],
        "end_date": series["HO.PA"][-1]["date"],
        "observations": len(series["HO.PA"]),
        "excluded": excluded,
    }


def create_figure(snapshot):
    """Create the three-series comparison chart."""

    figure = go.Figure()

    for ticker, name in ASSETS.items():
        prices = snapshot["base_100"][ticker]

        figure.add_trace(
            go.Scatter(
                x=[row["date"] for row in prices],
                y=[row["value"] for row in prices],
                name=name,
                mode="lines",
                line={
                    "color": COLORS[ticker],
                    "width": 3,
                },
            )
        )

    figure.update_layout(
        title="Market Performance Comparison",
        xaxis_title="Date",
        yaxis_title="Base 100",
        template="plotly_white",
        hovermode="x unified",
        height=500,
    )

    return figure


def format_percentage(value):
    """Format percentages and unavailable values."""

    if value is None:
        return "N/A"

    return f"{value:.2f}%"


def format_correlation(value):
    """Format a correlation coefficient."""

    if value is None:
        return "N/A"

    return f"{value:.2f}"


def create_metrics(snapshot):
    """Create performance and risk cards."""

    cards = []

    for ticker, name in ASSETS.items():
        performance = snapshot["returns"][ticker]
        relative = snapshot["relative"].get(ticker)

        if relative is None:
            relative_text = "Reference benchmark"
        else:
            relative_text = f"Relative performance: {relative:+.2f} pp"

        color = "#15803d" if performance >= 0 else "#b91c1c"

        cards.append(
            html.Div(
                [
                    html.H3(name),
                    html.P(ticker),
                    html.H2(
                        f"{performance:+.2f}%",
                        style={"color": color},
                    ),
                    html.P(relative_text),
                    html.Hr(),
                    html.P(
                        "Annualized volatility: "
                        + format_percentage(snapshot["volatility"][ticker])
                    ),
                    html.P("Maximum drawdown: " + format_percentage(snapshot["drawdown"][ticker])),
                ],
                style={
                    "backgroundColor": "white",
                    "padding": "20px",
                    "borderRadius": "12px",
                    "flex": "1",
                    "minWidth": "200px",
                    "borderTop": f"4px solid {COLORS[ticker]}",
                },
            )
        )

    return cards


def create_correlation_cards(snapshot):
    """Create return correlation cards."""

    return [
        html.Div(
            [
                html.P(name),
                html.H2(format_correlation(value)),
            ],
            style={
                "backgroundColor": "white",
                "padding": "20px",
                "borderRadius": "12px",
                "flex": "1",
                "minWidth": "180px",
            },
        )
        for name, value in snapshot["correlations"].items()
    ]


def update_dashboard(period):
    """Update financial results when the period changes."""

    try:
        snapshot = build_market_snapshot(period)

        figure = create_figure(snapshot)
        metrics = create_metrics(snapshot)
        correlations = create_correlation_cards(snapshot)

        status = (
            f"Period: {snapshot['start_date']} to "
            f"{snapshot['end_date']} | "
            f"{snapshot['observations']} common observations"
        )

        excluded_count = sum(snapshot["excluded"].values())

        if excluded_count:
            status += f" | {excluded_count} observations excluded during date alignment"

        return figure, metrics, correlations, status

    except (ValueError, RuntimeError) as error:
        figure = go.Figure()

        figure.update_layout(title="Market data unavailable")

        return figure, [], [], f"Error: {error}"


def create_layout():
    """Create the application interface."""

    return html.Div(
        [
            html.H1("MarketPulse V2.0"),
            html.P("Thales and LVMH versus the CAC 40"),
            html.P("Source: Yahoo Finance | Daily observations"),
            html.Label("Select observation period"),
            dcc.Dropdown(
                id="period-dropdown",
                options=[
                    {"label": "1 month", "value": "1m"},
                    {"label": "3 months", "value": "3m"},
                    {"label": "6 months", "value": "6m"},
                    {"label": "1 year", "value": "1y"},
                ],
                value="1y",
                clearable=False,
                style={"maxWidth": "300px"},
            ),
            html.P(id="market-status"),
            html.H2("Performance and risk indicators"),
            html.Div(
                id="financial-indicators",
                style={
                    "display": "flex",
                    "gap": "20px",
                    "flexWrap": "wrap",
                },
            ),
            dcc.Loading(dcc.Graph(id="base-100-graph")),
            html.H2("Return correlations"),
            html.Div(
                id="risk-indicators",
                style={
                    "display": "flex",
                    "gap": "20px",
                    "flexWrap": "wrap",
                },
            ),
            html.Hr(),
            html.P(
                "Stock prices are adjusted for corporate actions "
                "when requested. The CAC 40 is a price index."
            ),
            html.P("Volatility is annualized using 252 trading sessions."),
            html.P("Maximum drawdown is expressed as a positive loss."),
            html.P("N/A indicates an unavailable indicator."),
            html.P("Historical performance does not predict future returns."),
        ],
        style={
            "backgroundColor": "#f1f5f9",
            "padding": "30px",
            "fontFamily": "Arial",
            "color": "#0f172a",
            "minHeight": "100vh",
        },
    )


def create_app():
    """Create and configure the Dash application."""

    app = Dash(__name__)

    app.title = "MarketPulse V2.0"
    app.layout = create_layout()

    register_callbacks(app, update_dashboard)

    return app


if __name__ == "__main__":
    create_app().run(debug=False)
