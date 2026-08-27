!pip install -q -U langchain-groq

import os
from langchain_groq import ChatGroq

# API Keys
os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY"
os.environ["LANGSMITH_API_KEY"] = "YOUR_LANGSMITH_API_KEY"

# LangSmith tracing
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_PROJECT"] = "AI-Observability-Demo"

# Create LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b"
)

# Ask question
response = llm.invoke(
    "Explain Artificial Intelligence in two sentences."
)

print(response.content)