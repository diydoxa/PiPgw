class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"{self.name}: ${self.price}, Stock: {self.stock}"

class ShoppingCart:
    def __init__(self):
        self.cart = []

    def add_item(self, product, quantity):
        if product.stock >= quantity:
            self.cart.append((product, quantity))
            product.stock -= quantity # Decrement stock as per logic
            print(f"Added {quantity} {product.name}(s) to the cart.")
        else:
            print(f"Only {product.stock} {product.name}(s) available.")

    def remove_item(self, product):
        for item in self.cart:
            if item[0] == product:
                self.cart.remove(item)
                product.stock += item[1] # Restore stock
                print(f"Removed {product.name} from the cart.")
                return
        print(f"{product.name} is not in the cart.")

    def calculate_total(self):
        total = 0
        for product, quantity in self.cart:
            total += product.price * quantity
        return total

    def __str__(self):
        if not self.cart: return "Your cart is empty."
        result = "Your Cart:\n"
        for product, quantity in self.cart:
            result += f"{product.name}: {quantity} x ${product.price} = ${product.price * quantity}\n"
        return result

class ProductCatalog:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def search_product(self, name):
        for product in self.products:
            if product.name == name:
                return product
        return None

