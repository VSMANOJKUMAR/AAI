!pip install -U agno groq yfinance

import os

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools

# Groq API Key
os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY"

# Create AI Agent
agent = Agent(
    model=Groq(
        id="openai/gpt-oss-120b"
    ),

    tools=[
        YFinanceTools(
            enable_stock_price=True,
            enable_company_info=True,
            enable_analyst_recommendations=True,
            enable_company_news=True
        )
    ],

    instructions=[
        "Give a simple financial report.",
        "Include stock price.",
        "Include company information.",
        "Include analyst recommendations.",
        "Include only 2 recent news items.",
        "Use tables when useful.",
        "Keep the answer concise."
    ],

    markdown=True
)

# Ask the Agent
agent.print_response(
    "Give me a financial report on NVIDIA (NVDA)",
    stream=True
)