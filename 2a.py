from groq import Groq

# Groq API Key
client = Groq(
    api_key="YOUR_GROQ_API_KEY"
)

question = "Explain Agentic AI in one sentence."

# FIRST ANSWER
answer = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": question
        }
    ]
)

first_response = answer.choices[0].message.content

print("Initial Answer:")
print(first_response)

# REFLECTION
reflection = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": f"""
Review and improve this answer:

{first_response}

Make it clearer for beginners.
"""
        }
    ]
)

improved_response = reflection.choices[0].message.content

print("\nImproved Answer:")
print(improved_response)