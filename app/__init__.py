from flask import Flask
from config import Config
from models.base import Base
from database.connection import engine, SessionLocal
from game_logic.dictionary import Dictionary

# Import routes
from routes import game_blueprint, auth_blueprint, main_blueprint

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
    
    # Load the dictionary
    Dictionary.load()

    return app