# MicroStrategy to Power BI Migration — Lab & Interview Guide

A comprehensive, hands-on lab for learning every phase of migrating a MicroStrategy BI environment to Microsoft Power BI, along with a complete interview preparation guide covering fundamentals, architecture, DAX, data modeling, and real-world migration scenarios.

---

## Repository Contents

| Path | Description |
|------|-------------|
| [`lab/LAB-GUIDE.md`](lab/LAB-GUIDE.md) | **Start here** — Master lab guide with 8 modules |
| [`lab/01-microstrategy-architecture/`](lab/01-microstrategy-architecture/) | MicroStrategy architecture documentation exercises |
| [`lab/02-environment-setup/`](lab/02-environment-setup/) | Tool installation and environment configuration |
| [`lab/03-schema-and-metadata-mapping/`](lab/03-schema-and-metadata-mapping/) | Object mapping between platforms |
| [`lab/04-report-migration/`](lab/04-report-migration/) | Report and dashboard conversion exercises |
| [`lab/05-dax-conversion/`](lab/05-dax-conversion/) | DAX conversion reference and exercises |
| [`lab/06-data-integration/`](lab/06-data-integration/) | Data modeling, Power Query, RLS, and refresh |
| [`lab/07-testing-and-validation/`](lab/07-testing-and-validation/) | Testing framework and validation scripts |
| [`lab/08-uat-and-optimization/`](lab/08-uat-and-optimization/) | UAT, performance tuning, deployment, and adoption |
| [`lab/sample-data/`](lab/sample-data/) | SQL schema and seed data for the lab database |
| [`lab/scripts/`](lab/scripts/) | Python automation scripts for validation |
| [`lab/templates/`](lab/templates/) | Reusable CSV/MD templates for migration inventory |
| [`INTERVIEW-GUIDE.md`](INTERVIEW-GUIDE.md) | Interview questions with detailed answers |

---

## Quick Start

```bash
# Clone
git clone <repo-url> && cd PowerBILab

# Set up Python
python3 -m venv .venv && source .venv/bin/activate
pip install -r lab/scripts/requirements.txt

# Set up database (PostgreSQL via Docker)
docker run -d --name retaildb -e POSTGRES_USER=labuser \
  -e POSTGRES_PASSWORD=labpassword -e POSTGRES_DB=retaildb \
  -p 5432:5432 postgres:16

# Load sample data
python lab/scripts/load_sample_data.py --db-type postgresql \
  --host localhost --database retaildb --user labuser --password labpassword

# Start the lab
open lab/LAB-GUIDE.md
```

---

## Tools Required

| Tool | Cost | Platform | Purpose |
|------|------|----------|---------|
| Power BI Desktop | Free | Windows | Build reports and data models |
| DAX Studio | Free | Windows | Write, test, and optimize DAX |
| Tabular Editor 2 | Free (OSS) | Windows | Bulk-edit Power BI models |
| PostgreSQL | Free | All | Lab data warehouse |
| Python 3.9+ | Free | All | Automation and validation scripts |
| MicroStrategy (optional) | Trial / License | All | Source system (lab works without it) |

---

## Lab Scenario

You are migrating a **Retail Sales Analytics** environment from MicroStrategy to Power BI. The data warehouse contains:

- **50,000+ sales transactions** across 4 years (2022–2025)
- **50 products** in 5 categories
- **20 stores** across 4 US regions
- **200 customers** in 4 segments
- **17 business metrics** including revenue, margins, year-over-year comparisons, and rankings
- **7 reports/dashboards** ranging from simple grids to multi-page executive dashboards

---

## License

This project is provided for educational purposes.
