from rag.document_loader import load_pdf
from rag.chunking import chunk_text
from rag.vector_store import add_chunks_to_vector_store


def ingest_document(pdf_path: str) -> int:
    text = load_pdf(pdf_path)
    chunks = chunk_text(text)
    add_chunks_to_vector_store(chunks)
    return len(chunks)
