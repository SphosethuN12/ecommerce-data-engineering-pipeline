# E-commerce Data Engineering Pipeline

## Project Overview

This project demonstrates an end-to-end data engineering pipeline built using Python, Pandas, SQL and SQLite.

The pipeline extracts e-commerce data from the Fake Store API, cleans and transforms the datasets, performs data quality checks, and loads the processed data into a SQLite database for analysis.

The entire workflow is automated using a Python orchestration script.

## Technologies Used

- **Python 3.13** – Pipeline development and orchestration
- **Pandas** – Data cleaning and transformation
- **Requests** – API data extraction
- **SQLite** – Data storage
- **SQLAlchemy** – Database connection and loading
- **SQL** – Business analysis
- **Pytest** – Automated testing
- **Git & GitHub** – Version control

## Pipeline Architecture

1. **Extraction:** Retrieves orders, customers and products from the Fake Store API.
2. **Transformation:** Cleans datasets, removes unnecessary personal information, explodes nested order products and joins related datasets.
3. **Data Quality:** Checks missing values, duplicates, invalid quantities and unmatched records.
4. **Validation:** Rejects records containing invalid quantities or missing customer and product IDs.
5. **Loading:** Stores processed sales data in a SQLite database.
6. **Analysis:** Uses SQL queries to analyse sales performance and customer purchasing behaviour.

## Project Structure

```text
ecommerce-data-engineering-pipeline/
│
├── data/
│   └── processed/
│       └── sales_data.csv
│
├── src/
│   ├── extract/
│   │   ├── orders.py
│   │   ├── customers.py
│   │   └── products.py
│   │
│   ├── transform/
│   │   └── transform.py
│   │
│   └── load/
│       └── load.py
│
├── sql/
│   ├── schema.sql
│   └── analysis.sql
│
├── tests/
│   └── test_transform.py
│
├── run_pipeline.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/SphosethuN12/ecommerce-data-engineering-pipeline.git
```

### 2. Navigate into the project

```bash
cd ecommerce-data-engineering-pipeline
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the environment

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the complete pipeline

```bash
python run_pipeline.py
```

## Testing

The project includes automated tests using Pytest.

Run the tests with:

```bash
python -m pytest -v
```

**Test results:** 7 tests passed.

## Data Quality Results

The sample pipeline execution produced:

| Quality Check | Result |
|---|---:|
| Missing values | 0 |
| Duplicate rows | 0 |
| Invalid quantities | 0 |
| Unmatched customers | 0 |
| Unmatched products | 0 |

## Pipeline Results

- 7 sample orders extracted.
- 10 sample customer records extracted.
- 20 sample products extracted.
- 14 order-product lines generated.
- 14 records successfully loaded into SQLite.
- Automated pipeline execution completed successfully.

## Important Data Note

This project uses synthetic demonstration data from the Fake Store API. The sales calculations use the catalogue prices returned by the API and should not be interpreted as verified real-world revenue.

## Skills Demonstrated

- Working with REST APIs
- Python programming
- Data extraction, transformation and loading (ETL)
- Data cleaning and validation
- Relational data joins
- SQL querying and analysis
- Database management
- Automated testing
- Python pipeline orchestration
- Git version control

---

**Author:** Sphosethu Nyanzi

**GitHub Repository:** https://github.com/SphosethuN12/ecommerce-data-engineering-pipeline
