from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import json
import urllib.request

from src.db import create_table, get_history, log_qa
from src.rag import search_documents, get_best_distance


app = FastAPI()

# Create database/table when the app starts
create_table()


# --------------------------------------------------
# Settings
# --------------------------------------------------

OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "llama3.2:3b"

# Lower distance = better match
CONFIDENCE_THRESHOLD = 0.75


# --------------------------------------------------
# Request model
# --------------------------------------------------

class Question(BaseModel):
    question: str


# --------------------------------------------------
# Ollama
# --------------------------------------------------

def ask_ollama(question, context):
    """Send the question and retrieved document context to Ollama."""

    prompt = f"""
You are an AI research assistant.

Answer the user's question using ONLY the provided document context.

If the context does not contain enough information to answer the question,
say that the information was not found in the provided documents.

Do not use outside knowledge.
Do not make up information.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}
"""

    data = {
        "model": OLLAMA_MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    with urllib.request.urlopen(request) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["message"]["content"]


# --------------------------------------------------
# Health check
# --------------------------------------------------

@app.get("/health")
def health_check():
    return {"status": "ok"}


# --------------------------------------------------
# Ask
# --------------------------------------------------

@app.post("/ask")
def ask(payload: Question):

    if not payload.question.strip():
        return {
            "error": "Question cannot be empty"
        }

    # Search local documents
    results = search_documents(
        payload.question,
        n_results=3
    )

    # Check confidence
    distance = get_best_distance(results)

    if distance is None or distance > CONFIDENCE_THRESHOLD:

        answer = (
            "I couldn't find enough relevant information "
            "in the provided documents."
        )

        log_qa(
            question=payload.question,
            answer=answer,
            source="local documents",
            timestamp=datetime.now().isoformat()
        )

        return {
            "answer": answer,
            "source": "local documents",
            "confidence_distance": distance
        }

    # Get retrieved documents
    documents = results.get("documents", [[]])[0]

    # Combine the chunks into context
    context = "\n\n--- DOCUMENT CHUNK ---\n\n".join(documents)

    # Ask Ollama
    answer = ask_ollama(
        payload.question,
        context
    )

    # Save to database
    log_qa(
        question=payload.question,
        answer=answer,
        source="local documents",
        timestamp=datetime.now().isoformat()
    )

    return {
        "answer": answer,
        "source": "local documents",
        "confidence_distance": distance
    }


# --------------------------------------------------
# History
# --------------------------------------------------

@app.get("/history")
def history():

    rows = get_history()

    return {
        "history": rows
    }