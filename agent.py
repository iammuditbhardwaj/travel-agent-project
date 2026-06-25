import os

from dotenv import load_dotenv

from langchain.agents import initialize_agent
from langchain.agents import AgentType

from langchain_groq import ChatGroq

from tools import (
    search_flights,
    check_weather,
    search_hotels,
    budget_calculator
)

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError(
        "GROQ_API_KEY not found in environment variables."
    )

llm = ChatGroq(
    api_key=groq_api_key,
    model="llama3-70b-8192",
    temperature=0
)

tools = [
    search_flights,
    check_weather,
    search_hotels,
    budget_calculator
]

agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)