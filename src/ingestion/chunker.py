from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_document(documents):
    if not documents:
        print("--"*50)
        print('No documents')
        print("--"*50)
    text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
    )
    chunks = text_splitter.split_documents(documents)
    print('Document Successfully Chunked.')
    print(f'Total chunks: {len(chunks)}')
    print("--"*50)
    return chunks