from openpyxl import Workbook


def write_excel(all_pages_tables, output_path):
    wb = Workbook()

    # Remove default sheet
    if wb.active:
        wb.remove(wb.active)

    for page_num, tables in all_pages_tables.items():
        ws = wb.create_sheet(title=f"Page_{page_num}")

        current_row = 1

        for table_cells in tables:

            if not table_cells:
                continue

            written = set()
            max_row = 0

            # -------------------------------
            # 1. WRITE PHASE (SAFE)
            # -------------------------------
            for cell in table_cells:
                r = current_row + cell.get("row", 0)
                c = cell.get("col", 0) + 1

                key = (r, c)

                if key not in written:
                    try:
                        ws.cell(row=r, column=c).value = cell.get("text", "")
                        written.add(key)
                    except:
                        pass  # safety

                max_row = max(max_row, r)

            # -------------------------------
            # 2. MERGE PHASE (AFTER WRITING)
            # -------------------------------
            for cell in table_cells:
                r = current_row + cell.get("row", 0)
                c = cell.get("col", 0) + 1

                row_span = cell.get("row_span", 1)
                col_span = cell.get("col_span", 1)

                if row_span > 1 or col_span > 1:
                    try:
                        ws.merge_cells(
                            start_row=r,
                            start_column=c,
                            end_row=r + row_span - 1,
                            end_column=c + col_span - 1
                        )
                    except:
                        pass  # ignore overlap errors

            # -------------------------------
            # 3. MOVE TO NEXT TABLE POSITION
            # -------------------------------
            current_row = max_row + 3  # spacing between tables

    wb.save(output_path)