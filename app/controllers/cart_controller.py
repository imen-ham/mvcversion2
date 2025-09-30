# Gestion du panier (réservé aux utilisateurs normaux)

from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user

cart_bp = Blueprint("cart", __name__, url_prefix="/cart")

# ⚠️ Pour simplifier, on va stocker le panier dans une session ou table séparée (à implémenter plus tard).
fake_cart = []

@cart_bp.route("/", methods=["GET"])
@login_required
def index():
    """
    Affiche le panier de l'utilisateur connecté.
    """
    if current_user.role != "user":
        return jsonify({"error": "Accès réservé aux utilisateurs normaux"}), 403

    return jsonify(fake_cart)

@cart_bp.route("/", methods=["POST"])
@login_required
def add_to_cart():
    """
    Ajoute un produit dans le panier.
    """
    if current_user.role != "user":
        return jsonify({"error": "Accès réservé aux utilisateurs normaux"}), 403

    data = request.json
    fake_cart.append({"product_id": data["product_id"], "quantity": data.get("quantity", 1)})
    return jsonify({"message": "Produit ajouté au panier ✅"})
