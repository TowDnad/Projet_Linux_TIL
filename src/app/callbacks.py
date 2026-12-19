import pandas as pd
import plotly.graph_objects as go
from dash import Input, Output, html

from src.analytics.analytics import (
    calculate_annualized_volatility,
    calculate_base_100,
    calculate_max_drawdown,
    calculate_period_return,
)
from src.data.yahoo_provider import fetch_yahoo_prices

TICKER_MAP = {
    "CAC40": "^FCHI",
    "THALES": "HO.PA",
    "LVMH": "MC.PA",
}


def _empty_figure(message: str) -> go.Figure:
    fig = go.Figure()
    fig.add_annotation(text=message, showarrow=False, x=0.5, y=0.5)
    fig.update_layout(xaxis={"visible": False}, yaxis={"visible": False})
    return fig


def register_callbacks(app) -> None:
    @app.callback(
        Output("close-price-graph", "figure"),
        Output("base-100-graph", "figure"),
        Output("financial-indicators", "children"),
        Output("risk-indicators", "children"),
        Input("instrument-dropdown", "value"),
        Input("period-dropdown", "value"),
    )
    def update_dashboard(instrument: str, period: str):
        ticker = TICKER_MAP.get(instrument, instrument)

        # Adapter les arguments selon la signature exacte de fetch_yahoo_prices
        try:
            prices = fetch_yahoo_prices(ticker, period=period)
        except TypeError:
            prices = fetch_yahoo_prices(ticker)

        if prices is None or (isinstance(prices, (list, pd.DataFrame)) and len(prices) == 0):
            msg = "Données indisponibles pour cette sélection."
            empty = _empty_figure(msg)
            return empty, empty, html.P(msg), html.P(msg)

        df = prices.copy() if isinstance(prices, pd.DataFrame) else pd.DataFrame(prices)
        if df.empty or "close" not in df.columns:
            msg = "Données de clôture indisponibles."
            empty = _empty_figure(msg)
            return empty, empty, html.P(msg), html.P(msg)

        x_vals = df["date"] if "date" in df.columns else df.index

        close_fig = go.Figure()
        close_fig.add_trace(
            go.Scatter(x=x_vals, y=df["close"], mode="lines", name=f"{instrument} (Clôture)")
        )
        close_fig.update_layout(title=f"Cours de clôture – {instrument} ({period})")

        base_100 = calculate_base_100(prices)
        base_df = base_100.copy() if isinstance(base_100, pd.DataFrame) else pd.DataFrame(base_100)
        base_x = base_df["date"] if "date" in base_df.columns else x_vals
        base_y = base_df["value"] if "value" in base_df.columns else base_df.iloc[:, -1]

        base_fig = go.Figure()
        base_fig.add_trace(
            go.Scatter(x=base_x, y=base_y, mode="lines", name=f"{instrument} (Base 100)")
        )
        base_fig.update_layout(title=f"Comparaison Base 100 – {instrument} ({period})")

        period_return = calculate_period_return(prices)
        volatility = calculate_annualized_volatility(prices)
        max_drawdown = calculate_max_drawdown(prices)

        fin_view = html.Ul(
            [
                html.Li(f"Rendement période : {period_return:.2%}" if period_return is not None else "Rendement période : N/A"),
                html.Li(f"Dernière clôture : {df['close'].iloc[-1]:.2f}"),
            ]
        )
        risk_view = html.Ul(
            [
                html.Li(f"Volatilité annualisée : {volatility:.2%}" if volatility is not None else "Volatilité annualisée : N/A"),
                html.Li(f"Max drawdown : {max_drawdown:.2%}" if max_drawdown is not None else "Max drawdown : N/A"),
            ]
        )

        return close_fig, base_fig, fin_view, risk_view