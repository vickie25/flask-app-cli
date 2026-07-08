import requests

BASE_URL = "https://world.openfoodfacts.org"

HEADERS = {
    "User-Agent": "InventoryManagementSystem/1.0 (student@example.com)"
}


def format_product(product):
    """
    Extract only the fields we care about from the OpenFoodFacts response.
    """

    return {
        "barcode": product.get("code"),
        "product_name": product.get("product_name"),
        "brand": product.get("brands"),
        "category": product.get("categories"),
        "ingredients": product.get("ingredients_text"),
        "image": product.get("image_front_url")
    }


def search_by_barcode(barcode):
    """
    Search OpenFoodFacts using a barcode.
    """

    url = f"{BASE_URL}/api/v2/product/{barcode}.json"

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data.get("status") != 1:
            return None

        return format_product(data["product"])

    except requests.RequestException:
        return None


def search_by_name(product_name):
    """
    Search products by name.
    """

    url = f"{BASE_URL}/cgi/search.pl"

    params = {
        "search_terms": product_name,
        "search_simple": 1,
        "action": "process",
        "json": 1,
        "page_size": 10
    }

    try:
        response = requests.get(
            url,
            params=params,
            headers=HEADERS,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        products = []

        for product in data.get("products", [])[:10]:
            products.append(format_product(product))

        return products

    except requests.RequestException:
        return []