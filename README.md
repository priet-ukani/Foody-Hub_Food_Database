# Foody-Hub — Food Knowledge Database

A relational database project modeling food, ingredients, cuisines, countries, restaurants, chefs, brands, preparation techniques, and nutritional information. It includes a MySQL/MariaDB schema with sample records and a Python command-line interface for retrieval, analysis, and modification queries.

<p align="center">
  <img src="https://img.shields.io/badge/Database-MySQL%20%2F%20MariaDB-4479A1?logo=mysql&logoColor=white" alt="MySQL"/>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Driver-PyMySQL-2C6B4F" alt="PyMySQL"/>
  <img src="https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest" alt="pytest"/>
</p>

## Data model

The database captures a small food-industry knowledge graph in relational form:

- Ingredients, major nutrients, cropping seasons, soil requirements and countries of origin.
- Food items, ingredients used, cuisines and preparation methods.
- Restaurants, branches, locations, owners, head chefs and Michelin-star ratings.
- Brands, manufactured food items and organizations.
- Techniques, equipment, preparation time and ingredient transformations.

The schema and sample data are in [food_database.sql](food_database.sql). The entity-relationship and relational-model reports are retained as project artifacts.

## Features

- Retrieval queries: selection, projection, aggregation and substring search.
- Analysis queries: ingredient/nutrient relationships, vegetarian food analysis and restaurant/menu analysis.
- Modification queries: insert, update and delete entities and relationships.
- Python menu-driven CLI with colorized prompts.
- MySQL/MariaDB backend with multi-statement support for the original modification workflows.

## Repository layout

~~~text
.
├── food_database.sql          # Schema and sample records
├── source_code/
│   ├── main.py                # Interactive CLI
│   ├── commands.py            # Query routing
│   ├── commands1.py           # Retrieval and analysis query templates
│   ├── commands2.py           # Insert/update/delete query templates
│   └── utils.py               # Database connection and query execution
├── tests/
│   └── test_utils.py          # Connection cleanup and rollback tests
├── requirements.txt
├── requirements-dev.txt
├── ER_Diagram.pdf
└── README.md
~~~

## Requirements

- Python 3.10+
- MySQL 8+ or MariaDB 10.5+
- A database user with permission to create and modify the project database.

Install Python dependencies:

~~~bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
~~~

## Database setup

Create the database, then load the schema and sample data:

~~~bash
mysql -u root -p -e "CREATE DATABASE food CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
mysql -u root -p food < food_database.sql
~~~

If the dump was exported for a different database name, inspect its foreign-key and collation requirements before loading it.

## Configure and run

You can set connection details through environment variables:

~~~bash
export FOODY_DB_HOST=localhost
export FOODY_DB_PORT=3306
export FOODY_DB_NAME=food
export FOODY_DB_USER=root
export FOODY_DB_PASSWORD='your-local-password'
~~~

Then start the CLI:

~~~bash
cd source_code
python main.py
~~~

If environment variables are not set, the CLI prompts for database name, username and password. Password input is hidden.

## Query execution and safety

The database utility now closes cursors and connections on both success and failure, rolls back failed operations, and supports parameter binding through PyMySQL's %s placeholders.

**Important remaining security work:** several legacy query templates in commands.py, commands1.py and commands2.py still interpolate user input into SQL strings. Do not expose this CLI to untrusted users or connect it to a public-facing service until every template has been converted to parameterized SQL and modification commands have explicit transaction boundaries.

## Tests

The lightweight tests mock the database connection and verify successful result retrieval, commit behavior, rollback behavior and resource cleanup:

~~~bash
pip install -r requirements-dev.txt
python -m pytest -q
~~~

GitHub Actions runs these tests without requiring a live database.

## Roadmap

- [ ] Convert all query templates to parameterized SQL.
- [ ] Add schema migration/versioning rather than relying only on a full SQL dump.
- [ ] Add integration tests against a disposable MySQL/MariaDB service.
- [ ] Add transaction boundaries and validation for multi-table modification operations.
- [ ] Add structured logging and clear database error categories.
- [ ] Add pagination and export options for large query results.
- [ ] Add a browser-based interface only after the database layer is secured.

## Authors

- [Priet Ukani](https://github.com/priet-ukani)
- Kritin Madireddy
- Varun Edachalli
- Ashutosh Rudrabhatla
- Samyak Mishra
