
import pandas as pd


def retrieve_suppliers(
    df,
    region=None,
    category=None,
    min_risk=None,
    max_risk=None,
):
    """
    Retrieve suppliers using structured filters.

    All supplied filters are combined using AND logic.
    """

    results = df.copy()

    # Filter by geographical region
    if region:
        results = results[
            results["region"].str.casefold()
            == region.strip().casefold()
        ]

    # Filter by supplier category
    if category:
        results = results[
            results["category"].str.casefold()
            == category.strip().casefold()
        ]

    # Filter by minimum risk score
    if min_risk is not None:
        results = results[
            results["risk_score"] > min_risk
        ]

    # Filter by maximum risk score
    if max_risk is not None:
        results = results[
            results["risk_score"] < max_risk
        ]

    return results.reset_index(drop=True)


def get_expiring_contracts(
    df,
    months=6,
    as_of=None,
):
    """
    Find contracts expiring within the next specified
    number of months.

    Missing contract dates are excluded from the results.
    """

    if months <= 0:
        raise ValueError("Months must be greater than zero.")

    if as_of is None:
        as_of = pd.Timestamp.now().normalize()
    else:
        as_of = pd.Timestamp(as_of).normalize()

    end_date = as_of + pd.DateOffset(months=months)

    valid_dates = df["contract_end_date"].notna()

    results = df[
        valid_dates
        & (df["contract_end_date"] >= as_of)
        & (df["contract_end_date"] <= end_date)
    ].copy()

    results = results.sort_values("contract_end_date")

    missing_dates = int(
        df["contract_end_date"].isna().sum()
    )

    return results.reset_index(drop=True), {
        "period_start": as_of.date().isoformat(),
        "period_end": end_date.date().isoformat(),
        "missing_contract_dates": missing_dates,
    }


def get_top_suppliers_by_price(
    df,
    category,
    limit=3,
):
    """
    Return suppliers with the highest price index
    within a specified category.
    """

    if limit <= 0:
        raise ValueError("Limit must be greater than zero.")

    results = df[
        df["category"].str.casefold()
        == category.strip().casefold()
    ].copy()

    results = results.sort_values(
        by=["price_index", "supplier_name"],
        ascending=[False, True],
    )

    return results.head(limit).reset_index(drop=True)
