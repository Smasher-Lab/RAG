# KNOWLEDGEFLOW — MASTER PROJECT CONTEXT

## 1. Project Overview

**Project:** KnowledgeFlow  
**Description:** AI Research & Knowledge Assistant  
**Goal:** Build an advanced, multi-user RAG application suitable for SDE and AI/ML placements.

KnowledgeFlow allows users to upload PDFs, ask questions about their documents, and receive context-grounded answers with source citations.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React + CSS |
| Backend | Python + FastAPI |
| LLM | Ollama (local model) |
| Embeddings | Sentence Transformers |
| Embedding model | all-MiniLM-L6-v2 |
| Vector database | ChromaDB |
| Relational database | PostgreSQL |
| Authentication | JWT |
| Testing | Pytest |
| Containerization | Docker |

Project priority: Zero-cost development, local LLM execution, and no dependency on paid API services.

## 3. Current Implementation Status

### Completed
- Python backend foundations.
- FastAPI fundamentals and API setup.
- PDF extraction using PyMuPDF.
- PDF upload endpoint.
- Text chunking with overlap.
- Embedding generation using Sentence Transformers.
- Persistent ChromaDB storage.
- Semantic retrieval using collection.query().
- Ollama integration using the OpenAI-compatible API.
- Basic end-to-end RAG pipeline.
- Basic answer generation from retrieved context.

### Current implementation
Working on page-level source citations.

Planned modifications:
1. Extract PDF pages individually.
2. Preserve page numbers during chunking.
3. Store page numbers and document IDs in ChromaDB metadata.
4. Retrieve metadata with matching chunks.
5. Generate answers with page citations.

Important: Existing ChromaDB records need re-ingestion because they do not contain page metadata.

## 4. Project Roadmap

### Phase 1 — RAG Quality and Reliability
- Page-level citations.
- PDF preprocessing.
- Improved chunking.
- Hybrid retrieval (BM25 + vector search).
- Reranking.
- Retrieval evaluation.
- Hallucination safeguards.
- Prompt-injection protection.

### Phase 2 — Backend Engineering
- Structured FastAPI architecture.
- Document management APIs.
- PostgreSQL integration.
- JWT authentication.
- User-specific document isolation.
- Background document processing.
- Error handling and validation.

### Phase 3 — Frontend Development
- React dashboard.
- Registration and login.
- PDF upload interface.
- Document library.
- Chat interface.
- Clickable citations.
- Conversation history.

### Phase 4 — Engineering Quality
- Unit and integration testing.
- API testing.
- Logging and observability.
- Docker.
- Deployment.
- README and architecture documentation.

### Phase 5 — Advanced Features
- Multiple PDF conversations.
- Document comparison.
- Conversation memory.
- Streaming responses.
- RAG performance benchmarking.

## 5. Learning and Development Rules

- Teach concepts when they become relevant.
- Prefer implementing from scratch before introducing frameworks.
- Avoid unnecessary repetition of understood topics.
- Review code for correctness and edge cases.
- Test every major implementation.
- Don't claim a feature is complete until it works.
- Keep explanations concise but technically accurate.
- Explain architectural decisions and trade-offs.
- Maintain continuity between conversations.

## 6. Current Project Position

The basic RAG pipeline works end-to-end.

The current task is Phase 1: page-level citations.

### Immediate next task
Implement and test `extract_pages()` in pdf_extractor.py, returning page-level text records with their original PDF page numbers.

Then update chunking, ChromaDB metadata, retrieval, and answer generation.

## 7. Instructions for the Next ChatGPT Conversation

You are continuing an existing project called KnowledgeFlow.

Read this entire master context before responding.

Do not restart the roadmap or repeat previously completed fundamentals.

Continue from the exact current implementation position: page-level citations.

Act as a technical mentor and project development partner. Help implement, debug, test, and improve the application until all five phases are completed.

Distinguish completed, in-progress, and planned features accurately.

When code changes are necessary, explain why and preserve the existing architecture unless a change is justified.

The objective is a genuinely functional, well-engineered portfolio project, not merely a tutorial demonstration.