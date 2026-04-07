import uuid
from utils.geometry import compute_center


def unify_cells(raw_cells, page_num):
    unified = []

    for cell in raw_cells:
        bbox = cell.get("bbox", [0, 0, 0, 0])

        unified.append({
            "id": str(uuid.uuid4()),
            "text": cell.get("text", ""),
            "bbox": bbox,
            "center": compute_center(bbox),
            "page": page_num,
            "row": None,
            "col": None,
            "row_span": 1,
            "col_span": 1,
            "confidence": cell.get("confidence", 0.5),
            "sources": cell.get("sources", []),
            "is_merged": False
        })

    return unified