from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb

# Load model once
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Create chunks
def create_chunks(text):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    return splitter.split_text(text)


# Store chunks in ChromaDB
def store_chunks(chunks, filename):

    client = chromadb.PersistentClient(
        path="../chroma_db"
    )

    collection = client.get_or_create_collection(
        name="documents"
    )

    for i, chunk in enumerate(chunks):

        embedding = model.encode(chunk).tolist()

        collection.add(
            ids=[f"{filename}_{i}"],
            embeddings=[embedding],
            documents=[chunk],
            metadatas=[
                {
                    "source": filename
                }
            ]
        )

    return collection


# Search documents
def search_documents(query):

    query_embedding = model.encode(
        query
    ).tolist()

    client = chromadb.PersistentClient(
        path="../chroma_db"
    )

    collection = client.get_collection(
        name="documents"
    )

    results = collection.query(
    query_embeddings=[query_embedding],
    n_results=5,
    include=[
        "documents",
        "metadatas"
    ]
)

    return results