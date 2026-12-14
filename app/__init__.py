from flask import Flask, session
from config import Config
from app.models import Base
from app.database.connection import engine, SessionLocal
from app.game_logic.dictionary import Dictionary

# Import routes
from app.routes import game_blueprint, auth_blueprint, main_blueprint

def create_app(config_class=Config):
    # Flask app
    app = Flask(__name__)
    # Assigns each variable in config to the app.config like
    # app.config["SECRET_KEY"] = Config.SECRET_KEY
    app.config.from_object(config_class)

    # Set up database
    Base.metadata.create_all(bind=engine)

    # Register blueprints (routes)
    app.register_blueprint(game_blueprint)
    app.register_blueprint(auth_blueprint)
    app.register_blueprint(main_blueprint)

    @app.before_request
    def set_default_user():
        if "user_id" not in session:
            session["user_id"] = 1
    
    # Load the dictionary
    Dictionary.load()

    return app