def cluster_columns(cells, threshold=40):
    xs = sorted([c["center"][0] for c in cells])

    clusters = []

    for x in xs:
        placed = False

        for cluster in clusters:
            if abs(cluster["mean"] - x) <= threshold:
                cluster["values"].append(x)
                cluster["mean"] = sum(cluster["values"]) / len(cluster["values"])
                placed = True
                break

        if not placed:
            clusters.append({"mean": x, "values": [x]})

    return [c["mean"] for c in clusters]