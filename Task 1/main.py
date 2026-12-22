
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Literal

app = FastAPI()

# Store conversation history for each session
conversations = {
    "session1": [
        "Customer Rahul asked about order 1042.",
        "The order has been shipped.",
        "The delivery date is not available yet.",
        "Rahul wants an update about his order."
    ],
    "session2": [
        "Customer Priya asked about her refund.",
        "Her refund request has been received.",
        "The refund will be processed within 5 working days.",
        "Priya wants confirmation."
    ]
}


# Define the input format
class EmailRequest(BaseModel):
    session_id: str
    tone: Literal["formal", "friendly"] = "formal"


# Define the email output format
class EmailDraft(BaseModel):
    subject: str
    body: str


# Create the email draft endpoint
@app.post("/draft-email", response_model=EmailDraft)
def draft_email(request: EmailRequest):

    # Get conversation history
    history = conversations.get(request.session_id)

    if not history:
        return EmailDraft(
            subject="Conversation not found",
            body="No conversation history was found for this session."
        )

    # Combine conversation messages
    conversation = " ".join(history)

    # Create email based on tone
    if request.tone == "formal":

        subject = "Summary of your customer query"

        body = (
            "Dear Customer,\n\n"
            f"Thank you for contacting us. {conversation}\n\n"
            "Next steps: We will keep you updated regarding your request.\n\n"
            "Best regards,\nCustomer Support"
        )

    else:

        subject = "Update regarding your query"

        body = (
            "Hi there,\n\n"
            f"Thanks for reaching out! {conversation}\n\n"
            "We will keep you updated. Please let us know if you need any help.\n\n"
            "Best regards,\nCustomer Support"
        )

    # Return draft only. No email is sent.
    return EmailDraft(
        subject=subject,
        body=body
    )


@app.get("/")
def home():
    return {"message": "Email Draft API is running"}
