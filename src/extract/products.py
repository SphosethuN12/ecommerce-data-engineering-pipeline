from pathlib import Path

import pandas as pd
import requests


API_URL = "https://fakestoreapi.com/products"


def extract_products():
    response = requests.get(API_URL, timeout=30)

    response.raise_for_status()

    products = response.json()

    df = pd.json_normalize(products)

    return df


def main():
    df = extract_products()

    output_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "raw"
        / "products.json"
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_json(output_path, orient="records", indent=4)

    print("Products successfully extracted!")
    print(df.head())

    print(f"\nTotal products collected: {len(df)}")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()
