import fitz
import pytesseract
from PIL import Image


def extract_text_from_pdf(pdf_path):
    """
    Extract text from all pages of a PDF using Tesseract OCR.
    """

    document = fitz.open(pdf_path)
    extracted_text = ""

    for page in document:
        # Convert page to image
        pix = page.get_pixmap(dpi=300)

        img = Image.frombytes(
            "RGB",
            (pix.width, pix.height),
            pix.samples
        )

        # OCR
        text = pytesseract.image_to_string(img)

        extracted_text += text + "\n"

    return extracted_text
