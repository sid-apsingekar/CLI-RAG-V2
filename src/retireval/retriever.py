def retrieve_documents(retriver,query):
    if query:
        relevant_docs = retriver.invoke(query)
        # print(f'Retrived Chunks: {len(relevant_docs)}')

        # for i, doc in enumerate(relevant_docs,1):
        #     print("-"*50)
        #     print(f'Document {i}')
        #     print(f'Source : {doc.metadata.get('document_name', 'Unknown')}')
        #     print(f'Type:{doc.metadata.get('file_type','Unknown')}')
        #     print(f'Preview:\n {doc.page_content[:300]}')

        return relevant_docs    