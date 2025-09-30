# Gestion de l'authentification (login / logout / profil utilisateur)

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from flask_login import login_user, logout_user, login_required, current_user
from app.models import User
from app import db

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """
    Page de connexion.
    - GET : affiche le formulaire
    - POST : traite les infos et connecte l'utilisateur
    """
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        user = User.query.filter_by(username=username).first()

        if user and user.password == password:  # ⚠️ ici tu remplaceras par un check hash
            login_user(user)
            flash("Connexion réussie ✅", "success")
            return redirect(url_for("product.index"))
        else:
            flash("Identifiants invalides ❌", "danger")

    return render_template("login.html")

@auth_bp.route("/logout")
@login_required
def logout():
    """ Déconnexion """
    logout_user()
    flash("Vous êtes déconnecté", "info")
    return redirect(url_for("auth.login"))

@auth_bp.route("/profile")
@login_required
def profile():
    """ Affiche le profil de l'utilisateur connecté """
    return f"Profil de {current_user.username}"
