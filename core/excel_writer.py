from openpyxl import Workbook


def write_table(ws, table, start_row):

    for cell in table['cells']:
        r = start_row + cell['row']
        c = cell['col'] + 1

        ws.cell(row=r, column=c).value = cell['text']

        if cell['row_span'] > 1 or cell['col_span'] > 1:
            ws.merge_cells(
                start_row=r,
                start_column=c,
                end_row=r + cell['row_span'] - 1,
                end_column=c + cell['col_span'] - 1
            )


def export_excel(all_pages):

    wb = Workbook()
    wb.remove(wb.active)

    for page_num, tables in all_pages.items():

        ws = wb.create_sheet(f"Page_{page_num}")

        current_row = 1

        for table in tables:
            write_table(ws, table, current_row)

            max_row = max(c['row'] for c in table['cells'])
            current_row += max_row + 3

    wb.save("output.xlsx")