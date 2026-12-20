import pymupdf
from pathlib import Path

def extract_text(pdf_path):
    extracted_text = []

    with pymupdf.open(pdf_path) as doc:
        for page in doc:
            extracted_text.append(page.get_text())

    return "\n".join(extracted_text)


pdf_path = Path(__file__).parent / "CSML_Project_review_2.pdf"

def chunk_text(text, chunk_size=100, overlap=20):

    words = text.split()
    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks
from knowledgeflow.embeddings import generate_embeddings
from knowledgeflow.vector_store import store_chunks

chunks = chunk_text(extract_text(pdf_path))
embeddings = generate_embeddings(chunks)

ids = store_chunks(chunks, embeddings)

print("Stored IDs:", ids)
from knowledgeflow.vector_store import get_all_chunks

result = get_all_chunks()

print(result["documents"])