from dash import Dash, dcc, html

INSTRUMENT_OPTIONS = [
    {"label": "CAC 40", "value": "CAC40"},
    {"label": "Thales", "value": "THALES"},
    {"label": "LVMH", "value": "LVMH"},
]

PERIOD_OPTIONS = [
    {"label": "1 mois", "value": "1mo"},
    {"label": "3 mois", "value": "3mo"},
    {"label": "6 mois", "value": "6mo"},
    {"label": "1 an", "value": "1y"},
    {"label": "3 ans", "value": "3y"},
]


def create_layout() -> html.Div:
    return html.Div(
        [
            html.H1("MarketPulse – Financial Dashboard"),
            html.Div(
                [
                    html.Div(
                        [
                            html.Label("Instrument"),
                            dcc.Dropdown(
                                id="instrument-dropdown",
                                options=INSTRUMENT_OPTIONS,
                                value="CAC40",
                                clearable=False,
                            ),
                        ]
                    ),
                    html.Div(
                        [
                            html.Label("Période historique"),
                            dcc.Dropdown(
                                id="period-dropdown",
                                options=PERIOD_OPTIONS,
                                value="1y",
                                clearable=False,
                            ),
                        ]
                    ),
                ]
            ),
            dcc.Graph(id="close-price-graph"),
            dcc.Graph(id="base-100-graph"),
            html.Section(
                [
                    html.H2("Indicateurs financiers"),
                    html.Div(id="financial-indicators"),
                ]
            ),
            html.Section(
                [
                    html.H2("Indicateurs de risque"),
                    html.Div(id="risk-indicators"),
                ]
            ),
        ]
    )


def create_app() -> Dash:
    app = Dash(__name__)
    app.layout = create_layout()
    return app
