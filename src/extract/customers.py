from pathlib import Path

import pandas as pd
import requests


API_URL = "https://fakestoreapi.com/users"


def extract_customers():
    response = requests.get(API_URL, timeout=30)

    response.raise_for_status()

    customers = response.json()

    df = pd.json_normalize(customers)

    return df


def main():
    df = extract_customers()

    output_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "raw"
        / "customers.json"
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_json(output_path, orient="records", indent=4)

    print("Customers successfully extracted!")
    print(df.head())

    print(f"\nTotal customers collected: {len(df)}")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()
