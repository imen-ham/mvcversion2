# Import des classes nécessaires
from flask_wtf import FlaskForm
from wtforms import StringField, DecimalField, IntegerField, DateField, SubmitField
from wtforms.validators import DataRequired, Length

# Formulaire pour ajouter ou modifier un produit
class ProductForm(FlaskForm):
    # Champ pour le type de produit
    type_p = StringField("Type", validators=[DataRequired(), Length(max=100)])
    
    # Champ pour le nom ou la désignation du produit
    designation_p = StringField("Désignation", validators=[DataRequired(), Length(max=255)])
    
    # Champ pour le prix hors taxe
    prix_ht = DecimalField("Prix HT", validators=[DataRequired()])
    
    # Champ pour la date d’entrée du produit
    date_in = DateField("Date d'entrée (YYYY-MM-DD)", validators=[DataRequired()])
    
    # Champ pour le stock disponible
    stock_p = IntegerField("Stock", default=0)
    
    submit = SubmitField("Enregistrer")
