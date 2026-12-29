from pathlib import Path
import plotly.express as px
import streamlit as st
from metrics import load, kpis

DATA = Path(__file__).parent / "data" / "sales.xlsx"
st.set_page_config(page_title="Sales Dashboard", layout="wide")

@st.cache_data
def read_file(path, modified):  # cache resets when the file changes
    return load(path)

upload = st.sidebar.file_uploader("Upload your sales Excel file", type="xlsx")

@st.fragment(run_every="30s")
def dashboard():
    try:
        if upload:
            upload.seek(0)
            df = load(upload)
        else:
            df = read_file(str(DATA), DATA.stat().st_mtime)
    except FileNotFoundError:
        st.error("data/sales.xlsx not found. Run: python make_data.py")
        return
    except Exception as e:
        st.error(f"Could not read the file. {e}")
        return

    st.title("Sales performance")
    if not upload:
        st.caption("Reading data/sales.xlsx, refreshed every 30 seconds.")
    a, b, c = st.columns(3)
    start_end = a.date_input("Date range", (df.Date.min().date(), df.Date.max().date()))
    regions = b.multiselect("Region", sorted(df.Region.unique()), placeholder="All regions")
    cats = c.multiselect("Category", sorted(df.Category.unique()), placeholder="All categories")

    if len(start_end) == 2:
        df = df[df.Date.dt.date.between(*start_end)]
    if regions:
        df = df[df.Region.isin(regions)]
    if cats:
        df = df[df.Category.isin(cats)]
    if df.empty:
        st.info("No sales match these filters. Widen the date range or clear a filter.")
        return

    k = kpis(df)
    for col, (label, value) in zip(st.columns(5), [
            ("Revenue", f"₹{k['Revenue']:,.0f}"), ("Profit", f"₹{k['Profit']:,.0f}"),
            ("Profit margin", f"{k['Margin']:.1%}"), ("Orders", f"{k['Orders']:,}"),
            ("Average order value", f"₹{k['AOV']:,.0f}")]):
        col.metric(label, value)

    monthly = df.groupby(df.Date.dt.to_period("M").dt.to_timestamp())[["Revenue", "Profit"]].sum()
    st.subheader("Monthly trend")
    st.plotly_chart(px.line(monthly, markers=True))
    left, right = st.columns(2)
    for col, field, title in [(left, "Category", "Revenue by category"), (right, "Region", "Revenue by region")]:
        col.subheader(title)
        col.plotly_chart(px.bar(df.groupby(field, as_index=False).Revenue.sum(), x=field, y="Revenue"))
    st.subheader("Top products")
    top = df.groupby("Product")[["Quantity", "Revenue", "Profit"]].sum().nlargest(10, "Revenue")
    st.dataframe(top)
    st.download_button("Download filtered data", df.to_csv(index=False), "filtered_sales.csv", "text/csv")

dashboard()
