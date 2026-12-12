# Shop Manager

An e-commerce management application built with **Python**, **Flask**, and **MariaDB**. The project includes a CRUD web interface, an educational **SQL Injection** testing lab, SQL stored procedures and triggers, password hashing and data encryption scripts, SQL performance benchmarks, CSV import/export utilities, and automated Business Intelligence (BI) report generation (CSV, JSON, PNG charts, and PDF).

---

## Key Features

- **Web Interface (Flask)**:
  - Full **CRUD** operations for: `client`, `categorie`, `produs`, `comanda`, `detalii_comanda`, `plata`, and `user_log`.
  - **Quick Search** (`/search`) across allowed tables.
  - **SQL Injection Lab** (`/sqli-lab` and `/api/sqli/query`) comparing parameterized (`safe`) queries against vulnerable (`unsafe`) string-interpolated queries.
- **MariaDB Database (Docker)**:
  - Relational schema (`sql/schema.sql`).
  - Stored procedure `create_order` (`sql/procedures.sql`) for creating orders from a JSON item payload.
  - Database triggers (`sql/triggers.sql`): automatic stock deduction after order line insertion (`trg_update_stoc`) and payment adjustment when quantity > 3 (`trg_qty_order`).
- **Security**:
  - Password hashing with `bcrypt` and email encryption with `Fernet` (`scripts/security_setup.py`).
  - Provisioning of MariaDB users with role-based privileges (`admin`, `manager`, `operator`, `support`).
- **Business Intelligence Reports & Analytics**:
  - Automated PDF, CSV, JSON, and PNG chart generation for **Top Selling Products** (`scripts/reports.py`) and **Top Clients by Order Value** (`scripts/reports2.py`).
  - Scheduled/cyclic execution with audit logging (`scripts/auto_report.py`).
- **Optimization & Utilities**:
  - Index creation and before/after query benchmarking (`scripts/add_indexes.py`, `scripts/perf_bench.py`).
  - Interactive CSV import/export (`scripts/import_csv.py`, `scripts/export_csv.py`).
  - Synthetic test data generation using `Faker` (`scripts/seed.py`).

---

## Tech Stack

- **Backend & Web:** Python 3, Flask
- **Database:** MariaDB 11 (Docker Compose), `mariadb` connector, `python-dotenv`
- **Security:** `bcrypt`, `cryptography` (Fernet)
- **Data & Reporting:** `Faker`, `matplotlib`, `numpy`, `reportlab`

---

## Project Structure

```text
shop_manager/
├── app/
│   └── db.py                  # MariaDB connection and query helpers (run_select, run_execute)
├── flask_app/
│   ├── static/
│   │   └── style.css          # Web UI stylesheet
│   ├── templates/             # Jinja2 templates (CRUD, search, sqli_lab, setup)
│   └── web.py                 # Flask application (CRUD routes, /search, /sqli-lab)
├── scripts/
│   ├── add_indexes.py         # Creates indexes on client(username) and produs(nume_produs)
│   ├── auto_report.py         # Runs reports.py periodically and logs to outputs/audit.log
│   ├── check_tables.py        # Lists existing tables in the database
│   ├── create_tables.py       # Applies schema.sql, triggers.sql, and procedures.sql
│   ├── export_csv.py          # Exports a table to CSV
│   ├── filter_data.py         # Filters products by minimum stock into JSON
│   ├── group_by_stats.py      # Exports stock-grouped statistics to JSON
│   ├── import_csv.py          # Imports data from a CSV file into a table
│   ├── init_db.py             # Initializes the database schema
│   ├── order_service.py       # Example script calling the create_order stored procedure
│   ├── perf_bench.py          # Benchmarks SQL queries before/after indexing + PNG chart
│   ├── rebuild_db.py          # Drops and recreates all tables
│   ├── reports.py             # BI report: Top Selling Products (CSV, JSON, PNG, PDF)
│   ├── reports2.py            # BI report: Top Clients by Order Value (CSV, JSON, PNG, PDF)
│   ├── security_setup.py      # Creates DB users and hashes/encrypts passwords and emails
│   ├── seed.py                # Populates the database with Faker test data
│   ├── select_all.py          # Exports products with window functions to JSON
│   ├── test_connection.py     # Verifies the MariaDB connection
│   └── test_triggers.py       # Tests triggers on detalii_comanda
├── sql/
│   ├── schema.sql             # Table definitions
│   ├── procedures.sql         # create_order stored procedure
│   └── triggers.sql           # trg_qty_order and trg_update_stoc triggers
└── docker-compose.yml         # MariaDB 11 container configuration
```

---

## Database Schema

The `management_shop` database consists of 7 tables:

- `client` — customer accounts and credentials (`id_client`, `username`, `password`, `nume`, `prenume`, `mail`, `telefon`, `data_inregistrare`)
- `categorie` — product categories (`id_categorie`, `nume_categorie`, `descriere`)
- `produs` — product catalog and inventory (`id_produs`, `nume_produs`, `descriere`, `stoc`, `pret`, `id_categorie`)
- `comanda` — customer orders (`id_comanda`, `id_client`, `total`, `data_comanda`, `status`)
- `detalii_comanda` — order line items (`id_detalii`, `id_comanda`, `id_produs`, `cantitate`, `pret`)
- `plata` — order payments (`id_plata`, `id_comanda`, `suma`, `status_plata`, `metoda_plata`, `data_plata`)
- `user_log` — user activity log (`id`, `user_id`, `action`, `created_at`)

---

## Getting Started

### 1. Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) / Docker Compose
- [Python 3.10+](https://www.python.org/)

### 2. Start the MariaDB Database

```bash
docker compose up -d
```

The `shop_manager` container starts MariaDB 11 on host port `3307` (mapped to container port `3306`).

### 3. Configure Environment Variables (`.env`)

Create a `.env` file in the project root with your database connection settings:

```env
DB_HOST=127.0.0.1
DB_PORT=3307
DB_NAME=management_shop
DB_USER=root
DB_PASSWORD=rootpass
DB_CONNECT_TIMEOUT=5
DB_POOL_SIZE=5
```

### 4. Set Up the Virtual Environment and Dependencies

```bash
python -m venv .venv
```

Activate on Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on Linux / macOS:

```bash
source .venv/bin/activate
```

Install the required packages:

```bash
pip install flask mariadb python-dotenv faker bcrypt cryptography matplotlib numpy reportlab
```

### 5. Initialize and Seed the Database

Run the scripts from the project root as Python modules (`-m`):

```bash
# Test the database connection
python -m scripts.test_connection

# Create tables, triggers, and the stored procedure
python -m scripts.init_db

# Populate the database with sample data
python -m scripts.seed
```

*(Optional)* To drop and recreate all tables from scratch:

```bash
python -m scripts.rebuild_db
```

### 6. Run the Flask Web Application

```bash
python flask_app/web.py
```

The web app will be available at `http://127.0.0.1:5000`.

---

## Useful Scripts

Run from the project root:

```bash
# Generate Top Selling Products BI report (CSV, JSON, PNG chart, PDF)
python -m scripts.reports

# Generate Top Clients by Order Value BI report
python -m scripts.reports2

# Run report generation automatically (5 cycles at 5-second intervals)
python -m scripts.auto_report

# Apply indexes and run SQL performance benchmark
python -m scripts.add_indexes
python -m scripts.perf_bench

# Interactive CSV export / import
python -m scripts.export_csv
python -m scripts.import_csv

# Test the create_order stored procedure
python -m scripts.order_service
```

> **Note on `scripts/security_setup.py`:** This script looks for `fernet.key` in the current working directory from which it is executed, encrypts existing client emails and hashes passwords in the `client` table, and creates role-based MariaDB users. Make sure `fernet.key` exists before running it, and do not commit `fernet.key` or `.env` to a public repository.
