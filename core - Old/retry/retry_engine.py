from core.preprocessing.rotation import rotate_image
from core.preprocessing.image_cleaning import preprocess
from core.extraction.ocr_extractor import extract_ocr
from core.extraction.heuristic_extractor import extract_heuristic
from core.matching.matcher import cluster_cells
from core.consensus.voting import resolve_clusters
from core.reconstruction.row_builder import group_rows
from core.reconstruction.column_builder import cluster_columns
from core.reconstruction.grid_assigner import assign_grid
from core.validation.validator import validate_table


def retry_pipeline(file_path, page_data):
    img = page_data["image"]

    strategies = [
        {"mode": "ocr_heavy"},
        {"mode": "heuristic"},
        {"mode": "rotate"},
    ]

    for strategy in strategies:
        if strategy["mode"] == "rotate":
            img_try = rotate_image(img, 90)
        else:
            img_try = img

        thresh = preprocess(img_try)

        # cells = []

        # if strategy["mode"] == "ocr_heavy":
        #     cells += extract_ocr(img_try)

        # elif strategy["mode"] == "heuristic":
        #     cells += extract_heuristic(img_try)
        cells = []
        cells += extract_ocr(img_try)
        cells += extract_heuristic(img_try)

        clusters = cluster_cells(cells)
        cells = resolve_clusters(clusters)

        rows = group_rows(cells)
        col_positions = cluster_columns(cells)

        table = assign_grid(rows, col_positions)

        if validate_table(table, cells):
            return table, cells

    raise Exception("Retry failed for page")