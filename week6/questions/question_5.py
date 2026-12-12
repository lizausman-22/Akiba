
class Product:
    # Class attribute
    store_name = "ABC Store"

    def __init__(self, name, price):
        # Instance attributes
        self.name = name
        self.price = price

    # Instance method
    def display_product(self):
        print("Store:", Product.store_name)
        print("Product:", self.name)
        print("Price:", self.price, "Birr")

    # Class method
    @classmethod
    def change_store_name(cls, new_name):
        cls.store_name = new_name

    # Static method
    @staticmethod
    def is_valid_price(price):
        return price > 0


class ShoppingCart:
    def __init__(self):
        self.products = []

    # Add a product to the cart
    def add_product(self, product):
        if Product.is_valid_price(product.price):
            self.products.append(product)
            print(product.name, "added to cart.")
        else:
            print("Invalid product price!")

    # Calculate total price
    def calculate_total(self):
        total = 0

        for product in self.products:
            total += product.price

        return total

    # Display cart information
    def display_cart(self):
        print("\n========== SHOPPING CART ==========")

        for product in self.products:
            print("Product:", product.name)
            print("Price:", product.price, "Birr")
            print("----------------------")

        print("Total:", self.calculate_total(), "Birr")
        print("Store:", Product.store_name)


# Create product objects
product1 = Product("Laptop", 50000)
product2 = Product("Mouse", 800)
product3 = Product("Keyboard", 1500)

# Display a product
product1.display_product()

# Change store name
Product.change_store_name("Tech Store")

# Create a shopping cart
cart = ShoppingCart()

# Add products to the cart
cart.add_product(product1)
cart.add_product(product2)
cart.add_product(product3)

# Display shopping cart
cart.display_cart()
