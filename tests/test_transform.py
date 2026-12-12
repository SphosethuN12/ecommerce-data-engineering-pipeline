import pandas as pd

from src.transform.transform import calculate_sales, clean_data


# TEST 1: Check whether sales calculations are correct
def test_calculate_sales():
    data = {
        "quantity": [2, 3],
        "price": [100.00, 50.00]
    }

    df = pd.DataFrame(data)

    result = calculate_sales(df)

    assert result["line_total"].tolist() == [200.00, 150.00]


# TEST 2: Check whether sensitive customer information is removed
def test_clean_data_removes_sensitive_information():
    orders = pd.DataFrame({
        "id": [1],
        "userId": [1],
        "date": ["2020-03-02"],
        "products": [[{"productId": 1, "quantity": 2}]],
        "__v": [0]
    })

    customers = pd.DataFrame({
        "id": [1],
        "password": ["secret123"],
        "username": ["john"],
        "phone": ["123456"],
        "name.firstname": ["John"],
        "name.lastname": ["Doe"]
    })

    products = pd.DataFrame({
        "id": [1],
        "title": ["Test product"],
        "description": ["Test description"],
        "image": ["test.jpg"]
    })

    cleaned_orders, cleaned_customers, cleaned_products = clean_data(
        orders, customers, products
    )

    assert "password" not in cleaned_customers.columns
    assert "username" not in cleaned_customers.columns
    assert "phone" not in cleaned_customers.columns

    assert "description" not in cleaned_products.columns
    assert "image" not in cleaned_products.columns

    assert "date" in cleaned_orders.columns
    assert pd.api.types.is_datetime64_any_dtype(cleaned_orders["date"])

# TEST 3: Check whether missing values are detected
def test_check_missing_values():
    from src.transform.transform import check_missing_values

    data = {
        "product": ["Laptop", "Phone", "Tablet"],
        "quantity": [2, None, 5]
    }

    df = pd.DataFrame(data)

    result = check_missing_values(df)

    assert result["product"] == 0
    assert result["quantity"] == 1

    # TEST 4: Check whether duplicate rows are detected
def test_check_duplicates():
    from src.transform.transform import check_duplicates

    data = {
        "order_id": [1, 2, 2],
        "product": ["Laptop", "Phone", "Phone"],
        "quantity": [2, 1, 1]
    }

    df = pd.DataFrame(data)

    result = check_duplicates(df)

    assert result == 1

    # TEST 5: Check whether invalid quantities are detected
def test_check_invalid_quantities():
    from src.transform.transform import check_invalid_quantities

    data = {
        "product": ["Laptop", "Phone", "Tablet"],
        "quantity": [2, 0, -5]
    }

    df = pd.DataFrame(data)

    result = check_invalid_quantities(df)

    assert len(result) == 2
    assert (result["quantity"] <= 0).all()

    # TEST 6: Check whether unmatched customers and products are detected
def test_check_unmatched_records():
    from src.transform.transform import check_unmatched_records

    data = {
        "first_name": ["John", None, "David"],
        "product_name": ["Laptop", "Phone", None]
    }

    df = pd.DataFrame(data)

    unmatched_customers, unmatched_products = check_unmatched_records(df)

    assert unmatched_customers == 1
    assert unmatched_products == 1


# TEST 7: Check whether critical data errors stop the pipeline
def test_validate_data_rejects_invalid_quantities():
    import pytest
    from src.transform.transform import validate_data

    data = {
        "customer_id": [1, 2],
        "product_id": [1, 2],
        "quantity": [2, -5]
    }

    df = pd.DataFrame(data)

    with pytest.raises(ValueError, match="Invalid quantities detected"):
        validate_data(df)
