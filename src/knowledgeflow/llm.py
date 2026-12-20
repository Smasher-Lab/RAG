
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

MODEL = "llama3.2"  # Replace with your installed model name

def generate_answer(query, context):

    system_prompt = """
    You are KnowledgeFlow, an AI research assistant.

    Answer the user's question using only the provided context.

    If the answer is not available in the context,
    clearly state that you cannot find the answer
    in the uploaded documents.

    Do not invent information.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": f"""
                Context:
                {context}

                Question:
                {query}
                """
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
