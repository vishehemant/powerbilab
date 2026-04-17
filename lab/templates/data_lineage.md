# Data Lineage Documentation

Document the complete data flow from source system to final report for each critical KPI.

---

## Lineage: Total Revenue

```
┌─────────────────────┐
│   Source System      │
│   (ERP / POS)       │
│   Order Transactions │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│   ETL Process       │
│   (SSIS / dbt)      │
│   - Extract orders  │
│   - Calculate revenue│
│   - Apply currency  │
│   - Load to DW      │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│   Data Warehouse    │
│   Table: fact_sales │
│   Column: revenue   │
│   Type: NUMERIC     │
└─────────┬───────────┘
          │
          ├────────────────────┐
          ▼                    ▼
┌─────────────────────┐  ┌─────────────────────┐
│   MicroStrategy     │  │   Power BI          │
│   Fact: Revenue     │  │   Column:           │
│   Metric: Sum(Rev)  │  │   Sales[revenue]    │
│   {~}               │  │   Measure:          │
│                     │  │   SUM(Sales[revenue])│
└─────────┬───────────┘  └─────────┬───────────┘
          │                        │
          ▼                        ▼
┌─────────────────────┐  ┌─────────────────────┐
│   MSTR Reports      │  │   PBI Reports       │
│   - Monthly Sales   │  │   - Monthly Sales   │
│   - Executive Dash  │  │   - Executive Dash  │
│   - Regional Perf   │  │   - Regional Perf   │
└─────────────────────┘  └─────────────────────┘
```

### Transformation Details

| Stage | Transformation | Business Rule |
|-------|---------------|---------------|
| Source → ETL | Extract order line items | Filter cancelled orders |
| ETL → DW | Calculate line revenue | `quantity × unit_price - discount` |
| ETL → DW | Currency conversion | Convert to USD at daily rate |
| DW → MSTR | Fact definition | Column: `revenue`, Aggregation: `SUM` |
| DW → PBI | Import mode | Direct column import, no transformation |
| MSTR → Report | Metric evaluation | `Sum(Revenue){~}` at report-level grain |
| PBI → Report | DAX evaluation | `SUM(Sales[revenue])` in current filter context |

---

## Lineage: Gross Margin %

```
┌──────────────┐     ┌──────────────┐
│ fact_sales   │     │ fact_sales   │
│ revenue      │     │ cogs         │
└──────┬───────┘     └──────┬───────┘
       │                    │
       ▼                    ▼
┌──────────────┐     ┌──────────────┐
│ Total Revenue│     │ Total COGS   │
│ SUM(revenue) │     │ SUM(cogs)    │
└──────┬───────┘     └──────┬───────┘
       │                    │
       └────────┬───────────┘
                ▼
       ┌──────────────┐
       │ Gross Profit │
       │ Rev - COGS   │
       └──────┬───────┘
              │
              ▼
       ┌──────────────────┐
       │ Gross Margin %   │
       │ GP / Revenue     │
       │ DIVIDE(GP,Rev,0) │
       └──────────────────┘
```

---

## Lineage Template: [Your KPI]

```
Source System: ________________
ETL Process: ________________
Warehouse Table: ________________
Warehouse Column(s): ________________

MicroStrategy:
  Fact(s): ________________
  Metric: ________________
  Formula: ________________

Power BI:
  Table.Column: ________________
  Measure: ________________
  DAX: ________________

Reports Using This KPI:
  1. ________________
  2. ________________
  3. ________________
```

### Data Quality Checkpoints

| Checkpoint | Validation |
|-----------|------------|
| Source completeness | All expected records present for the period |
| ETL accuracy | Row counts match source; no duplicates |
| DW integrity | Referential integrity (FK → PK); no NULLs in required fields |
| MSTR vs DW | Metric totals match SQL query on warehouse |
| PBI vs DW | DAX measure totals match SQL query on warehouse |
| MSTR vs PBI | Both systems produce identical results |
