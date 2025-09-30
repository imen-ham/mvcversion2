# Modèle Product (table produit)

from app import db

class Product(db.Model):
    """
    Classe qui représente le modèle de la table produit dans la base MySQL.
    Chaque produit a un type, une désignation, un prix, une date d'ajout et un stock.
    """
    __tablename__ = "produit"  # nom de la table en MySQL

    id_p = db.Column(db.Integer, primary_key=True)  # clé primaire
    type_p = db.Column(db.String(100), nullable=False)  # type de produit (ex: "Electronique")
    designation_p = db.Column(db.String(255), nullable=False)  # désignation (ex: "iPhone 14")
    prix_ht = db.Column(db.Numeric(10, 2), nullable=False)  # prix hors taxes
    date_in = db.Column(db.Date, nullable=False)  # date d'ajout
    timeS_in = db.Column(db.DateTime, server_default=db.func.now())  # timestamp automatique
    stock_p = db.Column(db.Integer, default=0)  # quantité en stock

    def __repr__(self):
        return f"<Product {self.designation_p}>"
