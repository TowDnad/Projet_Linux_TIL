from src.app import app


def test_app_layout_has_expected_components():
    layout = app.layout
    assert layout is not None
    assert app.callback_map
