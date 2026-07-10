from services.ocr_service import extract_text_from_pdf

pdf_path = r"C:\Users\YAMINI N\Downloads\ABC Engineering Pvt.pdf"

text = extract_text_from_pdf(pdf_path)

print(text)
