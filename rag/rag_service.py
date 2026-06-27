from openai import OpenAI

from core.config import get_settings
from services.memory_service import get_history
from rag.embedding_service import create_embedding
from rag.vector_store import retrieve
from dotenv import load_dotenv
load_dotenv()
_client: OpenAI | None = None


def _get_client() -> OpenAI:
    global _client
    if _client is None:
        _client = OpenAI()
    return _client


def _build_retrieval_query(user_id: str, question: str) -> str:
    history = get_history(user_id)
    if not history:
        return question

    recent_turns = history[-4:]
    conversation = "\n".join(
        f"{message['role']}: {message['content']}" for message in recent_turns
    )
    return f"Conversation context:\n{conversation}\n\nCurrent question: {question}"


def answer_question(user_id: str, question: str) -> str:
    settings = get_settings()
    retrieval_query = _build_retrieval_query(user_id, question)
    query_embedding = create_embedding(retrieval_query)
    retrieved_chunks = retrieve(query_embedding=query_embedding, top_k=settings.rag_top_k)

    context = "\n\n".join(chunk_text for _, chunk_text in retrieved_chunks)
    history = get_history(user_id)

    messages: list[dict[str, str]] = [
        {
            "role": "system",
            "content": f"""
Answer the question using the context below and the ongoing conversation when helpful.

Context:
{context}

If the answer is not found in the context, say:
'I could not find that information in the documents.'
""",
        }
    ]
    messages.extend(history)
    messages.append({"role": "user", "content": question})

    response = _get_client().chat.completions.create(
        model=settings.openai_chat_model,
        messages=messages,
    )

    return response.choices[0].message.content or ""
