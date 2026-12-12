# Online Sales Analysis

A small Python project that demonstrates product inventory management and a customer shopping cart for an online store. It uses classes and modules to organize the code and selects products randomly for a checkout example.

## Features

- Add products to the inventory.
- Display the available products and their total inventory value.
- Remove a product from the inventory by name, ignoring letter case.
- Add products to a shopping cart and display the cart contents.
- Calculate the cart total.
- Select three products at random for the cart demonstration.

## Classes and Modules

### `Product` — `product.py`

Represents a product with a name, price, and quantity. It provides methods to display product information and update its quantity.

### `ProductManager` — `product_manager.py`

Stores inventory items in a list and provides methods to add products, display all products, calculate the total inventory value, and remove a product by name. The inventory entries are stored as dictionaries containing a product name and price.

### `Cart` — `cart.py`

Stores products in `cart_items`. It can add a product, display the cart contents, and calculate the total of the prices in the cart.

### `main.py`

Creates a product manager, adds four sample products, and displays the inventory and its total value. It then randomly selects three inventory items, adds them to a cart as `Product` instances, and displays the cart and checkout total.

## Requirements

- Python 3
- No third-party packages are required; `random` is part of the Python standard library.

## Run the Project

From the project directory, run:

```bash
python main.py
```

The four products placed in the cart are chosen randomly each time the program runs.

## Project Structure

```text
online_sales_analysis/
├── product.py
├── product_manager.py
├── cart.py
├── main.py
└── README.md
```
