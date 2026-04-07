def compute_center(bbox):
    x, y, w, h = bbox
    return [x + w // 2, y + h // 2]