from app.extensions import db
from datetime import datetime

class PriceHistory(db.Model):
    __tablename__ = "price_history"

    id = db.Column(db.Integer, primary_key=True)

    property_id = db.Column(
        db.Integer,
        db.ForeignKey("properties.id"),
        nullable=False
    )

    price = db.Column(db.Float, nullable=False)
    currency = db.Column(db.String(10), default="USD")

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relación con Property
    property = db.relationship(
        "Property",
        backref=db.backref("price_history", lazy=True)
    )

    def __repr__(self):
        return f"<PriceHistory {self.property_id} - {self.price}>"