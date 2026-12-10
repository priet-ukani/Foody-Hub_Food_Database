# Foody-Hub — Food Knowledge Database

Foody-Hub is a relational database project that models food, ingredients, cuisines, restaurants, chefs, brands, countries, organizations and preparation techniques. It includes a MariaDB/MySQL schema and sample data, plus an interactive Python terminal client for retrieval, analysis and modification queries.

## Project highlights

- A relational schema with entity and relationship tables, primary keys and foreign-key constraints.
- Seed data for ingredients, nutrients, countries, cuisines, restaurants, chefs, brands and food items.
- A Python CLI that guides users through 30 query operations.
- Retrieval queries: aggregate, search, selection and projection.
- Analysis queries for nutrients, vegetarian food items and restaurant offerings.
- Modification queries for inserting, updating and deleting entities and relationships.
- An ER diagram and project documentation.

## Architecture

~~~text
.
├── food_database.sql          # MariaDB/MySQL schema and sample data
├── Relational.png              # Relational model diagram
├── Database_Introduction.pdf
├── ER_Diagram.pdf
├── Relational_Model_Doc.pdf
├── queries.txt
├── requirements.txt
└── source_code/
    ├── main.py                 # Interactive terminal application
    ├── commands.py             # Query dispatch
    ├── commands1.py            # Retrieval and analysis query templates
    ├── commands2.py            # Modification query templates
    └── utils.py                # MySQL connection helper
~~~

## Requirements

- Python 3.10+
- MySQL 8+ or a compatible MariaDB release
- A local database account with permission to create and modify the project database

Install the Python dependencies:

~~~bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
~~~

On Windows PowerShell, activate the environment with:

~~~powershell
.venv\Scripts\Activate.ps1
~~~

## Set up the database

Start your local MySQL/MariaDB server, create a database, and import the schema and sample data:

~~~sql
CREATE DATABASE food;
~~~

Then import the dump from the repository root:

~~~bash
mysql -u YOUR_DB_USER -p food < food_database.sql
~~~

The SQL dump includes `DROP TABLE` statements before recreating the project tables. Import it into a dedicated database; do not point it at an existing database containing data you need to keep.

## Run the CLI

~~~bash
cd source_code
python main.py
~~~

The application asks for the database name, MySQL username and password. Use the database name created above (for example, `food`). The menu lets you choose retrieval, analysis or modification operations, enter query parameters, and inspect tabular results.

## Query catalogue

### Retrieval

- Aggregate: preparation-time extremes, brand product counts and restaurant preparation-time averages.
- Search: ingredients by major nutrient, restaurant cuisines by chef name, and food items by equipment/cuisine text.
- Selection: ingredient, restaurant and chef records filtered by nutrient, founding decade or country.
- Projection: ingredients by growing season, restaurants by founding year, and techniques by equipment.

### Analysis

- Major nutrients in a selected food item.
- Major nutrients across vegetarian food items.
- Food items and restaurants filtered by Michelin-star threshold.

### Modification

- Insert entities and relationships.
- Update country climate, restaurant Michelin-star count and restaurant ownership.
- Delete countries, brands, chefs and selected relationships.

The CLI's exact prompts and query semantics are defined in `source_code/commands.py`, `commands1.py` and `commands2.py`.

## Database model

![Relational model](Relational.png)

The repository also includes the ER diagram and a detailed relational-model document. These documents describe the schema and the assumptions behind the data model.

## Development checks

The repository's CI workflow performs a Python syntax/bytecode compilation check without requiring a running database:

~~~bash
python -m compileall -q source_code
~~~

Database integration tests should be run against a disposable MySQL/MariaDB instance after importing `food_database.sql`.

## Security and limitations

This is a coursework database application intended for a trusted local environment. It is not a public-facing food safety or nutrition service, and its sample data should not be relied upon for medical or allergen decisions.

The legacy query layer constructs SQL strings from CLI input. Do not expose this program to untrusted users or connect it to a production database until query construction is converted to parameterized statements and authorization/validation is added. The CLI also assumes a local MySQL-compatible server on port 3306.

## Contributors

- [Priet Ukani](https://github.com/priet-ukani)
- [Kritin Madireddy](https://github.com/How2Kritin)
- [Varun Edachalli](https://github.com/Varun0157)
- [Ashutosh Rudrabhatla](https://github.com/ashurudra09)
- [Samyak Mishra](https://github.com/someyuck)
