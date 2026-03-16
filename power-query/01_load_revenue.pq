// Power Query M Script - Load and Transform Revenue Data
// Usage: In Power BI Desktop > Home > Transform Data > New Source > Text/CSV
// Then paste this in the Advanced Editor

let
    // Update this path to where you saved the CSV files
    Source = Csv.Document(
        File.Contents("C:\PowerBI\Finance-Project\datasets\revenue.csv"),
        [Delimiter=",", Columns=16, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    // Set column data types
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"Date", type date},
        {"Year", Int64.Type},
        {"Month", Int64.Type},
        {"Month_Name", type text},
        {"Quarter", type text},
        {"Product_Line", type text},
        {"Region", type text},
        {"Customer_Segment", type text},
        {"Revenue_Actual", type number},
        {"Revenue_Budget", type number},
        {"Revenue_Forecast", type number},
        {"Transaction_Count", Int64.Type},
        {"Avg_Transaction_Value", type number},
        {"New_Customers", Int64.Type},
        {"Returning_Customers", Int64.Type},
        {"Currency", type text}
    }),
    
    // Add computed columns
    AddVariance = Table.AddColumn(ChangedTypes, "Budget_Variance", 
        each [Revenue_Actual] - [Revenue_Budget], type number),
    
    AddVariancePct = Table.AddColumn(AddVariance, "Budget_Variance_Pct", 
        each if [Revenue_Budget] = 0 then 0 else ([Revenue_Actual] - [Revenue_Budget]) / [Revenue_Budget], 
        type number),
    
    AddTotalCustomers = Table.AddColumn(AddVariancePct, "Total_Customers", 
        each [New_Customers] + [Returning_Customers], Int64.Type),
    
    AddOnBudget = Table.AddColumn(AddTotalCustomers, "On_Budget", 
        each if [Budget_Variance_Pct] >= -0.05 and [Budget_Variance_Pct] <= 0.05 then "On Track"
        else if [Budget_Variance_Pct] > 0.05 then "Above Budget"
        else "Below Budget", type text),
    
    // Sort by date
    SortedRows = Table.Sort(AddOnBudget, {{"Date", Order.Ascending}})
in
    SortedRows
