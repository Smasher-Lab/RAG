from knowledgeflow.vector_store import search_chunks
from knowledgeflow.llm  import generate_answer
from knowledgeflow.pdf_extractor import extract_text

def ask_question(query):

    # Retrieve relevant chunks
    results = search_chunks(query, top_k=3)

    # Extract retrieved text
    chunks = results["documents"][0]
    print(chunks)

    # Combine chunks into context
    context = "\n\n".join(chunks)

    # Generate answer using Ollama
    answer = generate_answer(query, context)

    return answer


if __name__ == "__main__":

    question = input("Ask KnowledgeFlow: ")

    answer = ask_question(question)

    print("\nAnswer:")
    print(answer)
