
from pathlib import Path

from app.data_loader import load_supplier_data


def test_supplier_data_loading():

    project_root = Path(__file__).resolve().parents[1]
    csv_path = project_root / "data" / "suppliers.csv"

    df, report = load_supplier_data(csv_path)

    # Check supplier count
    assert len(df) == 41

    # Check data cleaning
    assert report["malformed_rows_repaired"] == 11

    # Check missing contract dates
    assert report["missing_contract_dates"] == 2

    # Check expected columns
    assert "supplier_name" in df.columns
    assert "risk_score" in df.columns
    assert "contract_end_date" in df.columns

    # Check that original row references are preserved
    assert "source_row" in df.columns

    # Check that commas in notes were preserved
    supplier = df[
        df["supplier_name"] == "Ashford Industrial"
    ].iloc[0]

    assert supplier["notes"] == (
        "Preferred vendor, strong SLA compliance"
    )
