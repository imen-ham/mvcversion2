# app/models/user.py
# Modèle User (Admin & Normal)

from app import db
from flask_login import UserMixin

class User(UserMixin, db.Model):
    """
    Classe représentant un utilisateur dans la base de données.
    Deux rôles possibles :
        - admin : peut gérer tous les utilisateurs et les produits
        - user  : peut gérer uniquement son profil et son panier
    """
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)  # clé primaire
    username = db.Column(db.String(150), nullable=False, unique=True)  # nom d'utilisateur unique
    email = db.Column(db.String(150), nullable=False, unique=True)  # email unique
    password = db.Column(db.String(255), nullable=False)  # mot de passe hashé
    role = db.Column(db.String(50), default="user")  # rôle (par défaut = user)

    def __repr__(self):
        return f"<User {self.username}>"
