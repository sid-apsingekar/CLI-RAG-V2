from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceBgeEmbeddings


def load_vector():
    persistent_dir = r'C:\Users\Sidharth\Desktop\python_rag_learning\RAG_v2\src\vector\db\chroma_db'

    embedding_model = HuggingFaceBgeEmbeddings(
            model_name = "BAAI/bge-small-en-v1.5",
            model_kwargs = {'device': 'cpu'},
            encode_kwargs = {'normalize_embeddings': True}
        )
    db = Chroma(
            persist_directory=persistent_dir,
            embedding_function=embedding_model,
            collection_metadata={"hnsw:space": "cosine"}
        )

    retriver = db.as_retriever(search_kwargs = {'k':3})
    return retriver

def retrieve_documents(retriver,query):
    if query:
        relevant_docs = retriver.invoke(query)
        print(f'Retrived Chunks: {len(relevant_docs)}')

        for i, doc in enumerate(relevant_docs,1):
            print("-"*50)
            print(f'Document {i}')
            print(f'Source : {doc.metadata.get('document_name', 'Unknown')}')
            print(f'Type:{doc.metadata.get('file_type','Unknown')}')
            print(f'Preview:\n {doc.page_content[:300]}')

        return relevant_docs    