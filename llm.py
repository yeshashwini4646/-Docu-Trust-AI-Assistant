import google.generativeai as genai
# Paste your NEW Gemini API key below
genai.configure(
    api_key="api key"
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

def generate_answer(context, question):

    prompt = f"""
You are an intelligent document assistant.

Answer ONLY using the provided context.

Rules:
1. Use all relevant information from the context.
2. If multiple projects, skills, certifications, or experiences exist, list ALL of them.
3. Do not make up information.
4. If the answer is not available in the context, reply exactly:

Information not found in the document.

Context:
{context}

Question:
{question}

Answer:
"""

    response = model.generate_content(prompt)

    return response.text