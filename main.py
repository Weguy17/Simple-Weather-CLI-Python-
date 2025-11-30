
from weather import get_weather

def main():
    print("=== Weather CLI ===")
    city = input("Enter city name: ")
    data = get_weather(city)

    if data:
        print(f"\nWeather in {data['city']}:")
        print(f"Temperature: {data['temp']}°C")
        print(f"Condition : {data['condition']}")
    else:
        print("\nCity not found or API error.")

if __name__ == "__main__":
    main()
