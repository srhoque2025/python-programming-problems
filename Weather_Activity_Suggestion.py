def suggest_activity(weather, temperature):
    weather = weather.lower()
    activity = "No suggestion available."

    if weather == "sunny":
        if temperature >= 25:
            activity = "Perfect day for swimming or a picnic! 🏖️"
        elif 15 <= temperature < 25:
            activity = "Go for a walk or bike ride. 🚴"
        else:
            activity = "Enjoy the sun with a book indoors by the window. 📖"

    elif weather == "rainy":
        if temperature >= 20:
            activity = "How about visiting a museum or watching a movie at home? 🎬"
        else:
            activity = "Stay indoors with a hot drink and read a book. ☕📚"

    elif weather == "snowy":
        if temperature <= 0:
            activity = "Time for skiing or building a snowman! ☃️"
        else:
            activity = "Enjoy watching snowfall from your cozy home. 🪟"

    elif weather == "cloudy":
        activity = "A good day to visit a café or do some indoor exercises. 🧘"

    elif weather == "windy":
        activity = "Fly a kite or go for a brisk walk. 🪁"

    else:
        activity = "Unknown weather condition. Try again."

    return activity

# Main program
def main():
    print("=== Weather Activity Suggestion ===")
    weather = input("Enter current weather (sunny/rainy/snowy/cloudy/windy): ")
    try:
        temperature = float(input("Enter current temperature in °C: "))
    except ValueError:
        print("Invalid temperature. Please enter a number.")
        return

    suggestion = suggest_activity(weather, temperature)
    print("\n--- Activity Suggestion ---")
    print(suggestion)

if __name__ == "__main__":
    main()