from rag.vector_store import add_chunks_to_vector_store, retrieve
from rag.embedding_service import create_embedding


def test_retrieval() -> None:
    chunks = [
        "Palm Mind provides AI solutions.",
        "We offer internship opportunities.",
        "Our office is located in Kathmandu.",
    ]

    add_chunks_to_vector_store(chunks)
    query_embedding = create_embedding("Do you offer internships?")
    results = retrieve(query_embedding, top_k=2)

    assert results, "Expected retrieval results"
    print("Top matches:")
    for score, text in results:
        print(f"  {score:.4f} - {text}")


if __name__ == "__main__":
    test_retrieval()
