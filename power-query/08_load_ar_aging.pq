// Power Query M Script - Load and Transform Accounts Receivable Aging Data

let
    Source = Csv.Document(
        File.Contents("C:\PowerBI\Finance-Project\datasets\accounts_receivable_aging.csv"),
        [Delimiter=",", Columns=11, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"Date", type date},
        {"Year", Int64.Type},
        {"Quarter", type text},
        {"Customer_ID", type text},
        {"Customer_Segment", type text},
        {"Region", type text},
        {"Aging_Bucket", type text},
        {"Outstanding_Amount", type number},
        {"Credit_Limit", type number},
        {"Days_Sales_Outstanding", Int64.Type},
        {"Risk_Rating", type text}
    }),
    
    // Add credit utilization
    AddCreditUtil = Table.AddColumn(ChangedTypes, "Credit_Utilization_Pct", 
        each if [Credit_Limit] = 0 then 0 else [Outstanding_Amount] / [Credit_Limit], type number),
    
    // Add overdue flag
    AddOverdue = Table.AddColumn(AddCreditUtil, "Is_Overdue", 
        each [Aging_Bucket] <> "Current", type logical),
    
    // Add aging bucket sort order
    AddBucketSort = Table.AddColumn(AddOverdue, "Aging_Sort", 
        each if [Aging_Bucket] = "Current" then 1
        else if [Aging_Bucket] = "1-30 Days" then 2
        else if [Aging_Bucket] = "31-60 Days" then 3
        else if [Aging_Bucket] = "61-90 Days" then 4
        else if [Aging_Bucket] = "91-120 Days" then 5
        else 6, Int64.Type),
    
    SortedRows = Table.Sort(AddBucketSort, {{"Date", Order.Ascending}, {"Aging_Sort", Order.Ascending}})
in
    SortedRows
