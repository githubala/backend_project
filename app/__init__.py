# app/__init__.py
from flask import Flask
from .database import db
from .config import Config
from .routes.users import users_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)

    # Register all Blueprints
    app.register_blueprint(users_bp)

    return app
