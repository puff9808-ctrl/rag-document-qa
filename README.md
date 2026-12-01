# 📄 RAG Document Q&A System

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents, ask questions about their contents, and receive AI-generated answers grounded in the document with source citations.

Built using **Python, Streamlit, ChromaDB, Google Gemini API, and PyPDF**, this project demonstrates document processing, semantic retrieval, vector storage, and context-aware AI question answering.

## 🌐 Live Demo

[**Launch RAG Document Q&A Application**](https://rag-document-app-jlfkcamdxgyvgpwwubzwyf.streamlit.app/)

## ✨ Features

- **PDF Upload:** Upload PDF documents and extract their text.
- **Text Extraction:** Extract content page by page while preserving source information.
- **Text Chunking:** Divide extracted text into manageable chunks with overlapping content.
- **Vector Database:** Store document chunks using ChromaDB.
- **Semantic Search:** Retrieve relevant document sections based on user questions.
- **AI-Powered Answers:** Generate answers using Google's Gemini API.
- **Source Citations:** Associate retrieved information with original document names and page numbers.
- **Context-Grounded Responses:** Instruct Gemini to answer using retrieved context and acknowledge when information is unavailable.
- **Persistent Vector Storage:** Maintain indexed document data using ChromaDB's local persistent storage.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Web interface |
| ChromaDB | Vector storage and similarity search |
| Google Gemini API | AI answer generation |
| Google Gen AI SDK | Gemini integration |
| PyPDF | PDF text extraction |

## 🏗️ System Architecture

```text
          PDF DOCUMENT
                |
                v
        PDF Text Extraction
                |
                v
           Text Chunking
        (500 characters)
         (100 overlap)
                |
                v
         ChromaDB Storage
                |
                |
          User Question
                |
                v
        Similarity Search
                |
                v
        Retrieve Top 4 Chunks
                |
                v
       Build Context and Sources
                |
                v
         Google Gemini API
                |
                v
       Context-Based Answer
                |
                v
        Answer with Citations
```

## ⚙️ How It Works

### 1. Document Ingestion
Users upload PDF documents. PyPDF extracts text from individual pages while maintaining page information.

### 2. Text Chunking
Extracted text is divided into smaller chunks to improve retrieval.

- Chunk size: 500 characters
- Chunk overlap: 100 characters
- Page-aware processing

### 3. Vector Storage
The processed chunks are stored in a persistent ChromaDB collection along with document names and page metadata.

### 4. Semantic Retrieval
When a question is submitted, ChromaDB retrieves the four most relevant document chunks using similarity search.

### 5. Answer Generation
The retrieved chunks are passed to Google Gemini as context. The model generates an answer based on the available document information.

### 6. Source Attribution
The application retains document and page metadata to identify the sources used for answering questions.

## 📂 Project Structure

```text
rag-document-qa/
│
├── app.py              # Streamlit application
├── rag.py              # RAG pipeline and retrieval logic
├── eval.py             # Evaluation script
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
│
└── db/                 # Local ChromaDB storage
```

The `db/` directory is created locally when the application stores document embeddings. `evalset.json` must be created separately to run the evaluation script.

## 💻 Installation and Setup

### Prerequisites

- Python 3.9 or later
- Git
- Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/puff9808-ctrl/rag-document-qa.git

cd rag-document-qa
```

### 2. Create a Virtual Environment

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

**Linux / macOS:**

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local application:

```text
http://localhost:8501
```

## 🧪 Evaluation

The repository includes an evaluation script to test question-answering responses against expected keywords.

Create an `evalset.json` file:

```json
[
  {
    "q": "What is the main topic?",
    "keywords": ["topic", "information"]
  },
  {
    "q": "What are the main findings?",
    "keywords": ["findings", "results"]
  }
]
```

Run the evaluation:

```bash
python eval.py
```

The evaluation script checks whether all specified keywords appear in each generated answer and reports the resulting keyword-match percentage.

**Note:** This is a basic keyword-based evaluation, not a comprehensive measure of answer quality or retrieval accuracy.

## 🔐 Security

- Keep your Gemini API key private.
- Never commit API keys or sensitive credentials to GitHub.
- Avoid uploading confidential documents to externally hosted AI services.

## 🚀 Future Improvements

- Support for DOCX and TXT documents.
- Improved chunking and retrieval strategies.
- Hybrid search combining keyword and semantic retrieval.
- Multi-turn conversational question answering.
- Advanced RAG evaluation metrics.
- Improved document management and deletion.

## 🎯 Key Learning Outcomes

- Retrieval-Augmented Generation (RAG)
- Large Language Model integration
- PDF processing and text extraction
- Text chunking and metadata management
- Vector databases and semantic search
- Prompt engineering
- AI application development using Streamlit

## 👨‍💻 Author

**Bhukya Gowtham Naik**

[GitHub Profile](https://github.com/puff9808-ctrl)

---

⭐ If you find this project useful, consider giving the repository a star.
