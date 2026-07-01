import fitz  # PyMuPDF
import pdfplumber
from docx import Document


def extract_text(file):
    """
    Extract text from PDF or DOCX.
    Returns extracted text as a string.
    """

    filename = file.filename.lower()

    # ---------------- PDF ----------------
    if filename.endswith(".pdf"):

        text = ""

        # Try pdfplumber
        try:
            file.seek(0)

            with pdfplumber.open(file) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"

        except Exception:
            pass

        # Fallback to PyMuPDF
        if not text.strip():
            try:
                file.seek(0)

                pdf = fitz.open(stream=file.read(), filetype="pdf")

                for page in pdf:
                    text += page.get_text()

            except Exception:
                pass

        return text

    # ---------------- DOCX ----------------

    elif filename.endswith(".docx"):

        file.seek(0)

        doc = Document(file)

        return "\n".join(p.text for p in doc.paragraphs)

    return ""