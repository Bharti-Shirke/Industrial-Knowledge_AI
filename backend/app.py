from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil

from backend.index_documents import create_index
from backend.rag import search_documents
from backend.gemini import ask_gemini

app = FastAPI()

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Upload PDF and create index
@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    pdf_path = f"backend/documents/{file.filename}"

    # Save uploaded PDF
    with open(pdf_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Create FAISS index
    create_index(pdf_path)

    return {"message": "PDF uploaded and indexed successfully."}


# Ask question
@app.post("/chat")
async def chat(question: str):

    # Retrieve relevant chunks
    chunks = search_documents(question)

    # Get Gemini answer
    answer = ask_gemini(question, chunks)

    return {"answer": answer}