
ALLOWED_OPERATIONS = {
    "filter_suppliers",
    "expiring_contracts",
    "top_suppliers_by_price",
    "unsupported",
}

ALLOWED_FIELDS = {
    "operation",
    "region",
    "category",
    "min_risk",
    "max_risk",
    "months",
    "limit",
}


def validate_query(query):
    """Validate the structured query returned by Gemini."""

    if not isinstance(query, dict):
        raise ValueError("AI returned an invalid query format.")

    if set(query.keys()) != ALLOWED_FIELDS:
        raise ValueError("AI returned unexpected or missing fields.")

    operation = query["operation"]

    if operation not in ALLOWED_OPERATIONS:
        raise ValueError("Unsupported query operation.")

    for field in ["region", "category"]:
        value = query[field]
        if value is not None and (
            not isinstance(value, str) or not value.strip()
        ):
            raise ValueError(f"Invalid value for {field}.")

    for field in ["min_risk", "max_risk"]:
        value = query[field]
        if value is not None:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"{field} must be numeric.")

    for field in ["months", "limit"]:
        value = query[field]
        if value is not None:
            if isinstance(value, bool) or not isinstance(value, int):
                raise ValueError(f"{field} must be an integer.")

    if query["months"] is not None and not 1 <= query["months"] <= 60:
        raise ValueError("Months must be between 1 and 60.")

    if query["limit"] is not None and not 1 <= query["limit"] <= 41:
        raise ValueError("Limit must be between 1 and 41.")

    return query
