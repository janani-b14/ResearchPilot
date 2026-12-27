
from pathlib import Path

def get_pdf_paths(data_dir="data"):
    data_dir = Path(data_dir)

    pdf_paths = list(data_dir.glob("*.pdf"))

    if not pdf_paths:
        raise FileNotFoundError("No PDF files found.")

    return pdf_paths
