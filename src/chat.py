from retireval.retriever import retrieve_documents
from retireval.load_vector import load_vector

retriver = load_vector()

while True:
    query = input("Enter Query(Type 'quit' for exit):").lower()
    if query != 'quit':
        relevant_docs = retrieve_documents(retriver,query)
    else:
        break