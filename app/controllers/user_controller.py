# CRUD pour les utilisateurs (réservé aux admins)

from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app.models import User
from app import db

user_bp = Blueprint("user", __name__, url_prefix="/users")

@user_bp.route("/", methods=["GET"])
@login_required
def index():
    """
    Liste tous les utilisateurs (réservé aux admins).
    """
    if current_user.role != "admin":
        return jsonify({"error": "Accès refusé"}), 403

    users = User.query.all()
    return jsonify([{"id": u.id, "username": u.username, "role": u.role} for u in users])

@user_bp.route("/", methods=["POST"])
@login_required
def create():
    """
    Crée un nouvel utilisateur (admin).
    """
    if current_user.role != "admin":
        return jsonify({"error": "Accès refusé"}), 403

    data = request.json
    user = User(username=data["username"], email=data["email"], password=data["password"], role=data.get("role", "user"))
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "Utilisateur créé ✅"}), 201
