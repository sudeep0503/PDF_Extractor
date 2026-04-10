import cv2
import numpy as np


def detect_lines(thresh):
    h_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40,1))
    v_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1,40))

    h = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, h_kernel)
    v = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, v_kernel)

    return h, v


def cluster_by_y_gaps(boxes, gap_threshold=40):
    boxes = sorted(boxes, key=lambda b: b['center'][1])

    clusters = []
    current = []

    for b in boxes:
        if not current:
            current.append(b)
            continue

        prev = current[-1]

        if abs(b['center'][1] - prev['center'][1]) > gap_threshold:
            clusters.append(current)
            current = []

        current.append(b)

    if current:
        clusters.append(current)

    return clusters


def bounding_box(cluster):
    xs = [b['bbox'][0] for b in cluster]
    ys = [b['bbox'][1] for b in cluster]
    ws = [b['bbox'][2] for b in cluster]
    hs = [b['bbox'][3] for b in cluster]

    x_min = min(xs)
    y_min = min(ys)
    x_max = max([x+w for x,w in zip(xs, ws)])
    y_max = max([y+h for y,h in zip(ys, hs)])

    return [x_min, y_min, x_max-x_min, y_max-y_min]


def alignment_score(cluster):

    xs = [b['center'][0] for b in cluster]
    ys = [b['center'][1] for b in cluster]

    x_var = np.std(xs)
    y_var = np.std(ys)

    # low variance in x or y → alignment
    return (1 / (x_var + 1)) + (1 / (y_var + 1))


def row_consistency(cluster):

    ys = sorted([b['center'][1] for b in cluster])

    gaps = [ys[i+1] - ys[i] for i in range(len(ys)-1)]

    if not gaps:
        return 0

    return 1 / (np.std(gaps) + 1)


def line_density(region, h_lines, v_lines):

    x, y, w, h = region

    roi_h = h_lines[y:y+h, x:x+w]
    roi_v = v_lines[y:y+h, x:x+w]

    pixels = np.sum(roi_h > 0) + np.sum(roi_v > 0)

    return pixels / (w * h + 1)


def is_table_region(cluster, region, h_lines, v_lines):

    if len(cluster) < 8:
        return False

    align = alignment_score(cluster)
    consistency = row_consistency(cluster)
    line_score = line_density(region, h_lines, v_lines)

    score = (0.4 * align) + (0.4 * consistency) + (0.2 * line_score)

    return score > 0.02  # tuned threshold


def detect_tables(img, thresh, ocr_boxes):

    h, v = detect_lines(thresh)

    clusters = cluster_by_y_gaps(ocr_boxes)

    regions = []

    for cluster in clusters:

        bbox = bounding_box(cluster)

        if is_table_region(cluster, bbox, h, v):
            regions.append(bbox)

    return regions