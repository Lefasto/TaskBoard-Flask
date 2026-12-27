from flask import Flask, render_template

from config import Config
from app.extensions import db, migrate


def create_app():
    app = Flask(__name__)

    # Konfiguration laden
    app.config.from_object(Config)

    # Datenbank und Migrationen initialisieren
    db.init_app(app)
    migrate.init_app(app, db)

    # Models registrieren
    from app import models

    # API-Blueprint registrieren
    from app.routes.tasks import tasks_bp
    app.register_blueprint(tasks_bp)

    # Frontend ausliefern
    @app.get("/")
    def index():
        return render_template("index.html")

    return app