from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

from src.db import create_table, get_history, log_qa

app = FastAPI()

# Create the database/table when the app starts
create_table()


class Question(BaseModel):
    question: str


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/ask")
def ask(payload: Question):
    if not payload.question.strip():
        return {"error": "Question cannot be empty"}

    answer = "This is a placeholder answer for now."

    log_qa(
        question=payload.question,
        answer=answer,
        source="hardcoded",
        timestamp=datetime.now().isoformat()
    )

    return {"answer": answer}

@app.get("/history")
def history():
    rows = get_history()

    return {
        "history": rows
    }