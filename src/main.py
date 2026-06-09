from ingestion.document_loader import load_document
from ingestion.chunker import chunk_document
if __name__ == '__main__':
    documents = load_document(r'C:\Users\Sidharth\Desktop\python_rag_learning\RAG_v2\doc')
    chunks = chunk_document(documents)