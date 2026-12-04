from pathlib import Path

from flask import Flask

from .repository import GraphStore
from .routes import api


def create_app(data_path: str | Path | None = None) -> Flask:
    app = Flask(__name__)
    app.config["GRAPH_STORE"] = GraphStore(data_path)
    app.register_blueprint(api)
    return app
