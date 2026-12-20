import chromadb

# Create a persistent ChromaDB client
client = chromadb.PersistentClient(path="./chroma_db")

# Create or retrieve a collection
collection = client.get_or_create_collection(
    name="knowledgeflow"
)

def store_chunks(chunks, embeddings):

    ids = [f"chunk_{i}" for i in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist()
    )

    return ids
def get_all_chunks():
    return collection.get(
        include=["documents", "embeddings"]
    )

from knowledgeflow.embeddings import generate_embeddings

def search_chunks(query, top_k=3):

    # Convert user question into an embedding
    query_embedding = generate_embeddings([query])

    # Search for the most similar stored vectors
    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=top_k
    )

    return results
