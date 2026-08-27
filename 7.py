import os
import cohere
import numpy as np

# API
co = cohere.ClientV2(api_key="YOUR_COHERE_API_KEY")

# Documents
docs = [
    "EVs are growing in India due to incentives and lower costs.",
    "EV challenges include battery cost, charging infrastructure, and range anxiety.",
    "Indian EV companies include Tata Motors, Mahindra, Ola Electric and Ather."
]

# Create embeddings
emb = co.embed(
    model="embed-v4.0",
    texts=docs,
    input_type="search_document",
    embedding_types=["float"]
)

# Query
query = "What are the challenges of EVs in India?"
q = co.embed(
    model="embed-v4.0",
    texts=[query],
    input_type="search_query",
    embedding_types=["float"]
)

# Find best document
q = np.array(q.embeddings.float[0])
scores = [
    np.dot(q, np.array(e)) / (np.linalg.norm(q) * np.linalg.norm(e))
    for e in emb.embeddings.float
]

context = docs[np.argmax(scores)]

# Generate answer
answer = co.chat(
    model="command-a-03-2025",
    messages=[{
        "role": "user",
        "content": f"Answer using this information:\n{context}\nQuestion: {query}"
    }]
)

print(answer.message.content[0].text)


-----------------------------------------------------------------------------------------------------------------------------



import os
import numpy as np
from groq import Groq
from sentence_transformers import SentenceTransformer

# Groq
client = Groq(api_key="GROQ-API")

# Embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

docs = [
    "EVs are growing in India due to incentives and lower costs.",
    "EV challenges include battery cost, charging infrastructure, and range anxiety.",
    "Indian EV companies include Tata Motors, Mahindra, Ola Electric and Ather."
]

query = "What are the challenges of EVs in India?"

# Embeddings
D = model.encode(docs)
Q = model.encode(query)

# Find best document
scores = [
    np.dot(Q, d) / (np.linalg.norm(Q) * np.linalg.norm(d))
    for d in D
]

context = docs[np.argmax(scores)]

# Groq answer
answer = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "user",
         "content": f"Answer using this information:\n{context}\nQuestion: {query}"}
    ]
)

print(answer.choices[0].message.content)