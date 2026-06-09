import os
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    CSVLoader,
    Docx2txtLoader
)

def load_document(dir_path):
    documents = []
    file_loaded=0
    if dir_path:
        for filename in os.listdir(dir_path):
            file_path = os.path.join(dir_path, filename)
            if not os.path.isfile(file_path):
                continue

            try:
                if filename.endswith('.pdf'):
                    loader = PyPDFLoader(file_path)
                    file_loaded+=1
                elif filename.endswith('.docx'):
                    loader = Docx2txtLoader(file_path)
                    file_loaded+=1
                elif filename.endswith('.csv'):
                    loader = CSVLoader(file_path)
                    file_loaded+=1
                elif filename.endswith('.txt'):
                    loader = TextLoader(file_path, encoding='utf-8', autodetect_encoding=True)
                    file_loaded+=1
                else:
                    continue

                loaded_docs = loader.load()
                for doc in loaded_docs:
                    doc_path = doc.metadata.get('source','')
                    doc_name = os.path.basename(doc_path)
                    _, doc_extention = os.path.splitext(doc_name)
                    doc.metadata['document_name'] = doc_name
                    doc.metadata['file_type'] = doc_extention.lower()
                    documents.append(doc)
            except Exception as e:
                print("--"*50)
                print(f'Error loading {filename} : {e}')
            
            else:
                print(f"{filename} loaded successfully")
        print("--"*50)        
        print(f'File loaded : {file_loaded}')
        print("--"*50)
        return documents   