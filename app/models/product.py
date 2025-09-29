# Modèle Product

from app import db

class Product(db.Model):
    __tablename__ = "produit"  # correspond à la table MySQL

    id_p = db.Column(db.Integer, primary_key=True)
    type_p = db.Column(db.String(100), nullable=False)
    designation_p = db.Column(db.String(255), nullable=False)
    prix_ht = db.Column(db.Numeric(10, 2), nullable=False)
    date_in = db.Column(db.Date, nullable=False)
    timeS_in = db.Column(db.DateTime, server_default=db.func.now())
    stock_p = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"<Product {self.designation_p}>"
