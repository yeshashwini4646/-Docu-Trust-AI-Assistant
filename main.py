from pdf_loader import extract_text
from rag import create_chunks
from rag import store_chunks
from rag import search_documents
from llm import generate_answer

pdf_path = "../uploads/sample.pdf"

text = extract_text(pdf_path)

chunks = create_chunks(text)

store_chunks(chunks)

question = input("\nAsk a question: ")

results = search_documents(question)

context = "\n".join(
    results["documents"][0]
)

print("\n===== CONTEXT SENT TO GEMINI =====\n")
print(context)

answer = generate_answer(
    context,
    question
)

print("\n===== ANSWER =====\n")
print(answer)