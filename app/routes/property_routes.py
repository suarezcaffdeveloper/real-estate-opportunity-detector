from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.property import Property
from app.models.price_history import PriceHistory
from app.models.alert import Alert

property_bp = Blueprint("property_bp", __name__)


# ✅ Crear propiedad
@property_bp.route("/properties", methods=["POST"])
def create_property():
    data = request.get_json()

    try:
        new_property = Property(
            title=data.get("title"),
            price=data.get("price"),
            currency=data.get("currency"),
            location=data.get("location"),
            zone=data.get("zone"),
            property_type=data.get("property_type"),
            surface=data.get("surface"),
        )

        db.session.add(new_property)
        db.session.commit()

        return jsonify({
            "message": "Propiedad creada correctamente",
            "id": new_property.id
        }), 201

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 400

@property_bp.route("/properties", methods=["GET"])
def get_properties():
    try:
        properties = Property.query.all()

        result = []

        for prop in properties:
            result.append({
                "id": prop.id,
                "title": prop.title,
                "price": prop.price,
                "currency": prop.currency,
                "location": prop.location,
                "zone": prop.zone,
                "property_type": prop.property_type,
                "surface": prop.surface
            })

        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 400
    

# ✅ Crear registro de precio
@property_bp.route("/price-history", methods=["POST"])
def create_price_history():
    data = request.get_json()

    try:
        property_id = data.get("property_id")
        price = data.get("price")
        currency = data.get("currency", "USD")

        # 🔍 Validaciones
        if not property_id or not price:
            return jsonify({
                "error": "property_id y price son obligatorios"
            }), 400

        if price <= 0:
            return jsonify({
                "error": "El precio debe ser mayor a 0"
            }), 400

        # 🔎 Verificar propiedad
        property_exists = Property.query.get(property_id)

        if not property_exists:
            return jsonify({
                "error": "La propiedad no existe"
            }), 404

        # 🔍 Obtener último precio
        last_price = PriceHistory.query \
            .filter_by(property_id=property_id) \
            .order_by(PriceHistory.created_at.desc()) \
            .first()

        # 💾 Crear nuevo registro
        new_price = PriceHistory(
            property_id=property_id,
            price=price,
            currency=currency
        )

        db.session.add(new_price)

        # 🚨 DETECCIÓN DE CAMBIO
        alert_created = False

        if last_price:
            if price < last_price.price:
                difference = last_price.price - price
                percentage = (difference / last_price.price) * 100

                alert = Alert(
                    property_id=property_id,
                    alert_type="price_drop",
                    message=f"El precio bajó de {last_price.price} a {price} ({percentage:.2f}% ↓)"
                )

                db.session.add(alert)
                alert_created = True

        db.session.commit()

        return jsonify({
            "message": "Precio registrado correctamente",
            "price_history_id": new_price.id,
            "alert_created": alert_created
        }), 201

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 400
    
# ✅ Obtener todas las alertas
@property_bp.route("/alerts", methods=["GET"])
def get_alerts():
    try:
        alerts = Alert.query.filter_by(alert_type="price_drop").order_by(Alert.created_at.desc()).all()

        result = []

        for alert in alerts:
            result.append({
                "id": alert.id,
                "property_id": alert.property_id,
                "property_title": alert.property.title,
                "alert_type": alert.alert_type,
                "message": alert.message,
                "created_at": alert.created_at
            })

        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 400
    
@property_bp.route("/alerts/<int:property_id>", methods=["GET"])
def get_alerts_by_property(property_id):
    alerts = Alert.query.filter_by(property_id=property_id).all()

    return jsonify([
        {
            "id": a.id,
            "message": a.message
        } for a in alerts
    ])