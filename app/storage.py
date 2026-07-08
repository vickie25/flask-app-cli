from data.inventory import inventory


def get_all_items():
    """Return every inventory item."""
    return inventory


def get_item_by_id(item_id):
    """Return a single item or None."""
    for item in inventory:
        if item["id"] == item_id:
            return item
    return None


def generate_new_id():
    """Generate the next available ID."""
    if not inventory:
        return 1

    return max(item["id"] for item in inventory) + 1


def add_item(data):
    """Add a new inventory item."""

    new_item = {
        "id": generate_new_id(),
        "barcode": data.get("barcode"),
        "product_name": data.get("product_name"),
        "brand": data.get("brand"),
        "category": data.get("category"),
        "price": data.get("price"),
        "stock": data.get("stock"),
        "ingredients": data.get("ingredients")
    }

    inventory.append(new_item)

    return new_item


def update_item(item_id, updates):
    """Update an existing inventory item."""

    item = get_item_by_id(item_id)

    if item is None:
        return None

    item.update(updates)

    return item


def delete_item(item_id):
    """Delete an inventory item."""

    item = get_item_by_id(item_id)

    if item is None:
        return False

    inventory.remove(item)

    return True