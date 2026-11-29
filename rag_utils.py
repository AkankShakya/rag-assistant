# rag_utils.py
# Small helper functions used by both ingest.py and ask.py.

import numpy as np
from openai import OpenAI

import config

# We use the official OpenAI Python library, but point it at Ollama on your Mac.
# Ollama doesn't check the API key, so any text works here.
client = OpenAI(base_url=config.BASE_URL, api_key="ollama")


def embed(texts):
    """Turn a list of strings into a 2D NumPy array: one row (vector) per string."""
    response = client.embeddings.create(model=config.EMBED_MODEL, input=texts)
    vectors = np.array([item.embedding for item in response.data], dtype=np.float32)
    return normalize(vectors)


def normalize(vectors):
    """Scale every row to length 1.

    After this, the dot product of two rows is their "cosine similarity":
    1.0 means they point the same way (very similar meaning), 0 means unrelated.
    """
    lengths = np.linalg.norm(vectors, axis=1, keepdims=True)
    return vectors / lengths
