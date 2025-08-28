import requests

class WeatherContext:
    def __init__(self):
        self.api_key = "YOUR_API_KEY"

def get_weather_from_api(city: str, context: WeatherContext) -> str:
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={context.api_key}&units=metric"
    response = requests.get(url).json()
    temp = response["main"]["temp"]
    desc = response["weather"][0]["description"]
    return f"The weather in {city} is {desc} with a temperature of {temp}°C."

weather_agent_api = Agent(
    model='gemini-2.0-pro',
    name='weather_api_agent',
    description='Get live weather via OpenWeatherMap API.',
    instruction='Ask for weather and I’ll call the API.',
    tools=[get_weather_from_api],
    context_class=WeatherContext
)
