import io
import os
import docx
from fpdf import FPDF
from langdetect import detect, DetectorFactory

# To ensure consistent language detection results
DetectorFactory.seed = 0

class TextUtils:
    @staticmethod
    def get_word_count(text: str) -> int:
        """Returns the total number of words in the text."""
        if not text:
            return 0
        return len(text.split())

    @staticmethod
    def get_char_count(text: str) -> int:
        """Returns the total number of characters in the text (including spaces)."""
        if not text:
            return 0
        return len(text)

    @staticmethod
    def detect_language(text: str) -> str:
        """Detects the primary language of the text."""
        try:
            if not text.strip():
                return "Unknown"
            lang_code = detect(text)
            return lang_code
        except Exception:
            return "Unknown"

class Exporter:
    @staticmethod
    def export_to_txt(text: str) -> bytes:
        """Exports text to a TXT byte stream."""
        return text.encode('utf-8')

    @staticmethod
    def export_to_pdf(text: str) -> bytes:
        """Exports text to a PDF byte stream."""
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        # Encode to latin-1 and ignore characters that cannot be encoded to avoid FPDF errors
        clean_text = text.encode('latin-1', 'replace').decode('latin-1')
        pdf.multi_cell(0, 10, clean_text)
        # FPDF normally outputs to a file, but we can capture the output as bytes
        return pdf.output(dest="S").encode('latin-1')

    @staticmethod
    def export_to_docx(text: str) -> bytes:
        """Exports text to a DOCX byte stream."""
        doc = docx.Document()
        doc.add_paragraph(text)
        file_stream = io.BytesIO()
        doc.save(file_stream)
        file_stream.seek(0)
        return file_stream.getvalue()
