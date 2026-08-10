import os
import json
from pypdf import PdfReader

SOURCE_FOLDER = "docs_source"
OUTPUT_FILE = "chunks.json"
CHUNK_SIZE = 200


def clean_text(text):
    lines = text.splitlines()

    cleaned = []

    for line in lines:
        line = line.strip()

        if line:
            cleaned.append(line)

    return " ".join(cleaned)


def chunk_text(text, chunk_size):
    words = text.split()

    chunks = []

    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)

    return chunks


def extract_text_from_pdf(path):
    reader = PdfReader(path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def extract_text_from_file(path):
    if path.endswith(".pdf"):
        return extract_text_from_pdf(path)

    elif path.endswith(".txt"):
        with open(path, "r", encoding="utf-8") as file:
            return file.read()

    else:
        return ""


def process_documents():
    all_chunks = []

    for filename in os.listdir(SOURCE_FOLDER):
        path = os.path.join(SOURCE_FOLDER, filename)

        print(f"Processing: {filename}")

        text = extract_text_from_file(path)

        if not text:
            print(f"No text found in {filename}")
            continue

        cleaned = clean_text(text)

        chunks = chunk_text(cleaned, CHUNK_SIZE)

        for index, chunk in enumerate(chunks):
            all_chunks.append({
                "document": filename,
                "chunk_id": index + 1,
                "text": chunk
            })

    with open(OUTPUT_FILE, "w", encoding="utf-8") as output:
        json.dump(all_chunks, output, indent=4)

    print(f"Created {len(all_chunks)} chunks.")


if __name__ == "__main__":
    process_documents()