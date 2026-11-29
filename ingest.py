# ingest.py
# Step 1 of RAG: read the documents, cut them into chunks, and embed each chunk.
# Run this once (and again whenever the docs change):  python ingest.py

import json
from pathlib import Path

import numpy as np

import config
from rag_utils import embed


def load_docs(folder):
    """Read every .md file in the folder. Returns a list of (filename, text)."""
    docs = []
    for path in sorted(Path(folder).glob("*.md")):
        docs.append((path.name, path.read_text(encoding="utf-8")))
    return docs


def chunk_text(text, max_words):
    """Split text into chunks of about max_words words.

    We split on blank lines first, so a chunk never cuts a paragraph in half,
    then glue paragraphs together until the chunk is big enough.
    """
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks = []
    current = []
    current_words = 0

    for paragraph in paragraphs:
        words = len(paragraph.split())
        # If adding this paragraph would make the chunk too big, close the chunk.
        if current and current_words + words > max_words:
            chunks.append("\n\n".join(current))
            current = []
            current_words = 0
        current.append(paragraph)
        current_words += words

    if current:
        chunks.append("\n\n".join(current))
    return chunks


def main():
    docs = load_docs(config.DOCS_FOLDER)
    print(f"Loaded {len(docs)} documents")

    # Build one list of chunks across all documents, remembering where each came from.
    chunks = []
    for filename, text in docs:
        for piece in chunk_text(text, config.CHUNK_WORDS):
            chunks.append({"source": filename, "text": piece})
    print(f"Created {len(chunks)} chunks")

    # Embed all chunk texts in one call. Result shape: (number_of_chunks, vector_size)
    vectors = embed([c["text"] for c in chunks])
    print(f"Embedded chunks into an array of shape {vectors.shape}")

    # Save the chunks (as JSON) and their vectors (as a NumPy file) side by side.
    # Row i of vectors.npy belongs to chunks[i].
    index = Path(config.INDEX_FOLDER)
    index.mkdir(exist_ok=True)
    (index / "chunks.json").write_text(json.dumps(chunks, indent=2), encoding="utf-8")
    np.save(index / "vectors.npy", vectors)
    print(f"Saved index to {index}/")


if __name__ == "__main__":
    main()
