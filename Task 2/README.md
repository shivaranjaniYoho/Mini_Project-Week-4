# HTML Frontend Chat Application

## Project Description

This project is a simple chat application built using HTML, CSS, JavaScript and FastAPI.

The application allows users to send messages, upload documents and create email drafts. It can read uploaded PDF and DOCX files and find relevant information using keyword matching.

## Technologies Used

- HTML – To create the web page.
- CSS – To style the application.
- JavaScript – To handle user actions and API requests.
- Python – For backend development.
- FastAPI – To create API endpoints.
- PyPDF – To read PDF documents.
- Python-docx – To read DOCX documents.

## Features

1. Simple chat interface with a message box and message list.
2. Upload PDF and DOCX documents.
3. Read uploaded document contents.
4. Display answers with document names and page numbers.
5. Draft Email button under chat answers.
6. Display email drafts in a text area.
7. Show loading messages and friendly error messages.
8. FastAPI CORS configuration to allow the local frontend.
9. Collapsible "How I got this" panel showing the search steps used for each answer.

## How to Run the Project

### 1. Create and activate virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install packages

```powershell
python -m pip install -r backend/requirements.txt
```

### 3. Start the FastAPI backend

```powershell
python -m uvicorn main:app --reload --app-dir backend
```

### 4. Open the frontend

- Open the `frontend` folder in VS Code.
- Open `index.html`.
- Right-click and select Open with Live Server.
- The application opens in your browser.

### 5. API documentation

Open:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Check backend status |
| POST | `/documents` | Upload PDF or DOCX |
| POST | `/chat` | Ask questions about uploaded documents |

## Testing

The following tests were performed:

- Uploaded an employee handbook PDF.
- Tested a question about working hours.
- Checked the answer and source page number.
- Tested document upload.
- Tested email draft generation.
- Tested unsupported file upload.
- Checked the collapsible How I got this panel.

## Bonus Feature

The application includes a collapsible "How I got this" panel.

It displays the document search, keyword matching and source retrieval steps used to find an answer.

## Conclusion

This project helped me understand how to build a simple frontend, connect it with a FastAPI backend, upload documents and display information from uploaded files.