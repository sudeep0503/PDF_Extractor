from openpyxl import Workbook


def write_excel(all_pages_tables, output_path):
    wb = Workbook()

    # Remove default sheet
    wb.remove(wb.active)

    for page_num, tables in all_pages_tables.items():
        ws = wb.create_sheet(title=f"Page_{page_num}")

        current_row = 1

        for table_cells in tables:

            max_row = 0

            for cell in table_cells:
                r = current_row + cell.get("row", 0)
                c = cell.get("col", 0) + 1

                ws.cell(row=r, column=c).value = cell.get("text", "")

                if cell.get("row_span", 1) > 1 or cell.get("col_span", 1) > 1:
                    ws.merge_cells(
                        start_row=r,
                        start_column=c,
                        end_row=r + cell["row_span"] - 1,
                        end_column=c + cell["col_span"] - 1
                    )

                max_row = max(max_row, r)

            current_row = max_row + 3  # spacing between tables

    wb.save(output_path)