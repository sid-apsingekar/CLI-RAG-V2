from dotenv import load_dotenv
from google import genai


def generator(relevant_docs, query, chat_history):
    load_dotenv()
    model = genai.Client()
    history_text = ''

    if relevant_docs:
        for role, message in chat_history[-6:]:
            history_text += f'{role}: {message}\n'

        combined_input = f"""
        Conversation History:
        {history_text}

        Current Question:
        {query}

        Documents:
        {chr(10).join([f'- {doc.page_content}' for doc in relevant_docs])}

        Instructions:
        Answer only using the provided documents.
        Use conversation history only to understand references like "it", "they", etc.

        If the answer is not present in the documents, say:
        "I don't have enough information to answer that question based on the provided documents."
        """
        result = model.models.generate_content(
            model='gemini-2.5-flash',
            contents=combined_input
        )
        print(f'Generated Answer : \n{result.text}')
        print('--' * 50)

        source = {doc.metadata.get('source') for doc in relevant_docs if doc.metadata.get('source')}
        print(f'Sources : {source}')
        return result.text

    return "I don't have enough information to answer that question based on the provided documents."
