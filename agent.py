
import os
from pydantic_ai import Agent
from pydantic_ai.common_tools.tavily import tavily_search_tool
from dotenv import load_dotenv
load_dotenv()

tavaily_api_key = os.getenv("TAVILY_API_KEY")

agent = Agent(
    'groq:openai/gpt-oss-20b',
    tools=[tavily_search_tool(tavaily_api_key)],
    system_prompt="You are a helpful assistant that can answer questions about the Groq AI platform"
)

async def search_result(query):
    response = await agent.run(query)
    return response.output
