# KPI Documentation Template

Use this template to document each business KPI for migration.

---

## KPI: Total Revenue

| Field | Value |
|-------|-------|
| **Business Definition** | Total sales revenue across all channels and products |
| **MicroStrategy Metric Name** | Revenue |
| **MicroStrategy Formula** | `Sum(Revenue){~}` |
| **Power BI Measure Name** | Total Revenue |
| **DAX Formula** | `SUM(Sales[revenue])` |
| **Formatting** | Currency ($), 2 decimal places |
| **Thresholds** | None |
| **Target Audience** | All business users |
| **Refresh Frequency** | Daily |
| **Source Table** | fact_sales |
| **Source Column** | revenue |
| **Validated** | [ ] Yes / [ ] No |

---

## KPI: Gross Margin %

| Field | Value |
|-------|-------|
| **Business Definition** | Percentage of revenue retained after cost of goods sold |
| **MicroStrategy Metric Name** | Gross Margin % |
| **MicroStrategy Formula** | `(Sum(Revenue){~} - Sum(COGS){~}) / Sum(Revenue){~}` |
| **Power BI Measure Name** | Gross Margin % |
| **DAX Formula** | `DIVIDE([Gross Profit], [Total Revenue], 0)` |
| **Formatting** | Percentage, 2 decimal places |
| **Thresholds** | < 20%: Red, 20%-35%: Yellow, > 35%: Green |
| **Target Audience** | Finance, Executive Leadership |
| **Refresh Frequency** | Daily |
| **Source Table** | fact_sales |
| **Source Columns** | revenue, cogs |
| **Validated** | [ ] Yes / [ ] No |

---

## KPI: Year-over-Year Revenue Growth %

| Field | Value |
|-------|-------|
| **Business Definition** | Percentage change in revenue compared to the same period last year |
| **MicroStrategy Metric Name** | YoY Revenue Growth |
| **MicroStrategy Formula** | `(Revenue - Sum(Revenue){~; @LastYear}) / Sum(Revenue){~; @LastYear}` |
| **Power BI Measure Name** | YoY Revenue Growth % |
| **DAX Formula** | `DIVIDE([Total Revenue] - [LY Revenue], [LY Revenue], 0)` |
| **Formatting** | Percentage, 2 decimal places |
| **Thresholds** | < 0%: Red, 0%-10%: Yellow, > 10%: Green |
| **Target Audience** | Executive Leadership, Sales Management |
| **Refresh Frequency** | Daily |
| **Source Table** | fact_sales |
| **Source Column** | revenue (with date transformation) |
| **Validated** | [ ] Yes / [ ] No |

---

## KPI: Average Order Value

| Field | Value |
|-------|-------|
| **Business Definition** | Average revenue per unique order |
| **MicroStrategy Metric Name** | Avg Order Value |
| **MicroStrategy Formula** | `Sum(Revenue){~} / Count(Distinct Order_ID){~}` |
| **Power BI Measure Name** | Avg Order Value |
| **DAX Formula** | `DIVIDE([Total Revenue], [Order Count], 0)` |
| **Formatting** | Currency ($), 2 decimal places |
| **Thresholds** | None |
| **Target Audience** | Sales, Marketing |
| **Refresh Frequency** | Daily |
| **Source Table** | fact_sales |
| **Source Columns** | revenue, order_id |
| **Validated** | [ ] Yes / [ ] No |

---

## KPI: [Your KPI Name]

| Field | Value |
|-------|-------|
| **Business Definition** | |
| **MicroStrategy Metric Name** | |
| **MicroStrategy Formula** | |
| **Power BI Measure Name** | |
| **DAX Formula** | |
| **Formatting** | |
| **Thresholds** | |
| **Target Audience** | |
| **Refresh Frequency** | |
| **Source Table** | |
| **Source Column** | |
| **Validated** | [ ] Yes / [ ] No |
