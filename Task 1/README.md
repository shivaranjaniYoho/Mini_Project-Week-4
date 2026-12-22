# Email Draft Feature

## Description
This project creates email drafts based on customer conversation history.

It uses FastAPI to create an API endpoint. The API reads a session's conversation and generates an email subject and body.

The email can be generated in two different tones:
- Formal
- Friendly

The application only creates email drafts. It does not send emails.

## Technologies Used
- Python
- FastAPI
- Uvicorn
- Pydantic

## Features
- Creates email drafts using conversation history.
- Supports formal and friendly tones.
- Generates an email subject and body.
- Uses Pydantic for input and output validation.
- Supports different customer sessions.
- Does not send emails.

## How to Run

### 1. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Activate virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Start the application

```bash
python -m uvicorn main:app --reload
```

### 4. Open API documentation

Open the following URL in your browser:

http://127.0.0.1:8000/docs

## API Endpoint

**POST /draft-email**

Example request:

```json
{
  "session_id": "session1",
  "tone": "formal"
}
```

Example response:

```json
{
  "subject": "Summary of your customer query",
  "body": "Dear Customer, Thank you for contacting us..."
}
```

## Testing

Two conversations were tested:

1. Rahul – Order query using formal tone.
2. Priya – Refund query using friendly tone.

Both tests returned email drafts successfully.

## Important Note

This application only generates email drafts. It never sends emails automatically.

## Conclusion

This project demonstrates how to create email drafts from conversation history using FastAPI and Pydantic. It supports different email tones and returns structured JSON responses.