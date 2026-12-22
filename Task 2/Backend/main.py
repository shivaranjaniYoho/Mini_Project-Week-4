
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
from uuid import uuid4
from pypdf import PdfReader
from docx import Document

app = FastAPI()

# Allow our local frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"]
)

# Upload folder
UPLOAD_FOLDER = Path(__file__).parent / "uploads"
UPLOAD_FOLDER.mkdir(exist_ok=True)

# Store document contents
documents = []


class ChatRequest(BaseModel):
    question: str


# Read PDF and DOCX files
def read_document(file_path):

    extracted_pages = []

    if file_path.suffix.lower() == ".pdf":
        reader = PdfReader(str(file_path))

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                extracted_pages.append({
                    "text": text,
                    "page": page_number
                })

    elif file_path.suffix.lower() == ".docx":
        document = Document(str(file_path))

        text = "\n".join(
            paragraph.text for paragraph in document.paragraphs
        )

        if text.strip():
            extracted_pages.append({
                "text": text,
                "page": 1
            })

    return extracted_pages


# Load previously uploaded documents
def load_documents():

    documents.clear()

    for file_path in UPLOAD_FOLDER.iterdir():

        if file_path.suffix.lower() in [".pdf", ".docx"]:
            pages = read_document(file_path)

            for page in pages:
                documents.append({
                    "filename": file_path.name,
                    "text": page["text"],
                    "page": page["page"]
                })


@app.on_event("startup")
def startup():
    load_documents()


@app.get("/")
def home():
    return {"message": "Chat Frontend Backend is running"}


# Upload document
@app.post("/documents")
async def upload_document(file: UploadFile = File(...)):

    original_name = Path(file.filename or "").name
    extension = Path(original_name).suffix.lower()

    if extension not in [".pdf", ".docx"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are allowed."
        )

    saved_name = str(uuid4()) + extension
    file_path = UPLOAD_FOLDER / saved_name

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    try:
        file_path.write_bytes(content)
        pages = read_document(file_path)

        if not pages:
            file_path.unlink(missing_ok=True)
            raise HTTPException(
                status_code=400,
                detail="No readable text found in this document."
            )

        for page in pages:
            documents.append({
                "filename": original_name,
                "text": page["text"],
                "page": page["page"]
            })

    except HTTPException:
        raise

    except Exception:
        file_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code=400,
            detail="Unable to read this document."
        )

    return {
        "message": "Document uploaded and read successfully",
        "filename": original_name,
        "pages_read": len(pages)
    }


# Chat using uploaded documents
@app.post("/chat")
def chat(request: ChatRequest):

    question = request.question.lower()

    if not documents:
        return {
            "answer": "Please upload a document before asking questions.",
            "sources": []
        }

    best_document = None
    best_score = 0

    question_words = set(question.split())

    for document in documents:

        document_words = set(
            document["text"].lower().split()
        )

        score = len(question_words.intersection(document_words))

        if score > best_score:
            best_score = score
            best_document = document

    if best_document is None or best_score < 2:
        return {
            "answer": "Sorry, I could not find an answer in the uploaded documents.",
            "sources": []
        }

    return {
        "answer": best_document["text"][:1000],
        "sources": [
            {
                "file": best_document["filename"],
                "page": best_document["page"]
            }
        ]
    }
