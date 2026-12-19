# 💬 RAG Chatbot – Ask Questions from Your PDF

An AI-powered **Retrieval-Augmented Generation (RAG) Chatbot** that allows users to interact with PDF documents and get relevant, context-aware answers using Natural Language Processing and Large Language Models.

Instead of manually searching through lengthy PDF documents, users can simply ask questions in natural language and receive answers based on the document's content.

## ✨ Features

- **Default PDF Loading:** Comes with a preloaded PDF document, so users can start chatting immediately.
- **Custom PDF Upload:** Allows users to upload another PDF and ask questions about its content.
- **Context-Aware Responses:** Retrieves relevant information from the document to generate answers.
- **Natural Language Interaction:** Ask questions in simple, everyday language.
- **Chat History:** Displays previous questions and responses during the session.
- **Interactive UI:** Clean and aesthetic interface built using Streamlit.
- **Vector Search:** Uses ChromaDB to retrieve relevant document chunks.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web interface |
| LangChain | Document processing and text chunking |
| ChromaDB | Vector database |
| Groq API / LLM | AI-powered answer generation |
| RAG | Retrieval-Augmented Generation |
| PyPDF2 | PDF text extraction |

## ⚙️ How It Works

The chatbot follows a Retrieval-Augmented Generation pipeline:

1. **PDF Loading:** Loads the default PDF or a user-uploaded PDF.
2. **Text Extraction:** Extracts text from the PDF document.
3. **Text Chunking:** Splits the extracted text into smaller, manageable chunks.
4. **Embedding & Storage:** Converts text chunks into vector representations and stores them in ChromaDB.
5. **User Query:** Accepts a question from the user.
6. **Retrieval:** Searches the vector database for the most relevant document chunks.
7. **Answer Generation:** Passes the retrieved context and user question to the LLM.
8. **Response:** Displays the generated answer in the chatbot interface.

## 📂 Project Structure

```text
RAG/
│
├── chatbot.py
├── rag_pipeline.py
├── 2024-wttc-introduction-to-ai.pdf
├── README.md
└── requirements.txt
```

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd RAG
```

### 3. Create and Activate a Virtual Environment (Optional)

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Key

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

Keep your API key private. Do not upload your `.env` file to GitHub.

### 6. Run the Application

```bash
streamlit run chatbot.py
```

The application will open in your browser.

## 💡 How to Use

1. Launch the application.
2. The default PDF is loaded automatically.
3. Start asking questions about the default document.
4. To work with another document, use the **Upload another PDF** option.
5. Ask questions related to the uploaded document.
6. View the AI-generated responses in the chat interface.

## 🎯 Project Objective

The main objective of this project is to demonstrate how Retrieval-Augmented Generation can make information retrieval from lengthy documents easier, faster, and more interactive.

It combines document processing, vector search, embeddings, and LLM-based response generation to build a practical AI-powered question-answering system.

## 🔮 Future Enhancements

- Support for multiple PDF documents simultaneously.
- Source citations and page references in answers.
- Chat history persistence across sessions.
- Document summarization.
- Improved retrieval using advanced embedding models and reranking.
- Support for DOCX and TXT files.
- Deployment on a cloud platform.

## 👩‍💻 Author

**Shravani Deshmukh**

AI / ML & Generative AI Enthusiast

---

*Built using Python, Streamlit, ChromaDB, LangChain, and Generative AI.*
