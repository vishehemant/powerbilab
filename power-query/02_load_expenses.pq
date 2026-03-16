// Power Query M Script - Load and Transform Expenses Data

let
    Source = Csv.Document(
        File.Contents("C:\PowerBI\Finance-Project\datasets\expenses.csv"),
        [Delimiter=",", Columns=14, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"Date", type date},
        {"Year", Int64.Type},
        {"Month", Int64.Type},
        {"Month_Name", type text},
        {"Quarter", type text},
        {"Department", type text},
        {"Cost_Center", type text},
        {"Expense_Category", type text},
        {"Expense_Actual", type number},
        {"Expense_Budget", type number},
        {"Variance", type number},
        {"Variance_Pct", type number},
        {"Is_Capital_Expense", type logical},
        {"Approval_Status", type text}
    }),
    
    // Categorize expense types
    AddExpenseType = Table.AddColumn(ChangedTypes, "Expense_Type", 
        each if [Is_Capital_Expense] then "Capital" else "Operating", type text),
    
    // Add variance status
    AddVarianceStatus = Table.AddColumn(AddExpenseType, "Variance_Status", 
        each if [Variance_Pct] <= -10 then "Significantly Under"
        else if [Variance_Pct] <= -5 then "Under Budget"
        else if [Variance_Pct] <= 5 then "On Track"
        else if [Variance_Pct] <= 10 then "Over Budget"
        else "Significantly Over", type text),
    
    SortedRows = Table.Sort(AddVarianceStatus, {{"Date", Order.Ascending}})
in
    SortedRows
