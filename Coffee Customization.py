def coffee_customizer():
    print("=== Welcome to Coffee Customizer ===")

    # Step 1: Choose Coffee Type
    print("\nChoose your coffee type:")
    print("1. Espresso\n2. Americano\n3. Cappuccino\n4. Latte\n5. Mocha")
    coffee_types = ["Espresso", "Americano", "Cappuccino", "Latte", "Mocha"]
    type_choice = int(input("Enter the number of your choice: "))
    coffee_type = coffee_types[type_choice - 1]

    # Step 2: Choose Size
    print("\nChoose your coffee size:")
    print("1. Small\n2. Medium\n3. Large")
    sizes = ["Small", "Medium", "Large"]
    size_choice = int(input("Enter the number of your choice: "))
    size = sizes[size_choice - 1]

    # Step 3: Choose Milk Option
    print("\nChoose your milk option:")
    print("1. Regular\n2. Skim\n3. Soy\n4. Almond\n5. No Milk")
    milks = ["Regular", "Skim", "Soy", "Almond", "No Milk"]
    milk_choice = int(input("Enter the number of your choice: "))
    milk = milks[milk_choice - 1]

    # Step 4: Sugar Level
    print("\nChoose your sugar level:")
    print("1. No Sugar\n2. Less Sugar\n3. Regular Sugar\n4. Extra Sweet")
    sugars = ["No Sugar", "Less Sugar", "Regular Sugar", "Extra Sweet"]
    sugar_choice = int(input("Enter the number of your choice: "))
    sugar = sugars[sugar_choice - 1]

    # Step 5: Add-ons
    print("\nChoose add-ons (separated by commas, or type 'none'):")
    print("1. Whipped Cream\n2. Cinnamon\n3. Chocolate Syrup\n4. Vanilla\n5. Caramel")
    add_on_options = ["Whipped Cream", "Cinnamon", "Chocolate Syrup", "Vanilla", "Caramel"]
    add_on_input = input("Enter the numbers of your choices (e.g., 1,3,5): ").lower()

    if add_on_input == "none":
        add_ons = []
    else:
        add_on_indexes = [int(num.strip()) - 1 for num in add_on_input.split(",") if num.strip().isdigit()]
        add_ons = [add_on_options[i] for i in add_on_indexes if 0 <= i < len(add_on_options)]

    # Final Output
    print("\n--- Your Custom Coffee Order ---")
    print(f"Type: {coffee_type}")
    print(f"Size: {size}")
    print(f"Milk: {milk}")
    print(f"Sugar: {sugar}")
    print(f"Add-ons: {', '.join(add_ons) if add_ons else 'None'}")
    print("\nEnjoy your coffee! ☕")

# Run the program
if __name__ == "__main__":
    coffee_customizer()