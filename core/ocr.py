import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
import numpy as np


def run_ocr(img):

    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)

    boxes = []

    for i in range(len(data["text"])):
        text = data["text"][i].strip()
        if text == "":
            continue

        x = data["left"][i]
        y = data["top"][i]
        w = data["width"][i]
        h = data["height"][i]

        boxes.append({
            "text": text,
            "bbox": [x, y, w, h],
            "center": [x + w/2, y + h/2],
            "confidence": float(data["conf"][i]) / 100,
            "source": "ocr"
        })

    return boxes