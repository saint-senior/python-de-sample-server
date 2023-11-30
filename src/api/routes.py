"""Defines the functionality for the API routes.

Each route is invoked by the Connexion library from the
OperationId parameter included in the OpenAPI specification.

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
from src.api.app import app
from src.data.sql import query_strings
import os


class DBConnectionException(Exception):
    """Wraps pg8000.native Error or DatabaseError."""

    def __init__(self, e):
        """Initialise with provided error message."""
        self.message = str(e)
        super().__init__(self.message)


def get_db_connection():
    """Gets a pg8000.native Connection to the database.

    Credentials are retrieved from environment variables.

    Returns:
        (pg8000.native.Connection): a database connection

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


def process_query(query, **kwargs):
    """Gets a connection, executes a query, closes connection.

    Pass in a valid query string and any query parameters.

    Args:
        query (string): a valid SQL query.

    Keyword Arguments:
        kwargs: a tuple of SQL parameters e.g. user_id=3

    Returns:
        (Response) a response containing jsonified query results.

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


@app.get('/api/categories')
def get_categories():
    """Gets list of all product categories.

    If no categories, returns empty list.

    Returns:
       (Response) Result of query.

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


# def get_products():
#     """Gets list of all products with named category.

#     If no products, returns empty list.

#     Returns:
#         (Response) Result of query.

#         Example:
#         [
#             {
#                 "id": 5,
#                 "title": "Car",
#                 "description": "Nice",
#                 "cost": 101.00,
#                 "category": "Movies"
#             }
#         ]
#     """
#     query = query_strings["products"]
#     return process_query(query)


# def get_user_average_spend(user_id):
#     """Gets average purchase value for a given user.

#     Aggregates all sales to a given user and averages cost. If
#     no sales for user, return zero. If user does not exist, return
#     error message

#     Args:
#         user_id (int): the id of the user.

#     Returns:
#         (Response): Result of query.
#         Examples:
#         {"user": 10, "average_spend": 101.00}
#         {"user": 975, "query_error": "User does not exist"}
#     """
#     try:
#         query = query_strings["sales_average"]
#         sales = process_query(query, user_id=user_id)
#         spends = [s["cost"] for s in sales.json]
#         total = 0
#         count = 0
#         for spend in spends:
#             total += spend
#             count += 1
#         return jsonify({"user": user_id, "average_spend": round(total / count, 2)})
#     except (KeyError, IndexError):
#         return {"user": user_id, "query_error": "User does not exist"}


# def get_product(product_id):
#     """Gets details of specific product

#     Returns details of specific product. If no such product,
#     returns error response.

#     Args:
#         product_id (int): the identifier for the product.
#     Returns:
#         (Response) Result of query.

#         Example:
#         {
#             "id": 5,
#             "title": "Car",
#             "description": "Nice",
#             "cost": 101.00,
#             "category": "Movies"
#         }
#     """
#     query = query_strings["product"]
#     return process_query(query, product_id=product_id)


# def get_users():
#     """Gets list of all users

#     Returns list of users excluding important contact details,
#     for example email and phone number. If no users, returns
#     empty list.

#     Returns:
#         (Response) Result of query.

#         Example:
#         [
#             {
#                 "id": 1,
#                 "first_name": "John",
#                 "last_name": "Smith"
#             },
#             {
#                 "id": 2,
#                 "first_name": "Jane",
#                 "last_name": "Jones"
#             }
#         ]
#     """
#     query = query_strings["users"]
#     return process_query(query)


# def get_user_sales(user_id, date_from, date_to):
#     """Gets sales for specific user between two dates

#     Returns error response if user does not exist. Returns
#     empty list if no sales in date range. (Data is available between
#     1/9/2022 - 23/1/2023).

#     Args:
#         user_id (int): valid user identifier
#         date_from (str): date in format yyyy-mm-dd
#         date_to (str): date in format yyyy-mm-dd

#     Returns:
#         (Response) Result of query, or
#         (Response) Error response.
#         Examples:
#         [
#             {'user_id': 5, 'sales_id': 14, 'product_id': 14,
#             'Category': 'Movies', 'product_title': 'Awesome',
#             'transaction_ts': '2023-01-23 12:17:01.181', 'Cost': 19:52},
#             {'user_id': 5, 'sales_id': 272, 'product_id': 3,
#             'Category': 'Books', 'product_title': 'Wow',
#             'transaction_ts': '2023-01-02 01:17:01.181', 'Cost': 7.47}
#         ]
#         {'user_id': 789, 'query_error': 'User does not exist'}
#     """
#     check_users = process_query(query_strings["users"])
#     present = [v for c in check_users.json if (v := c["id"]) == user_id]
#     if len(present) == 1:
#         query = query_strings["user_sales"]
#         return process_query(
#             query, user_id=user_id, date_from=date_from, date_to=date_to
#         )
#     else:
#         return jsonify({"user_id": user_id, "query_error": "User does not exist"})


# def get_user_sales_latest(user_id):
#     """Gets latest sales for user up to maximum of five

#     Returns error response if user does not exist. Returns
#     empty list if no sales.

#     Args:
#         user_id (int): valid user identifier

#     Returns:
#         (Response) Result of query, or
#         (Response) Error response.
#         Examples:
#         [
#             {'user_id': 5, 'sales_id': 14, 'product_id': 14,
#             'category': 'Movies', 'product_title': 'Awesome',
#             'transaction_ts': '2023-01-23 12:17:01.181', 'Cost': 19:52},
#             {'user_id': 5, 'sales_id': 272, 'product_id': 3,
#             'category': 'Books', 'product_title': 'Wow',
#             'transaction_ts': '2023-01-02 01:17:01.181', 'Cost': 7.47}
#         ]
#         {'user_id': 789, 'query_error': 'User does not exist'}
#     """
#     check_users = process_query(query_strings["users"])
#     present = [v for c in check_users.json if (v := c["id"]) == user_id]
#     if len(present) == 1:
#         query = query_strings["latest_sales"]
#         return process_query(query, user_id=user_id)
#     else:
#         return jsonify({"user_id": user_id, "query_error": "User does not exist"})
