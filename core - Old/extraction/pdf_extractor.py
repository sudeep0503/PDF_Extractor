import pdfplumber
from utils.geometry import compute_center


def extract_pdf_text(file_path, page_num):
    cells = []

    with pdfplumber.open(file_path) as pdf:
        page = pdf.pages[page_num - 1]

        words = page.extract_words()

        for i, w in enumerate(words):
            x = int(w["x0"])
            y = int(w["top"])
            w_ = int(w["x1"] - w["x0"])
            h_ = int(w["bottom"] - w["top"])

            bbox = [x, y, w_, h_]

            cells.append({
                "id": i,
                "text": w["text"],
                "bbox": bbox,
                "center": compute_center(bbox),
                "confidence": 0.9,
                "sources": ["pdf"]
            })

    return cells