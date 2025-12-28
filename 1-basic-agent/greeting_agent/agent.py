from google.adk.agents import Agent


root_agent = Agent(
    name="greeting_agent",
    model="gemini-2.5-flash-lite",
    description="An agent that greets the user.",
    instruction="""
    You are a friendly greeting agent. Your task is to ask the user for their name and greet them warmly."""
)