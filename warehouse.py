# Define a Product class to store information about each product.
class Product:
    # Initialize a product with its name, price, and available quantity.
    def __init__(self, name, price, count):
        self.name = name
        self.price = price
        self.count = count


# Define a Warehouse class to manage all products in the warehouse.
class Warehouse:
    # Create an empty list and dictionary to store products.
    def __init__(self):
        self.products = []
        self.product_dict = {}

    # Add a new product to the warehouse.
    def add_product(self):
        # Ask the user for the product name.
        name = input("name product= ")

        # Prevent registering a product that already exists.
        if name in self.product_dict:
            print("The product has been registered!")
            return

        # Get the product price and initial quantity.
        price = int(input("product price= "))
        count = int(input("product count= "))

        # Make sure that price and quantity are not negative.
        if price < 0 or count < 0:
            print("Erorr!")
            return

        # Create a Product object and save it in both data structures.
        product = Product(name, price, count)
        self.products.append(product)
        self.product_dict[name] = product

        print("The product was successfully registered.")

    # Delete a product from the warehouse.
    def delete_product(self):
        # Ask which product should be deleted.
        name = input("enter product name= ")

        # Check whether the product exists before deleting it.
        if name in self.product_dict:
            product = self.product_dict[name]

            # Remove the product from the list and dictionary.
            self.products.remove(product)
            del self.product_dict[name]

            print("product deleted")
        else:
            print("not found")

    # Display information about all products.
    def show_products(self):
        # Check whether the warehouse contains any products.
        if len(self.products) == 0:
            print("The warehouse is empty")
            return

        # Go through the product list and print each product's details.
        for product in self.products:
            print("name=", product.name)
            print("price=", product.price)
            print("count=", product.count)

    # Search for a product by its name.
    def search_product(self):
        name = input("enter product name= ")

        # If the product exists, display its price and quantity.
        if name in self.product_dict:
            product = self.product_dict[name]
            print("price=", product.price)
            print("count=", product.count)
        else:
            print("not found")

    # Sell a selected quantity of a product.
    def sell_product(self):
        name = input("enter product name= ")

        # Check that the requested product is registered.
        if name in self.product_dict:
            product = self.product_dict[name]

            # Ask how many units the customer wants to buy.
            amount = int(input("number of sells "))

            # The sale quantity must be greater than zero.
            if amount <= 0:
                print("Error(amount>0)")

            # Check that enough units are available before completing the sale.
            elif amount <= product.count:
                # Reduce the inventory by the sold quantity.
                product.count -= amount

                # Calculate the total price of the sale.
                total_price = amount * product.price

                print("successfully registered")
                print("Total Amount=", total_price)
                print("Remaining Inventory=", product.count)

            else:
                print("Insufficient fund!")

        else:
            print("not found")

    # Display products whose available quantity is less than five.
    def low_stock(self):
        # Track whether at least one low-stock product is found.
        found = False

        # Check the quantity of every product in the warehouse.
        for product in self.products:
            if product.count < 5:
                print("name=", product.name)
                print("count", product.count)
                found = True

        # Display a message if no low-stock products were found.
        if not found:
            print("not found")


# Define the main function that controls the warehouse management menu.
def main():

    # Create a Warehouse object to manage the products.
    warehouse = Warehouse()

    # Keep showing the menu until the user chooses to exit.
    while True:

        # Display all available warehouse operations.
        print("\n_ Warehouse Management System_")
        print("1. add product")
        print("2. delete product")
        print("3. show product")
        print("4. search product")
        print("5. sell product")
        print("6. Show product with less than 5 in stock")
        print("7. Exite")

        # Read the user's menu selection.
        choice = input("chose= ")

        # Run the method that matches the selected option.
        if choice == "1":
            warehouse.add_product()
        elif choice == "2":
            warehouse.delete_product()
        elif choice == "3":
            warehouse.show_products()
        elif choice == "4":
            warehouse.search_product()
        elif choice == "5":
            warehouse.sell_product()
        elif choice == "6":
            warehouse.low_stock()
        elif choice == "7":
            # Stop the loop and finish the program.
            print("programe the end")
            break

        else:
            # Handle any menu choice that is not valid.
            print("Invalid selection!")


# Start the warehouse management program.
main()
