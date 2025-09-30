# app/models/user.py
# Modèle User (Admin & Normal)

from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    """
    Modèle User qui reflète la table MySQL 'users'.
    Role: 'admin' ou 'user' (par défaut 'user').
    On stocke le mot de passe hashé en base.
    """
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), nullable=False, unique=True)
    email = db.Column(db.String(150), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)  # nom différent pour clarifier
    role = db.Column(db.String(50), default="user")

    # helper pour définir le mot de passe (hash)
    def set_password(self, password_plain: str):
        self.password_hash = generate_password_hash(password_plain)

    # helper pour vérifier le mot de passe
    def check_password(self, password_plain: str) -> bool:
        return check_password_hash(self.password_hash, password_plain)

    def __repr__(self):
        return f"<User {self.username}>"

    # nécessaire pour Flask-Login (UserMixin le fournit mais explicite)
    @property
    def is_admin(self):
        return self.role == "admin"
