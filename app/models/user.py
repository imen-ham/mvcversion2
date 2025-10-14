# Importation des modules nécessaires
from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

# Modèle User (utilisateur)
class User(UserMixin, db.Model):
    __tablename__ = "users"

    # Colonnes de la table
    id = db.Column(db.Integer, primary_key=True)  # Identifiant unique
    username = db.Column(db.String(150), nullable=False, unique=True)  # Nom d'utilisateur
    first_name = db.Column(db.String(150), nullable=True)  # Prénom
    last_name = db.Column(db.String(150), nullable=True)  # Nom
    email = db.Column(db.String(150), nullable=False, unique=True)  # Adresse email
    password = db.Column(db.String(255), nullable=False)  # Mot de passe haché
    role = db.Column(db.String(50), default="user")  # Rôle (user ou admin)

    # Fonction pour définir le mot de passe (hachage sécurisé)
    def set_password(self, password_plain: str):
        self.password = generate_password_hash(password_plain)

    # Fonction pour vérifier le mot de passe
    def check_password(self, password_plain: str) -> bool:
        return check_password_hash(self.password, password_plain)

    # Représentation de l’objet (utile pour le debug)
    def __repr__(self):
        return f"<User {self.username}>"

    # Propriété pour savoir si l'utilisateur est admin
    @property
    def is_admin(self):
        return self.role == "admin"
