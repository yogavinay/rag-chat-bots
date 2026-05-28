"""
ingest.py — Document Ingestion Pipeline for Ad Astra School AI
================================================================
Loads PDF, TXT, and JSON documents from the data/ directory,
splits them into chunks, generates embeddings, and stores them
in a local ChromaDB vector database.
"""

import os
import json
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# Configuration
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
DB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "db")
CHUNK_SIZE = 800
CHUNK_OVERLAP = 150


def flatten_json(obj, prefix=""):
    """Recursively flatten a JSON object into readable text lines."""
    lines = []
    if isinstance(obj, dict):
        for key, value in obj.items():
            new_key = f"{prefix}.{key}" if prefix else key
            lines.extend(flatten_json(value, new_key))
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            lines.extend(flatten_json(item, f"{prefix}[{i}]"))
    else:
        lines.append(f"{prefix}: {obj}")
    return lines


def load_pdf(file_path):
    """Load a PDF file and return a list of Documents (one per page)."""
    from PyPDF2 import PdfReader

    reader = PdfReader(file_path)
    documents = []
    filename = os.path.basename(file_path)

    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if text and text.strip():
            doc = Document(
                page_content=text,
                metadata={"source": filename, "page": i + 1},
            )
            documents.append(doc)
            print(f"  📄 Page {i + 1}: {len(text)} chars")

    return documents


def load_txt(file_path):
    """Load a plain text file and return a list with one Document."""
    filename = os.path.basename(file_path)
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    return [Document(page_content=text, metadata={"source": filename})]


def load_json(file_path):
    """Load a JSON file, flatten it, and return a list with one Document."""
    filename = os.path.basename(file_path)
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    text_lines = flatten_json(data)
    text_content = "\n".join(text_lines)
    return [Document(page_content=text_content, metadata={"source": filename})]


LOADERS = {
    ".pdf": load_pdf,
    ".txt": load_txt,
    ".json": load_json,
}


def ingest_documents():
    """
    Loads all supported documents from the data directory, splits them
    into chunks, generates embeddings, and stores them in ChromaDB.
    """
    if not os.path.exists(DATA_DIR):
        print(f"📁 Directory '{DATA_DIR}' does not exist. Creating one...")
        os.makedirs(DATA_DIR)
        print(f"   Please place your files in '{DATA_DIR}' and run again.")
        return

    # Find all supported files
    supported_exts = set(LOADERS.keys())
    all_files = [
        f
        for f in os.listdir(DATA_DIR)
        if os.path.splitext(f)[1].lower() in supported_exts
    ]

    if not all_files:
        print(f"❌ No supported files found in '{DATA_DIR}'.")
        print(f"   Supported formats: {', '.join(supported_exts)}")
        return

    # Load all documents
    documents = []
    print("📚 Loading documents...")
    for file in all_files:
        file_path = os.path.join(DATA_DIR, file)
        ext = os.path.splitext(file)[1].lower()
        loader_fn = LOADERS[ext]

        print(f"\n🔹 Loading: {file}")
        try:
            docs = loader_fn(file_path)
            documents.extend(docs)
            total_chars = sum(len(d.page_content) for d in docs)
            print(f"   ✅ Loaded {len(docs)} document(s), {total_chars} total chars")
        except Exception as e:
            print(f"   ⚠️ Error loading {file}: {e}")

    if not documents:
        print("\n❌ No documents were loaded. Please check your files.")
        return

    # Split into chunks
    print(f"\n✂️ Splitting {len(documents)} document(s) into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP
    )
    chunks = text_splitter.split_documents(documents)
    print(f"   Total chunks created: {len(chunks)}")

    # Create embeddings
    print("\n🧠 Initializing embedding model (all-MiniLM-L6-v2)...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # Remove old DB to avoid duplicates
    if os.path.exists(DB_DIR):
        import shutil

        shutil.rmtree(DB_DIR)
        print("🗑️ Cleared old database.")

    # Build vector store
    print(f"\n💾 Creating ChromaDB in '{DB_DIR}'...")
    Chroma.from_documents(
        documents=chunks, embedding=embeddings, persist_directory=DB_DIR
    )

    print("\n✅ Ingestion complete! Database saved successfully.")
    print(f"   📊 {len(all_files)} file(s) → {len(chunks)} chunks indexed")


if __name__ == "__main__":
    ingest_documents()
