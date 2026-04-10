from core.structure import build_structure


def extract_region_table(img, ocr_boxes, region):

    x, y, w, h = region

    boxes = [
        b for b in ocr_boxes
        if x <= b['bbox'][0] <= x + w and
           y <= b['bbox'][1] <= y + h
    ]

    if len(boxes) < 5:
        return None

    table = build_structure(boxes)

    return table