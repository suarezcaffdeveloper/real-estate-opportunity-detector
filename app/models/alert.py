from app.extensions import db
from datetime import datetime

class Alert(db.Model):
    __tablename__ = "alerts"

    id = db.Column(db.Integer, primary_key=True)

    property_id = db.Column(
        db.Integer,
        db.ForeignKey("properties.id"),
        nullable=False
    )

    alert_type = db.Column(db.String(50))  # price_drop, opportunity, etc.
    message = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    property = db.relationship(
        "Property",
        backref=db.backref("alerts", lazy=True)
    )

    def __repr__(self):
        return f"<Alert {self.alert_type}>"