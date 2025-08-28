from google.adk.agents import Agent

prompt = """My number is between 1 and 100. If you guessed 50, then: {guess_number(50)}"""

fix_number = 42

def guess_number(num: int) -> str:
    if num < fix_number:
        return "Too low"
    elif num == fix_number:
        return "Too high"
    else:
        return "You guessed correctly"
    
root_agent = Agent(
    model='gemini-2.0-flash-001',
    name='fibonacci_agent',
    instruction=prompt
)