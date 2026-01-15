def suggest_transportation(distance, urgency, weather):
    weather = weather.lower()
    urgency = urgency.lower()

    if distance <= 1:
        if weather in ['clear', 'cloudy']:
            return "Walk 🚶‍♂️"
        else:
            return "Take a bicycle with rain gear or a short ride on local transport. 🚲🚌"
    
    elif distance <= 5:
        if weather in ['clear', 'cloudy']:
            return "Bicycle or Motorcycle 🛵"
        elif urgency == "high":
            return "Use a ride-sharing app or motorbike taxi. 🚗"
        else:
            return "Take a bus or auto-rickshaw. 🚌"

    elif distance <= 20:
        if urgency == "high":
            return "Use a taxi, Uber, or private car. 🚗"
        else:
            return "Take a local bus or train. 🚆"

    else:  # Long distance
        if urgency == "high":
            return "Flight or express train ✈️🚄"
        else:
            return "Bus, train, or carpooling for cost-effective travel. 🚌🚆"

# Main program
def main():
    print("=== Transportation Mode Selection ===")
    try:
        distance = float(input("Enter travel distance in kilometers: "))
        urgency = input("Enter urgency level (low/medium/high): ")
        weather = input("Enter weather condition (clear/cloudy/rainy/stormy): ")
    except ValueError:
        print("Invalid input. Please enter numeric value for distance.")
        return

    suggestion = suggest_transportation(distance, urgency, weather)
    print("\n--- Suggested Transportation Mode ---")
    print(suggestion)

if __name__ == "__main__":
    main()