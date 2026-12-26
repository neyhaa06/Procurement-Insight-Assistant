# Procurement Insight Assistant

An AI-powered procurement analytics assistant that allows users to ask natural-language questions about supplier data and receive relevant, data-grounded answers with source-row references.

## 1. Project Overview

The Procurement Insight Assistant is a Python-based application designed to simplify supplier data analysis using natural-language queries.

Instead of manually filtering and analysing supplier records, users can ask questions in plain English. The application interprets the question, retrieves relevant supplier information from a CSV dataset, and uses Google Gemini to generate a response based on the retrieved records.

The system is designed to provide traceable answers, identify unsupported questions, and communicate limitations when the available dataset does not contain the requested information.

## 2. Key Features

- **Natural-Language Queries:** Ask questions about suppliers using everyday language.
- **Supplier Data Retrieval:** Retrieve suppliers based on region, category, risk score, and other supported conditions.
- **Risk Analysis:** Identify suppliers with risk scores above or below specified thresholds.
- **Contract Expiry Analysis:** Identify supplier contracts expiring within a specified time period.
- **Price Comparison:** Compare suppliers within a category using their available price index.
- **AI-Generated Responses:** Use Google Gemini to interpret questions and generate understandable answers.
- **Source References:** Include source-row references to help users trace answers back to the original dataset.
- **Input Validation:** Validate interpreted queries before executing retrieval operations.
- **Safe Handling of Unsupported Questions:** Communicate when a question cannot be answered using the available dataset.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| API Framework | FastAPI |
| Data Processing | Pandas |
| LLM Provider | Google Gemini |
| Gemini Integration | google-genai |
| Data Source | CSV |
| Testing | Pytest |
| API Testing | FastAPI TestClient / HTTPX |
| Environment Configuration | python-dotenv |

### LLM Provider Selection

Google Gemini is used for natural-language question interpretation and answer generation.

Gemini was selected because its API was accessible for this prototype and integrates with Python through the `google-genai` library.

The application uses Gemini for two main tasks:

1. Interpreting natural-language questions and converting them into structured query operations.
2. Generating understandable responses using the supplier records retrieved from the dataset.

### Retrieval Approach

This project uses a structured-query retrieval approach with Pandas instead of a vector database or embedding-based retrieval system.

The dataset contains structured supplier fields such as region, category, risk score, price index, and contract end date. Therefore, filtering and retrieving records using structured conditions is more appropriate for the current dataset.

This approach is lightweight, easier to validate, and avoids the additional complexity of maintaining an embedding model and vector database.

## 4. Project Architecture

The application follows this workflow:

1. The user submits a natural-language question.
2. FastAPI receives the question through the `/ask` endpoint.
3. Google Gemini interprets the question and converts it into a structured operation.
4. The query validator checks the interpreted operation and its parameters.
5. The retrieval engine retrieves matching supplier records from the CSV dataset.
6. The retrieved records are passed to Gemini for answer generation.
7. The API returns the generated answer, source references, and relevant metadata.

### Architecture Diagram

The architecture diagram is available here:

[View Architecture Diagram](architecture/architecture.md)

**Workflow:**

User Question → FastAPI → Gemini Question Interpreter → Query Validation → Supplier Retrieval → Gemini Answer Generator → Grounded Response with Source References

## 5. Dataset

The application uses a supplier dataset containing **41 supplier records**.

The dataset includes the following fields:

| Column | Description |
|---|---|
| supplier_name | Name of the supplier |
| category | Supplier product or service category |
| region | Geographical region |
| risk_score | Supplier risk score |
| price_index | Supplier pricing index |
| contract_end_date | Contract expiry date |
| notes | Additional supplier information |

### Data Cleaning and Validation

During data ingestion, the application performs data-quality checks and handles formatting issues.

The dataset processing includes:

- Repairing 11 malformed CSV rows caused by unquoted commas in text fields.
- Validating numerical fields such as risk scores and price indices.
- Parsing contract end dates.
- Handling missing contract dates.
- Cleaning and standardising text fields.
- Adding source-row references to support traceability.

### Data Quality Summary

| Data Quality Check | Result |
|---|---:|
| Total supplier records | 41 |
| Malformed rows repaired | 11 |
| Missing contract dates | 2 |
| Invalid contract dates | 0 |
| Missing notes | 0 |

## 6. Example Questions

The application supports questions such as:

**1. Supplier Risk Analysis**

Question:

Show high-risk suppliers in APAC with a risk score above 7.

Expected operation: Filter supplier records by region and risk score.

**2. Contract Expiry Analysis**

Question:

Which supplier contracts are expiring in the next 6 months?

Expected operation: Retrieve supplier records whose contract end dates fall within the requested period.

**3. Supplier Price Comparison**

Question:

Compare the top 3 suppliers in the Electronics category by price index.

Expected operation: Retrieve the three suppliers with the highest available price index in the specified category.

**4. Unsupported Historical Analysis**

Question:

What were the historical pricing trends of Electronics suppliers over the last five years?

Expected behaviour: Explain that historical pricing trends cannot be calculated because the dataset contains only one price index per supplier and no historical pricing records.

## 7. Handling Ambiguous and Incomplete Date Ranges

For contract-expiry questions, the application interprets the requested time period relative to the current date.

For example, "the next 6 months" means the period from the current date up to six calendar months later.

The application follows these rules:

- Supplier records with contract end dates within the requested period are retrieved.
- Supplier records with missing contract end dates are excluded from the expiry results.
- The number of records with missing contract dates is reported in the response metadata.
- No expiry date is assumed for records with missing information.
- Historical contract information cannot be retrieved because the dataset does not contain historical contract snapshots.

This approach avoids making assumptions about incomplete or unavailable supplier information.

## 8. Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Google Gemini API key

### Step 1: Clone the Repository

```bash
git clone https://github.com/neyhaa06/Procurement-Insight-Assistant.git
cd Procurement-Insight-Assistant
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following configuration:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace `your_api_key_here` with your own Google Gemini API key.

**Important:** Never upload your actual `.env` file or API key to GitHub.

The repository includes a `.env.example` file to demonstrate the required configuration.

### Step 6: Run the Application

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

### Step 7: Access API Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

Use the interactive Swagger documentation to test the API.

## 9. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Displays the application welcome message |
| GET | `/health` | Checks application health |
| POST | `/ask` | Accepts a natural-language question and returns an answer |

### Example API Request

**Endpoint:**

```text
POST /ask
```

**Request Body:**

```json
{
  "question": "Show high-risk suppliers in APAC with a risk score above 7"
}
```

The response contains:

- `answer`: AI-generated response.
- `sources`: References to the supplier records used.
- `metadata`: Additional retrieval and data-quality information.

## 10. Running Tests

The project includes automated tests for data loading, retrieval functionality, and API behaviour.

Run the test suite using:

```bash
python -m pytest -q
```

### Testing Results

**Automated Testing:** 10 tests passed.

The test suite covers:

- CSV data loading and validation.
- Supplier retrieval and filtering.
- Contract expiry retrieval.
- Price-based supplier comparison.
- API home endpoint.
- API health endpoint.
- Request validation.
- Rejection of empty, missing, and excessively short questions.

Manual API testing was also performed using FastAPI Swagger documentation.

## 11. Project Limitations

- The application currently works with a fixed CSV dataset containing 41 supplier records.
- The dataset contains only one price index per supplier, so historical pricing trends and forecasts cannot be calculated.
- Two supplier records have missing contract end dates.
- Answers are limited to information available in the dataset.
- The LLM-generated explanations should be validated against the retrieved records; source references support traceability but do not independently guarantee that every generated statement is correct.
- The application does not currently include authentication, a frontend interface, or deployment infrastructure.

## 12. Future Improvements

Potential future enhancements include:

- Integration with larger and continuously updated procurement datasets.
- Addition of historical supplier pricing data for trend analysis.
- Supplier risk prediction using machine learning.
- More advanced retrieval and validation mechanisms.
- Improved automated checks to verify generated answers against retrieved records.
- Dashboard integration for visualising supplier performance.
- Deployment as a cloud-based application.
- User authentication and role-based access.

## 13. Author

**Neha Fathima**

GitHub: https://github.com/neyhaa06

## 14. AI Assistance Disclosure

ChatGPT was used as an AI coding assistant during the development of this project for:

- Step-by-step implementation guidance.
- Explaining Python code, application architecture, and API functionality.
- Debugging and troubleshooting.
- Suggestions for writing and improving automated tests.
- README and project documentation support.

The developer reviewed and ran the implementation, executed the automated tests, and is responsible for understanding and explaining the submitted project.
