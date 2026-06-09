from ingestion.document_loader import load_document
from ingestion.chunker import chunk_document
from ingestion.vector_store import create_vector_store
if __name__ == '__main__':
    documents = load_document(r'C:\Users\Sidharth\Desktop\python_rag_learning\RAG_v2\doc')
    chunks = chunk_document(documents)
    vectorstore = create_vector_store(chunks)