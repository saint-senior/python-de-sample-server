"""Miscellaneous helper functions, classes and custom errors"""
from pg8000.native import Connection, Error, DatabaseError
import os
from typing import TypedDict
import logging


# Logging config
logger = logging.getLogger("App")

file_loc = "./logs/app.log"

log_levels = {
    "error": logging.ERROR,
    "warn": logging.WARN,
    "info": logging.INFO,
    "debug": logging.DEBUG,
}

log_level = log_levels[os.environ.get("LOG_LEVEL", "debug")]

file_handler = logging.FileHandler(file_loc)
logger.setLevel(log_level)
file_formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)


# Errors
class DBConnectionException(Exception):
    """Wraps pg8000.native Error or DatabaseError."""

    def __init__(self, e):
        """Initialise with provided error message."""
        self.message = str(e)
        super().__init__(self.message)


# Request Parameters
class Params(TypedDict, total=False):
    """Parameter types for standard query processing."""

    user_id: int
    product_id: int
    date_from: str
    date_to: str


# Helper functions
def get_db_connection() -> Connection:
    """Gets a Connection to the database.

    Credentials are retrieved from environment variables.

    Returns:
        a database connection

    Raises:
        DBConnectionException
    """
    try:
        DB_HOST = os.environ["DB_HOST"]
        DB_PORT = os.environ["DB_PORT"]
        DB_USER = os.environ["DB_USER"]
        DB_PASSWORD = os.environ["DB_PASSWORD"]
        DB_DB = os.environ["DB_DB"]
        return Connection(
            host=DB_HOST,
            user=DB_USER,
            port=DB_PORT,
            password=DB_PASSWORD,
            database=DB_DB,
        )
    except (Error, DatabaseError) as e:
        raise DBConnectionException(e)


def process_query(query: str, **kwargs: Params) -> list[dict]:
    """Gets a connection, executes a query, closes connection.

    Pass in a valid query string and any query parameters.

    Args:
        query (string): a valid SQL query.

    Keyword Arguments:
        kwargs: a tuple of SQL parameters e.g. user_id=3

    Returns:
        a response containing query results.

        Example:
        [
            {"category_id": 3, "category_name": "Books"},
            {"category_id": 7, "category_name": "Movies"}
        ]

    Raises:
        RuntimeError
    """
    try:
        conn = get_db_connection()
        result = conn.run(query, **kwargs)
        columns = [c["name"] for c in conn.columns]
    except DBConnectionException as e:
        raise RuntimeError(e)
    finally:
        conn.close()
    if result and "id" in result:
        result_sorted = sorted(result, key=lambda r: r["id"])
    else:
        result_sorted = result
    return [dict(zip(columns, r)) for r in result_sorted]
