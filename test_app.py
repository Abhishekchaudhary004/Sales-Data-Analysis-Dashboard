from streamlit.testing.v1 import AppTest
from metrics import load, kpis

def test_kpis():
    df = load("data/sales.xlsx")
    k = kpis(df)
    assert k["Revenue"] == (df.Quantity * df.UnitPrice).sum() and 0 < k["Margin"] < 1

def test_app_runs():
    at = AppTest.from_file("app.py", default_timeout=60).run()
    assert not at.exception and not at.error and len(at.metric) == 5
