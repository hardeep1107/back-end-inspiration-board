from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os
# Import models, blueprints, and anything else needed to set up the app or database

db = SQLAlchemy()
migrate = Migrate()

def create_app(config=None):
    app = Flask(__name__)

    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('SQLALCHEMY_DATABASE_URI')

    if config:
        app.config.update(config)

    # Initialize app with SQLAlchemy db and Migrate
    db.init_app(app)
    migrate.init_app(app, db)

    # Import models so Flask-Migrate can detect them
    # Importing Board and Card registers their table definitions with SQLAlchemy's metadata.
    from app.models import Board, Card

    # Register Blueprints 
    from app.routes.board_routes import bp as boards_bp
    app.register_blueprint(boards_bp)

    CORS(app)
    return app
