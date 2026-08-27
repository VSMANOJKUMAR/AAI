from groq import Groq

client = Groq(
    api_key="YOUR_GROQ_API_KEY"
)

# ---------------------------------------
# 1. RESEARCH AGENT
# ---------------------------------------

researcher = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": "Research Agent: Explain Agentic AI."
        }
    ]
)

research = researcher.choices[0].message.content

# ---------------------------------------
# 2. WRITER AGENT
# ---------------------------------------

writer = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": f"""
Writer Agent:

Create a clear report using the following research:

{research}
"""
        }
    ]
)

report = writer.choices[0].message.content

# ---------------------------------------
# 3. REVIEWER AGENT
# ---------------------------------------

reviewer = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": f"""
Reviewer Agent:

Review and improve this report:

{report}
"""
        }
    ]
)

final_report = reviewer.choices[0].message.content

# ---------------------------------------
# FINAL OUTPUT
# ---------------------------------------

print("Final Report:")
print(final_report)