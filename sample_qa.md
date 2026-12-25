# Procurement Insight Assistant – Sample Q&A

These examples demonstrate the assistant's natural-language question-answering capabilities using the supplied supplier dataset.

## 1. Supplier Risk Analysis

**Question:** Which suppliers have a risk score above 8?

**Expected behaviour:** Retrieve suppliers whose risk scores are greater than 8, display their names and risk scores, and cite their source rows.

## 2. Regional Risk Analysis

**Question:** Show high-risk suppliers in APAC with a risk score above 7.

**Expected behaviour:** Filter supplier records by APAC region and risk score greater than 7.

## 3. Contract Expiry Analysis

**Question:** Which supplier contracts are expiring in the next 6 months?

**Expected behaviour:** Identify contracts within the requested date range, display contract end dates and source rows, and disclose records with missing contract dates.

## 4. Supplier Price Comparison

**Question:** Compare the top 3 most expensive suppliers in the Electronics category.

**Expected behaviour:** Rank the three suppliers with the highest price indices in the Electronics category.

## 5. Unsupported Analysis

**Question:** What will the price of each supplier be next year?

**Expected behaviour:** Explain that the dataset does not contain historical pricing or forecasting information, so future prices cannot be reliably predicted.

## 6. Data Limitation

**Question:** Can you calculate historical price trends for Electronics suppliers?

**Expected behaviour:** Explain that only one price index per supplier is available, so historical price trends cannot be calculated.

**Note:** These examples describe expected behaviour. Actual answers should be captured from successful application runs before final submission.