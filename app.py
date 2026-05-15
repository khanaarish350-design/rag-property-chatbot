"""Streamlit UI for the Dubai Property RAG Chatbot."""
from __future__ import annotations

import streamlit as st

from properties import AGENT, PROPERTIES
from rag import PropertyRAG

st.set_page_config(
    page_title="Dubai Property AI Concierge",
    page_icon="🏙️",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Cache the RAG pipeline so embeddings are computed once
# ---------------------------------------------------------------------------
@st.cache_resource(show_spinner="Loading embeddings model...")
def get_rag() -> PropertyRAG:
    return PropertyRAG()


rag = get_rag()

# ---------------------------------------------------------------------------
# Sidebar – filters + agent contact
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("🔎 Filters")
    locations = sorted({p["location"] for p in PROPERTIES})
    types = sorted({p["type"] for p in PROPERTIES})

    location = st.selectbox("Location", ["Any"] + locations, index=0)
    ptype = st.selectbox("Property type", ["Any"] + types, index=0)
    max_price = st.slider("Max budget (AED)", 500_000, 40_000_000, 40_000_000, step=500_000)

    st.markdown("---")
    st.subheader("📞 Agent")
    st.write(f"**{AGENT['name']}**")
    st.write(f"📱 {AGENT['phone']}")
    st.write(f"📧 {AGENT['email']}")
    st.markdown(f"[Chat on WhatsApp]({AGENT['whatsapp']})")

filters: dict = {}
if location != "Any":
    filters["location"] = location
if ptype != "Any":
    filters["type"] = ptype
filters["max_price"] = int(max_price)

# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.title("🏙️ Dubai Property AI Concierge")
st.caption(
    "RAG-powered chatbot · Sentence-Transformers embeddings · "
    "OpenAI / Anthropic LLM (optional) · Local vector search"
)

# Quick-prompt chips
st.write("**Try one of these:**")
chip_cols = st.columns(4)
SAMPLE_PROMPTS = [
    "Show me 2BHK apartments in Dubai Marina under 2.5M",
    "Best villa for a family in Dubai Hills",
    "Compare Bugatti Residences vs Burj Binghatti",
    "What's a good rental yield investment under 1M?",
]
for col, prompt in zip(chip_cols, SAMPLE_PROMPTS):
    if col.button(prompt, use_container_width=True):
        st.session_state["pending_input"] = prompt

# ---------------------------------------------------------------------------
# Chat state
# ---------------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello 👋 I'm your Dubai property concierge. Tell me your budget, "
                "preferred area and bedroom count — I'll find the perfect match."
            ),
        }
    ]


def _render_hits(hits):
    cols = st.columns(min(len(hits), 3))
    for col, h in zip(cols, hits[:3]):
        p = h.property if hasattr(h, "property") else h
        with col:
            with st.container(border=True):
                st.markdown(f"**{p['name']}**")
                st.caption(f"{p['type']} · {p['location']}")
                st.write(f"💰 {p['price_label']}")
                st.write(f"🛏️ {p['bedrooms']}")
                st.write(f"🏗️ {p['developer']} · {p['completion']}")
                with st.expander("Details"):
                    st.write(p["description"])
                    st.write("**Amenities:** " + ", ".join(p["amenities"]))
                st.link_button("Contact agent", AGENT["whatsapp"], use_container_width=True)


# ---------------------------------------------------------------------------
# Replay history (after _render_hits defined)
# ---------------------------------------------------------------------------
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
        if m.get("hits"):
            _render_hits(m["hits"])


# ---------------------------------------------------------------------------
# Input
# ---------------------------------------------------------------------------
user_input = st.chat_input("Ask about Dubai properties...")
if "pending_input" in st.session_state:
    user_input = st.session_state.pop("pending_input")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Searching properties..."):
            answer, hits = rag.answer(
                user_input,
                history=st.session_state.messages,
                filters=filters,
                k=4,
            )
        st.markdown(answer)
        _render_hits(hits)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer, "hits": [h.property for h in hits]}
    )
