from datetime import date
today = date.today()
day_name = today.strftime("%A")
Customer_name = input("Enter your name: ")
Customer_age = int(input("Enter your age: "))
# Determine category based on your age brackets (adjusted here for pricing)
if Customer_age >= 18:
    Customer_category = "adult"
    base_price = 12
elif 0 < Customer_age < 18:
    Customer_category = "child"
    base_price = 8
else:
    Customer_category = "unrealistic"
    base_price = 0  # no valid ticket price
# Apply $2 discount if it's Wednesday
if day_name == "Wednesday" and base_price > 0:
    ticket_price = base_price - 2
else:
    ticket_price = base_price
print(f"Hello {Customer_name}!")
print(f"Today is {day_name}.")
if Customer_category == "unrealistic":
    print("Invalid age entered. Cannot issue a ticket.")
else:
    print(f"Your category is: {Customer_category.capitalize()}")
    print(f"Your ticket price is: ${ticket_price}")