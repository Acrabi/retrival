import io
import os

import dotenv
import streamlit as st
from google import genai
from pypdf import PdfReader

st.set_page_config(page_title="PDF and stuff", page_icon="cat", layout="centered")
st.title("PDF and stuff")
st.caption("This is a simple website that allows you to upload a PDF file and ask questions about it.")


def get_api_key() -> str | None:
    dotenv.load_dotenv("api.env")
    key = os.getenv("Gemini_API_KEY")
    if key:
        return key

    try:
        key = st.secrets["Gemini_API_KEY"]
        return key
    except Exception:
        return None


def extract_text(uploaded_file) -> str:
    name = uploaded_file.name.lower()
    data = uploaded_file.getvalue()
    if name.endswith(".pdf"):
        pdf_reader = PdfReader(io.BytesIO(data))
        return "\n\n".join((page.extract_text() or "") for page in pdf_reader.pages).strip()
    return data.decode("utf-8", errors="replace").strip()


api_key = get_api_key()
if not api_key:
    st.error("Missing gemini api key")
    st.stop()

client = genai.Client(api_key=api_key)

uploaded_file = st.file_uploader("Upload a pdf", type=["pdf", "txt"])
question = st.text_input("ask a question ")

if st.button("ask", type="primary"):
    if not uploaded_file:
        st.warning("Upload a file first.")
    elif not question.strip():
        st.warning("Type a question first.")
    else:
        with st.spinner("Reading notes and generating answer..."):
            pdf_text = extract_text(uploaded_file)
            if not pdf_text:
                st.error("Failed to extract text from the uploaded file.")
            else:
                prompt = (
                    "Answer the question using ONLY the notes below. "
                    "If the answer is not in the notes, say you don't know.\n\n"
                    f"Notes:\n{pdf_text}\n\n"
                    f"Question:\n{question.strip()}"
                )
                response = client.models.generate_content(
                    model="models/gemma-4-31b-it",
                    contents=prompt,
                )
                st.markdown("### answer")
                st.write(response.text)