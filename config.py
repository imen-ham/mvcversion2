# Configuration (DB URI, clés secrètes…)

import os

class Config:
    # Utilise une variable d'environnement SECRET_KEY si existante, sinon une valeur par défaut (pas secure en prod)
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev_secret_key_please_change")
    # Adapter user:password@host:port/dbname si nécessaire
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "mysql+pymysql://root:@localhost/ecommerce_db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
