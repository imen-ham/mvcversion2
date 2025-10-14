from flask import Blueprint, session, jsonify, request, flash, redirect, url_for, render_template
from flask_login import login_required, current_user
from app.models.product import Product

# Création d’un "blueprint" pour regrouper toutes les routes liées au panier
cart_bp = Blueprint("cart", __name__, url_prefix="/cart")


# --- Fonction interne pour récupérer ou créer le panier dans la session ---
def _get_cart():
    # Le panier est stocké dans la session de l'utilisateur (sous forme de dictionnaire)
    # Ex: {"1": 2, "5": 1} → produit 1 (2 unités), produit 5 (1 unité)
    return session.setdefault("cart", {})


# --- Page principale du panier ---
@cart_bp.route("/")
@login_required  # Accessible uniquement si l'utilisateur est connecté
def index():
    cart = _get_cart()  # Récupérer le panier actuel
    items = []          # Liste des produits avec infos détaillées
    total = 0           # Total du panier

    # Parcourir les produits dans le panier
    for pid, qty in cart.items():
        p = Product.query.get(pid)  # Récupérer le produit depuis la base
        if p:
            subtotal = p.prix_ht * qty  # Prix total pour cet article
            items.append({"product": p, "quantity": qty, "subtotal": subtotal})
            total += subtotal

    # Afficher la page HTML du panier
    return render_template("user/cart.html", items=items, total=total)


# --- Ajouter un produit au panier ---
@cart_bp.route("/add/<int:product_id>", methods=["POST"])
@login_required
def add(product_id):
    p = Product.query.get_or_404(product_id)  # Vérifier si le produit existe

    # Vérifier le stock
    if p.stock_p <= 0:
        flash("Produit en rupture de stock", "danger")
        return redirect(url_for("product.index"))

    cart = _get_cart()
    qty = int(request.form.get("quantity", 1))  # Quantité choisie (par défaut 1)

    # Si l’utilisateur demande plus que le stock disponible
    if qty > p.stock_p:
        qty = p.stock_p

    # Ajouter au panier (ou augmenter la quantité si déjà présent)
    cart[str(product_id)] = cart.get(str(product_id), 0) + qty
    session["cart"] = cart

    flash("Produit ajouté au panier", "success")
    return redirect(url_for("product.index"))


# --- Mettre à jour la quantité d’un produit ---
@cart_bp.route("/update/<int:product_id>", methods=["POST"])
@login_required
def update(product_id):
    cart = _get_cart()
    qty = int(request.form.get("quantity", 1))

    # Si quantité <= 0, on supprime le produit du panier
    if qty <= 0:
        cart.pop(str(product_id), None)
    else:
        cart[str(product_id)] = qty  # Sinon on met à jour la quantité

    session["cart"] = cart
    flash("Quantité mise à jour", "info")
    return redirect(url_for("cart.index"))


# --- Supprimer un produit du panier ---
@cart_bp.route("/remove/<int:product_id>", methods=["POST"])
@login_required
def remove(product_id):
    cart = _get_cart()
    cart.pop(str(product_id), None)  # Supprimer l’article du panier
    session["cart"] = cart

    flash("Produit retiré du panier", "info")
    return redirect(url_for("cart.index"))
