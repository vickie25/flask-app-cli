# Inventory Management System - Flask REST API

## Project Overview

The **Inventory Management System** is a Flask-based REST API developed as an administrator portal for managing inventory in a small retail business. The application allows users to perform complete CRUD (Create, Read, Update, Delete) operations on inventory items while integrating with the **OpenFoodFacts API** to retrieve real-world product information using either a product barcode or product name.

The project follows RESTful API design principles and includes a Command Line Interface (CLI) that communicates with the Flask API using HTTP requests. A temporary in-memory data structure is used to simulate a database, making the project lightweight and easy to understand while demonstrating core backend development concepts.

---

# Features

### Inventory Management

* View all inventory items
* View a single inventory item
* Add new inventory items
* Update existing inventory items
* Delete inventory items

### OpenFoodFacts Integration

* Search products by barcode
* Search products by product name
* Retrieve product details including:

  * Product name
  * Brand
  * Category
  * Ingredients
  * Product image (if available)

### Command Line Interface (CLI)

The administrator CLI allows users to interact with the Flask API without using Postman or a browser.

Available options include:

1. View Inventory
2. View Product
3. Add Product
4. Update Product
5. Delete Product
6. Search OpenFoodFacts
7. Import Product from OpenFoodFacts
8. Exit

### REST API

The application exposes RESTful endpoints that can be tested using:

* Postman
* Thunder Client
* Insomnia
* Browser (GET endpoints)

### Testing

The project includes unit tests for:

* Flask API endpoints
* Storage functions
* External API interactions
* CLI functionality

Testing is implemented using **pytest** and **unittest.mock**.

---

# Technologies Used

* Python 3
* Flask
* Requests
* Pytest
* Python Dotenv
* Git
* GitHub
* OpenFoodFacts API

---

# Project Structure

```text
inventory-management-system/
│
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── routes.py
│   ├── services.py
│   ├── storage.py
│   └── validators.py
│
├── cli/
│   ├── __init__.py
│   └── client.py
│
├── data/
│   └── inventory.py
│
├── tests/
│   ├── test_routes.py
│   ├── test_storage.py
│   ├── test_services.py
│   └── test_cli.py
│
├── docs/
│
├── run.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

# System Architecture

```text
                 Administrator
                       │
                       ▼
            Command Line Interface
                       │
             HTTP Requests (requests)
                       │
                       ▼
                Flask REST API
                       │
        ┌──────────────┴──────────────┐
        ▼                             ▼
 Storage Layer                OpenFoodFacts Service
        │                             │
        ▼                             ▼
 Mock Inventory Array         OpenFoodFacts API
```

---

# Installation

## 1. Clone the Repository

```bash
git clone https://github.com/yourusername/inventory-management-system.git
```

Navigate into the project folder.

```bash
cd inventory-management-system
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate it.

Command Prompt

```bash
venv\Scripts\activate
```

PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Run the Flask API

```bash
python run.py
```

The API will start on

```text
http://127.0.0.1:5000
```

---

## 5. Run the CLI

Open a second terminal.

```bash
python cli/client.py
```

Ensure the Flask server is running before launching the CLI.

---

# REST API Endpoints

## Home

| Method | Endpoint | Description |
| ------ | -------- | ----------- |
| GET    | /        | API Status  |

---

## Inventory

| Method | Endpoint        | Description                      |
| ------ | --------------- | -------------------------------- |
| GET    | /inventory      | Retrieve all inventory items     |
| GET    | /inventory/<id> | Retrieve a single inventory item |
| POST   | /inventory      | Create a new inventory item      |
| PATCH  | /inventory/<id> | Update an inventory item         |
| DELETE | /inventory/<id> | Delete an inventory item         |

---

## OpenFoodFacts

| Method | Endpoint                    | Description                   |
| ------ | --------------------------- | ----------------------------- |
| GET    | /search/barcode/<barcode>   | Search product by barcode     |
| GET    | /search/name/<name>         | Search products by name       |
| POST   | /inventory/import/<barcode> | Import product into inventory |

---

# Example API Requests

## Get All Products

```http
GET /inventory
```

---

## Get Product

```http
GET /inventory/1
```

---

## Create Product

```json
POST /inventory

{
    "barcode": "123456789",
    "product_name": "Orange Juice",
    "brand": "Tropicana",
    "category": "Juice",
    "price": 5.99,
    "stock": 20,
    "ingredients": "Orange Juice"
}
```

---

## Update Product

```json
PATCH /inventory/1

{
    "price": 6.50,
    "stock": 30
}
```

---

## Delete Product

```http
DELETE /inventory/1
```

---

## Search OpenFoodFacts

```http
GET /search/barcode/3017620422003
```

---

# Data Model

Each inventory item follows the structure below.

```json
{
    "id": 1,
    "barcode": "3017620422003",
    "product_name": "Nutella",
    "brand": "Ferrero",
    "category": "Spread",
    "price": 8.99,
    "stock": 15,
    "ingredients": "Sugar, Palm Oil, Hazelnuts"
}
```

---

# Mock Database

To simplify development, the project uses a Python list to simulate a database. The inventory is stored in:

```text
data/inventory.py
```

Each item is assigned a unique ID when created.

---

# External API

This application integrates with the OpenFoodFacts API.

Information retrieved includes:

* Product Name
* Barcode
* Brand
* Category
* Ingredients
* Product Image

Official API:

https://world.openfoodfacts.org/

---

# Error Handling

The application returns meaningful HTTP status codes.

| Status Code | Meaning               |
| ----------- | --------------------- |
| 200         | Request Successful    |
| 201         | Resource Created      |
| 400         | Bad Request           |
| 404         | Resource Not Found    |
| 500         | Internal Server Error |

---

# Testing

Run all tests using:

```bash
pytest
```

The test suite covers:

* CRUD operations
* Flask endpoints
* Storage layer
* CLI interactions
* External API integration using mocked responses

---

# Git Workflow

Development follows a feature branch workflow.

Example branches include:

* feature/flask-api
* feature/storage
* feature/openfoodfacts
* feature/cli
* feature/testing

Each feature is developed independently before being merged into the `main` branch.

---

# Future Improvements

Possible enhancements include:

* Persistent database using SQLite or PostgreSQL
* User authentication and authorization
* Inventory analytics dashboard
* Product image uploads
* Barcode scanner integration
* Web-based administrator dashboard
* Docker containerization
* Deployment to Render or Railway

---

# Learning Outcomes

This project demonstrates practical knowledge of:

* Flask application factories
* RESTful API development
* CRUD operations
* Python package organization
* HTTP request handling
* External API integration
* Command Line Interface development
* Unit testing with pytest
* Git and GitHub workflow
* Software project organization
* Backend application architecture

---

