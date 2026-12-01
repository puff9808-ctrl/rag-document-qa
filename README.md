# Document Q&A (RAG)
Upload PDFs, ask questions, get cited answers.

**Stack:** Python, ChromaDB (embeddings + vector search), Gemini API (free tier), Streamlit

## Run
    pip install -r requirements.txt
    export GEMINI_API_KEY=your_key
    streamlit run app.py

## Evaluate
Add Q&A pairs to `evalset.json`, then `python eval.py`.

## How it works
PDF → page-aware chunks (800 chars, 150 overlap) → Chroma embeddings → top-4 retrieval → Gemini answers with citations.
