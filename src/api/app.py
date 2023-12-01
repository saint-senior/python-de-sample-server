"""Defines the functionality for the API routes.

Each route is invoked by the Connexion library from the
OperationId parameter included in the OpenAPI specification.

The entry point for this FastAPI service.

The API server is started by running this file directly
from Python. The API is specified in the OpenAPI file
swagger.yml in this directory. The routes are defined by
the Connexion library in routes.py.

Run:
    python src/api/app.py
from the root directory.

Then navigate to localhost:8000/api/ui to see the API documentation,
or navigate to localhost:8000/api/<route> to see an API request result.

Classes:
    DBConnectionException: custom exception for database issues.
    Query strings are stored in data/sql.py.

Functions:
    get_db_connection: returns pg8000 Native Connection.
    process_query: helper function to execute supplied SQL.
    get_categories: handles the /categories route.
    get_products: handles the /products route.
    get_product: handles the /products/{product_id} route.
    get_users: handles the /users route.
    get_user_sales: handles the /users/{user_id}/sales route.
    get_user_sales_latest: handles the /users/{user_id}/sales/latest route.
    get_user_average_spend: handles the /users/{user_id}/average_spend route

"""
from pg8000.native import Connection, Error, DatabaseError
from src.data.sql import query_strings
import os
from typing import TypedDict
import logging
from dotenv import load_dotenv
from fastapi import FastAPI

logging.basicConfig(level=logging.DEBUG)

load_dotenv()

PORT = 8000

app = FastAPI()


class Params(TypedDict, total=False):
    user_id: int
    product_id: int
    date_from: str
    date_to: str


class DBConnectionException(Exception):
    """Wraps pg8000.native Error or DatabaseError."""

    def __init__(self, e):
        """Initialise with provided error message."""
        self.message = str(e)
        super().__init__(self.message)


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


@app.get("/api/categories")
def get_categories() -> list[dict]:
    """Gets list of all product categories.

    If no categories, returns empty list.

    Returns:
       Result of query.

        Example:
        [
            {
                "id": 1,
                "name": "Baby"
            },
            {
                "id": 2,
                "name": "Movies"
            }
        ]
    """
    query = query_strings["categories"]
    return process_query(query)


@app.get("/api/products")
def get_products() -> list[dict]:
    """Gets list of all products with named category.

    If no products, returns empty list.

    Returns:
        Result of query.

        Example:
        [
            {
                "id": 5,
                "title": "Car",
                "description": "Nice",
                "cost": 101.00,
                "category": "Movies"
            }
        ]
    """
    query = query_strings["products"]
    return process_query(query)


@app.get("/api/users/{user_id}/average_spend")
def get_user_average_spend(user_id: int) -> dict:
    """Gets average purchase value for a given user.

    Aggregates all sales to a given user and averages cost. If
    no sales for user, return zero. If user does not exist, return
    error message

    Args:
        user_id: the id of the user.

    Returns:
        Result of query.
        Examples:
        {"user": 10, "average_spend": 101.00}
        {"user": 975, "query_error": "User does not exist"}
    """
    try:
        query = query_strings["sales_average"]
        sales = process_query(query, user_id=user_id)
        spends = [s["cost"] for s in sales]
        total = 0
        count = 0
        for spend in spends:
            total += spend
            count += 1
        return {"user": user_id, "average_spend": round(total / count, 2)}
    except (KeyError, IndexError):
        return {"user": user_id, "query_error": "User does not exist"}


@app.get("/api/products/{product_id}")
def get_product(product_id: int) -> dict:
    """Gets details of specific product

    Returns details of specific product. If no such product,
    returns error response.

    Args:
        product_id: the identifier for the product.
    Returns:
        Result of query.

        Example:
        {
            "id": 5,
            "title": "Car",
            "description": "Nice",
            "cost": 101.00,
            "category": "Movies"
        }
    """
    query = query_strings["product"]
    res = process_query(query, product_id=product_id)
    if len(res) == 1:
        return res[0]
    elif len(res) == 0:
        return {}
    else:
        return {'product_id': product_id, 'error': 'Ambiguous result - check database'}


@app.get("/api/users")
def get_users() -> list[dict]:
    """Gets list of all users

    Returns list of users excluding important contact details,
    for example email and phone number. If no users, returns
    empty list.

    Returns:
        (Response) Result of query.

        Example:
        [
            {
                "id": 1,
                "first_name": "John",
                "last_name": "Smith"
            },
            {
                "id": 2,
                "first_name": "Jane",
                "last_name": "Jones"
            }
        ]
    """
    query = query_strings["users"]
    return process_query(query)


@app.get("/api/users/{user_id}/sales")
def get_user_sales(user_id: int, date_from: str, date_to: str):
    """Gets sales for specific user between two dates

    Returns error response if user does not exist. Returns
    empty list if no sales in date range. (Data is available between
    1/9/2022 - 23/1/2023).

    Args:
        user_id (int): valid user identifier
        date_from (str): date in format yyyy-mm-dd
        date_to (str): date in format yyyy-mm-dd

    Returns:
        (Response) Result of query, or
        (Response) Error response.
        Examples:
        [
            {'user_id': 5, 'sales_id': 14, 'product_id': 14,
            'Category': 'Movies', 'product_title': 'Awesome',
            'transaction_ts': '2023-01-23 12:17:01.181', 'Cost': 19:52},
            {'user_id': 5, 'sales_id': 272, 'product_id': 3,
            'Category': 'Books', 'product_title': 'Wow',
            'transaction_ts': '2023-01-02 01:17:01.181', 'Cost': 7.47}
        ]
        {'user_id': 789, 'query_error': 'User does not exist'}
    """
    check_users = process_query(query_strings["users"])
    present = [v for c in check_users if (v := c["id"]) == user_id]
    if len(present) == 1:
        query = query_strings["user_sales"]
        date_limit = f"{date_to} 23:59:59.99"
        return process_query(
            query, user_id=user_id, date_from=date_from, date_to=date_limit
        )
    else:
        return {"user_id": user_id, "query_error": "User does not exist"}


@app.get("/api/users/{user_id}/sales/latest")
def get_user_sales_latest(user_id: int):
    """Gets latest sales for user up to maximum of five

    Returns error response if user does not exist. Returns
    empty list if no sales.

    Args:
        user_id (int): valid user identifier

    Returns:
        (Response) Result of query, or
        (Response) Error response.
        Examples:
        [
            {'user_id': 5, 'sales_id': 14, 'product_id': 14,
            'category': 'Movies', 'product_title': 'Awesome',
            'transaction_ts': '2023-01-23 12:17:01.181', 'Cost': 19:52},
            {'user_id': 5, 'sales_id': 272, 'product_id': 3,
            'category': 'Books', 'product_title': 'Wow',
            'transaction_ts': '2023-01-02 01:17:01.181', 'Cost': 7.47}
        ]
        {'user_id': 789, 'query_error': 'User does not exist'}
    """
    check_users = process_query(query_strings["users"])
    present = [v for c in check_users if (v := c["id"]) == user_id]
    if len(present) == 1:
        query = query_strings["latest_sales"]
        return process_query(query, user_id=user_id)
    else:
        return {"user_id": user_id, "query_error": "User does not exist"}
