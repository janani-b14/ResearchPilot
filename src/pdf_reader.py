
from pypdf import PdfReader
from src.text_cleaner import clean_text


def extract_pages(pdf_path):
    reader = PdfReader(pdf_path)
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        text = clean_text(text)

        pages.append({
            "page": page_number,
            "text": text
        })

    return pages
