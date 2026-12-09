
# ==========================================
# RESTAURANT / CAFE ORDER & INVENTORY MANAGER
# ==========================================


# STEP 1: CUSTOM EXCEPTION

class InsufficientStockError(Exception):
    pass


# STEP 2: INVENTORY CLASS

class Inventory:

    def __init__(self):

        self.stock = {
            "milk": 1000,
            "coffee": 500,
            "bread": 50,
            "cheese": 20,
            "flour": 1000,
            "sugar": 500
        }

        self.low_stock_limit = 100

    # Check ingredient availability

    def check_stock(self, ingredient, quantity):

        if ingredient not in self.stock:
            raise ValueError(f"Ingredient {ingredient} not found")

        if self.stock[ingredient] < quantity:

            raise InsufficientStockError(
                f"Insufficient {ingredient}! "
                f"Available: {self.stock[ingredient]}, "
                f"Required: {quantity}"
            )

    # Deduct stock

    def update_stock(self, ingredient, quantity):

        self.stock[ingredient] -= quantity

    # Add new stock

    def add_stock(self, ingredient, quantity):

        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if ingredient not in self.stock:
            raise ValueError("Ingredient not found")

        self.stock[ingredient] += quantity

        print(f"{ingredient} stock updated successfully!")

    # Display inventory

    def display_stock(self):

        print("\n========== INVENTORY ==========")

        for ingredient, quantity in self.stock.items():

            print(f"{ingredient}: {quantity}")

    # Low stock alert

    def check_low_stock(self):

        print("\n========== LOW STOCK ALERT ==========")

        found = False

        for ingredient, quantity in self.stock.items():

            if quantity < self.low_stock_limit:

                print(f"WARNING! {ingredient} stock is LOW: {quantity}")

                found = True

        if not found:
            print("All ingredients have sufficient stock.")


# STEP 3: MENU CLASS

class Menu:

    def __init__(self):

        self.items = {

            "coffee": {
                "price": 80,
                "ingredients": {
                    "milk": 100,
                    "coffee": 15
                }
            },

            "sandwich": {
                "price": 120,
                "ingredients": {
                    "bread": 2,
                    "cheese": 1
                }
            },

            "cake": {
                "price": 100,
                "ingredients": {
                    "flour": 100,
                    "sugar": 50
                }
            }

        }

    # Display menu

    def display_menu(self):

        print("\n========== CAFE MENU ==========")

        for item, details in self.items.items():

            print(f"{item.title()} - Rs.{details['price']}")


# STEP 4: ORDER CLASS

class Order:

    TAX_RATE = 0.05
    DISCOUNT_RATE = 0.10

    def __init__(self, inventory, menu):

        self.inventory = inventory
        self.menu = menu

        self.orders = []

    # Place order

    def place_order(self, item, quantity):

        item = item.lower()

        if item not in self.menu.items:

            print("Sorry! Item is not available.")

            return

        if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:

            print("Invalid quantity. Enter a positive whole number.")

            return

        details = self.menu.items[item]

        ingredients = details["ingredients"]

        # Check ALL ingredients before deducting anything

        try:

            for ingredient, amount in ingredients.items():

                required = amount * quantity

                self.inventory.check_stock(
                    ingredient, required
                )

        except InsufficientStockError as error:

            print("\nORDER FAILED:", error)

            return

        # Deduct ingredients after all checks pass

        for ingredient, amount in ingredients.items():

            required = amount * quantity

            self.inventory.update_stock(
                ingredient, required
            )

        # Calculate bill

        price = details["price"]

        subtotal = price * quantity

        if subtotal >= 500:

            discount = subtotal * self.DISCOUNT_RATE

        else:

            discount = 0

        discounted_amount = subtotal - discount

        tax = discounted_amount * self.TAX_RATE

        final_amount = discounted_amount + tax

        # Store order details

        order_details = {

            "item": item,
            "quantity": quantity,
            "subtotal": subtotal,
            "discount": discount,
            "tax": tax,
            "total": final_amount

        }

        self.orders.append(order_details)

        # Display bill

        print("\n========== CUSTOMER BILL ==========")

        print("Item:", item.title())

        print("Quantity:", quantity)

        print("Price:", price)

        print("Subtotal: Rs.", subtotal)

        print("Discount: Rs.", discount)

        print("Tax (5%): Rs.", round(tax, 2))

        print("Final Amount: Rs.", round(final_amount, 2))

        print("\nOrder placed successfully!")

    # Display order history

    def display_orders(self):

        print("\n========== ORDER HISTORY ==========")

        if not self.orders:

            print("No orders placed yet.")

            return

        for order in self.orders:

            print(
                f"{order['item'].title()} | "
                f"Quantity: {order['quantity']} | "
                f"Total: Rs.{order['total']:.2f}"
            )


# STEP 5: MAIN APPLICATION

def main():

    inventory = Inventory()

    menu = Menu()

    order = Order(inventory, menu)

    while True:

        print("\n========== CAFE MANAGEMENT SYSTEM ==========")

        print("1. Display Menu")

        print("2. Place Order")

        print("3. View Inventory")

        print("4. Add Stock")

        print("5. Check Low Stock")

        print("6. View Order History")

        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            menu.display_menu()

        elif choice == "2":

            menu.display_menu()

            item = input("\nEnter food item: ").strip()

            try:

                quantity = int(input("Enter quantity: "))

                order.place_order(item, quantity)

            except ValueError:

                print("Please enter a valid whole number.")

        elif choice == "3":

            inventory.display_stock()

        elif choice == "4":

            ingredient = input("Enter ingredient name: ").lower().strip()

            try:

                quantity = int(input("Enter quantity to add: "))

                inventory.add_stock(ingredient, quantity)

            except ValueError as error:

                print("Error:", error)

        elif choice == "5":

            inventory.check_low_stock()

        elif choice == "6":

            order.display_orders()

        elif choice == "7":

            print("Thank you for visiting our cafe!")

            break

        else:

            print("Invalid choice! Please try again.")


# STEP 6: RUN APPLICATION

if __name__ == "__main__":

    main()


# ==========================================
# STEP 7: BASIC TESTING
# ==========================================

def run_tests():

    inventory = Inventory()

    menu = Menu()

    order = Order(inventory, menu)

    # Test 1: Initial stock

    assert inventory.stock["milk"] == 1000

    # Test 2: Successful order

    order.place_order("coffee", 2)

    assert inventory.stock["milk"] == 800

    assert inventory.stock["coffee"] == 470

    # Test 3: Insufficient stock

    old_milk = inventory.stock["milk"]

    order.place_order("coffee", 20)

    assert inventory.stock["milk"] == old_milk

    # Test 4: Restocking

    inventory.add_stock("milk", 500)

    assert inventory.stock["milk"] == 1300

    # Test 5: Invalid item

    order.place_order("pizza", 1)

    print("\nALL BASIC TESTS PASSED!")




# OUTPUT
# ========== CAFE MANAGEMENT SYSTEM ==========
# 1. Display Menu
# 2. Place Order
# 3. View Inventory
# 4. Add Stock
# 5. Check Low Stock
# 6. View Order History
# 7. Exit

# Enter your choice: 1

# ========== CAFE MENU ==========
# Coffee - Rs.80
# Sandwich - Rs.120
# Cake - Rs.100

# ========== CAFE MANAGEMENT SYSTEM ==========
# 1. Display Menu
# 2. Place Order
# 3. View Inventory
# 4. Add Stock
# 5. Check Low Stock
# 6. View Order History
# 7. Exit

# Enter your choice: 2

# ========== CAFE MENU ==========
# Coffee - Rs.80
# Sandwich - Rs.120
# Cake - Rs.100

# Enter food item: coffee
# Enter quantity: 2

# ========== CUSTOMER BILL ==========
# Item: Coffee
# Quantity: 2
# Price: 80
# Subtotal: Rs. 160
# Discount: Rs. 0
# Tax (5%): Rs. 8.0
# Final Amount: Rs. 168.0

# Order placed successfully!

# ========== CAFE MANAGEMENT SYSTEM ==========
# 1. Display Menu
# 2. Place Order
# 3. View Inventory
# 4. Add Stock
# 5. Check Low Stock
# 6. View Order History
# 7. Exit

# Enter your choice: 3

# ========== INVENTORY ==========
# milk: 800
# coffee: 470
# bread: 50
# cheese: 20
# flour: 1000
# sugar: 500

# ========== CAFE MANAGEMENT SYSTEM ==========
# 1. Display Menu
# 2. Place Order
# 3. View Inventory
# 4. Add Stock
# 5. Check Low Stock
# 6. View Order History
# 7. Exit

# Enter your choice: 4
# Enter ingredient name: sugar
# Enter quantity to add: 2
# sugar stock updated successfully!

# ========== CAFE MANAGEMENT SYSTEM ==========
# 1. Display Menu
# 2. Place Order
# 3. View Inventory
# 4. Add Stock
# 5. Check Low Stock
# 6. View Order History
# 7. Exit

# Enter your choice: 5

# ========== LOW STOCK ALERT ==========
# WARNING! bread stock is LOW: 50
# WARNING! cheese stock is LOW: 20

# ========== CAFE MANAGEMENT SYSTEM ==========
# 1. Display Menu
# 2. Place Order
# 3. View Inventory
# 4. Add Stock
# 5. Check Low Stock
# 6. View Order History
# 7. Exit

# Enter your choice: 6

# ========== ORDER HISTORY ==========
# Coffee | Quantity: 2 | Total: Rs.168.00

# ========== CAFE MANAGEMENT SYSTEM ==========
# 1. Display Menu
# 2. Place Order
# 3. View Inventory
# 4. Add Stock
# 5. Check Low Stock
# 6. View Order History
# 7. Exit

# Enter your choice: 7
# Thank you for visiting our cafe!



