
from knowledgeflow.embeddings import generate_embeddings
from knowledgeflow.vector_store import store_chunks

chunks = [
    "Machine learning enables computers to learn from data.",
    "Deep learning uses neural networks.",
    "The weather is sunny today."
]

embeddings = generate_embeddings(chunks)

ids = store_chunks(chunks, embeddings)

print("Stored IDs:", ids)
from knowledgeflow.vector_store import get_all_chunks

result = get_all_chunks()

print(result["documents"])