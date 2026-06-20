import streamlit as st
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

st.title("📄 Chat with your PDF (local AI)")

uploaded = st.file_uploader("Upload a PDF", type="pdf")

if uploaded:
    # Save temp file
    with open("temp.pdf", "wb") as f:
        f.write(uploaded.read())

    # Load & split
    loader = PyMuPDFLoader("temp.pdf")
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)

    # Embed & index
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    db = FAISS.from_documents(chunks, embeddings)

    # LLM
    llm = ChatOllama(model="qwen3.5:latest", temperature=0)

    # Prompt
    prompt = ChatPromptTemplate.from_template("""
Answer the question based only on the context below.

Context: {context}
Question: {question}
""")

    # Chain (LCEL)
    retriever = db.as_retriever()
    chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    question = st.text_input("Ask a question about the PDF:")
    if question:
        with st.spinner("Thinking..."):
            answer = chain.invoke(question)
            st.write(answer)