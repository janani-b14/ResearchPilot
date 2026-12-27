
import streamlit as st
import tempfile
import os
from pathlib import Path

from groq import Groq
from src.ingestion import process_pdfs
from src.research_assistant import ask_researchpilot
from src.paper_comparator import compare_papers

st.set_page_config(
    page_title="ResearchPilot",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #0B1120;
    color: #E5EAF5;
}
[data-testid="stSidebar"] {
    background: #111C30;
}
h1, h2, h3 {
    color: #EAF2FF !important;
}
p, label {
    color: #C5D0E0;
}
.stButton button {
    background: #477BCE;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 0.55rem 1.2rem;
}
.stButton button:hover {
    background: #6095E8;
    color: white;
}
[data-testid="stFileUploader"] {
    background: #14223A;
    border: 1px dashed #477BCE;
    border-radius: 12px;
    padding: 12px;
}
[data-testid="stTextArea"] textarea,
[data-testid="stTextInput"] input {
    background: #14223A;
    color: white;
    border: 1px solid #344968;
    border-radius: 10px;
}
.stTabs [data-baseweb="tab"] {
    color: #C5D0E0;
}
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #111C30;
    border: 1px solid #263B5B;
    border-radius: 14px;
    padding: 15px;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("📚 ResearchPilot")
    st.caption("AI-powered research workspace")
    st.divider()

    st.markdown("### Your workspace")
    st.write("Upload and explore research papers.")
    st.divider()

    st.markdown("### Features")
    st.write("📄 PDF ingestion")
    st.write("🔎 Semantic search")
    st.write("💬 AI question answering")
    st.write("⚖️ Cross-paper comparison")

    st.divider()
    st.caption("ResearchPilot · Built with Python & AI")

st.title("Your Research, Simplified.")
st.markdown(
    "Explore research papers, discover evidence, "
    "and compare findings with AI."
)

st.divider()

uploaded_files = st.file_uploader(
    "Upload your research papers",
    type=["pdf"],
    accept_multiple_files=True
)

if st.button("⚡ Process Papers", type="primary"):
    if not uploaded_files:
        st.warning("Upload at least one PDF.")
    else:
        try:
            with st.spinner("Reading and indexing your papers..."):
                with tempfile.TemporaryDirectory() as temp_dir:
                    pdf_paths = []

                    for file in uploaded_files:
                        path = Path(temp_dir) / Path(file.name).name
                        path.write_bytes(file.getvalue())
                        pdf_paths.append(str(path))

                    model, index, metadata = process_pdfs(pdf_paths)

                    st.session_state.model = model
                    st.session_state.index = index
                    st.session_state.metadata = metadata

            st.success(
                f"Successfully processed {len(uploaded_files)} papers "
                f"and indexed {len(metadata)} chunks!"
            )

        except Exception as e:
            st.error(f"Processing failed: {e}")

if "index" in st.session_state:

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Indexed chunks",
            len(st.session_state.metadata)
        )

    with col2:
        st.metric(
            "Research papers",
            len(set(item["source"] for item in st.session_state.metadata))
        )

    ask_tab, compare_tab = st.tabs([
        "💬 Ask ResearchPilot",
        "⚖️ Compare Papers"
    ])

    client = Groq(api_key=os.environ["GROQ_API_KEY"])

    with ask_tab:
        st.subheader("Ask a research question")
        st.caption("Get evidence-grounded answers from your uploaded papers.")

        question = st.text_area(
            "Your question",
            placeholder="What are the main findings of these studies?",
            height=110,
            key="research_question"
        )

        if st.button("Generate Answer", type="primary"):
            if question.strip():
                with st.spinner("Searching evidence and generating your answer..."):
                    try:
                        answer = ask_researchpilot(
                            question,
                            st.session_state.model,
                            st.session_state.index,
                            st.session_state.metadata,
                            client
                        )

                        st.session_state.last_answer = answer

                    except Exception as e:
                        st.error(f"Answer generation failed: {e}")

            else:
                st.warning("Enter a research question first.")

        if "last_answer" in st.session_state:
            st.markdown("### Research Answer")
            st.markdown(st.session_state.last_answer)

    with compare_tab:
        st.subheader("Compare research papers")
        st.caption("Discover similarities and differences across studies.")

        comparison_question = st.text_area(
            "What would you like to compare?",
            placeholder="Compare the methodologies used in these studies.",
            height=110,
            key="comparison_question"
        )

        if st.button("Compare Papers", type="primary"):
            sources = set(
                item["source"] for item in st.session_state.metadata
            )

            if len(sources) < 2:
                st.warning("Upload at least two research papers.")
            elif comparison_question.strip():
                with st.spinner("Comparing research evidence..."):
                    try:
                        result = compare_papers(
                            comparison_question,
                            st.session_state.model,
                            st.session_state.index,
                            st.session_state.metadata,
                            client
                        )

                        st.session_state.last_comparison = result

                    except Exception as e:
                        st.error(f"Comparison failed: {e}")

            else:
                st.warning("Enter a comparison question first.")

        if "last_comparison" in st.session_state:
            st.markdown("### Comparison Results")
            st.markdown(st.session_state.last_comparison)

else:
    st.info("Upload your research papers above to begin.")
