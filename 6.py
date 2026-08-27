import os
import pandas as pd

from llama_index.core import Document, VectorStoreIndex, Settings
from llama_index.core.embeddings import MockEmbedding
from llama_index.llms.openai_like import OpenAILike

# Groq API Key
os.environ["GROQ_API_KEY"] = "GROQ-API"

# Groq LLM
Settings.llm = OpenAILike(
    model="openai/gpt-oss-20b",
    api_base="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
    is_chat_model=True
)

# Embedding
Settings.embed_model = MockEmbedding(embed_dim=384)

# Sales data
df = pd.DataFrame({
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile"],
    "Revenue": [50000, 40000, 25000, 60000, 55000]
})

print(df)

# Convert data to document
doc = Document(text=df.to_string(index=False))

# Create index
index = VectorStoreIndex.from_documents([doc])

# Query
engine = index.as_query_engine()

response = engine.query(
    "Which product has the highest total revenue? Show calculation."
)

print(response)