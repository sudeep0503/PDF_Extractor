import fitz


def is_digital_pdf(pdf_path, page_no):

    doc = fitz.open(pdf_path)
    page = doc[page_no]

    text = page.get_text().strip()

    doc.close()

    # If meaningful text exists → digital
    return len(text) > 50