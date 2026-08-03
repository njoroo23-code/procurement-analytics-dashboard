from pathlib import Path
import random

import pandas as pd

# ==========================================================
# SMART PROCUREMENT ANALYTICS
# Lookup Table Generator
# Version 1.0
# ==========================================================

print("=" * 65)
print("SMART PROCUREMENT ANALYTICS")
print("LOOKUP TABLE GENERATOR")
print("=" * 65)

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

BUYERS_FILE = DATA_DIR / "buyers.xlsx"
SUPPLIERS_FILE = DATA_DIR / "suppliers.xlsx"
CATEGORIES_FILE = DATA_DIR / "categories.xlsx"

random.seed(42)

# ==========================================================
# MASTER DATA
# ==========================================================

FIRST_NAMES = [
    "Peter","Grace","John","Mary","David","Faith","James",
    "Mercy","Daniel","Brian","Kevin","Esther","Joseph",
    "Rose","Paul","Lilian","Michael","Susan","Andrew",
    "Naomi","Samuel","Irene","George","Alice","Patrick",
    "Diana","Martin","Lucy","Victor","Janet"
]

LAST_NAMES = [
    "Njoroge","Wanjiku","Kamau","Otieno","Mwangi",
    "Kiptoo","Omondi","Kimani","Kariuki","Mutiso",
    "Ndungu","Maina","Kibet","Muthoni","Chebet"
]

DEPARTMENTS = [
    "Procurement",
    "Finance",
    "Operations",
    "IT",
    "Human Resources",
    "Marketing",
    "Engineering",
    "Legal",
    "Facilities",
    "Supply Chain"
]

CATEGORIES = [
    ("Office Supplies",510100),
    ("IT Hardware",510200),
    ("Software Licenses",510300),
    ("Marketing",510400),
    ("Professional Services",510500),
    ("Furniture",510600),
    ("Travel",510700),
    ("Training",510800),
    ("Utilities",510900),
    ("Cleaning Services",511000),
    ("Security",511100),
    ("Telecommunications",511200),
    ("Packaging",511300),
    ("Warehouse Equipment",511400),
    ("Vehicle Maintenance",511500),
    ("Printing",511600),
    ("PPE",511700),
    ("Medical Supplies",511800),
    ("Construction Materials",511900),
    ("Consulting",512000),
    ("Cloud Services",512100),
    ("Licensing",512200),
    ("Insurance",512300),
    ("Recruitment",512400),
    ("Events",512500)
]

COUNTRIES = [
    "Kenya",
    "Uganda",
    "Tanzania",
    "Rwanda",
    "South Africa",
    "United Kingdom",
    "Germany",
    "India",
    "China",
    "United Arab Emirates"
]

PAYMENT_TERMS = [
    "Immediate",
    "Net 15",
    "Net 30",
    "Net 45",
    "Net 60"
]

# ==========================================================
# BUYERS
# ==========================================================

def generate_buyers():

    buyers = []

    for i in range(1, 31):

        first = random.choice(FIRST_NAMES)
        last = random.choice(LAST_NAMES)

        name = f"{first} {last}"

        buyers.append({

            "Buyer_ID": f"B{i:03d}",

            "Buyer_Name": name,

            "Department": random.choice(DEPARTMENTS),

            "Email": (
                first.lower() +
                "." +
                last.lower() +
                "@nhg.com"
            )

        })

    return pd.DataFrame(buyers)


# ==========================================================
# CATEGORIES
# ==========================================================

def generate_categories():

    rows = []

    for i, item in enumerate(CATEGORIES, start=1):

        category, gl = item

        rows.append({

            "Category_ID": f"CAT{i:03d}",

            "Category": category,

            "GL_Account": gl

        })

    return pd.DataFrame(rows)


# ==========================================================
# SUPPLIERS
# ==========================================================

SUPPLIER_PREFIXES = [
    "Global",
    "Prime",
    "Elite",
    "United",
    "Blue",
    "Metro",
    "East",
    "West",
    "Modern",
    "Apex",
    "Pioneer",
    "Vertex"
]

SUPPLIER_SUFFIXES = [
    "Technologies",
    "Solutions",
    "Supplies",
    "Industries",
    "Holdings",
    "Traders",
    "Services",
    "Logistics",
    "Limited",
    "Group"
]


def generate_suppliers():

    suppliers = []

    category_names = [
        c[0]
        for c in CATEGORIES
    ]

    for i in range(1, 61):

        supplier_name = (
            random.choice(SUPPLIER_PREFIXES)
            + " "
            + random.choice(SUPPLIER_SUFFIXES)
        )

        suppliers.append({

            "Supplier_ID":
                f"SUP{i:03d}",

            "Supplier_Name":
                supplier_name,

            "Country":
                random.choice(COUNTRIES),

            "Category":
                random.choice(category_names),

            "Payment_Terms":
                random.choice(PAYMENT_TERMS)

        })

    return pd.DataFrame(suppliers)

# ==========================================================
# SAVE LOOKUP TABLES
# ==========================================================

def save_lookup_tables():

    print("\nGenerating lookup tables...")

    buyers = generate_buyers()
    suppliers = generate_suppliers()
    categories = generate_categories()

    buyers.to_excel(
        BUYERS_FILE,
        index=False
    )

    suppliers.to_excel(
        SUPPLIERS_FILE,
        index=False
    )

    categories.to_excel(
        CATEGORIES_FILE,
        index=False
    )

    print("\nLookup tables created successfully.")
    print("-" * 45)

    print(f"Buyers     : {len(buyers)}")
    print(f"Suppliers  : {len(suppliers)}")
    print(f"Categories : {len(categories)}")

    print("-" * 45)

    print("\nFiles saved to:")

    print(BUYERS_FILE)
    print(SUPPLIERS_FILE)
    print(CATEGORIES_FILE)


# ==========================================================
# MAIN
# ==========================================================

def main():

    print("\nCreating Procurement Master Data...")

    save_lookup_tables()

    print("\n" + "=" * 65)
    print("LOOKUP TABLE GENERATION COMPLETED")
    print("=" * 65)

    print("\nYou can now run:")

    print("\npython generate_procurement_data.py")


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

        raise