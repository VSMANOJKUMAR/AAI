pip install -U phidata groq pandas


import os
import pandas as pd
from phi.agent import Agent
from phi.model.groq import Groq

# Groq API Key
os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY"

# Sales data
df = pd.DataFrame({
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile"],
    "Revenue": [50000, 40000, 25000, 60000, 55000]
})

print(df)

# Create Agent
agent = Agent(
    model=Groq(id="openai/gpt-oss-20b"),
    instructions=[
        "Analyze the sales data.",
        "Show the calculation.",
        "Give a short answer."
    ],
    markdown=True
)

# Ask question
response = agent.run(
    f"""
Sales Data:
{df.to_string(index=False)}

Question:
Which product has the highest total revenue?
Show the calculation.
"""
)

print("\nAnswer:")
print(response.content)