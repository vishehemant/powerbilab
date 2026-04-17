#!/usr/bin/env python3
"""
Automated validation tests for MicroStrategy to Power BI migration.

Run with: pytest test_validation.py -v

These tests compare source database values against expected Power BI outputs.
Adapt the fixtures and assertions to match your actual environment.
"""

import os

import pandas as pd
import pytest
from sqlalchemy import create_engine, text


DB_URL = os.environ.get(
    "LAB_DATABASE_URL",
    "postgresql://labuser:labpassword@localhost:5432/retaildb",
)


@pytest.fixture(scope="session")
def db_engine():
    """Create a database engine for the lab database."""
    engine = create_engine(DB_URL)
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return engine
    except Exception as e:
        pytest.skip(f"Database not available: {e}")


@pytest.fixture(scope="session")
def sales_summary(db_engine):
    """Load a summary of sales data from the database."""
    query = """
        SELECT
            SUM(revenue) AS total_revenue,
            SUM(cogs) AS total_cogs,
            SUM(revenue - cogs) AS gross_profit,
            SUM(quantity) AS total_quantity,
            COUNT(*) AS row_count,
            COUNT(DISTINCT order_id) AS order_count,
            COUNT(DISTINCT customer_key) AS customer_count
        FROM fact_sales
    """
    return pd.read_sql(query, db_engine).iloc[0]


class TestRowCounts:
    """Verify row counts match between source and target."""

    def test_fact_sales_row_count(self, db_engine):
        result = pd.read_sql("SELECT COUNT(*) AS cnt FROM fact_sales", db_engine)
        count = result["cnt"].iloc[0]
        assert count > 0, "fact_sales should have data"
        assert count == 50000, f"Expected 50000 rows, got {count}"

    def test_dim_date_row_count(self, db_engine):
        result = pd.read_sql("SELECT COUNT(*) AS cnt FROM dim_date", db_engine)
        count = result["cnt"].iloc[0]
        assert count > 0, "dim_date should have data"

    def test_dim_product_row_count(self, db_engine):
        result = pd.read_sql("SELECT COUNT(*) AS cnt FROM dim_product", db_engine)
        assert result["cnt"].iloc[0] == 50, "Expected 50 products"

    def test_dim_store_row_count(self, db_engine):
        result = pd.read_sql("SELECT COUNT(*) AS cnt FROM dim_store", db_engine)
        assert result["cnt"].iloc[0] == 20, "Expected 20 stores"

    def test_dim_customer_row_count(self, db_engine):
        result = pd.read_sql("SELECT COUNT(*) AS cnt FROM dim_customer", db_engine)
        assert result["cnt"].iloc[0] == 200, "Expected 200 customers"


class TestAggregateValues:
    """Verify aggregate values are computed correctly."""

    def test_total_revenue_positive(self, sales_summary):
        assert sales_summary["total_revenue"] > 0, "Total revenue should be positive"

    def test_total_cogs_positive(self, sales_summary):
        assert sales_summary["total_cogs"] > 0, "Total COGS should be positive"

    def test_gross_profit_calculation(self, sales_summary):
        expected = sales_summary["total_revenue"] - sales_summary["total_cogs"]
        actual = sales_summary["gross_profit"]
        assert abs(actual - expected) < 0.01, (
            f"Gross profit mismatch: expected {expected}, got {actual}"
        )

    def test_gross_margin_positive(self, sales_summary):
        margin = sales_summary["gross_profit"] / sales_summary["total_revenue"]
        assert margin > 0, "Gross margin should be positive"
        assert margin < 1, "Gross margin should be less than 100%"


class TestDataIntegrity:
    """Verify referential integrity and data quality."""

    def test_no_orphan_sales_dates(self, db_engine):
        query = """
            SELECT COUNT(*) AS cnt
            FROM fact_sales fs
            LEFT JOIN dim_date dd ON fs.date_key = dd.date_key
            WHERE dd.date_key IS NULL
        """
        result = pd.read_sql(query, db_engine)
        assert result["cnt"].iloc[0] == 0, "Found sales with no matching date"

    def test_no_orphan_sales_products(self, db_engine):
        query = """
            SELECT COUNT(*) AS cnt
            FROM fact_sales fs
            LEFT JOIN dim_product dp ON fs.product_key = dp.product_key
            WHERE dp.product_key IS NULL
        """
        result = pd.read_sql(query, db_engine)
        assert result["cnt"].iloc[0] == 0, "Found sales with no matching product"

    def test_no_orphan_sales_stores(self, db_engine):
        query = """
            SELECT COUNT(*) AS cnt
            FROM fact_sales fs
            LEFT JOIN dim_store ds ON fs.store_key = ds.store_key
            WHERE ds.store_key IS NULL
        """
        result = pd.read_sql(query, db_engine)
        assert result["cnt"].iloc[0] == 0, "Found sales with no matching store"

    def test_no_null_revenue(self, db_engine):
        query = "SELECT COUNT(*) AS cnt FROM fact_sales WHERE revenue IS NULL"
        result = pd.read_sql(query, db_engine)
        assert result["cnt"].iloc[0] == 0, "Found NULL revenue values"

    def test_no_negative_quantity(self, db_engine):
        query = "SELECT COUNT(*) AS cnt FROM fact_sales WHERE quantity < 0"
        result = pd.read_sql(query, db_engine)
        assert result["cnt"].iloc[0] == 0, "Found negative quantities"


class TestDimensionValues:
    """Verify dimension attribute values."""

    def test_regions_complete(self, db_engine):
        result = pd.read_sql(
            "SELECT DISTINCT region FROM dim_store ORDER BY region", db_engine
        )
        regions = set(result["region"])
        expected = {"East", "West", "Central", "South"}
        assert regions == expected, f"Expected regions {expected}, got {regions}"

    def test_product_categories(self, db_engine):
        result = pd.read_sql(
            "SELECT DISTINCT category FROM dim_product ORDER BY category", db_engine
        )
        categories = set(result["category"])
        expected = {"Electronics", "Furniture", "Office Supplies", "Clothing", "Food & Beverage"}
        assert categories == expected, f"Expected categories {expected}, got {categories}"

    def test_customer_segments(self, db_engine):
        result = pd.read_sql(
            "SELECT DISTINCT segment FROM dim_customer ORDER BY segment", db_engine
        )
        segments = set(result["segment"])
        expected = {"Consumer", "Corporate", "Small Business", "Enterprise"}
        assert segments == expected, f"Expected segments {expected}, got {segments}"


class TestRegionalBreakdown:
    """Verify revenue breaks down correctly by region."""

    def test_regional_revenue_sums_to_total(self, db_engine):
        total_query = "SELECT SUM(revenue) AS total FROM fact_sales"
        total = pd.read_sql(total_query, db_engine)["total"].iloc[0]

        regional_query = """
            SELECT SUM(fs.revenue) AS total
            FROM fact_sales fs
            JOIN dim_store ds ON fs.store_key = ds.store_key
            GROUP BY ds.region
        """
        regional = pd.read_sql(regional_query, db_engine)
        regional_total = regional["total"].sum()

        assert abs(total - regional_total) < 0.01, (
            f"Regional totals ({regional_total}) don't sum to grand total ({total})"
        )

    def test_all_regions_have_revenue(self, db_engine):
        query = """
            SELECT ds.region, SUM(fs.revenue) AS revenue
            FROM fact_sales fs
            JOIN dim_store ds ON fs.store_key = ds.store_key
            GROUP BY ds.region
        """
        result = pd.read_sql(query, db_engine)
        for _, row in result.iterrows():
            assert row["revenue"] > 0, f"Region {row['region']} has no revenue"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
