from knowledgeflow.embeddings import generate_embeddings

chunks = [
    "Machine learning enables computers to learn from data.",
    "Deep learning uses neural networks.",
    "The weather is sunny today."
]

embeddings = generate_embeddings(chunks)

print(embeddings.shape)
print(embeddings[0])
