def validate_columns(table):
    if not table:
        return False

    lengths = [len(r) for r in table]
    return (max(lengths) - min(lengths)) <= 2


def validate_empty(table):
    total = sum(len(r) for r in table)
    if total == 0:
        return False

    empty = sum(1 for r in table for c in r if c == "")
    return (empty / total) <= 0.4


def structure_confidence(cells):
    if not cells:
        return 0

    valid = [c for c in cells if c.get("confidence", 0) > 0.6]
    return len(valid) / len(cells)


def validate_header(table):
    if not table:
        return False

    header = table[0]

    score = sum(1 for c in header if isinstance(c, str) and len(c) > 2)
    return score >= len(header) * 0.5


def validate_table(table, cells):
    return (
        validate_columns(table)
        and validate_empty(table)
        and structure_confidence(cells) >= 0.5
        and validate_header(table)
    )