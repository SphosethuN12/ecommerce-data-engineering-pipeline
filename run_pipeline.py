
import subprocess
import sys


def run_step(step_name, command):
    print(f"\n========== {step_name} ==========")

    result = subprocess.run(command, check=False)

    if result.returncode != 0:
        print(f"\nERROR: {step_name} failed!")
        sys.exit(result.returncode)

    print(f"\nSUCCESS: {step_name} completed!")


def main():
    print("\nSTARTING E-COMMERCE DATA PIPELINE")

    # Step 1: Extract orders
    run_step(
        "EXTRACT ORDERS",
        [sys.executable, "-m", "src.extract.orders"]
    )

    # Step 2: Extract customers
    run_step(
        "EXTRACT CUSTOMERS",
        [sys.executable, "-m", "src.extract.customers"]
    )

    # Step 3: Extract products
    run_step(
        "EXTRACT PRODUCTS",
        [sys.executable, "-m", "src.extract.products"]
    )

    # Step 4: Transform data
    run_step(
        "DATA TRANSFORMATION",
        [sys.executable, "-m", "src.transform.transform"]
    )

    # Step 5: Load into SQLite
    run_step(
        "DATABASE LOADING",
        [sys.executable, "-m", "src.load.load"]
    )

    print("\n========== PIPELINE COMPLETED SUCCESSFULLY ==========")


if __name__ == "__main__":
    main()
