# Data Dictionary - Finance Power BI Project

## Overview

This document describes all datasets, their fields, data types, and relationships used in the Finance Power BI project.

---

## 1. Revenue (`datasets/revenue.csv`)

| Column | Data Type | Description |
|--------|-----------|-------------|
| Date | Date | First day of the month (YYYY-MM-DD) |
| Year | Integer | Calendar year (2022-2025) |
| Month | Integer | Month number (1-12) |
| Month_Name | Text | Full month name |
| Quarter | Text | Quarter label (Q1-Q4) |
| Product_Line | Text | Business product line |
| Region | Text | Geographic region |
| Customer_Segment | Text | Customer classification |
| Revenue_Actual | Decimal | Actual revenue amount |
| Revenue_Budget | Decimal | Budgeted revenue amount |
| Revenue_Forecast | Decimal | Forecasted revenue amount |
| Transaction_Count | Integer | Number of transactions |
| Avg_Transaction_Value | Decimal | Average value per transaction |
| New_Customers | Integer | Count of new customers |
| Returning_Customers | Integer | Count of returning customers |
| Currency | Text | Transaction currency code |

**Product Lines:** Wealth Management, Corporate Banking, Retail Banking, Insurance, Investment Banking

**Regions:** North America, Europe, Asia Pacific, Latin America, Middle East & Africa

**Customer Segments:** Enterprise, Mid-Market, SMB, Consumer

---

## 2. Expenses (`datasets/expenses.csv`)

| Column | Data Type | Description |
|--------|-----------|-------------|
| Date | Date | First day of the month |
| Year | Integer | Calendar year |
| Month | Integer | Month number |
| Month_Name | Text | Full month name |
| Quarter | Text | Quarter label |
| Department | Text | Department name |
| Cost_Center | Text | Cost center code |
| Expense_Category | Text | Expense classification |
| Expense_Actual | Decimal | Actual expense amount |
| Expense_Budget | Decimal | Budgeted expense amount |
| Variance | Decimal | Actual minus budget |
| Variance_Pct | Decimal | Variance as a percentage |
| Is_Capital_Expense | Boolean | Capital expense flag |
| Approval_Status | Text | Approval workflow status |

**Departments:** Finance, Sales, Marketing, Operations, IT, HR, R&D

**Expense Categories:** Salaries & Benefits, Technology & Infrastructure, Marketing & Advertising, Office & Facilities, Travel & Entertainment, Professional Services, Compliance & Regulatory, Depreciation & Amortization, Insurance, Training & Development

---

## 3. Profit & Loss (`datasets/profit_and_loss.csv`)

| Column | Data Type | Description |
|--------|-----------|-------------|
| Date | Date | First day of the month |
| Year | Integer | Calendar year |
| Month | Integer | Month number |
| Month_Name | Text | Full month name |
| Quarter | Text | Quarter label |
| Product_Line | Text | Business product line |
| Gross_Revenue | Decimal | Total gross revenue |
| Discounts_Allowances | Decimal | Discounts and allowances |
| Net_Revenue | Decimal | Revenue after discounts |
| Cost_of_Goods_Sold | Decimal | Direct costs |
| Gross_Profit | Decimal | Net revenue minus COGS |
| Gross_Margin_Pct | Decimal | Gross profit / net revenue |
| OpEx_Selling | Decimal | Selling expenses |
| OpEx_Administrative | Decimal | Administrative expenses |
| OpEx_Research_Development | Decimal | R&D expenses |
| Total_Operating_Expenses | Decimal | Total operating expenses |
| Operating_Income | Decimal | Gross profit minus OpEx |
| Operating_Margin_Pct | Decimal | Operating income / net revenue |
| Interest_Income | Decimal | Income from interest |
| Interest_Expense | Decimal | Interest paid on debt |
| Other_Income_Expense | Decimal | Other income/expense items |
| Earnings_Before_Tax | Decimal | Pre-tax earnings |
| Income_Tax | Decimal | Tax provision |
| Net_Income | Decimal | After-tax profit |
| Net_Margin_Pct | Decimal | Net income / net revenue |

---

## 4. Balance Sheet (`datasets/balance_sheet.csv`)

| Column | Data Type | Description |
|--------|-----------|-------------|
| Date | Date | Quarter-end date |
| Year | Integer | Calendar year |
| Quarter | Text | Quarter label |
| Cash_And_Equivalents | Decimal | Cash and short-term equivalents |
| Short_Term_Investments | Decimal | Short-term investment holdings |
| Accounts_Receivable | Decimal | Amounts owed by customers |
| Inventory | Decimal | Inventory value |
| Prepaid_Expenses | Decimal | Prepaid expense amounts |
| Total_Current_Assets | Decimal | Sum of current assets |
| Property_Plant_Equipment | Decimal | Fixed asset values |
| Intangible_Assets | Decimal | Intangible asset values |
| Goodwill | Decimal | Goodwill from acquisitions |
| Long_Term_Investments | Decimal | Long-term investment holdings |
| Total_Non_Current_Assets | Decimal | Sum of non-current assets |
| Total_Assets | Decimal | Total assets |
| Accounts_Payable | Decimal | Amounts owed to suppliers |
| Short_Term_Debt | Decimal | Short-term debt obligations |
| Accrued_Liabilities | Decimal | Accrued expense liabilities |
| Total_Current_Liabilities | Decimal | Sum of current liabilities |
| Long_Term_Debt | Decimal | Long-term debt obligations |
| Deferred_Tax_Liabilities | Decimal | Deferred tax amounts |
| Total_Non_Current_Liabilities | Decimal | Sum of non-current liabilities |
| Total_Liabilities | Decimal | Total liabilities |
| Common_Stock | Decimal | Common stock value |
| Retained_Earnings | Decimal | Accumulated retained earnings |
| Other_Equity | Decimal | Other equity components |
| Total_Shareholders_Equity | Decimal | Total equity |
| Current_Ratio | Decimal | Current assets / current liabilities |
| Debt_To_Equity | Decimal | Total liabilities / equity |
| Quick_Ratio | Decimal | (Cash + investments + AR) / current liabilities |

---

## 5. Cash Flow (`datasets/cash_flow.csv`)

| Column | Data Type | Description |
|--------|-----------|-------------|
| Date | Date | Quarter-end date |
| Year | Integer | Calendar year |
| Quarter | Text | Quarter label |
| Net_Income | Decimal | Net income for the period |
| Depreciation | Decimal | Depreciation expense |
| Amortization | Decimal | Amortization expense |
| Stock_Based_Compensation | Decimal | Stock compensation expense |
| Change_In_Accounts_Receivable | Decimal | AR change |
| Change_In_Accounts_Payable | Decimal | AP change |
| Change_In_Inventory | Decimal | Inventory change |
| Other_Operating_Activities | Decimal | Other operating adjustments |
| Operating_Cash_Flow | Decimal | Total operating cash flow |
| Capital_Expenditures | Decimal | Capital spending (negative) |
| Acquisitions | Decimal | Acquisition spending (negative) |
| Investment_Purchases | Decimal | Investment purchases (negative) |
| Investment_Sales | Decimal | Investment sale proceeds |
| Investing_Cash_Flow | Decimal | Total investing cash flow |
| Debt_Issuance | Decimal | Proceeds from debt |
| Debt_Repayment | Decimal | Debt repayments (negative) |
| Dividends_Paid | Decimal | Dividend payments (negative) |
| Share_Buybacks | Decimal | Share repurchases (negative) |
| Financing_Cash_Flow | Decimal | Total financing cash flow |
| Net_Change_In_Cash | Decimal | Net cash change |
| Free_Cash_Flow | Decimal | Operating CF + CapEx |

---

## 6. KPI Metrics (`datasets/kpi_metrics.csv`)

| Column | Data Type | Description |
|--------|-----------|-------------|
| Date | Date | First day of the month |
| Year | Integer | Calendar year |
| Month | Integer | Month number |
| Month_Name | Text | Full month name |
| Quarter | Text | Quarter label |
| Return_On_Equity_Pct | Decimal | ROE percentage |
| Return_On_Assets_Pct | Decimal | ROA percentage |
| Earnings_Per_Share | Decimal | EPS in dollars |
| Price_To_Earnings_Ratio | Decimal | P/E ratio |
| Debt_To_Equity_Ratio | Decimal | D/E ratio |
| Current_Ratio | Decimal | Liquidity ratio |
| Quick_Ratio | Decimal | Acid-test ratio |
| Net_Interest_Margin_Pct | Decimal | NIM percentage |
| Cost_To_Income_Ratio_Pct | Decimal | Efficiency ratio |
| Loan_To_Deposit_Ratio_Pct | Decimal | LDR percentage |
| Non_Performing_Loan_Ratio_Pct | Decimal | NPL ratio |
| Capital_Adequacy_Ratio_Pct | Decimal | CAR percentage |
| Tier_1_Capital_Ratio_Pct | Decimal | Tier 1 ratio |
| Customer_Acquisition_Cost | Decimal | CAC in dollars |
| Customer_Lifetime_Value | Decimal | CLV in dollars |
| Revenue_Per_Employee | Decimal | Revenue efficiency |
| Employee_Count | Integer | Total headcount |
| Customer_Satisfaction_Score | Decimal | CSAT score (1-10) |
| Digital_Adoption_Rate_Pct | Decimal | Digital channel usage % |

---

## 7. Budget vs Actual (`datasets/budget_vs_actual.csv`)

| Column | Data Type | Description |
|--------|-----------|-------------|
| Date | Date | First day of the month |
| Year | Integer | Calendar year |
| Month | Integer | Month number |
| Month_Name | Text | Full month name |
| Quarter | Text | Quarter label |
| Department | Text | Department name |
| Budget_Category | Text | Budget line item category |
| Budget_Amount | Decimal | Planned budget amount |
| Actual_Amount | Decimal | Actual spend/revenue |
| Forecast_Amount | Decimal | Rolling forecast amount |
| Variance_Amount | Decimal | Actual minus budget |
| Variance_Pct | Decimal | Variance percentage |
| Favorable | Boolean | Whether variance is favorable |

---

## 8. Accounts Receivable Aging (`datasets/accounts_receivable_aging.csv`)

| Column | Data Type | Description |
|--------|-----------|-------------|
| Date | Date | Quarter-end date |
| Year | Integer | Calendar year |
| Quarter | Text | Quarter label |
| Customer_ID | Text | Unique customer identifier |
| Customer_Segment | Text | Customer classification |
| Region | Text | Geographic region |
| Aging_Bucket | Text | Days outstanding category |
| Outstanding_Amount | Decimal | Amount outstanding |
| Credit_Limit | Decimal | Customer credit limit |
| Days_Sales_Outstanding | Integer | DSO metric |
| Risk_Rating | Text | Credit risk level |

**Aging Buckets:** Current, 1-30 Days, 31-60 Days, 61-90 Days, 91-120 Days, 120+ Days

---

## 9. General Ledger Transactions (`datasets/gl_transactions.csv`)

| Column | Data Type | Description |
|--------|-----------|-------------|
| Transaction_ID | Text | Unique transaction identifier |
| Date | Date | Transaction date |
| Year | Integer | Calendar year |
| Month | Integer | Month number |
| Account_Code | Text | GL account code |
| Account_Name | Text | GL account description |
| Account_Type | Text | Account classification |
| Department | Text | Department name |
| Cost_Center | Text | Cost center code |
| Debit_Amount | Decimal | Debit entry amount |
| Credit_Amount | Decimal | Credit entry amount |
| Net_Amount | Decimal | Net transaction amount |
| Description | Text | Transaction description |
| Posted_By | Text | User who posted |
| Status | Text | Transaction status |

**Account Types:** Asset, Liability, Equity, Revenue, Expense

---

## 10. Date Dimension (`datasets/date_dimension.csv`)

| Column | Data Type | Description |
|--------|-----------|-------------|
| Date | Date | Calendar date |
| Year | Integer | Calendar year |
| Month | Integer | Month number |
| Day | Integer | Day of month |
| Month_Name | Text | Full month name |
| Month_Short | Text | 3-letter month abbreviation |
| Day_Name | Text | Full day name |
| Day_Of_Week | Integer | Day of week (1=Monday) |
| Week_Number | Integer | ISO week number |
| Quarter | Text | Quarter label (Q1-Q4) |
| Quarter_Number | Integer | Quarter number (1-4) |
| Half_Year | Text | Half-year label (H1/H2) |
| Is_Weekend | Boolean | Weekend flag |
| Is_Month_End | Boolean | Month-end flag |
| Is_Quarter_End | Boolean | Quarter-end flag |
| Fiscal_Year | Text | Fiscal year (Apr-Mar) |
| Fiscal_Quarter | Text | Fiscal quarter |
| Fiscal_Month | Integer | Fiscal month number |
| Year_Month | Text | YYYY-MM format |
| Sort_Order | Integer | Date sorting key (YYYYMMDD) |

---

## Data Model Relationships

```
Date Dimension (Date) ──── 1:M ──── Revenue (Date)
Date Dimension (Date) ──── 1:M ──── Expenses (Date)
Date Dimension (Date) ──── 1:M ──── Profit & Loss (Date)
Date Dimension (Date) ──── 1:M ──── Balance Sheet (Date)
Date Dimension (Date) ──── 1:M ──── Cash Flow (Date)
Date Dimension (Date) ──── 1:M ──── KPI Metrics (Date)
Date Dimension (Date) ──── 1:M ──── Budget vs Actual (Date)
Date Dimension (Date) ──── 1:M ──── AR Aging (Date)
Date Dimension (Date) ──── 1:M ──── GL Transactions (Date)
```

### Key Relationships to Create in Power BI

1. **Date Dimension** is the central date table - connect all fact tables to it via the `Date` column
2. Mark the **Date Dimension** table as a Date Table in Power BI (Table Tools > Mark as Date Table)
3. All relationships should be **one-to-many** from Date Dimension to fact tables
4. Set cross-filter direction to **Single** for optimal performance

---

## Data Volume Summary

| Dataset | Rows | Granularity |
|---------|------|-------------|
| Revenue | ~3,900 | Monthly × Product × Region × Segment |
| Expenses | ~2,730 | Monthly × Department × Category |
| Profit & Loss | ~195 | Monthly × Product Line |
| Balance Sheet | ~13 | Quarterly |
| Cash Flow | ~13 | Quarterly |
| KPI Metrics | ~39 | Monthly |
| Budget vs Actual | ~1,638 | Monthly × Department × Category |
| AR Aging | ~3,900 | Quarterly × Customer × Bucket |
| GL Transactions | ~4,464 | Daily transactions |
| Date Dimension | ~1,461 | Daily (2022-2025) |
