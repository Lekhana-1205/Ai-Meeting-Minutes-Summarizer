import streamlit as st
from PyPDF2 import PdfReader
from docx import Document
from reportlab.pdfgen import canvas
import tempfile

st.set_page_config(page_title="AI Meeting Minutes Summarizer")

st.title("AI Meeting Minutes Summarizer")

# -----------------------------
# Function to generate summary
# -----------------------------
def generate_summary(text):
    sentences = text.split('.')

    if len(sentences) <= 2:
        return text

    return '. '.join(sentences[:2])

    return result[0]['summary_text']
# -----------------------------
# Section 1
# -----------------------------
st.header("Enter Meeting Notes")

meeting_notes = st.text_area(
    "Paste meeting notes here...",
    height=250
)

# -----------------------------
# Bonus 1 - Upload PDF
# -----------------------------
pdf_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if pdf_file:
    pdf_reader = PdfReader(pdf_file)
    meeting_notes = ""

    for page in pdf_reader.pages:
        meeting_notes += page.extract_text()

    st.success("PDF Uploaded Successfully")

# -----------------------------
# Bonus 2 - Upload DOCX
# -----------------------------
docx_file = st.file_uploader(
    "Upload DOCX",
    type=["docx"]
)

if docx_file:
    doc = Document(docx_file)
    meeting_notes = ""

    for para in doc.paragraphs:
        meeting_notes += para.text + "\n"

    st.success("DOCX Uploaded Successfully")

# -----------------------------
# Section 2
# -----------------------------
st.header("Generate Summary")

if st.button("Generate Summary"):

    summary = generate_summary(meeting_notes)

    # -------------------------
    # Section 3
    # -------------------------
    st.header("AI Generated Summary")

    st.write(summary)

    # -------------------------
    # Section 4
    # -------------------------
    original_words = len(meeting_notes.split())
    summary_words = len(summary.split())

    compression_ratio = (
        (original_words - summary_words)
        / original_words
    ) * 100 if original_words > 0 else 0

    st.header("Statistics")

    st.write(f"Original Words: {original_words}")
    st.write(f"Summary Words: {summary_words}")
    st.write(f"Compression Ratio: {compression_ratio:.2f}%")

    # -------------------------
    # Bonus 3
    # -------------------------
    pdf_path = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ).name

    c = canvas.Canvas(pdf_path)
    c.drawString(100, 750, "AI Generated Summary")
    c.drawString(100, 720, summary)
    c.save()

    with open(pdf_path, "rb") as f:
        st.download_button(
            label="Download Summary as PDF",
            data=f,
            file_name="summary.pdf",
            mime="application/pdf"
        )