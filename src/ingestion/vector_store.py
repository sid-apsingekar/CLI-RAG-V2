from pathlib import Path
import os

from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from langchain_chroma import Chroma

DEFAULT_PERSIST_SUBPATH = Path(__file__).resolve().parent.parent / 'vector' / 'db' / 'chroma_db'

def create_vector_store(chunks, persist_dir: str | Path | None = None):
    if not chunks:
        print("No chunks")
        return None

    if persist_dir is None:
        persist_dir = os.getenv('CHROMA_PERSIST_DIR')

    persist_path = Path(persist_dir) if persist_dir else DEFAULT_PERSIST_SUBPATH
    persist_path = persist_path.expanduser().resolve()
    persist_path.mkdir(parents=True, exist_ok=True)

    model_name = "BAAI/bge-small-en-v1.5"
    model_kwargs = {'device': 'cpu'}
    encode_kwargs = {'normalize_embeddings': True}

    embedding_model = HuggingFaceBgeEmbeddings(
        model_name=model_name,
        model_kwargs=model_kwargs,
        encode_kwargs=encode_kwargs
    )

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=str(persist_path),
        collection_metadata={"hnsw:space": 'cosine'}
    )
    print(f"Vector successfully created and stored at {persist_path}")
    return vectorstore