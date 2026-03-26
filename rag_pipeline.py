from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from langchain.document_loaders import PyPDFLoader

def load_documents():
    try:
        loader = PyPDFLoader("data/leave_policy.pdf")
        docs = loader.load()
        return docs
    except Exception as e:
        return f"Error loading docs: {str(e)}"

def create_vectorstore(docs):
    try:
        embeddings = OpenAIEmbeddings()
        return FAISS.from_documents(docs, embeddings)
    except Exception as e:
        print("Embedding error:", e)
