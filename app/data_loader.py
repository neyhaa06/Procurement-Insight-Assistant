
import csv
from pathlib import Path

import pandas as pd


EXPECTED_COLUMNS = [
    "supplier_name",
    "category",
    "region",
    "risk_score",
    "price_index",
    "contract_end_date",
    "notes",
]


def load_supplier_data(file_path: str | Path):
    """Load, clean and validate supplier records."""

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"Supplier dataset not found: {file_path}"
        )

    records = []
    malformed_rows = []

    # Read CSV while preserving commas in the notes field
    with file_path.open(
        mode="r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.reader(file)
        header = next(reader, None)

        if header != EXPECTED_COLUMNS:
            raise ValueError(
                f"Unexpected CSV columns: {header}"
            )

        for row in reader:

            if not row:
                continue

            if len(row) > len(EXPECTED_COLUMNS):
                malformed_rows.append(reader.line_num)

                row = row[:6] + [
                    ",".join(row[6:]).strip().rstrip(",").strip()
                ]

            if len(row) != len(EXPECTED_COLUMNS):
                raise ValueError(
                    f"Invalid CSV structure at line "
                    f"{reader.line_num}"
                )

            record = dict(zip(EXPECTED_COLUMNS, row))
            record["source_row"] = reader.line_num

            records.append(record)

    df = pd.DataFrame(records)

    if df.empty:
        raise ValueError("The supplier dataset is empty.")

    # Clean text columns
    text_columns = [
        "supplier_name",
        "category",
        "region",
        "notes",
    ]

    for column in text_columns:
        df[column] = df[column].astype("string").str.strip()

    # Convert numerical columns
    for column in ["risk_score", "price_index"]:

        original_values = df[column].copy()

        df[column] = pd.to_numeric(
            original_values,
            errors="coerce"
        )

        invalid_values = (
            original_values.notna()
            & original_values.str.strip().ne("")
            & df[column].isna()
        )

        if invalid_values.any():
            raise ValueError(
                f"Invalid numerical values in {column}"
            )

    # Convert contract dates
    original_dates = df["contract_end_date"].copy()

    missing_dates = (
        original_dates.isna()
        | original_dates.str.strip().eq("")
    )

    df["contract_end_date"] = pd.to_datetime(
        original_dates,
        format="%Y-%m-%d",
        errors="coerce"
    )

    invalid_dates = (
        ~missing_dates
        & df["contract_end_date"].isna()
    )

    # Validate required fields
    required_columns = [
        "supplier_name",
        "category",
        "region",
        "risk_score",
        "price_index",
    ]

    if df[required_columns].isna().any().any():
        raise ValueError(
            "Required supplier fields contain missing values."
        )

    if (
        df[["supplier_name", "category", "region"]]
        .eq("")
        .any()
        .any()
    ):
        raise ValueError(
            "Required supplier text fields contain empty values."
        )

    # Generate data quality report
    report = {
        "total_suppliers": len(df),
        "malformed_rows_repaired": len(malformed_rows),
        "repaired_source_rows": malformed_rows,
        "missing_contract_dates": int(missing_dates.sum()),
        "invalid_contract_dates": int(invalid_dates.sum()),
        "missing_notes": int(df["notes"].isna().sum()),
    }

    return df, report
