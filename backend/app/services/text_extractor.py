import pymupdf

def extract_pdf_text(file_path):
    pages = []

    try:
        with pymupdf.open(file_path) as document:
            for page_number, page in enumerate(document, start=1):
                text = page.get_text().strip()

                pages.append({
                    "page_number": page_number,
                    "text": text,
                    "has_text": bool(text)
                })

    except Exception as error:
        raise ValueError(f"Could not extract PDF text: {error}")

    return pages