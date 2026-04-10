import numpy as np


def merge_multiline(boxes):
    boxes = sorted(boxes, key=lambda b: (b['center'][0], b['center'][1]))
    merged = []

    for b in boxes:
        if merged:
            prev = merged[-1]

            if abs(prev['center'][0] - b['center'][0]) < 10 and \
               abs(prev['center'][1] - b['center'][1]) < 25:

                prev['text'] += " " + b['text']
                continue

        merged.append(b)

    return merged


def group_rows(boxes):
    rows = []

    for b in sorted(boxes, key=lambda b: b['center'][1]):
        placed = False

        for row in rows:
            if abs(row['y'] - b['center'][1]) < b['bbox'][3] * 0.6:
                row['cells'].append(b)
                row['y'] = np.mean([c['center'][1] for c in row['cells']])
                placed = True
                break

        if not placed:
            rows.append({"y": b['center'][1], "cells": [b]})

    return rows


# 🔥 NEW: COLUMN FROM ROW GAPS
def columns_from_rows(rows):

    col_candidates = []

    for row in rows:
        xs = sorted([c['center'][0] for c in row['cells']])

        for i in range(len(xs)-1):
            gap = xs[i+1] - xs[i]

            if gap > 40:
                col_candidates.append((xs[i] + xs[i+1]) / 2)

    if not col_candidates:
        # fallback
        col_candidates = [c['center'][0] for r in rows for c in r['cells']]

    return cluster_x(col_candidates)


def cluster_x(xs, tol=25):
    clusters = []

    for x in sorted(xs):
        placed = False

        for c in clusters:
            if abs(c['mean'] - x) < tol:
                c['values'].append(x)
                c['mean'] = np.mean(c['values'])
                placed = True
                break

        if not placed:
            clusters.append({"mean": x, "values": [x]})

    return [c['mean'] for c in clusters]


def assign_grid(rows, cols):

    cells = []

    for r_idx, row in enumerate(rows):

        for cell in row['cells']:

            distances = [abs(cell['center'][0] - c) for c in cols]
            col_idx = distances.index(min(distances))

            cells.append({
                "text": clean_text(cell['text']),
                "row": r_idx,
                "col": col_idx,
                "row_span": 1,
                "col_span": 1
            })

    return cells


def clean_text(t):
    return t.replace("|", "").strip()


# 🔥 NEW: VALIDATION
def is_valid_table(cells, rows, cols):

    if rows < 2 or cols < 2:
        return False

    filled = sum(1 for c in cells if c['text'] != "")
    total = len(cells)

    if total == 0:
        return False

    if filled / total < 0.3:
        return False

    return True


def build_structure(boxes):

    boxes = merge_multiline(boxes)
    rows = group_rows(boxes)

    rows = [r for r in rows if len(r['cells']) >= 2]

    if len(rows) < 2:
        return None

    cols = columns_from_rows(rows)

    cells = assign_grid(rows, cols)

    if not is_valid_table(cells, len(rows), len(cols)):
        return None

    return {
        "cells": cells,
        "rows": len(rows),
        "cols": len(cols)
    }