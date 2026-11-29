# config.py
# All the settings in one place, so you only change things here.

# Where the LLM server is running.
# Ollama runs on your Mac and exposes an "OpenAI-compatible" API at this address.
# Later, when we move to a cloud GPU with vLLM, we only change this one line.
BASE_URL = "http://localhost:11434/v1"

# The model that turns text into vectors (lists of numbers).
EMBED_MODEL = "nomic-embed-text"

# The model that reads the retrieved text and writes the answer.
# A 3B model is small enough to run on a MacBook Air.
CHAT_MODEL = "llama3.2:3b"

# Folder with the documents we want to ask questions about.
DOCS_FOLDER = "docs"

# Where ingest.py saves its output (the "index").
INDEX_FOLDER = "index"

# Roughly how many words go into one chunk.
CHUNK_WORDS = 120

# How many chunks we hand to the LLM for each question.
TOP_K = 3
