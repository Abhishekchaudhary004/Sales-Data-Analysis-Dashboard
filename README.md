# Sales Data Analysis Dashboard
Demo data is synthetic. Needs Python 3.10 or newer.

## Run (Windows)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python make_data.py
    streamlit run app.py
On Mac/Linux activate with: source venv/bin/activate
If PowerShell blocks activation, use Command Prompt.
Open http://localhost:8501

## Test
    pip install pytest
    python -m pytest

## Put it online
Push to GitHub, then on share.streamlit.io create an app with main file app.py.

## Own data
Columns: OrderID, Date, Region, Category, Product, Quantity, UnitPrice, UnitCost

## Power BI version (Power BI Desktop, Windows)
1. Load data with powerbi/query.m (change the file path).
2. Create the table and measures in powerbi/measures.dax.
3. Model view: link Calendar[Date] to Sales[Date], then mark Calendar as a date table.
4. Add cards (Revenue, Profit, Margin, Orders), a line chart (Calendar[Date], Revenue),
   bar charts (Category, Region), a product table and slicers.
5. Save as .pbix. For scheduled refresh, publish to Power BI Service; a local Excel file needs a gateway.
