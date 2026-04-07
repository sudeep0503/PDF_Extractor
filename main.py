import os
from core.ingestion.loader import load_pdf_pages
from core.preprocessing.image_cleaning import preprocess
from core.extraction.ocr_extractor import extract_ocr
from core.extraction.vision_extractor import extract_vision
from core.extraction.hough_extractor import extract_hough
from core.extraction.heuristic_extractor import extract_heuristic
from core.extraction.pdf_extractor import extract_pdf_text
from core.normalization.unify_cells import unify_cells

from core.matching.matcher import cluster_cells
from core.consensus.voting import resolve_clusters
from core.reconstruction.row_builder import group_rows
from core.reconstruction.column_builder import cluster_columns
from core.reconstruction.grid_assigner import assign_grid
from core.reconstruction.merge_handler import detect_merges, compute_spans

from core.validation.validator import validate_table
from core.retry.retry_engine import retry_pipeline
from core.export.excel_writer import write_excel
from core.export.json_exporter import export_json

from utils.logger import log


def run_pipeline(file_path, page):
    pages = load_pdf_pages(file_path, page)
    all_pages_tables = {}

    for page_data in pages:
        page_num = page_data["page_num"]
        img = page_data["image"]

        log("INFO", f"Processing page {page_num}")

        thresh = preprocess(img)

        # cells_all = []
        # cells_all += extract_ocr(img)
        # cells_all += extract_vision(thresh)
        # cells_all += extract_hough(img)
        # cells_all += extract_heuristic(img)
        # cells_all += extract_pdf_text(file_path, page_num)

        raw_cells = []
        raw_cells += extract_ocr(img)
        raw_cells += extract_vision(thresh)
        raw_cells += extract_hough(img)
        raw_cells += extract_heuristic(img)
        raw_cells += extract_pdf_text(file_path, page_num)

        cells_all = unify_cells(raw_cells, page_num)


        clusters = cluster_cells(cells_all)
        cells = resolve_clusters(clusters)

        # rows = group_rows(cells)
        # col_positions = cluster_columns(cells)

        # table = []
        # for row in rows:
        #     table.append([""] * len(col_positions))
        rows = group_rows(cells)
        col_positions = cluster_columns(cells)

        table = assign_grid(rows, col_positions)


        for cell in cells:
            distances = [abs(cell["center"][0] - c) for c in col_positions]
            col_idx = distances.index(min(distances))
            cell["col"] = col_idx

        detect_merges(cells, col_positions)
        compute_spans(cells, col_positions)

        if not validate_table(table, cells):
            table, cells = retry_pipeline(file_path, page_data)

        all_pages_tables[page_num] = [cells]

    write_excel(all_pages_tables, "output.xlsx")
    export_json(all_pages_tables, "debug.json")


if __name__ == "__main__":
    file_path = "input/doc-8.pdf"
    run_pipeline(file_path, "All")