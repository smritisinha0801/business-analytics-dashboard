import pandas as pd
import numpy as np
from pathlib import Path

# Paths

BASE_DIR = Path(__file__).resolve().parent
RAW_DATA = BASE_DIR / "data" / "raw"
PROCESSED_DATA = BASE_DIR / "data" / "processed"

PROCESSED_DATA.mkdir(parents=True, exist_ok=True)


# Date Parser (multiple formats)


def parse_date(val):

    formats = ["%Y-%m-%d", "%d/%m/%Y", "%m-%d-%Y"]

    for fmt in formats:
        try:
            return pd.to_datetime(val, format=fmt)
        except:
            continue

    return pd.NaT


# Email Validation

def validate_email(email):

    if pd.isna(email):
        return False

    email = str(email)

    if "@" in email and "." in email:
        return True

    return False


# Load CSV with error handling

def load_csv(file_path):

    try:
        df = pd.read_csv(file_path)
        return df

    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return pd.DataFrame()

    except pd.errors.EmptyDataError:
        print(f"File empty: {file_path}")
        return pd.DataFrame()


# Clean Customers


def clean_customers(df):

    df_before = df.copy()

    # strip whitespace
    df["name"] = df["name"].astype(str).str.strip()
    df["region"] = df["region"].astype(str).str.strip()

    # lowercase emails
    df["email"] = df["email"].str.lower()

    # email validation
    df["is_valid_email"] = df["email"].apply(validate_email)

    # parse signup date
    df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")

    # remove duplicates keep latest signup_date
    df = df.sort_values("signup_date").drop_duplicates(
        subset="customer_id",
        keep="last"
    )

    # fill missing region
    df["region"] = df["region"].replace("nan", np.nan)
    df["region"] = df["region"].fillna("Unknown")

    cleaning_report(df_before, df, "Customers")

    return df


# Clean Orders

def clean_orders(df):

    df_before = df.copy()

    # parse dates
    df["order_date"] = df["order_date"].apply(parse_date)

    # drop rows where both customer_id and order_id null
    df = df.dropna(subset=["order_id", "customer_id"], how="all")

    # normalize status
    status_map = {
        "completed": "completed",
        "done": "completed",
        "pending": "pending",
        "canceled": "cancelled",
        "cancelled": "cancelled",
        "refunded": "refunded"
    }

    df["status"] = df["status"].str.lower().map(status_map)

    # fill missing amount using product median
    df["amount"] = df["amount"].astype(float)

    df["amount"] = df.groupby("product")["amount"].transform(
        lambda x: x.fillna(x.median())
    )

    # create year month column
    df["order_year_month"] = df["order_date"].dt.to_period("M").astype(str)

    cleaning_report(df_before, df, "Orders")

    return df

def cleaning_report(df_before, df_after, name):

    print(f"\n {name} Cleaning Report")

    print("Rows before:", len(df_before))
    print("Rows after:", len(df_after))
    print("Rows removed:", len(df_before) - len(df_after))

    print("\nNull counts BEFORE cleaning")
    print(df_before.isnull().sum())

    print("\nNull counts AFTER cleaning")
    print(df_after.isnull().sum())

    duplicates = df_before.duplicated().sum()

    print("\nDuplicate rows found:", duplicates)


# Main Function

def main():

    customers = load_csv(RAW_DATA / "customers.csv")
    orders = load_csv(RAW_DATA / "orders.csv")

    customers_clean = clean_customers(customers)
    orders_clean = clean_orders(orders)

    customers_clean.to_csv(
        PROCESSED_DATA / "customers_clean.csv",
        index=False
    )

    orders_clean.to_csv(
        PROCESSED_DATA / "orders_clean.csv",
        index=False
    )

    print("\nCleaning completed.")
    print("Files saved in data/processed/")



if __name__ == "__main__":
    main()