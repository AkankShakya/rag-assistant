# RAG assistant: step 1

The smallest working RAG (retrieval-augmented generation) app. It runs entirely on your Mac: no GPU, no Docker, no cloud.

You ask a question, and the app:
1. finds the pieces of your documents most related to the question (retrieval), then
2. gives those pieces to an LLM and asks it to answer using only them (generation).

## The files

| File | What it does |
|---|---|
| `docs/` | The documents we ask questions about. Three short Kubernetes notes for now. |
| `config.py` | All settings: model names, server address, chunk size. |
| `rag_utils.py` | Connects to the model server and turns text into vectors. |
| `ingest.py` | Reads the docs, splits them into chunks, embeds each chunk, and saves the result to `index/`. |
| `ask.py` | Embeds your question, finds the closest chunks with NumPy, and asks the LLM to answer from them. |

## One-time setup

**1. Install Ollama.** It runs open-source models on your Mac. Download the Mac app from https://ollama.com, or install it with Homebrew if you have it: `brew install ollama`. Then open the Ollama app; it runs in the menu bar.

**2. Download two models** (in Terminal, takes a few minutes):

```bash
ollama pull llama3.2:3b        # the chat model, about 2 GB
ollama pull nomic-embed-text   # the embedding model, under 300 MB
```

**3. Set up Python** (from inside the `rag-assistant` folder):

```bash
cd ~/Desktop/CodeCases/rag-assistant
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run it

```bash
python ingest.py
python ask.py "What happens to a Pod when its node fails?"
```

You'll see which chunks were retrieved and how similar each one was, then the answer streaming in with citations like [1].

## How it works

**Embeddings.** An embedding model turns a piece of text into a vector, a long list of numbers (768 of them for `nomic-embed-text`). Texts with similar meanings end up with vectors that point in similar directions.

**Chunking.** We don't embed whole documents. We cut them into chunks of about 120 words, so retrieval can point at the exact paragraph that answers the question.

**Retrieval is just NumPy.** All chunk vectors sit in one 2D array, one row per chunk. In `ask.py`, `vectors @ question_vector` is a matrix-vector multiply that gives one similarity score per chunk in a single step, and `np.argsort` picks the highest ones. Later we'll replace this with a vector database (Qdrant), which does the same job at scale.

**Generation.** The top chunks are pasted into the prompt with the instruction to answer only from them and cite sources. This is what keeps answers grounded in your docs instead of whatever the model memorised.

**Why the OpenAI library?** Ollama speaks the same API as OpenAI. When we move to a cloud GPU with vLLM, which also speaks it, we only change `BASE_URL` in `config.py`.

## Try these

1. Ask something that *is* in the docs ("What does maxSurge do?") and something that isn't ("How do I configure Ingress?"). Does the model admit it doesn't know?
2. Change `TOP_K` to 1 in `config.py` and ask again. What gets worse?
3. Change `CHUNK_WORDS` to 40, rerun `python ingest.py`, and look at `index/chunks.json`. How did the chunks change?
4. Add your own `.md` file to `docs/`, rerun `ingest.py`, and ask about it.
