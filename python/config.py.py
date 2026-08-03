from pathlib import Path

# --------------------------------------------------
# Project folders
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "dashboard"

# --------------------------------------------------
# Source files
# --------------------------------------------------

SUPPLIERS_FILE = DATA_DIR / "suppliers.xlsx"
BUYERS_FILE = DATA_DIR / "buyers.xlsx"
CATEGORIES_FILE = DATA_DIR / "categories.xlsx"
PURCHASE_ORDERS_FILE = DATA_DIR / "purchase_orders.xlsx"

# --------------------------------------------------
# Output
# --------------------------------------------------

OUTPUT_FILE = OUTPUT_DIR / "procurement_data.xlsx"