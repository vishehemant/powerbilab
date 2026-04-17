# Module 07 — Testing & Validation

## Objective

Validate that migrated Power BI reports produce the exact same results as the original MicroStrategy reports. Build a repeatable testing framework.

---

## 7.1 Test Strategy Overview

### Three-Way Reconciliation

Every metric must be validated at three points:

```
Source Database (SQL)  ←→  MicroStrategy Report  ←→  Power BI Report
        ↑                         ↑                        ↑
    "Ground Truth"          "Legacy System"          "Target System"
```

If all three match → migration is correct.
If MSTR and PBI match but differ from SQL → both have the same business logic (acceptable).
If PBI differs from MSTR → investigate the DAX conversion.

### Test Levels

| Level | What | Scope |
|-------|------|-------|
| Unit Test | Individual measure/metric | Each DAX measure vs. MSTR metric |
| Integration Test | Report-level output | Full report grid comparison |
| Regression Test | After changes | Re-run all tests after any model update |
| User Acceptance Test (UAT) | Business validation | Business users verify correctness and usability |
| Performance Test | Query speed | Compare report load times |

---

## 7.2 Unit Testing — Measure-Level Validation

### Exercise 7.2.1 — Validate Simple Measures

For each measure, compare values at multiple grain levels:

**Test Case Template:**

| Test ID | Measure | Grain | Filter | Expected (MSTR) | Actual (PBI) | Match | Notes |
|---------|---------|-------|--------|-----------------|-------------|-------|-------|
| TC-001 | Total Revenue | Grand Total | None | $12,345,678 | $12,345,678 | ✓ | |
| TC-002 | Total Revenue | Year | Year=2024 | $4,567,890 | $4,567,890 | ✓ | |
| TC-003 | Total Revenue | Region | Region=East | $3,456,789 | $3,456,789 | ✓ | |
| TC-004 | Total Revenue | Month + Region | Jan 2024, East | $287,654 | $287,654 | ✓ | |
| TC-005 | Gross Margin % | Product Category | Electronics | 32.5% | 32.5% | ✓ | |

**SQL Verification Query:**

```sql
-- TC-001: Total Revenue, Grand Total
SELECT SUM(revenue) AS total_revenue FROM fact_sales;

-- TC-002: Total Revenue, Year = 2024
SELECT SUM(fs.revenue) AS total_revenue
FROM fact_sales fs
JOIN dim_date dd ON fs.date_key = dd.date_key
WHERE dd.year = 2024;

-- TC-003: Total Revenue, Region = East
SELECT SUM(fs.revenue) AS total_revenue
FROM fact_sales fs
JOIN dim_store ds ON fs.store_key = ds.store_key
WHERE ds.region = 'East';
```

**DAX Studio Verification:**

```dax
// TC-001: Grand Total
EVALUATE
ROW("Total Revenue", CALCULATE(SUM(Sales[revenue]), ALL(Sales)))

// TC-002: By Year
EVALUATE
ADDCOLUMNS(
    VALUES('Date'[Year]),
    "Revenue", [Total Revenue]
)
ORDER BY 'Date'[Year]

// TC-003: By Region
EVALUATE
ADDCOLUMNS(
    VALUES(Store[Region]),
    "Revenue", [Total Revenue]
)
```

### Exercise 7.2.2 — Validate Level Metrics

Level metrics are the most common source of discrepancies:

```dax
// Validate: Revenue at Year Level should be the same for all months in a year
EVALUATE
ADDCOLUMNS(
    CROSSJOIN(VALUES('Date'[Year]), VALUES('Date'[Month])),
    "Revenue at Year Level", [Revenue at Year Level],
    "Regular Revenue", [Total Revenue]
)
ORDER BY 'Date'[Year], 'Date'[Month]
```

### Exercise 7.2.3 — Validate Time-Intelligence Metrics

```dax
// Validate LY Revenue
EVALUATE
ADDCOLUMNS(
    VALUES('Date'[Year]),
    "Current Revenue", [Total Revenue],
    "LY Revenue", [LY Revenue],
    "YoY Growth %", [YoY Revenue Growth %]
)
ORDER BY 'Date'[Year]
```

---

## 7.3 Integration Testing — Report-Level Comparison

### Exercise 7.3.1 — Full Report Grid Comparison

Export data from both systems and compare:

**Step 1: Export from MicroStrategy**
- Open the report in MicroStrategy Web/Desktop
- Export to Excel (File → Export → Excel)
- Save as `mstr_monthly_sales.xlsx`

**Step 2: Export from Power BI**
- Open the equivalent Power BI report
- Click the "..." on the visual → Export data → Underlying data
- Save as `pbi_monthly_sales.xlsx`

**Step 3: Compare using Python**

```bash
python lab/scripts/compare_reports.py \
    --mstr-file mstr_monthly_sales.xlsx \
    --pbi-file pbi_monthly_sales.xlsx \
    --key-columns "Year,Month,Product Category" \
    --value-columns "Revenue,COGS,Gross Profit,Gross Margin %" \
    --tolerance 0.01
```

See [`../scripts/compare_reports.py`](../scripts/compare_reports.py) for the full comparison script.

---

## 7.4 Automated Validation Framework

### Exercise 7.4.1 — Run the Validation Suite

Use the provided Python test framework:

```bash
cd lab/
pytest scripts/test_validation.py -v --tb=short
```

The test suite validates:
1. Row counts match between source SQL and Power BI (via DAX Studio or XMLA)
2. Aggregate values match for all key measures
3. NULL handling is consistent
4. Date boundaries (first/last dates) are correct
5. Distinct counts match (customers, products, orders)

### Exercise 7.4.2 — Build Custom Validation Tests

Add test cases to `scripts/test_validation.py`:

```python
import pytest
import pandas as pd
from sqlalchemy import create_engine

@pytest.fixture
def db_engine():
    return create_engine("postgresql://labuser:labpassword@localhost/retaildb")

def test_total_revenue_matches(db_engine):
    """Total revenue in database should match Power BI export."""
    sql_result = pd.read_sql("SELECT SUM(revenue) as revenue FROM fact_sales", db_engine)
    pbi_result = pd.read_csv("exports/pbi_total_revenue.csv")

    sql_revenue = sql_result["revenue"].iloc[0]
    pbi_revenue = pbi_result["Total Revenue"].iloc[0]

    assert abs(sql_revenue - pbi_revenue) < 0.01, \
        f"Revenue mismatch: SQL={sql_revenue}, PBI={pbi_revenue}"

def test_row_count_matches(db_engine):
    """Fact table row count must match."""
    sql_count = pd.read_sql("SELECT COUNT(*) as cnt FROM fact_sales", db_engine)
    pbi_count = pd.read_csv("exports/pbi_row_count.csv")

    assert sql_count["cnt"].iloc[0] == pbi_count["Row Count"].iloc[0]

def test_null_handling(db_engine):
    """Verify NULL revenue rows are handled consistently."""
    sql_nulls = pd.read_sql(
        "SELECT COUNT(*) as cnt FROM fact_sales WHERE revenue IS NULL",
        db_engine
    )
    assert sql_nulls["cnt"].iloc[0] == 0, "Unexpected NULL revenues in source"
```

---

## 7.5 Performance Testing

### Exercise 7.5.1 — Benchmark with DAX Studio

1. Open DAX Studio → Connect to Power BI Desktop
2. Enable **Server Timings** (toolbar)
3. Run each key measure and record performance:

```dax
// Simple measure
EVALUATE
ROW("Total Revenue", [Total Revenue])

// Complex measure at detail grain
EVALUATE
ADDCOLUMNS(
    CROSSJOIN(
        VALUES('Date'[Month]),
        VALUES(Product[Category]),
        VALUES(Store[Region])
    ),
    "Revenue", [Total Revenue],
    "LY Revenue", [LY Revenue],
    "Margin %", [Gross Margin %]
)
```

**Record these metrics:**

| Query | Total (ms) | SE (ms) | FE (ms) | SE Queries | Notes |
|-------|-----------|---------|---------|-----------|-------|
| Grand Total Revenue | 15 | 10 | 5 | 1 | Baseline |
| Monthly × Category × Region | 250 | 180 | 70 | 3 | Acceptable |
| With LY Revenue | 450 | 350 | 100 | 5 | Review SE queries |

**Performance Targets:**

| Metric | Target |
|--------|--------|
| Report page load | < 3 seconds |
| Single visual query | < 1 second |
| Complex cross-tab | < 5 seconds |
| Storage Engine (SE) % of total | > 80% (SE is parallelizable) |

### Exercise 7.5.2 — Identify Slow Queries

If a query is slow:

1. Check the **Query Plan** tab in DAX Studio
2. Look for `CallbackDataID` in the SE queries (indicates storage engine couldn't handle the operation and pushed it to the formula engine — a performance red flag)
3. Look for large materializations in the FE
4. Consider optimizations:
   - Replace `FILTER(table, ...)` with column predicates in `CALCULATE`
   - Use variables to avoid redundant calculations
   - Pre-aggregate in Power Query instead of DAX

---

## 7.6 Common Discrepancy Patterns

| Discrepancy | Likely Cause | Resolution |
|-------------|-------------|------------|
| Totals differ by small amount | Floating-point rounding | Use `ROUND()` or accept tolerance |
| Totals differ significantly | Missing filter or wrong join | Check relationships and filter context |
| Level metric shows wrong values | Incorrect `ALLEXCEPT` usage | Verify which columns are preserved |
| Time-intelligence returns blanks | Date table not marked; broken date relationship | Mark date table; verify relationship |
| Conditional metric over-counts | Filter context propagation difference | Use `KEEPFILTERS` or explicit `FILTER` |
| Grand total differs from sum of rows | Non-additive measure behavior | Check MSTR subtotal function vs. DAX evaluation |
| NULL vs 0 differences | MSTR shows 0, PBI shows blank | Add `IF(ISBLANK([Measure]), 0, [Measure])` |

---

## 7.7 Validation Sign-Off Template

For each report, get formal sign-off:

```
Report: Monthly Sales Summary
Migration Date: ____
Validated By: ____

Data Accuracy:
  [ ] Grand totals match within tolerance (±0.01)
  [ ] All dimension breakdowns verified
  [ ] Time-intelligence measures validated
  [ ] Edge cases tested (no data periods, NULLs)

Functional Parity:
  [ ] All filters/slicers work correctly
  [ ] Drill-down behavior matches
  [ ] Conditional formatting applied correctly
  [ ] Export to Excel works

Performance:
  [ ] Page loads within target (< 3s)
  [ ] No timeout errors

Sign-Off: _____________ Date: _____________
```

---

## Deliverables Checklist

- [ ] Unit test cases created for all measures
- [ ] Three-way reconciliation completed (SQL ↔ MSTR ↔ PBI)
- [ ] Full report grid comparison completed for all reports
- [ ] Python comparison script executed successfully
- [ ] Performance benchmarks recorded in DAX Studio
- [ ] Slow queries identified and optimized
- [ ] Common discrepancies documented and resolved
- [ ] Validation sign-off forms completed

**Proceed to** → [Module 08: UAT, Optimization & Adoption](../08-uat-and-optimization/README.md)
