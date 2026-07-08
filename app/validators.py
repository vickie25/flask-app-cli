REQUIRED_FIELDS = [
    "barcode",
    "product_name",
    "brand",
    "price",
    "stock"
]


def validate_product(data):
    """
    Validate that all required fields are present.
    """

    missing = []

    for field in REQUIRED_FIELDS:
        if field not in data:
            missing.append(field)

    return missing