"""Creates data/sales.xlsx with synthetic demo sales."""
import random
from datetime import date, timedelta
from pathlib import Path
import pandas as pd

PRODUCTS = {"Electronics": [("Laptop", 55000), ("Headphones", 2500), ("Monitor", 12000)],
            "Furniture": [("Chair", 4500), ("Desk", 9000)],
            "Office Supplies": [("Notebook", 80), ("Printer Paper", 350)]}

def build(n=2000, seed=42):
    r, rows = random.Random(seed), []
    for i in range(n):
        cat = r.choice(list(PRODUCTS))
        product, price = r.choice(PRODUCTS[cat])
        qty = r.randint(1, 8)
        rows.append({"OrderID": f"ORD{i+1:05d}", "Date": date(2024, 1, 1) + timedelta(r.randrange(731)),
                     "Region": r.choice(["North", "South", "East", "West"]), "Category": cat,
                     "Product": product, "Quantity": qty, "UnitPrice": price,
                     "UnitCost": round(price * r.uniform(.6, .85))})
    return pd.DataFrame(rows).sort_values("Date")

if __name__ == "__main__":
    out = Path(__file__).parent / "data" / "sales.xlsx"
    build().to_excel(out, index=False, sheet_name="Sales")
    print("Created", out)
