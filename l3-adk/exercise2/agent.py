from google.adk.agents import Agent
from google.genai import types
from google.adk.code_executors import BuiltInCodeExecutor

prompt = """The 77th number in the Fibonacci sequence is {fibonacci(77)}"""

fibonacci_agent = Agent(
    model='gemini-2.0-flash-001',
    name='fibonacci_agent',
    description='Answer Fibonacci sequence questions using code execution.',
    tools=[BuiltInCodeExecutor()],
    instruction=prompt,
    generate_content_config=types.GenerateContentConfig(
        temperature=0.2
    )
)