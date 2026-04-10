import cv2
from core.ingestion import load_pdf_pages
from core.preprocess import preprocess
from core.ocr import run_ocr
from core.table_detector import detect_tables
from core.region_extractor import extract_region_table
from core.excel_writer import export_excel
from core.page_classifier import is_digital_pdf
from core.digital_pipeline import run_digital_pipeline


def main(file_path, page="All"):

    pages = load_pdf_pages(file_path, page)
    all_pages_tables = {}

    for p in pages:
        img = p["image"]
        page_num = p["page_num"] - 1  # 0-based

        print(f"\n--- Page {page_num+1} ---")

        # 🔥 STEP 1: classify
        if is_digital_pdf(file_path, page_num):

            print("Using DIGITAL pipeline")

            tables = run_digital_pipeline(file_path, page_num)

            all_pages_tables[page_num+1] = tables
            continue

        print("Using IMAGE pipeline")

        # 🔥 IMAGE PIPELINE
        thresh = preprocess(img)
        ocr_boxes = run_ocr(img)

        regions = detect_tables(img, thresh, ocr_boxes)

        page_tables = []

        for region in regions:
            table = extract_region_table(img, ocr_boxes, region)

            if table:
                page_tables.append(table)

        all_pages_tables[page_num+1] = page_tables

    export_excel(all_pages_tables)


if __name__ == "__main__":
    main("input/doc-2.pdf", "All")