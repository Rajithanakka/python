def display_laptop_options():
    # Display available laptop options
    print("\nAvailable Laptops for Sale:")
    print("1. Dell Inspiron - $500")
    print("2. HP Pavilion - $600")
    print("3. MacBook Air - $1200")
    print("4. ASUS ZenBook - $800")
    print("5. Lenovo ThinkPad - $700")

def check_availability(choice):
    # Check availability and price of selected laptop
    if choice == 1:
        return "Dell Inspiron", 500
    elif choice == 2:
        return "HP Pavilion", 600
    elif choice == 3:
        return "MacBook Air", 1200
    elif choice == 4:
        return "ASUS ZenBook", 800
    elif choice == 5:
        return "Lenovo ThinkPad", 700
    else:
        return None, 0  # Invalid choice

def laptop_purchase():
    print("Welcome to the Laptop Store!")

    # Display available laptops
    display_laptop_options()

    try:
        # Ask the user to choose a laptop
        choice = int(input("\nPlease choose a laptop by entering the corresponding number (1-5): "))

        # Get laptop details based on user's choice
        laptop, price = check_availability(choice)

        if laptop is None:
            print("Invalid choice! Please select a valid option.")
        else:
            # Ask user if they want to purchase the chosen laptop
            print(f"\nYou selected {laptop} priced at ${price}.")
            confirm = input("Would you like to purchase this laptop? (yes/no): ").lower()

            # Conditional check based on user's confirmation
            if confirm == 'yes':
                print(f"\nThank you for purchasing the {laptop} for ${price}. Enjoy your new laptop!")
            elif confirm == 'no':
                print("\nNo worries! Feel free to browse more options.")
            else:
                print("\nInvalid response. Please enter 'yes' or 'no'.")
    except ValueError:
        print("\nInvalid input. Please enter a number corresponding to the laptop choice.")

# Run the laptop purchase system
laptop_purchase()

