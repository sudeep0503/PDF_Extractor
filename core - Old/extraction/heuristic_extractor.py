from utils.geometry import compute_center
import pytesseract
from pytesseract import Output


def extract_heuristic(img):
    data = pytesseract.image_to_data(img, output_type=Output.DICT)

    cells = []
    n = len(data["text"])

    for i in range(n):
        text = data["text"][i].strip()

        if text == "":
            continue

        x = data["left"][i]
        y = data["top"][i]
        w = data["width"][i]
        h = data["height"][i]

        bbox = [x, y, w, h]

        cells.append({
            "id": i,
            "text": text,
            "bbox": bbox,
            "center": compute_center(bbox),
            "confidence": 0.5,
            "sources": ["heuristic"]
        })

    return cells