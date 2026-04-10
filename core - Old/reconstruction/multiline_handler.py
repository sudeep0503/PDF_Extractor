def merge_multiline(cells):
    merged = []

    cells = sorted(cells, key=lambda c: (c["center"][0], c["center"][1]))

    for cell in cells:
        if merged:
            prev = merged[-1]

            if abs(prev["center"][0] - cell["center"][0]) < 10 and \
               abs(prev["center"][1] - cell["center"][1]) < 30:

                prev["text"] += " " + cell["text"]
                continue

        merged.append(cell)

    return merged