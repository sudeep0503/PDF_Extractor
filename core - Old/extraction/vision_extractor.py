import cv2
from utils.geometry import compute_center


def extract_vision(thresh):
    horizontal_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 1))
    vertical_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 40))

    horizontal = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, horizontal_kernel)
    vertical = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, vertical_kernel)

    table_mask = cv2.add(horizontal, vertical)

    contours, _ = cv2.findContours(table_mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    cells = []

    for i, cnt in enumerate(contours):
        x, y, w, h = cv2.boundingRect(cnt)

        if w < 20 or h < 20:
            continue

        bbox = [x, y, w, h]

        cells.append({
            "id": i,
            "text": "",
            "bbox": bbox,
            "center": compute_center(bbox),
            "confidence": 0.6,
            "sources": ["vision"]
        })

    return cells