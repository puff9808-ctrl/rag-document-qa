import time
import chromadb
from google import genai
from google.genai import types
from pypdf import PdfReader

MODELS = ["gemini-3.8-flash", "gemini-3.1-flash-lite"]  # tried in order; check aistudio.google.com if 404
col = chromadb.PersistentClient(path="db").get_or_create_collection("docs")
llm = genai.Client()  # reads GEMINI_API_KEY


def chunk(text, size=500, overlap=100):
    step = size - overlap
    return [text[i:i + size] for i in range(0, len(text), step) if text[i:i + size].strip()]


def ingest(file, name):
    ids, docs, metas = [], [], []
    for p, page in enumerate(PdfReader(file).pages, 1):
        for j, c in enumerate(chunk(page.extract_text() or "")):
            ids.append(f"{name}-{p}-{j}")
            docs.append(c)
            metas.append({"source": name, "page": p})
    if docs:
        col.upsert(ids=ids, documents=docs, metadatas=metas)
    return len(docs)


def answer(question, k=4):
    r = col.query(query_texts=[question], n_results=k)
    docs, metas = r["documents"][0], r["metadatas"][0]
    ctx = "\n\n".join(f"[{i+1}] ({m['source']} p.{m['page']})\n{d}"
                      for i, (d, m) in enumerate(zip(docs, metas)))
    cfg = types.GenerateContentConfig(
        system_instruction="Answer only from the context. Cite sources like [1]. "
                           "If the answer isn't in the context, say you don't know.",
        max_output_tokens=2000,
    )
    prompt = f"Context:\n{ctx}\n\nQuestion: {question}"
    msg = None
    for model in MODELS:
        for attempt in range(3):  # retry on 503 overload, then fall back to next model
            try:
                msg = llm.models.generate_content(model=model, contents=prompt, config=cfg)
                break
            except Exception as e:
                if "503" in str(e) or "429" in str(e):
                    time.sleep(2 ** attempt)
                else:
                    raise
        if msg:
            break
    if msg is None:
        return "Gemini is overloaded right now. Please try again in a minute.", metas
    return msg.text, metas
