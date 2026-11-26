# EdgeMind Project

Description:
EdgeMind is a standalone AI assistant backend built with FastAPI and Hugging Face. It runs locally or as a container on Railway, Hugging Face Spaces, or AWS ECS, and can use cloud or local inference.

Features:
- Cloud inference through Hugging Face Inference Providers (default)
- Local inference through Transformers when a GPU is available
- Streaming responses as Server-Sent Events (SSE)
- Model providers selected with LLM_PROVIDER (hf_api, local, or mock)
- Stateless chat by default; optional per-session SQLite history (aiosqlite)
- RAG with FAISS and Sentence Transformers (all-MiniLM-L6-v2)
- MMR diversification, source attribution, and configurable retrieval limits
- Request validation, rate limiting, and concurrency limits

Architecture:
- FastAPI backend served by Uvicorn
- LLM provider abstraction (HuggingFaceInferenceAPIProvider, HuggingFaceLLMProvider, MockLLMProvider)
- ChatService orchestrates context building, RAG, web search, and LLM calls
- ContextManager trims older turns to stay within the prompt budget
- RagService uses FAISS IndexFlatIP with normalized embeddings for cosine similarity
- Conversation history is disabled unless MEMORY_BACKEND=sqlite is configured

Default model: Qwen/Qwen3-8B (used by both hf_api and local providers)
Default provider: hf_api

Deployment:
- Docker image based on python:3.14-slim with a dynamic PORT
- The embedding model is downloaded during the image build
- Deploy targets: Railway, Hugging Face Spaces, Amazon ECR/ECS

Current State:
- Milestone 1: Base LLM integration ✔
- Milestone 2: Streaming implemented ✔
- Milestone 3: RAG implemented ✔
- Milestone 4: Fine-tuning (on hold)
