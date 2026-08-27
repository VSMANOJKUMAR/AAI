!pip install -q crewai yfinance

import os
import yfinance as yf
from crewai import Agent, Task, Crew, LLM

# Groq API Key
os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY"

# Groq LLM
llm = LLM(
    model="groq/openai/gpt-oss-20b",
    api_key=os.environ["GROQ_API_KEY"]
)

# Get stock data
stock = yf.Ticker("AAPL").info

data = f"""
Company: {stock.get('longName')}
Price: {stock.get('currentPrice')}
Market Cap: {stock.get('marketCap')}
P/E: {stock.get('trailingPE')}
52 Week High: {stock.get('fiftyTwoWeekHigh')}
52 Week Low: {stock.get('fiftyTwoWeekLow')}
"""

# Agents
analyst = Agent(
    role="Stock Analyst",
    goal="Analyze the stock simply",
    backstory="You are a financial analyst.",
    llm=llm
)

writer = Agent(
    role="Report Writer",
    goal="Write a short stock report",
    backstory="You write simple financial reports.",
    llm=llm
)

# Tasks
task1 = Task(
    description=f"Analyze this stock data:\n{data}",
    expected_output="Give strengths and risks.",
    agent=analyst
)

task2 = Task(
    description="Write a short report using the analyst's work.",
    expected_output="Overview, analysis, risks and conclusion.",
    agent=writer
)

# Run Crew
crew = Crew(
    agents=[analyst, writer],
    tasks=[task1, task2]
)

result = crew.kickoff()

print(result)