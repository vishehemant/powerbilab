# Module 03 — Schema & Metadata Mapping

## Objective

Systematically map every MicroStrategy schema and application object to its Power BI equivalent. This mapping document becomes the blueprint for the entire migration.

---

## 3.1 Object Type Mapping Reference

### Schema Objects

| MicroStrategy Object | Power BI Equivalent | Notes |
|---------------------|--------------------|----|
| **Attribute** | Dimension column (in a dimension table) | Each attribute form becomes a column |
| **Attribute Form** | Column in dimension table | ID form → key column; Desc form → display column |
| **Fact** | Column in fact table (used by measures) | The raw numeric column that measures aggregate |
| **Hierarchy** | Hierarchy (in the Fields pane) | Create in Power BI: select columns → right-click → Create Hierarchy |
| **Transformation** | DAX time-intelligence function | `SAMEPERIODLASTYEAR`, `DATEADD`, etc. |
| **Partition Mapping** | Incremental Refresh policy | Power BI handles partitioning via incremental refresh |
| **Warehouse Table** | Table (imported or DirectQuery) | Loaded via Power Query |

### Application Objects

| MicroStrategy Object | Power BI Equivalent | Notes |
|---------------------|--------------------|----|
| **Metric (simple)** | DAX Measure | `SUM`, `AVERAGE`, `COUNT`, etc. |
| **Metric (level)** | DAX Measure with `CALCULATE` + `ALLEXCEPT` | Controls evaluation dimensionality |
| **Metric (conditional)** | DAX Measure with `CALCULATE` + filter | Applies filter context inside measure |
| **Metric (compound)** | DAX Measure referencing other measures | Arithmetic on existing measures |
| **Metric (transformation)** | DAX Measure with time-intelligence | `CALCULATE([Measure], SAMEPERIODLASTYEAR('Date'[Date]))` |
| **Filter** | Report-level / Page-level / Visual-level filter | Applied in the Filters pane |
| **Prompt (element list)** | Slicer | Visual slicer on the canvas |
| **Prompt (value)** | What-If parameter | `GENERATESERIES`-based parameter table |
| **Prompt (date range)** | Date slicer (Between mode) | Relative date slicer or date range slicer |
| **Report (grid)** | Table or Matrix visual | Matrix for cross-tab layouts |
| **Report (graph)** | Chart visual (Bar, Line, Pie, etc.) | Choose the matching chart type |
| **Document / Dossier** | Multi-page Report | Each panel/page becomes a report page |
| **Selector (in Dossier)** | Slicer or Bookmark navigator | Depends on selector behavior |
| **Derived Metric** | Quick Measure or inline DAX | Created at report level, not model level |
| **Custom Group** | Grouping (right-click → Group) or calculated column | Depends on complexity |
| **Consolidation** | Calculated table or calculated column | Manual mapping required |
| **Subscription** | Power BI Subscription / Power Automate alert | Email subscriptions in Power BI Service |
| **Security Filter** | Row-Level Security (RLS) role | DAX expression in RLS role definition |

---

## 3.2 Hands-On Exercises

### Exercise 3.2.1 — Map the Sample Data Model

Using the sample data warehouse schema from [`../sample-data/schema.sql`](../sample-data/schema.sql), create the Power BI data model:

**Step 1: Identify Dimension and Fact Tables**

| Source Table | Table Type | Power BI Table Name |
|-------------|-----------|-------------------|
| `dim_date` | Dimension | Date |
| `dim_product` | Dimension | Product |
| `dim_store` | Dimension | Store |
| `dim_customer` | Dimension | Customer |
| `fact_sales` | Fact | Sales |
| `fact_inventory` | Fact | Inventory |

**Step 2: Create Relationships in Power BI**

| From Table | From Column | To Table | To Column | Cardinality | Cross-Filter |
|-----------|------------|---------|----------|------------|-------------|
| Sales | date_key | Date | date_key | Many-to-One | Single |
| Sales | product_key | Product | product_key | Many-to-One | Single |
| Sales | store_key | Store | store_key | Many-to-One | Single |
| Sales | customer_key | Customer | customer_key | Many-to-One | Single |
| Inventory | date_key | Date | date_key | Many-to-One | Single |
| Inventory | product_key | Product | product_key | Many-to-One | Single |
| Inventory | store_key | Store | store_key | Many-to-One | Single |

**Step 3: Create Hierarchies**

```
Product Hierarchy: Category → Subcategory → Product Name
Geography Hierarchy: Region → State → City → Store Name
Time Hierarchy: Year → Quarter → Month → Date
Customer Hierarchy: Segment → Customer Name
```

**Step 4: Mark the Date Table**

In Power BI:
1. Select the Date table
2. Go to **Table Tools → Mark as Date Table**
3. Select `date_key` as the date column

---

### Exercise 3.2.2 — Create the Migration Inventory Spreadsheet

Open the template [`../templates/migration_inventory.xlsx`](../templates/migration_inventory.xlsx) (or create it) and fill in these sheets:

**Sheet 1: Attributes**

| MSTR Attribute | MSTR Form | Source Table | Source Column | PBI Table | PBI Column | Status |
|---------------|-----------|-------------|--------------|----------|-----------|--------|
| Year | ID | lu_year | year_id | Date | Year | Mapped |
| Year | Desc | lu_year | year_name | Date | Year Name | Mapped |
| Product | ID | lu_product | product_id | Product | product_key | Mapped |
| ... | ... | ... | ... | ... | ... | ... |

**Sheet 2: Facts**

| MSTR Fact | Source Table | Source Column | PBI Table | PBI Column | Aggregation | Status |
|----------|-------------|--------------|----------|-----------|------------|--------|
| Revenue | fact_sales | revenue | Sales | revenue | SUM | Mapped |
| Quantity | fact_sales | quantity | Sales | quantity | SUM | Mapped |
| ... | ... | ... | ... | ... | ... | ... |

**Sheet 3: Metrics → Measures**

| MSTR Metric | MSTR Formula | PBI Measure Name | DAX Formula | Status |
|------------|-------------|-----------------|------------|--------|
| Revenue | Sum(Revenue){~} | Total Revenue | SUM(Sales[revenue]) | Converted |
| Profit | Revenue - COGS | Gross Profit | [Total Revenue] - [Total COGS] | Converted |
| ... | ... | ... | ... | ... |

**Sheet 4: Reports**

| MSTR Report | Type | PBI Report Page | Visuals | Status |
|------------|------|----------------|---------|--------|
| Monthly Sales | Grid | Monthly Sales | Matrix + Bar Chart | In Progress |
| ... | ... | ... | ... | ... |

---

### Exercise 3.2.3 — Dependency Analysis

For each metric, trace its dependencies:

```
Gross Margin %
├── Revenue (Metric)
│   └── Revenue (Fact) → fact_sales.revenue
├── COGS (Metric)
│   └── COGS (Fact) → fact_sales.cogs
└── Used in Reports:
    ├── Executive Dashboard (Dossier)
    ├── Monthly P&L (Grid Report)
    └── Product Profitability (Grid Report)
```

**Task:** Create dependency trees for all compound metrics and save them in your migration inventory.

---

## 3.3 Power Query (M) — Data Transformation Mapping

For each MicroStrategy schema-level data transformation, identify the Power Query equivalent:

| MicroStrategy Approach | Power Query (M) Equivalent |
|-----------------------|---------------------------|
| Attribute form expression (concatenation) | `Table.AddColumn(... Text.Combine(...))` |
| Fact extension / degradation | Merge queries + aggregation |
| Derived attribute (calculation on columns) | `Table.AddColumn(... expression)` |
| Heterogeneous column mapping | `Table.SelectColumns` + `Table.RenameColumns` |

### Exercise 3.3.1 — Create a Calculated Column in Power Query

Add a "Full Address" column combining street, city, state, and zip from the Store dimension:

```m
= Table.AddColumn(
    #"Previous Step",
    "Full Address",
    each Text.Combine(
        {[street_address], [city], [state], [zip_code]},
        ", "
    ),
    type text
)
```

---

## Deliverables Checklist

- [ ] Object mapping reference reviewed and understood
- [ ] Power BI data model created with all tables, relationships, and hierarchies
- [ ] Date table marked as date table
- [ ] Migration inventory spreadsheet started with attributes, facts, metrics, and reports
- [ ] Dependency trees created for all compound/complex metrics
- [ ] Power Query transformations identified and documented

**Proceed to** → [Module 04: Report & Dashboard Migration](../04-report-migration/README.md)
