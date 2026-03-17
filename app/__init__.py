from flask import Flask
from config.config import Config
from app.extensions import db
from app.models import property

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    from app.routes.property_routes import property_bp
    app.register_blueprint(property_bp)
    
    return app