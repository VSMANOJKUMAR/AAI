!pip install -q fastapi uvicorn langchain-groq langchain-core langserve


import os
import uvicorn

from fastapi import FastAPI
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langserve import add_routes

# API Key
os.environ["GROQ_API_KEY"] = "YOUR_API_KEY"

# FastAPI
app = FastAPI(title="LangServe Demo")

# LLM
llm = ChatGroq(model="llama-3.1-8b-instant")

# Prompt
prompt = ChatPromptTemplate.from_template(
    "Explain this to a student: {question}"
)

# Chain
chain = prompt | llm | StrOutputParser()

# LangServe route
add_routes(app, chain, path="/chat")

# Run server
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)




import os
import asyncio
import nest_asyncio
import uvicorn
from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langserve import add_routes

os.environ["GROQ_API_KEY"] = "GROQ-API"

app = FastAPI(title="LangServe Demo")

llm = ChatGroq(model="openai/gpt-oss-20b")

prompt = ChatPromptTemplate.from_template(
    "You are an expert teacher. Explain clearly for students: {question}"
)

chain = prompt | llm | StrOutputParser()

add_routes(app, chain, path="/chat")

nest_asyncio.apply()

config = uvicorn.Config(app, host="127.0.0.1", port=8000)
server = uvicorn.Server(config)

await server.serve()