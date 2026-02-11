import pytesseract
from pdf2image import convert_from_path
import fitz  # PyMuPDF
import os
from docx import Document

def extract_text(file_path):
    ext = os.path.splitext(file_path)[1].lower()

    # ---------- DOCX ----------
    if ext == ".docx":
        doc = Document(file_path)
        full_text = []
        for para in doc.paragraphs:
            full_text.append(para.text)
        return "\n".join(full_text)

    # ---------- PDF ----------
    if ext == ".pdf":
        text = ""

        # Try digital PDF extraction first (FAST)
        try:
            pdf = fitz.open(file_path)
            for page in pdf:
                text += page.get_text()
        except:
            text = ""

        # If digital extraction worked
        if len(text.strip()) > 100:
            return text

        # Else fallback to OCR (scanned PDF)
        pages = convert_from_path(file_path)
        ocr_text = ""
        for page in pages:
            ocr_text += pytesseract.image_to_string(page)

        return ocr_text

    # ---------- Fallback ----------
    return ""
