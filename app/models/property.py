from app.extensions import db
from datetime import datetime

class Property(db.Model):
    __tablename__ = "properties"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255))
    price = db.Column(db.Float)
    currency = db.Column(db.String(10))
    location = db.Column(db.String(255))
    zone = db.Column(db.String(100))
    property_type = db.Column(db.String(50))
    surface = db.Column(db.Float)

    owner_id = db.Column(db.Integer, db.ForeignKey("owners.id"))

    owner = db.relationship("Owner", backref=db.backref("properties", lazy=True))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "price": self.price,
            "currency": self.currency,
            "location": self.location,
            "zone": self.zone,
            "property_type": self.property_type,
            "surface": self.surface
        }