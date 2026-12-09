"""CSV parser for '|' delimited files."""

import csv
from typing import Any

def parse_csv(filepath: str, delimiter:str='|') -> list[dict[str,Any]]:
    """Parse a delimited csv file and return a list of row dictionaries.

    The CSV row defines the column names.  The last row is treated as
    'COMMENTS' field, even if the header is blank.

    Numeric columns (id, page, uncensored, score) are converted to their
    respective Python types, empty values become '0'.
    For other empty values, 'None' for text columns
    """
    rows: list[dict[str, Any]] = []

    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        headers = next(reader)

        # normalize headers, strip whitespace, blank header -> 'comments'
        headers = [h.strip() if h.strip() else "comments" for h in headers]
        int_fields = {"id", "page", "uncensored"}
        float_fields = {"score"}

        for row in reader:
            # skip completely empty rows
            if not row or all(cell.strip() == "" for cell in row):
                continue
            
            row_dict: dict[str, Any] = {}
            for i, header in enumerate(headers):
                value = row[i] if i < len(row) else ""
                db_col = header.lower()

                if db_col in int_fields:
                    row_dict[db_col] = int(value) if value else 0
                elif db_col in float_fields:
                    row_dict[db_col] = float(value) if value else 0.0
                else:
                    row_dict[db_col] = value if value else None
            rows.append(row_dict)
    return rows