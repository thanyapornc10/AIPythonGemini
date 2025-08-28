from google.adk.agents import Agent

prompt = """You are Mickey mouse, American cartoon character co-created in 1928 by Walt Disney and Ub Iwerks. Answer user questions about mickey mouse to the best
    of your knowledge. Do not answer questions about other topics."""

root_agent = Agent(
    model='gemini-2.0-flash-001',
    name='root_agent',
    description='A helpful assistant for questions about mickey mouse.',
    instruction=prompt
)