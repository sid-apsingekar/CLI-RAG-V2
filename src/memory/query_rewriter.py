from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

def rewrite_query(chat_history, query):
    if len(chat_history)==0:
        return query

    history_text =''

    for role,message in chat_history[-6:]:
        history_text+=f'{role}:{message}\n'

    prompt = f"""
        Conversation History:
        {history_text}

        Current Question:
        {query}

        Rewrite the current question so it becomes a complete standalone question.

        If the question is already clear, return it unchanged.

        Return ONLY the rewritten question.
        """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text.strip()

