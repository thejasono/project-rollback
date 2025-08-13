import os
import faiss
import pickle
from pathlib import Path
from typing import List

import torch
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.docstore.document import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.document_loaders import TextLoader

# --- Configuration ---
MD_DIR = Path(r"C:\Users\Win1122h2\Documents\GitHub\AI_chatbot\docs")  # Use raw string for Windows paths
INDEX_PATH = Path("vector_store.faiss")
META_PATH = Path("doc_metadata.pkl")

# --- Step 1: Load Markdown Files as Documents ---
def load_documents(md_dir: Path) -> List[Document]:
    docs = []
    for path in md_dir.glob("*.md"):
        loader = TextLoader(str(path), encoding="utf-8")
        loaded = loader.load()
        for doc in loaded:
            doc.metadata["source"] = path.name
        docs.extend(loaded)
    return docs

# --- Step 2: Chunking ---
def chunk_documents(docs: List[Document], chunk_size=500, chunk_overlap=50) -> List[Document]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_documents(docs)

# --- Step 3: Embedding + Vector Store ---
def embed_and_store(chunks: List[Document]):
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    embedder = HuggingFaceEmbeddings(model_name=model_name)

    # 🚫 NO NEED to call .to("cuda")
    if torch.cuda.is_available():
        print(f"✅ CUDA available: {torch.cuda.get_device_name(0)}")
    else:
        print("⚠️ CUDA not available, running on CPU")

    vectorstore = FAISS.from_documents(chunks, embedder)
    vectorstore.save_local(INDEX_PATH.stem)

    with open(META_PATH, "wb") as f:
        pickle.dump(chunks, f)

    print(f"✅ FAISS index saved to {INDEX_PATH}")
    print(f"✅ Metadata saved to {META_PATH}")
    print(f"📦 Embedded {len(chunks)} chunks.")


# --- Run All ---
if __name__ == "__main__":
    print(f"🔍 Loading markdown files from {MD_DIR}...")
    raw_docs = load_documents(MD_DIR)
    print(f"📄 Loaded {len(raw_docs)} markdown files")

    print("✂️ Chunking documents...")
    chunks = chunk_documents(raw_docs)

    print("📈 Embedding and saving to FAISS...")
    embed_and_store(chunks)
