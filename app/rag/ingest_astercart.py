
"""Build a separate AsterCart FAISS index. Never touches the legacy index."""

import time

from langchain_community.vectorstores import FAISS
from google.genai.errors import ClientError

from app.config.settings import BASE_DIR, CHUNK_SIZE, CHUNK_OVERLAP
from app.utils.embeddings import embeddings
from app.rag.astercart_loader import load_astercart_chunks


KB_ROOT = BASE_DIR / "ecommerce_support_kb"
INDEX_ROOT = BASE_DIR / "faiss_index_astercart"

BATCH_SIZE = 10
MAX_RETRIES = 5


def embed_batch_with_retry(texts):
    """Generate embeddings with exponential backoff."""

    for attempt in range(MAX_RETRIES):
        try:
            return embeddings.embed_documents(texts)

        except Exception as exc:
            error_text = str(exc)

            is_rate_limit = (
                "429" in error_text
                or "RESOURCE_EXHAUSTED" in error_text
            )

            if not is_rate_limit or attempt == MAX_RETRIES - 1:
                raise

            wait_time = min(2 ** (attempt + 1), 60)

            print(
                f"Rate limit reached. "
                f"Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)


def main():

    chunks = load_astercart_chunks(
        KB_ROOT,
        CHUNK_SIZE,
        CHUNK_OVERLAP
    )

    print(f"Total chunks generated: {len(chunks)}")

    doc_ids = {d.metadata["doc_id"] for d in chunks}

    if len(doc_ids) != 18:
        raise ValueError(
            f"Expected 18 AsterCart policies, found {len(doc_ids)}: "
            f"{sorted(doc_ids)}"
        )

    if INDEX_ROOT.exists():
        raise FileExistsError(
            f"Refusing to overwrite existing AsterCart index: {INDEX_ROOT}. "
            "Rename or move it if you intentionally need to rebuild."
        )

    all_vectors = []

    for start in range(0, len(chunks), BATCH_SIZE):

        batch = chunks[start:start + BATCH_SIZE]

        texts = [chunk.page_content for chunk in batch]

        print(
            f"Embedding chunks {start + 1} to "
            f"{start + len(batch)} of {len(chunks)}"
        )

        vectors = embed_batch_with_retry(texts)

        all_vectors.extend(vectors)

        if start + BATCH_SIZE < len(chunks):
            time.sleep(5)

    # Pair original text with its generated vector.
    text_embedding_pairs = [
        (chunk.page_content, vector)
        for chunk, vector in zip(chunks, all_vectors)
    ]

    # Build FAISS without regenerating embeddings.
    store = FAISS.from_embeddings(
        text_embedding_pairs,
        embeddings,
        metadatas=[chunk.metadata for chunk in chunks]
    )

    store.save_local(str(INDEX_ROOT))

    print(
        f"Successfully saved {len(chunks)} chunks "
        f"from {len(doc_ids)} policy documents."
    )

    print(f"FAISS index location: {INDEX_ROOT}")


if __name__ == "__main__":
    main()


# """Build a separate AsterCart FAISS index. Never touches the legacy index."""
# from pathlib import Path
# from langchain_community.vectorstores import FAISS
# from app.config.settings import BASE_DIR, CHUNK_SIZE, CHUNK_OVERLAP
# from app.utils.embeddings import embeddings
# from app.rag.astercart_loader import load_astercart_chunks

# KB_ROOT = BASE_DIR / "ecommerce_support_kb"
# INDEX_ROOT = BASE_DIR / "faiss_index_astercart"


# def main():
#     chunks = load_astercart_chunks(KB_ROOT, CHUNK_SIZE, CHUNK_OVERLAP)
#     print(f"Total chunks generated: {len(chunks)}")
#     doc_ids = {d.metadata["doc_id"] for d in chunks}
#     if len(doc_ids) != 18:
#         raise ValueError(f"Expected 18 AsterCart policies, found {len(doc_ids)}: {sorted(doc_ids)}")
#     if INDEX_ROOT.exists():
#         raise FileExistsError(
#             f"Refusing to overwrite existing AsterCart index: {INDEX_ROOT}. "
#             "Rename or move it if you intentionally need to rebuild."
#         )
#     # Embedding APIs will be called by FAISS.from_documents. Requires credentials.
#     store = FAISS.from_documents(chunks, embeddings)
#     store.save_local(str(INDEX_ROOT))
#     print(f"Saved {len(chunks)} chunks from {len(doc_ids)} policy documents to {INDEX_ROOT}")


# if __name__ == "__main__":
#     main()
