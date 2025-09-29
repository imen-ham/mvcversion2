# Configuration (DB URI, clés secrètes…)

import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "dev_secret_key"
    SQLALCHEMY_DATABASE_URI = (
        os.environ.get("DATABASE_URL")
        or "mysql+pymysql://root:@localhost/ecommerce_db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
