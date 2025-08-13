from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

def load_vectorstore(index_path="vector_store", model_name="sentence-transformers/all-MiniLM-L6-v2"):
    embedder = HuggingFaceEmbeddings(model_name=model_name)
    return FAISS.load_local(index_path, embedder, allow_dangerous_deserialization=True)


def retrieve(query, top_k=3):
    vectorstore = load_vectorstore()
    return vectorstore.similarity_search(query, k=top_k)
