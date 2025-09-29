# CRUD pour les produits (admin)

from flask import Blueprint

product_bp = Blueprint("product", __name__, url_prefix="/products")

@product_bp.route("/")
def index():
    return "Liste des produits (Admin)"
