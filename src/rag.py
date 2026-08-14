import chromadb
from sentence_transformers import SentenceTransformer

CHROMA_PATH = "chroma_db"
COLLECTION_NAME = "research_documents"

# Embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
client = chromadb.PersistentClient(path=CHROMA_PATH)

collection = client.get_or_create_collection(
    name=COLLECTION_NAME
)


def search_documents(question, n_results=3):
    """Search ChromaDB for the most relevant document chunks."""

    question_embedding = model.encode([question]).tolist()

    results = collection.query(
        query_embeddings=question_embedding,
        n_results=n_results
    )

    return results


def get_best_distance(results):
    """Get the distance of the best matching chunk."""

    distances = results.get("distances", [[]])[0]

    if not distances:
        return None

    return distances[0]