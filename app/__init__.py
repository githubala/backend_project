from flask import Flask  # Flask class used to create the application instance
from .database import db  # SQLAlchemy database instance (initialized in app.database)
from config import Config  # App configuration class (holds DB URI, secret key, etc.)


def create_app():  # Application factory: creates and configures and returns a Flask app
    app = Flask(__name__)  # Create Flask app; __name__ helps locate resources and templates
    app.config.from_object(Config)  # Load configuration values from the Config class

    db.init_app(app)  # Initialize SQLAlchemy with this app (binds DB session and models)

    from .routes.users import users_bp  # Import the users blueprint (routes grouped there)
    app.register_blueprint(users_bp)  # Register the blueprint so its routes become active

    return app  # Return the configured Flask application instance
