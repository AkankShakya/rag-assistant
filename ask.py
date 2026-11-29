# ask.py
# Step 2 of RAG: answer a question using the chunks saved by ingest.py.
# Usage:  python ask.py "What is a Pod?"

import json
import sys
from pathlib import Path

import numpy as np

import config
from rag_utils import client, embed


def load_index():
    index = Path(config.INDEX_FOLDER)
    chunks = json.loads((index / "chunks.json").read_text(encoding="utf-8"))
    vectors = np.load(index / "vectors.npy")
    return chunks, vectors


def retrieve(question, chunks, vectors, k):
    """Find the k chunks whose meaning is closest to the question."""
    question_vector = embed([question])[0]   # shape: (vector_size,)
    scores = vectors @ question_vector         # one similarity score per chunk
    best = np.argsort(scores)[::-1][:k]        # indexes of the k highest scores
    return [(chunks[i], float(scores[i])) for i in best]


def build_prompt(question, results):
    """Put the retrieved chunks into the prompt, numbered so the model can cite them."""
    context = "\n\n".join(
        f"[{n}] (from {chunk['source']})\n{chunk['text']}"
        for n, (chunk, _score) in enumerate(results, start=1)
    )
    return (
        "Answer the question using only the context below. "
        "Cite the sources you used like [1] or [2]. "
        "If the answer is not in the context, say you don't know.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}"
    )


def main():
    question = " ".join(sys.argv[1:]) or input("Your question: ")
    chunks, vectors = load_index()
    results = retrieve(question, chunks, vectors, config.TOP_K)

    print("\nRetrieved chunks:")
    for n, (chunk, score) in enumerate(results, start=1):
        print(f"  [{n}] {chunk['source']}  (similarity {score:.2f})")

    # stream=True prints the answer word by word as the model writes it.
    print("\nAnswer:")
    stream = client.chat.completions.create(
        model=config.CHAT_MODEL,
        messages=[{"role": "user", "content": build_prompt(question, results)}],
        stream=True,
    )
    for part in stream:
        print(part.choices[0].delta.content or "", end="", flush=True)
    print()


if __name__ == "__main__":
    main()
