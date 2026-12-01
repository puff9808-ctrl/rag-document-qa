# 📄 RAG Document Q&A System

A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents, ask questions about their content, and receive context-based AI answers with source citations.

Built using **Python, Streamlit, ChromaDB, and Google's Gemini API**, this project demonstrates how Large Language Models (LLMs), vector databases, and semantic retrieval can work together to build an intelligent document question-answering system.

---

## 🚀 Features

- **PDF Document Upload:** Upload PDF files and extract their text for processing.
- **Text Chunking:** Divide extracted text into smaller, overlapping chunks while preserving page information.
- **Vector Database:** Store document chunks in ChromaDB for efficient similarity-based retrieval.
- **Semantic Search:** Retrieve the most relevant document sections based on user questions.
- **AI-Powered Answers:** Use Google's Gemini API to generate answers using retrieved document context.
- **Source Citations:** Include references to the original document and page numbers.
- **Context-Aware Responses:** Instruct the model to answer only from the provided context and acknowledge when information is unavailable.
- **Persistent Storage:** Maintain document embeddings using ChromaDB's local persistent storage.
- **Evaluation Script:** Evaluate question-answering responses using keyword-based test cases.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web interface |
| ChromaDB | Vector database and similarity search |
| Google Gemini API | AI-powered answer generation |
| Google Gen AI SDK | Gemini API integration |
| PyPDF | PDF text extraction |

---

## 🏗️ System Architecture

The application follows a Retrieval-Augmented Generation (RAG) pipeline.

```text
             USER
               |
               v
       Upload PDF Document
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
       ChromaDB Vector Store
               |
               |
       User Enters Question
               |
               v
       Semantic Similarity Search
               |
               v
      Retrieve Top 4 Chunks
               |
               v
       Build Context + Sources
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

---

## ⚙️ How It Works

### 1. PDF Processing
Users upload PDF documents through the Streamlit interface. PyPDF extracts text from individual pages while retaining their page numbers.

### 2. Text Chunking
Extracted text is divided into smaller chunks to make document retrieval more effective.

Current configuration:

- Chunk size: 500 characters
- Chunk overlap: 100 characters
- Chunking is performed separately for each PDF page.

### 3. Vector Storage
Document chunks and their associated metadata are stored in ChromaDB.

The metadata includes:
- Original document name
- PDF page number

ChromaDB handles the default embedding and vector similarity search functionality.

### 4. Semantic Retrieval
When a user submits a question, the system searches the vector database and retrieves the four most relevant document chunks.

### 5. Answer Generation
The retrieved content is passed to Google's Gemini API as context.

The model is instructed to:
- Answer using only the retrieved context.
- Include source references in its answers.
- State when the requested information is not available in the context.

### 6. Source Citations
Retrieved document metadata is used to associate answers with their original PDF documents and page numbers.

---

## 📂 Project Structure

```text
rag-document-qa/
│
├── app.py             # Streamlit application
├── rag.py             # RAG pipeline and retrieval logic
├── eval.py            # Evaluation script
├── evalset.json       # Evaluation dataset (create separately)
├── requirements.txt   # Python dependencies
├── README.md          # Project documentation
│
└── db/                # Local ChromaDB persistent storage
```

**Note:** The `evalset.json` file and `db/` directory are runtime/local data and are not included in the current repository file listing.

---

## 💻 Installation and Setup

### Prerequisites

- Python 3.9 or later
- pip package manager
- Google Gemini API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/puff9808-ctrl/rag-document-qa.git
```

### Step 2: Navigate to the Project

```bash
cd rag-document-qa
```

### Step 3: Create a Virtual Environment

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

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Gemini API Key

Obtain an API key from Google AI Studio:

https://aistudio.google.com/apikey

**Windows PowerShell:**

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

**Linux / macOS:**

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

Replace `YOUR_API_KEY` with your actual API key.

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will start locally. Open the URL displayed in your terminal, usually:

```text
http://localhost:8501
```

---

## 🧪 Evaluation

The project includes an evaluation script (`eval.py`) to test the question-answering functionality.

### Step 1: Create an Evaluation Dataset

Create an `evalset.json` file in the project root directory.

Example:

```json
[
  {
    "q": "What is the main objective of this document?",
    "keywords": ["objective", "document"]
  },
  {
    "q": "What are the major findings?",
    "keywords": ["findings", "results"]
  }
]
```

### Step 2: Run Evaluation

```bash
python eval.py
```

### Step 3: View Results

The script checks whether all expected keywords appear in each generated answer.

Example output:

```text
PASS - What is the main objective of this document?
FAIL - What are the major findings?

Accuracy: 1/2 = 50%
```

**Note:** This is a simple keyword-based evaluation, not a comprehensive measure of RAG accuracy or answer quality.

---

## 🔐 Security and Configuration

- Keep your Gemini API key private.
- Do not upload API keys or `.env` files containing secrets to GitHub.
- Add local databases and virtual environments to `.gitignore`.
- Avoid uploading confidential documents to external AI services.

---

## 🔮 Future Improvements

Potential enhancements for future versions:

- Support for multiple document formats such as DOCX and TXT.
- Improved chunking strategies.
- Advanced embedding models.
- Hybrid search combining keyword and semantic retrieval.
- Conversation history and multi-turn question answering.
- More detailed retrieval and answer-quality evaluation.
- Improved document management and deletion functionality.
- Support for additional LLM providers.

---

## 🎯 Learning Outcomes

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG).
- Large Language Model integration.
- PDF text extraction and preprocessing.
- Text chunking and metadata management.
- Vector databases and semantic search.
- Prompt engineering and context-grounded generation.
- AI application development using Streamlit.
- Basic evaluation of AI-generated responses.

---

## 👨‍💻 Author

**Bhukya Gowtham Naik**

- GitHub: https://github.com/puff9808-ctrl

---

⭐ If you find this project useful, consider giving the repository a star.

**License:** No license has currently been specified for this repository.
