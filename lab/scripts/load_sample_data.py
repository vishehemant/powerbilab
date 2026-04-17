#!/usr/bin/env python3
"""
Load sample data into the lab database.

Usage:
    python load_sample_data.py --db-type postgresql --host localhost --port 5432 \
        --database retaildb --user labuser --password labpassword

    python load_sample_data.py --db-type sqlserver --host localhost \
        --database RetailDB --user sa --password YourPassword
"""

import argparse
import os
import sys
from pathlib import Path

from sqlalchemy import create_engine, text


def get_connection_string(args):
    if args.db_type == "postgresql":
        return f"postgresql://{args.user}:{args.password}@{args.host}:{args.port}/{args.database}"
    elif args.db_type == "sqlserver":
        return f"mssql+pyodbc://{args.user}:{args.password}@{args.host}:{args.port}/{args.database}?driver=ODBC+Driver+17+for+SQL+Server"
    else:
        raise ValueError(f"Unsupported database type: {args.db_type}")


def execute_sql_file(engine, filepath):
    """Execute a SQL file against the database."""
    sql_content = Path(filepath).read_text()

    statements = []
    current = []
    for line in sql_content.split("\n"):
        stripped = line.strip()
        if stripped.startswith("--") or stripped == "":
            continue
        current.append(line)
        if stripped.endswith(";"):
            statements.append("\n".join(current))
            current = []

    if current:
        stmt = "\n".join(current).strip()
        if stmt:
            statements.append(stmt)

    with engine.begin() as conn:
        for i, stmt in enumerate(statements, 1):
            try:
                conn.execute(text(stmt))
                if i % 10 == 0:
                    print(f"  Executed {i}/{len(statements)} statements...")
            except Exception as e:
                print(f"  Warning on statement {i}: {e}")

    print(f"  Completed: {len(statements)} statements from {filepath}")


def verify_data(engine):
    """Print row counts for all tables."""
    tables = ["dim_date", "dim_product", "dim_store", "dim_customer", "fact_sales", "fact_inventory"]

    print("\nData Verification:")
    print("-" * 40)

    with engine.connect() as conn:
        for table in tables:
            try:
                result = conn.execute(text(f"SELECT COUNT(*) FROM {table}"))
                count = result.scalar()
                print(f"  {table:25s} {count:>10,} rows")
            except Exception as e:
                print(f"  {table:25s} ERROR: {e}")

    print("-" * 40)


def main():
    parser = argparse.ArgumentParser(description="Load sample data into the lab database")
    parser.add_argument("--db-type", choices=["postgresql", "sqlserver"], default="postgresql")
    parser.add_argument("--host", default="localhost")
    parser.add_argument("--port", type=int, default=5432)
    parser.add_argument("--database", default="retaildb")
    parser.add_argument("--user", default="labuser")
    parser.add_argument("--password", default="labpassword")
    parser.add_argument("--connection", help="Full SQLAlchemy connection string (overrides other options)")

    args = parser.parse_args()

    conn_string = args.connection if args.connection else get_connection_string(args)
    print(f"Connecting to {args.db_type} at {args.host}:{args.port}/{args.database}...")

    engine = create_engine(conn_string)

    sample_data_dir = Path(__file__).parent.parent / "sample-data"

    schema_file = sample_data_dir / "schema.sql"
    seed_file = sample_data_dir / "seed_data.sql"

    if not schema_file.exists():
        print(f"Error: Schema file not found: {schema_file}")
        sys.exit(1)
    if not seed_file.exists():
        print(f"Error: Seed file not found: {seed_file}")
        sys.exit(1)

    print("\n1. Creating schema...")
    execute_sql_file(engine, schema_file)

    print("\n2. Loading seed data...")
    execute_sql_file(engine, seed_file)

    print("\n3. Verifying data...")
    verify_data(engine)

    print("\nSample data loaded successfully!")


if __name__ == "__main__":
    main()
