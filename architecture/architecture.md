
# Procurement Insight Assistant – Architecture

```mermaid
flowchart TD
    A[User] --> B[FastAPI REST API]
    B --> C[/ask Endpoint]
    C --> D[Question Interpreter - Gemini]
    D --> E[Query Validation]
    E --> F[Supplier Retrieval Engine]
    F --> G[Supplier CSV Dataset]
    G --> F
    F --> H[Matching Supplier Records]
    H --> I[Gemini Answer Generator]
    I --> J[Grounded Answer with Source Rows]
    J --> B
    B --> A
```

## Component descriptions

1. **User:** Submits a procurement question in natural language.
2. **FastAPI:** Receives the request through the REST API.
3. **Question Interpreter:** Uses Gemini to convert the question into structured filters.
4. **Query Validation:** Checks whether the generated filters are supported and valid.
5. **Supplier Retrieval Engine:** Searches the cleaned supplier dataset.
6. **Supplier CSV Dataset:** Contains supplier details, risk scores, price indices, contract dates and notes.
7. **Answer Generator:** Uses Gemini to explain the retrieved records.
8. **Grounded Response:** Returns an answer with supplier details and source-row references.
