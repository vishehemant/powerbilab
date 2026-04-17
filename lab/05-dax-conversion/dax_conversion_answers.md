# DAX Conversion Answers — Exercise 5.5

## Exercise 8: `Sum(Revenue){Year}` — Revenue at Year Level

```dax
Revenue at Year Level =
CALCULATE(
    SUM(Sales[revenue]),
    ALLEXCEPT('Date', 'Date'[Year])
)
```

**Explanation:** `ALLEXCEPT` removes all filters on the Date table except `Year`, so the measure always aggregates at the Year level regardless of what's on the report.

---

## Exercise 9: `Sum(Revenue){~; @LastYear}` — Last Year Revenue

```dax
LY Revenue =
CALCULATE(
    SUM(Sales[revenue]),
    SAMEPERIODLASTYEAR('Date'[date_key])
)
```

**Explanation:** `SAMEPERIODLASTYEAR` shifts the date filter context back by one year.

---

## Exercise 10: `(Revenue - LY Revenue) / LY Revenue` — YoY Growth %

```dax
YoY Revenue Growth % =
VAR CurrentRevenue = [Total Revenue]
VAR PriorRevenue = [LY Revenue]
RETURN
    DIVIDE(CurrentRevenue - PriorRevenue, PriorRevenue, 0)
```

**Explanation:** Uses variables for readability. `DIVIDE` handles the case where prior year revenue is zero.

---

## Exercise 11: `Sum(Revenue){~; Region="East"}` — East Region Revenue

```dax
East Revenue =
CALCULATE(
    SUM(Sales[revenue]),
    Store[Region] = "East"
)
```

**Explanation:** `CALCULATE` modifies the filter context to include only East region.

---

## Exercise 12: `YTD Sum(Revenue)` — Year-to-Date Revenue

```dax
YTD Revenue =
TOTALYTD(
    SUM(Sales[revenue]),
    'Date'[date_key]
)
```

**Alternative using CALCULATE:**

```dax
YTD Revenue Alt =
CALCULATE(
    SUM(Sales[revenue]),
    DATESYTD('Date'[date_key])
)
```

**Explanation:** `TOTALYTD` is a convenience wrapper around `CALCULATE` + `DATESYTD`. Both produce the same result.

---

## Exercise 13: `Rank(Revenue) <By Product Category>` — Revenue Rank by Category

```dax
Revenue Rank by Category =
RANKX(
    ALL(Product[Category]),
    [Total Revenue],
    ,
    DESC,
    DENSE
)
```

**Explanation:** `RANKX` iterates over all categories, evaluates `[Total Revenue]` for each, and returns the rank. `ALL()` ensures the ranking considers all categories regardless of filter context. `DENSE` means tied values get the same rank with no gaps.

---

## Exercise 14: Running Sum of Revenue by Month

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

**Alternative (more performant for large models):**

```dax
Cumulative Revenue v2 =
VAR LastDate = MAX('Date'[date_key])
RETURN
    CALCULATE(
        SUM(Sales[revenue]),
        'Date'[date_key] <= LastDate,
        ALL('Date')
    )
```

**Explanation:** Removes the existing date filter with `ALL('Date')`, then applies a new filter that includes all dates up to the last visible date. This creates a running total.

---

## Exercise 15: 3-Month Moving Average of Revenue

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

**Alternative using DIVIDE for clarity:**

```dax
3M Moving Avg Revenue v2 =
VAR Period3M =
    CALCULATE(
        SUM(Sales[revenue]),
        DATESINPERIOD(
            'Date'[date_key],
            MAX('Date'[date_key]),
            -3,
            MONTH
        )
    )
VAR MonthCount =
    CALCULATE(
        DISTINCTCOUNT('Date'[Year_Month]),
        DATESINPERIOD(
            'Date'[date_key],
            MAX('Date'[date_key]),
            -3,
            MONTH
        )
    )
RETURN
    DIVIDE(Period3M, MonthCount, 0)
```

**Explanation:** Sums revenue over the past 3 months and divides by the count of months in that period.
