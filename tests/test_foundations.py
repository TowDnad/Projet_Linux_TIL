from importlib import import_module

import pytest


@pytest.mark.parametrize(
    "module_name",
    [
        "src.data",
        "src.analytics",
        "src.app",
        "yfinance",
        "dash",
        "plotly",
    ],
)
def test_module_import(module_name):
    module = import_module(module_name)
    assert module.__name__ == module_name
