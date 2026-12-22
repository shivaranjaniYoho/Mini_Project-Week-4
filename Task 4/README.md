# Task 4 – README and Demo

## Project Overview

This project is about preparing documentation and a demo for the Multi-Capability Assistant.

The assistant helps users ask questions about documents, get customer information using a CRM tool, check order details from a PostgreSQL database, and prepare email drafts.

The main purpose of this task is to explain how the application works and demonstrate its important features.

## Features

- Ask questions from uploaded documents.
- Retrieve customer information using a CRM tool.
- Get order details from PostgreSQL.
- Refuse questions when the required information is not available.
- Generate email drafts.
- Provide a simple chat interface.

## Architecture

The application contains the following components:

1. **User Interface:** Used to upload documents and ask questions.
2. **FastAPI:** Handles requests from the user interface.
3. **Vector Store:** Stores document information and helps retrieve relevant content.
4. **CRM Tool:** Retrieves customer information.
5. **PostgreSQL:** Stores order information.

## Technologies Used

- Python
- FastAPI
- React
- Vector Store
- PostgreSQL
- Git and GitHub

## Setup Instructions

1. Download or clone the project repository.
2. Open the project folder in VS Code.
3. Create a Python virtual environment.
4. Install the required packages.
5. Configure the environment variables.
6. Start the backend and frontend applications.

## Environment Variables

Create a `.env` file in the application folder.

Add the required configuration values:

```env
DATABASE_URL=your_database_url
```

Replace the example value with your actual database connection string.

Do not upload passwords or secret keys to GitHub.

## How to Run

Start the FastAPI backend:

```bash
uvicorn app.main:app --reload
```

Start the frontend using the appropriate commands from its package configuration.

Open the application in your browser.

## Example Questions

1. What are the working hours?
2. Can you provide the customer information?
3. What is the status of order 1042?
4. Who is the CEO's favourite employee?
5. Create an email draft for the customer.

## Demo

The 5-minute demo will show:

- Document question answering.
- A CRM tool call.
- A refusal for an unsupported question.
- Email draft generation.

## Conclusion

This task helps explain the application in a simple way and makes it easier for others to understand and test its features.