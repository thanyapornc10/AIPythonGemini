from google.adk.agents import Agent
from google.adk.tools import GoogleSearch

def extract_weather_from_search(query: str) -> str:
    result = GoogleSearch.run(query)
    return f"According to Google, the weather is: {result}"

weather_agent_google = Agent(
    model='gemini-2.0-flash-001',
    name='weather_google_agent',
    description='Answers weather questions using Google Search.',
    instruction='Use Google Search to answer weather questions.',
    tools=[extract_weather_from_search]
)
