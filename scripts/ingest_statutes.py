"""
Ingest Indian legal statutes into ChromaDB.

Expected input directory example:

statutes/
  labor/
    industrial_disputes_act_1947.txt
    payment_of_wages_act_1936.txt
  criminal/
    bharatiya_nyaya_sanhita_2023.txt
  constitutional/
    constitution_of_india_part_iii.txt

Each file should contain plain UTF-8 text.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import os
from pathlib import Path
from typing import Iterator

import chromadb
import tiktoken
from openai import OpenAI
from dotenv import load_dotenv


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Ingest statute text files into ChromaDB")
    parser.add_argument("--input-dir", required=True, help="Path to directory containing .txt statutes")
    parser.add_argument("--collection", default="indian_statutes", help="Chroma collection name")
    parser.add_argument("--chunk-size", type=int, default=300, help="Chunk size in tokens")
    parser.add_argument("--overlap", type=int, default=50, help="Overlapping tokens between chunks")
    parser.add_argument("--batch-size", type=int, default=64, help="Batch size for embedding/upsert")
    parser.add_argument("--dry-run", action="store_true", help="Process and report without writing to Chroma")
    return parser.parse_args()


def iter_text_files(root: Path) -> Iterator[Path]:
    for file_path in root.rglob("*.txt"):
        if file_path.is_file():
            yield file_path


def chunk_text(text: str, chunk_size: int, overlap: int, encoding_name: str = "cl100k_base") -> list[str]:
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    tokenizer = tiktoken.get_encoding(encoding_name)
    token_ids = tokenizer.encode(text)

    chunks: list[str] = []
    start = 0
    step = chunk_size - overlap

    while start < len(token_ids):
        end = start + chunk_size
        window = token_ids[start:end]
        chunks.append(tokenizer.decode(window))
        start += step

    return chunks


def embed_chunks(client: OpenAI, chunks: list[str], model: str) -> list[list[float]]:
    response = client.embeddings.create(model=model, input=chunks)
    return [item.embedding for item in response.data]


def build_chunk_id(file_path: Path, chunk_index: int, chunk_text_value: str) -> str:
    raw = f"{file_path.as_posix()}:{chunk_index}:{chunk_text_value}".encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def main() -> None:
    args = parse_args()
    input_dir = Path(args.input_dir).resolve()
    load_dotenv()

    if not input_dir.exists() or not input_dir.is_dir():
        raise FileNotFoundError(f"Input directory not found: {input_dir}")

    openai_api_key = os.getenv("OPENAI_API_KEY", "")
    embedding_model = os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")
    chroma_host = os.getenv("CHROMA_HOST", "localhost")
    chroma_port = int(os.getenv("CHROMA_PORT", "8000"))
    chroma_ssl = os.getenv("CHROMA_SSL", "false").strip().lower() == "true"

    if not openai_api_key:
        raise RuntimeError("OPENAI_API_KEY is required for ingestion")

    openai_client = OpenAI(api_key=openai_api_key)
    chroma_client = chromadb.HttpClient(
        host=chroma_host,
        port=chroma_port,
        ssl=chroma_ssl,
    )
    collection = chroma_client.get_or_create_collection(name=args.collection)

    all_documents: list[str] = []
    all_metadatas: list[dict[str, object]] = []
    all_ids: list[str] = []

    files_processed = 0
    for file_path in iter_text_files(input_dir):
        raw_text = file_path.read_text(encoding="utf-8", errors="ignore").strip()
        if not raw_text:
            continue

        chunks = chunk_text(raw_text, chunk_size=args.chunk_size, overlap=args.overlap)
        relative_path = file_path.relative_to(input_dir).as_posix()
        for index, chunk in enumerate(chunks):
            all_documents.append(chunk)
            all_metadatas.append(
                {
                    "source_file": relative_path,
                    "chunk_index": index,
                    "token_chunk_size": args.chunk_size,
                    "token_overlap": args.overlap,
                }
            )
            all_ids.append(build_chunk_id(file_path, index, chunk))

        files_processed += 1

    total_chunks = len(all_documents)
    if total_chunks == 0:
        print("No text chunks discovered. Check your input directory and files.")
        return

    total_batches = math.ceil(total_chunks / args.batch_size)
    print(f"Files processed: {files_processed}")
    print(f"Total chunks: {total_chunks}")
    print(f"Total batches: {total_batches}")

    if args.dry_run:
        print("Dry run enabled. No embeddings generated and no vectors inserted.")
        return

    for batch_index, start in enumerate(range(0, total_chunks, args.batch_size), start=1):
        end = start + args.batch_size
        docs_batch = all_documents[start:end]
        metadata_batch = all_metadatas[start:end]
        ids_batch = all_ids[start:end]

        embeddings = embed_chunks(
            client=openai_client,
            chunks=docs_batch,
            model=embedding_model,
        )

        collection.upsert(
            ids=ids_batch,
            documents=docs_batch,
            embeddings=embeddings,
            metadatas=metadata_batch,
        )
        print(f"Upserted batch {batch_index}/{total_batches} ({len(ids_batch)} chunks)")

    print(f"Ingestion completed into collection: {args.collection}")


if __name__ == "__main__":
    main()
