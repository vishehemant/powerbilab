# MicroStrategy to Power BI Migration — Interview Questions & Fundamentals

A comprehensive collection of interview questions organized by topic, with detailed answers covering MicroStrategy fundamentals, Power BI concepts, DAX, data modeling, migration methodology, testing, and real-world scenarios.

---

## Table of Contents

1. [MicroStrategy Fundamentals](#1-microstrategy-fundamentals)
2. [Power BI Fundamentals](#2-power-bi-fundamentals)
3. [DAX (Data Analysis Expressions)](#3-dax-data-analysis-expressions)
4. [Data Modeling](#4-data-modeling)
5. [Migration Methodology](#5-migration-methodology)
6. [Schema & Metadata Mapping](#6-schema--metadata-mapping)
7. [Report & Dashboard Migration](#7-report--dashboard-migration)
8. [Data Integration & Connectivity](#8-data-integration--connectivity)
9. [Testing & Validation](#9-testing--validation)
10. [Performance Optimization](#10-performance-optimization)
11. [Security & Governance](#11-security--governance)
12. [Power BI Service & Deployment](#12-power-bi-service--deployment)
13. [Scenario-Based Questions](#13-scenario-based-questions)
14. [Behavioral / Soft-Skill Questions](#14-behavioral--soft-skill-questions)

---

## 1. MicroStrategy Fundamentals

### Q1.1: What is MicroStrategy and what are its main components?

**Answer:** MicroStrategy is an enterprise business intelligence platform with these primary components:

- **Intelligence Server:** The analytical engine that processes report requests, manages caches, governs resources, and executes queries against the data warehouse.
- **MicroStrategy Web:** Browser-based interface for viewing and interacting with reports and dashboards.
- **MicroStrategy Desktop / Workstation:** Thick-client tool for designing reports, building schema, and administering the environment.
- **MicroStrategy Developer:** Legacy thick client for report and schema development.
- **Metadata Repository:** A relational database that stores all object definitions (attributes, facts, metrics, reports, users, security).
- **Data Warehouse:** The source of truth for analytical data, queried by Intelligence Server.
- **MicroStrategy Library / HyperIntelligence:** Modern interfaces for dossiers, cards, and embedded analytics.

### Q1.2: Explain the difference between schema objects and application objects in MicroStrategy.

**Answer:**

**Schema objects** define the logical data model that maps to the physical data warehouse:
- **Facts:** Numeric values from warehouse columns (e.g., Revenue, Quantity). They define which columns to aggregate and how.
- **Attributes:** Business concepts used for grouping, filtering, and drill paths (e.g., Year, Region, Product). Each attribute has forms (ID, description) that map to warehouse columns.
- **Hierarchies:** Ordered sets of attributes defining drill paths (e.g., Year → Quarter → Month → Date).
- **Transformations:** Definitions for time-based comparisons (e.g., "Last Year" shifts the Year attribute by -1).
- **Partition Mappings:** Rules for directing queries to the correct physical partition.

**Application objects** consume schema objects to build analytics:
- **Metrics:** Calculations on facts (e.g., `Sum(Revenue){~}`).
- **Filters:** Conditions that restrict data (e.g., `Region = "East"`).
- **Prompts:** User inputs at runtime (element lists, values, dates).
- **Reports:** Combinations of attributes, metrics, and filters arranged in a grid or graph.
- **Documents / Dossiers:** Multi-section, interactive dashboards.
- **Custom Groups / Consolidations:** Grouped categories for ad-hoc analysis.

### Q1.3: What is the MicroStrategy metadata repository and why is it important for migration?

**Answer:** The metadata repository is a relational database (typically SQL Server, Oracle, or PostgreSQL) that stores the definitions of every object in the MicroStrategy environment: schema objects, metrics, reports, users, security, and configuration. During migration, the metadata is critical because:

1. It is the single source of truth for all business logic (metric formulas, filter definitions).
2. Object dependencies are stored here (which metrics use which facts, which reports use which metrics).
3. It contains security definitions (user groups, security filters) that must be replicated.
4. Usage statistics in the metadata help prioritize which reports to migrate first.
5. The Command Manager and Object Manager tools can export metadata for documentation.

### Q1.4: Explain the concept of "dimensionality" in MicroStrategy metrics.

**Answer:** Dimensionality (also called "level") defines at what grain a metric is calculated, regardless of the report's grouping level.

- **Report-level `{~}`:** The metric is calculated at whatever level the report displays (default behavior). If the report shows data by Month and Product, the metric aggregates at that intersection.
- **Fixed level `{Year}`:** The metric always calculates at the Year level, even if the report shows monthly detail. This creates repeated values for each month within a year.
- **Filtering `{~+}` / `{~!}`:** "At or above" and "none" dimensionality control how metrics interact with drilling and subtotals.

**Example:** `Sum(Revenue){Year}` returns the entire year's revenue on every row, enabling percentage-of-total calculations like `Revenue / Sum(Revenue){Year}`.

### Q1.5: What are MicroStrategy transformations and when are they used?

**Answer:** Transformations define time-shift logic by mapping one attribute value to another (e.g., mapping Year 2024 to Year 2023). They are used in metrics to create comparisons:

- `Sum(Revenue){~; @LastYear}` — Revenue for the same period last year.
- `Sum(Revenue){~; @LastMonth}` — Revenue for the prior month.
- `Sum(Revenue){~; @LastQuarter}` — Revenue for the prior quarter.

A transformation consists of:
- **Member attribute:** The attribute being shifted (e.g., Year, Month).
- **Member table:** The lookup table for the attribute.
- **Expression:** The mapping rule (e.g., `year_id - 1`).

Transformations are defined once and reused across any number of metrics.

### Q1.6: What is a MicroStrategy Dossier? How does it differ from a Document?

**Answer:**

- **Document:** The older format for multi-section, pixel-perfect reports. Documents are designed for printing and static layouts. They use datasets (report results) as data sources and support absolute positioning of elements.
- **Dossier:** The modern, interactive dashboard format introduced in MicroStrategy 10.9+. Dossiers support interactive visualizations, selectors (like slicers), panels (pages), and are designed for web and mobile consumption. They use a library-first approach and are the strategic direction for MicroStrategy.

For migration to Power BI:
- **Documents** → May need Power BI Paginated Reports (for pixel-perfect printing) or standard Power BI reports (for interactive use).
- **Dossiers** → Map naturally to multi-page Power BI reports with slicers and interactive visuals.

---

## 2. Power BI Fundamentals

### Q2.1: What are the main components of the Power BI ecosystem?

**Answer:**

- **Power BI Desktop:** Free Windows application for building reports and data models. Includes Power Query (data transformation), a data modeling engine (Tabular model), and a report canvas.
- **Power BI Service (app.powerbi.com):** Cloud service for publishing, sharing, scheduling refresh, and collaborating on reports. Hosts workspaces, apps, dataflows, and datasets.
- **Power BI Mobile:** iOS, Android, and Windows apps for consuming reports on mobile devices.
- **Power BI Report Server:** On-premises server for organizations that cannot use the cloud.
- **Power BI Embedded:** APIs for embedding Power BI visuals into custom applications.
- **Power BI Premium / Premium Per User (PPU):** Capacity-based or per-user licensing for advanced features (paginated reports, AI, larger models, deployment pipelines).
- **Power BI Dataflows:** Cloud-based ETL using Power Query Online for reusable data preparation.
- **Power BI Paginated Reports:** Pixel-perfect, printable reports built with Power BI Report Builder (SQL Server Reporting Services heritage).

### Q2.2: What is the difference between Import and DirectQuery modes in Power BI?

**Answer:**

| Aspect | Import | DirectQuery |
|--------|--------|-------------|
| **Data storage** | Data is loaded into Power BI's in-memory Tabular model | Data stays in the source; queries are sent at runtime |
| **Performance** | Very fast (in-memory VertiPaq engine) | Depends on source database performance |
| **Data freshness** | Refreshed on schedule (up to 48x/day with Premium) | Always current (real-time) |
| **Model size** | Limited by memory (1 GB shared, 10+ GB Premium) | No storage limit in Power BI |
| **DAX support** | Full | Some functions may not be supported |
| **Power Query** | Full transformation support | Limited transformations (query folding required) |
| **Best for** | Most scenarios; datasets < 1 GB compressed | Large datasets, real-time requirements, source database is fast |

**Composite models** combine Import and DirectQuery tables in a single model, offering the best of both.

### Q2.3: What is Power Query and what language does it use?

**Answer:** Power Query is the data transformation and preparation engine in Power BI (also available in Excel). It uses the **M language** (officially "Power Query Formula Language"), which is a functional, case-sensitive language for defining data transformation steps.

Key capabilities:
- Connect to 100+ data sources (databases, files, APIs, cloud services)
- Transform data: filter rows, remove columns, pivot/unpivot, merge/append queries
- Handle data types, nulls, errors
- Apply transformations declaratively via a UI that generates M code
- Support **query folding**: pushing transformations back to the source database as SQL for performance

### Q2.4: What is a calculated column vs. a measure in Power BI?

**Answer:**

| Aspect | Calculated Column | Measure |
|--------|-------------------|---------|
| **Evaluated** | Row by row, during data refresh | On demand, during report interaction |
| **Storage** | Stored in the model (consumes memory) | Not stored; computed at query time |
| **Filter context** | Uses row context | Uses filter context from visuals and slicers |
| **Use case** | Values needed for sorting, slicing, or relationships | Aggregations, KPIs, any dynamic calculation |
| **DAX context** | Row context by default | Filter context by default |
| **Performance** | Increases model size | No model size impact; query-time cost |

**Best practice:** Prefer measures over calculated columns. Use calculated columns only when you need a physical column for filtering, sorting, or relationships.

### Q2.5: What are Field Parameters in Power BI?

**Answer:** Field Parameters (introduced in 2022) allow users to dynamically change which fields or measures are displayed in a visual at runtime. This is Power BI's answer to MicroStrategy's Object Prompts.

You create a parameter that contains a list of measures or columns, then use it on a visual axis or values. A slicer connected to the parameter lets users switch between options.

**Example:** A "Select Metric" parameter containing `[Total Revenue]`, `[Gross Profit]`, and `[Order Count]` lets users toggle which metric a chart displays.

---

## 3. DAX (Data Analysis Expressions)

### Q3.1: What is DAX and how does it differ from SQL?

**Answer:** DAX (Data Analysis Expressions) is the formula language for Power BI, Analysis Services, and Power Pivot. Key differences from SQL:

| Aspect | DAX | SQL |
|--------|-----|-----|
| **Paradigm** | Functional; operates on tables and columns in a Tabular model | Set-based; operates on relational tables |
| **Primary use** | Define measures (calculations) and calculated columns | Query and manipulate data |
| **Context** | Filter context and row context determine evaluation | WHERE/JOIN/GROUP BY determine scope |
| **Aggregation** | Implicit via context; `SUM(Sales[revenue])` respects all active filters | Explicit via `GROUP BY` |
| **Result** | Scalar value (measure) or table (table function) | Result set (rows and columns) |
| **Relationships** | Leverages model relationships automatically | Requires explicit JOINs |

### Q3.2: Explain filter context and row context in DAX.

**Answer:**

**Filter context** is the set of active filters applied to the data model when a DAX expression is evaluated. Filters come from:
- Slicers on the report page
- Visual axes and legends
- Report/page/visual-level filters
- `CALCULATE` function arguments
- Cross-filtering from other visuals

When you put `[Total Revenue]` in a visual that has "Year" on the axis and "Region" as a slicer set to "East," the filter context is `Year = [current row's year] AND Region = "East"`. The measure evaluates only within that context.

**Row context** exists when DAX iterates over a table, either in:
- A calculated column (each row has its own row context)
- An iterator function like `SUMX`, `AVERAGEX`, `FILTER`

Row context does not automatically filter — it merely provides access to column values of the current row. To convert row context into filter context (so that a measure evaluates correctly inside an iterator), use `CALCULATE` — this triggers **context transition**.

### Q3.3: What does the CALCULATE function do and why is it the most important DAX function?

**Answer:** `CALCULATE` evaluates an expression in a modified filter context. It is the most important DAX function because it is the only way to programmatically change the filter context.

**Syntax:** `CALCULATE(expression, filter1, filter2, ...)`

**What it does:**
1. Takes the current filter context
2. Applies (or removes) the specified filter arguments
3. Evaluates the expression in the new context

**Common patterns:**

```dax
-- Override a filter
CALCULATE(SUM(Sales[revenue]), Store[Region] = "East")

-- Remove a filter (for % of total)
CALCULATE(SUM(Sales[revenue]), ALL(Store))

-- Remove all filters except one (for level metrics)
CALCULATE(SUM(Sales[revenue]), ALLEXCEPT('Date', 'Date'[Year]))

-- Time intelligence
CALCULATE(SUM(Sales[revenue]), SAMEPERIODLASTYEAR('Date'[Date]))
```

`CALCULATE` also performs **context transition**: if called inside a row context (e.g., inside `SUMX`), it converts the row context into an equivalent filter context.

### Q3.4: What is the difference between SUM and SUMX in DAX?

**Answer:**

- **`SUM(column)`**: Aggregates a single column. Simple, fast, and the most common pattern. Equivalent to `SUMX(table, column)` but optimized.
- **`SUMX(table, expression)`**: An iterator that evaluates an expression for each row in the table, then sums the results. Required when the calculation involves multiple columns per row.

**Example:**

```dax
-- SUM: aggregates an existing column
Total Revenue = SUM(Sales[revenue])

-- SUMX: calculates per-row before summing (needed when no pre-computed column exists)
Calculated Revenue = SUMX(Sales, Sales[quantity] * Sales[unit_price])
```

Use `SUM` whenever possible (better performance). Use `SUMX` when you need row-level calculations before aggregation.

### Q3.5: How do you implement time intelligence in DAX? What are the prerequisites?

**Answer:**

**Prerequisites:**
1. A dedicated **Date table** with one row per day, no gaps
2. The Date table must be **marked as a Date Table** in the model (Table Tools → Mark as Date Table)
3. A relationship between the Date table's date column and the fact table's date column

**Common time-intelligence functions:**

| Function | Purpose |
|----------|---------|
| `SAMEPERIODLASTYEAR(dates)` | Same dates, shifted back 1 year |
| `DATEADD(dates, -1, MONTH)` | Shift dates back N periods |
| `TOTALYTD(expression, dates)` | Year-to-date accumulation |
| `TOTALMTD(expression, dates)` | Month-to-date accumulation |
| `TOTALQTD(expression, dates)` | Quarter-to-date accumulation |
| `DATESYTD(dates)` | Returns YTD date range (use inside CALCULATE) |
| `DATESINPERIOD(dates, end, -N, MONTH)` | Rolling N-month window |
| `PARALLELPERIOD(dates, -1, YEAR)` | Entire parallel period (e.g., all of last year) |
| `PREVIOUSMONTH(dates)` | All dates in the previous month |

### Q3.6: How do you handle division by zero in DAX?

**Answer:** Use the `DIVIDE` function instead of the `/` operator:

```dax
-- Bad: will return an error if denominator is zero
Margin = [Profit] / [Revenue]

-- Good: returns 0 (or any alternate value) when denominator is zero
Margin = DIVIDE([Profit], [Revenue], 0)
```

`DIVIDE(numerator, denominator, alternateResult)` safely handles zero and blank denominators.

### Q3.7: What is the difference between ALL, ALLEXCEPT, and ALLSELECTED?

**Answer:**

| Function | Behavior |
|----------|----------|
| `ALL(table)` | Removes ALL filters from the table. Returns the full table regardless of filter context. |
| `ALL(column)` | Removes filters on that specific column only. |
| `ALLEXCEPT(table, col1, col2)` | Removes all filters on the table EXCEPT the specified columns. Those columns retain their filters. |
| `ALLSELECTED(table)` | Removes filters applied by visuals but preserves filters from slicers and external filters. Used for "% of visible total." |

**Migration relevance:**
- MicroStrategy level metric `Sum(Revenue){Year}` → `CALCULATE(SUM(...), ALLEXCEPT('Date', 'Date'[Year]))`
- MicroStrategy `% of Grand Total` → `DIVIDE(SUM(...), CALCULATE(SUM(...), ALL(table)))`
- MicroStrategy `% of Filtered Total` → `DIVIDE(SUM(...), CALCULATE(SUM(...), ALLSELECTED(table)))`

### Q3.8: Write DAX for a Year-over-Year comparison with growth percentage.

**Answer:**

```dax
LY Revenue =
CALCULATE(
    SUM(Sales[revenue]),
    SAMEPERIODLASTYEAR('Date'[Date])
)

YoY Change =
[Total Revenue] - [LY Revenue]

YoY Growth % =
VAR Current = [Total Revenue]
VAR Prior = [LY Revenue]
RETURN DIVIDE(Current - Prior, Prior, 0)
```

### Q3.9: What are variables (VAR) in DAX and why should you use them?

**Answer:** `VAR` lets you store intermediate results and reuse them:

```dax
Gross Margin % =
VAR Revenue = [Total Revenue]
VAR COGS = [Total COGS]
VAR Profit = Revenue - COGS
RETURN DIVIDE(Profit, Revenue, 0)
```

**Benefits:**
1. **Readability:** Name intermediate calculations clearly.
2. **Performance:** A VAR is evaluated once and reused, avoiding redundant computation.
3. **Debugging:** You can change RETURN to any VAR to inspect intermediate values.
4. **Correctness:** VARs capture the filter context at the point of definition, preventing subtle context bugs.

### Q3.10: How do you create a ranking in DAX?

**Answer:**

```dax
Revenue Rank =
RANKX(
    ALL(Product[Category]),     -- table to iterate over
    [Total Revenue],             -- expression to rank by
    ,                            -- (optional) value to rank
    DESC,                        -- sort order (DESC = highest is rank 1)
    DENSE                        -- tie-breaking (DENSE = no gaps)
)
```

`RANKX` iterates over the first argument (here, all categories), evaluates `[Total Revenue]` for each, and returns the rank of the current row's value relative to the others.

---

## 4. Data Modeling

### Q4.1: What is a star schema and why is it optimal for Power BI?

**Answer:** A star schema has a central **fact table** (containing numeric measures and foreign keys) surrounded by **dimension tables** (containing descriptive attributes). The fact table connects to each dimension via many-to-one relationships.

It is optimal for Power BI because:
1. The VertiPaq engine compresses high-cardinality fact columns and low-cardinality dimension columns efficiently.
2. Relationships are straightforward (no ambiguous paths).
3. DAX filter context flows naturally from dimensions to facts.
4. Query performance is predictable and optimizable.
5. It mirrors how business users think (filter by Region, see Revenue).

### Q4.2: What is the difference between star schema and snowflake schema? How do you handle snowflakes in Power BI?

**Answer:**

- **Star:** Dimension tables are fully denormalized (one table per dimension).
- **Snowflake:** Dimension tables are normalized into multiple related tables (e.g., Product → Subcategory → Category as separate tables).

In Power BI, **flatten (denormalize) snowflake dimensions into star schema** during Power Query. This improves performance and simplifies the model. Merge the normalized tables in Power Query using `Table.NestedJoin`.

Exception: Keep snowflake structure only if the dimension is very large (millions of rows) and normalization significantly reduces model size.

### Q4.3: What is cross-filter direction and when would you use bidirectional filtering?

**Answer:**

- **Single (default):** Filters flow from the "one" side (dimension) to the "many" side (fact). This is the standard and recommended direction.
- **Both (bidirectional):** Filters flow in both directions. A filter on the fact table can filter the dimension.

**Use bidirectional only when necessary**, such as:
- Slicer that should show only dimension values that have related fact data
- Many-to-many relationships (bridge tables)

**Risks of bidirectional:** Can cause ambiguous filter paths, unexpected results, and performance degradation. Use `CROSSFILTER` in DAX to temporarily change filter direction instead of setting it globally.

### Q4.4: How do you handle many-to-many relationships in Power BI?

**Answer:** Use a **bridge table** (junction table):

Example: Students ↔ Courses (many-to-many)
1. Create a bridge table `StudentCourse` with `student_key` and `course_key`.
2. Create two relationships: `Students → StudentCourse` (1:M) and `Courses → StudentCourse` (1:M).
3. Set the filter direction on at least one relationship to "Both."
4. Use `CROSSFILTER` in DAX if you need directional control.

### Q4.5: What is the purpose of a Date table and how do you create one in Power BI?

**Answer:** A Date table enables time intelligence functions in DAX. Requirements:
1. One row per day with no gaps in the date range.
2. Covers the full range of dates in the fact data.
3. Marked as a Date Table in Power BI.
4. Contains useful attributes: Year, Quarter, Month (number and name), Week, Day of Week, Is Weekend, Is Holiday, Fiscal Year, Fiscal Quarter.

**Creation methods:**
1. **Power Query:** Generate a date list using `List.Dates` or `List.Generate`.
2. **DAX calculated table:** `CALENDAR(DATE(2020,1,1), DATE(2025,12,31))` with added calculated columns.
3. **SQL:** Create and load from the data warehouse (preferred for consistency with MicroStrategy).

---

## 5. Migration Methodology

### Q5.1: What are the key phases of a MicroStrategy to Power BI migration?

**Answer:**

1. **Discovery & Assessment:**
   - Inventory all MicroStrategy objects (reports, metrics, users)
   - Analyze usage statistics (most/least used reports)
   - Assess data sources and connectivity
   - Identify complexity levels (simple reports vs. complex dossiers)
   - Estimate scope and prioritize

2. **Architecture & Planning:**
   - Design Power BI workspace and dataset architecture
   - Map MicroStrategy security model to Power BI RLS/workspace roles
   - Define data connectivity strategy (Import vs. DirectQuery)
   - Plan gateway and infrastructure requirements

3. **Schema & Metadata Mapping:**
   - Map attributes → columns, facts → columns, hierarchies → hierarchies
   - Map metrics → DAX measures, filters → filter pane / DAX
   - Document transformations and their DAX equivalents

4. **Development & Conversion:**
   - Build the Power BI data model
   - Convert metrics to DAX measures
   - Recreate reports and dashboards
   - Implement security (RLS)
   - Configure refresh and gateway

5. **Testing & Validation:**
   - Unit test each measure (compare to MSTR and SQL)
   - Integration test full reports
   - Performance testing
   - UAT with business users

6. **Deployment & Adoption:**
   - Publish to Power BI Service
   - Configure subscriptions, alerts, and sharing
   - Train users
   - Run parallel (both systems live) for a transition period
   - Decommission MicroStrategy

### Q5.2: How do you prioritize which reports to migrate first?

**Answer:** Use a prioritization matrix:

| Factor | Weight | Assessment |
|--------|--------|------------|
| Usage frequency | High | Check MSTR statistics — most-used reports first |
| Business criticality | High | Executive dashboards and regulatory reports first |
| Complexity | Medium | Start with simple reports to build confidence |
| Dependencies | Medium | Reports with no shared metrics/filters are easier |
| Data source readiness | Low | Reports using already-connected sources are easier |

**Recommended approach:** Migrate in waves:
- **Wave 1:** High-usage, low-complexity reports (quick wins, builds confidence)
- **Wave 2:** High-usage, medium-complexity reports (proves the methodology)
- **Wave 3:** Complex reports and dossiers (requires deep DAX work)
- **Wave 4:** Low-usage reports (assess if they should be migrated or retired)

### Q5.3: How do you ensure functional parity between MicroStrategy and Power BI reports?

**Answer:**

1. **Document every element** of the source report: attributes on rows/columns, metrics, filters, prompts, thresholds, subtotals, formatting.
2. **Three-way reconciliation:** Compare values at source SQL, MicroStrategy, and Power BI for every measure at multiple grain levels.
3. **Side-by-side comparison:** Export both reports to Excel and run automated comparison scripts.
4. **Test at boundaries:** Verify behavior with no data, null values, date boundaries, and extreme filters.
5. **Interactive behavior:** Test that slicers, drill-down, and cross-filtering work as expected.
6. **UAT sign-off:** Business users formally confirm that the Power BI report is a correct replacement.

### Q5.4: What are the biggest risks in a MicroStrategy to Power BI migration?

**Answer:**

| Risk | Mitigation |
|------|-----------|
| **Data discrepancies** | Automate three-way reconciliation; test at multiple granularities |
| **Complex metric logic** | Involve the original metric authors; document MSTR formulas before converting |
| **Level metrics** | Carefully map dimensionality to `ALLEXCEPT` / `CALCULATE`; test thoroughly |
| **Performance degradation** | Benchmark in DAX Studio; optimize model and DAX before deployment |
| **User resistance** | Involve users early; provide training; run parallel period |
| **Security gaps** | Map every MSTR security filter to RLS; test with multiple roles |
| **Missing features** | Document MicroStrategy capabilities with no direct Power BI equivalent; find workarounds |
| **Scope creep** | Define scope clearly; migration = "functional parity," not enhancement |

---

## 6. Schema & Metadata Mapping

### Q6.1: How do you map MicroStrategy attributes to Power BI?

**Answer:** Each MicroStrategy attribute maps to one or more columns in a Power BI dimension table:

- **Attribute ID form** → Primary key or lookup key column (often hidden from report view)
- **Attribute Description form** → Display column visible to users
- **Additional forms** (e.g., abbreviation, geographic coordinates) → Additional columns in the same table

The attribute itself (as a concept like "Region" or "Product") becomes a column that users drag onto visuals.

### Q6.2: How do you map MicroStrategy facts to Power BI?

**Answer:** Facts map to numeric columns in Power BI fact tables. The key distinction:

- In MicroStrategy, a Fact defines the aggregation mapping (column, aggregation function, table).
- In Power BI, the column simply exists in the fact table. Aggregation is defined by the DAX measure (e.g., `SUM`, `AVERAGE`).

So: `Fact: Revenue (column: revenue, aggregation: SUM)` becomes `Column: Sales[revenue]` + `Measure: Total Revenue = SUM(Sales[revenue])`.

### Q6.3: How do you handle MicroStrategy transformations in Power BI?

**Answer:** MicroStrategy transformations (time-shift operations) map to DAX time-intelligence functions:

| MSTR Transformation | DAX Function |
|--------------------|-------------|
| Last Year | `SAMEPERIODLASTYEAR('Date'[Date])` |
| Last Month | `DATEADD('Date'[Date], -1, MONTH)` |
| Last Quarter | `DATEADD('Date'[Date], -1, QUARTER)` |
| Last Week | `DATEADD('Date'[Date], -7, DAY)` |
| Year-to-Date | `DATESYTD('Date'[Date])` |

The transformation is applied inside `CALCULATE`:

```dax
LY Revenue = CALCULATE([Total Revenue], SAMEPERIODLASTYEAR('Date'[Date]))
```

---

## 7. Report & Dashboard Migration

### Q7.1: How do you convert a MicroStrategy grid report to Power BI?

**Answer:**

1. Analyze the grid structure: identify row attributes, column attributes, and metrics.
2. If the grid is flat (attributes on rows only) → use a **Table** visual.
3. If the grid is cross-tab (attributes on both rows and columns) → use a **Matrix** visual.
4. Add attributes to Row/Column fields; add metrics to Values.
5. Configure subtotals (Format → Row/Column subtotals).
6. Apply conditional formatting to replace MSTR thresholds.
7. Add filters to replace MSTR report-level and view-level filters.

### Q7.2: How do you convert MicroStrategy prompts to Power BI?

**Answer:**

| MicroStrategy Prompt | Power BI Equivalent |
|---------------------|-------------------|
| Element List (single/multi-select) | Slicer visual (dropdown, list, or tile style) |
| Value Prompt (numeric input) | What-If parameter (Modeling → New Parameter) |
| Date Range Prompt | Date slicer in "Between" mode |
| Object Prompt (choose a metric) | Field Parameter |
| Hierarchy Prompt | Drill-down in visual hierarchy |
| Expression Prompt | No direct equivalent; use dynamic DAX with Field Parameters |

### Q7.3: How do you handle MicroStrategy derived metrics and smart metrics in Power BI?

**Answer:**
- **Derived metrics** (created at report level, not shared) → Create as a report-level DAX measure or a Quick Measure in Power BI.
- **Smart metrics** (embedded calculations in dossier visualizations) → Convert to explicit DAX measures in the data model for reusability and testability.

Best practice: Always create named DAX measures in the model rather than using implicit measures (dragging a column and choosing an aggregation). Named measures are testable, documented, and reusable.

### Q7.4: How do you handle MicroStrategy selectors/panels in Power BI?

**Answer:** MicroStrategy dossier selectors (which control what data or visualization is shown) map to:

- **Attribute element selector** → Slicer visual
- **Visualization selector** (show/hide panels) → Bookmarks + Buttons (create a bookmark for each view, add buttons to toggle between them)
- **Metric selector** → Field Parameter with a slicer
- **Panel stacking** → Tab navigation with buttons or the Page Navigator visual

---

## 8. Data Integration & Connectivity

### Q8.1: What is query folding in Power Query and why does it matter?

**Answer:** Query folding is when Power Query translates M transformation steps back into a native query on the source database (e.g., SQL). When folding occurs, the source database performs the work, which is far more efficient than loading all data into Power BI and transforming in memory.

**It matters because:**
1. Reduces data transfer volume (only filtered/transformed data is loaded).
2. Enables incremental refresh (which requires query folding for the date filter).
3. Improves refresh performance significantly.

**Steps that break query folding:** Adding index columns, complex custom functions, some M-only transformations. Check folding by right-clicking a step → "View Native Query" — if the option is grayed out, folding has broken.

### Q8.2: How do you connect Power BI to the same data sources that MicroStrategy uses?

**Answer:** Map each MicroStrategy Database Instance to a Power BI connection:

| MicroStrategy Source | Power BI Connector |
|---------------------|-------------------|
| Oracle | Oracle Database connector |
| SQL Server | SQL Server connector (native) |
| PostgreSQL | PostgreSQL connector |
| Teradata | Teradata connector |
| Snowflake | Snowflake connector |
| Amazon Redshift | Amazon Redshift connector |
| ODBC/Generic | ODBC connector |
| Flat files | CSV / Excel connector |

For on-premises sources with Power BI Service, install and configure the **On-premises Data Gateway**.

### Q8.3: What is incremental refresh and how do you set it up?

**Answer:** Incremental refresh loads only new or changed data instead of reloading the entire dataset. Setup:

1. Create two Power Query parameters: `RangeStart` and `RangeEnd` (Date/Time type).
2. Filter the fact table using these parameters in Power Query.
3. Right-click the table in the model → Incremental refresh.
4. Configure: how far back to store data (e.g., 3 years) and the incremental window (e.g., last 30 days).

Power BI partitions the table by the date range and only refreshes the recent partition on each scheduled refresh.

**Requirements:** Query folding must be supported for the date filter. Works best with Import mode.

---

## 9. Testing & Validation

### Q9.1: What is your approach to validating migrated reports?

**Answer:** I use a **three-way reconciliation** approach:

1. **Source SQL query** → Run the equivalent SQL against the data warehouse.
2. **MicroStrategy report** → Export the original report to Excel.
3. **Power BI report** → Export the migrated report to Excel.

Compare all three at multiple grain levels:
- Grand total
- By each dimension (Year, Region, Category, etc.)
- At the most granular level (daily × product × store)

Automate comparison using Python scripts that flag any values exceeding a tolerance threshold (typically ±0.01 for rounding).

### Q9.2: What are common causes of data discrepancies between MicroStrategy and Power BI?

**Answer:**

1. **Level metrics mapped incorrectly:** MicroStrategy's `{Year}` dimensionality must use `ALLEXCEPT` correctly in DAX.
2. **Filter context differences:** MicroStrategy's filter propagation logic differs from Power BI's; MSTR uses report-level filter + metric conditionality, while Power BI uses filter context + CALCULATE.
3. **NULL handling:** MicroStrategy may display NULLs as 0; Power BI displays as blank. Use `IF(ISBLANK(...), 0, ...)` if needed.
4. **Aggregation at totals row:** MicroStrategy subtotal functions (e.g., average of averages vs. weighted average) may differ from DAX default total behavior.
5. **Date/time boundaries:** Time zone differences or date-type mismatches can shift results by one day.
6. **Rounding:** Floating-point arithmetic may produce minor differences (±0.01).
7. **Relationship misconfiguration:** Missing or incorrect relationships silently produce wrong results.

### Q9.3: How do you performance-test a Power BI report?

**Answer:**

1. **Performance Analyzer** (built into Power BI Desktop): View → Performance Analyzer → Start Recording. Interact with the report, then review DAX query time, visual display time, and other time for each visual.

2. **DAX Studio** (external tool): Connect to the Power BI Desktop model, enable Server Timings, and run the DAX queries copied from Performance Analyzer. Analyze:
   - **SE (Storage Engine) time:** Time spent fetching data from VertiPaq. Should be > 80% of total.
   - **FE (Formula Engine) time:** Time spent evaluating complex DAX in single-threaded mode. If this is high, optimize DAX.
   - **Number of SE queries:** Fewer is better; many SE queries indicate complex DAX.

3. **VertiPaq Analyzer** (Tabular Editor / DAX Studio): Analyze model size, column cardinality, and compression ratios to identify oversized columns.

---

## 10. Performance Optimization

### Q10.1: How do you optimize a slow Power BI report?

**Answer:** Optimize at three levels:

**Model level:**
- Remove unused columns (reduces model size and improves compression)
- Reduce column cardinality (e.g., round timestamps to dates)
- Use integer keys instead of text keys for relationships
- Disable auto date/time (Options → Data Load)
- Flatten snowflake dimensions

**DAX level:**
- Use `DIVIDE()` instead of `/`
- Use `VAR` to avoid redundant evaluation
- Replace `FILTER(table, ...)` with direct predicates in `CALCULATE`
- Use `DISTINCTCOUNT` instead of `COUNTROWS(VALUES(...))`
- Avoid `EARLIER()` — use `VAR` or `RANKX` instead
- Move calculations to Power Query when possible (pre-computed columns)

**Visual level:**
- Keep 6-8 visuals per page max
- Apply Top N filters on high-cardinality visuals
- Disable unnecessary cross-filtering (Edit Interactions)
- Use bookmarks instead of showing all views simultaneously

### Q10.2: What are aggregations in Power BI and when would you use them?

**Answer:** Aggregations are pre-computed summary tables that Power BI queries first (for speed), falling back to the detail table only when needed. They are useful for DirectQuery models over large tables.

**Setup:**
1. Create an aggregation table (e.g., sales summarized by month + product + store)
2. Import it (even if the detail table is DirectQuery)
3. Configure aggregation mappings (which columns and measures roll up)
4. Hide the aggregation table from users

When a visual requests data at or above the aggregation grain, Power BI uses the fast imported table. When a user drills to detail, it queries the DirectQuery source.

---

## 11. Security & Governance

### Q11.1: How do you migrate MicroStrategy security filters to Power BI?

**Answer:** MicroStrategy security filters restrict data at the attribute level per user group. In Power BI, the equivalent is **Row-Level Security (RLS)**.

**Steps:**
1. Document each MSTR security filter: which user group, which attribute, what values.
2. In Power BI Desktop: Modeling → Manage Roles.
3. Create a role for each security group with a DAX filter on the appropriate dimension table.
4. In Power BI Service: assign users/groups to roles on the dataset's security settings.

**For dynamic RLS** (where data access is driven by the logged-in user):
- Create a security mapping table (user email → allowed values).
- Create one RLS role with a DAX expression using `USERPRINCIPALNAME()` to look up the current user's access.

### Q11.2: What is the difference between workspace roles and RLS in Power BI?

**Answer:**

- **Workspace roles** (Admin, Member, Contributor, Viewer) control who can edit, publish, and view content within a workspace. They are about access to Power BI artifacts (reports, datasets, dashboards).
- **RLS (Row-Level Security)** controls which data rows a user can see when viewing a report. It is about filtering data within a report/dataset.

A user can have Viewer access to a workspace (can see the report) but have an RLS role that restricts them to only East region data.

---

## 12. Power BI Service & Deployment

### Q12.1: What is the deployment architecture for Power BI in an enterprise?

**Answer:**

- **Workspaces:** Logical containers for reports, datasets, and dashboards. Use separate workspaces for dev/test/prod or by department.
- **Apps:** Curated collections of reports from a workspace, shared with specific audiences. Users see the app, not the workspace.
- **Deployment Pipelines** (Premium): Promote content from Development → Test → Production workspaces.
- **Datasets:** Shared, governed datasets that multiple reports can connect to, enforcing one version of truth.
- **Gateways:** On-premises data gateway for connecting Power BI Service to on-prem data sources.
- **Dataflows:** Reusable data preparation in Power BI Service using Power Query Online.
- **Capacity:** Premium capacity provides dedicated resources, larger models, and advanced features.

### Q12.2: How do you replace MicroStrategy subscriptions in Power BI?

**Answer:**

| MSTR Feature | Power BI Equivalent |
|-------------|-------------------|
| Email subscription (PDF/Excel) | Power BI email subscription (snapshot of report pages) |
| Scheduled cache refresh | Scheduled dataset refresh |
| Event-triggered report | Power Automate flow triggered by data conditions |
| Alert on metric threshold | Data-driven alert on dashboard tile (card/KPI) |
| Distribution to network share | Power Automate: export report + save to SharePoint/OneDrive |
| Bulk distribution list | Power BI app + email subscription to groups |

### Q12.3: What is the On-premises Data Gateway and when is it needed?

**Answer:** The gateway is a Windows service that acts as a bridge between Power BI Service (cloud) and on-premises data sources. It is needed when:

1. Your data warehouse is behind a corporate firewall
2. You use scheduled refresh with on-premises SQL Server, Oracle, PostgreSQL, etc.
3. You need DirectQuery or Live Connection to on-premises Analysis Services
4. You use dataflows that connect to on-premises data

The gateway encrypts and tunnels data through HTTPS outbound — no inbound firewall rules needed.

---

## 13. Scenario-Based Questions

### Q13.1: A MicroStrategy metric uses `Sum(Revenue){Region}` and the report has Region, State, and Store on the rows. How do you replicate this in Power BI?

**Answer:**

```dax
Revenue at Region Level =
CALCULATE(
    SUM(Sales[revenue]),
    ALLEXCEPT(Store, Store[Region])
)
```

This removes filters on Store and State (within the Store table) but preserves the Region filter. So at the State and Store rows, the value shows the Region total. At the Region row, it shows the same value (since Region is already the grain).

### Q13.2: A MicroStrategy report has a prompt that lets users choose between "Revenue" and "Profit" as the metric displayed. How do you build this in Power BI?

**Answer:** Use a **Field Parameter**:

1. Modeling → New Parameter → Fields
2. Add `[Total Revenue]` and `[Gross Profit]`
3. Name it "Select Metric"
4. Place the parameter on the visual's Values
5. Add a slicer connected to the parameter so users can choose

### Q13.3: You discover that Power BI totals in a Matrix visual don't match MicroStrategy subtotals. How do you investigate?

**Answer:**

1. **Check the MSTR subtotal function:** MicroStrategy allows different subtotal functions per metric (Sum, Average, Count, None, Custom). If the MSTR subtotal uses "Average" but DAX defaults to re-evaluating the measure for the total row (which sums then divides), results will differ.

2. **Check for non-additive measures:** Measures like "Gross Margin %" are non-additive. In MSTR, the total might show the average of row percentages. In Power BI, the total correctly recalculates from total revenue and total COGS.

3. **Resolution:** The Power BI behavior (recalculating at total level) is usually more correct. Document the difference and discuss with business stakeholders. If the MSTR behavior is required, use `HASONEVALUE` or `ISINSCOPE` to detect the total row and apply alternate logic.

### Q13.4: The business reports that "last year comparison works in MicroStrategy but shows blanks in Power BI for some months." What went wrong?

**Answer:** Common causes:

1. **Date table not marked as Date Table.** Time intelligence functions require this.
2. **Date table has gaps.** `SAMEPERIODLASTYEAR` fails if dates are missing.
3. **Date relationship is inactive or wrong.** Check that the Date table's date column is related to the fact table's date column.
4. **Date range doesn't extend far enough.** If the Date table starts in 2023, `SAMEPERIODLASTYEAR` for Jan 2023 tries to access Jan 2022, which doesn't exist.
5. **Date column data type mismatch.** The Date table column and fact table column must both be Date type.

### Q13.5: A MicroStrategy report uses a security filter: "Show only the stores belonging to the logged-in user's region." How do you implement this in Power BI?

**Answer:** Implement Dynamic Row-Level Security:

1. Create a security mapping table with columns: `user_email`, `region`.
2. Load it into the Power BI model.
3. Create a relationship from this table to the Store table on `region`.
4. Create an RLS role with a DAX filter on the security mapping table:

```dax
[user_email] = USERPRINCIPALNAME()
```

5. The relationship automatically filters Stores (and downstream facts) to only the logged-in user's region.

---

## 14. Behavioral / Soft-Skill Questions

### Q14.1: How do you handle a situation where a business user insists the Power BI numbers are wrong, but your validation shows they match the source data?

**Answer:** I would:
1. **Listen and validate their concern** — don't dismiss it.
2. **Ask for specifics:** Which number, which filters, which time period?
3. **Show the three-way comparison:** Source SQL → MicroStrategy → Power BI, side by side.
4. **Check if the MicroStrategy number was actually wrong.** Sometimes MSTR had a bug that users got used to.
5. **Check for filter differences.** The user might be comparing different filter states.
6. **Document the finding** and get agreement on which value is correct.
7. **Update the report if needed** and re-validate.

### Q14.2: How do you manage stakeholder expectations during a migration?

**Answer:**
- **Set clear scope:** Migration means functional parity, not re-design. Enhancements come after migration.
- **Communicate early and often:** Regular status updates with a simple dashboard showing progress.
- **Involve users in UAT:** They feel ownership and provide valuable feedback.
- **Run parallel:** Both systems live during transition reduces anxiety.
- **Provide training:** Users need to learn the new tool; don't assume they'll figure it out.
- **Document differences:** Some things will look or work differently. Document these and explain why.

### Q14.3: Describe your approach to collaborating with data engineering teams during migration.

**Answer:**
- **Share the migration inventory early** so they can review data source mappings.
- **Validate data lineage together** — confirm which ETL jobs populate which tables.
- **Coordinate refresh schedules** — Power BI refresh should run after ETL completes.
- **Request support for new connections** if Power BI needs different access than MSTR had.
- **Test incremental refresh together** to ensure the date column behaves correctly.
- **Agree on a data contract:** column names, types, and nullability should be stable. Changes require coordination.

### Q14.4: How do you handle a report that exists in MicroStrategy but has no clear owner or user base?

**Answer:**
1. Check MicroStrategy usage statistics (Statistics tables) to see if the report has been accessed recently.
2. If unused for 6+ months, mark it as a candidate for retirement.
3. Send a notification to potential stakeholders: "This report is scheduled for retirement. Contact us by [date] if you still need it."
4. If no one responds, do not migrate it. Archive the definition for reference.
5. Document the decision for audit purposes.

---

## Quick Reference: MicroStrategy → Power BI Terminology

| MicroStrategy Term | Power BI Equivalent |
|-------------------|-------------------|
| Intelligence Server | Analysis Services engine (embedded in Power BI) |
| Project | Dataset / Semantic Model |
| Metadata Repository | Power BI model metadata (XMLA / TMDL) |
| Attribute | Column in a dimension table |
| Attribute Form | Column variant (ID, Description) |
| Fact | Numeric column in a fact table |
| Metric | DAX Measure |
| Filter | Filter (report/page/visual level) or CALCULATE argument |
| Prompt | Slicer / What-If Parameter / Field Parameter |
| Report (Grid) | Table or Matrix visual |
| Report (Graph) | Chart visual |
| Document | Paginated Report |
| Dossier | Power BI Report (multi-page) |
| Selector | Slicer or Bookmark navigator |
| Hierarchy | Hierarchy (in model) |
| Transformation | Time-intelligence DAX function |
| Security Filter | Row-Level Security (RLS) |
| Subscription | Email subscription / Power Automate |
| Cache | Imported data / VertiPaq storage |
| Governing Rules | Premium capacity settings / Query limits |
| Consolidation | Calculated table / Grouping |
| Custom Group | Grouping or calculated column |
| Object Manager | Power BI deployment pipelines + workspace management |
| Command Manager | Power BI REST API / PowerShell cmdlets |
| Narrowcast Server | Power Automate + Power BI subscriptions |

---

## Additional Resources

### Learning DAX
- [DAX Guide (dax.guide)](https://dax.guide/) — Complete DAX function reference
- [SQLBI.com](https://www.sqlbi.com/) — Advanced DAX articles and courses by Marco Russo and Alberto Ferrari
- *The Definitive Guide to DAX* (book) — The most comprehensive DAX reference

### Power BI
- [Microsoft Learn: Power BI](https://learn.microsoft.com/en-us/power-bi/) — Official documentation
- [Power BI Community](https://community.powerbi.com/) — Forums and shared solutions
- [Guy in a Cube](https://www.youtube.com/c/GuyInACube) — Video tutorials

### Migration-Specific
- [Microsoft Migration Guide: MicroStrategy to Power BI](https://learn.microsoft.com/en-us/power-bi/guidance/migrate-ssrs-reports-to-power-bi) — Official guidance
- [Power BI Adoption Roadmap](https://learn.microsoft.com/en-us/power-bi/guidance/powerbi-adoption-roadmap-overview) — Enterprise adoption strategy
