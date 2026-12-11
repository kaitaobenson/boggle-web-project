from flask import Blueprint, render_template

auth_blueprint = Blueprint(
    "auth_blueprint", 
    __name__, 
    static_folder="static", 
    template_folder="templates"
)
