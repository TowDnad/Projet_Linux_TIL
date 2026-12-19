from dash import Input, Output


def register_callbacks(app, update_dashboard):
    """Register the interactive dashboard callback."""

    app.callback(
        Output("base-100-graph", "figure"),
        Output("financial-indicators", "children"),
        Output("risk-indicators", "children"),
        Output("market-status", "children"),
        Input("period-dropdown", "value"),
    )(update_dashboard)
