def detect_merges(cells, col_positions):
    avg_width = sum(c["bbox"][2] for c in cells) / len(cells)

    for cell in cells:
        if cell["bbox"][2] > avg_width * 1.8:
            cell["is_merged"] = True
        else:
            cell["is_merged"] = False


def compute_spans(cells, col_positions):
    for cell in cells:
        left = cell["bbox"][0]
        right = left + cell["bbox"][2]

        span = 0

        for col in col_positions:
            if left <= col <= right:
                span += 1

        cell["col_span"] = max(span, 1)
        cell["row_span"] = 1