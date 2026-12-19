from src.app.callbacks import register_callbacks
from src.app.dashboard import create_app

app = create_app()
register_callbacks(app)
