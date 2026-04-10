import logging
import tempfile
from pathlib import Path

import camelot
import pdfplumber
import fitz
from docx import Document
from openpyxl import Workbook
from openpyxl.styles import Alignment
from pdf2docx import Converter


logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
GAP_ROWS = 5


# ================================
# DOCX HEADER TEXT FIX
# ================================

def extract_docx_text_map(docx_path):

    doc = Document(docx_path)
    text_map = {}

    if not doc.tables:
        return text_map

    table = doc.tables[0]

    for r, row in enumerate(table.rows):
        for c, cell in enumerate(row.cells):

            lines = [p.text.strip() for p in cell.paragraphs if p.text.strip()]

            if len(lines) > 1:
                merged = " ".join(lines)

                if not any(ch.isdigit() for ch in merged):
                    text_map[(r, c)] = merged

    return text_map


# ================================
# PDF → DOCX TEMP
# ================================

def pdf_to_word_temp(pdf_path, page_no):

    tmp = tempfile.NamedTemporaryFile(suffix=".docx", delete=False)
    tmp.close()

    converter = Converter(str(pdf_path))
    converter.convert(tmp.name, start=page_no, end=page_no + 1)
    converter.close()

    return Path(tmp.name)


# ================================
# RAW PDF WORD EXTRACTION
# ================================

def parse_pdf_page(pdf_path, page_no):

    boxes = []

    with pdfplumber.open(pdf_path) as pdf:
        page = pdf.pages[page_no]

        for w in page.extract_words(use_text_flow=True, keep_blank_chars=True):

            boxes.append({
                "text": w["text"].strip(),
                "top": w["top"],
                "bottom": w["bottom"],
                "x0": w["x0"],
                "x1": w["x1"]
            })

    return boxes


# ================================
# TABLE DETECTION
# ================================

def looks_like_table(region, min_numeric=5, min_columns=3):

    numeric = sum(any(ch.isdigit() for ch in b["text"]) for b in region)

    if numeric < min_numeric:
        return False

    xs = [b["x0"] for b in region]
    unique_x = len(set(round(x, -1) for x in xs))

    return unique_x >= min_columns


def detect_tables(text_boxes, y_gap_threshold=25):

    if not text_boxes:
        return []

    boxes = sorted(text_boxes, key=lambda x: x["top"])

    regions = []
    current = [boxes[0]]

    for prev, curr in zip(boxes, boxes[1:]):

        if curr["top"] - prev["bottom"] > y_gap_threshold:

            if looks_like_table(current):
                regions.append(current)

            current = [curr]

        else:
            current.append(curr)

    if looks_like_table(current):
        regions.append(current)

    final_regions = []

    for r in regions:
        top = min(b["top"] for b in r)
        bottom = max(b["bottom"] for b in r)

        final_regions.append((top, bottom))

    return final_regions


# ================================
# CAMELOT EXTRACTION
# ================================

def extract_with_camelot(pdf_path, page_no, table_area):

    doc = fitz.open(pdf_path)
    page = doc[page_no]

    h, w = page.rect.height, page.rect.width
    top, bottom = table_area

    area = f"0,{h-bottom},{w},{h-top}"

    tables = camelot.read_pdf(
        pdf_path,
        pages=str(page_no + 1),
        flavor="stream",
        table_areas=[area],
        row_tol=10,
        column_tol=5
    )

    doc.close()

    if not tables:
        raise RuntimeError("No tables detected")

    table = tables[0]

    if table.parsing_report["accuracy"] < 80:
        raise RuntimeError("Low accuracy")

    df = table.df

    if df.shape[1] < 2 or df.shape[0] < 3:
        raise RuntimeError("Weak table")

    return df


# ================================
# MERGE DETECTION
# ================================

def detect_spans(df):

    spans = []
    rows, cols = df.shape

    # Horizontal
    for r in range(rows):
        c = 0
        while c < cols:
            val = str(df.iat[r, c]).strip()

            if not val:
                c += 1
                continue

            start = c
            while c + 1 < cols and str(df.iat[r, c+1]).strip() == val:
                c += 1

            if c > start:
                spans.append((r, start, 1, c-start+1))

            c += 1

    return spans


# ================================
# EXCEL EXPORT
# ================================

def export_tables_to_excel(tables, output_path):

    wb = Workbook()
    ws = wb.active

    current_row = 1

    for df in tables:

        spans = detect_spans(df)

        for r in range(df.shape[0]):
            for c in range(df.shape[1]):

                val = str(df.iat[r, c]).strip()

                ws.cell(row=current_row + r, column=c + 1, value=val)

        for r, c, rs, cs in spans:
            ws.merge_cells(
                start_row=current_row + r,
                start_column=c + 1,
                end_row=current_row + r + rs - 1,
                end_column=c + cs
            )

        current_row += df.shape[0] + GAP_ROWS

    wb.save(output_path)


# ================================
# MAIN ENTRY
# ================================

def process_single_page(pdf_path, page_no):

    tables = []

    text_boxes = parse_pdf_page(pdf_path, page_no)
    regions = detect_tables(text_boxes)

    for region in regions:

        try:
            df = extract_with_camelot(pdf_path, page_no, region)
            tables.append((page_no, df, {}))
        except:
            continue

    return tables