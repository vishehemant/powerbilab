# Module 01 — MicroStrategy Architecture Documentation

## Objective

Before migrating anything, you must thoroughly understand the existing MicroStrategy environment. This module walks you through documenting every layer of a MicroStrategy deployment so you can plan a complete and accurate migration.

---

## 1.1 MicroStrategy Architecture Layers

MicroStrategy has a multi-tier architecture. Document each layer for your environment:

### Intelligence Server Tier

| Component | What to Document |
|-----------|-----------------|
| Intelligence Server(s) | Server names, version, clustering configuration |
| Project Sources | DSN names, database connections, warehouse credentials |
| Projects | Project names, descriptions, associated warehouses |
| Caches | Caching policies (report cache, object cache, element cache) |
| Governing Rules | Memory limits, job priorities, user concurrency limits |

### Metadata Tier

| Component | What to Document |
|-----------|-----------------|
| Metadata Database | Server, database name, RDBMS type, size |
| Statistics Database | Usage statistics, audit tables |
| History List | Subscriptions, scheduled reports |

### Data Warehouse Tier

| Component | What to Document |
|-----------|-----------------|
| Warehouse Tables | Fact tables, dimension/lookup tables |
| Database Instance | Connection string, authentication method |
| Partition Mapping | Table partitioning configuration |

---

## 1.2 Schema Objects Inventory

Create a complete inventory of schema objects. These are the foundation of every report.

### Exercise 1.2.1 — Document Attributes

Attributes represent business concepts used for grouping and filtering (e.g., Region, Product, Customer).

**For each attribute, record:**

| Field | Example |
|-------|---------|
| Name | `Store Region` |
| Description | Geographic region of the store |
| Attribute Forms | ID, Description, Long Description |
| Lookup Table | `lu_region` |
| Column Expression | `region_id` (ID form), `region_name` (Desc form) |
| Child Attributes | Store State, Store City |
| Parent Attributes | None (top of geo hierarchy) |

**Task:** Fill out the template at [`../templates/attribute_inventory.csv`](../templates/attribute_inventory.csv) for every attribute in the project.

### Exercise 1.2.2 — Document Facts

Facts are numeric columns in warehouse tables used for aggregation.

**For each fact, record:**

| Field | Example |
|-------|---------|
| Name | `Revenue` |
| Description | Total revenue amount |
| Column Expression | `revenue_amount` |
| Source Table(s) | `fact_sales` |
| Data Type | `DOUBLE` |
| Default Aggregation | `SUM` |
| Extensions/Degradations | Extended to Day level, degrades to Month |

**Task:** Fill out [`../templates/fact_inventory.csv`](../templates/fact_inventory.csv).

### Exercise 1.2.3 — Document Hierarchies

Hierarchies define drill paths between attributes.

**For each hierarchy, record:**

| Field | Example |
|-------|---------|
| Name | `Geography` |
| Type | System / User |
| Attributes (top → bottom) | Region → State → City → Store |
| Is Drill Hierarchy | Yes |

### Exercise 1.2.4 — Document Transformations

Transformations define time-based comparisons (e.g., "Last Year", "Last Month").

| Field | Example |
|-------|---------|
| Name | `Last Year` |
| Member Attribute | `Year` |
| Member Table | `lu_year` |
| Expression | `year_id - 1` |

---

## 1.3 Application Objects Inventory

### Exercise 1.3.1 — Document Metrics

Metrics are calculations built on facts and other metrics.

**For each metric, record:**

| Field | Example |
|-------|---------|
| Name | `Revenue` |
| Formula | `Sum(Revenue){~}` |
| Dimensionality | Report level (default) |
| Conditionality | None |
| Transformation | None |
| Subtotal Function | `SUM` |
| Dependent Objects | Fact: Revenue |

**Common metric patterns to identify:**

| Pattern | MicroStrategy Syntax | Example |
|---------|---------------------|---------|
| Simple Aggregation | `Sum(Fact){~}` | `Sum(Revenue){~}` |
| Level Metric | `Sum(Fact){Attr}` | `Sum(Revenue){Year}` |
| Conditional Metric | `Sum(Fact){~; Filter}` | `Sum(Revenue){~; Region=East}` |
| Compound Metric | `MetricA / MetricB` | `Profit / Revenue` |
| Transformation Metric | `Sum(Fact){~; @LastYear}` | `Sum(Revenue){~; @LastYear}` |

**Task:** Fill out [`../templates/metric_inventory.csv`](../templates/metric_inventory.csv).

### Exercise 1.3.2 — Document Filters

| Field | Example |
|-------|---------|
| Name | `Current Year Filter` |
| Expression | `Year = CurrentDate().Year` |
| Is Prompt-Based | No |
| Applied To | Revenue Report, Dashboard Page 1 |

### Exercise 1.3.3 — Document Prompts

| Field | Example |
|-------|---------|
| Name | `Select Region` |
| Prompt Type | Element List |
| Target Attribute | Region |
| Default Answer | All |
| Required | Yes |
| Prompt Style | Radio buttons |

### Exercise 1.3.4 — Document Reports and Dossiers

**For each report, record:**

| Field | Example |
|-------|---------|
| Name | `Monthly Sales Summary` |
| Type | Grid Report / Document / Dossier |
| Template Objects | Attributes on rows/columns, metrics |
| Report Filter | Current Year Filter |
| Prompts | Select Region, Select Date Range |
| View Filter | None |
| Subtotals | Grand Total on Revenue, Profit |
| Thresholds | Revenue < 1000 → Red |
| Subscriptions | Emailed weekly to Sales Managers |
| Users/Groups with Access | Sales Team, Executives |

**Task:** Fill out [`../templates/report_inventory.csv`](../templates/report_inventory.csv).

---

## 1.4 Documenting KPIs and Business Logic

### Exercise 1.4.1 — KPI Documentation

For each business KPI, create a card:

```
KPI: Gross Margin %
Business Definition: (Revenue - COGS) / Revenue × 100
MicroStrategy Implementation:
  - Metric Name: "Gross Margin %"
  - Formula: (Sum(Revenue){~} - Sum(COGS){~}) / Sum(Revenue){~}
  - Formatting: Percentage, 2 decimal places
  - Thresholds: < 20% Red, 20-35% Yellow, > 35% Green
Target Audience: Finance, Executive
Refresh Frequency: Daily
Data Source: fact_sales
```

**Task:** Document all KPIs using the template at [`../templates/kpi_documentation.md`](../templates/kpi_documentation.md).

---

## 1.5 Data Lineage Mapping

Trace the data flow from source to report:

```
Source System (ERP/CRM)
  → ETL Process (Informatica / SSIS / dbt)
    → Data Warehouse Tables
      → MicroStrategy Schema (Facts + Attributes)
        → Metrics
          → Reports / Dossiers
```

**Exercise:** For your top 5 KPIs, draw the complete lineage from source system to final report. Use the template at [`../templates/data_lineage.md`](../templates/data_lineage.md).

---

## Deliverables Checklist

- [ ] Intelligence Server configuration documented
- [ ] All attributes inventoried with forms, lookup tables, and hierarchy relationships
- [ ] All facts inventoried with source tables and aggregation rules
- [ ] All hierarchies documented with drill paths
- [ ] All transformations documented
- [ ] All metrics inventoried with formulas and dependencies
- [ ] All filters and prompts documented
- [ ] All reports and dossiers inventoried with full specifications
- [ ] KPI documentation cards completed for every business KPI
- [ ] Data lineage maps created for top KPIs
