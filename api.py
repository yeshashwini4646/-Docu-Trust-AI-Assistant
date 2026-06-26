import chromadb
import shutil

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from pdf_loader import extract_text
from rag import create_chunks, store_chunks
from rag import search_documents
from llm import generate_answer

from mongodb import save_chat
from mongodb import chat_collection

from auth_db import users_collection
from auth import hash_password, verify_password
from model import UserSignup, UserLogin

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Home Route
@app.get("/")
def home():

    return {
        "message": "DocuTrust API Running"
    }


@app.post("/signup")
def signup(user: UserSignup):

    try:

        print("Received:", user)

        existing_user = users_collection.find_one(
            {"email": user.email}
        )

        if existing_user:
            return {
                "message": "User already exists"
            }

        hashed = hash_password(user.password)

        print("Password hashed")

        users_collection.insert_one(
            {
                "name": user.name,
                "email": user.email,
                "password": hashed
            }
        )

        print("User inserted")

        return {
            "message": "Signup successful"
        }

    except Exception as e:

        print("ERROR:", e)

        return {
            "error": str(e)
        }
   
@app.post("/login")
def login(user: UserLogin):

    db_user = users_collection.find_one(
        {"email": user.email}
    )

    if not db_user:
        return {
            "message": "Invalid Email"
        }

    valid = verify_password(
        user.password,
        db_user["password"]
    )

    if not valid:
        return {
            "message": "Invalid Password"
        }

    return {
        "message": "Login Successful",
        "email": db_user["email"],
        "name": db_user["name"]
    }
# Upload PDF
@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = f"../uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    text = extract_text(file_path)

    chunks = create_chunks(text)

    store_chunks(
        chunks,
        file.filename
    )

    return {
        "message": "PDF uploaded successfully",
        "chunks_created": len(chunks)
    }


# Ask Question
@app.get("/ask")
def ask_question(question: str):

    try:

        results = search_documents(question)

        context = "\n".join(
            results["documents"][0]
        )

        answer = generate_answer(
            context,
            question
        )

        # Save chat in MongoDB
        save_chat(
            question,
            answer
        )

        return {
            "question": question,
            "answer": answer,
            "sources": results["documents"][0],
            "metadata": results["metadatas"][0]
        }

    except Exception as e:

        return {
            "error": str(e)
        }


# Get Uploaded Documents
@app.get("/documents")
def get_documents():

    client = chromadb.PersistentClient(
        path="../chroma_db"
    )

    collection = client.get_collection(
        name="documents"
    )

    docs = collection.get(
        include=["metadatas"]
    )

    filenames = set()

    for meta in docs["metadatas"]:

        if meta and "source" in meta:

            filenames.add(
                meta["source"]
            )

    return {
        "documents": list(filenames)
    }


# Chat History
@app.get("/history")
def get_history():

    chats = list(
        chat_collection.find(
            {},
            {"_id": 0}
        )
    )

    return chats