"""
Lightweight in-memory RAG pipeline.

- Embeddings: sentence-transformers/all-MiniLM-L6-v2 (free, local)
- Vector store: numpy cosine search (no Pinecone needed for demo)
- LLM: OpenAI if OPENAI_API_KEY set, Anthropic if ANTHROPIC_API_KEY set,
       otherwise a templated answer over retrieved context.
"""
from __future__ import annotations

import os
from dataclasses import dataclass

import numpy as np

from properties import PROPERTIES, format_property_doc


@dataclass
class Retrieved:
    property: dict
    score: float


class PropertyRAG:
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        from sentence_transformers import SentenceTransformer

        self.model = SentenceTransformer(model_name)
        self.docs = [format_property_doc(p) for p in PROPERTIES]
        self.embeddings = self.model.encode(
            self.docs, normalize_embeddings=True, show_progress_bar=False
        )

    def retrieve(self, query: str, k: int = 4, filters: dict | None = None) -> list[Retrieved]:
        q_emb = self.model.encode([query], normalize_embeddings=True)[0]
        scores = self.embeddings @ q_emb  # cosine since normalized
        idx_sorted = np.argsort(-scores)
        results: list[Retrieved] = []
        for idx in idx_sorted:
            p = PROPERTIES[idx]
            if filters and not _passes_filters(p, filters):
                continue
            results.append(Retrieved(property=p, score=float(scores[idx])))
            if len(results) >= k:
                break
        return results

    # ------------------------------------------------------------------
    def answer(self, query: str, history: list[dict] | None = None,
               filters: dict | None = None, k: int = 4) -> tuple[str, list[Retrieved]]:
        hits = self.retrieve(query, k=k, filters=filters)
        context = "\n".join(
            f"- {h.property['name']} ({h.property['location']}): {h.property['price_label']}, "
            f"{h.property['bedrooms']}, {h.property['type']}, by {h.property['developer']}. "
            f"{h.property['description']}"
            for h in hits
        )

        # Try OpenAI
        if os.getenv("OPENAI_API_KEY"):
            try:
                return _openai_answer(query, context, history), hits
            except Exception as exc:  # noqa: BLE001
                print(f"[rag] OpenAI failed: {exc}; falling back")

        # Try Anthropic
        if os.getenv("ANTHROPIC_API_KEY"):
            try:
                return _anthropic_answer(query, context, history), hits
            except Exception as exc:  # noqa: BLE001
                print(f"[rag] Anthropic failed: {exc}; falling back")

        # Template fallback
        return _template_answer(query, hits), hits


def _passes_filters(p: dict, f: dict) -> bool:
    if "max_price" in f and p["price_aed"] > f["max_price"]:
        return False
    if "min_price" in f and p["price_aed"] < f["min_price"]:
        return False
    if "location" in f and f["location"] and f["location"].lower() not in p["location"].lower():
        return False
    if "type" in f and f["type"] and f["type"].lower() != p["type"].lower():
        return False
    return True


SYSTEM_PROMPT = """You are an expert Dubai real-estate concierge.
Answer the user's question using ONLY the property context below.
Be concise, structured, and helpful. If the question can't be answered
from the context, say so and suggest a refinement.
Always end with: "Want me to connect you with our agent?"
"""


def _openai_answer(query: str, context: str, history: list[dict] | None) -> str:
    from openai import OpenAI

    client = OpenAI()
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "system", "content": f"PROPERTY CONTEXT:\n{context}"},
    ]
    for h in (history or [])[-6:]:
        messages.append({"role": h["role"], "content": h["content"]})
    messages.append({"role": "user", "content": query})

    resp = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        messages=messages,
        temperature=0.3,
    )
    return resp.choices[0].message.content.strip()


def _anthropic_answer(query: str, context: str, history: list[dict] | None) -> str:
    import anthropic

    client = anthropic.Anthropic()
    msgs = []
    for h in (history or [])[-6:]:
        msgs.append({"role": h["role"], "content": h["content"]})
    msgs.append({"role": "user", "content": query})
    resp = client.messages.create(
        model=os.getenv("ANTHROPIC_MODEL", "claude-3-5-haiku-latest"),
        max_tokens=600,
        system=SYSTEM_PROMPT + f"\n\nPROPERTY CONTEXT:\n{context}",
        messages=msgs,
    )
    return resp.content[0].text.strip()


def _template_answer(query: str, hits: list[Retrieved]) -> str:
    if not hits:
        return (
            "I couldn't find a great match in our current Dubai inventory. "
            "Could you share your budget, preferred area, and bedroom count?\n\n"
            "Want me to connect you with our agent?"
        )
    lines = [
        f"Based on your query — *{query}* — here are the top matches from our Dubai inventory:\n"
    ]
    for h in hits:
        p = h.property
        lines.append(
            f"**{p['name']}** — {p['type']} in {p['location']}\n"
            f"- Price: {p['price_label']}\n"
            f"- Beds: {p['bedrooms']}\n"
            f"- Developer: {p['developer']} | Completion: {p['completion']}\n"
            f"- {p['description']}\n"
        )
    lines.append("\nWant me to connect you with our agent?")
    return "\n".join(lines)
