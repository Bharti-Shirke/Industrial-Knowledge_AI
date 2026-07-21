import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

# Create Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def ask_gemini(question, chunks):
    """
    Generate an answer using the retrieved chunks.
    """

    # Combine all retrieved chunks into one context
    context = "\n\n".join(chunks)

    # Prompt
    prompt = f"""
You are an AI assistant.

Answer ONLY using the context below.

If the answer is not present in the context, reply:
"I couldn't find the answer in the document."

Context:
{context}

Question:
{question}

Answer:
"""

    # Generate response
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text