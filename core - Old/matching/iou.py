def compute_iou(a, b):
    xA = max(a[0], b[0])
    yA = max(a[1], b[1])
    xB = min(a[0] + a[2], b[0] + b[2])
    yB = min(a[1] + a[3], b[1] + b[3])

    inter_w = max(0, xB - xA)
    inter_h = max(0, yB - yA)
    inter_area = inter_w * inter_h

    areaA = a[2] * a[3]
    areaB = b[2] * b[3]

    union = areaA + areaB - inter_area

    if union == 0:
        return 0

    return inter_area / union