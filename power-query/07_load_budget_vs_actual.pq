// Power Query M Script - Load and Transform Budget vs Actual Data

let
    Source = Csv.Document(
        File.Contents("C:\PowerBI\Finance-Project\datasets\budget_vs_actual.csv"),
        [Delimiter=",", Columns=13, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"Date", type date},
        {"Year", Int64.Type},
        {"Month", Int64.Type},
        {"Month_Name", type text},
        {"Quarter", type text},
        {"Department", type text},
        {"Budget_Category", type text},
        {"Budget_Amount", type number},
        {"Actual_Amount", type number},
        {"Forecast_Amount", type number},
        {"Variance_Amount", type number},
        {"Variance_Pct", type number},
        {"Favorable", type logical}
    }),
    
    // Add absolute variance for sorting
    AddAbsVariance = Table.AddColumn(ChangedTypes, "Absolute_Variance", 
        each Number.Abs([Variance_Amount]), type number),
    
    // Add variance band
    AddVarianceBand = Table.AddColumn(AddAbsVariance, "Variance_Band", 
        each if [Variance_Pct] <= -10 then "> 10% Under"
        else if [Variance_Pct] <= -5 then "5-10% Under"
        else if [Variance_Pct] <= 0 then "0-5% Under"
        else if [Variance_Pct] <= 5 then "0-5% Over"
        else if [Variance_Pct] <= 10 then "5-10% Over"
        else "> 10% Over", type text),
    
    SortedRows = Table.Sort(AddVarianceBand, {{"Date", Order.Ascending}})
in
    SortedRows
