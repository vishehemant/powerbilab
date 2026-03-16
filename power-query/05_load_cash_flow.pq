// Power Query M Script - Load and Transform Cash Flow Data

let
    Source = Csv.Document(
        File.Contents("C:\PowerBI\Finance-Project\datasets\cash_flow.csv"),
        [Delimiter=",", Columns=23, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"Date", type date},
        {"Year", Int64.Type},
        {"Quarter", type text},
        {"Net_Income", type number},
        {"Depreciation", type number},
        {"Amortization", type number},
        {"Stock_Based_Compensation", type number},
        {"Change_In_Accounts_Receivable", type number},
        {"Change_In_Accounts_Payable", type number},
        {"Change_In_Inventory", type number},
        {"Other_Operating_Activities", type number},
        {"Operating_Cash_Flow", type number},
        {"Capital_Expenditures", type number},
        {"Acquisitions", type number},
        {"Investment_Purchases", type number},
        {"Investment_Sales", type number},
        {"Investing_Cash_Flow", type number},
        {"Debt_Issuance", type number},
        {"Debt_Repayment", type number},
        {"Dividends_Paid", type number},
        {"Share_Buybacks", type number},
        {"Financing_Cash_Flow", type number},
        {"Net_Change_In_Cash", type number},
        {"Free_Cash_Flow", type number}
    }),
    
    // Add cash flow quality indicator
    AddCFQuality = Table.AddColumn(ChangedTypes, "CF_Quality", 
        each if [Operating_Cash_Flow] > [Net_Income] then "High Quality"
        else "Low Quality", type text),
    
    SortedRows = Table.Sort(AddCFQuality, {{"Date", Order.Ascending}})
in
    SortedRows
