import streamlit as st
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from transformers import pipeline
from langchain.llms import HuggingFacePipeline
import os
import textwrap

# ==== CONFIG ====
os.environ["HUGGINGFACEHUB_API_TOKEN"] = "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"

st.set_page_config(page_title="AI Notes Chatbot", layout="wide")
st.title("📘 AI Student Notes Chatbot (STRICT RAG + Tutor Fallback)")
st.caption("Pehle notes se koshish, warna Tutor mode. Structured, exam-style answers with sources.")

# ---- Sidebar ----
with st.sidebar:
    st.header("⚙️ Settings")
    answer_style = st.radio("Answer Style:", ["📖 Concise (Exam Style)", "📘 Medium", "📝 Detailed"])
    model_choice = st.selectbox("Model", [
        "google/flan-t5-large",
        "google/flan-t5-base",
        "sshleifer/tiny-gpt2"   # ✅ NEW SMALL MODEL
    ])
    st.info("If answers weak lagain, try flan-t5-large.")

# ---- Session State ----
if "db" not in st.session_state:
    st.session_state.db = None
if "llm" not in st.session_state:
    st.session_state.llm = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---- Helper: style instructions ----
def style_instr(choice: str) -> str:
    if "Concise" in choice:
        return "Write 3–5 short lines, bullet points allowed."
    if "Medium" in choice:
        return "Write 6–9 lines with a small example."
    return "Write 10–15 lines with definition, explanation, and a concrete example. Keep it student-friendly."

# ---- File Uploader ----
uploaded_file = st.file_uploader("📂 Upload your notes (TXT, DOCX, PDF)", type=["txt", "docx", "pdf"])

notes_text = ""
if uploaded_file is not None and st.session_state.db is None:
    name = uploaded_file.name.lower()
    if name.endswith(".txt"):
        notes_text = uploaded_file.read().decode("utf-8", errors="ignore")
    elif name.endswith(".docx"):
        import docx
        doc = docx.Document(uploaded_file)
        notes_text = "\n".join([p.text for p in doc.paragraphs])
    elif name.endswith(".pdf"):
        from PyPDF2 import PdfReader
        reader = PdfReader(uploaded_file)
        pages = []
        for p in reader.pages:
            try:
                pages.append(p.extract_text() or "")
            except Exception:
                pages.append("")
        notes_text = "\n".join(pages)

    # Clean minimal
    notes_text = "\n".join([ln.strip() for ln in notes_text.splitlines() if ln.strip()])

    if notes_text:
        # Split + Embeddings + Vector DB
        splitter = CharacterTextSplitter(chunk_size=600, chunk_overlap=80)
        chunks = splitter.split_text(notes_text)

        embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        st.session_state.db = FAISS.from_texts(chunks, embeddings)

        # LLM (Tutor + Notes prompts ke liye same)
if "tiny-gpt2" in model_choice:
    gen = pipeline(
        "text-generation",      # ✅ GPT2 ke liye text-generation
        model=model_choice,
        max_new_tokens=200,
        temperature=0.7
    )
else:
    gen = pipeline(
        "text2text-generation",  # ✅ T5 ke liye text2text-generation
        model=model_choice,
        max_new_tokens=400,
        temperature=0.2
    )

st.session_state.llm = HuggingFacePipeline(pipeline=gen)


st.success("✅ Notes indexed successfully! You can start chatting.")

# ---- Build retriever (when DB ready) ----
retriever = None
if st.session_state.db is not None:
    # MMR = diverse but relevant; better than pure similarity for long notes
    retriever = st.session_state.db.as_retriever(
        search_type="mmr",
        search_kwargs={"k": 4, "fetch_k": 20, "lambda_mult": 0.5}
    )

# ---- Strict notes-only prompt ----
def strict_notes_prompt(context: str, question: str, style_text: str) -> str:
    return f"""
You are an expert AI Tutor.

STRICT MODE:
- Use ONLY the information in the "Context" to answer.
- If the context does NOT have enough info to answer correctly, output EXACTLY: NOT_FOUND

Formatting:
- Be correct and student-friendly.
- If a formula is requested, write it clearly (LaTeX or inline).

{style_text}

Context:
\"\"\" 
{context}
\"\"\"

Question: {question}

Answer:
""".strip()

# ---- Tutor fallback prompt ----
def tutor_prompt(question: str, style_text: str) -> str:
    return f"""
You are an AI Tutor. The student's notes did not contain the answer.

Now answer from your own knowledge.

Rules:
- Start with a crisp definition (if applicable)
- Explain in simple words
- Give one practical example
- If formula is requested, include it clearly
- Avoid hallucinations and be precise

{style_text}

Question: {question}

Answer:
""".strip()

# ---- Chat Input ----
query = st.chat_input("💬 Ask me anything...")

def render_sources(docs):
    with st.expander("🔎 Sources from your notes (top matches)"):
        for i, d in enumerate(docs, 1):
            preview = textwrap.shorten(d.page_content.replace("\n", " "), width=300, placeholder=" …")
            st.markdown(f"**{i}.** {preview}")

if query and retriever and st.session_state.llm:
    # Retrieve
    docs = retriever.get_relevant_documents(query)

    # Build context
    context = "\n\n".join(d.page_content for d in docs) if docs else ""

    # STRICT notes-only try
    strict_prompt = strict_notes_prompt(context, query, style_instr(answer_style))
    notes_answer = st.session_state.llm(strict_prompt).strip()

    # Decide fallback
    if notes_answer.strip() == "NOT_FOUND" or len(notes_answer.strip()) < 5:
        # Tutor fallback
        final_answer = "📖 **Tutor Answer (outside notes):**\n\n" + st.session_state.llm(tutor_prompt(query, style_instr(answer_style))).strip()
    else:
        final_answer = "📘 **Notes Answer:**\n\n" + notes_answer

    # Save chat history
    st.session_state.chat_history.append({"role": "user", "content": query})
    st.session_state.chat_history.append({"role": "assistant", "content": final_answer})

    # Show latest exchange immediately
    with st.chat_message("user"):
        st.markdown(query)
    with st.chat_message("assistant"):
        st.markdown(final_answer)
        if docs:
            render_sources(docs)

# ---- Render previous history ----
for chat in st.session_state.chat_history:
    with st.chat_message(chat["role"]):
        st.markdown(chat["content"])
