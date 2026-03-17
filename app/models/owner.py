from app.extensions import db

class Owner(db.Model):
    __tablename__ = "owners"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255))
    phone = db.Column(db.String(50))

    created_at = db.Column(db.DateTime)

    def __repr__(self):
        return f"<Owner {self.name}>"