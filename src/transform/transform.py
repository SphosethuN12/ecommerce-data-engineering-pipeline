from pathlib import Path

import pandas as pd


# Find the main project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Define the raw data directory
RAW_DIR = BASE_DIR / "data" / "raw"

# Define the processed data directory
PROCESSED_DIR = BASE_DIR / "data" / "processed"


def load_raw_data():
    orders = pd.read_json(RAW_DIR / "orders.json")

    customers = pd.read_json(RAW_DIR / "customers.json")

    products = pd.read_json(RAW_DIR / "products.json")

    return orders, customers, products


def clean_data(orders, customers, products):

    # Remove unnecessary API metadata
    orders = orders.drop(columns=["__v"], errors="ignore")

    customers = customers.drop(
        columns=["__v", "password", "username", "phone",
                 "address.geolocation.lat",
                 "address.geolocation.long",
                 "address.street",
                 "address.number",
                 "address.zipcode"],
        errors="ignore"
    )

    products = products.drop(columns=["description", "image"], errors="ignore")

    # Convert order dates into proper datetime values
    orders["date"] = pd.to_datetime(orders["date"], errors="coerce")

    # Rename columns to make their meaning clearer
    orders = orders.rename(columns={
        "id": "order_id",
        "userId": "customer_id"
    })

    customers = customers.rename(columns={
        "id": "customer_id",
        "name.firstname": "first_name",
        "name.lastname": "last_name",
        "address.city": "city"
    })

    products = products.rename(columns={
        "id": "product_id",
        "title": "product_name",
        "rating.rate": "average_rating",
        "rating.count": "rating_count"
    })

    return orders, customers, products


def explode_orders(orders):

    # Turn each product inside an order into its own row
    orders = orders.explode("products").reset_index(drop=True)

    # Extract product ID and quantity from each product
    product_details = pd.json_normalize(orders["products"])

    # Combine the extracted details with the order information
    orders = orders.drop(columns=["products"])

    orders = pd.concat(
        [orders, product_details],
        axis=1
    )

    # Rename productId to product_id
    orders = orders.rename(columns={
        "productId": "product_id"
    })

    return orders


def join_data(orders, customers, products):

    # Join orders with customer information
    orders = orders.merge(
        customers,
        on="customer_id",
        how="left"
    )

    # Join orders with product information
    orders = orders.merge(
        products,
        on="product_id",
        how="left"
    )

    return orders


def calculate_sales(orders):

    # Calculate the total value of each order line
    orders["line_total"] = (
        orders["quantity"] * orders["price"]
    )

    # Round monetary values to two decimal places
    orders["line_total"] = orders["line_total"].round(2)

    # Rename price to unit_price
    orders = orders.rename(columns={
        "price": "unit_price"
    })

    return orders


def save_processed_data(orders):

    # Select only the columns needed for analysis
    final_columns = [
        "order_id",
        "customer_id",
        "date",
        "product_id",
        "product_name",
        "category",
        "quantity",
        "unit_price",
        "line_total",
        "first_name",
        "last_name",
        "city"
    ]

    orders = orders[final_columns].copy()

    # Create the processed data folder if it doesn't exist
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    # Save the final dataset as a CSV file
    output_path = PROCESSED_DIR / "sales_data.csv"

    orders.to_csv(output_path, index=False)

    print("Data transformation completed!")
    print(f"Total order lines: {len(orders)}")
    print(f"Saved to: {output_path}")

    print("\nProcessed data preview:")
    print(orders.head().to_string(index=False))


def validate_data(df):
    errors = []

    if df["customer_id"].isnull().any():
        errors.append("Missing customer IDs detected")

    if df["product_id"].isnull().any():
        errors.append("Missing product IDs detected")

    if (df["quantity"] <= 0).any():
        errors.append("Invalid quantities detected")

    if errors:
        raise ValueError(
            "DATA QUALITY FAILURE: " + ", ".join(errors)
        )

    print("\nData validation successful!")
   
def main():

    # Step 1: Load the raw datasets
    orders, customers, products = load_raw_data()

    # Step 2: Clean the datasets
    orders, customers, products = clean_data(
        orders, customers, products
    )

    # Step 3: Explode nested products
    orders = explode_orders(orders)

    # Step 4: Join customers and products
    orders = join_data(orders, customers, products)

    validate_data(orders)

    
    run_data_quality_checks(orders)


   # Step 5: Calculate sales
    orders = calculate_sales(orders)

    # Step 6: Save the processed dataset
    save_processed_data(orders)


def check_missing_values(df):
    missing_values = df.isnull().sum()

    print("\nMissing values per column:")
    print(missing_values)

    return missing_values

def check_duplicates(df):
    duplicate_count = df.duplicated().sum()

    print("\nDuplicate rows found:")
    print(duplicate_count)

    return duplicate_count

def check_invalid_quantities(df):
    invalid_quantities = df[df["quantity"] <= 0]

    print("\nInvalid quantities found:")
    print(len(invalid_quantities))

    return invalid_quantities


def check_unmatched_records(df):
    unmatched_customers = df["first_name"].isnull().sum()
    unmatched_products = df["product_name"].isnull().sum()

    print("\nUnmatched customer records:")
    print(unmatched_customers)

    print("\nUnmatched product records:")
    print(unmatched_products)

    return unmatched_customers, unmatched_products

def run_data_quality_checks(df):
    print("\n========== DATA QUALITY REPORT ==========")

    check_missing_values(df)
    check_duplicates(df)
    check_invalid_quantities(df)
    check_unmatched_records(df)

    print("\n========== QUALITY CHECKS COMPLETE ==========")


if __name__ == "__main__":
    main()

 
