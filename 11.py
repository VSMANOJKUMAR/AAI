!pip install -q -U autogen-agentchat "autogen-ext[openai]"

import os

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

# Groq API Key
os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY"

# Groq model
model = OpenAIChatCompletionClient(
    model="openai/gpt-oss-120b",
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1",
    model_info={
        "vision": False,
        "function_calling": True,
        "json_output": True,
        "family": "unknown",
        "structured_output": True
    }
)

# Create Agent
agent = AssistantAgent(
    name="Research_Agent",
    model_client=model,
    system_message="Write a short report with introduction, applications, benefits, challenges, future scope and conclusion."
)

# Run Agent
result = await agent.run(
    task="Research Applications of Generative AI in Healthcare."
)

print(result.messages[-1].content)