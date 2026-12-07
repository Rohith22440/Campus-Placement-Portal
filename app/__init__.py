from flask import Flask

from .models import init_db
from .auth import auth_bp


def create_app():
    app = Flask(__name__)
    app.config["DATABASE"] = "placement.db"
    init_db(app.config["DATABASE"])
    app.register_blueprint(auth_bp, url_prefix="/auth")
    return app
