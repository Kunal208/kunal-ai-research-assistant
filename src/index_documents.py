from pathlib import Path
import json
import chromadb
from sentence_transformers import SentenceTransformer


# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
CHUNKS_PATH = BASE_DIR / "chunks.json"
CHROMA_PATH = BASE_DIR / "chroma_db"

COLLECTION_NAME = "research_documents"


# Embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Connect to ChromaDB
client = chromadb.PersistentClient(path=str(CHROMA_PATH))


# Delete the old collection so we can rebuild it
try:
    client.delete_collection(COLLECTION_NAME)
except Exception:
    pass


collection = client.get_or_create_collection(
    name=COLLECTION_NAME
)


def load_chunks():
    """Load document chunks from chunks.json."""
    with open(CHUNKS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def index_documents():
    """Generate embeddings and store chunks + document metadata in ChromaDB."""

    chunks = load_chunks()

    if not chunks:
        print("No document chunks found.")
        return

    texts = []
    ids = []
    metadatas = []

    for chunk in chunks:
        if not isinstance(chunk, dict):
            continue

        text = chunk.get("text", "").strip()
        document = chunk.get("document", "Unknown document")
        chunk_id = chunk.get("chunk_id")

        if not text:
            continue

        texts.append(text)
        ids.append(f"{document}_{chunk_id}")

        metadatas.append({
            "document": document,
            "chunk_id": str(chunk_id)
        })

    print(f"Generating embeddings for {len(texts)} chunks...")

    embeddings = model.encode(
        texts,
        show_progress_bar=True
    ).tolist()

    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(f"\nSuccessfully indexed {len(texts)} chunks into ChromaDB.")


if __name__ == "__main__":
    index_documents()