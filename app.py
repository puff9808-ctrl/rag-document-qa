import streamlit as st
from rag import ingest, answer

st.title("📄 Document Q&A")
for f in st.file_uploader("Upload PDFs", type="pdf", accept_multiple_files=True):
    st.caption(f"{f.name}: {ingest(f, f.name)} chunks indexed")

q = st.text_input("Ask a question")
if q:
    with st.spinner("Thinking..."):
        text, metas = answer(q)
    st.write(text)
    st.caption("Sources: " + ", ".join(f"{m['source']} p.{m['page']}" for m in metas))
