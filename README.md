# Warehouse Management System

A simple command-line warehouse management application built with Python. The project uses classes, a list, and a dictionary to manage product information and inventory operations.

## Features

- Add new products with a name, price, and quantity.
- Prevent duplicate product registration.
- Delete products from the warehouse.
- Display all registered products.
- Search for a product by name.
- Sell products and automatically update the remaining stock.
- Calculate the total price of each sale.
- List products with fewer than five units in stock.

## Concepts Demonstrated

- Object-oriented programming with `Product` and `Warehouse` classes.
- Python lists and dictionaries.
- Functions and class methods.
- Loops and conditional statements.
- Basic inventory calculations.

## Requirements

- Python 3
- No external Python packages are required.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sepidl/my-warehouse-management.git
cd my-warehouse-management
```

### 2. Run the program

On Windows:

```bash
py warehouse.py
```

On macOS or Linux:

```bash
python3 warehouse.py
```

## How to Use

Run the program and select an option from the menu:

1. **Add product** — enter a product name, price, and quantity.
2. **Delete product** — remove a product from the warehouse.
3. **Show products** — display all registered products.
4. **Search product** — find a product by its name.
5. **Sell product** — enter a product name and quantity to sell.
6. **Show low-stock products** — display products with fewer than five units remaining.
7. **Exit** — close the program.

## Project Structure

```text
my-warehouse-management/
└── warehouse.py
```

## Data Storage

Product information is stored in memory while the program is running. The current version does not save inventory data to a file or database, so the data is reset when the program exits.

## Contributing

Feedback, bug reports, and improvement suggestions are welcome. Please open an [Issue](https://github.com/sepidl/my-warehouse-management/issues) to report a problem. You can also submit a Pull Request with your proposed changes.

## License

No license has been specified for this project yet. All rights are reserved by the repository owner unless a license is added.
