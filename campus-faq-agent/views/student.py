import streamlit as st
from auth import setting
from faq_agent import gemini_answer
from semantic import load_embedder
from store import Store
from ui import header, plain

SUGGESTED = [
    "What is the minimum attendance required?",
    "What are the library timings?",
    "How do I apply for revaluation?",
    "What is the minimum internship duration?",
    "When are hall tickets issued?",
]
AI_LIMIT = 20

header("Campus FAQ Assistant", "Your trusted department information assistant.")
st.caption("Demo project. Built-in documents are fictional. Do not enter personal data. Verify important answers.")

history = st.session_state.setdefault("history", [])
key, use_ai = setting("GEMINI_API_KEY"), False
with st.sidebar:
    st.caption("Search mode: " + ("meaning + keywords" if load_embedder() else "keywords only"))
    if key:
        use_ai = st.toggle("AI-assisted search", help="Sends your question and matching passages to Google Gemini.")
    if st.button("Clear chat", use_container_width=True):
        history.clear()

question = None
columns = st.columns(2)
for n, text in enumerate(SUGGESTED):
    if columns[n % 2].button(text, use_container_width=True):
        question = text
question = st.chat_input("Ask a campus question", max_chars=500) or question

if question:
    with st.spinner("Searching approved department documents..."):
        agent = Store().agent()
        if use_ai and st.session_state.get("ai_calls", 0) < AI_LIMIT:
            st.session_state["ai_calls"] = st.session_state.get("ai_calls", 0) + 1
            result = gemini_answer(question, agent, key)
        else:
            result = agent.ask(question)
    history.append((question, result))
    del history[:-50]

if not history:
    st.info("Welcome! Ask a question about attendance, examinations, library, or internships, or pick a suggestion above.")
for asked, r in history:
    with st.chat_message("user"):
        st.markdown(plain(asked))
    with st.chat_message("assistant"):
        if r.get("verified") and r.get("source"):
            st.markdown('<span class="verified-badge">✓ Verified from department documents</span>', unsafe_allow_html=True)
        st.markdown(plain(r["answer"]))
        if r["source"]:
            st.markdown(f"**Source document:** {plain(r['file'])}  \n**Section:** {plain(r['section'])}")
            with st.expander("View source passage"):
                st.markdown(plain(r["passage"]))
        else:
            st.markdown('<div class="refusal-note">Please contact the IT Department office for official confirmation.</div>', unsafe_allow_html=True)
        if r.get("note"):
            st.caption(r["note"])
