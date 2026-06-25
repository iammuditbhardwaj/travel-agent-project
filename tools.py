from langchain.tools import tool
import requests
import os

API_KEY = os.getenv("OPENWEATHER_API_KEY")


@tool
def search_flights(route: str) -> str:
    """
    Search flights between cities.
    Example: Delhi to Mumbai
    """

    return f"""
Flights found for {route}

✈ Indigo - ₹4500
✈ Air India - ₹5300
✈ Vistara - ₹4900

Estimated Duration: 2h 10m
"""


@tool
def check_weather(city: str) -> str:
    """
    Check current weather of a city.
    """

    if not API_KEY:
        return "Weather API key not configured."

    try:
        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={API_KEY}&units=metric"
        )

        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return f"Could not find weather for {city}"

        data = response.json()

        temp = data["main"]["temp"]
        weather = data["weather"][0]["description"]

        return (
            f"Weather in {city}\n"
            f"Temperature: {temp}°C\n"
            f"Condition: {weather}"
        )

    except Exception as e:
        return f"Weather API Error: {str(e)}"


@tool
def search_hotels(city: str) -> str:
    """
    Search hotels in a city.
    """

    return f"""
Hotels available in {city}

🏨 Taj Hotel
🏨 Radisson
🏨 Holiday Inn
🏨 Marriott
"""


@tool
def budget_calculator(destination: str) -> str:
    """
    Calculate estimated travel budget.
    """

    return f"""
Estimated Budget for {destination}

Flights          : ₹5000
Hotel            : ₹4000
Food             : ₹2000
Local Transport  : ₹1000

Total Estimated Cost : ₹12000
"""