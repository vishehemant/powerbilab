// Power Query M Script - Load and Transform KPI Metrics Data

let
    Source = Csv.Document(
        File.Contents("C:\PowerBI\Finance-Project\datasets\kpi_metrics.csv"),
        [Delimiter=",", Columns=19, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"Date", type date},
        {"Year", Int64.Type},
        {"Month", Int64.Type},
        {"Month_Name", type text},
        {"Quarter", type text},
        {"Return_On_Equity_Pct", type number},
        {"Return_On_Assets_Pct", type number},
        {"Earnings_Per_Share", type number},
        {"Price_To_Earnings_Ratio", type number},
        {"Debt_To_Equity_Ratio", type number},
        {"Current_Ratio", type number},
        {"Quick_Ratio", type number},
        {"Net_Interest_Margin_Pct", type number},
        {"Cost_To_Income_Ratio_Pct", type number},
        {"Loan_To_Deposit_Ratio_Pct", type number},
        {"Non_Performing_Loan_Ratio_Pct", type number},
        {"Capital_Adequacy_Ratio_Pct", type number},
        {"Tier_1_Capital_Ratio_Pct", type number},
        {"Customer_Acquisition_Cost", type number},
        {"Customer_Lifetime_Value", type number},
        {"Revenue_Per_Employee", type number},
        {"Employee_Count", Int64.Type},
        {"Customer_Satisfaction_Score", type number},
        {"Digital_Adoption_Rate_Pct", type number}
    }),
    
    SortedRows = Table.Sort(ChangedTypes, {{"Date", Order.Ascending}})
in
    SortedRows
