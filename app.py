# Import the module
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from pypinyin import pinyin

from database.connection import engine, SessionLocal
from database.seed1 import apply_seed
from models import *
from models.base import Base
from repositories.user import *
from repositories.deck import *

def create_app():
    app = Flask(__name__)
    app.secret_key = "development-secret-key"

    #Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    #with SessionLocal() as db_session:
    #    try:
   #         apply_seed(db_session)
    #        db_session.commit()
     #   except Exception:
     #       db_session.rollback()
      #      raise

    @app.before_request
    def set_test_user():
        if "user_id" not in session:
            session["user_id"] = 1

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/my-decks")
    def my_decks():
        user_id = session["user_id"]
        decks: list[Deck] = []

        with SessionLocal() as db_session:
            decks = UserRepository.get_by_id(db_session, user_id).decks
        
        return render_template("my_decks.html", all_decks=decks)

    @app.route("/new-deck", methods=["POST"])
    def new_deck():
        user_id: int = session["user_id"]

        with SessionLocal() as db_session:
            new_deck: Deck = Deck(
                name="New Deck", description="", user_id=user_id
            )
            
            db_session.add(new_deck)
            db_session.commit()

            deck_id = new_deck.id

        return redirect(url_for("deck_page", deck_id=deck_id))

    @app.route("/deck/<int:deck_id>")
    def deck_page(deck_id):
        with SessionLocal() as db_session:
            deck: Deck = DeckRepository.get_by_id(db_session, deck_id)

            if deck is None:
                return "Deck not found", 404

            return render_template("deck.html", deck=deck)


    @app.route("/update-deck", methods=["POST"])
    def update_deck():
        data = request.get_json()

        allowed_fields = {"name", "description"}

        field = data.get("field")
        if field not in allowed_fields:
            return jsonify({"error" : "Invalid fields"}), 400

        with SessionLocal() as db_session:
            deck = DeckRepository.get_by_id(db_session, int(data["deck_id"]))

            if deck is None:
                return jsonify({"error" : "Deck not found"}), 404

            setattr(deck, field, data.get("value", ""))

            db_session.commit()


        return jsonify({"success" : True})


    return app


app = create_app()

print(app.url_map)

# Special python nickname for the specific file you are executing
if __name__ == "__main__":
	app.run(debug=True);