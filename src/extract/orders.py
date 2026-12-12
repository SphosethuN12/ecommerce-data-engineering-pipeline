from pathlib import Path

import pandas as pd
import requests


API_URL = "https://fakestoreapi.com/carts"


def extract_orders():
    response = requests.get(API_URL, timeout=30)

    response.raise_for_status()

    orders = response.json()

    df = pd.DataFrame(orders)

    return df


def main():
    df = extract_orders()

    output_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "raw"
        / "orders.json"
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_json(output_path, orient="records", indent=4)

    print("Orders successfully extracted!")
    print(df.head())

    print(f"\nTotal orders collected: {len(df)}")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()
