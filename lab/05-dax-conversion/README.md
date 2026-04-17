# Module 05 — DAX Conversion (Metrics, Filters, Calculations)

## Objective

Convert every category of MicroStrategy metric expression into equivalent DAX measures. This is the most technically demanding phase of the migration.

---

## 5.1 MicroStrategy Metric Syntax Primer

MicroStrategy metrics follow this general syntax:

```
AggFunction(Fact){Dimensionality; Conditionality; Transformation}
```

| Component | Description | Example |
|-----------|-------------|---------|
| AggFunction | Aggregation: Sum, Avg, Count, Min, Max | `Sum(...)` |
| Fact | The warehouse fact being aggregated | `Revenue` |
| `{~}` | Report-level dimensionality (default) | `Sum(Revenue){~}` |
| `{Attr}` | Fixed dimensionality at a specific level | `Sum(Revenue){Year}` |
| `{~; Filter}` | Conditionality — apply a filter | `Sum(Revenue){~; Region="East"}` |
| `{~; @Transform}` | Transformation — time shift | `Sum(Revenue){~; @LastYear}` |
| `{Attr+; ...}` | "At or above" dimensionality | `Sum(Revenue){Year+}` |

---

## 5.2 Conversion Reference Table

### Simple Aggregation Metrics

| MicroStrategy | DAX |
|--------------|-----|
| `Sum(Revenue){~}` | `Total Revenue = SUM(Sales[revenue])` |
| `Avg(Revenue){~}` | `Avg Revenue = AVERAGE(Sales[revenue])` |
| `Count(Order){~}` | `Order Count = COUNTROWS(Sales)` |
| `Max(Revenue){~}` | `Max Revenue = MAX(Sales[revenue])` |
| `Min(Revenue){~}` | `Min Revenue = MIN(Sales[revenue])` |
| `Count(Distinct Customer){~}` | `Unique Customers = DISTINCTCOUNT(Sales[customer_key])` |

### Compound Metrics (Arithmetic on Metrics)

| MicroStrategy | DAX |
|--------------|-----|
| `Revenue - COGS` | `Gross Profit = [Total Revenue] - [Total COGS]` |
| `Profit / Revenue` | `Gross Margin % = DIVIDE([Gross Profit], [Total Revenue], 0)` |
| `Revenue / Count(Order)` | `Revenue Per Order = DIVIDE([Total Revenue], [Order Count], 0)` |
| `(Revenue - LY Revenue) / LY Revenue` | `Revenue Growth % = DIVIDE([Total Revenue] - [LY Revenue], [LY Revenue], 0)` |

> Always use `DIVIDE()` instead of `/` to handle division-by-zero gracefully.

### Level Metrics (Fixed Dimensionality)

Level metrics aggregate at a specific attribute level, regardless of the report's grouping.

| MicroStrategy | DAX | Explanation |
|--------------|-----|-------------|
| `Sum(Revenue){Year}` | See below | Revenue summed at Year level only |
| `Sum(Revenue){Region}` | See below | Revenue summed at Region level only |
| `Sum(Revenue){~+}` | Same as report-level | "At or above" is the default DAX behavior |

**DAX for `Sum(Revenue){Year}`:**

```dax
Revenue at Year Level =
CALCULATE(
    SUM(Sales[revenue]),
    ALLEXCEPT('Date', 'Date'[Year])
)
```

**DAX for `Sum(Revenue){Region}`:**

```dax
Revenue at Region Level =
CALCULATE(
    SUM(Sales[revenue]),
    ALLEXCEPT(Store, Store[Region])
)
```

**DAX for `Revenue / Sum(Revenue){Year}` (% of Year Total):**

```dax
% of Year Revenue =
DIVIDE(
    SUM(Sales[revenue]),
    CALCULATE(
        SUM(Sales[revenue]),
        ALLEXCEPT('Date', 'Date'[Year])
    ),
    0
)
```

**DAX for `Revenue / Sum(Revenue){}` (% of Grand Total):**

```dax
% of Grand Total =
DIVIDE(
    SUM(Sales[revenue]),
    CALCULATE(
        SUM(Sales[revenue]),
        ALL(Sales)
    ),
    0
)
```

### Conditional Metrics (With Filters)

| MicroStrategy | DAX |
|--------------|-----|
| `Sum(Revenue){~; Region="East"}` | See below |
| `Sum(Revenue){~; Year=2024}` | See below |
| `Sum(Revenue){~; Product Category="Electronics"}` | See below |

**DAX for `Sum(Revenue){~; Region="East"}`:**

```dax
East Revenue =
CALCULATE(
    SUM(Sales[revenue]),
    Store[Region] = "East"
)
```

**DAX for `Sum(Revenue){~; Product Category="Electronics"}`:**

```dax
Electronics Revenue =
CALCULATE(
    SUM(Sales[revenue]),
    Product[Category] = "Electronics"
)
```

**DAX for a metric with multiple conditions:**

```dax
East Electronics Revenue =
CALCULATE(
    SUM(Sales[revenue]),
    Store[Region] = "East",
    Product[Category] = "Electronics"
)
```

### Transformation Metrics (Time-Based Comparisons)

| MicroStrategy | DAX |
|--------------|-----|
| `Sum(Revenue){~; @LastYear}` | See below |
| `Sum(Revenue){~; @LastMonth}` | See below |
| `Sum(Revenue){~; @LastQuarter}` | See below |
| `Revenue - Sum(Revenue){~; @LastYear}` | Year-over-Year change |
| `(Revenue - Sum(Revenue){~; @LastYear}) / Sum(Revenue){~; @LastYear}` | YoY Growth % |

**DAX for `Sum(Revenue){~; @LastYear}`:**

```dax
LY Revenue =
CALCULATE(
    SUM(Sales[revenue]),
    SAMEPERIODLASTYEAR('Date'[date_key])
)
```

**DAX for `Sum(Revenue){~; @LastMonth}`:**

```dax
LM Revenue =
CALCULATE(
    SUM(Sales[revenue]),
    DATEADD('Date'[date_key], -1, MONTH)
)
```

**DAX for YoY Growth %:**

```dax
YoY Revenue Growth % =
VAR CurrentRevenue = [Total Revenue]
VAR PriorRevenue = [LY Revenue]
RETURN
    DIVIDE(CurrentRevenue - PriorRevenue, PriorRevenue, 0)
```

**DAX for Running Total (YTD):**

```dax
YTD Revenue =
TOTALYTD(
    SUM(Sales[revenue]),
    'Date'[date_key]
)
```

**DAX for Month-to-Date:**

```dax
MTD Revenue =
TOTALMTD(
    SUM(Sales[revenue]),
    'Date'[date_key]
)
```

**DAX for Rolling 12-Month Total:**

```dax
Rolling 12M Revenue =
CALCULATE(
    SUM(Sales[revenue]),
    DATESINPERIOD(
        'Date'[date_key],
        MAX('Date'[date_key]),
        -12,
        MONTH
    )
)
```

### Nested / Complex Metrics

**MicroStrategy: Rank of Revenue by Region**

```
Rank(Sum(Revenue){~}) <By Region, Ascending>
```

```dax
Revenue Rank by Region =
RANKX(
    ALL(Store[Region]),
    [Total Revenue],
    ,
    ASC,
    DENSE
)
```

**MicroStrategy: Moving Average (3-month)**

```dax
3M Moving Avg Revenue =
AVERAGEX(
    DATESINPERIOD(
        'Date'[date_key],
        MAX('Date'[date_key]),
        -3,
        MONTH
    ),
    CALCULATE(SUM(Sales[revenue]))
)
```

**MicroStrategy: Cumulative Sum**

```dax
Cumulative Revenue =
CALCULATE(
    SUM(Sales[revenue]),
    FILTER(
        ALL('Date'),
        'Date'[date_key] <= MAX('Date'[date_key])
    )
)
```

---

## 5.3 Filter Conversion

### MicroStrategy Filter Types → Power BI

| MicroStrategy Filter | Power BI Equivalent |
|---------------------|-------------------|
| Attribute qualification (`Region = "East"`) | Visual/Page/Report filter or Slicer |
| Metric qualification (`Revenue > 10000`) | Visual-level filter on measure |
| Shortcut to report filter | Report-level filter in Filters pane |
| View filter | Visual-level filter |
| Embedded filter in metric | `CALCULATE` with filter argument in DAX |
| Custom expression filter | DAX `FILTER()` function |

### Exercise 5.3.1 — Convert a Complex Filter

**MicroStrategy filter:**
```
(Region IN ("East", "West")) AND (Revenue > 10000) AND (Year >= 2023)
```

**Power BI approach:**
- `Region IN ("East", "West")` → Slicer or page-level filter
- `Revenue > 10000` → Visual-level filter on `[Total Revenue]` measure, "is greater than 10000"
- `Year >= 2023` → Page-level filter on `Date[Year]`, advanced filter "is greater than or equal to 2023"

For a single DAX measure that applies all conditions:

```dax
Filtered Revenue =
CALCULATE(
    SUM(Sales[revenue]),
    Store[Region] IN {"East", "West"},
    'Date'[Year] >= 2023,
    FILTER(
        VALUES(Product[product_key]),
        CALCULATE(SUM(Sales[revenue])) > 10000
    )
)
```

---

## 5.4 Prompt-to-Parameter Conversion

### Exercise 5.4.1 — Element List Prompt → Slicer

**MicroStrategy:**
```
Prompt: "Select one or more regions"
Type: Element List on Region attribute
Default: All
Required: Yes
```

**Power BI:**
1. Drag `Store[Region]` onto the canvas as a **Slicer**
2. Format: Multi-select enabled, "Select All" option shown
3. Set as a **sync slicer** across pages if needed (View → Sync Slicers)

### Exercise 5.4.2 — Value Prompt → What-If Parameter

**MicroStrategy:**
```
Prompt: "Enter target margin percentage"
Type: Value prompt (numeric)
Default: 0.25
```

**Power BI:**
1. Modeling → New Parameter → What-If
2. Name: `Target Margin`
3. Min: 0, Max: 1, Increment: 0.01, Default: 0.25
4. Use in DAX:

```dax
Above Target =
IF(
    [Gross Margin %] >= 'Target Margin'[Target Margin Value],
    "Above Target",
    "Below Target"
)
```

---

## 5.5 Complete Conversion Exercise

Convert the following complete set of MicroStrategy metrics into DAX. Write each in DAX Studio or Tabular Editor and validate results.

| # | MicroStrategy Metric | Your DAX Measure |
|---|---------------------|-----------------|
| 1 | `Sum(Revenue){~}` | `Total Revenue = SUM(Sales[revenue])` |
| 2 | `Sum(COGS){~}` | `Total COGS = SUM(Sales[cogs])` |
| 3 | `Sum(Quantity){~}` | `Quantity Sold = SUM(Sales[quantity])` |
| 4 | `Count(Distinct Order_ID){~}` | `Order Count = DISTINCTCOUNT(Sales[order_id])` |
| 5 | `Revenue - COGS` | `Gross Profit = [Total Revenue] - [Total COGS]` |
| 6 | `Profit / Revenue` | `Gross Margin % = DIVIDE([Gross Profit], [Total Revenue], 0)` |
| 7 | `Revenue / Order Count` | `Avg Order Value = DIVIDE([Total Revenue], [Order Count], 0)` |
| 8 | `Sum(Revenue){Year}` | Write this yourself |
| 9 | `Sum(Revenue){~; @LastYear}` | Write this yourself |
| 10 | `(Revenue - LY Revenue) / LY Revenue` | Write this yourself |
| 11 | `Sum(Revenue){~; Region="East"}` | Write this yourself |
| 12 | `YTD Sum(Revenue)` | Write this yourself |
| 13 | `Rank(Revenue) <By Product Category>` | Write this yourself |
| 14 | `Running Sum of Revenue by Month` | Write this yourself |
| 15 | `3-Month Moving Average of Revenue` | Write this yourself |

**Answers are provided in** [`dax_conversion_answers.md`](dax_conversion_answers.md)

---

## Deliverables Checklist

- [ ] All simple aggregation metrics converted and validated
- [ ] All compound metrics converted with DIVIDE() for safe division
- [ ] Level metrics converted using CALCULATE + ALLEXCEPT
- [ ] Conditional metrics converted using CALCULATE with filter arguments
- [ ] Transformation metrics converted using time-intelligence functions
- [ ] Filters mapped to appropriate Power BI filter mechanisms
- [ ] Prompts converted to slicers and What-If parameters
- [ ] All 15 conversion exercises completed

**Proceed to** → [Module 06: Data Integration & Modeling](../06-data-integration/README.md)
