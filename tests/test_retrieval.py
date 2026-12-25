import pandas as pd
from pathlib import Path

from app.data_loader import load_supplier_data
from app.retrieval import (
    retrieve_suppliers,
    get_expiring_contracts,
    get_top_suppliers_by_price,
)


def load_data():
    project_root = Path(__file__).resolve().parents[1]
    csv_path = project_root / "data" / "suppliers.csv"

    df, _ = load_supplier_data(csv_path)
    return df


def test_apac_high_risk_suppliers():

    df = load_data()

    results = retrieve_suppliers(
        df,
        region="APAC",
        min_risk=7,
    )

    assert all(results["region"] == "APAC")
    assert all(results["risk_score"] > 7)


def test_category_filter():

    df = load_data()

    results = retrieve_suppliers(
        df,
        category="Electronics",
    )

    assert len(results) > 0
    assert all(results["category"] == "Electronics")


def test_top_three_electronics_suppliers():

    df = load_data()

    results = get_top_suppliers_by_price(
        df,
        category="Electronics",
        limit=3,
    )

    assert len(results) == 3

    assert results["price_index"].is_monotonic_decreasing


def test_contract_expiration_dates():

    df = load_data()

    results, metadata = get_expiring_contracts(
        df,
        months=6,
        as_of="2026-12-25",
    )

    assert all(
        results["contract_end_date"]
        >= pd.Timestamp("2026-12-25")
    )

    assert metadata["missing_contract_dates"] == 2
