from app import create_app, db
from app.services.property_service import create_property

app = create_app()

def fetch_properties():
    # SIMULACIÓN (después podés usar scraping o API real)
    data = [
        {
            "title": "Depto en Rosario",
            "price": 50000,
            "currency": "USD",
            "location": "Rosario",
            "zone": "Centro",
            "property_type": "Departamento",
            "surface": 45
        }
    ]

    with app.app_context():
        for prop in data:
            create_property(prop)

if __name__ == "__main__":
    fetch_properties()