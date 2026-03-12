import pandas as pd
from pathlib import Path
from pandas.errors import EmptyDataError

# CONFIGURATION
BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
PROCESSED_DIR = DATA_DIR / "processed"
RAW_DIR = DATA_DIR / "raw"

CUSTOMERS_FILE = PROCESSED_DIR / "customers_clean.csv"
ORDERS_FILE = PROCESSED_DIR / "orders_clean.csv"
PRODUCTS_FILE = RAW_DIR / "products.csv"

OUTPUT_DIR = PROCESSED_DIR

# SAFE DATA LOADER

def load_csv(file_path):
    try:
        df = pd.read_csv(file_path)
        print(f"Loaded {file_path.name} ({len(df)} rows)")
        return df

    except FileNotFoundError:
        print(f"ERROR: File not found -> {file_path}")
        raise

    except EmptyDataError:
        print(f"ERROR: File is empty -> {file_path}")
        raise

# MAIN ANALYSIS
def main():

    # Load datasets
    customers = load_csv(CUSTOMERS_FILE)
    orders = load_csv(ORDERS_FILE)
    products = load_csv(PRODUCTS_FILE)

    print("\nMerging datasets...\n")

    # MERGE 1
    orders_with_customers = pd.merge(
        orders,
        customers,
        on="customer_id",
        how="left"
    )

    # Report missing customers
    missing_customers = orders_with_customers["name"].isna().sum()

    print(f"Orders without matching customer: {missing_customers}")

    # MERGE 2
    full_data = pd.merge(
        orders_with_customers,
        products,
        left_on="product",
        right_on="product_name",
        how="left"
    )

    missing_products = full_data["product_name"].isna().sum()

    print(f"Orders without matching product: {missing_products}")


    # FILTER COMPLETED ORDERS
    completed_orders = full_data[
        full_data["status"] == "completed"
    ].copy()


    # MONTHLY REVENUE TREND
    monthly_revenue = (
        completed_orders
        .groupby("order_year_month")["amount"]
        .sum()
        .reset_index()
        .rename(columns={"amount": "total_revenue"})
        .sort_values("order_year_month")
    )

    monthly_revenue.to_csv(
        OUTPUT_DIR / "monthly_revenue.csv",
        index=False
    )

    print("Saved monthly_revenue.csv")


    #  TOP CUSTOMERS
    top_customers = (
        completed_orders
        .groupby(["customer_id", "name", "region"])["amount"]
        .sum()
        .reset_index()
        .rename(columns={"amount": "total_spend"})
        .sort_values("total_spend", ascending=False)
        .head(10)
    )


    # CHURN CALCULATION
    latest_date = pd.to_datetime(completed_orders["order_date"]).max()

    last_orders = (
        completed_orders
        .groupby("customer_id")["order_date"]
        .max()
        .reset_index()
    )

    last_orders["order_date"] = pd.to_datetime(last_orders["order_date"])

    last_orders["days_since_last_order"] = (
        latest_date - last_orders["order_date"]
    ).dt.days

    last_orders["churned"] = last_orders["days_since_last_order"] > 90

    # merge churn flag
    top_customers = pd.merge(
        top_customers,
        last_orders[["customer_id", "churned"]],
        on="customer_id",
        how="left"
    )

    top_customers.to_csv(
        OUTPUT_DIR / "top_customers.csv",
        index=False
    )

    print("Saved top_customers.csv")


    #  CATEGORY PERFORMANCE
    category_performance = (
        completed_orders
        .groupby("category")
        .agg(
            total_revenue=("amount", "sum"),
            avg_order_value=("amount", "mean"),
            number_of_orders=("order_id", "count")
        )
        .reset_index()
        .sort_values("total_revenue", ascending=False)
    )

    category_performance.to_csv(
        OUTPUT_DIR / "category_performance.csv",
        index=False
    )

    print("Saved category_performance.csv")


    # REGIONAL ANALYSIS
    region_customers = customers.groupby("region")["customer_id"].nunique()

    region_orders = completed_orders.groupby("region")["order_id"].count()

    region_revenue = completed_orders.groupby("region")["amount"].sum()

    regional_analysis = pd.concat(
        [region_customers, region_orders, region_revenue],
        axis=1
    ).reset_index()

    regional_analysis.columns = [
        "region",
        "num_customers",
        "num_orders",
        "total_revenue"
    ]

    regional_analysis["avg_revenue_per_customer"] = (
        regional_analysis["total_revenue"]
        / regional_analysis["num_customers"]
    )

    regional_analysis.to_csv(
        OUTPUT_DIR / "regional_analysis.csv",
        index=False
    )

    print("Saved regional_analysis.csv")

    print("\nAnalysis Complete!")


# RUN SCRIPT
if __name__ == "__main__":
    main()