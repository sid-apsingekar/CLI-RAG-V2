from retireval.retriever import retrieve_documents
from retireval.load_vector import load_vector
from generation.generator import generator
from memory.query_rewriter import rewrite_query

if __name__ == '__main__':

    retriver = load_vector()
    
    chat_history=[]

    while True:
        query = input("Enter Query(Type 'quit' for exit):").lower()
        if query != 'quit':
            rewritten_query = rewrite_query(
            chat_history,
            query
        )

            print(f"\nOriginal Query : {query}")
            print(f"Rewritten Query : {rewritten_query}\n")

            relevant_docs = retrieve_documents(
                retriver,
                rewritten_query
            )
            answer = generator(relevant_docs, query, chat_history)
            chat_history.append(('user',query))
            chat_history.append(('assistant',answer))
        else:
            print('quitting.....')
            break