"""
rag_chain.py — RAG Pipeline for Ad Astra School AI Assistant
--------------------------------------------------------------
Provides:
  - get_rag_response(query, category_filter) : returns answer + source docs
"""

import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env file
load_dotenv(override=True)

# Configuration — use absolute paths
DB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "db")


def format_docs(docs):
    """Helper function to format retrieved documents into a single string."""
    return "\n\n".join(doc.page_content for doc in docs)


def _build_components(api_key: str = None):
    """
    Internal: initialise embeddings, vectorstore, retriever, and LLM once.
    Returns (vectorstore, retriever, llm).
    """
    # 1. Embeddings (same model used in ingest.py)
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # 2. Load Chroma vector DB
    if not os.path.exists(DB_DIR):
        raise FileNotFoundError(
            f"Database directory '{DB_DIR}' not found. Please run ingest.py first."
        )
    vectorstore = Chroma(persist_directory=DB_DIR, embedding_function=embeddings)

    # 3. Retriever
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

    # 4. Gemini LLM
    if not api_key:
        api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found. Please add it to the .env file.")

    llm = ChatGoogleGenerativeAI(
        model="gemini-pro",
        google_api_key=api_key,
        temperature=0.3,
    )

    return vectorstore, retriever, llm


def get_rag_response(query: str, category_filter: str = "All Categories", api_key: str = None):
    """
    High-level API used by the Streamlit UI.

    Parameters
    ----------
    query : str
        The user's question.
    category_filter : str
        Optional category filter (e.g. "Student Records", "Fee Structure").
        "All Categories" = no filter.
    api_key : str
        Optional Gemini API key from UI

    Returns
    -------
    dict  {"answer": str, "sources": list[dict]}
        answer  — the LLM-generated response (markdown string)
        sources — list of {"content": str, "source": str} for retrieved chunks
    """
    vectorstore, _, llm = _build_components(api_key)

    # ----- Build search query with optional category hint -------------------
    search_query = query
    if category_filter and category_filter != "All Categories":
        search_query = f"{category_filter}: {query}"

    # Retrieve relevant docs
    docs = vectorstore.similarity_search(search_query, k=5)
    context = format_docs(docs)

    # ----- Prompt --------------------------------------------------------
    prompt = ChatPromptTemplate.from_template(
        """You are **Ad Astra School AI Assistant** 🏫, a helpful and knowledgeable school information system.

You have access to the school's database containing student records, fee structures, exam schedules, school rules, timetables, and other school information.

Use the following retrieved context to answer the question accurately.
If the answer is found in the context, provide precise information.
If the answer is not in the context, politely say you don't have that specific information and suggest the user contact the school administration.

Follow these rules:
1. Provide **accurate, precise** answers based on the school data.
2. Use **markdown** formatting: tables, bullet points, numbered lists, bold text.
3. When showing student data, format it neatly in tables when appropriate.
4. Be professional, friendly, and helpful — you represent Ad Astra School.
5. For numerical queries (averages, totals, comparisons), show calculations clearly.
6. Respect student privacy — provide information as an authorized school system would.

Context from school database:
{context}

User's question: {question}

Your helpful answer:"""
    )

    chain = prompt | llm | StrOutputParser()
    answer = chain.invoke({"context": context, "question": query})

    # ----- Collect source metadata ---------------------------------------
    sources = []
    for doc in docs:
        sources.append(
            {
                "content": doc.page_content[:300]
                + ("…" if len(doc.page_content) > 300 else ""),
                "source": doc.metadata.get("source", "Unknown"),
            }
        )

    return {"answer": answer, "sources": sources}
