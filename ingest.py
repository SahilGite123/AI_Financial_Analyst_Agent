import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

load_dotenv()

PDF_PATH = "report.pdf"  
DB_DIRECTORY = "chroma_db"

def ingest_document():
    """
    Reads a PDF, splits it into chunks, creates embeddings,
    and stores them in a Chroma vector database.
    """
    print(f"Loading document: {PDF_PATH}")
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()
    
    if not documents:
        print("Error: No documents loaded from PDF.")
        return

    print(f"Splitting {len(documents)} document(s) into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    texts = text_splitter.split_documents(documents)
    
    print(f"Creating embeddings and ingesting {len(texts)} chunks into ChromaDB...")

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    db = Chroma.from_documents(texts, embeddings, persist_directory=DB_DIRECTORY)
    
    print(f"✅ Document ingested successfully! Database is stored in '{DB_DIRECTORY}'")

if __name__ == '__main__':
    ingest_document()