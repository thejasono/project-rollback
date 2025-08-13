import os
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

# --- Configuration ---
MARKDOWN_FILE = r"C:\Users\Win1122h2\Documents\GitHub\AI_chatbot\knowledge_base\chatbot_strategy_knowledge_base.md"
VECTOR_STORE_PATH = r"C:\Users\Win1122h2\Documents\GitHub\AI_chatbot\vector_store"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# --- Load new markdown document ---
loader = TextLoader(MARKDOWN_FILE, encoding='utf-8')
documents = loader.load()

# --- Chunk into smaller passages ---
splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
docs = splitter.split_documents(documents)

# --- Load embedding model ---
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# --- Load existing vector store ---
if not os.path.exists(VECTOR_STORE_PATH):
    raise FileNotFoundError(f"No existing vector store found at {VECTOR_STORE_PATH}. You must run build_vector_store.py first.")

vectorstore = FAISS.load_local(VECTOR_STORE_PATH, embeddings, allow_dangerous_deserialization=True)

# --- Add new documents ---
vectorstore.add_documents(docs)

# --- Save updated vector store ---
vectorstore.save_local(VECTOR_STORE_PATH)

print(f"✅ Successfully added {len(docs)} new chunks to vector store at '{VECTOR_STORE_PATH}'.")
