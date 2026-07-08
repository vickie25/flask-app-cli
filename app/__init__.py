from flask import Flask

from .config import Config


def create_app():
    """
    Application Factory Function
    Creates and configures the Flask application.
    """

    app = Flask(__name__)
    app.config.from_object(Config)

    from .routes import inventory_bp
    app.register_blueprint(inventory_bp)

    return app