!pip install -q langgraph langchain-groq

import os
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from IPython.display import Image, display

os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY"

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

# State
class State(TypedDict):
    query: str
    category: str
    response: str

# Router
def router(state):
    r = llm.invoke(
        f"Classify as faq, order, or complaint. Return one word:\n{state['query']}"
    )
    return {"category": r.content.strip().lower()}

# Agents
def faq(state):
    return {"response": llm.invoke(
        f"Answer this FAQ:\n{state['query']}"
    ).content}

def order(state):
    return {"response": llm.invoke(
        f"Help with this order query:\n{state['query']}"
    ).content}

def complaint(state):
    return {"response": llm.invoke(
        f"Apologize and suggest a solution:\n{state['query']}"
    ).content}

# Routing
def route(state):
    return state["category"]

# Graph
workflow = StateGraph(State)

workflow.add_node("Router", router)
workflow.add_node("FAQ", faq)
workflow.add_node("Order", order)
workflow.add_node("Complaint", complaint)

workflow.add_edge(START, "Router")

workflow.add_conditional_edges(
    "Router",
    route,
    {
        "faq": "FAQ",
        "order": "Order",
        "complaint": "Complaint"
    }
)

workflow.add_edge("FAQ", END)
workflow.add_edge("Order", END)
workflow.add_edge("Complaint", END)

app = workflow.compile()

# Show graph
display(Image(app.get_graph().draw_mermaid_png()))

# Run
query = "I received a damaged product"

result = app.invoke({
    "query": query,
    "category": "",
    "response": ""
})

print("Query:", query)
print("Category:", result["category"])
print("Response:", result["response"])