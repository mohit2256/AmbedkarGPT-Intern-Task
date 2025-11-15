# main.py
"""
AmbedkarGPT - RAG System (Latest LangChain API)
"""

import argparse
import os

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama

# CONFIG
SPEECH_FILE = "speech.txt"
PERSIST_DIR = "chroma_db"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
TOP_K = 3


# Build and save vector DB
def build_db():
    print("Loading speech.txt ...")
    loader = TextLoader(SPEECH_FILE, encoding="utf8")
    docs = loader.load()

    print("Splitting into chunks ...")
    splitter = CharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    chunks = splitter.split_documents(docs)
    print(f" -> created {len(chunks)} chunks")

    print("Creating embeddings ...")
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)

    print("Saving Chroma DB ...")
    vect = Chroma.from_documents(chunks, embeddings, persist_directory=PERSIST_DIR)
    print("Vector DB created successfully.")

    return vect


# Load existing DB
def load_db():
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    vect = Chroma(persist_directory=PERSIST_DIR, embedding_function=embeddings)
    print("Loaded existing Chroma DB.")
    return vect


# Build prompt using retrieved documents
def build_prompt(docs, question):
    context = "\n\n".join(
        [f"[CHUNK {i+1}]\n{d.page_content}" for i, d in enumerate(docs)]
    )

    prompt = f"""
You are an AI assistant answering questions ONLY from the given CONTEXT.
If answer is not found in context, respond: "I don't know."

CONTEXT:
{context}

QUESTION:
{question}

Answer briefly:
"""
    return prompt


def main(rebuild=False):
    # Init DB
    if rebuild or not os.path.exists(PERSIST_DIR):
        vect = build_db()
    else:
        vect = load_db()

    # Init LLM
    llm = Ollama(model="mistral")
    print("Ollama LLM ready.")

    # Create retriever (latest LangChain API)
    retriever = vect.as_retriever(search_kwargs={"k": TOP_K})

    print("\nAmbedkarGPT ready. Ask anything ('exit' to quit).\n")

    while True:
        question = input("Question: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        # NEW: retriever.invoke()
        docs = retriever.invoke(question)

        print("\nRetrieved Chunks:")
        for idx, d in enumerate(docs, start=1):
            print(f" [{idx}] {d.page_content[:150].replace('\n',' ')}...")

        prompt = build_prompt(docs, question)

        # NEW: llm.invoke()
        answer = llm.invoke(prompt)

        print("\nAnswer:")
        print(answer)
        print("\n" + "-" * 60 + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rebuild", action="store_true")
    args = parser.parse_args()

    main(rebuild=args.rebuild)
