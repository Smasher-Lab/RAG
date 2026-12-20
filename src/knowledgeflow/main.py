import pymupdf
from fastapi import FastAPI, UploadFile, File, HTTPException

app = FastAPI()

def extract_text(pdf_bytes):
    try:
        extracted_text = []

        with pymupdf.open(stream=pdf_bytes, filetype="pdf") as doc:
            for page in doc:
                extracted_text.append(page.get_text())

        result = "\n".join(extracted_text)

        if not result.strip():
            raise ValueError("PDF contains no extractable text")

        return result

    except pymupdf.FileDataError:
        raise ValueError("Invalid or corrupted PDF")


@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    pdf_bytes = await file.read()

    try:
        text = extract_text(pdf_bytes)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    return {
        "filename": file.filename,
        "extracted_text": text
    }