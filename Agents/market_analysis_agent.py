from dotenv import load_dotenv
import os
import matplotlib
from urllib.parse import urlparse
from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import DateRange, Dimension, Metric, RunReportRequest, FilterExpression, Filter
from tavily import TavilyClient
from research_agent import agentrun
from pydantic import BaseModel, Field
load_dotenv()

tavily_api = os.getenv("tavily_api")
client = TavilyClient(api_key=tavily_api)


class StructuredTitle:
    title : str = Field(description="This is the title for search query")
    
from langchain_google_genai import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview", temperature=0.6)

