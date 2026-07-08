import requests

BASE_URL = "http://127.0.0.1:5000"


# ============================================================
# MENU
# ============================================================

def display_menu():
    print("\n" + "=" * 45)
    print("      Inventory Management System")
    print("=" * 45)
    print("1. View Inventory")
    print("2. View Product")
    print("3. Add Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Search OpenFoodFacts by Barcode")
    print("7. Import Product from OpenFoodFacts")
    print("8. Exit")


# ============================================================
# VIEW ALL INVENTORY
# ============================================================

def view_inventory():
    try:
        response = requests.get(f"{BASE_URL}/inventory")
    except requests.ConnectionError:
        print("\n[Error] Cannot connect to the server. Is Flask running?")
        return

    if response.status_code == 200:
        inventory = response.json()

        if not inventory:
            print("\nInventory is empty.")
            return

        print("\nInventory\n")
        for item in inventory:
            print(f"ID       : {item['id']}")
            print(f"Product  : {item['product_name']}")
            print(f"Brand    : {item['brand']}")
            print(f"Category : {item['category']}")
            print(f"Price    : ${item['price']}")
            print(f"Stock    : {item['stock']}")
            print("-" * 40)
    else:
        print("\n[Error] Unable to retrieve inventory.")


# ============================================================
# VIEW ONE PRODUCT
# ============================================================

def view_product():
    item_id = input("\nEnter Product ID: ").strip()

    if not item_id.isdigit():
        print("[Error] ID must be a number.")
        return

    try:
        response = requests.get(f"{BASE_URL}/inventory/{item_id}")
    except requests.ConnectionError:
        print("\n[Error] Cannot connect to the server. Is Flask running?")
        return

    if response.status_code == 200:
        product = response.json()
        print("\nProduct Details\n")
        for key, value in product.items():
            print(f"{key}: {value}")
    else:
        print("\n[Error] Product not found.")


# ============================================================
# ADD PRODUCT
# ============================================================

def add_product():
    print("\nAdd Product\n")

    try:
        price_input = input("Price: ").strip()
        stock_input = input("Stock: ").strip()

        product = {
            "barcode":      input("Barcode: ").strip(),
            "product_name": input("Product Name: ").strip(),
            "brand":        input("Brand: ").strip(),
            "category":     input("Category: ").strip(),
            "price":        float(price_input),
            "stock":        int(stock_input),
            "ingredients":  input("Ingredients: ").strip(),
        }
    except ValueError:
        print("\n[Error] Price must be a decimal number and Stock must be a whole number.")
        return

    try:
        response = requests.post(f"{BASE_URL}/inventory", json=product)
    except requests.ConnectionError:
        print("\n[Error] Cannot connect to the server. Is Flask running?")
        return

    if response.status_code == 201:
        print("\nProduct added successfully.")
        created = response.json()
        print(f"Assigned ID: {created['id']}")
    else:
        print("\n[Error]", response.json())


# ============================================================
# UPDATE PRODUCT
# ============================================================

def update_product():
    item_id = input("\nEnter Product ID: ").strip()

    if not item_id.isdigit():
        print("[Error] ID must be a number.")
        return

    print("\nLeave blank to keep the current value.\n")

    updates = {}

    price = input("New Price: ").strip()
    if price:
        try:
            updates["price"] = float(price)
        except ValueError:
            print("[Error] Price must be a decimal number.")
            return

    stock = input("New Stock: ").strip()
    if stock:
        try:
            updates["stock"] = int(stock)
        except ValueError:
            print("[Error] Stock must be a whole number.")
            return

    if not updates:
        print("Nothing to update.")
        return

    try:
        response = requests.patch(f"{BASE_URL}/inventory/{item_id}", json=updates)
    except requests.ConnectionError:
        print("\n[Error] Cannot connect to the server. Is Flask running?")
        return

    if response.status_code == 200:
        print("\nProduct updated successfully.")
    else:
        print("\n[Error] Product not found.")


# ============================================================
# DELETE PRODUCT
# ============================================================

def delete_product():
    item_id = input("\nEnter Product ID: ").strip()

    if not item_id.isdigit():
        print("[Error] ID must be a number.")
        return

    confirm = input(f"Are you sure you want to delete product {item_id}? (yes/no): ").strip().lower()
    if confirm != "yes":
        print("Cancelled.")
        return

    try:
        response = requests.delete(f"{BASE_URL}/inventory/{item_id}")
    except requests.ConnectionError:
        print("\n[Error] Cannot connect to the server. Is Flask running?")
        return

    if response.status_code == 200:
        print("\nProduct deleted successfully.")
    else:
        print("\n[Error] Product not found.")


# ============================================================
# SEARCH OPENFOODFACTS BY BARCODE
# ============================================================

def search_food_api():
    barcode = input("\nEnter Barcode: ").strip()

    if not barcode:
        print("[Error] Barcode cannot be empty.")
        return

    try:
        response = requests.get(f"{BASE_URL}/search/barcode/{barcode}")
    except requests.ConnectionError:
        print("\n[Error] Cannot connect to the server. Is Flask running?")
        return

    if response.status_code == 200:
        product = response.json()
        print("\nFound Product\n")
        for key, value in product.items():
            print(f"{key}: {value}")
    else:
        print("\n[Error] No product found for that barcode.")


# ============================================================
# IMPORT PRODUCT FROM OPENFOODFACTS INTO INVENTORY
# ============================================================

def import_product():
    barcode = input("\nEnter Barcode to Import: ").strip()

    if not barcode:
        print("[Error] Barcode cannot be empty.")
        return

    try:
        response = requests.post(f"{BASE_URL}/inventory/import/{barcode}")
    except requests.ConnectionError:
        print("\n[Error] Cannot connect to the server. Is Flask running?")
        return

    if response.status_code == 201:
        print("\nProduct imported successfully!")
        product = response.json()
        for key, value in product.items():
            print(f"{key}: {value}")
    else:
        print("\n[Error]", response.json().get("error", "Import failed."))


# ============================================================
# MAIN LOOP
# ============================================================

def main():
    print("\nWelcome to the Inventory Management System")
    print("Make sure the Flask server is running before using this CLI.")

    while True:
        display_menu()

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            view_inventory()
        elif choice == "2":
            view_product()
        elif choice == "3":
            add_product()
        elif choice == "4":
            update_product()
        elif choice == "5":
            delete_product()
        elif choice == "6":
            search_food_api()
        elif choice == "7":
            import_product()
        elif choice == "8":
            print("\nGoodbye!\n")
            break
        else:
            print("\n[Error] Invalid option. Please choose a number between 1 and 8.")


if __name__ == "__main__":
    main()
