// Power Query M Script - Load and Transform Profit & Loss Data

let
    Source = Csv.Document(
        File.Contents("C:\PowerBI\Finance-Project\datasets\profit_and_loss.csv"),
        [Delimiter=",", Columns=24, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"Date", type date},
        {"Year", Int64.Type},
        {"Month", Int64.Type},
        {"Month_Name", type text},
        {"Quarter", type text},
        {"Product_Line", type text},
        {"Gross_Revenue", type number},
        {"Discounts_Allowances", type number},
        {"Net_Revenue", type number},
        {"Cost_of_Goods_Sold", type number},
        {"Gross_Profit", type number},
        {"Gross_Margin_Pct", type number},
        {"OpEx_Selling", type number},
        {"OpEx_Administrative", type number},
        {"OpEx_Research_Development", type number},
        {"Total_Operating_Expenses", type number},
        {"Operating_Income", type number},
        {"Operating_Margin_Pct", type number},
        {"Interest_Income", type number},
        {"Interest_Expense", type number},
        {"Other_Income_Expense", type number},
        {"Earnings_Before_Tax", type number},
        {"Income_Tax", type number},
        {"Net_Income", type number},
        {"Net_Margin_Pct", type number}
    }),
    
    // Add profitability tier
    AddProfitTier = Table.AddColumn(ChangedTypes, "Profitability_Tier", 
        each if [Net_Margin_Pct] >= 20 then "High"
        else if [Net_Margin_Pct] >= 10 then "Medium"
        else if [Net_Margin_Pct] >= 0 then "Low"
        else "Loss", type text),
    
    SortedRows = Table.Sort(AddProfitTier, {{"Date", Order.Ascending}})
in
    SortedRows
