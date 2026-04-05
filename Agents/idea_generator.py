from tavily import TavilyClient
from research_agent import agentrun
from dotenv import load_dotenv
import os
from pydantic import BaseModel, Field
load_dotenv("../.env")

tavily_api = os.getenv("tavily_api")
client = TavilyClient(api_key=tavily_api)

class IdeaContent(BaseModel):
    idea:str = Field(description="This is the idea for startup")

class Ideas(BaseModel):
    idea1: IdeaContent
    idea2: IdeaContent
    idea3: IdeaContent

model = ChatGoogleGenerativeAI(model="gemini-3-flash-preview", temperature=0.6)
structured_model = model.with_structured_output(Ideas, method="json_mode")

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.tools import tool

@tool(parse_docstring=True)
def research_agent(research_result = agentrun):
    """
    This tool will analyze a deep-agent research text and identifies pain point from text.

    Args:
    research_result : deep-agent research text

    Returns:
    a string containing pain point from the researched text.
    """
    title_result = model.invoke(research_result)
    return "".join(ch['text'] for ch in title_result.content)

def ideasgenerator(idea: Ideas):
    result = structured_model.invoke()
