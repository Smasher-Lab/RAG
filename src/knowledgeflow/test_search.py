
from knowledgeflow.vector_store import search_chunks

query = "What allows computers to learn from experience?"

results = search_chunks(query, top_k=2)

print("Retrieved chunks:")

for chunk in results["documents"][0]:
    print(chunk)
