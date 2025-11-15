<<<<<<< HEAD
AmbedkarGPT – RAG Based Q&A System

A Retrieval-Augmented-Generation (RAG) project built as part of the AI Internship Assignment.

📌 Project Description

AmbedkarGPT is a simple command-line AI assistant that answers questions based on an excerpt from Dr. B.R. Ambedkar’s "Annihilation of Caste" using a RAG (Retrieval-Augmented Generation) pipeline.

This project uses:

LangChain (latest modules)3
ChromaDB (vector database)
SentenceTransformers embeddings
Ollama (Mistral model) for local LLM inference
The system loads the provided speech, splits it into chunks, stores them in a vector database, retrieves relevant chunks, and generates answers using a local LLM.

🧠 Tech Stack
Component	Technology
Programming Language	Python 3.10+
RAG Framework	LangChain
Embeddings	sentence-transformers (MiniLM-L6-v2)
Vector Database	ChromaDB
Local LLM	Ollama – Mistral 7B
Interface	Command-Line (CLI)


📂 Project Structure

AmbedkarGPT/
│── main.py
│── speech.txt
│── requirements.txt
│── README.md
│── chroma_db/           (auto-generated)
└── venv/                (virtual environment)


⚙️ Installation & Setup
1️⃣ Clone or download the project
git clone <your_repo_link>
cd AmbedkarGPT


2️⃣ Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Install Ollama

Download for Windows:
https://ollama.com/download/windows

Pull the required model:

ollama pull mistral


Check:

ollama run mistral --prompt "Hello"

🚀 Run the RAG System
Initial run (builds vector DB)
python main.py --rebuild

Normal run
python main.py

🧪 Usage Example
AmbedkarGPT ready. Ask anything ('exit' to quit).

Question: Why does Ambedkar criticize Hinduism?

Retrieved Chunks:
[1] The Hindus criticise the Mahomedans ...
[2] If you ask me what is the cause ...
[3] We must destroy the caste system ...

Answer:
Ambedkar criticizes Hinduism because he believes it promotes inequality,
sanctions the caste system, and denies dignity to marginalized groups.

🛠 How the RAG Pipeline Works

Load Document
Loads speech.txt

Split into Chunks
Uses CharacterTextSplitter (500 chars, 50 overlap)

Embed Chunks
Using sentence-transformers/all-MiniLM-L6-v2

Store in ChromaDB
Creates a persisted vector store (chroma_db/)

Retrieve Relevant Chunks
Using semantic vector similarity search

Generate Answer
Using Mistral model via Ollama (llm.invoke())

📜 Assignment Requirements Covered

✔ Uses LangChain & ChromaDB
✔ Implements Embeddings
✔ Uses local LLM (Mistral via Ollama)
✔ Persistent vector DB
✔ CLI-based Q&A
✔ Reproducible environment (requirements.txt)
✔ Clean and readable code

👨‍💻 Author

Mohit Kushwaha
AI Intern Candidate
Project: AmbedkarGPT-Intern-Task
=======
# AmbedkarGPT-Intern-Task
RAG-based Q&amp;A system built using LangChain, ChromaDB, and Ollama (Internship Assignment)
>>>>>>> 0c49c4a9ac5f4e3e5113ec6af14104e5f585f890
