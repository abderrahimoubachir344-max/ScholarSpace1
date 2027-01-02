
from pypdf import PdfReader


def extract_pdf_text(file_field):
    file_field.open("rb")

    try:
        reader = PdfReader(file_field)
        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    finally:
        file_field.close()
