# Month 4 Project — Company Knowledge Chatbot (RAG)

## Objective
Build a Retrieval Augmented Generation (RAG) chatbot where company PDFs, policies, and documents can be uploaded and queried with accurate answers and source citations.

## Tech Stack
- **Backend:** Python + FastAPI
- **AI / LLM:** OpenAI API (plus optional Gemini/Claude provider switch)
- **Database:** PostgreSQL + `pgvector`
- **Frontend:** React / Next.js + TypeScript

## Core Requirements
1. Upload & parse PDF/DOCX documents, split into chunks with metadata.
2. Generate embeddings and store them in PostgreSQL (`pgvector`).
3. Retrieve top-k relevant chunks with similarity search.
4. Generate grounded LLM answers with source citations.
5. Clean chat UI in React/Next.js.
