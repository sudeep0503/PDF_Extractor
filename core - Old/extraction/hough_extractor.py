import cv2
import numpy as np
from utils.geometry import compute_center


def extract_hough(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)

    lines = cv2.HoughLinesP(
        edges,
        rho=1,
        theta=np.pi / 180,
        threshold=100,
        minLineLength=50,
        maxLineGap=10
    )

    cells = []

    if lines is None:
        return cells

    for i, line in enumerate(lines):
        x1, y1, x2, y2 = line[0]

        x = min(x1, x2)
        y = min(y1, y2)
        w = abs(x2 - x1)
        h = abs(y2 - y1)

        bbox = [x, y, max(w, 5), max(h, 5)]

        cells.append({
            "id": i,
            "text": "",
            "bbox": bbox,
            "center": compute_center(bbox),
            "confidence": 0.5,
            "sources": ["hough"]
        })

    return cells