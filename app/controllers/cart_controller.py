# Gestion du panier (user normal)

from flask import Blueprint

cart_bp = Blueprint("cart", __name__, url_prefix="/cart")

@cart_bp.route("/")
def index():
    return "Panier utilisateur normal"
