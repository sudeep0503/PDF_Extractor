import fitz
import numpy as np


def load_pdf_pages(file_path, page):
    doc = fitz.open(file_path)
    pages = []

    indices = range(len(doc)) if page == "All" else [page - 1]

    for i in indices:
        p = doc[i]
        pix = p.get_pixmap()
        img = np.frombuffer(pix.samples, dtype=np.uint8)
        img = img.reshape(pix.height, pix.width, pix.n)

        pages.append({
            "page_num": i + 1,
            "image": img
        })

    return pages