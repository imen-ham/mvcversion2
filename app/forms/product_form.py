from flask_wtf import FlaskForm
from wtforms import StringField, DecimalField, IntegerField, DateField, SubmitField
from wtforms.validators import DataRequired

class ProductForm(FlaskForm):
    type_p = StringField("Type", validators=[DataRequired()])
    designation_p = StringField("Désignation", validators=[DataRequired()])
    prix_ht = DecimalField("Prix HT", validators=[DataRequired()])
    date_in = DateField("Date d'entrée", validators=[DataRequired()])
    stock_p = IntegerField("Stock", default=0)
    submit = SubmitField("Enregistrer")
