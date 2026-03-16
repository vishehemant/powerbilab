// Power Query M Script - Load and Transform General Ledger Transactions Data

let
    Source = Csv.Document(
        File.Contents("C:\PowerBI\Finance-Project\datasets\gl_transactions.csv"),
        [Delimiter=",", Columns=15, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"Transaction_ID", type text},
        {"Date", type date},
        {"Year", Int64.Type},
        {"Month", Int64.Type},
        {"Account_Code", type text},
        {"Account_Name", type text},
        {"Account_Type", type text},
        {"Department", type text},
        {"Cost_Center", type text},
        {"Debit_Amount", type number},
        {"Credit_Amount", type number},
        {"Net_Amount", type number},
        {"Description", type text},
        {"Posted_By", type text},
        {"Status", type text}
    }),
    
    // Add transaction type
    AddTxnType = Table.AddColumn(ChangedTypes, "Transaction_Type", 
        each if [Debit_Amount] > 0 then "Debit" else "Credit", type text),
    
    // Add absolute amount
    AddAbsAmount = Table.AddColumn(AddTxnType, "Absolute_Amount", 
        each Number.Abs([Net_Amount]), type number),
    
    SortedRows = Table.Sort(AddAbsAmount, {{"Date", Order.Ascending}})
in
    SortedRows
