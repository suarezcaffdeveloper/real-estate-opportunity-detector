from app import create_app
from app.extensions import db

# 🔥 IMPORT CLAVE (esto faltaba)
from app.models.property import Property

app = create_app()

with app.app_context():
    db.create_all()
    print("Tablas registradas:", db.metadata.tables.keys())
    print("Base de datos y tablas creadas")