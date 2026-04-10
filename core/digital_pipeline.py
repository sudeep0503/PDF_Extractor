from core.old_pipeline import process_single_page as old_process


def run_digital_pipeline(pdf_path, page_no):

    try:
        tables = old_process(pdf_path, page_no)

        # Convert to common format
        formatted = []

        for (p_no, df, _) in tables:

            cells = []

            for r in range(df.shape[0]):
                for c in range(df.shape[1]):

                    val = str(df.iat[r, c]).strip()

                    cells.append({
                        "text": val,
                        "row": r,
                        "col": c,
                        "row_span": 1,
                        "col_span": 1
                    })

            formatted.append({
                "cells": cells,
                "rows": df.shape[0],
                "cols": df.shape[1]
            })

        return formatted

    except Exception as e:
        print("Digital pipeline failed:", e)
        return []