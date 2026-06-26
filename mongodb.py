from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client["docutrust"]

chat_collection = db["chat_history"]


def save_chat(question, answer):

    chat_collection.insert_one(
        {
            "question": question,
            "answer": answer
        }
    )