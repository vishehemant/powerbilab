# Module 04 — Report & Dashboard Migration

## Objective

Convert MicroStrategy grid reports, documents, and dossiers into Power BI reports with visual and functional parity.

---

## 4.1 Report Type Mapping

| MicroStrategy Report Type | Power BI Equivalent | Visual Type |
|--------------------------|--------------------|----|
| Grid Report (flat) | Table visual | Rows of data with columns |
| Grid Report (cross-tab) | Matrix visual | Row groups + column groups + values |
| Graph Report (bar) | Clustered Bar / Column Chart | Category axis + values |
| Graph Report (line) | Line Chart | X-axis (date) + Y-axis (measure) |
| Graph Report (pie) | Pie / Donut Chart | Legend + values |
| Graph Report (combo) | Line and Clustered Column Chart | Shared axis, two value axes |
| Document (pixel-perfect) | Paginated Report (Power BI Report Builder) | Pixel-perfect, printable layout |
| Dossier | Multi-page Power BI Report | Interactive pages with navigation |
| Scorecard / KPI widget | Card / KPI visual | Single-value display |

---

## 4.2 Hands-On Exercises

### Exercise 4.2.1 — Migrate a Grid Report to a Matrix Visual

**Source Report (MicroStrategy): Monthly Sales Summary**

The MicroStrategy grid report has:
- **Rows:** Product Category, Product Subcategory
- **Columns:** Month (Jan, Feb, Mar, ...)
- **Metrics:** Revenue, Quantity Sold, Gross Margin %
- **Filter:** Current fiscal year
- **Subtotals:** Category-level subtotals, Grand Total
- **Threshold:** Gross Margin < 20% → Red background

**Steps in Power BI:**

1. **Add a Matrix visual** to a new report page
2. **Configure fields:**
   - Rows: `Product[Category]`, `Product[Subcategory]`
   - Columns: `Date[Month Name]` (ensure proper sort order using `Date[Month Number]`)
   - Values: `[Total Revenue]`, `[Quantity Sold]`, `[Gross Margin %]`
3. **Add subtotals:**
   - Format pane → Row subtotals → On
   - Column subtotals → On
4. **Apply conditional formatting (threshold):**
   - Select the Gross Margin % value → Format → Cell elements → Background color
   - Rules: If value < 0.20, then Red; 0.20-0.35 Yellow; > 0.35 Green
5. **Apply filter:**
   - Add `Date[Fiscal Year]` to page-level filters
   - Set to current year

**Sort Order Fix for Months:**

Months must sort chronologically, not alphabetically. In the data model:

```dax
-- No DAX needed; use the "Sort by Column" feature:
-- Select Date[Month Name] → Column Tools → Sort by Column → Date[Month Number]
```

---

### Exercise 4.2.2 — Migrate a Dossier to a Multi-Page Report

**Source Dossier (MicroStrategy): Executive Sales Dashboard**

The dossier has 3 panels:
1. **Overview** — KPI cards (Revenue, Profit, Orders) + trend line
2. **Regional Analysis** — Map + bar chart by region
3. **Product Drilldown** — Stacked bar chart with category/subcategory drill

**Power BI Implementation:**

**Page 1: Overview**

| Visual | Configuration |
|--------|-------------|
| Card (Revenue) | Value: `[Total Revenue]`, format as currency |
| Card (Profit) | Value: `[Gross Profit]`, format as currency |
| Card (Orders) | Value: `[Order Count]`, format as whole number |
| Line Chart (Trend) | X-axis: `Date[Month]`, Y-axis: `[Total Revenue]` + `[Gross Profit]` |
| Slicer (Year) | Field: `Date[Year]`, style: Dropdown |
| Slicer (Region) | Field: `Store[Region]`, style: List |

**Page 2: Regional Analysis**

| Visual | Configuration |
|--------|-------------|
| Map / Filled Map | Location: `Store[State]`, Size: `[Total Revenue]` |
| Clustered Bar Chart | Axis: `Store[Region]`, Values: `[Total Revenue]`, `[Gross Profit]` |
| Table (detail) | Columns: Store Name, Revenue, Profit, Margin % |

**Page 3: Product Drilldown**

| Visual | Configuration |
|--------|-------------|
| Stacked Bar Chart | Axis: `Product[Category]`, Values: `[Total Revenue]`, Legend: `Product[Subcategory]` |
| Decomposition Tree | Analyze: `[Total Revenue]`, Explain by: Category, Subcategory, Product |

**Navigation:**

1. Create page navigation buttons or use the Page Navigator visual
2. Or use bookmarks for panel-switching behavior matching dossier selectors

---

### Exercise 4.2.3 — Convert MicroStrategy Prompts to Power BI Interactions

| MicroStrategy Prompt | Power BI Implementation |
|---------------------|----------------------|
| **Element List Prompt** (e.g., "Select Region") | Slicer visual with list/dropdown |
| **Value Prompt** (e.g., "Enter min revenue") | What-If parameter (numeric range) |
| **Date Prompt** (e.g., "Select date range") | Date slicer in "Between" mode |
| **Object Prompt** (e.g., "Select metric to display") | Field parameter (dynamic axis/value) |
| **Hierarchy Prompt** (e.g., "Select drill level") | Drill-down on visual hierarchy |
| **Expression Prompt** (e.g., "Enter filter expression") | Not directly available; use dynamic DAX with Field Parameters |

**What-If Parameter Example:**

1. Modeling tab → New Parameter
2. Name: `Min Revenue Threshold`
3. Data type: Decimal
4. Minimum: 0, Maximum: 1000000, Increment: 10000, Default: 50000
5. Use in a measure:

```dax
Filtered Revenue =
CALCULATE(
    [Total Revenue],
    FILTER(
        VALUES(Product[product_key]),
        [Total Revenue] >= 'Min Revenue Threshold'[Min Revenue Threshold Value]
    )
)
```

**Field Parameter Example (Dynamic Metric Selection):**

1. Modeling tab → New Parameter → Fields
2. Add measures: `[Total Revenue]`, `[Gross Profit]`, `[Order Count]`
3. Name it `Select Metric`
4. Use the parameter field on chart value axes so users can switch metrics dynamically

---

### Exercise 4.2.4 — Conditional Formatting and Thresholds

Map MicroStrategy thresholds to Power BI conditional formatting:

| MicroStrategy Threshold | Power BI Equivalent |
|------------------------|-------------------|
| Cell background color based on value | Background color rules (Format → Cell elements) |
| Font color based on value | Font color rules |
| Icon based on value | Icon sets (conditional formatting) |
| Replace value with image | Not directly; use conditional column + image URL |
| Threshold on header | Title dynamic formatting with measures |

**Exercise:** Apply a traffic-light (Red/Yellow/Green) background to the Gross Margin % column in your Matrix visual.

---

### Exercise 4.2.5 — Pixel-Perfect / Paginated Report

For MicroStrategy Documents that are pixel-perfect (designed for printing):

1. Download **Power BI Report Builder** from [https://powerbi.microsoft.com/report-builder/](https://powerbi.microsoft.com/report-builder/)
2. Create a new paginated report
3. Connect to the same data source
4. Build a tabular report with page breaks, headers, footers
5. Publish to Power BI Service (Premium/PPU workspace required)

---

## 4.3 Visual Design Best Practices

| MicroStrategy Pattern | Power BI Recommendation |
|----------------------|----------------------|
| Grid with 20+ columns | Reduce columns; use drill-through pages for detail |
| Multiple graphs on one panel | Use tabs / bookmarks for focus; keep 4-6 visuals per page |
| Color themes | Apply organizational theme JSON file |
| Pixel-perfect alignment | Use gridlines and snap-to-grid in Power BI |
| Logo and branding | Add images to page header area; use custom theme |

### Apply a Custom Theme

Create a file `theme.json`:

```json
{
  "name": "Migration Lab Theme",
  "dataColors": [
    "#2E86AB", "#A23B72", "#F18F01", "#C73E1D", "#3B1F2B",
    "#44AF69", "#F8E16C", "#FF6F59"
  ],
  "background": "#FFFFFF",
  "foreground": "#333333",
  "tableAccent": "#2E86AB"
}
```

Apply: View → Themes → Browse for themes → select `theme.json`

---

## Deliverables Checklist

- [ ] Matrix visual created replicating the grid report with subtotals and thresholds
- [ ] Multi-page report created matching the dossier layout
- [ ] Prompts converted to slicers, parameters, and field parameters
- [ ] Conditional formatting applied matching MicroStrategy thresholds
- [ ] Custom theme applied to the report
- [ ] Navigation (buttons or page navigator) added
- [ ] Paginated report created for any pixel-perfect documents

**Proceed to** → [Module 05: DAX Conversion](../05-dax-conversion/README.md)
