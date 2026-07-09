def create_prompt(context, question):
    """
    Create the prompt sent to Gemini.
    """

    prompt = f"""
You are an AI Resume Assistant.

Answer the user's question ONLY using the resume context below.

If the answer is not present in the context, reply:

"I couldn't find that information in the uploaded resume."

Resume Context:
{context}

Question:
{question}

Answer:
"""

    return prompt