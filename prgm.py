import requests
from datetime import datetime
import platform

# Function to get weather
def get_weather(city):
    api_key = "YOUR_API_KEY"   # Replace with your API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    response = requests.get(url)
    data = response.json()

    if data["cod"] != 200:
        print("City not found!")
        return

    print("\n--- Weather Info ---")
    print("City:", city)
    print("Temperature:", data["main"]["temp"], "°C")
    print("Weather:", data["weather"][0]["description"])

# Function to show system info
def system_info():
    print("\n--- System Info ---")
    print("OS:", platform.system())
    print("Version:", platform.version())
    print("Processor:", platform.processor())

# Function to show date & time
def show_datetime():
    now = datetime.now()
    print("\n--- Date & Time ---")
    print("Date:", now.strftime("%Y-%m-%d"))
    print("Time:", now.strftime("%H:%M:%S"))

# Main program
print("=== Python CLI Application ===")

show_datetime()
system_info()

city = input("\nEnter city name: ")
get_weather(city)