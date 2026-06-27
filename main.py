#!/usr/bin/env python3
"""CLI entry point for the custom RAG assistant with Redis memory and booking."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from core.config import get_settings
from core.redis_client import get_redis_client
from rag.vector_store import chunk_count
from services.ingest_service import ingest_document
from services.models import app_flask, init_db
from services.pipeline import process_message


def _check_redis() -> None:
    client = get_redis_client()
    if not client.ping():
        raise RuntimeError("Could not connect to Redis. Start Redis and check REDIS_URL.")


def _run_chat(user_id: str) -> None:
    print("Custom RAG assistant")
    print("Commands: 'exit' to quit, 'ingest <pdf_path>' to load a document")
    print(f"User ID: {user_id}")
    print(f"Loaded chunks: {chunk_count()}")
    print("-" * 40)

    with app_flask.app_context():
        while True:
            try:
                message = input("You: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nGoodbye.")
                break

            if not message:
                continue

            if message.lower() in {"exit", "quit"}:
                print("Goodbye.")
                break

            if message.lower().startswith("ingest "):
                pdf_path = message[7:].strip()
                if not Path(pdf_path).exists():
                    print(f"Bot: File not found: {pdf_path}")
                    continue
                chunk_total = ingest_document(pdf_path)
                print(f"Bot: Ingested {chunk_total} chunks from {pdf_path}")
                continue

            result = process_message(user_id=user_id, message=message)
            print(f"Bot: {result['response']}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Custom RAG assistant CLI")
    parser.add_argument(
        "--user-id",
        default="default-user",
        help="Session user id for Redis chat memory and booking state",
    )
    parser.add_argument(
        "--ingest",
        metavar="PDF_PATH",
        help="Ingest a PDF before starting the chat",
    )
    args = parser.parse_args()

    get_settings()
    init_db()
    _check_redis()

    if args.ingest:
        pdf_path = Path(args.ingest)
        if not pdf_path.exists():
            print(f"Error: PDF not found: {pdf_path}", file=sys.stderr)
            return 1
        chunk_total = ingest_document(str(pdf_path))
        print(f"Ingested {chunk_total} chunks from {pdf_path}")

    _run_chat(args.user_id)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())