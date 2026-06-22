
import streamlit as st
from modules.rag_utils import process_text, answer_question

st.set_page_config(page_title="PlantMind AI")

st.title("🏭 PlantMind AI")
uploaded = st.file_uploader("Upload a text file", type=["txt"])

if uploaded:
    text = uploaded.read().decode("utf-8")
    process_text(text)
    st.success("Document processed")

q = st.text_input("Ask a question")
if st.button("Get Answer") and q:
    st.write(answer_question(q))
