# 🏙️ Dubai Property RAG Chatbot

Production-style RAG chatbot for Dubai luxury real estate.

- **Embeddings:** `sentence-transformers/all-MiniLM-L6-v2` (free, local)
- **Vector store:** in-memory cosine search (zero infra; no Pinecone needed for the demo)
- **LLM:** OpenAI (`gpt-4o-mini`) or Anthropic (`claude-3-5-haiku`) — auto-detected from env;
  gracefully falls back to a templated answer if no API key is set, so the demo *always* works.
- **UI:** Streamlit chat interface with property cards, filters and agent CTAs.

> The pipeline is intentionally swappable: `rag.py` keeps the same interface as a Pinecone
> retriever, so swapping in `pinecone-client` later is a one-file change.

---

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Optional — enable an LLM (otherwise it uses the template fallback):

```bash
# Windows PowerShell
$env:OPENAI_API_KEY = "sk-..."
# or
$env:ANTHROPIC_API_KEY = "sk-ant-..."
streamlit run app.py
```

---

## Deploy

### Streamlit Community Cloud (recommended, free)
1. Push repo to GitHub.
2. <https://streamlit.io/cloud> → **New app** → pick repo → main → `app.py`.
3. In **Secrets**, add (optional):
   ```toml
   OPENAI_API_KEY = "sk-..."
   ```
4. Live URL: `https://<app>.streamlit.app`.

### Hugging Face Spaces (free)
1. Create new Space → SDK = Streamlit.
2. Upload `app.py`, `rag.py`, `properties.py`, `requirements.txt`.
3. Add `OPENAI_API_KEY` (or `ANTHROPIC_API_KEY`) in **Settings → Variables and secrets**.
4. Live URL: `https://huggingface.co/spaces/<user>/<space>`.

---

## Files

- `app.py` – Streamlit UI with chat, filters, property cards, agent CTA
- `rag.py` – embedding + retrieval + LLM orchestration
- `properties.py` – 15 sample Dubai luxury properties
- `requirements.txt`

---

## Sample queries

- *"Show me 2BHK in Dubai Marina under 2.5M"*
- *"Compare Bugatti Residences vs Burj Binghatti"*
- *"Best high-yield investment under 1M AED"*
- *"Family villa with school nearby"*
