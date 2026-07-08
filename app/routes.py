from flask import Blueprint, jsonify, request
from app.storage import (
    get_all_items,
    get_item_by_id,
    add_item,
    update_item,
    delete_item,
)

from app.validators import validate_product
from app.services import search_by_barcode, search_by_name

inventory_bp = Blueprint("inventory", __name__)


@inventory_bp.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Inventory Management API",
        "status": "running"
    })


# ----------------------------
# GET ALL PRODUCTS
# ----------------------------
@inventory_bp.route("/inventory", methods=["GET"])
def get_inventory():

    return jsonify(get_all_items()), 200


# ----------------------------
# GET ONE PRODUCT
# ----------------------------
@inventory_bp.route("/inventory/<int:item_id>", methods=["GET"])
def get_inventory_item(item_id):

    item = get_item_by_id(item_id)

    if item is None:
        return jsonify({
            "error": "Product not found"
        }), 404

    return jsonify(item), 200


# ----------------------------
# ADD PRODUCT
# ----------------------------
@inventory_bp.route("/inventory", methods=["POST"])
def create_inventory_item():

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body cannot be empty."
        }), 400

    missing = validate_product(data)

    if missing:
        return jsonify({
            "error": "Missing required fields",
            "missing_fields": missing
        }), 400

    new_item = add_item(data)

    return jsonify(new_item), 201


# ----------------------------
# UPDATE PRODUCT
# ----------------------------
@inventory_bp.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_inventory_item(item_id):

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Nothing to update."
        }), 400

    updated = update_item(item_id, data)

    if updated is None:
        return jsonify({
            "error": "Product not found."
        }), 404

    return jsonify(updated), 200


# ----------------------------
# DELETE PRODUCT
# ----------------------------
@inventory_bp.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_inventory_item(item_id):

    deleted = delete_item(item_id)

    if not deleted:
        return jsonify({
            "error": "Product not found."
        }), 404

    return jsonify({
        "message": "Product deleted successfully."
    }), 200


# ----------------------------
# SEARCH BY BARCODE
# ----------------------------
@inventory_bp.route("/search/barcode/<barcode>", methods=["GET"])
def find_barcode(barcode):

    product = search_by_barcode(barcode)

    if product is None:
        return jsonify({
            "error": "Product not found."
        }), 404

    return jsonify(product), 200


# ----------------------------
# SEARCH BY NAME
# ----------------------------
@inventory_bp.route("/search/name/<name>", methods=["GET"])
def find_product_name(name):

    products = search_by_name(name)

    if not products:
        return jsonify({
            "error": "No matching products found."
        }), 404

    return jsonify(products), 200


# ----------------------------
# IMPORT PRODUCT FROM OPENFOODFACTS
# ----------------------------
@inventory_bp.route("/inventory/import/<barcode>", methods=["POST"])
def import_from_api(barcode):

    product = search_by_barcode(barcode)

    if product is None:
        return jsonify({
            "error": "No product found for that barcode on OpenFoodFacts."
        }), 404

    new_item = add_item({
        "barcode":      product.get("barcode"),
        "product_name": product.get("product_name"),
        "brand":        product.get("brand"),
        "category":     product.get("category"),
        "ingredients":  product.get("ingredients"),
        "price":        0.0,
        "stock":        0,
    })

    return jsonify(new_item), 201
