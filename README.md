# 📄 DocuTrust — AI-Powered PDF Document Assistant

An enterprise-grade AI assistant for secure document management, semantic search, and citation-based Q&A over your PDFs.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![Gemini AI](https://img.shields.io/badge/Gemini%20AI-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

---

## 📖 About

DocuTrust is a secure document verification and management system that lets users upload PDFs and get accurate, citation-backed answers to their questions — powered by Gemini AI and a ChromaDB vector store for semantic search (RAG).

## ✨ Features

- 🔐 **User Authentication** — secure signup/login flow
- 📤 **Secure Document Upload** — PDF ingestion and storage
- 🔍 **Semantic Search** — ChromaDB-backed vector search over document content
- 💬 **Citation-Based Answers** — Gemini AI-generated responses grounded in your documents
- 🕘 **Chat History Management** — track and revisit past conversations
- 📊 **Dashboard** — central view for managing documents and sessions

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python, FastAPI |
| **AI / LLM** | Gemini AI |
| **Vector Store** | ChromaDB (semantic search / RAG) |
| **Databases** | MongoDB, SQLite |
| **Frontend** | HTML, CSS, JavaScript |

## 📸 Screenshots

<div align="center">
<img src="./login.png" alt="Login Page" width="400"/>
<img src="./signup.png" alt="Signup Page" width="400"/>
<img src="./Dashboard.png" alt="Dashboard" width="400"/>
</div>

## 📂 Project Structure

```
DocuTrust-AI-Assistant/
├── main.py             # FastAPI application entry point
├── api.py              # API route handlers
├── auth.py             # Authentication logic
├── auth_db.py          # Auth-related database operations
├── database.py         # Core database connection/setup
├── mongodb.py          # MongoDB connection and operations
├── model.py            # Data models
├── llm.py              # Gemini AI integration
├── rag.py              # Retrieval-Augmented Generation logic
├── pdf_loader.py        # PDF parsing and ingestion
├── index.html           # Landing page
├── login.html           # Login page
├── signup.html          # Signup page
├── dashboard.html        # Dashboard UI
├── script.js / auth.js   # Frontend logic
├── style.css             # Styling
├── requirements.txt      # Python dependencies
└── test_user.py / Test_mongo.py  # Tests
```

## 🚀 Getting Started

### Prerequisites
- [Python 3.9+](https://www.python.org/)
- MongoDB instance (local or cloud, e.g. MongoDB Atlas)
- A Gemini AI API key

### Setup

```bash
# Clone the repository
git clone https://github.com/yeshashwini4646/-Docu-Trust-AI-Assistant.git
cd -Docu-Trust-AI-Assistant

# Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Set environment variables (create a .env file)
# GEMINI_API_KEY=your_key_here
# MONGO_URI=your_mongodb_connection_string

# Run the FastAPI server
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`. Open `index.html` in your browser (or serve it via a static file server) to access the frontend.

### Running Tests

```bash
pytest test_user.py Test_mongo.py
```

## 🎯 Key Achievement

Improved document security and accessibility by combining secure authentication, semantic search, and citation-grounded AI answers in a modern, full-stack web application.

## 🔮 Future Improvements

- Multi-document comparison and cross-referencing
- Role-based access control for team/enterprise use
- Deployment with a live demo link

## 👩‍💻 Author

**Yeshashwini N**
[GitHub](https://github.com/yeshashwini4646) · [LinkedIn](https://www.linkedin.com/in/yeshashwini-n-414186308)

---

⭐ If you found this project useful, consider giving it a star!
