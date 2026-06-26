from pymongo import MongoClient
from datetime import datetime

client = MongoClient(
    "mongodb://localhost:27017/"
)

db = client["docutrust"]

chat_history = db["chat_history"]


def save_chat(question, answer, sources):

    chat_history.insert_one({

        "question": question,

        "answer": answer,

        "sources": sources,

        "timestamp": datetime.now()

    })