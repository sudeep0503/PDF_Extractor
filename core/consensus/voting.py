def resolve_clusters(clusters):
    resolved = []

    for cluster in clusters:
        best_cell = None
        best_score = -1

        for cell in cluster:
            score = cell.get("confidence", 0)

            if "pdf" in cell.get("sources", []):
                score += 0.3

            if "ocr" in cell.get("sources", []):
                score += 0.2

            if score > best_score:
                best_score = score
                best_cell = cell

        resolved.append(best_cell)

    return resolved