import random
from pathlib import Path
from datetime import datetime, timedelta

import numpy as np
import pandas as pd

# ==========================================================
# SMART PROCUREMENT ANALYTICS
# Version 1.1
# ==========================================================

print("=" * 65)
print("SMART PROCUREMENT ANALYTICS")
print("Version 1.1")
print("=" * 65)

# ==========================================================
# PROJECT PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_FILE = DATA_DIR / "purchase_orders.xlsx"

BUYERS_FILE = DATA_DIR / "buyers.xlsx"
SUPPLIERS_FILE = DATA_DIR / "suppliers.xlsx"
CATEGORIES_FILE = DATA_DIR / "categories.xlsx"

# ==========================================================
# RANDOM SEED
# ==========================================================

random.seed(42)
np.random.seed(42)

# ==========================================================
# REQUIRED COLUMNS
# ==========================================================

REQUIRED_BUYERS = [
    "Buyer_ID",
    "Buyer_Name",
    "Department",
    "Email"
]

REQUIRED_SUPPLIERS = [
    "Supplier_ID",
    "Supplier_Name",
    "Country",
    "Category",
    "Payment_Terms"
]

REQUIRED_CATEGORIES = [
    "Category_ID",
    "Category",
    "GL_Account"
]

# ==========================================================
# UNIVERSAL LOOKUP LOADER
# ==========================================================

def load_lookup(file_path, required_columns, table_name):
    """
    Generic lookup loader used by all lookup tables.
    """

    if not file_path.exists():
        raise FileNotFoundError(
            f"\n{table_name} not found:\n{file_path}"
        )

    df = pd.read_excel(file_path)

    # ------------------------------------------
    # Clean headers
    # ------------------------------------------

    df.columns = (
        df.columns
        .astype(str)
        .str.strip()
    )

    # ------------------------------------------
    # Remove completely blank rows
    # ------------------------------------------

    df = df.dropna(how="all")

    # ------------------------------------------
    # Empty file?
    # ------------------------------------------

    if df.empty:
        raise ValueError(
            f"{table_name} contains no data."
        )

    # ------------------------------------------
    # Required columns
    # ------------------------------------------

    missing = [
        col
        for col in required_columns
        if col not in df.columns
    ]

    if missing:

        raise ValueError(
            f"\n{table_name}\n"
            f"Missing columns:\n"
            f"{missing}\n\n"
            f"Found:\n"
            f"{list(df.columns)}"
        )

    # ------------------------------------------
    # Remove spaces from text fields
    # ------------------------------------------

    for col in df.columns:

        if df[col].dtype == "object":

            df[col] = (
                df[col]
                .astype(str)
                .str.strip()
            )

    # ------------------------------------------
    # Duplicate primary key?
    # ------------------------------------------

    key = required_columns[0]

    duplicates = df[key].duplicated().sum()

    if duplicates > 0:

        raise ValueError(
            f"{table_name} contains "
            f"{duplicates} duplicate {key} values."
        )

    return df

# ==========================================================
# LOOKUP TABLES
# ==========================================================

def load_buyers():

    return load_lookup(
        BUYERS_FILE,
        REQUIRED_BUYERS,
        "buyers.xlsx"
    )

def load_suppliers():

    return load_lookup(
        SUPPLIERS_FILE,
        REQUIRED_SUPPLIERS,
        "suppliers.xlsx"
    )

def load_categories():

    return load_lookup(
        CATEGORIES_FILE,
        REQUIRED_CATEGORIES,
        "categories.xlsx"
    )

# ==========================================================
# LOOKUP SUMMARY
# ==========================================================

def print_lookup_summary(
    buyers,
    suppliers,
    categories
):

    print("\nLookup Tables Loaded")
    print("-" * 22)

    print(f"Buyers     : {len(buyers)}")
    print(f"Suppliers  : {len(suppliers)}")
    print(f"Categories : {len(categories)}")

    print("-" * 22)

# ==========================================================
# PROCUREMENT SETTINGS
# ==========================================================

NUM_PURCHASE_ORDERS = 1500

START_DATE = datetime(2025, 1, 1)

END_DATE = datetime(2026, 12, 31)

CURRENCIES = [
    "USD",
    "EUR",
    "GBP",
    "KES"
]

PAYMENT_STATUS = [
    "Paid",
    "Pending",
    "Overdue"
]

APPROVAL_STATUS = [
    "Approved",
    "Pending",
    "Rejected"
]

# ==========================================================
# PURCHASE ORDER NUMBER
# ==========================================================

po_counter = 1

def generate_po_number():
    global po_counter

    po = f"PO-{datetime.now().year}-{po_counter:06d}"

    po_counter += 1

    return po


# ==========================================================
# MASTER LISTS
# ==========================================================

ENTITIES = [
    "NHG Kenya Ltd",
    "NHG Tanzania Ltd",
    "NHG Uganda Ltd",
    "NHG South Africa Ltd",
    "NHG USA Inc"
]

PURCHASE_TYPES = [
    "Goods",
    "Services",
    "CapEx"
]

CONTRACT_STATUS = [
    "Contracted",
    "Non-Contracted"
]

PROCUREMENT_STATUS = [
    "Ordered",
    "Delivered",
    "Partially Delivered",
    "Cancelled"
]

PAYMENT_TERMS = [
    "Immediate",
    "Net 15",
    "Net 30",
    "Net 45",
    "Net 60"
]


# ==========================================================
# DATE FUNCTIONS
# ==========================================================

def random_order_date():

    days = (END_DATE - START_DATE).days

    return START_DATE + timedelta(
        days=random.randint(0, days)
    )


def expected_delivery(order_date):

    return order_date + timedelta(
        days=random.randint(3, 30)
    )


def actual_delivery(expected_date):

    variance = random.randint(-2, 15)

    return expected_date + timedelta(
        days=variance
    )


# ==========================================================
# PROCUREMENT METRICS
# ==========================================================

def calculate_lead_time(
        order_date,
        delivery_date):

    return (
        delivery_date -
        order_date
    ).days


def on_time_delivery(
        expected_date,
        actual_date):

    if actual_date <= expected_date:
        return "Yes"

    return "No"


def budget_amount():

    return round(
        random.uniform(
            5000,
            500000
        ),
        2
    )


def purchase_amount():

    return round(
        random.uniform(
            2500,
            450000
        ),
        2
    )


def savings_amount(
        budget,
        purchase):

    return round(
        max(
            budget - purchase,
            0
        ),
        2
    )


# ==========================================================
# PURCHASE ORDER GENERATOR
# ==========================================================

def generate_purchase_order(
        suppliers,
        buyers,
        categories):

    supplier = suppliers.sample(1).iloc[0]

    buyer = buyers.sample(1).iloc[0]

    category = categories.sample(1).iloc[0]

    order_date = random_order_date()

    expected_date = expected_delivery(order_date)

    delivery_date = actual_delivery(expected_date)

    budget = budget_amount()

    amount = purchase_amount()

    return {

        "PO_Number":
            generate_po_number(),

        "Entity":
            random.choice(ENTITIES),

        "Department":
            buyer["Department"],

        "Currency":
            random.choice(CURRENCIES),

        "Supplier_ID":
            supplier["Supplier_ID"],

        "Supplier_Name":
            supplier["Supplier_Name"],

        "Buyer_ID":
            buyer["Buyer_ID"],

        "Buyer_Name":
            buyer["Buyer_Name"],

        "Category_ID":
            category["Category_ID"],

        "Category":
            category["Category"],

        "GL_Account":
            category["GL_Account"],

        "Purchase_Type":
            random.choice(PURCHASE_TYPES),

        "Order_Date":
            order_date,

        "Expected_Delivery":
            expected_date,

        "Delivery_Date":
            delivery_date,

        "Lead_Time_Days":
            calculate_lead_time(
                order_date,
                delivery_date
            ),

        "On_Time_Delivery":
            on_time_delivery(
                expected_date,
                delivery_date
            ),

        "Budget_Amount":
            budget,

        "Purchase_Amount":
            amount,

        "Savings":
            savings_amount(
                budget,
                amount
            ),

        "Approval_Status":
            random.choice(APPROVAL_STATUS),

        "Contract_Status":
            random.choice(CONTRACT_STATUS),

        "Procurement_Status":
            random.choice(PROCUREMENT_STATUS),

        "Payment_Terms":
            supplier["Payment_Terms"]
    }

# ==========================================================
# DATASET GENERATION
# ==========================================================

def build_dataset(buyers, suppliers, categories):

    records = []

    for _ in range(NUM_PURCHASE_ORDERS):

        records.append(
            generate_purchase_order(
                suppliers,
                buyers,
                categories
            )
        )

    df = pd.DataFrame(records)

    # --------------------------------------------------
    # Date columns
    # --------------------------------------------------

    date_columns = [
        "Order_Date",
        "Expected_Delivery",
        "Delivery_Date"
    ]

    for col in date_columns:
        df[col] = pd.to_datetime(df[col])

    # --------------------------------------------------
    # Numeric columns
    # --------------------------------------------------

    numeric_columns = [
        "Budget_Amount",
        "Purchase_Amount",
        "Savings",
        "Lead_Time_Days"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col])

    return df


# ==========================================================
# PROCUREMENT KPI SUMMARY
# ==========================================================

def print_dataset_summary(df):

    print("\nDataset Summary")
    print("-" * 30)

    print(f"Purchase Orders : {len(df):,}")

    print(f"Suppliers       : {df['Supplier_ID'].nunique()}")

    print(f"Buyers          : {df['Buyer_ID'].nunique()}")

    print(f"Categories      : {df['Category_ID'].nunique()}")

    print()

    print(f"Total Spend     : {df['Purchase_Amount'].sum():,.2f}")

    print(f"Budget          : {df['Budget_Amount'].sum():,.2f}")

    print(f"Total Savings   : {df['Savings'].sum():,.2f}")

    print(f"Average PO      : {df['Purchase_Amount'].mean():,.2f}")

    print(f"Average Lead Time : {df['Lead_Time_Days'].mean():.1f} days")

    on_time = (
        (df["On_Time_Delivery"] == "Yes")
        .mean()
        * 100
    )

    print(f"On-Time Delivery : {on_time:.1f}%")

    print("-" * 30)


# ==========================================================
# EXPORT TO EXCEL
# ==========================================================

def export_dataset(df):

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with pd.ExcelWriter(
        OUTPUT_FILE,
        engine="openpyxl"
    ) as writer:

        df.to_excel(
            writer,
            index=False,
            sheet_name="Purchase_Orders"
        )

    print()

    print("Dataset exported successfully.")

    print(OUTPUT_FILE)

    # ==========================================================
# MAIN
# ==========================================================

def main():

    print("\nLoading lookup tables...")

    buyers = load_buyers()
    suppliers = load_suppliers()
    categories = load_categories()

    print_lookup_summary(
        buyers,
        suppliers,
        categories
    )

    print("\nGenerating purchase orders...")

    dataset = build_dataset(
        buyers,
        suppliers,
        categories
    )

    print_dataset_summary(dataset)

    print("\nExporting dataset...")

    export_dataset(dataset)

    print("\n" + "=" * 65)
    print("SMART PROCUREMENT ANALYTICS COMPLETED SUCCESSFULLY")
    print("=" * 65)

    print(f"\nOutput file:")
    print(OUTPUT_FILE.resolve())

    print("\nDataset is ready for Power BI.")

    return dataset


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":

    try:

        main()

    except Exception as e:

        print("\n" + "=" * 65)
        print("ERROR")
        print("=" * 65)

        print(e)

        print("\nGenerator stopped.")

        raise