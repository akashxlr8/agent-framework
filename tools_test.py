"""
Add Tools — Give your agent a function tool

This sample shows how to define a function tool with the @tool decorator
and wire it into an agent so the model can call it.

Environment variables:
  AZURE_AI_PROJECT_ENDPOINT        — Your Azure AI Foundry project endpoint
  AZURE_OPENAI_RESPONSES_DEPLOYMENT_NAME — Model deployment name (e.g. gpt-4o)
"""

import asyncio

from agent_framework import tool
from agent_framework.openai import OpenAIResponsesClient
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

@tool(approval_mode="always_require")
def get_weather(location:str):
    """Get the current weather for a location."""
    # In a real implementation, you'd call a weather API here.
    return f"The current weather in {location} is sunny and 75°F."

async def main() -> None:
    client = OpenAIResponsesClient(
        model_id="gpt-4.1-mini"
    )

    

    # <create_agent_with_tool>
    agent = client.as_agent(
        name="WeatherAgent",
        instructions="You can call the 'weather' tool to get the current weather for a location.",
        tools=get_weather,
    )
    # </create_agent_with_tool>

    # <run_agent>
    result = await agent.run("What's the weather like in Seattle?")
    print(f"Agent: {result}")
    # </run_agent>


if __name__ == "__main__":
    asyncio.run(main())