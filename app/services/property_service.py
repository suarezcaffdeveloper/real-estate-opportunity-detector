from app.models.property import Property
from app import db

def create_property(data):
    property = Property(
        title=data.get("title"),
        price=data.get("price"),
        currency=data.get("currency"),
        location=data.get("location"),
        zone=data.get("zone"),
        property_type=data.get("property_type"),
        surface=data.get("surface")
    )

    db.session.add(property)
    db.session.commit()

    return property