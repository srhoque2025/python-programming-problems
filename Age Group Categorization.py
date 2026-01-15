def categorize_age(age):
    if age < 0:
        return "Invalid age entered."
    elif age <= 2:
        return "Infant 👶"
    elif age <= 12:
        return "Child 🧒"
    elif age <= 17:
        return "Teenager 👦👧"
    elif age <= 30:
        return "Young Adult 🧑"
    elif age <= 59:
        return "Adult 👨‍🦰👩‍🦰"
    elif age <= 79:
        return "Senior Citizen 👴👵"
    else:
        return "Elderly 👵🏻🧓🏻"

# Main program
def main():
    print("=== Age Group Categorization ===")
    try:
        age = int(input("Enter your age: "))
        category = categorize_age(age)
        print(f"\n--- Category: {category}")
    except ValueError:
        print("Please enter a valid numeric age.")

if __name__ == "__main__":
    main()