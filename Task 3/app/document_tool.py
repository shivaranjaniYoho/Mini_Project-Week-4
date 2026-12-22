
from pathlib import Path


def answer_document_question(question):
    file_path = Path("documents/employee_policy.txt")

    if not file_path.exists():
        return "Policy document not found."

    with open(file_path, "r", encoding="utf-8") as file:
        document = file.read()

    question = question.lower()

    keywords = {
        "working hours": ["working hours", "office hours", "office time"],
        "leave policy": ["leave", "annual leave", "paid leave"],
        "work from home": ["work from home", "wfh", "remote work"],
        "attendance": ["attendance", "mark attendance"],
        "sick leave": ["sick leave", "medical leave"],
        "performance review": ["performance review", "appraisal"],
        "salary": ["salary", "payment"]
    }

    for section, words in keywords.items():
        if any(word in question for word in words):
            start = document.lower().find(section)

            if start != -1:
                return document[start:start + 300].strip()

    return "I don't know. The answer is not available in the document."
