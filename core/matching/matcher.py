from core.matching.iou import compute_iou


def cluster_cells(cells):
    clusters = []

    for cell in cells:
        matched = False

        for cluster in clusters:
            for c in cluster:
                if compute_iou(cell["bbox"], c["bbox"]) >= 0.7:
                    cluster.append(cell)
                    matched = True
                    break
            if matched:
                break

        if not matched:
            clusters.append([cell])

    return clusters