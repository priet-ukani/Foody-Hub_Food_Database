# Database and application notes

## Relational domains

The schema is organized around core entities and relationship tables:

- Food item and ingredient composition.
- Ingredient nutrients, soil requirements, and cropping seasons.
- Country/cuisine and country/ingredient relationships.
- Restaurant branches, cuisine offerings, owners, and head chefs.
- Brands and manufactured food items.
- Techniques and food preparation records.

Use the ER diagram and relational model PDFs as the historical design references. The SQL dump is the executable schema and sample-data source.

## Query application

The CLI maps menu selections to numeric command IDs. Query templates are grouped by retrieval, analysis, and modification categories. Database execution is centralized in source_code/utils.py.

The query utility supports multiple statements because the original modification operations sometimes update several related tables in one command. It collects result sets, commits successful executions, rolls back failures, and closes the cursor/connection.

## Security and correctness boundary

The original query modules build SQL using f-strings. This is unsafe for untrusted input and can permit SQL injection. The connection helper accepts parameter values, but the existing templates must be migrated to use placeholders before the application can be considered safe.

Modification operations should also be reviewed for atomicity: a multi-table operation must either commit all related changes or roll them all back. Validate user input and enforce database constraints at the boundary.
