import fitz
import numpy as np


def load_pdf_pages(file_path, page):
    doc = fitz.open(file_path)
    pages = []

    if page == "All":
        indices = range(len(doc))
    else:
        indices = [page - 1]

    for i in indices:
        p = doc[i]

        pix = p.get_pixmap()
        img = np.frombuffer(pix.samples, dtype=np.uint8)

        if pix.n == 4:
            img = img.reshape(pix.height, pix.width, 4)[:, :, :3]
        else:
            img = img.reshape(pix.height, pix.width, pix.n)

        pages.append({
            "page_num": i + 1,
            "image": img
        })

    return pages