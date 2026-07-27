from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Question(BaseModel):
    question: str


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/ask")
def ask(payload: Question):
    if not payload.question.strip():
        return {"error": "Question cannot be empty"}

    return {"answer": "This is a placeholder answer for now."}