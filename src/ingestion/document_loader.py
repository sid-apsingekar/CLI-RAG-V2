import os
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    CSVLoader,
    Docx2txtLoader
)

def load_document(dir_path):
    documents = []
    for filename in os.listdir(dir_path):
        file_path = os.path.join(dir_path, filename)
        if not os.path.isfile(file_path):
            continue

        try:
            if filename.endswith('.pdf'):
                loader = PyPDFLoader(file_path,encoding='utf-8', autodetect_encoding=True)
            elif filename.endswith('.docx'):
                loader = Docx2txtLoader(file_path,encoding='utf-8', autodetect_encoding=True)
            elif filename.endswith('.csv'):
                loader = CSVLoader(file_path,encoding='utf-8', autodetect_encoding=True)
            elif filename.endswith('.txt'):
                loader = TextLoader(file_path, encoding='utf-8', autodetect_encoding=True)
            else:
                continue

            documents.extend(loader.load())
        except Exception as e:
            print(f'Error loading {filename} : {e}')
        else:
            print(f"{filename} loaded successfully")
    return documents   