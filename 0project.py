 
class GroceryStore:
    def __init__(self):
        # Initialize inventory with items and their prices
        self.inventory = {
            'apple': 1.00,
            'banana': 0.50,
            'carrot': 0.80,
            'milk': 1.50,
            'bread': 2.00,
            'cheese': 3.00
        }
        self.cart = {}

    def display_inventory(self):
        # Display available items in the store
        print("\nAvailable groceries:")
        for item, price in self.inventory.items():
            print(f"{item.capitalize()} - ${price:.2f}")

    def add_to_cart(self, item, quantity):
        # Add items to the shopping cart
        if item in self.inventory:
            if item in self.cart:
                self.cart[item] += quantity
            else:
                self.cart[item] = quantity
            print(f"Added {quantity} {item}(s) to your cart.")
        else:
            print(f"Sorry, {item} is not available in the store.")

    def view_cart(self):
        # View the current items in the cart
        if not self.cart:
            print("\nYour cart is empty.")
        else:
            print("\nYour cart contains:")
            total = 0
            for item, quantity in self.cart.items():
                price = self.inventory[item]
                item_total = price * quantity
                total += item_total
                print(f"{item.capitalize()} - {quantity} x ${price:.2f} = ${item_total:.2f}")
            print(f"\nTotal: ${total:.2f}")

    def checkout(self):
        # Proceed to checkout
        if not self.cart:
            print("\nYour cart is empty. Please add items before checking out.")
        else:
            self.view_cart()
            print("\nThank you for shopping with us! Have a great day!")

def main():
    store = GroceryStore()

    while True:
        print("\nWelcome to the Grocery Store!")
        print("1. View Inventory")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Checkout")
        print("5. Exit")

        choice = input("\nPlease choose an option (1-5): ")

        if choice == '1':
            store.display_inventory()
        elif choice == '2':
            item = input("Enter the item you want to add to your cart: ").lower()
            quantity = int(input(f"How many {item}s would you like to add? "))
            store.add_to_cart(item, quantity)
        elif choice == '3':
            store.view_cart()
        elif choice == '4':
            store.checkout()
            break  # Exit the loop after checkout
        elif choice == '5':
            print("Thank you for visiting! Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
