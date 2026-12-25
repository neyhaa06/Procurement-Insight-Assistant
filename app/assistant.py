
from app.llm import interpret_question, generate_answer
from app.query_validator import validate_query

from app.data_loader import load_supplier_data
from app.retrieval import (
    retrieve_suppliers,
    get_expiring_contracts,
    get_top_suppliers_by_price,
)

from pathlib import Path


# Locate the supplier dataset
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "suppliers.csv"


def answer_question(question):
    """Process a natural-language procurement question."""

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Please enter a valid question.")

    # Step 1: Load supplier data
    df, data_report = load_supplier_data(DATA_PATH)

    # Step 2: Ask Gemini to interpret the question
    query = interpret_question(question)

    # Step 3: Validate Gemini's output
    query = validate_query(query)

    operation = query["operation"]

    # Step 4: Handle unsupported questions
    if operation == "unsupported":
        return {
            "answer": (
                "I cannot answer this question using the "
                "available supplier dataset and supported operations."
            ),
            "sources": [],
            "metadata": data_report,
        }

    # Step 5: Retrieve relevant supplier records
    metadata = {"data_quality": data_report}

    if operation == "filter_suppliers":
        results = retrieve_suppliers(
            df,
            region=query["region"],
            category=query["category"],
            min_risk=query["min_risk"],
            max_risk=query["max_risk"],
        )

    elif operation == "expiring_contracts":
        months = query["months"] or 6

        results, date_report = get_expiring_contracts(
            df,
            months=months,
        )

        metadata["contract_search"] = date_report

    elif operation == "top_suppliers_by_price":
        category = query["category"]

        if not category:
            return {
                "answer": (
                    "Please specify a supplier category "
                    "for the price comparison."
                ),
                "sources": [],
                "metadata": metadata,
            }

        limit = query["limit"] or 3

        results = get_top_suppliers_by_price(
            df,
            category=category,
            limit=limit,
        )

    else:
        raise ValueError("Unsupported operation.")

    # Step 6: Convert retrieved records into dictionaries
    records = results.to_dict(orient="records")

    # Step 7: Generate a grounded natural-language answer
    answer = generate_answer(
        question=question,
        records=records,
        metadata=metadata,
    )

    # Step 8: Return answer and source records
    return {
        "answer": answer,
        "sources": records,
        "metadata": metadata,
    }
