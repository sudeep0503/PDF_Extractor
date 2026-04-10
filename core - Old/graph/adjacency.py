def is_horizontal_neighbor(c1, c2, row_tol=10):
    return abs(c1["center"][1] - c2["center"][1]) <= row_tol


def is_vertical_neighbor(c1, c2, col_tol=20):
    return abs(c1["center"][0] - c2["center"][0]) <= col_tol


def build_adjacency(cells):
    adjacency = {c["id"]: [] for c in cells}

    for i, c1 in enumerate(cells):
        for j, c2 in enumerate(cells):
            if i == j:
                continue

            if is_horizontal_neighbor(c1, c2):
                adjacency[c1["id"]].append(("row", c2["id"]))

            if is_vertical_neighbor(c1, c2):
                adjacency[c1["id"]].append(("col", c2["id"]))

    return adjacency