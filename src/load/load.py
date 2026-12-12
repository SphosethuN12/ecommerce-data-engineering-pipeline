from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine


# Locate the main project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Locate our processed CSV file
PROCESSED_FILE = BASE_DIR / "data" / "processed" / "sales_data.csv"

# Choose where our SQLite database will live
DATABASE_FILE = BASE_DIR / "ecommerce.db"

# Create the database connection
engine = create_engine(
    f"sqlite:///{DATABASE_FILE}"
)


def load_data():

    # Read the processed CSV file
    df = pd.read_csv(PROCESSED_FILE)

    # Load the data into the SQLite database
    df.to_sql(
        name="sales",
        con=engine,
        if_exists="replace",
        index=False
    )

    print("Data successfully loaded into SQLite!")
    print(f"Total records loaded: {len(df)}")
    print(f"Database location: {DATABASE_FILE}")


if __name__ == "__main__":
    load_data()
