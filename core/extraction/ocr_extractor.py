import pytesseract
from pytesseract import Output
from utils.geometry import compute_center


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_ocr(img):
    # data = pytesseract.image_to_data(img, output_type=Output.DICT)
    custom_config = r'--oem 3 --psm 4'

    data = pytesseract.image_to_data(
        img,
        output_type=Output.DICT,
        config=custom_config
    )

    cells = []

    n = len(data["text"])

    for i in range(n):
        text = data["text"][i].strip()
        conf = float(data["conf"][i])

        if text == "" or conf < 40:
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
            "confidence": conf / 100,
            "sources": ["ocr"]
        })

    return cells