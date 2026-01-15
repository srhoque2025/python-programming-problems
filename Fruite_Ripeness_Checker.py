def check_ripeness(fruit, color, softness, days_since_harvest):
    fruit = fruit.lower()
    color = color.lower()
    softness = softness.lower()

    ripe = False

    if fruit == "banana":
        if color in ["yellow", "light brown"] and softness == "soft" and days_since_harvest >= 4:
            ripe = True

    elif fruit == "mango":
        if color in ["yellow", "orange"] and softness == "soft" and days_since_harvest >= 5:
            ripe = True

    elif fruit == "apple":
        if color in ["red", "green"] and softness == "firm" and days_since_harvest >= 3:
            ripe = True

    elif fruit == "avocado":
        if color in ["dark green", "purple"] and softness == "soft" and days_since_harvest >= 6:
            ripe = True

    else:
        print("Fruit not recognized in this checker.")
        return

    print("\n--- Ripeness Result ---")
    if ripe:
        print(f"The {fruit} is ripe and ready to eat! ✅")
    else:
        print(f"The {fruit} is not ripe yet. ❌")

# Main program
def main():
    print("=== Fruit Ripeness Checker ===")
    fruit = input("Enter fruit name (banana/mango/apple/avocado): ")
    color = input("Enter fruit color: ")
    softness = input("Is the fruit 'soft' or 'firm'?: ")
    days = int(input("Enter number of days since harvest: "))

    check_ripeness(fruit, color, softness, days)

if __name__ == "__main__":
    main()