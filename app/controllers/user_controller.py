# CRUD pour les utilisateurs (admin)

from flask import Blueprint

user_bp = Blueprint("user", __name__, url_prefix="/users")

@user_bp.route("/")
def index():
    return "Liste des utilisateurs (Admin)"
