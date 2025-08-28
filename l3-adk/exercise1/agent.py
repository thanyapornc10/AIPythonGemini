from google.adk.agents import Agent

prompt = """What is the 77th number in the Fibonacci sequence, assuming the sequence starts with F(0)=0 and F(1)=1?"""

def fibonacci(n:int) -> int:
    """Calculates the nth number in the Fibonacci sequence"""
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")
    elif n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
    
root_agent = Agent(
    model='gemini-2.0-flash-001',
    name='fibonacci_agent',
    description='Answer Fibonacci sequence questions using function calling.',
    instruction=prompt
)