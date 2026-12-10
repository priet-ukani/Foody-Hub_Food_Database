import os
from getpass import getpass

import pymysql
from pymysql.constants import CLIENT

# Connection settings are populated once by get_meta() and reused by query helpers.
db_meta: dict[str, str] = {}


def get_meta() -> None:
    db_meta["dbname"] = os.getenv("FOODY_DB_NAME") or input(
        "Database name (loaded from food_database.sql): "
    ).strip()
    db_meta["user"] = os.getenv("FOODY_DB_USER") or input(
        "MySQL username: "
    ).strip()
    db_meta["pass"] = os.getenv("FOODY_DB_PASSWORD") or getpass(
        "MySQL password: "
    )
    db_meta["host"] = os.getenv("FOODY_DB_HOST", "localhost")
    db_meta["port"] = os.getenv("FOODY_DB_PORT", "3306")
    print("--------------------")


def connectAndSendQuery(query: str, params=None):
    """Execute one or more SQL statements and always release DB resources.

    Query templates should use PyMySQL %s placeholders and pass values via params.
    The legacy command modules still contain interpolated templates and should be
    migrated before accepting untrusted input.
    """
    connection = None
    cursor = None
    try:
        connection = pymysql.connect(
            host=db_meta.get("host", "localhost"),
            port=int(db_meta.get("port", "3306")),
            user=db_meta["user"],
            password=db_meta["pass"],
            database=db_meta["dbname"],
            cursorclass=pymysql.cursors.DictCursor,
            client_flag=CLIENT.MULTI_STATEMENTS,
            autocommit=False,
        )
        cursor = connection.cursor()
        cursor.execute(query, params)

        rows = []
        while True:
            if cursor.description is not None:
                rows.extend(cursor.fetchall())
            if not cursor.nextset():
                break

        connection.commit()
        return 0, rows
    except Exception as error:
        if connection is not None and connection.open:
            connection.rollback()
        print(f"Database query failed: {error}")
        return 1, []
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()
