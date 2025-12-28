from google.adk.agents import Agent
from google.adk.tools import google_search
from datetime import datetime

def get_current_time() -> dict:
    """
    Get the current time in the ISO format.
    """
    return {
        "current_time": datetime.now().isoformat()
    }
    
root_agent = Agent(
    name="tool_agent",
    model="gemini-2.5-flash-lite",
    description="An agent that uses tools to assist the user.",
    instruction="""
    You are a helpful tool agent that can use the following tools:
    - get_current_time
    """,
    # tools=[google_search],
    tools=[get_current_time]
)