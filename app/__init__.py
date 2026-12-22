from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()
migrate = Migrate()


def create_app(config=None):
    app = Flask(__name__)

    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    database_url = os.environ.get('SQLALCHEMY_DATABASE_URI')
    if not database_url:
        raise RuntimeError("SQLALCHEMY_DATABASE_URI environment variable is missing.")
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url

    if config:
        app.config.update(config)

    # Initialize database and migrations
    db.init_app(app)
    migrate.init_app(app, db)

    # Import models
    from app.models import Board, Card

    # Register Blueprints 
    from app.routes.board_routes import bp as boards_bp
    app.register_blueprint(boards_bp)
    # Register Blueprints
    from app.routes.cards_routes import cards_bp
    app.register_blueprint(cards_bp)

    CORS(app)

    return app