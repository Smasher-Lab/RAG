import pymupdf
from pathlib import Path

def extract_text(pdf_path):
    extracted_text = []

    with pymupdf.open(pdf_path) as doc:
        for page in doc:
            extracted_text.append(page.get_text())

    return "\n".join(extracted_text)


pdf_path = Path(__file__).parent / "CSML_Project_review_2.pdf"

text = extract_text(pdf_path)
print(text)