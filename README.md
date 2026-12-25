# Procurement Insight Assistant

An AI-powered procurement analytics assistant that allows users to ask natural-language questions about supplier data and receive relevant, data-grounded answers with source-row references.

## Project Overview

The Procurement Insight Assistant helps procurement teams analyse supplier information more efficiently. Instead of manually searching through CSV records, users can ask questions about supplier risk, contract expiry and pricing comparisons in natural language.

The system uses Gemini to interpret questions and generate explanations, while Python-based retrieval logic searches the actual supplier dataset.

## Key Features

- Natural-language question answering.
- Supplier risk analysis by region and category.
- Identification of upcoming contract expirations.
- Supplier price-index comparisons.
- Structured supplier data retrieval.
- Source-row references for traceability.
- Data validation and cleaning.
- FastAPI REST API.
- Automated testing using pytest.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| API framework | FastAPI |
| AI model | Google Gemini |
| Data processing | Pandas |
| Data storage | CSV |
| API documentation | Swagger UI |
| Testing | Pytest |

## Project Architecture

The system follows this workflow:

1. User submits a natural-language question.
2. FastAPI receives the request.
3. Gemini interprets the question into structured filters.
4. The application validates the generated filters.
5. The retrieval engine searches supplier records.
6. Gemini generates an answer using the retrieved records.
7. The API returns the answer and supporting source records.

See `architecture/architecture.md` for the architecture diagram.

## Dataset

The project uses a supplier dataset containing:

- Supplier name
- Category
- Region
- Risk score
- Price index
- Contract end date
- Supplier notes

The dataset contains 41 supplier records.

Data preparation includes handling malformed CSV rows, validating numeric values and dates, and reporting missing contract dates.

## Example Questions

1. Which suppliers have a risk score above 8?
2. Show high-risk suppliers in APAC with a risk score above 7.
3. Which supplier contracts are expiring in the next 6 months?
4. Compare the top 3 most expensive suppliers in the Electronics category.

## Installation and Setup

## Installation and Setup

### 1. Clone the repository

git clone https://github.com/neyhaa06/Procurement-Insight-Assistant.git

cd Procurement-Insight-Assistant

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Use your own Gemini API key. Never upload your actual `.env` file to GitHub.

### 6. Run the application

```bash
python -m uvicorn app.main:app --reload
```

### 7. Open API documentation

Visit:

`http://127.0.0.1:8000/docs`

Use the `/ask` endpoint to submit procurement questions.

## Running Tests

Run the automated test suite:

```bash
python -m pytest -q
```

## Current Testing Results

- 10 automated tests passed.
- Successfully tested the REST API using Swagger UI.
- Tested supplier risk analysis.
- Tested contract expiry analysis.
- Tested supplier price comparisons.

## Limitations

- The dataset contains only one price index per supplier, so historical price trends cannot be calculated.
- Two supplier records have missing contract end dates.
- Answers are limited to the information available in the supplied dataset.
- AI-generated explanations depend on the quality of the retrieved records and require validation.

## Future Improvements

- Add a web-based chat interface.
- Support larger supplier databases.
- Add supplier risk visualisations and dashboards.
- Introduce historical pricing data for trend analysis.
- Improve automated grounding and hallucination checks.

## Author

Developed as an AI internship technical assessment project.

## AI Assistance Disclosure

AI tools were used during the development of this project for coding guidance, debugging assistance, implementation suggestions, and documentation support.

The project was reviewed and tested by the developer, who is responsible for understanding and explaining the implementation and its functionality.
