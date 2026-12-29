// Power BI > Get data > Blank query > Advanced Editor. Name the query "Sales". Edit the path.
let
    Source = Excel.Workbook(File.Contents("C:\sales-dashboard\data\sales.xlsx"), null, true),
    Sheet = Source{[Item="Sales",Kind="Sheet"]}[Data],
    Headers = Table.PromoteHeaders(Sheet),
    Typed = Table.TransformColumnTypes(Headers, {{"OrderID", type text}, {"Date", type date},
        {"Region", type text}, {"Category", type text}, {"Product", type text},
        {"Quantity", Int64.Type}, {"UnitPrice", type number}, {"UnitCost", type number}})
in
    Typed
