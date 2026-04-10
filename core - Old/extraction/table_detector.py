import cv2


def detect_table_regions(thresh):
    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    regions = []

    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)

        # filter noise
        if w > 200 and h > 100:
            regions.append((x, y, w, h))

    return regions