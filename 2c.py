from groq import Groq

client = Groq(
    api_key="YOUR_GROQ_API_KEY"
)

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": """
Question:

What is 25 × 18?

Show:

Thought
Action
Observation
Final Answer

Keep the explanation short.
"""
        }
    ]
)

print(response.choices[0].message.content)