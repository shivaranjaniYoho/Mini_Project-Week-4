
const API_URL = "http://127.0.0.1:8000";

// Send a chat message
async function sendMessage() {
    const input = document.getElementById("message-input");
    const chat = document.getElementById("chat-messages");

    const message = input.value.trim();

    if (message === "") {
        alert("Please enter a message.");
        return;
    }

    // Display user message
    const userMessage = document.createElement("div");
    userMessage.className = "message user";
    userMessage.textContent = message;
    chat.appendChild(userMessage);

    input.value = "";

    // Display a temporary response
    const botMessage = document.createElement("div");
    botMessage.className = "message bot";
    botMessage.textContent = "Loading...";
    chat.appendChild(botMessage);

    try {
        const response = await fetch(`${API_URL}/chat`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question: message })
        });

        if (!response.ok) {
            throw new Error("Unable to get an answer.");
        }

        const data = await response.json();

        // Display answer
botMessage.textContent = data.answer;

// Add email draft button
const emailButton = document.createElement("button");
emailButton.textContent = "Draft Email";

emailButton.onclick = function () {
    const draft = document.getElementById("email-draft");

    draft.value =
        "Subject: Customer Query Follow-up\n\n" +
        "Dear Customer,\n\n" +
        "Thank you for your question:\n" +
        message +
        "\n\nWe will get back to you soon.\n\n" +
        "Best regards,\nCustomer Support";
};

botMessage.appendChild(emailButton);

        // Display document sources
        if (data.sources && data.sources.length > 0) {
            const sources = document.createElement("p");
            sources.textContent = "Sources: " +
                data.sources.map(s => s.file + " (Page " + s.page + ")").join(", ");
            botMessage.appendChild(sources);
        }

    } catch (error) {
        botMessage.textContent =
            "Sorry, something went wrong. Please try again.";
    }

    chat.scrollTop = chat.scrollHeight;
}


// Upload a document
async function uploadDocument() {
    const fileInput = document.getElementById("file-input");
    const status = document.getElementById("upload-status");

    if (!fileInput.files.length) {
        status.textContent = "Please select a file first.";
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    status.textContent = "Uploading...";

    try {
        const response = await fetch(`${API_URL}/documents`, {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            throw new Error("Upload failed");
        }

        const data = await response.json();
        status.textContent = data.message;

    } catch (error) {
        status.textContent =
            "Upload failed. Please check the backend.";
    }
}


// Create an email draft
function draftEmail() {
    const draft = document.getElementById("email-draft");

    draft.value =
        "Subject: Customer Query Follow-up\n\n" +
        "Dear Customer,\n\n" +
        "Thank you for contacting us.\n\n" +
        "We have received your query and will get back to you soon.\n\n" +
        "Best regards,\nCustomer Support";
}
