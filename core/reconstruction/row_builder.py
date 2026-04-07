def group_rows(cells):
    rows = []

    cells = sorted(cells, key=lambda c: c["center"][1])

    for cell in cells:
        placed = False

        for row in rows:
            if abs(row["y"] - cell["center"][1]) <= cell["bbox"][3] * 0.5:
                row["cells"].append(cell)

                row["y"] = sum(c["center"][1] for c in row["cells"]) / len(row["cells"])
                placed = True
                break

        if not placed:
            rows.append({
                "y": cell["center"][1],
                "cells": [cell]
            })

    return rows