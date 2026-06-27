# Custom RAG Assistant

Custom retrieval-augmented generation (RAG) assistant with **Redis-backed chat memory**, **multi-turn conversations**, and **LLM-driven interview booking** stored in MySQL.

Built without LangChain `RetrievalQAChain`, FAISS, Chroma, or a web UI.

## Features

Custom RAG pipeline**: PDF ingestion, chunking, OpenAI embeddings, in-memory cosine similarity retrieval, and direct OpenAI chat completion
Redis chat memory**: conversation history per user for contextual multi-turn Q&A
Interview booking flow**: LLM extracts name, email, date, and time across multiple turns; state persisted in Redis; bookings saved to MySQL
Intent routing**: LLM classifies booking vs. informational queries; active booking sessions stay in the booking flow

## Project structure

```
.
├── app/                  # FastAPI application (routers, schemas)
├── core/                 # Config, Redis client, shared types
├── rag/                  # Document loading, embeddings, vector store, RAG service
├── services/             # Pipeline, booking, memory, database models
├── main.py               # CLI entry point
├── requirements.txt
└── .env.example
```

## Prerequisites

Python 3.11+
[Redis](https://redis.io/) running locally or remotely
MySQL database
OpenAI API key

## Setup

1. **Clone the repository**

   ```bash
   git clone <your-repo-url>
   cd Assignment-2
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**

   Copy `.env.example` to `.env` and fill in your values:

   ```bash
   cp .env.example .env
   ```

5. **Start Redis**

   ```bash
   redis-server
   ```

6. **Create the MySQL database**

   ```sql
   CREATE DATABASE interview_booking;
   ```

   Tables are created automatically on first run.

## API (FastAPI)

Start the server:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Interactive docs: [http://localhost:8000/docs](http://localhost:8000/docs)

### Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/health` | Redis, database, and vector store status |
| `POST` | `/chat` | Send a message (`user_id`, `message`) |
| `GET` | `/chat/history/{user_id}` | Get Redis chat history |
| `DELETE` | `/chat/history/{user_id}` | Clear chat history and booking state |
| `POST` | `/ingest` | Upload a PDF for RAG indexing |
| `GET` | `/bookings` | List stored interview bookings |
| `GET` | `/bookings/state/{user_id}` | Current in-progress booking state |


## Architecture

```mermaid
flowchart TD
    API[FastAPI app] --> Pipeline[services/pipeline.py]
    CLI[main.py CLI] --> Pipeline
    Pipeline --> Intent[intent_service]
    Pipeline --> Booking[booking_flow]
    Pipeline --> RAG[rag/rag_service]
    Pipeline --> Memory[memory_service / Redis]
    Booking --> LLM[llm_service]
    Booking --> State[state_manager / Redis]
    Booking --> DB[(MySQL bookings)]
    RAG --> VectorStore[vector_store]
    RAG --> Memory
```

## Design notes

- **No RetrievalQAChain**: retrieval and generation are implemented manually in `rag/rag_service.py`
- **No FAISS/Chroma**: embeddings are stored in an in-memory list with NumPy cosine similarity
- **Typing**: shared TypedDicts in `core/types.py`; settings via Pydantic in `core/config.py`
- **Modularity**: Redis, RAG, booking, and orchestration are separated into focused modules

## Environment variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key | required |
| `REDIS_URL` | Redis connection URL | `redis://localhost:6379/0` |
| `DB_USER` | MySQL user | `root` |
| `DB_PASSWORD` | MySQL password | required |
| `DB_HOST` | MySQL host | `localhost` |
| `DB_NAME` | MySQL database | `interview_booking` |
| `CHAT_HISTORY_LIMIT` | Max prior messages for RAG | `10` |
| `RAG_TOP_K` | Retrieved chunks per query | `3` |

## License

MIT
