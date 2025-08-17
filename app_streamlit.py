import os
import io
import streamlit as st
from dotenv import load_dotenv
load_dotenv()

from src.pdf_utils import extract_text_from_pdf
from src.grammar import check_grammar
from src.style import check_style
from src.summarizer import summarize_contributions_and_limitations
from src.plagiarism import OnlinePlagiarismIndex
from src.refs.semantic_scholar import find_reference_candidates
from src.refs.zotero import zotero_lookup_many

st.set_page_config(page_title="AI Research Paper Reviewer", layout="wide")

st.title("AI Research Paper Reviewer")

with st.sidebar:
    st.header("Settings")
    st.caption("This app now runs fully offline with local Hugging Face models.")
    st.caption("For grammar → local T5 model + LanguageTool fallback.")
    st.caption("For summarization → local LLaMA/T5 summarizer.")
    st.caption("Plagiarism check uses only your local corpus in `data/corpus`.")
    if os.getenv("ZOTERO_USER_ID") and os.getenv("ZOTERO_API_KEY"):
        st.caption("Zotero lookup enabled via your API keys.")

st.write("Upload a research paper (PDF). I’ll extract text, check grammar and style, estimate plagiarism risk, and summarize contributions and limitations.")

uploaded = st.file_uploader("Upload PDF", type=["pdf"])

# Lazy-init plagiarism index
if "plag_index" not in st.session_state:
    st.session_state["plag_index"] = OnlinePlagiarismIndex()


if uploaded:
    pdf_bytes = uploaded.read()
    with st.spinner("Extracting text..."):
        text = extract_text_from_pdf(io.BytesIO(pdf_bytes))
    st.subheader("Extracted text snapshot")
    st.write(text[:2000] + ("..." if len(text) > 2000 else ""))

    cols = st.columns(2)
    with cols[0]:
        st.markdown("### Grammar and clarity")
        with st.spinner("Checking grammar..."):
            grammar_findings = check_grammar(text)  # now always local
        for f in grammar_findings[:50]:
            st.write(f"- {f['message']}")
        if len(grammar_findings) > 50:
            st.caption(f"+ {len(grammar_findings)-50} more…")

        st.markdown("### APA/MLA style flags (heuristic)")
        style_report = check_style(text)
        for sec, items in style_report.items():
            if items and sec != "parsed_reference_titles":
                st.write(f"**{sec}**")
                for it in items[:50]:
                    st.write(f"- {it}")
    with cols[1]:
        st.markdown("### Plagiarism risk (Semantic Scholar)")
        with st.spinner("Fetching and comparing…"):
            st.session_state["plag_index"].build_from_query(text[:2000], limit=20)  # use first 1000 chars as query
            top = st.session_state["plag_index"].query_online(text, top_k=5)

        if not top:
            st.info("No online matches found.")
        else:
            for hit in top:
                st.write(f"[{hit['title']}]({hit['url']}) — score {hit['score']:.3f}")


        st.markdown("### Summary")
        with st.spinner("Summarizing contributions and limitations…"):
            summary = summarize_contributions_and_limitations(text)  # local only
        st.write(summary)

    # Reference cross-check (Semantic Scholar)
    st.markdown("### Reference cross-check (Semantic Scholar)")
    titles = style_report.get("parsed_reference_titles", [])
    if titles:
        with st.spinner("Searching Semantic Scholar for parsed titles…"):
            results = find_reference_candidates(titles[:20])
        for t, hits in results.items():
            st.write(f"**{t}**")
            for h in hits[:3]:
                st.write(f"- {h.get('title','?')} ({h.get('year','?')}) — {h.get('url','')}")

    # Zotero lookup (optional)
    if os.getenv("ZOTERO_USER_ID") and os.getenv("ZOTERO_API_KEY"):
        st.markdown("### Zotero lookup")
        with st.spinner("Looking up in your Zotero library…"):
            z = zotero_lookup_many(titles[:10])
        for t, items in z.items():
            st.write(f"**{t}**")
            if not items:
                st.write("- Not found")
            for it in items[:3]:
                st.write(f"- {it.get('data',{}).get('title','?')}")
