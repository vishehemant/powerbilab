// Power Query M Script - Load Date Dimension Table

let
    Source = Csv.Document(
        File.Contents("C:\PowerBI\Finance-Project\datasets\date_dimension.csv"),
        [Delimiter=",", Columns=20, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"Date", type date},
        {"Year", Int64.Type},
        {"Month", Int64.Type},
        {"Day", Int64.Type},
        {"Month_Name", type text},
        {"Month_Short", type text},
        {"Day_Name", type text},
        {"Day_Of_Week", Int64.Type},
        {"Week_Number", Int64.Type},
        {"Quarter", type text},
        {"Quarter_Number", Int64.Type},
        {"Half_Year", type text},
        {"Is_Weekend", type logical},
        {"Is_Month_End", type logical},
        {"Is_Quarter_End", type logical},
        {"Fiscal_Year", type text},
        {"Fiscal_Quarter", type text},
        {"Fiscal_Month", Int64.Type},
        {"Year_Month", type text},
        {"Sort_Order", Int64.Type}
    }),
    
    SortedRows = Table.Sort(ChangedTypes, {{"Sort_Order", Order.Ascending}})
in
    SortedRows
