# CRUD pour les produits (admin)

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app.models import Product
from app import db

product_bp = Blueprint("product", __name__, url_prefix="/products")

@product_bp.route("/", methods=["GET"])
def index():
    """
    Liste tous les produits (accessible à tous).
    """
    products = Product.query.all()
    return jsonify([{"id": p.id_p, "designation": p.designation_p, "prix": str(p.prix_ht)} for p in products])

@product_bp.route("/", methods=["POST"])
@login_required
def create():
    """
    Crée un produit (admin).
    """
    if current_user.role != "admin":
        return jsonify({"error": "Accès refusé"}), 403

    data = request.json
    product = Product(
        type_p=data["type_p"],
        designation_p=data["designation_p"],
        prix_ht=data["prix_ht"],
        date_in=data["date_in"],
        stock_p=data.get("stock_p", 0)
    )
    db.session.add(product)
    db.session.commit()
    return jsonify({"message": "Produit ajouté ✅"}), 201
