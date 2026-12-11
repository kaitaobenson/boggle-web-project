from flask import Blueprint, render_template

main_blueprint = Blueprint(
    "main_blueprint", 
    __name__, 
    static_folder="static", 
    template_folder="templates"
)

@main_blueprint.route("/")
def index():
    return render_template("index.html")