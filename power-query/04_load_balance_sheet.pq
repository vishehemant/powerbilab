// Power Query M Script - Load and Transform Balance Sheet Data

let
    Source = Csv.Document(
        File.Contents("C:\PowerBI\Finance-Project\datasets\balance_sheet.csv"),
        [Delimiter=",", Columns=29, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"Date", type date},
        {"Year", Int64.Type},
        {"Quarter", type text},
        {"Cash_And_Equivalents", type number},
        {"Short_Term_Investments", type number},
        {"Accounts_Receivable", type number},
        {"Inventory", type number},
        {"Prepaid_Expenses", type number},
        {"Total_Current_Assets", type number},
        {"Property_Plant_Equipment", type number},
        {"Intangible_Assets", type number},
        {"Goodwill", type number},
        {"Long_Term_Investments", type number},
        {"Total_Non_Current_Assets", type number},
        {"Total_Assets", type number},
        {"Accounts_Payable", type number},
        {"Short_Term_Debt", type number},
        {"Accrued_Liabilities", type number},
        {"Total_Current_Liabilities", type number},
        {"Long_Term_Debt", type number},
        {"Deferred_Tax_Liabilities", type number},
        {"Total_Non_Current_Liabilities", type number},
        {"Total_Liabilities", type number},
        {"Common_Stock", type number},
        {"Retained_Earnings", type number},
        {"Other_Equity", type number},
        {"Total_Shareholders_Equity", type number},
        {"Current_Ratio", type number},
        {"Debt_To_Equity", type number},
        {"Quick_Ratio", type number}
    }),
    
    // Add working capital
    AddWorkingCapital = Table.AddColumn(ChangedTypes, "Working_Capital", 
        each [Total_Current_Assets] - [Total_Current_Liabilities], type number),
    
    // Add total debt
    AddTotalDebt = Table.AddColumn(AddWorkingCapital, "Total_Debt", 
        each [Short_Term_Debt] + [Long_Term_Debt], type number),
    
    // Add liquidity status
    AddLiquidityStatus = Table.AddColumn(AddTotalDebt, "Liquidity_Status", 
        each if [Current_Ratio] >= 2 then "Strong"
        else if [Current_Ratio] >= 1.5 then "Adequate"
        else if [Current_Ratio] >= 1 then "Tight"
        else "Critical", type text),
    
    SortedRows = Table.Sort(AddLiquidityStatus, {{"Date", Order.Ascending}})
in
    SortedRows
