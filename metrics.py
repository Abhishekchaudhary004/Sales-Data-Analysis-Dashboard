import pandas as pd

REQUIRED = ["OrderID", "Date", "Region", "Category", "Product", "Quantity", "UnitPrice", "UnitCost"]

def load(source):
    df = pd.read_excel(source)
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {', '.join(missing)}")
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    for c in ["Quantity", "UnitPrice", "UnitCost"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=REQUIRED).drop_duplicates()
    if df.empty:
        raise ValueError("No valid rows found")
    df["Revenue"] = df.Quantity * df.UnitPrice
    df["Profit"] = df.Revenue - df.Quantity * df.UnitCost
    return df

def kpis(df):
    revenue, orders = df.Revenue.sum(), df.OrderID.nunique()
    return {"Revenue": revenue, "Profit": df.Profit.sum(), "Orders": orders,
            "Margin": df.Profit.sum() / revenue if revenue else 0,
            "AOV": revenue / orders if orders else 0}
