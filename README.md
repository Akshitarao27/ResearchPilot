
# 🔬 ResearchPilot – Agentic Research Intelligence Platform

ResearchPilot is an AI-powered research assistant designed to help users explore, analyze, and retrieve information from research documents. It combines Retrieval-Augmented Generation (RAG), hybrid search, reranking, and contextual answer generation to provide relevant answers grounded in uploaded documents.

## 🎥 Project Demo

[![Watch ResearchPilot Demo](https://img.youtube.com/vi/zsLuV_hjOhs/0.jpg)](https://youtu.be/zsLuV_hjOhs)

▶ [Watch the full demo on YouTube](https://youtu.be/zsLuV_hjOhs)

## 📸 Application Preview

<img width="1470" height="834" alt="Screenshot 2026-11-30 at 9 20 19 PM" src="https://github.com/user-attachments/assets/49f07dd0-886a-4d66-ba02-16b65a998251" />

<img width="1468" height="840" alt="Screenshot 2026-11-30 at 9 20 32 PM" src="https://github.com/user-attachments/assets/884eeaf6-8987-45b1-8f38-4e50c96afde5" />

<img width="1467" height="828" alt="Screenshot 2026-11-30 at 9 22 05 PM" src="https://github.com/user-attachments/assets/a70118bd-82e0-4a1d-941b-0fc981e436d2" />

<img width="1470" height="840" alt="Screenshot 2026-11-30 at 9 22 14 PM" src="https://github.com/user-attachments/assets/4b8ca696-ecb1-4bb7-bc9f-bd522b6106a4" />

<img width="1470" height="845" alt="Screenshot 2026-11-30 at 9 23 10 PM" src="https://github.com/user-attachments/assets/008e234b-47aa-43a8-8821-36602f0f3c3c" />

<img width="1470" height="838" alt="Screenshot 2026-11-30 at 9 23 18 PM" src="https://github.com/user-attachments/assets/0ea17e84-92c7-442a-9f38-45120815f152" />



## 🚀 Features

- **PDF Document Upload:** Upload and process research documents.
- **Semantic Search:** Retrieve relevant information using vector embeddings.
- **BM25 Search:** Retrieve documents based on keyword relevance.
- **Hybrid Retrieval:** Combine semantic and keyword search using Reciprocal Rank Fusion (RRF).
- **Cross-Encoder Reranking:** Improve the relevance of retrieved results.
- **Query Rewriting:** Refine queries to improve retrieval.
- **Query Decomposition:** Break complex questions into smaller sub-queries.
- **Relevance Grading:** Evaluate retrieved documents for relevance.
- **Self-Corrective RAG:** Retry and refine retrieval when the retrieved context is insufficient.
- **Context Building:** Organize retrieved information for answer generation.
- **Citation Generation:** Provide source references supporting generated answers.
- **Chat History:** Maintain research conversations and follow-up questions.
- **Persistent Document Storage:** Store document embeddings using ChromaDB.

## 🧠 RAG Pipeline

ResearchPilot follows a multi-stage retrieval and generation pipeline:

1. User uploads a PDF document.
2. The document is extracted and divided into chunks.
3. Chunks are converted into embeddings.
4. Embeddings are stored in ChromaDB.
5. A user submits a research query.
6. Query processing and rewriting improve the search query.
7. Hybrid retrieval combines Vector Search and BM25.
8. Reciprocal Rank Fusion combines retrieval results.
9. Cross-Encoder reranking reorders retrieved documents.
10. Relevance grading evaluates the retrieved context.
11. Additional retrieval or query refinement may be performed when needed.
12. Context is assembled and passed to the LLM.
13. The model generates an answer with citations.

## 🏗️ Architecture

User Query
   ↓
Query Processing
   ↓
Query Rewriting / Decomposition
   ↓
┌────────────────────┬────────────────────┐
│   Vector Search    │     BM25 Search    │
└────────────────────┴────────────────────┘
            ↓
   Reciprocal Rank Fusion
            ↓
     Cross-Encoder Reranking
            ↓
      Relevance Grading
            ↓
   Self-Corrective Retrieval
            ↓
       Context Building
            ↓
       LLM Answer Generation
            ↓
      Citation Generation

## 🛠️ Tech Stack

### Frontend
- React
- Vite
- Tailwind CSS
- JavaScript

### Backend
- Python
- FastAPI

### AI & Retrieval
- Retrieval-Augmented Generation (RAG)
- LangChain
- LangGraph
- Sentence Transformers
- Cross-Encoder Reranking
- BM25
- Reciprocal Rank Fusion (RRF)

### Vector Database
- ChromaDB

### LLM
- Gemini 2.5 Flash through an OpenAI-compatible API provider

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Akshitarao27/ResearchPilot.git
cd ResearchPilot
```

### 2. Backend Setup

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the backend directory.

Configure the required API credentials and model settings according to the backend configuration.

**Never commit your API keys or `.env` file to GitHub.**

### 4. Run the Backend

```bash
uvicorn main:app --reload
```

### 5. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the frontend URL displayed in your terminal.

## 📂 Project Structure

```text
ResearchPilot/
├── backend/
│   ├── app/
│   ├── data/
│   ├── tests/
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
├── .gitignore
└── README.md
```

## 🔮 Future Improvements

- Advanced multi-agent research workflows
- Improved document understanding
- Research paper comparison
- Structured research report generation
- Enhanced citation verification
- More advanced LangGraph workflows

## 👩‍💻 Developer

**Akshita Rao**

B.Tech – Computer Science & Engineering (Artificial Intelligence)

GitHub: [Akshitarao27](https://github.com/Akshitarao27)

---

⭐ If you find this project interesting, feel free to explore the repository!
<img width="1470" height="834" alt="Screenshot 2026-11-30 at 9 20 19 PM" src="https://github.com/user-attachments/assets/c9cf1be0-787e-47bf-be78-6b7b73386ab6" />
