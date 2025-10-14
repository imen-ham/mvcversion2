from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app.forms.login_form import LoginForm
from app.forms.register_form import RegisterForm
from app.forms.profile_form import ProfileForm
from app.models.user import User
from app import db

# On crée un blueprint pour regrouper toutes les routes liées à l’authentification
auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

# Connexion utilisateur
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()  # On crée une instance du formulaire de connexion

    # Si le formulaire est soumis et valide
    if form.validate_on_submit():
        # On cherche l'utilisateur avec le même nom d'utilisateur
        u = User.query.filter_by(username=form.username.data).first()

        # Si on trouve l'utilisateur et que le mot de passe est correct
        if u and u.check_password(form.password.data):
            login_user(u)  # On connecte l'utilisateur
            flash("Connexion réussie", "success")  # Message de succès
            return redirect(url_for("product.index"))  # Redirection vers la page principale

        # Si le login ou le mot de passe est incorrect
        flash("Identifiants invalides", "danger")

    # On affiche la page de connexion avec le formulaire
    return render_template("login.html", form=form)


# Inscription utilisateur
@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()  # Formulaire d’inscription

    # Si le formulaire est valide après soumission
    if form.validate_on_submit():
        # On vérifie si le nom d'utilisateur ou l'email existe déjà
        existing_user = User.query.filter_by(username=form.username.data).first()
        existing_email = User.query.filter_by(email=form.email.data).first()

        # Si un utilisateur existe déjà avec ce nom ou cet email
        if existing_user or existing_email:
            flash("Nom d'utilisateur ou email déjà utilisé", "danger")
            return render_template("register.html", form=form)

        # Sinon, on crée un nouvel utilisateur
        u = User(
            username=form.username.data,
            first_name=form.first_name.data,
            last_name=form.last_name.data,
            email=form.email.data,
            role="user"  # Par défaut, on lui donne le rôle "user"
        )

        # On enregistre le mot de passe de façon sécurisée (hachée)
        u.set_password(form.password.data)

        # On ajoute l'utilisateur dans la base de données
        db.session.add(u)
        db.session.commit()

        # Message de confirmation
        flash("Inscription réussie. Vous pouvez vous connecter.", "success")

        # Redirection vers la page de connexion
        return redirect(url_for("auth.login"))

    # Si on arrive ici, on affiche la page d'inscription avec le formulaire
    return render_template("register.html", form=form)


# Déconnexion utilisateur
@auth_bp.route("/logout")
@login_required  # On doit être connecté pour pouvoir se déconnecter
def logout():
    logout_user()  # On déconnecte l'utilisateur
    flash("Déconnecté", "info")  # Message d'information
    return redirect(url_for("auth.login"))  # Redirection vers la page de login


# Profil utilisateur
@auth_bp.route("/profile", methods=["GET", "POST"])
@login_required  # Seuls les utilisateurs connectés peuvent accéder à leur profil
def profile():
    # On pré-remplit le formulaire avec les données de l'utilisateur actuel
    form = ProfileForm(obj=current_user)

    # Si l'utilisateur valide le formulaire
    if form.validate_on_submit():
        # Mise à jour des informations de base
        current_user.first_name = form.first_name.data
        current_user.last_name = form.last_name.data
        current_user.email = form.email.data

        # Si l'utilisateur a modifié son mot de passe
        if form.password.data:
            current_user.set_password(form.password.data)

        # On sauvegarde les modifications dans la base
        db.session.commit()
        flash("Profil mis à jour", "success")  # Message de succès

        # On recharge la page du profil
        return redirect(url_for("auth.profile"))

    # Sinon, on affiche la page du profil avec les infos de l'utilisateur
    return render_template("user/profile.html", form=form, user=current_user)
