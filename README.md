# 📄 Chat with your PDF (Local AI)

A simple Retrieval-Augmented Generation (RAG) app that lets you upload a PDF and ask questions about it — answered by a **local LLM running through Ollama**, with no data ever leaving your machine.

Built with **Streamlit**, **LangChain**, and **Ollama**.

---

## ✨ Features

- 📤 Upload any PDF and chat with its content
- 🔒 Fully local — no API keys, no cloud calls, no data leaves your machine
- 🧠 Uses local embeddings (`nomic-embed-text`) and a local LLM (`qwen3.5`) via Ollama
- 🔍 Semantic search over document chunks using FAISS
- ⚡ Built with LangChain Expression Language (LCEL) for a clean, composable RAG pipeline

---

## 🧱 How it works

1. **Load** — the uploaded PDF is parsed with `PyMuPDFLoader`
2. **Split** — the text is broken into overlapping chunks with `RecursiveCharacterTextSplitter`
3. **Embed & Index** — chunks are embedded with `OllamaEmbeddings` and stored in a `FAISS` vector store
4. **Retrieve** — when you ask a question, the most relevant chunks are retrieved from FAISS
5. **Generate** — the retrieved context + your question are passed to `ChatOllama`, which generates an answer grounded only in the document

```
PDF → Split into chunks → Embed → FAISS index
                                      │
Question → Retriever ────────────────┘
              │
              ▼
   Prompt (context + question) → Local LLM → Answer
```

---

## 🛠️ Tech Stack

| Component        | Tool                              |
|-------------------|------------------------------------|
| UI                | [Streamlit](https://streamlit.io) |
| Orchestration     | [LangChain](https://www.langchain.com/) (LCEL) |
| PDF Parsing       | PyMuPDF (`langchain_community.document_loaders`) |
| Vector Store      | [FAISS](https://github.com/facebookresearch/faiss) |
| Embeddings        | Ollama – `nomic-embed-text`       |
| LLM               | Ollama – `qwen3.5`                |

---

## ✅ Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/) installed and running locally
- The required Ollama models pulled:

```bash
ollama pull nomic-embed-text
ollama pull qwen3.5
```

---

## 🚀 Installation

1. Clone the repository

```bash
git clone https://github.com/<your-username>/chat-with-pdf-local-ai.git
cd chat-with-pdf-local-ai
```

2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Make sure Ollama is running in the background

```bash
ollama serve
```

---

## ▶️ Usage

```bash
streamlit run app.py
```

Then open the app in your browser (Streamlit will give you the local URL, usually `http://localhost:8501`), upload a PDF, and start asking questions.

---

## 📁 Project Structure

```
.
├── app.py              # Main Streamlit app
├── requirements.txt    # Python dependencies
└── README.md
```

---

## 🧩 Possible Improvements

- [ ] Persist FAISS index to disk instead of rebuilding on every upload
- [ ] Support multiple PDFs / a document library
- [ ] Show source chunks / page numbers alongside the answer
- [ ] Add chat history instead of single-turn Q&A
- [ ] Replace `temp.pdf` with a proper temp-file handler (avoid overwrite collisions)
- [ ] Add a `requirements.txt` with pinned versions for reproducibility

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙋 About

Built as a hands-on project while learning RAG pipelines and LangChain as part of my transition into Data Science / AI.