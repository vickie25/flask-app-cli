from flask import Blueprint, jsonify

inventory_bp = Blueprint("inventory", __name__)


@inventory_bp.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Inventory Management API",
        "status": "running"
    })