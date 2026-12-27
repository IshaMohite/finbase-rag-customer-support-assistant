# FinBase RAG Customer Support Assistant

An AI-powered customer support assistant that answers questions from financial PDF documents using Retrieval-Augmented Generation (RAG). It uses hybrid search to retrieve relevant information and Google Gemini to generate grounded answers with source citations.

## Key Features

- PDF document ingestion and text extraction using PyMuPDF.
- Section-aware and FAQ-based text chunking.
- Text cleaning and duplicate chunk removal.
- Hybrid retrieval using BM25 and dense vector search.
- Semantic embeddings using BGE-small-en-v1.5.
- FAISS vector similarity search.
- Reciprocal Rank Fusion (RRF) for combining retrieval results.
- Google Gemini-powered answer generation.
- Source-based answers with PDF citations.
- Conversation history support for follow-up questions.
- Abstention when information is not available in the knowledge base.
- FastAPI backend with a web-based chat interface.

## Architecture

PDF Documents
    ↓
PyMuPDF Text Extraction
    ↓
Text Cleaning and Preprocessing
    ↓
Section and FAQ-based Chunking
    ↓
Duplicate Removal
    ↓
BM25 Search + Dense Vector Search
    ↓
FAISS Similarity Search
    ↓
Reciprocal Rank Fusion
    ↓
Top 5 Relevant Chunks
    ↓
Google Gemini
    ↓
Grounded Answer + Source Citations

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| PDF Processing | PyMuPDF |
| Embeddings | BGE-small-en-v1.5 |
| Vector Search | FAISS |
| Keyword Search | BM25 |
| Retrieval Strategy | Hybrid Search, RRF |
| LLM | Google Gemini |
| Frontend | HTML, CSS, JavaScript |
| Testing | Pytest |
| Version Control | Git, GitHub |

## Project Structure

```text
finbase-rag/
│
├── app/
│   ├── main.py
│   ├── ingest.py
│   └── rag.py
│
├── data/
│   └── Financial PDF documents
│
├── eval/
│   ├── evaluate.py
│   └── questions.json
│
├── static/
│   └── Frontend files
│
├── .env.example
├── .gitignore
├── Dockerfile
├── requirements.txt
├── test_app.py
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.11
- Git
- VS Code
- Google Gemini API key

Get your Gemini API key from:
https://aistudio.google.com/

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd finbase-rag
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file:

```powershell
Copy-Item .env.example .env
```

Add your Gemini API key to `.env`:

```env
LLM_API_KEY=your_gemini_api_key
```

Never upload your `.env` file or expose your API key on GitHub.

## Run the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Open the application:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check and retrieval information |
| POST | `/api/chat` | Submit questions and receive answers |

Example request:

```json
{
  "question": "What is the FD rate for senior citizens?",
  "history": []
}
```

The chat API returns:

- Answer
- Grounded status
- Retrieval score
- Source documents and citations

## Evaluation Results

The project was evaluated using 18 test questions:

- 15 answerable questions
- 3 unanswerable questions

### Retrieval Performance

| Retrieval Mode | Hit@5 | MRR | Document Precision@5 |
|---|---:|---:|---:|
| BM25 | 1.00 | 1.00 | 0.87 |
| Dense | 1.00 | 0.97 | 0.84 |
| Hybrid | 1.00 | 1.00 | 0.91 |

### Answer Evaluation - Hybrid Retrieval

| Metric | Result |
|---|---:|
| Answer Correctness | 100% |
| Citation Accuracy | 100% |
| Numeric Grounding | 93% |
| Correct Abstention | 100% |

These results are based on the current 18-question evaluation dataset. Correctness is measured using keyword matching, while numeric grounding uses a basic number-presence check. Larger test datasets and manual validation are needed for a stronger assessment.

### Run Evaluation

```powershell
python -m eval.evaluate
```

To compare retrieval modes:

```powershell
$env:RETRIEVAL = "bm25"
python -m eval.evaluate

$env:RETRIEVAL = "dense"
python -m eval.evaluate

$env:RETRIEVAL = "hybrid"
python -m eval.evaluate
```

### Run Tests

```powershell
pytest -q
```

## Important Data Processing Observations

During document analysis, several data quality issues were identified:

- Repeated FAQs with different generated identifiers.
- Near-duplicate filler sections.
- Missing sections referenced in some tables of contents.
- Inconsistent section references in loan FAQs.
- Different payment reversal timelines for different transaction types.
- Differences between metro and non-metro ATM withdrawal limits.
- PDF extraction issues involving the Indian Rupee symbol.

These observations influenced the document cleaning, chunking, deduplication and grounding strategy.

## Future Improvements

- Add a cross-encoder reranking stage.
- Improve table-aware PDF extraction.
- Implement response streaming.
- Add caching for frequently asked questions.
- Add API rate limiting.
- Improve the frontend with React.
- Expand the evaluation dataset with more paraphrased and multi-document questions.

## Learning Outcomes

Through this project, I explored:

- Retrieval-Augmented Generation (RAG).
- PDF processing and text preprocessing.
- Text embeddings and semantic search.
- BM25 and dense retrieval.
- Hybrid search and Reciprocal Rank Fusion.
- Vector databases and FAISS.
- LLM integration using Google Gemini.
- Prompt engineering and grounded generation.
- Evaluation of retrieval and answer quality.
- Building APIs using FastAPI.

---

**Project:** FinBase RAG Customer Support Assistant

**Domain:** Generative AI | RAG | NLP | Information Retrieval
