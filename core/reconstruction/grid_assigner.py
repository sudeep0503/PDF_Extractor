def assign_grid(rows, col_positions):
    table = []

    for r_idx, row in enumerate(rows):
        grid_row = [""] * len(col_positions)

        for cell in row["cells"]:
            distances = [abs(cell["center"][0] - c) for c in col_positions]
            col_idx = distances.index(min(distances))

            cell["row"] = r_idx
            cell["col"] = col_idx

            grid_row[col_idx] = cell["text"]

        table.append(grid_row)

    return table