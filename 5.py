!pip install -q langgraph langchain-groq

import os
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq

os.environ["GROQ_API_KEY"] = "YOUR_API_KEY"

llm = ChatGroq(model="openai/gpt-oss-20b")

# State
class State(TypedDict):
    question: str
    stock: str
    price: float
    answer: str

# Nodes
def extract(s):
    q = s["question"].upper()
    stock = "MSFT" if "MICROSOFT" in q else "AAPL" if "APPLE" in q else "TSLA"
    return {"stock": stock}

def get_price(s):
    prices = {"MSFT": 420.10, "AAPL": 195.50, "TSLA": 180.25}
    return {"price": prices.get(s["stock"], 0)}

def answer(s):
    r = llm.invoke(
        f"Answer simply: {s['question']} "
        f"Stock: {s['stock']}, Price: ${s['price']}"
    )
    return {"answer": r.content}

# Graph
g = StateGraph(State)
g.add_node("extract", extract)
g.add_node("price", get_price)
g.add_node("answer", answer)

g.add_edge(START, "extract")
g.add_edge("extract", "price")
g.add_edge("price", "answer")
g.add_edge("answer", END)

bot = g.compile()

# Run
result = bot.invoke({
    "question": "What is the price of Microsoft stock?"
})

print(result["answer"])