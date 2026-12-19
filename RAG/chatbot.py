
import streamlit as st
import tempfile
import os
import hashlib
from rag_pipeline import get_answer, load_pdf

st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="💬",
    layout="centered"
)

# ---------------- CSS STYLING ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #FAFAFC;
}

.block-container {
    max-width: 950px;
    padding-top: 2rem;
}

/* HEADER */

.header {
    background: linear-gradient(
        110deg,
        #FCD9DF,
        #E8DDF0,
        #CFE0F8
    );
    padding: 40px 25px;
    border-radius: 25px;
    text-align: center;
    margin-bottom: 28px;
    box-shadow: 0 8px 25px rgba(100,100,140,0.08);
}

.header h1 {
    font-family: 'Playfair Display', serif;
    color: #34334B;
    font-size: 42px;
    margin-bottom: 8px;
}

.header p {
    color: #55546B;
    font-size: 16px;
}

/* DOCUMENT STATUS */

.status {
    background: #F5F6FA;
    border: 1px solid #DCE2F0;
    padding: 15px 20px;
    border-radius: 14px;
    color: #34334B;
    margin-bottom: 25px;
    font-size: 14px;
}

/* CHAT MESSAGE BOXES */

div[data-testid="stChatMessage"] {
    background: #625C78 !important;
    border: 1px solid #BDB2D4 !important;
    border-radius: 22px !important;
    padding: 22px !important;
    margin-bottom: 20px !important;
    box-shadow: 0 5px 16px rgba(98,92,120,0.13);
}

/* MESSAGE TEXT */

div[data-testid="stChatMessage"] p,
div[data-testid="stChatMessage"] li {
    color: #FFFFFF !important;
    font-family: 'DM Sans', sans-serif;
    font-size: 15px;
    line-height: 1.8;
}

div[data-testid="stChatMessage"] strong {
    color: #FCD9DF !important;
}

div[data-testid="stChatMessage"] h1,
div[data-testid="stChatMessage"] h2,
div[data-testid="stChatMessage"] h3 {
    color: #FFFFFF !important;
}

/* LINKS */

div[data-testid="stChatMessage"] a {
    color: #FCD9DF !important;
}

/* USER AND AI ICONS */

div[data-testid="stChatMessage"] [data-testid="stChatMessageAvatarUser"] {
    background: #FCD9DF;
    border-radius: 50%;
}

div[data-testid="stChatMessage"] [data-testid="stChatMessageAvatarAssistant"] {
    background: #CFE0F8;
    border-radius: 50%;
}

/* CHAT INPUT */

div[data-testid="stChatInput"] {
    border: 2px solid #D8C8ED;
    border-radius: 20px;
    background: white !important;
    box-shadow: 0 4px 15px rgba(52,51,75,0.07);
}

div[data-testid="stChatInput"] textarea,
div[data-testid="stChatInput"] textarea:focus {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 15px !important;
    color: white !important;
    -webkit-text-fill-color: white !important;
    caret-color: white !important;
}

div[data-testid="stChatInput"] button {
    background: #625C78 !important;
    color: white !important;
    border-radius: 12px;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #F5F1FA;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="header">
    <h1>RAG Chatbot</h1>
    <p>Ask anything from your PDF · Get accurate,
    context-aware answers!</p>
</div>
""", unsafe_allow_html=True)


# ---------------- PDF LOADING ----------------

filename = '2024-wttc-introduction-to-ai.pdf'

uploaded_file = st.file_uploader(
    "Upload another PDF (optional)",
    type=["pdf"]
)

if uploaded_file is not None:

    pdf_bytes = uploaded_file.getvalue()
    document_name = uploaded_file.name
    document_key = hashlib.md5(pdf_bytes).hexdigest()

else:

    pdf_bytes = None
    document_name = filename
    document_key = "default_pdf"


# Load document only when it changes

if "loaded_document_key" not in st.session_state:
    st.session_state["loaded_document_key"] = None

if st.session_state["loaded_document_key"] != document_key:

    if uploaded_file is not None:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(pdf_bytes)
            temp_path = temp_file.name

        try:
            collection = load_pdf(temp_path)
        finally:
            os.remove(temp_path)

    else:

        collection = load_pdf(filename)

    st.session_state["collection"] = collection
    st.session_state["loaded_document_key"] = document_key
    st.session_state["messages"] = []

else:

    collection = st.session_state["collection"]


st.markdown(f"""
<div class="status">
    📄 &nbsp; {document_name}
    &nbsp;&nbsp; | &nbsp;&nbsp;
    🟢 Document Loaded Successfully!
</div>
""", unsafe_allow_html=True)


# ---------------- CHAT HISTORY ----------------

if 'messages' not in st.session_state:
    st.session_state['messages'] = []

messages = st.session_state['messages']


# ---------------- USER QUESTION ----------------

question = st.chat_input(
    "Ask a question about your document..."
)

if question:

    messages.append({
        'role': 'user',
        'content': question
    })

    answer, context = get_answer(question, collection)

    if answer:
        messages.append({
            'role': 'assistant',
            'content': answer
        })


# ---------------- DISPLAY CHAT ----------------

for msg in messages:

    if msg['role'] == 'user':

        with st.chat_message(
            "user",
            avatar="👤"
        ):
            st.write(msg['content'])

    else:

        with st.chat_message(
            "assistant",
            avatar="✨"
        ):
            st.write(msg['content'])
