# Module 06 — Data Integration & Modeling

## Objective

Connect Power BI to data sources, build a proper star schema model, implement security, and configure refresh strategies.

---

## 6.1 Connecting to Data Sources

### Exercise 6.1.1 — Connect Power BI to PostgreSQL

1. Open Power BI Desktop → **Get Data** → **PostgreSQL database**
2. If prompted, install the Npgsql provider:
   - Download from [https://github.com/npgsql/npgsql/releases](https://github.com/npgsql/npgsql/releases)
   - Or install via NuGet package
3. Enter connection details:
   - Server: `localhost` (or your server)
   - Database: `retaildb`
   - Data Connectivity mode: **Import** (for lab exercises)
4. Select tables: `dim_date`, `dim_product`, `dim_store`, `dim_customer`, `fact_sales`, `fact_inventory`
5. Click **Transform Data** (do NOT load directly — always review in Power Query first)

### Exercise 6.1.2 — Connect Power BI to SQL Server

1. **Get Data** → **SQL Server database**
2. Enter: Server name, Database name
3. Advanced: Optionally enter a SQL query to filter data at source
4. Data Connectivity: **Import** or **DirectQuery**

### Import vs DirectQuery Decision Matrix

| Factor | Import | DirectQuery |
|--------|--------|-------------|
| Data volume | < 1 GB (compressed) | > 1 GB or real-time needed |
| Refresh frequency | Scheduled (up to 8x/day, 48x with Premium) | Real-time |
| Query performance | Very fast (in-memory) | Depends on source database |
| DAX function support | Full | Some limitations |
| Data transformations | Full Power Query | Limited |
| **MicroStrategy equivalent** | **Report cache / cube** | **Pass-through / live connect** |

---

## 6.2 Power Query (M) Transformations

### Exercise 6.2.1 — Clean and Transform Dimension Tables

Apply these common transformations in Power Query:

**Date table enhancements:**

```m
let
    Source = PostgreSQL.Database("localhost", "retaildb"),
    dim_date = Source{[Schema="public", Item="dim_date"]}[Data],

    // Rename columns for business-friendly names
    Renamed = Table.RenameColumns(dim_date, {
        {"date_key", "Date"},
        {"day_of_week", "Day of Week"},
        {"month_name", "Month"},
        {"quarter_name", "Quarter"},
        {"year", "Year"},
        {"fiscal_year", "Fiscal Year"},
        {"fiscal_quarter", "Fiscal Quarter"}
    }),

    // Add calculated columns
    AddYearMonth = Table.AddColumn(Renamed, "Year-Month",
        each Text.From([Year]) & "-" & Text.PadStart(Text.From([month_number]), 2, "0"),
        type text),

    // Set data types
    TypedColumns = Table.TransformColumnTypes(AddYearMonth, {
        {"Date", type date},
        {"Year", Int64.Type},
        {"Month", type text}
    })
in
    TypedColumns
```

**Product table — trim whitespace and standardize casing:**

```m
let
    Source = PostgreSQL.Database("localhost", "retaildb"),
    dim_product = Source{[Schema="public", Item="dim_product"]}[Data],
    Trimmed = Table.TransformColumns(dim_product, {
        {"product_name", Text.Trim},
        {"category", Text.Proper},
        {"subcategory", Text.Proper}
    })
in
    Trimmed
```

### Exercise 6.2.2 — Merge Queries (Equivalent to MSTR Attribute Form Lookup)

In MicroStrategy, an attribute can have forms from different tables. In Power BI, you merge queries:

```m
// Add store manager name from a separate lookup table
let
    Source = ...,
    Merged = Table.NestedJoin(
        Store, {"store_key"},
        StoreManager, {"store_key"},
        "Manager",
        JoinKind.LeftOuter
    ),
    Expanded = Table.ExpandTableColumn(Merged, "Manager", {"manager_name"})
in
    Expanded
```

---

## 6.3 Data Modeling Best Practices

### Star Schema Design

Power BI performs best with a star schema — the same pattern MicroStrategy uses with its schema objects.

```
         ┌──────────┐
         │   Date   │
         └────┬─────┘
              │
┌──────────┐  │  ┌──────────┐
│ Product  ├──┼──┤  Sales   │
└──────────┘  │  └──┬───────┘
              │     │
         ┌────┴─────┤
         │  Store   │
         └──────────┘
              │
         ┌────┴─────┐
         │ Customer │
         └──────────┘
```

**Rules:**
1. Fact tables at the center, dimension tables around them
2. Relationships go from dimension (one side) to fact (many side)
3. Single-direction cross-filtering (dimension → fact)
4. Avoid bi-directional filtering unless absolutely necessary
5. No relationships between fact tables (use shared dimensions)
6. Hide foreign key columns from the report view

### Exercise 6.3.1 — Build the Star Schema

In Power BI Model view:

1. Arrange tables in star formation
2. Create relationships (drag and drop foreign keys to primary keys)
3. Verify each relationship:
   - Cardinality: Many-to-One (fact → dimension)
   - Cross-filter direction: Single
   - Active: Yes
4. Hide all `_key` columns in fact tables (right-click → Hide in Report View)

### Snowflake Considerations

If MicroStrategy uses a snowflake schema (e.g., `lu_subcategory` → `lu_category`):

| Approach | When to Use |
|----------|-------------|
| **Flatten into star** (recommended) | Merge normalized dimension tables into one denormalized table in Power Query |
| **Keep snowflake** | Only if the dimension is extremely large and normalization saves significant memory |

**Flattening example:**

```m
let
    Product = ...,
    Category = ...,
    Merged = Table.NestedJoin(Product, {"category_id"}, Category, {"category_id"}, "Cat", JoinKind.LeftOuter),
    Expanded = Table.ExpandTableColumn(Merged, "Cat", {"category_name", "department"})
in
    Expanded
```

---

## 6.4 Row-Level Security (RLS)

MicroStrategy uses security filters on attributes. Power BI uses DAX-based Row-Level Security.

### Exercise 6.4.1 — Implement Regional RLS

**MicroStrategy security filter:**
```
User Group: "East Sales Team" → Region = "East"
User Group: "West Sales Team" → Region = "West"
```

**Power BI RLS:**

1. Modeling tab → Manage Roles
2. Create role: `East Sales`
   - Table: Store
   - DAX filter: `[Region] = "East"`
3. Create role: `West Sales`
   - Table: Store
   - DAX filter: `[Region] = "West"`
4. Create role: `All Regions` (no filter — full access)

**Test RLS:**

1. Modeling tab → View as → select a role
2. Verify that only the appropriate data is visible

### Exercise 6.4.2 — Dynamic RLS (User-Based)

Instead of hard-coding regions per role, use `USERPRINCIPALNAME()`:

1. Create a security mapping table:

| user_email | region |
|-----------|--------|
| john@company.com | East |
| jane@company.com | West |

2. Create a single RLS role with DAX:

```dax
[Region] = LOOKUPVALUE(
    SecurityMapping[region],
    SecurityMapping[user_email],
    USERPRINCIPALNAME()
)
```

---

## 6.5 Incremental Refresh

MicroStrategy handles data refresh via cache invalidation and scheduled re-execution. Power BI uses incremental refresh to efficiently update large datasets.

### Exercise 6.5.1 — Configure Incremental Refresh

1. In Power Query, create two parameters:
   - `RangeStart` (Date/Time type)
   - `RangeEnd` (Date/Time type)

2. Filter the fact table using these parameters:
   ```m
   = Table.SelectRows(fact_sales, each [order_date] >= RangeStart and [order_date] < RangeEnd)
   ```

3. In the model view, right-click the table → **Incremental refresh**
4. Configure:
   - Archive data starting: 2 Years ago
   - Incrementally refresh data starting: 1 Month ago
   - Detect data changes: using `[last_modified]` column (if available)

---

## 6.6 Dataflows (Power BI Service)

Dataflows are Power BI's shared ETL layer — similar to MicroStrategy's database instance layer.

### When to Use Dataflows

| Scenario | Use Dataflow |
|----------|-------------|
| Multiple reports share the same cleaned data | Yes |
| Complex transformations that are slow in Desktop | Yes |
| Central data preparation team maintains transformations | Yes |
| Simple, single-report scenarios | No (use Power Query in Desktop) |

### Exercise 6.6.1 — Create a Dataflow

1. In Power BI Service → Workspace → New → Dataflow
2. Add entities (tables) from your data source
3. Apply transformations in the online Power Query editor
4. Save and schedule refresh
5. In Power BI Desktop: **Get Data** → **Power BI Dataflows** → select your dataflow

---

## Deliverables Checklist

- [ ] Power BI connected to data warehouse (PostgreSQL or SQL Server)
- [ ] Power Query transformations applied to all dimension tables
- [ ] Star schema model built with correct relationships
- [ ] All foreign key columns hidden from report view
- [ ] Snowflake tables flattened where appropriate
- [ ] RLS roles created and tested
- [ ] Incremental refresh configured for the fact table
- [ ] Date table marked as date table with proper sort-by-column settings

**Proceed to** → [Module 07: Testing & Validation](../07-testing-and-validation/README.md)
