# ==========================================================
# REWOO PATTERN USING GROQ
# Reasoning Without Observation
# ==========================================================

from groq import Groq

client = Groq(
    api_key="YOUR_GROQ_API_KEY"
)

user_query = """
Create a report about Artificial Intelligence.
"""

# --------------------------------------------------
# STEP 1: PLAN
# --------------------------------------------------

planner = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": f"""
You are a Planner Agent.

Task:
{user_query}

Create a simple step-by-step plan.

Do NOT execute the plan.
Only generate the plan.
"""
        }
    ]
)

plan = planner.choices[0].message.content

print("\n========== GENERATED PLAN ==========\n")
print(plan)

# --------------------------------------------------
# STEP 2: EXECUTE
# --------------------------------------------------

executor = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "user",
            "content": f"""
Execute the following plan:

{plan}

Generate the final report.
"""
        }
    ]
)

result = executor.choices[0].message.content

print("\n========== FINAL OUTPUT ==========\n")
print(result)