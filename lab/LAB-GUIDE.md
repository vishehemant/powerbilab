# MicroStrategy to Power BI Migration — Complete Hands-On Lab

## Overview

This lab provides end-to-end, hands-on experience migrating a MicroStrategy BI environment to Microsoft Power BI. You will work through every phase of a real-world migration: documenting existing architecture, mapping schema objects, converting metrics and calculations to DAX, integrating data sources, performing validation, and optimizing dashboards for production.

**Estimated Completion:** Work through each module sequentially. Each module builds on the previous one.

---

## Prerequisites

| Tool | Purpose | Installation Reference |
|------|---------|----------------------|
| MicroStrategy Desktop / Developer (Trial) | Explore existing reports and schema | [Module 02](02-environment-setup/README.md) |
| Power BI Desktop (Free) | Build target reports and dashboards | [Module 02](02-environment-setup/README.md) |
| SQL Server / PostgreSQL | Sample data warehouse | [Module 02](02-environment-setup/README.md) |
| DAX Studio (Free) | Debug and optimize DAX queries | [Module 02](02-environment-setup/README.md) |
| Tabular Editor (Free / Community) | Edit Power BI data models externally | [Module 02](02-environment-setup/README.md) |
| Python 3.9+ | Automation and validation scripts | [Module 02](02-environment-setup/README.md) |
| Git | Version control | Pre-installed |

---

## Lab Modules

### Module 01 — MicroStrategy Architecture Documentation
**Objective:** Understand and document an existing MicroStrategy environment.

Navigate to → [`01-microstrategy-architecture/`](01-microstrategy-architecture/README.md)

Topics covered:
- MicroStrategy architecture layers (Intelligence Server, metadata, warehouse)
- Schema objects (attributes, facts, hierarchies, transformations)
- Application objects (metrics, filters, prompts, reports, documents/dossiers)
- Metadata repository structure
- Documenting KPIs, business logic, and data lineage

---

### Module 02 — Environment Setup & Tool Installation
**Objective:** Install and configure every tool needed for the migration lab.

Navigate to → [`02-environment-setup/`](02-environment-setup/README.md)

Topics covered:
- Installing MicroStrategy Developer / Desktop (evaluation)
- Installing Power BI Desktop
- Setting up a local SQL Server / PostgreSQL database
- Loading sample data warehouse
- Installing DAX Studio, Tabular Editor, and ALM Toolkit
- Configuring Python environment with required libraries

---

### Module 03 — Schema & Metadata Mapping
**Objective:** Map MicroStrategy schema objects to Power BI data model equivalents.

Navigate to → [`03-schema-and-metadata-mapping/`](03-schema-and-metadata-mapping/README.md)

Topics covered:
- Mapping attributes → Power BI dimension columns
- Mapping facts → Power BI measures / calculated columns
- Mapping hierarchies → Power BI hierarchies
- Mapping transformations → DAX time-intelligence functions
- Creating a migration inventory spreadsheet
- Documenting object dependencies

---

### Module 04 — Report & Dashboard Migration
**Objective:** Migrate MicroStrategy reports and dossiers to Power BI reports.

Navigate to → [`04-report-migration/`](04-report-migration/README.md)

Topics covered:
- Analyzing MicroStrategy report structure (templates, filters, prompts)
- Recreating grid reports as Power BI tables/matrices
- Recreating dossier visualizations as Power BI report pages
- Converting MicroStrategy prompts to Power BI parameters and slicers
- Handling conditional formatting and thresholds
- Page layout and navigation patterns

---

### Module 05 — DAX Conversion (Metrics, Filters, Calculations)
**Objective:** Convert MicroStrategy metric expressions, filters, and calculated fields to DAX.

Navigate to → [`05-dax-conversion/`](05-dax-conversion/README.md)

Topics covered:
- MicroStrategy metric syntax → DAX measure syntax
- Compound metrics and nested calculations
- Level metrics (dimensionality) → DAX with CALCULATE + ALLEXCEPT / VALUES
- Conditional metrics → DAX with IF / SWITCH
- Transformation metrics (time-based) → DAX time-intelligence
- MicroStrategy filters → DAX FILTER / CALCULATE context
- Prompt-based filtering → Power BI parameters and What-If parameters

---

### Module 06 — Data Integration & Modeling
**Objective:** Prepare, connect, and validate data sources in Power BI.

Navigate to → [`06-data-integration/`](06-data-integration/README.md)

Topics covered:
- Connecting Power BI to SQL Server / PostgreSQL
- Power Query (M) transformations
- Star schema vs. snowflake modeling in Power BI
- Relationship management (cardinality, cross-filter direction)
- Row-level security (RLS) implementation
- Incremental refresh configuration
- Dataflow and dataset best practices

---

### Module 07 — Testing & Validation
**Objective:** Validate migrated reports for data accuracy and functional parity.

Navigate to → [`07-testing-and-validation/`](07-testing-and-validation/README.md)

Topics covered:
- Building a test plan and test case matrix
- Data reconciliation techniques (source ↔ MicroStrategy ↔ Power BI)
- Automated comparison using Python scripts
- Performance benchmarking (DAX Studio query plans)
- Edge-case testing (nulls, aggregation boundaries, filters)
- Documenting discrepancies and resolution

---

### Module 08 — UAT, Optimization & Adoption
**Objective:** Conduct user acceptance testing, optimize dashboards, and prepare for go-live.

Navigate to → [`08-uat-and-optimization/`](08-uat-and-optimization/README.md)

Topics covered:
- Structuring UAT sessions with business users
- Collecting and incorporating feedback
- Performance optimization (aggregations, composite models, query reduction)
- Power BI Service deployment (workspaces, apps, sharing)
- Scheduled refresh and gateway configuration
- Change management and adoption playbook
- Training materials for end users

---

## Lab Data Model

The lab uses a **Retail Sales** sample data warehouse with the following entities:

| Table | Description |
|-------|-------------|
| `dim_date` | Date dimension with fiscal calendar |
| `dim_product` | Product hierarchy (Category → Subcategory → Product) |
| `dim_store` | Store/location dimension with geography |
| `dim_customer` | Customer demographics and segments |
| `fact_sales` | Transactional sales facts |
| `fact_inventory` | Daily inventory snapshots |

See [`sample-data/`](sample-data/) for DDL scripts and CSV data files.

---

## Quick Start

```bash
# 1. Clone the repository
git clone <repo-url> && cd PowerBILab

# 2. Set up Python environment
python -m venv .venv
source .venv/bin/activate        # Linux/Mac
# .venv\Scripts\activate         # Windows
pip install -r lab/scripts/requirements.txt

# 3. Load sample data into your database
python lab/scripts/load_sample_data.py --db-type postgresql --connection "host=localhost dbname=retaildb user=postgres password=postgres"

# 4. Start with Module 01
cd lab/01-microstrategy-architecture
```

---

## Directory Structure

```
lab/
├── LAB-GUIDE.md                          ← You are here
├── 01-microstrategy-architecture/        ← Architecture documentation exercises
├── 02-environment-setup/                 ← Installation and setup instructions
├── 03-schema-and-metadata-mapping/       ← Object mapping exercises
├── 04-report-migration/                  ← Report conversion exercises
├── 05-dax-conversion/                    ← DAX conversion exercises
├── 06-data-integration/                  ← Data modeling exercises
├── 07-testing-and-validation/            ← Testing frameworks and scripts
├── 08-uat-and-optimization/              ← UAT and performance tuning
├── sample-data/                          ← DDL, CSV, and seed scripts
├── scripts/                              ← Python automation scripts
└── templates/                            ← Reusable mapping and test templates
```
