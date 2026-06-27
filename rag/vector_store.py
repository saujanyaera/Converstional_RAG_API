from typing import TypedDict

import numpy as np

from rag.embedding_service import create_embedding


class VectorRecord(TypedDict):
    text: str
    embedding: list[float]


vector_store: list[VectorRecord] = []


def add_chunks_to_vector_store(chunks: list[str]) -> list[VectorRecord]:
    global vector_store

    for chunk in chunks:
        embedding = create_embedding(chunk)
        vector_store.append({"text": chunk, "embedding": embedding})

    return vector_store


def cosine_similarity(vec1: list[float], vec2: list[float]) -> float:
    array_a = np.array(vec1)
    array_b = np.array(vec2)
    denominator = np.linalg.norm(array_a) * np.linalg.norm(array_b)
    if denominator == 0:
        return 0.0
    return float(np.dot(array_a, array_b) / denominator)


def retrieve(
    query_embedding: list[float],
    top_k: int = 3,
) -> list[tuple[float, str]]:
    similarities: list[tuple[float, str]] = []

    for item in vector_store:
        score = cosine_similarity(query_embedding, item["embedding"])
        similarities.append((score, item["text"]))

    similarities.sort(reverse=True, key=lambda item: item[0])
    return similarities[:top_k]


def chunk_count() -> int:
    return len(vector_store)
