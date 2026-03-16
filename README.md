# Finance Power BI Dashboard Project

A comprehensive end-to-end Power BI project for the **Finance Industry** featuring 10 interconnected datasets, 100+ DAX measures, Power Query transformation scripts, and step-by-step instructions to build a professional financial analytics dashboard.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Project Structure](#project-structure)
- [Datasets](#datasets)
- [Dashboard Pages](#dashboard-pages)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Step 1: Download the Project](#step-1-download-the-project)
  - [Step 2: Load Data into Power BI](#step-2-load-data-into-power-bi)
  - [Step 3: Set Up the Data Model](#step-3-set-up-the-data-model)
  - [Step 4: Create DAX Measures](#step-4-create-dax-measures)
  - [Step 5: Build Dashboard Pages](#step-5-build-dashboard-pages)
- [Dashboard Design Guide](#dashboard-design-guide)
  - [Page 1: Executive Summary](#page-1-executive-summary)
  - [Page 2: Revenue Analytics](#page-2-revenue-analytics)
  - [Page 3: Expense Management](#page-3-expense-management)
  - [Page 4: Profit and Loss](#page-4-profit-and-loss)
  - [Page 5: Balance Sheet Analysis](#page-5-balance-sheet-analysis)
  - [Page 6: Cash Flow Analysis](#page-6-cash-flow-analysis)
  - [Page 7: Budget vs Actual](#page-7-budget-vs-actual)
  - [Page 8: KPI Scorecard](#page-8-kpi-scorecard)
  - [Page 9: Accounts Receivable](#page-9-accounts-receivable)
  - [Page 10: General Ledger](#page-10-general-ledger)
- [Color Theme](#color-theme)
- [Tips and Best Practices](#tips-and-best-practices)
- [DAX Measures Reference](#dax-measures-reference)

---

## Project Overview

This project simulates a **financial services company** operating across 5 product lines and 5 global regions. The data spans from **January 2022 to March 2025** and includes:

- **Revenue tracking** across product lines, regions, and customer segments
- **Expense management** by department and category
- **Income statement** (Profit & Loss) analysis
- **Balance sheet** with liquidity and leverage ratios
- **Cash flow** statement analysis
- **Budget vs Actual** variance tracking
- **KPI scorecards** with financial health indicators
- **Accounts receivable aging** for credit risk monitoring
- **General ledger** transaction-level detail
- **Date dimension** table for time intelligence

---

## Project Structure

```
finance-power-bi-project/
├── README.md                          # This file
├── datasets/                          # CSV data files (10 datasets)
│   ├── revenue.csv                    # Revenue by product, region, segment
│   ├── expenses.csv                   # Expenses by department, category
│   ├── profit_and_loss.csv            # Income statement data
│   ├── balance_sheet.csv              # Balance sheet (quarterly)
│   ├── cash_flow.csv                  # Cash flow statement (quarterly)
│   ├── kpi_metrics.csv                # Financial KPIs and ratios
│   ├── budget_vs_actual.csv           # Budget variance analysis
│   ├── accounts_receivable_aging.csv  # AR aging by customer
│   ├── gl_transactions.csv            # General ledger entries
│   └── date_dimension.csv             # Date/calendar reference table
├── dax-measures/                      # DAX measure definitions
│   ├── 01_revenue_measures.dax        # Revenue calculations
│   ├── 02_expense_measures.dax        # Expense calculations
│   ├── 03_profitability_measures.dax  # Margin and profit measures
│   ├── 04_balance_sheet_measures.dax  # Balance sheet ratios
│   ├── 05_cash_flow_measures.dax      # Cash flow metrics
│   ├── 06_kpi_measures.dax            # KPI and health indicators
│   └── 07_budget_variance_measures.dax # Variance analysis
├── power-query/                       # Power Query M transformation scripts
│   ├── 01_load_revenue.pq
│   ├── 02_load_expenses.pq
│   ├── 03_load_profit_loss.pq
│   ├── 04_load_balance_sheet.pq
│   ├── 05_load_cash_flow.pq
│   ├── 06_load_kpi_metrics.pq
│   ├── 07_load_budget_vs_actual.pq
│   ├── 08_load_ar_aging.pq
│   ├── 09_load_gl_transactions.pq
│   └── 10_load_date_dimension.pq
├── documentation/                     # Project documentation
│   └── data_dictionary.md             # Complete field-level documentation
└── generate_datasets.py               # Python script to regenerate data
```

---

## Datasets

| # | Dataset | Rows | Granularity | Key Metrics |
|---|---------|------|-------------|-------------|
| 1 | Revenue | ~3,900 | Monthly × Product × Region × Segment | Actual, Budget, Forecast, Transactions |
| 2 | Expenses | ~2,730 | Monthly × Department × Category | Actual, Budget, Variance, CapEx/OpEx |
| 3 | Profit & Loss | ~195 | Monthly × Product Line | Revenue through Net Income |
| 4 | Balance Sheet | ~13 | Quarterly | Assets, Liabilities, Equity, Ratios |
| 5 | Cash Flow | ~13 | Quarterly | Operating, Investing, Financing, FCF |
| 6 | KPI Metrics | ~39 | Monthly | ROE, ROA, EPS, NIM, NPL, CAR |
| 7 | Budget vs Actual | ~1,638 | Monthly × Department × Category | Budget, Actual, Forecast, Variance |
| 8 | AR Aging | ~3,900 | Quarterly × Customer × Bucket | Outstanding, Credit Limit, DSO |
| 9 | GL Transactions | ~4,464 | Transaction-level | Debits, Credits, Account Types |
| 10 | Date Dimension | ~1,461 | Daily | Calendar & Fiscal attributes |

---

## Dashboard Pages

The project is designed to be built as a **10-page Power BI report**:

1. **Executive Summary** - High-level financial overview with KPI cards
2. **Revenue Analytics** - Revenue trends, breakdowns, and growth analysis
3. **Expense Management** - Cost tracking, department analysis, budget adherence
4. **Profit & Loss** - Income statement waterfall and margin analysis
5. **Balance Sheet** - Asset/liability composition and financial ratios
6. **Cash Flow Analysis** - Operating, investing, financing cash flows
7. **Budget vs Actual** - Variance analysis with drill-through
8. **KPI Scorecard** - Financial health indicators with targets
9. **Accounts Receivable** - AR aging, credit risk, DSO analysis
10. **General Ledger** - Transaction detail and account analysis

---

## Getting Started

### Prerequisites

- **Power BI Desktop** (free download from [Microsoft](https://powerbi.microsoft.com/desktop/))
- Windows 10/11
- Minimum 4GB RAM (8GB recommended)

### Step 1: Download the Project

Clone or download this repository to your local machine. Note the folder path where the `datasets/` folder is located.

```
Example: C:\PowerBI\Finance-Project\datasets\
```

### Step 2: Load Data into Power BI

1. Open **Power BI Desktop**
2. Click **Home** > **Get Data** > **Text/CSV**
3. Navigate to the `datasets/` folder
4. Load each CSV file one at a time:
   - `revenue.csv`
   - `expenses.csv`
   - `profit_and_loss.csv`
   - `balance_sheet.csv`
   - `cash_flow.csv`
   - `kpi_metrics.csv`
   - `budget_vs_actual.csv`
   - `accounts_receivable_aging.csv`
   - `gl_transactions.csv`
   - `date_dimension.csv`

5. For each file, click **Transform Data** (not Load) to open Power Query Editor
6. In Power Query Editor, open the **Advanced Editor** and paste the corresponding script from the `power-query/` folder
7. Click **Close & Apply** when all tables are loaded

**Alternative quick load method:** Click **Get Data** > **Text/CSV** > select a file > click **Load** (this loads with automatic type detection, skipping Power Query transformations).

### Step 3: Set Up the Data Model

1. Go to **Model View** (left sidebar, third icon)
2. Create relationships by dragging fields between tables:

| From Table | From Column | To Table | To Column | Cardinality |
|-----------|-------------|----------|-----------|-------------|
| Date Dimension | Date | Revenue | Date | 1:Many |
| Date Dimension | Date | Expenses | Date | 1:Many |
| Date Dimension | Date | Profit & Loss | Date | 1:Many |
| Date Dimension | Date | Balance Sheet | Date | 1:Many |
| Date Dimension | Date | Cash Flow | Date | 1:Many |
| Date Dimension | Date | KPI Metrics | Date | 1:Many |
| Date Dimension | Date | Budget vs Actual | Date | 1:Many |
| Date Dimension | Date | AR Aging | Date | 1:Many |
| Date Dimension | Date | GL Transactions | Date | 1:Many |

3. **Mark Date Table:** Click on the `Date Dimension` table > **Table Tools** > **Mark as Date Table** > select the `Date` column

4. **Hide columns** in Report View that are duplicated (like Year, Month, Quarter from fact tables) - use the Date Dimension columns for filtering instead

### Step 4: Create DAX Measures

1. Go to **Report View**
2. In the **Data** pane (right side), right-click on any table > **New Measure**
3. Copy and paste DAX measures from the `dax-measures/` folder files
4. Recommended approach: Create a dedicated **Measures Table**:
   - **Home** > **Enter Data** > create a blank table named "Measures" > **Load**
   - Right-click the "Measures" table > **New Measure**
   - Add all measures to this table for organization

**Priority measures to create first:**
- `Total Revenue`, `Total Expenses`, `Total Net Income` (core metrics)
- `Revenue YoY Growth %`, `Expense Variance %` (comparisons)
- `Gross Margin %`, `Operating Margin %`, `Net Margin %` (profitability)
- `Current Ratio`, `Debt to Equity Ratio` (financial health)
- `Free Cash Flow` (cash position)

### Step 5: Build Dashboard Pages

Follow the detailed design guides below for each page.

---

## Dashboard Design Guide

### Page 1: Executive Summary

**Purpose:** Bird's-eye view of financial health for C-suite executives.

**Layout:**

```
┌─────────────────────────────────────────────────────────┐
│  FINANCE DASHBOARD - EXECUTIVE SUMMARY    [Year Slicer] │
├──────────┬──────────┬──────────┬──────────┬─────────────┤
│ Total    │ Net      │ Operating│ Free Cash│  YoY        │
│ Revenue  │ Income   │ Margin   │ Flow     │  Growth     │
│ $XXM     │ $XXM     │ XX.X%    │ $XXM     │  +XX.X%     │
├──────────┴──────────┴──────────┴──────────┴─────────────┤
│                                                         │
│  [Revenue vs Expenses - Clustered Bar by Quarter]       │
│                                                         │
├─────────────────────────────┬───────────────────────────┤
│                             │                           │
│  [Net Income Trend -        │  [Revenue by Product -    │
│   Line Chart by Month]      │   Donut Chart]            │
│                             │                           │
├─────────────────────────────┼───────────────────────────┤
│                             │                           │
│  [Budget vs Actual -        │  [KPI Gauges:             │
│   Waterfall Chart]          │   ROE, CAR, NIM, C:I]     │
│                             │                           │
└─────────────────────────────┴───────────────────────────┘
```

**Visuals to Create:**

| Visual Type | Fields | Measures |
|-------------|--------|----------|
| Card | - | Total Revenue |
| Card | - | Total Net Income |
| Card | - | Operating Margin % |
| Card | - | Free Cash Flow |
| Card | - | Revenue YoY Growth % |
| Clustered Bar Chart | Axis: Quarter | Values: Total Revenue, Total Expenses |
| Line Chart | Axis: Date[Month_Name] | Values: Total Net Income |
| Donut Chart | Legend: Product_Line | Values: Total Revenue |
| Waterfall Chart | Category: Budget Category | Values: Budget Variance |
| Gauge | - | ROE (Target: 15%) |
| Gauge | - | Capital Adequacy Ratio (Target: 14%) |

**Slicers:** Year, Quarter

---

### Page 2: Revenue Analytics

**Purpose:** Deep dive into revenue performance, trends, and segmentation.

**Visuals to Create:**

| Visual Type | Fields | Measures |
|-------------|--------|----------|
| Line Chart | Axis: Date | Values: Total Revenue, Revenue PY |
| Stacked Bar Chart | Axis: Region | Legend: Product_Line | Values: Total Revenue |
| Matrix | Rows: Product_Line | Columns: Quarter | Values: Total Revenue, Revenue YoY Growth % |
| Treemap | Group: Customer_Segment | Values: Total Revenue |
| KPI Visual | Value: Revenue YTD | Target: Revenue YTD PY |
| Line Chart | Axis: Date | Values: Revenue 3M Moving Avg, Revenue 12M Moving Avg |
| Card | - | Revenue Per Customer |
| Card | - | Customer Retention Rate |

**Slicers:** Year, Region, Product Line, Customer Segment

---

### Page 3: Expense Management

**Purpose:** Monitor costs, identify savings, and track budget adherence.

**Visuals to Create:**

| Visual Type | Fields | Measures |
|-------------|--------|----------|
| Stacked Column Chart | Axis: Month | Legend: Expense_Category | Values: Total Expenses |
| 100% Stacked Bar | Axis: Department | Values: Expense Category Share % |
| Ribbon Chart | Axis: Month | Legend: Department | Values: Total Expenses |
| Card | - | Total Expenses |
| Card | - | Expense Variance % |
| Card | - | Budget Utilization % |
| Pie Chart | Legend: Expense_Type (Capital/Operating) | Values: Total Expenses |
| Table | Department, Expense_Category | Expense_Actual, Expense_Budget, Variance, Variance_Pct |

**Slicers:** Year, Department, Expense Category

**Conditional Formatting:** Apply to Variance_Pct column:
- Green: <= 0% (under budget)
- Yellow: 0-10% (slightly over)
- Red: > 10% (significantly over)

---

### Page 4: Profit and Loss

**Purpose:** Income statement visualization with margin analysis.

**Visuals to Create:**

| Visual Type | Fields | Measures |
|-------------|--------|----------|
| Waterfall Chart | Categories: Revenue items through Net Income | Values: Amounts |
| Line & Clustered Column | Axis: Month | Columns: Net Revenue, COGS | Lines: Gross Margin %, Net Margin % |
| Matrix | Rows: Product_Line | Values: Net Revenue, Gross Profit, Gross Margin %, Operating Income, Net Income, Net Margin % |
| Area Chart | Axis: Date | Values: Gross Margin %, Operating Margin %, Net Margin % |
| Card | - | Total Net Revenue |
| Card | - | Gross Margin % |
| Card | - | Operating Margin % |
| Card | - | Net Margin % |

**Creating the P&L Waterfall:**
1. Insert a **Waterfall Chart**
2. Add categories manually or use a helper table:
   - Gross Revenue (start)
   - Less: Discounts (decrease)
   - = Net Revenue (subtotal)
   - Less: COGS (decrease)
   - = Gross Profit (subtotal)
   - Less: Operating Expenses (decrease)
   - = Operating Income (subtotal)
   - +/- Other items
   - Less: Tax (decrease)
   - = Net Income (total)

---

### Page 5: Balance Sheet Analysis

**Purpose:** Asset/liability composition and key financial ratios.

**Visuals to Create:**

| Visual Type | Fields | Measures |
|-------------|--------|----------|
| Stacked Bar Chart | Axis: Quarter | Values: Current Assets, Non-Current Assets |
| Stacked Bar Chart | Axis: Quarter | Values: Current Liabilities, Non-Current Liabilities, Equity |
| Gauge | - | Current Ratio (Target: 2.0) |
| Gauge | - | Quick Ratio (Target: 1.5) |
| Gauge | - | Debt to Equity Ratio (Target: 1.0) |
| Line Chart | Axis: Date | Values: Total Assets, Total Liabilities, Total Equity |
| Card | - | Working Capital |
| Card | - | Total Assets |
| Card | - | Total Equity |
| Decomposition Tree | Analyze: Total Assets | Explain by: Asset categories |

---

### Page 6: Cash Flow Analysis

**Purpose:** Cash flow patterns and free cash flow tracking.

**Visuals to Create:**

| Visual Type | Fields | Measures |
|-------------|--------|----------|
| Waterfall Chart | Category: CF components | Values: Amounts |
| Clustered Column | Axis: Quarter | Values: Operating CF, Investing CF, Financing CF |
| Line Chart | Axis: Date | Values: Free Cash Flow, Net Change in Cash |
| Card | - | Operating Cash Flow |
| Card | - | Free Cash Flow |
| Card | - | FCF Margin |
| Card | - | Dividend Payout Ratio |
| Stacked Bar | Axis: Quarter | Values: CapEx, Dividends, Buybacks |
| KPI | Value: Operating CF | Target: Operating CF PY |

---

### Page 7: Budget vs Actual

**Purpose:** Variance analysis with drill-down by department and category.

**Visuals to Create:**

| Visual Type | Fields | Measures |
|-------------|--------|----------|
| Clustered Column | Axis: Department | Values: Budget Amount, Actual Amount |
| Tornado Chart (custom visual) | Category: Budget_Category | Values: Favorable, Unfavorable |
| Matrix | Rows: Department, Budget_Category | Values: Budget, Actual, Variance, Variance % |
| Donut Chart | Legend: Variance Status | Values: Count |
| Card | - | Budget Accuracy |
| Card | - | Favorable % |
| Card | - | Budget Remaining |
| Decomposition Tree | Analyze: Budget Variance | Explain by: Department, Budget_Category |

**Slicers:** Year, Quarter, Department

**Conditional Formatting on Matrix:**
- Data bars on Variance Amount
- Background color on Variance % (green/yellow/red)

---

### Page 8: KPI Scorecard

**Purpose:** Financial health indicators with RAG (Red-Amber-Green) status.

**Visuals to Create:**

| Visual Type | KPI | Target |
|-------------|-----|--------|
| Gauge | Return on Equity | 15% |
| Gauge | Cost-to-Income Ratio | 55% |
| Gauge | NPL Ratio | 2% |
| Gauge | Capital Adequacy Ratio | 14% |
| Gauge | Customer Satisfaction | 8.5 |
| Gauge | Digital Adoption Rate | 80% |
| Card | EPS | - |
| Card | P/E Ratio | - |
| Card | CLV:CAC Ratio | - |
| Card | Revenue Per Employee | - |
| Line Chart | Axis: Date | Values: ROE, ROA trends |
| Line Chart | Axis: Date | Values: NIM, Cost-to-Income trends |
| Table | Month | All KPI values with conditional formatting |

**Conditional Formatting Colors:**
- Excellent: `#2ECC71` (green)
- Good: `#27AE60` (dark green)
- Fair: `#F39C12` (amber)
- Needs Improvement: `#E74C3C` (red)

---

### Page 9: Accounts Receivable

**Purpose:** AR aging analysis and credit risk monitoring.

**Visuals to Create:**

| Visual Type | Fields | Measures |
|-------------|--------|----------|
| Stacked Bar Chart | Axis: Quarter | Legend: Aging_Bucket | Values: Outstanding_Amount |
| Donut Chart | Legend: Risk_Rating | Values: Outstanding_Amount |
| Matrix | Rows: Customer_ID | Values: Outstanding by each Aging Bucket |
| Scatter Plot | X: Credit_Utilization | Y: DSO | Size: Outstanding_Amount | Legend: Risk_Rating |
| Card | - | Total Outstanding |
| Card | - | Avg DSO |
| Card | - | % Overdue |
| Bar Chart | Axis: Region | Values: Outstanding_Amount |

**Slicers:** Quarter, Region, Customer Segment, Risk Rating

---

### Page 10: General Ledger

**Purpose:** Transaction-level detail with search and drill-through.

**Visuals to Create:**

| Visual Type | Fields | Measures |
|-------------|--------|----------|
| Table (Detail) | Transaction_ID, Date, Account_Name, Department, Debit, Credit, Status |
| Clustered Column | Axis: Account_Type | Values: Sum of Debit_Amount, Sum of Credit_Amount |
| Treemap | Group: Department | Values: Absolute_Amount |
| Line Chart | Axis: Date | Values: Daily Net Amount |
| Card | - | Total Debits |
| Card | - | Total Credits |
| Card | - | Transaction Count |
| Pie Chart | Legend: Status (Posted/Pending) | Values: Count |

**Slicers:** Date Range, Account Type, Department, Status, Posted By

**Tips:**
- Enable **drill-through** from summary pages to this GL detail page
- Add a **search box** slicer for Transaction_ID lookup

---

## Color Theme

Use a professional finance color palette. Create a custom theme in **View** > **Themes** > **Customize Current Theme**:

| Element | Color | Hex Code |
|---------|-------|----------|
| Primary Blue | Navy | `#1B2A4A` |
| Secondary Blue | Steel | `#2C3E7A` |
| Accent 1 | Teal | `#17A2B8` |
| Accent 2 | Green | `#28A745` |
| Accent 3 | Gold | `#FFC107` |
| Accent 4 | Orange | `#FD7E14` |
| Warning | Amber | `#F39C12` |
| Danger | Red | `#DC3545` |
| Success | Green | `#2ECC71` |
| Background | Light Gray | `#F8F9FA` |
| Text | Dark Gray | `#2C3E50` |

Save the following as `finance-theme.json` and import via **View** > **Themes** > **Browse for themes**:

```json
{
  "name": "Finance Dashboard",
  "dataColors": [
    "#1B2A4A", "#17A2B8", "#28A745", "#FFC107",
    "#FD7E14", "#DC3545", "#6F42C1", "#20C997"
  ],
  "background": "#F8F9FA",
  "foreground": "#2C3E50",
  "tableAccent": "#1B2A4A",
  "visualStyles": {
    "*": {
      "*": {
        "wordWrap": [{ "show": true }]
      }
    }
  }
}
```

---

## Tips and Best Practices

### Performance Optimization
- Use **Import** mode (not DirectQuery) for these CSV files
- Remove unnecessary columns in Power Query before loading
- Create a separate **Measures** table to organize all DAX measures
- Avoid using calculated columns when a measure will suffice

### Report Design
- Keep each page focused on a single theme
- Place slicers at the top of each page for consistency
- Use consistent fonts: **Segoe UI** for all text
- Add page-level tooltips for detailed hover information
- Use bookmarks for toggle states (e.g., switch between chart and table view)

### DAX Best Practices
- Use `DIVIDE()` instead of `/` to handle division by zero
- Use `CALCULATE()` with `SAMEPERIODLASTYEAR()` for year-over-year comparisons
- Use `TOTALYTD()`, `TOTALQTD()`, `TOTALMTD()` for period-to-date calculations
- Create a date table and mark it as such for proper time intelligence

### Publishing
1. Save the `.pbix` file
2. Click **Home** > **Publish** > select a workspace
3. Set up **Scheduled Refresh** if connecting to live data sources
4. Configure **Row-Level Security** if needed for department-level access control

---

## DAX Measures Reference

All DAX measures are organized in the `dax-measures/` folder:

| File | Measures | Description |
|------|----------|-------------|
| `01_revenue_measures.dax` | 20 | Revenue, growth, YTD, moving averages, customer metrics |
| `02_expense_measures.dax` | 16 | Expenses, variance, CapEx/OpEx, budget utilization |
| `03_profitability_measures.dax` | 18 | Margins, EBITDA, efficiency ratios, profitability |
| `04_balance_sheet_measures.dax` | 18 | Liquidity, leverage, return ratios, asset composition |
| `05_cash_flow_measures.dax` | 16 | Operating/Free cash flow, dividends, coverage |
| `06_kpi_measures.dax` | 22 | ROE, NIM, NPL, CAR, CSAT, employee metrics, status indicators |
| `07_budget_variance_measures.dax` | 18 | Variance analysis, accuracy, status, favorable tracking |

**Total: 128 DAX measures** covering all aspects of financial analysis.

---

## Regenerating Datasets

To regenerate datasets with different random seeds or parameters:

```bash
python generate_datasets.py
```

Requirements: Python 3.8+, pandas, numpy

```bash
pip install pandas numpy
```

Edit the configuration section at the top of `generate_datasets.py` to customize:
- Date ranges (`YEARS`)
- Departments, regions, product lines
- Base revenue/expense amounts
- Growth rates and seasonality factors

---

## License

This project is provided for educational and demonstration purposes. The data is synthetically generated and does not represent any real company.
