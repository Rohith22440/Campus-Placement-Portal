from flask import Flask

from .models import init_db
from .auth import auth_bp
from .companies import companies_bp
from .applications import applications_bp


def create_app():
    app = Flask(__name__)
    app.config["DATABASE"] = "placement.db"
    init_db(app.config["DATABASE"])
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(companies_bp, url_prefix="/companies")
    app.register_blueprint(applications_bp, url_prefix="/applications")
    return app
