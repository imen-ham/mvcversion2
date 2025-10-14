# CRUD pour les utilisateurs (réservé aux admins)

from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app.models.user import User
from app.forms.user_form import UserForm
from app import db
from app.utils.decorators import admin_required  # Décorateur personnalisé pour restreindre aux admins

# On crée un Blueprint pour regrouper les routes liées à la gestion des utilisateurs
user_bp = Blueprint("user", __name__, url_prefix="/users")

# Liste de tous les utilisateurs (lecture)
@user_bp.route("/")
@login_required       # Accessible uniquement si l'utilisateur est connecté
@admin_required       # Et uniquement si c'est un administrateur
def index():
    # On récupère tous les utilisateurs de la base de données
    users = User.query.all()
    # On affiche la page d'administration avec la liste des utilisateurs
    return render_template("admin/users.html", users=users)


# Création d’un nouvel utilisateur (ajout)
@user_bp.route("/create", methods=["GET", "POST"])
@login_required
@admin_required
def create():
    form = UserForm()  # On crée une instance du formulaire d'utilisateur

    # Si le formulaire est soumis et valide
    if form.validate_on_submit():
        # On crée un nouvel objet utilisateur avec les données du formulaire
        u = User(
            username=form.username.data,
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            email=form.email.data,
            role=form.role.data
        )

        # Si un mot de passe est fourni, on le définit
        if form.password.data:
            u.set_password(form.password.data)
        else:
            # Sinon, on met un mot de passe par défaut (à modifier en production)
            u.set_password("default_password")  # ⚠️ à ne pas utiliser tel quel en production

        # On ajoute l'utilisateur à la base de données
        db.session.add(u)
        db.session.commit()

        # Message de confirmation
        flash("Utilisateur créé", "success")

        # Redirection vers la page de la liste des utilisateurs
        return redirect(url_for("user.index"))

    # Si on arrive ici, c’est qu’on affiche juste le formulaire
    return render_template("admin/user_form.html", form=form)


# Modification d’un utilisateur (update)
@user_bp.route("/edit/<int:user_id>", methods=["GET", "POST"])
@login_required
@admin_required
def edit(user_id):
    # On récupère l’utilisateur à modifier (ou erreur 404 si non trouvé)
    u = User.query.get_or_404(user_id)

    # On pré-remplit le formulaire avec les infos actuelles de l’utilisateur
    form = UserForm(obj=u)

    # Si le formulaire est soumis et valide
    if form.validate_on_submit():
        # Mise à jour des informations
        u.username = form.username.data
        u.first_name = form.first_name.data
        u.last_name = form.last_name.data
        u.email = form.email.data
        u.role = form.role.data

        # Si un nouveau mot de passe est saisi, on le met à jour
        if form.password.data:
            u.set_password(form.password.data)

        # Sauvegarde dans la base
        db.session.commit()

        # Message de confirmation
        flash("Utilisateur mis à jour", "success")

        # Retour à la liste des utilisateurs
        return redirect(url_for("user.index"))

    # Si la page est juste affichée (GET), on montre le formulaire pré-rempli
    return render_template("admin/user_form.html", form=form, user=u)


# Suppression d’un utilisateur (delete)
@user_bp.route("/delete/<int:user_id>", methods=["POST"])
@login_required
@admin_required
def delete(user_id):
    # On récupère l’utilisateur à supprimer
    u = User.query.get_or_404(user_id)

    # Suppression dans la base
    db.session.delete(u)
    db.session.commit()

    # Message de confirmation
    flash("Utilisateur supprimé", "info")

    # Retour à la liste des utilisateurs
    return redirect(url_for("user.index"))


# Lister les utilisateurs (format JSON)
@user_bp.route("/api", methods=["GET"])
@login_required
@admin_required
def api_list():
    # On récupère tous les utilisateurs
    users = User.query.all()

    # On retourne une liste JSON avec les informations de chaque utilisateur
    return jsonify([
        {
            "id": u.id,
            "username": u.username,
            "first_name": u.first_name,
            "last_name": u.last_name,
            "email": u.email,
            "role": u.role
        } for u in users
    ])
