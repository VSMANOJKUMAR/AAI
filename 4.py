!pip install -q langchain-groq

import os
import subprocess
from langchain_groq import ChatGroq

os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY"

llm = ChatGroq(model="openai/gpt-oss-20b")

def ask(prompt):
    return llm.invoke(prompt).content.replace("```python", "").replace("```", "").strip()

task = "Write Python code to calculate factorial of 5"

code = ask(f"Write only Python code for: {task}")

for i in range(3):
    print("\nCode:\n", code)

    result = subprocess.run(
        ["python", "-c", code],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("\nOutput:", result.stdout)
        break

    print("\nError:", result.stderr)

    code = ask(f"""
Fix this code.

Task: {task}
Code: {code}
Error: {result.stderr}

Return only Python code.
""")