# Point d’entrée de l’app

from app import create_app

app = create_app()

if __name__ == "__main__":
    # debug True (désactiver en production)
    app.run(debug=True)