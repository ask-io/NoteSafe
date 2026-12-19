from app.services.text_extractor import extract_pdf_text

file_path = "data/uploads/test1.pdf"

pages = extract_pdf_text(file_path)

for page in pages:
    print(f"\n--- Page {page['page_number']} ---")
    print(page["text"])